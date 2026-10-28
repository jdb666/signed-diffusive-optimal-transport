"""Checked perspective proximal maps (binary64 residual checks, not interval bounds).

The scalar residual is a component of the first-order residual of a
1-strongly convex objective. In exact arithmetic its norm bounds pair error.
A failed tolerance, underflow or nonfinite computation raises; no last-iterate
fallback is returned. Fixed numerical tolerances are not summable error schedules.
"""
from __future__ import annotations
import math
import torch

class ProximalSolveError(RuntimeError):
    pass


def perspective_prox(qhat, vhat, b, omega=0.0, initial_log=None,
                     atol=2e-14, rtol=2e-14, maxit=160):
    if b <= 0 or omega < 0 or atol < 0 or rtol < 0 or maxit < 1 or (atol == 0 and rtol == 0):
        raise ValueError("Invalid proximal parameters")
    if qhat.dtype != torch.float64 or vhat.dtype != torch.float64:
        raise ValueError("The checked kernel requires binary64 tensors")
    if not bool(torch.isfinite(qhat).all() and torch.isfinite(vhat).all()):
        raise ProximalSolveError("Nonfinite proximal input")
    threshold = atol + rtol * torch.maximum(qhat.abs(), vhat.abs())
    # Equivalent to 2*b*qhat+vhat**2 <= 0, with less overflow in typical ranges.
    branch = qhat + 0.5 * (vhat / b) * vhat
    zero = (branch <= 0) if omega == 0 else torch.zeros_like(qhat, dtype=torch.bool)
    if omega == 0:
        lo = torch.zeros_like(qhat)
        hi = qhat.clamp_min(0) + (0.5*b*vhat.square()).pow(1/3)
        z = hi.clone()
    else:
        lo = torch.minimum(torch.zeros_like(qhat), (qhat-1)/omega)-1
        hi = torch.log(torch.maximum(torch.ones_like(qhat),qhat)+vhat.square()/(2*b))
        z = (lo+hi)/2 if initial_log is None else torch.minimum(torch.maximum(initial_log,lo),hi)
    if not bool(torch.isfinite(lo).all() and torch.isfinite(hi).all()):
        raise ProximalSolveError("Scalar bracket overflow")
    for iteration in range(1,maxit+1):
        q = z if omega == 0 else torch.exp(z)
        ratio = vhat/(q+b)
        residual = q-qhat-0.5*b*ratio.square()
        if omega:
            residual = residual+omega*z
        residual = torch.where(zero,torch.zeros_like(residual),residual)
        good = residual.abs() <= threshold
        if bool(good.all()):
            break
        lo = torch.where((residual<0)&~good,z,lo)
        hi = torch.where((residual>0)&~good,z,hi)
        derivative = 1+b*ratio.square()/(q+b)
        if omega:
            derivative = q*derivative+omega
        new = z-residual/derivative
        new = torch.where((new<=lo)|(new>=hi)|~torch.isfinite(new),(lo+hi)/2,new)
        z = torch.where(good,z,new)
    else:
        raise ProximalSolveError(f"Scalar tolerance not reached after {maxit} iterations")
    q = torch.where(zero,torch.zeros_like(q),q)
    if omega and bool((q<=0).any()):
        raise ProximalSolveError("Positive entropy output underflows binary64")
    v = vhat*(q/(q+b))
    if not bool(torch.isfinite(q).all() and torch.isfinite(v).all()):
        raise ProximalSolveError("Nonfinite proximal output")
    info = dict(iterations=iteration, max_scalar_residual=float(residual.abs().max()),
                scalar_residual_norm=float(torch.linalg.vector_norm(residual)),
                max_tolerance_ratio=float((residual.abs()/threshold).max()),
                zero_count=int(zero.sum()), failed=False)
    return q,v,info


def record_prox(owner, info):
    previous=getattr(owner,'prox_diagnostics',None)
    if previous is None:
        previous=dict(calls=0, max_iterations=0, max_scalar_residual=0.0,
                      max_scalar_residual_norm=0.0, max_tolerance_ratio=0.0, failures=0)
    previous['calls']+=1
    for a,b in [('max_iterations','iterations'),('max_scalar_residual','max_scalar_residual'),
                ('max_scalar_residual_norm','scalar_residual_norm'),('max_tolerance_ratio','max_tolerance_ratio')]:
        previous[a]=max(previous[a],info[b])
    owner.prox_diagnostics=previous
