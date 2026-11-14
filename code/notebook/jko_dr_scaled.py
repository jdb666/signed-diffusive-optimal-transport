"""One step of the DLSS scheme, and whole flows, by the rescaled Douglas--Rachford splitting (DR-S).

One step: minimize  J_tau(nu) = dx sum_i [ m_i^2 / (2 tau nu_i) + f(nu_i) ],  f(q) = q log q - q + 1,
over densities nu of unit mass, with  L m = nu - nu_prev  (the code writes L = -d_xx, C = L^{-1} with
symbol 1/(2 pi k)^2, so its momenta are the negatives of the paper's).  Lifted: U = (nu, m),
F(U) = dx sum_i [a(nu_i, m_i)/tau + f(nu_i)], a(q, m) = m^2/(2q), and the affine set
K = {m_k = C_k (nu - nu_prev)_k for k != 0, mass(nu) = 1}.  Norm sum(nu^2 + beta m^2), variables (nu, m')
with m' = sqrt(beta) m.  Proximal parameters e = gamma dx (entropy) and b = gamma dx / (tau beta) (action).
The derivations are in the notebook DLSS-DR-S.ipynb.
"""

from __future__ import annotations

import math
import time

import numpy as np
import torch

import run_jko_sweep as jko
from checked_prox import perspective_prox, record_prox

DTYPE, CDTYPE = torch.float64, torch.complex128


def c_symbol(points: int) -> torch.Tensor:
    dx = 1.0 / points
    freq = (2 * math.pi * torch.fft.rfftfreq(points, d=dx)).to(DTYPE)
    symbol = torch.zeros(freq.shape[0], dtype=CDTYPE)
    symbol[1:] = (1.0 / freq[1:] ** 2).to(CDTYPE)
    return symbol


# Scalar solvers of the entropic proximal map (Appendix I of the paper):
#   "checked"     : Algorithm I.11, bracketed Newton steps in s = log q with a residual test and explicit failures
#                   (default of JKOStepDR, used by the notebook);
#   "newton_step" : Algorithm I.10, the same Newton steps, stopped when the Newton step is below 1e-13 or after
#                   100 iterations, without failure flag; the solver of the reported DR trajectories (default of
#                   flow_drs).
PROX_SOLVERS = ("checked", "newton_step")


class JKOStepDR:
    def __init__(self, nu_prev: torch.Tensor, symbol: torch.Tensor, dx: float, tau: float, beta: float, e: float,
                 prox_solver: str = "checked"):
        if prox_solver not in PROX_SOLVERS:
            raise ValueError(f"prox_solver must be one of {PROX_SOLVERS}")
        self.prox_solver = prox_solver
        self.dx, self.tau, self.beta, self.e = dx, tau, beta, e
        self.b = e / (tau * beta)
        self.M = nu_prev.shape[0]
        self.prev_hat = torch.fft.rfft(nu_prev)
        self.Cb = math.sqrt(beta) * symbol                 # constraint in the scaled momentum: m' = sqrt(beta) C (nu - nu_prev)
        self.den = 1.0 + self.Cb.abs() ** 2
        self.s = torch.log(nu_prev.clamp_min(1e-300))      # warm start of the scalar Newton iterations (s = log q)

    def prox(self, qt: torch.Tensor, mt: torch.Tensor):
        """Pointwise proximal map by the solver named in ``self.prox_solver``."""
        if self.prox_solver == "newton_step":
            return self.prox_newton_step(qt, mt)
        return self.prox_checked(qt, mt)

    def prox_checked(self, qt: torch.Tensor, mt: torch.Tensor):
        """Residual-checked scalar solve (Algorithm I.11); failures propagate to the calling iteration."""
        q, v, info = perspective_prox(qt, mt, self.b, self.e, self.s)
        self.s = torch.log(q)
        record_prox(self, info)
        return q, v

    def prox_newton_step(self, qt: torch.Tensor, mt: torch.Tensor):
        """Algorithm I.10: pointwise minimizer of b a(q, m') + e f(q) + (q - qt)^2/2 + (m' - mt)^2/2.
        For fixed q, m' = mt q/(q + b); q solves g(s) = -b mt^2/(2(q+b)^2) + e s + q - qt = 0 with q = exp(s)."""
        b, e = self.b, self.e
        s_hi = torch.log(torch.maximum(torch.ones_like(qt), qt) + mt * mt / (2 * b))
        s_lo = torch.minimum(torch.zeros_like(qt), (qt - 1) / e) - 1.0
        s = torch.minimum(torch.maximum(self.s, s_lo), s_hi)
        for _ in range(100):
            q = torch.exp(s)
            g = -b * mt * mt / (2 * (q + b) ** 2) + e * s + q - qt
            gp = b * mt * mt * q / (q + b) ** 3 + e + q
            step = g / gp
            if float(step.abs().max()) < 1e-13:          # Newton correction at the current point: converged
                break
            s_lo = torch.where(g < 0, s, s_lo)
            s_hi = torch.where(g > 0, s, s_hi)
            s_new = s - step
            # bisection only if Newton leaves the bracket (strict: at a root the correction is below one ulp)
            s = torch.where((s_new < s_lo) | (s_new > s_hi), 0.5 * (s_lo + s_hi), s_new)
        self.s = s
        q = torch.exp(s)
        return q, mt * q / (q + b)

    def project(self, wq: torch.Tensor, wm: torch.Tensor):
        """Projection onto K for the norm sum(nu^2 + m'^2), mode by mode."""
        uh, mh = torch.fft.rfft(wq), torch.fft.rfft(wm)
        u = (uh + self.Cb.conj() * (mh + self.Cb * self.prev_hat)) / self.den
        u[0] = self.prev_hat[0]                                    # mass of nu_prev
        m_new = self.Cb * (u - self.prev_hat)
        m_new[0] = mh[0]                                           # the mean of the momentum is free
        return torch.fft.irfft(u, n=self.M), torch.fft.irfft(m_new, n=self.M)

    def solve(self, z_nu: torch.Tensor, z_m: torch.Tensor, maxit: int = 50000, tol: float = 1e-13):
        history = []
        for _ in range(maxit):
            xq, xm = self.prox(z_nu, z_m)
            yq, ym = self.project(2 * xq - z_nu, 2 * xm - z_m)
            dq, dm = yq - xq, ym - xm
            r = math.sqrt(float(dq.square().sum() + dm.square().sum()))
            z_nu, z_m = z_nu + dq, z_m + dm
            scale = math.sqrt(float(z_nu.square().sum() + z_m.square().sum()))
            history.append(r / scale)
            if r <= tol * scale:
                break
        xq, xm = self.prox(z_nu, z_m)
        return xq, z_nu, z_m, np.array(history)


def step_quantities(nu: torch.Tensor, nuk: torch.Tensor, h: float, dx: float, C):
    """Value J_tau (code formula, entropy nu log nu: equal for unit mass), code momentum and 1/nu."""
    raw = C(nu - nuk)
    inv = 1.0 / nu.clamp(min=1e-14)
    m = raw - (raw * inv).sum() / inv.sum()
    value = float((0.5 / h) * ((m * m * inv).sum() * dx) + (nu * torch.log(nu.clamp(min=1e-300))).sum() * dx)
    return value, m, inv


def certify_step(m: torch.Tensor, inv: torch.Tensor, nuk: torch.Tensor, h: float, dx: float, C, maxit: int = 600) -> float:
    """Smooth dual D_tau of Proposition 6.6 (as in run_jko_sweep), maximized by L-BFGS from the momentum seed."""
    def dual(psi_raw):
        psi = psi_raw - psi_raw.mean()
        phi = C(psi)
        return (phi * nuk).sum() * dx - (torch.logsumexp(phi + 0.5 * h * psi * psi, 0) + math.log(dx))
    psi = (-(m * inv) / h).detach().requires_grad_(True)
    opt = torch.optim.LBFGS([psi], max_iter=maxit, tolerance_grad=1e-16, tolerance_change=1e-20,
                            line_search_fn="strong_wolfe", history_size=60)
    def closure():
        opt.zero_grad()
        v = -dual(psi)
        v.backward()
        return v
    opt.step(closure)
    return float(dual(psi.detach()))


def flow_drs(exponent: int, points: int = 128, steps: int = 48, t1: float = 1e-6, tend: float = 1e-2,
             eps: float = 1e-3, tol: float = 1e-13, maxit: int = 50000, certify: bool = True,
             beta_times_tau: float = 1.0, e_rule: str = "sqrt(min max)", prox_solver: str = "newton_step"):
    dx, grid, C = jko.build(points)
    symbol = c_symbol(points)
    nu0 = jko.initial_datum(exponent, points, eps)
    edges = jko.log_edges(steps, t1, tend)
    out = {"t": edges, "nus": [nu0.numpy().copy()], "iterations": [], "seconds": [], "certificate_seconds": [],
           "values": [], "lower": [], "kappa": [], "e": [], "observed_rate": [], "predicted_rate": [], "proximal_checks": []}
    out["prox_solver"] = prox_solver
    nuk = nu0.clone()
    for h in np.diff(edges):
        h = float(h)
        e = float((nuk.min() * nuk.max()).sqrt()) if e_rule == "sqrt(min max)" else float(e_rule)
        solver = JKOStepDR(nuk, symbol, dx, h, beta_times_tau / h, e, prox_solver=prox_solver)
        start = time.perf_counter()
        q, _, _, history = solver.solve(nuk.clone(), torch.zeros(points, dtype=DTYPE), maxit=maxit, tol=tol)
        out["seconds"].append(time.perf_counter() - start)
        nu = q / (q.sum() * dx)
        value, m, inv = step_quantities(nu, nuk, h, dx, C)
        start = time.perf_counter()
        out["lower"].append(certify_step(m, inv, nuk, h, dx, C) if certify else float("nan"))
        out["certificate_seconds"].append(time.perf_counter() - start)
        half = len(history) // 2
        out["observed_rate"].append(float(np.exp(np.log(history[-1] / history[half]) / max(len(history) - half, 1))))
        out["predicted_rate"].append(1.0 / (1.0 + math.sqrt(float(nuk.min() / nuk.max()))))
        out["proximal_checks"].append(dict(getattr(solver, "prox_diagnostics", {})))
        out["iterations"].append(len(history))
        out["values"].append(value)
        out["kappa"].append((-(m * inv) / h).numpy())             # kappa of the paper = -m_code / (tau nu)
        out["e"].append(e)
        out["nus"].append(nu.numpy().copy())
        nuk = nu
    for key in ("nus", "kappa"):
        out[key] = np.array(out[key])
    return grid.numpy(), out
