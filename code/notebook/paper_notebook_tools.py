"""Interactive front ends for the paper's existing DR, IPM and NK solvers.

Stored momenta and diffusivities use L = d_xx; the historical Torch solvers use -L and the
interface reverses their sign. Solver kernels remain in their original modules. This file handles
run setup, diagnostics, saved data, plots, movies and widgets. Importing it starts no solve.

Diffusivity kappa (the paper's signed diffusivity): on a geodesic, kappa^j = m^j/(h q^j) on time slab j,
with the midpoint density q^j = (nu^j + nu^(j+1))/2 and h = 1/N; in a JKO step, kappa^k = m^k/(tau_k nu^k) with the
arrival density nu^k. The momentum m is the least-action momentum of a positive path.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import contextlib
import importlib
import io
import json
import math
import os
import sys
import time
import uuid

import numpy as np

ROOT = None
SOLVERS = ('DR', 'IPM', 'NK')
GEO_DEFAULTS = dict(M=63, N=64, case='peaked', cushion=1e-2,
                    dr_maxit=20000, dr_tol=1e-10, beta0=1e6, b=3.0,
                    nk_maxit=160, cg_maxit=400, gradient_tol=1e-8,
                    ipm_maxit=400, ipm_tol=1e-10, dual_maxit=500, threads=1, diffusivity='signed')
# gradient_tol is the NK acceptance test of a JKO step. At M=128, p=16 the gradient
# stagnates at 2.3e-11 near the density dip, so 1e-11 stopped the default chain at step 5;
# with 1e-10 all 48 steps complete with floating-point gaps below 2e-15 (2026-10-27).
JKO_DEFAULTS = dict(M=128, steps=48, exponent=16, epsilon=1e-3,
                    t_first=1e-6, t_end=1e-2, dr_maxit=50000, dr_tol=1e-13,
                    nk_maxit=60, cg_maxit=200, gradient_tol=1e-10,
                    ipm_tol=1e-12, gap_accept=1e-14, dual_maxit=600,
                    interval=False, threads=1)
# Parameters that each solver reads; the panel shows only the group of the selected solver.
SOLVER_PARAMETERS = {
    'geodesic': dict(DR=('diffusivity', 'dr_maxit', 'dr_tol', 'beta0', 'b'), IPM=('diffusivity', 'ipm_maxit', 'ipm_tol'),
                     NK=('nk_maxit', 'cg_maxit', 'gradient_tol', 'dual_maxit')),
    'jko': dict(DR=('dr_maxit', 'dr_tol', 'dual_maxit'), IPM=('ipm_tol', 'gap_accept'),
                NK=('nk_maxit', 'cg_maxit', 'gradient_tol', 'dual_maxit')),
}
PARAMETER_HELP = dict(
    dr_maxit='Maximum number of DR iterations.',
    dr_tol='DR stops when its update norm divided by the first update norm is at most this value.',
    beta0='DR momentum weight beta at N = 64 in the norm sum(beta |m|^2 + |q|^2); beta = beta0 (N/64)^2.',
    b='DR local proximal scale (prox_scale of ScaledDouglasRachford).',
    ipm_maxit='Maximum number of Clarabel iterations.',
    ipm_tol='Clarabel feasibility and gap tolerances.',
    gap_accept='A JKO step is accepted when its floating-point gap (upper - lower bound) is at most this value.',
    nk_maxit='Maximum number of Newton iterations (per JKO step).',
    cg_maxit='Maximum number of conjugate-gradient products per Newton iteration.',
    gradient_tol='NK stops when the infinity norm of the logit gradient is at most this value.',
    dual_maxit='Iterations of the dual lower-bound evaluation.',
    threads='Number of Torch and Clarabel threads.',
    diffusivity=('signed: the momentum m and the diffusivity kappa = m/(h q) take any sign (the problem of the paper). '
                 'nonnegative: adds the constraint m >= 0, that is kappa >= 0 (Section A4.9 of the paper); DR and IPM only.'),
)
# The curated saved runs; archives written by save_solution are added by saved_solutions().
CURATED = {
    'geodesic': ('results/drs_refine/geo_peaked_M255_N128.npz', 'results/drs_refine/geo_peaked_M511_N256.npz',
                 'results/drs_refine/geo_peaked_M1023_N64.npz', 'results/drs_refine/geo_diffusep_M255_N128.npz'),
    'jko': ('results/interactive/jko_dr_p16_M1024_S384.npz', 'ipm_clarabel/results/jko_chain_big_M1024.npz'),
}


def configure(root=None):
    """Set PUBLIC, the folder that contains notebook/ and ipm_clarabel/.

    Without an argument: the environment variable ANTIDIFFUSIVE_PUBLIC, else the folder of
    this module's real file (links are resolved).
    """
    global ROOT
    if root is None:
        root = os.environ.get('ANTIDIFFUSIVE_PUBLIC') or Path(__file__).resolve().parents[1]
    root = Path(root).expanduser().resolve()
    if not all((root / p).is_dir() for p in ('notebook', 'ipm_clarabel')):
        raise ValueError(f'{root}: PUBLIC must contain notebook/ and ipm_clarabel/.')
    ROOT = root
    for directory in (root / 'notebook', root / 'ipm_clarabel'):
        if str(directory) not in sys.path:
            sys.path.insert(0, str(directory))
    return root


def _backend(name):
    if ROOT is None:
        raise RuntimeError('Call configure() first.')
    if name in ('geodesic_clarabel', 'jko_clarabel'):
        if importlib.util.find_spec('clarabel') is None:
            cached = Path.home() / '.cache/pylib-clarabel'
            if (cached / 'clarabel').is_dir():
                sys.path.insert(0, str(cached))
            else:
                raise ImportError('IPM needs Clarabel. Install notebook/requirements.txt in this kernel environment.')
    return importlib.import_module(name)


def _parameters(defaults, kwargs):
    """Defaults updated by kwargs; an unknown name is an error, not a silent no-op."""
    unknown = sorted(set(kwargs) - set(defaults))
    if unknown:
        raise TypeError(f'Unknown parameter(s) {unknown}. Valid names: {sorted(defaults)}.')
    return {**defaults, **kwargs}


def _check(parameters, kind, solver):
    for key in ('M', 'threads') + (('N',) if kind == 'geodesic' else ('steps',)):
        value = parameters[key]
        if isinstance(value, bool) or int(value) != value or value < (3 if key == 'M' else 1):
            raise ValueError(f'{key} must be a positive integer (M >= 3).')
    if kind == 'geodesic':
        if parameters['N'] < 2 or parameters['case'] not in ('peaked', 'creneau', 'diffuse', 'convex'):
            raise ValueError('Use N >= 2 and one of peaked, creneau, diffuse, convex.')
        if parameters['case'] == 'convex' and solver == 'NK':
            raise ValueError('The convex-order data are implemented for DR and IPM only.')
        if parameters['diffusivity'] not in ('signed', 'nonnegative'):
            raise ValueError("diffusivity must be 'signed' or 'nonnegative'.")
        if parameters['diffusivity'] == 'nonnegative' and solver == 'NK':
            raise ValueError('The nonnegative diffusivity constraint is implemented for DR and IPM only.')
        if solver == 'IPM' and parameters['M'] % 2 == 0:
            raise ValueError(f'The IPM geodesic needs an odd M (geodesic_clarabel.build); use M = {parameters["M"] + 1}.')
        keys = ('cushion', 'dr_tol', 'beta0', 'b', 'gradient_tol', 'ipm_tol')
    else:
        if parameters['steps'] < 2 or parameters['exponent'] not in (2, 4, 8, 16):
            raise ValueError('Use at least two time steps and p in 2, 4, 8, 16.')
        if not 0 < parameters['t_first'] < parameters['t_end']:
            raise ValueError('Require 0 < first positive time < final time.')
        keys = ('epsilon', 'dr_tol', 'gradient_tol', 'ipm_tol', 'gap_accept')
    for key in keys:
        if not np.isfinite(parameters[key]) or parameters[key] <= 0:
            raise ValueError(f'{key} must be finite and positive.')
    for key in ('dr_maxit', 'nk_maxit', 'cg_maxit', 'dual_maxit'):
        if int(parameters[key]) != parameters[key] or parameters[key] < 1:
            raise ValueError(f'{key} must be a positive integer.')


def _torch(threads):
    import torch
    torch.set_num_threads(int(threads))
    return torch


def _momentum(path, symbol, weights):
    """Least-action momentum with the code's positive inverse symbol; no floor."""
    if np.any(weights <= 0):
        raise ValueError('Momentum reconstruction requires positive weights.')
    raw = np.fft.irfft(np.fft.rfft(np.diff(path, axis=0), axis=1) * symbol,
                      n=path.shape[1], axis=1)
    # Scale reciprocal weights and subtract a reference before their mean.
    # This is algebraically identical to -<raw/q>/<1/q> and avoids cancellation.
    reference = raw[np.arange(len(raw)), weights.argmin(axis=1)][:, None]
    centered = raw - reference
    w = weights.min(axis=1, keepdims=True) / weights
    code_momentum = centered - (centered*w).sum(axis=1, keepdims=True)/w.sum(axis=1, keepdims=True)
    return -code_momentum


def _momentum_nonnegative(path, symbol):
    """Least-action momentum under m >= 0 for a positive path (Section A4.9): in each cell,
    m^j = v^j - min_i v^j_i with v^j the mean-zero solution of L v^j = nu^{j+1} - nu^j."""
    raw = np.fft.irfft(np.fft.rfft(np.diff(path, axis=0), axis=1) * symbol, n=path.shape[1], axis=1)
    v = -(raw - raw.mean(axis=1, keepdims=True))       # paper sign: the code symbol is the positive inverse
    return v - v.min(axis=1, keepdims=True)


def _convex_endpoints(M, cushion):
    """Endpoints in convex order: Gaussians of standard deviations 0.10 (nu^0) and 0.20 (nu^N), as the diffuse
    data in reverse order, both centred at the centre (M-1)/(2M) of the grid x_i = i/M, plus the cushion,
    normalized to mean one. The offsets x_i - (M-1)/(2M) are computed as (2i-M+1)/(2M), whose binary64 values
    are exactly antisymmetric, so both arrays are exactly symmetric about the centre and have the same first
    moment on [0, 1). nu^0 is smaller than nu^N in convex order (checked on the grid by the test below, and in
    exact arithmetic by paper/dr-ipm-evidence/nonnegative-diffusivity/convex_order.py)."""
    x = np.arange(M)/M
    offset = (2*np.arange(M)-M+1)/(2*M)
    def gaussian(sigma):
        values = cushion+np.exp(-0.5*(offset/sigma)**2)
        return values/values.mean()
    first, last = gaussian(0.10), gaussian(0.20)
    calls = lambda nu: np.array([np.mean(np.maximum(x-k, 0)*nu) for k in x])
    if np.min(calls(last)-calls(first)) < -1e-12:
        raise RuntimeError('The convex-order endpoints fail the call-function test on this grid.')
    return first, last


def _paper_c(M):
    """Fourier symbol of C = L^{-1} on mean-zero arrays, L = d_xx (paper sign), on the rfft frequencies."""
    k = np.arange(M//2+1, dtype=float)
    c = np.zeros_like(k)
    c[1:] = -1/(4*np.pi**2*k[1:]**2)
    return c


def _dual_nonnegative(psi, path):
    """Dual lower bound of the geodesic problem with m >= 0 at the IPM seed psi (Appendix F.6),
    as in paper/dr-ipm-evidence/nonnegative-diffusivity/experiment.py."""
    N, M = psi.shape
    h = 1/N
    psi = psi - psi.mean(axis=1, keepdims=True)
    chi = -np.fft.irfft(np.fft.rfft(psi, axis=1)*_paper_c(M), n=M, axis=1)
    square = np.maximum(psi, 0)**2
    theta = chi[1:]-chi[:-1]-h/4*(square[1:]+square[:-1])
    return float(np.mean((chi[0]-h/4*square[0])*path[0]) - np.mean((chi[-1]+h/4*square[-1])*path[-1])
                 + theta.min(axis=1).sum())


def _finish(result):
    nu = np.asarray(result['nu'], dtype=float)
    t = np.asarray(result['t'], dtype=float)
    if nu.ndim != 2 or len(t) != len(nu) or not np.all(np.isfinite(nu)) or np.any(nu < 0):
        raise ValueError('Invalid density array; inspect the solver output.')
    if np.any(np.diff(t) <= 0):
        raise ValueError('Time levels must be strictly increasing.')
    result['nu'], result['t'] = nu, t
    result['x'] = np.arange(nu.shape[1])/nu.shape[1]
    result['metadata'].update(M=nu.shape[1], saved_levels=len(t),
                              minimum=float(nu.min()), mass_error=float(abs(nu.mean(1)-1).max()))
    return result


def run_geodesic(solver='DR', progress=None, **kwargs):
    """One selected solver; returns raw DR proximal densities when available.

    progress(k, maxit, relative_residual) is called every 100 DR iterations. An interrupt
    (KeyboardInterrupt) during the DR iterations returns the current iterate, labelled as such.
    """
    if solver not in SOLVERS:
        raise ValueError(solver)
    p = _parameters(GEO_DEFAULTS, kwargs)
    _check(p, 'geodesic', solver)
    suite = _backend('run_newton_benchmark_suite')
    torch = _torch(p['threads'])
    M, N = p['M'], p['N']
    symbol = suite.spatial_symbol('DIFFUSIVE', M, 1/M)
    start = time.perf_counter()
    extra = {}
    if solver == 'DR':
        dr = _backend('proximal_dr_scaled')
        x = torch.arange(M, dtype=torch.float64)/M
        if p['case'] == 'convex':     # nu^0 smaller than nu^N in convex order (_convex_endpoints)
            first, last = (torch.from_numpy(a) for a in _convex_endpoints(M, p['cushion']))
        else:
            first, last = suite.endpoints(p['case'], x, 1/M, p['cushion'])
        ts = torch.linspace(0, 1, N+1, dtype=torch.float64)[:, None]
        initial = (1-ts)*first+ts*last
        beta = p['beta0']*(N/64)**2
        op = dr.ScaledDouglasRachford(initial, symbol, 1/N, 1/M, beta, p['b'], clip=True)
        nonneg = p['diffusivity'] == 'nonnegative'
        # With m >= 0, the proximal map of the action plus the constraint is the action's proximal map at
        # the momentum input projected on m >= 0. The stored code momentum has the opposite sign, hence <= 0.
        prox = (lambda zm_, zq_: op._perspective_prox(zm_.clamp_max(0), zq_)) if nonneg else op._perspective_prox
        znu = initial[1:-1].clone()
        zq = (initial[:-1]+initial[1:])/2
        zm = op._apply_c(initial[1:]-initial[:-1])
        zm -= ((zm/zq).sum(1)/(1/zq).sum(1))[:, None]
        history, first_residual, relative, k, interrupted = [], None, math.nan, 0, False
        try:
            for k in range(1, p['dr_maxit']+1):
                xn = znu.clamp_min(0)
                xm, xq = prox(zm, zq)
                yn, ym, yq = op._affine_projection(2*xn-znu, 2*xm-zm, 2*xq-zq)
                dn, dm, dq = yn-xn, ym-xm, yq-xq
                residual = math.sqrt(float(dn.square().sum()+dm.square().sum()+dq.square().sum()))
                first_residual = max(residual, 1e-300) if first_residual is None else first_residual
                relative = residual/first_residual
                znu, zm, zq = znu+dn, zm+dm, zq+dq
                if k == 1 or k % 100 == 0 or relative <= p['dr_tol'] or k == p['dr_maxit']:
                    history.append([k, time.perf_counter()-start, relative])
                    if progress:
                        progress(k, p['dr_maxit'], relative)
                if relative <= p['dr_tol']:
                    break
        except KeyboardInterrupt:
            if first_residual is None:
                raise
            interrupted = True
        # Proximal output and affine projection of the final auxiliary point; recomputed once,
        # so that both belong to the same point also after an interrupt.
        xn = znu.clamp_min(0)
        xm, xq = prox(zm, zq)
        yn, _, _ = op._affine_projection(2*xn-znu, 2*xm-zm, 2*xq-zq)
        nu = torch.cat([first[None], xn, last[None]]).numpy()
        feasible = op._feasible_path(yn).numpy()
        seed = -(zm-xm)/(p['b']*math.sqrt(beta)/N)
        # Evaluate a hard dual at the DR seed; no smoothing or dual optimization. The dual of the
        # problem with m >= 0 is not implemented for DR: no lower bound in that case.
        lower = (float('nan') if nonneg else
                 dr.certify(torch.from_numpy(feasible), symbol, 'DIFFUSIVE', 1/N, 1/M,
                            gamma_schedule=(), seed=seed)[0])
        extra = dict(q=xq.numpy(), proximal_momentum=-xm.numpy()/math.sqrt(beta))
        converged = bool(relative <= p['dr_tol'])
        status = ('Interrupted by the user' if interrupted else
                  'Residual tolerance reached' if converged else 'Iteration limit reached')
        meta = dict(status=f'{status} at iteration {k}', converged=converged, iterations=k, residual=relative,
                    beta=beta, representation='Unmodified DR proximal density; affine equations hold only to residual accuracy.',
                    history_quantity='Relative DR update norm', lower=lower,
                    proximal_checks=dict(op.prox_diagnostics))
    elif solver == 'IPM':
        ipm = _backend('geodesic_clarabel')
        if p['case'] == 'convex':     # nu^0 smaller than nu^N in convex order (_convex_endpoints)
            prob = ipm.build('DIFFUSIVE', 'diffuse', M, N, cushion=p['cushion'], form='C',
                             endpoints=_convex_endpoints(M, p['cushion']))
        else:
            prob = ipm.build('DIFFUSIVE', p['case'], M, N, cushion=p['cushion'], form='C')
        history = np.empty((0, 3))
        if p['diffusivity'] == 'nonnegative':
            import clarabel
            import scipy.sparse as sp
            # m >= 0: the code momentum mu has the opposite sign, so add mu + s = 0 with s >= 0.
            rows = np.arange(N*M)
            prob['A'] = sp.vstack([prob['A'], sp.csc_matrix((np.ones(N*M), (rows, prob['off']['mu']+rows)),
                                                            shape=(N*M, prob['n']))], format='csc')
            prob['b'] = np.concatenate([prob['b'], np.zeros(N*M)])
            prob['cones'] = prob['cones'] + [clarabel.NonnegativeConeT(N*M)]
            # Without equilibration, Clarabel reaches Solved on the M=255, N=128 runs, which stop at AlmostSolved
            # with it (relative gaps 1e-9 to 1e-6 instead of 1e-4, 31 October 2026).
            raw = ipm.solve(prob, tol=p['ipm_tol'], max_iter=p['ipm_maxit'], threads=p['threads'],
                            equilibrate=False, static_regularization_constant=1e-7,
                            iterative_refinement_reltol=1e-14, iterative_refinement_abstol=1e-14,
                            iterative_refinement_max_iter=50)
            unpacked = ipm.unpack(prob, raw['x'], raw['z'], raw['s'])
            # Positive candidate as in the evidence script: clip and renormalize the interior rows, then mix
            # with the uniform density with the weight of least nonnegative action.
            clipped = unpacked['path'].copy()
            clipped[1:-1] = np.maximum(clipped[1:-1], 0)
            clipped[1:-1] /= clipped[1:-1].mean(axis=1, keepdims=True)
            best = None
            for weight in (0, 1e-14, 1e-12, 1e-10, 1e-8):
                trial = clipped.copy()
                trial[1:-1] = (1-weight)*trial[1:-1]+weight
                qt = (trial[1:]+trial[:-1])/2
                if qt.min() <= 0:
                    continue
                mt = _momentum_nonnegative(trial, symbol.numpy())
                value = float(N*np.mean(mt*mt/(2*qt), axis=1).sum())
                if best is None or value < best[1]:
                    best = (trial, value, weight)
            if best is None:
                raise RuntimeError('No positive candidate path from the IPM output.')
            feasible, _, weight = best
            nu = feasible.copy()
            meta = dict(status=raw['status'], converged=raw['status']=='Solved', iterations=raw['iterations'],
                        representation=('Positive candidate from the IPM output under m >= 0: clipped, renormalized, '
                                        f'mixed with the uniform density with weight {weight:g}.'),
                        lower=_dual_nonnegative(unpacked['psi'], feasible),
                        history_quantity='No intermediate IPM history recorded')
        else:
            raw = ipm.solve(prob, tol=p['ipm_tol'], max_iter=p['ipm_maxit'], threads=p['threads'])
            analysis, unpacked, feasible = ipm.analyse(prob, raw, precision_check=False)
            nu = feasible.copy()
            meta = dict(status=raw['status'], converged=raw['status']=='Solved', iterations=raw['iterations'],
                        representation='Positive feasible reconstruction of the IPM output; not a vacuum active set.',
                        lower=analysis['D_hard'], reconstruction=analysis,
                        history_quantity='No intermediate IPM history recorded')
        extra['raw_density'] = unpacked['path']
    else:
        args = SimpleNamespace(M=M, N=N, cushion=p['cushion'], newton_maxit=p['nk_maxit'],
                               cg_maxit=p['cg_maxit'], gtol_normalized=p['gradient_tol']*M*N,
                               dual_maxit=p['dual_maxit'], proximal_maxit=0,
                               proximal_checkpoint=100, threads=p['threads'])
        raw = suite.solve_case('DIFFUSIVE', p['case'], args)
        nu = raw['path']
        # Retain the NK path for display. Repair a separate evaluation path.
        feasible = nu.copy()
        feasible[1:-1] = (1-1e-12)*feasible[1:-1]+1e-12
        feasible[1:-1] /= feasible[1:-1].mean(1, keepdims=True)
        history = [[r['iteration'], r['elapsed'], r['gradient_inf']] for r in raw['trace']]
        meta = dict(status='Gradient tolerance reached' if raw['gradient_inf'] <= p['gradient_tol'] else 'Stopped before gradient tolerance',
                    converged=bool(raw['gradient_inf'] <= p['gradient_tol']), iterations=raw['outer_iterations'],
                    operator_products=raw['operator_products'], gradient_inf=raw['gradient_inf'],
                    representation='Positive softmax density; finite logits cannot represent zero.',
                    lower=raw['lower_bound'], history_quantity='Euclidean logit-gradient infinity norm',
                    internal_floor_active=bool(np.min((nu[1:]+nu[:-1])/2) < 1e-14))
    q = (feasible[1:]+feasible[:-1])/2
    if p['diffusivity'] == 'nonnegative':
        m = _momentum_nonnegative(feasible, symbol.numpy())
        meta['constraint'] = 'm >= 0 (nonnegative diffusivity kappa = m/(h q) >= 0)'
    else:
        m = _momentum(feasible, symbol.numpy(), q)
    upper = float(N*np.mean(m*m/(2*q), axis=1).sum())
    meta.update(kind='geodesic', solver=solver, parameters=p, elapsed_seconds=time.perf_counter()-start,
                upper=upper, gap=upper-meta['lower'],
                relative_gap=(upper-meta['lower'])/max(abs(upper),1e-300),
                validation='Floating-point analytic dual gap; no interval enclosure.',
                operator='Reference geodesic Fourier frequencies; code momentum sign reversed for storage.')
    return _finish(dict(nu=nu, t=np.linspace(0,1,N+1), feasible_nu=feasible,
                        momentum=m, history=np.asarray(history), metadata=meta, **extra))


def run_jko(solver='IPM', progress=None, **kwargs):
    """Repeated arrival-frozen steps.

    The chain stops after a failed stopping test, an exception in a step, or an interrupt
    (KeyboardInterrupt); the completed steps are returned with a status that names the cause.
    progress(k, steps, row) is called after each accepted or rejected step.
    """
    if solver not in SOLVERS:
        raise ValueError(solver)
    p = _parameters(JKO_DEFAULTS, kwargs)
    _check(p, 'jko', solver)
    if p['interval'] and solver != 'IPM':
        raise ValueError('The interval option is currently available for IPM only.')
    jko = _backend('run_jko_sweep')
    dr = _backend('jko_dr_scaled')
    nk = _backend('experiment_jko_newton') if solver=='NK' else None
    ipm = _backend('jko_clarabel') if solver=='IPM' else None
    torch = _torch(p['threads'])
    M = p['M']
    dx, x, C = jko.build(M)
    cs = dr.c_symbol(M)
    # Use the same legacy symbol for all three solvers, including IPM.
    ls = np.zeros(len(cs)); ls[1:] = -1/cs.numpy()[1:].real
    symbol_inv = cs.real.square()
    edges = np.r_[0., np.geomspace(p['t_first'], p['t_end'], p['steps'])]
    prev = jko.initial_datum(p['exponent'], M, p['epsilon'])
    logits = torch.log(prev.clamp_min(1e-12))
    nus, rows, gaps, intervals, fields = [prev.numpy().copy()], [], [], [], []
    start = time.perf_counter()
    failure = None
    for k, tau in enumerate(np.diff(edges)):
        step_start = time.perf_counter()
        try:
            if solver == 'IPM':
                r = ipm.solve_step_robust(prev.numpy(), float(tau), ls, tol=p['ipm_tol'],
                                          accept=p['gap_accept'], threads=p['threads'])
                nu = torch.from_numpy(r['nu'])
                lower = r['lower']
                # The shared module's "certified" flag means accepted, not interval-certified.
                ok = bool(r['certified'])
                row = dict(iterations=r['iterations'], status=r['status'], attempts=r['attempts'],
                           attempt_log=r['attempt_log'], accepted=ok, gap_accept=r['gap_accept'])
                if p['interval']:
                    cert = ipm.hp_certificate(r['nu'], r['chi'], prev.numpy(), float(tau), ls)
                    intervals.append(cert['gap_ub'])
                    row['interval_gap_upper'] = cert['gap_ub']
                    ok = ok and cert['gap_ub'] <= p['gap_accept']
            elif solver == 'DR':
                e = float((prev.min()*prev.max()).sqrt())
                op = dr.JKOStepDR(prev, cs, dx, float(tau), 1/tau, e)
                q, _, _, h = op.solve(prev.clone(), torch.zeros_like(prev), maxit=p['dr_maxit'], tol=p['dr_tol'])
                nu = q/q.mean()
                ok = bool(h[-1] <= p['dr_tol'])
                row = dict(iterations=len(h), status='Residual tolerance' if ok else 'Iteration limit',
                           residual=float(h[-1]), entropy_scale=e,
                           proximal_checks=dict(op.prox_diagnostics))
            else:
                logits, it, cg = nk.step_solver_newton(logits, prev, float(tau), dx, C,
                                                      symbol_inv, maxit=p['nk_maxit'],
                                                      tol=p['gradient_tol'], cg_maxit=p['cg_maxit'])
                nu = torch.softmax(logits, 0)/dx
                u = logits.detach().requires_grad_(True)
                v = torch.softmax(u, 0)/dx
                raw = C(v-prev); inv=1/v.clamp_min(1e-14)
                cm = raw-(raw*inv).sum()/inv.sum()
                objective = .5/tau*(cm*cm*inv).mean()+(v*torch.log(v.clamp_min(1e-300))).mean()
                grad, = torch.autograd.grad(objective, u)
                defect = float(grad.abs().max())
                ok = defect <= p['gradient_tol']
                row = dict(iterations=it, cg_products=cg, gradient_inf=defect,
                           status='Gradient tolerance' if ok else 'Stopped before gradient tolerance')
            if solver != 'IPM':
                _, cm, inv = dr.step_quantities(nu, prev, float(tau), dx, C)
                lower = dr.certify_step(cm, inv, prev, float(tau), dx, C, maxit=p['dual_maxit'])
            pair = np.stack([prev.numpy(), nu.detach().numpy()])
            if not np.all(np.isfinite(pair)) or np.min(pair) <= 0:
                raise RuntimeError(f'Nonpositive or nonfinite density at step {k+1}.')
            m = _momentum(pair, cs.numpy(), pair[1:])[0]
            upper = float(np.mean(m*m/(2*tau*pair[1]))+np.mean(pair[1]*np.log(pair[1])-pair[1]+1))
        except (Exception, KeyboardInterrupt) as exc:
            cause = 'Interrupted by the user' if isinstance(exc, KeyboardInterrupt) else f'{type(exc).__name__}: {exc}'
            failure = f'Stopped at step {k+1}: {cause}'
            rows.append(dict(step=k+1, t=float(edges[k+1]), tau=float(tau), accepted=False, status=failure,
                             elapsed_seconds=time.perf_counter()-step_start))
            break
        gap = upper-float(lower)
        fields.append(m/(tau*pair[1]))
        gaps.append(gap)
        nus.append(pair[1].copy())
        row.update(step=k+1, t=float(edges[k+1]), tau=float(tau), upper=upper, lower=float(lower),
                   gap=gap, accepted=bool(ok), elapsed_seconds=time.perf_counter()-step_start,
                   internal_floor_active=bool(pair[1].min() < 1e-14 and solver != 'IPM'))
        rows.append(row)
        prev = nu.detach()
        if progress:
            progress(k+1, p['steps'], row)
        if not ok:
            break
    completed = len(nus)-1
    if failure:
        status = failure
    elif completed == p['steps'] and rows[-1]['accepted']:
        status = 'Completed'
    else:
        status = f'Stopped after the unaccepted step {completed}'
    meta = dict(kind='jko', solver=solver, parameters=p, steps_completed=completed,
                converged=bool(completed==p['steps'] and all(r['accepted'] for r in rows)),
                status=status, elapsed_seconds=time.perf_counter()-start, step_records=rows,
                operator='Legacy float32 frequencies and 2*pi multiplication, promoted before squaring; identical for all three solvers.',
                validation='133-bit interval gap bounds' if p['interval'] else 'Floating-point analytic dual gaps; no interval enclosure.',
                representation='Positive density at computed time levels; no temporal interpolation.')
    kappa = np.array(fields) if fields else np.zeros((0, M))
    return _finish(dict(nu=np.array(nus), t=edges[:len(nus)], kappa=kappa,
                        gap=np.array(gaps), interval_gap=np.array(intervals), metadata=meta))


def _archive_label(path):
    """A uniform label for a saved archive, read from its own fields."""
    with np.load(path, allow_pickle=False) as z:
        if 'metadata' in z.files:
            meta = json.loads(z['metadata'].item())
            p = meta.get('parameters', {})
            M = p.get('M', meta.get('M', '?'))
            if meta.get('kind') == 'geodesic':
                size = f"M={M}, N={p.get('N', '?')}, {p.get('case', '')}"
            else:
                size = f"M={M}, {meta.get('steps_completed', p.get('steps', '?'))} steps, p={p.get('exponent', '?')}"
            return meta.get('kind'), f"{meta.get('solver', '?')}: {size}; {meta.get('status', '')}; {Path(path).name}"
        if 'path' in z.files:
            nu = z['path']
            M, N = int(z['M']), int(z['N'])
            case = str(z['case'].item())
            label = (f"DR: M={M}, N={N}, {case}; {int(z['iterations'])} iterations, "
                     f"residual {float(z['residual'][-1]):.1e}; {Path(path).name}")
            return 'geodesic', label
        if 'nus' in z.files:
            nu = z['nus']
            return 'jko', f"IPM: M={nu.shape[1]}, {len(nu)-1} steps, p=16; {Path(path).name}"
    return None, None


def saved_solutions(kind):
    """Saved runs of one kind: the curated archives, then those written by save_solution."""
    if ROOT is None:
        raise RuntimeError('Call configure() first.')
    if kind not in CURATED:
        raise ValueError(kind)
    paths = [ROOT/relative for relative in CURATED[kind]]
    interactive = ROOT/'results/interactive'
    if interactive.is_dir():
        paths += sorted(p for p in interactive.glob('*.npz') if p not in paths)
    entries = {}
    for path in paths:
        if not path.is_file():
            continue
        try:
            found, label = _archive_label(path)
        except Exception:
            continue
        if found == kind:
            entries[label] = path
    return entries


def load_solution(path):
    path = Path(path)
    with np.load(path, allow_pickle=False) as z:
        d = {key: z[key] for key in z.files}
    if 'metadata' in d:
        d['metadata'] = json.loads(d['metadata'].item())
        d['metadata']['source'] = str(path)
        return _finish(d)
    if 'path' in d:
        nu=d['path']; M=int(d['M']); N=int(d['N'])
        meta=dict(kind='geodesic', solver='DR', source=str(path), N=N, case=str(d['case'].item()),
                  iterations=int(d['iterations']), residual=float(d['residual'][-1]),
                  upper=float(d['value']), lower=float(d['lower']),
                  relative_gap=float((d['value']-d['lower'])/d['value']),
                  status='Residual tolerance' if d['residual'][-1] <= 1e-12 else 'Saved run reached its iteration cap',
                  representation=('Best checkpoint (smallest action) of the DR run: feasible path, simplex projection '
                                  'plus a uniform mixture of weight 1e-12; not an exact-zero data set.'),
                  validation='Saved floating-point primal-dual gap; no interval enclosure.',
                  parameters=dict(M=M,N=N,beta=float(d['beta']),b=1,cushion=.01,case=str(d['case'].item())))
        indices=np.arange(1,len(d['residual'])+1)
        return _finish(dict(nu=nu,t=np.linspace(0,1,N+1),history=np.c_[indices,np.full(len(indices),np.nan),d['residual']],metadata=meta))
    if 'nus' in d and 'log' in d:
        logs=json.loads(d['log'].item());nu=d['nus']
        if len(nu)!=49 or len(logs)!=48:
            raise ValueError('The saved IPM trajectory is incomplete.')
        meta=dict(kind='jko',solver='IPM',source=str(path),status='Saved 48-step IPM trajectory',
                  parameters=dict(M=nu.shape[1],steps=48,exponent=16,epsilon=.001),
                  steps_completed=48,
                  representation='Spatial refinement only; the baseline time grid is unchanged.',
                  validation='Floating-point acceptance gaps; no interval certificate for this saved trajectory.',
                  step_records=logs)
        return _finish(dict(nu=nu,t=np.r_[0.,np.geomspace(1e-6,1e-2,48)],gap=np.array([r['gap64'] for r in logs]),metadata=meta))
    raise ValueError(f'Unsupported archive: {path}')


def save_solution(result, directory=None):
    directory = Path(directory) if directory else ROOT/'results/interactive'
    directory.mkdir(parents=True,exist_ok=True)
    meta=result['metadata']
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    path=directory/f"{meta['kind']}_{meta['solver'].lower()}_{stamp}_{uuid.uuid4().hex[:8]}.npz"
    np.savez_compressed(path, **{k:v for k,v in result.items() if k!='metadata'},
                        metadata=json.dumps(meta,default=lambda v: v.item() if isinstance(v,np.generic) else str(v)))
    return path


def describe(result):
    """One line that identifies a result: kind, solver, grid, data, status and origin."""
    meta = result['metadata']
    p = meta.get('parameters', {})
    nu, t = result['nu'], result['t']
    if meta['kind'] == 'geodesic':
        size = f"M={nu.shape[1]}, N={len(t)-1}, {meta.get('case', p.get('case', ''))}"
        if p.get('diffusivity') == 'nonnegative':
            size += ', kappa >= 0'
    else:
        size = f"M={nu.shape[1]}, {len(t)-1} of {p.get('steps', len(t)-1)} steps, p={p.get('exponent', '?')}"
    origin = f"saved archive {Path(meta['source']).name}" if meta.get('source') else 'new solve, not saved'
    name = {'geodesic': 'Geodesic', 'jko': 'JKO'}.get(meta['kind'], meta['kind'])
    return f"{name}, {meta.get('solver', '?')}, {size}: {meta.get('status', '')} ({origin})"


def _closed(values):
    """Append the periodic node x = 1 (equal to x = 0) for plotting."""
    return np.concatenate([values, values[..., :1]], axis=-1)


def plot_solution(result, index=None, logarithmic=False, log_decades=None):
    """Overview: density at one time level, the space-time density map, and the minimum.

    On a logarithmic scale, exact zeros are not drawn; they are marked x at the lower edge and
    counted. log_decades limits the logarithmic colour range to that many decades below the
    maximum (None: from the smallest positive value).
    """
    from matplotlib.figure import Figure
    from matplotlib.colors import LogNorm
    nu, t, x = result['nu'], result['t'], result['x']
    kind = result['metadata']['kind']
    if kind == 'jko' and len(t) < 2:
        raise ValueError('This JKO result has no completed step; see its status.')
    index = (int(np.argmin(nu.min(1))) if kind == 'jko' else len(t)//2) if index is None else int(index)
    index = max(0, min(index, len(t)-1))
    fig = Figure(figsize=(14, 4.1), layout='constrained')
    axes = fig.subplots(1, 3)
    xx = np.r_[x, 1.0]
    positive = nu[nu > 0]
    vmax = float(nu.max())
    vmin = float(positive.min()) if positive.size else vmax
    if log_decades:
        vmin = max(vmin, vmax*10.0**(-float(log_decades)))
    curves = [(0, 'initial', '--')] + ([(len(t)-1, 'final', ':')] if kind == 'geodesic' else [])
    curves.append((index, f't = {t[index]:.5g}', '-'))
    zeros = 0
    for j, label, style in curves:
        values = _closed(nu[j])
        if logarithmic:
            masked = np.ma.masked_less_equal(values, 0)
            axes[0].plot(xx, masked, style, label=label, lw=1.6)
            if j == index:
                zeros = int((nu[j] <= 0).sum())
                if zeros:
                    axes[0].plot(xx[:-1][nu[j] <= 0], np.full(zeros, vmin), 'x', color='C3', clip_on=False)
        else:
            axes[0].plot(xx, values, style, label=label, lw=1.6)
    if logarithmic:
        axes[0].set_yscale('log')
        axes[0].set_ylim(vmin, 1.5*vmax)
        axes[0].set_title('Density, log scale' + (f' ({zeros} exact zeros, x)' if zeros else ''))
    else:
        axes[0].set_ylim(0, 1.05*vmax)
        axes[0].set_title('Density at a computed time level')
    axes[0].set(xlabel='x', ylabel='density', xlim=(0, 1))
    axes[0].legend(fontsize=8)
    first = 1 if kind == 'jko' else 0
    values = nu[first:]
    norm = None
    if logarithmic:
        values = np.ma.masked_less_equal(values, 0)
        norm = LogNorm(vmin=vmin, vmax=max(vmax, vmin*1.001), clip=True)
    # Infer cell edges in log time, not arithmetic time: arithmetic edges can
    # become negative on a geometric grid and hide the earliest profiles.
    centers = np.log(t[first:]) if kind == 'jko' else t
    if len(centers) == 1:
        edges = np.array([centers[0]-.5, centers[0]+.5])
    else:
        edges = np.r_[centers[0]-(centers[1]-centers[0])/2,
                      (centers[1:]+centers[:-1])/2,
                      centers[-1]+(centers[-1]-centers[-2])/2]
    if kind == 'jko':
        edges = np.exp(edges)
    # Split the periodic node at x=0 between the two ends of the image.
    xedges = (np.arange(len(x)+2)-.5)/len(x)
    mapped = np.ma.concatenate([values, values[:, :1]], axis=1)
    image = axes[1].pcolormesh(xedges, edges, mapped, shading='flat', cmap='viridis', norm=norm, rasterized=True)
    if kind == 'jko':
        axes[1].set_yscale('log')
    axes[1].set_ylim((t[first], t[-1]) if len(centers) > 1 else (edges[0], edges[-1]))
    axes[1].set(xlabel='x', ylabel='time', title='Density map' + (' (zeros blank)' if logarithmic and (nu <= 0).any() else ''),
                xlim=(0, 1))
    if t[index] > 0 or kind == 'geodesic':
        axes[1].axhline(t[index], color='white', lw=.7)
    fig.colorbar(image, ax=axes[1], label='density')
    minima = nu.min(1)
    if kind == 'jko':
        ratio = minima/minima[0]
        axes[2].semilogx(t[1:], ratio[1:], '-', color='C1')
        axes[2].set_yscale('log')
        if len(t) > 1:
            j = 1+int(np.argmin(ratio[1:]))
            axes[2].plot(t[j], ratio[j], 'o', color='C3')
            axes[2].annotate(f'min {ratio[j]:.3g} at t = {t[j]:.2g}', (t[j], ratio[j]), textcoords='offset points',
                             xytext=(6, 6), fontsize=8)
        axes[2].axhline(1, color='gray', ls='--')
        axes[2].set(ylabel='min density / initial min', title='Minimum over spatial nodes (log scale)')
    else:
        if logarithmic:
            axes[2].semilogy(t, np.ma.masked_less_equal(minima, 0), color='C1')
            title = 'Minimum over spatial nodes'
            if (minima <= 0).any():
                title += f' ({int((minima <= 0).sum())} levels with exact zeros omitted)'
        else:
            axes[2].plot(t, minima, color='C1')
            title = 'Minimum over spatial nodes'
        axes[2].set(ylabel='minimum density', title=title)
    axes[2].set_xlabel('time')
    for ax in axes:
        ax.grid(alpha=.2)
        ax.title.set_fontsize(10)
    fig.suptitle(describe(result), fontsize=10)
    return fig


def movie_fields(result, vacuum=1e-10):
    """Density and diffusivity per movie frame for every result type of the interface.

    Geodesic: one frame per time slab j, at t = (j+1/2)/N, with the midpoint density
    q^j = (nu^j + nu^(j+1))/2 of the evaluation path (feasible_nu when present, else nu) and
    kappa^j = m^j/(h q^j). JKO: frame 0 is the initial density (no kappa); frame k >= 1 is
    the arrival density nu^k with kappa^k = m^k/(tau_k nu^k). kappa is not drawn (NaN) where
    the frame density is below vacuum: there it depends on the floor of the stored path.
    """
    meta = result['metadata']
    kind = meta['kind']
    nu = np.asarray(result['nu'], dtype=float)
    t = np.asarray(result['t'], dtype=float)
    M = nu.shape[1]
    if kind == 'geodesic':
        path = np.asarray(result.get('feasible_nu', nu), dtype=float)
        N = len(path)-1
        if path.shape != nu.shape or N < 1:
            raise ValueError('A geodesic result needs nu (and feasible_nu) of shape (N+1, M), N >= 1.')
        q = 0.5*(path[1:]+path[:-1])
        if not np.all(q > 0):
            raise ValueError('kappa needs a positive evaluation path; this result has zero midpoint densities.')
        if result.get('momentum') is not None:
            m = np.asarray(result['momentum'], dtype=float)
            origin = 'momentum of the solver, from the evaluation path'
        else:
            symbol = _backend('run_newton_benchmark_suite').spatial_symbol('DIFFUSIVE', M, 1.0/M).numpy()
            m = _momentum(path, symbol, q)
            origin = 'least-action momentum reconstructed from the stored path'
        if m.shape != q.shape:
            raise ValueError(f'Momentum shape {m.shape} does not match the midpoint densities {q.shape}.')
        kappa = m*N/q
        density, times = q, 0.5*(t[1:]+t[:-1])
        labels = [f'slab {j+1} of {N}, t = (j+1/2)/N = {times[j]:.4f}' for j in range(N)]
        which = 'feasible_nu' if 'feasible_nu' in result else 'the stored path'
        note = f'density: midpoint density q of {which}; kappa = m/(h q), {origin}'
        reference = dict(initial=path[0], final=path[-1])
    elif kind == 'jko':
        K = len(nu)-1
        if K < 1:
            raise ValueError('This JKO result has no completed step, hence no diffusivity.')
        stored = result.get('kappa')
        if stored is not None and len(stored) == K:
            kappa = np.asarray(stored, dtype=float)
            origin = 'stored kappa of the run'
        else:
            cs = _backend('jko_dr_scaled').c_symbol(M).numpy()
            kappa = np.empty((K, M))
            for k in range(K):
                pair = nu[k:k+2]
                kappa[k] = _momentum(pair, cs, pair[1:])[0]/((t[k+1]-t[k])*nu[k+1])
            origin = 'kappa reconstructed from consecutive densities'
        if kappa.shape != (K, M):
            raise ValueError(f'kappa shape {kappa.shape} does not match {K} steps of M = {M}.')
        kappa = np.vstack([np.full(M, np.nan), kappa])
        density, times = nu, t
        tau = np.diff(t)
        labels = ['t = 0, initial density (kappa is defined from step 1)'] + \
                 [f'step {k+1} of {K}, t = {t[k+1]:.4g}, tau = {tau[k]:.3g}' for k in range(K)]
        note = f'density: arrival density nu^k; kappa = m/(tau nu), {origin}'
        reference = dict(initial=nu[0], final=None)
    else:
        raise ValueError(kind)
    masked = np.isfinite(kappa) & (density < vacuum)
    kappa = np.where(masked, np.nan, kappa)
    return dict(kind=kind, times=times, density=density, kappa=kappa, masked=masked, labels=labels,
                note=note, vacuum=vacuum, title=describe(result), **reference)


def movie_figure(fields, kappa_limits='max', log_decades=None, dpi=100):
    """Figure with three panels and axes fixed over all frames; returns (figure, update).

    update(i) draws frame i. kappa_limits: 'max' (symmetric, 1.05 max|kappa| over all frames),
    'p98' (98th percentile of |kappa| over all frames, the rule of the paper's maps; nodes beyond
    the limits are drawn at the edge as triangles), 'frame' (1.05 max|kappa| of each frame), or
    a positive number.
    """
    from matplotlib.figure import Figure
    import matplotlib as mpl
    density, kappa, kind = fields['density'], fields['kappa'], fields['kind']
    M = density.shape[1]
    xx = np.r_[np.arange(M)/M, 1.0]
    finite = np.abs(kappa[np.isfinite(kappa)])
    frame_max = np.array([np.nanmax(np.abs(r)) if np.isfinite(r).any() else np.nan for r in kappa])
    if isinstance(kappa_limits, (int, float)) and not isinstance(kappa_limits, bool):
        limit, rule = float(kappa_limits), 'fixed'
    elif kappa_limits == 'max':
        limit, rule = 1.05*float(finite.max()) if finite.size else 1.0, '1.05 max over all frames'
    elif kappa_limits == 'p98':
        limit, rule = float(np.percentile(finite, 98)) if finite.size else 1.0, 'P98 over all frames'
    elif kappa_limits == 'frame':
        limit, rule = 1.0, '1.05 max of each frame'
    else:
        raise ValueError("kappa_limits must be 'max', 'p98', 'frame' or a positive number.")
    limit = limit if limit > 0 else 1.0
    positive = density[density > 0]
    top = math.log10(float(density.max()))
    bottom = math.log10(float(positive.min())) if positive.size else top-1
    if log_decades:
        bottom = max(bottom, top-float(log_decades))
    pad = 0.04*max(top-bottom, 1.0)
    low, high = bottom-pad, top+pad
    cmap = mpl.colormaps['RdBu_r']
    # A fixed layout: constrained layout would move the axes when the titles change.
    fig = Figure(figsize=(13, 4.2), dpi=dpi)
    ax = fig.subplots(1, 3)
    fig.subplots_adjust(left=0.05, right=0.99, top=0.80, bottom=0.17, wspace=0.27)
    for name, values, style in (('initial', fields['initial'], '--'), ('final', fields['final'], ':')):
        if values is None:
            continue
        ax[0].plot(xx, _closed(values), style, color='0.55', lw=1, label=name)
        ax[1].plot(xx, np.log10(np.ma.masked_less_equal(_closed(values), 0)), style, color='0.55', lw=1)
    line0, = ax[0].plot(xx, _closed(density[0]), color='C0', lw=1.6, label='this frame')
    line1, = ax[1].plot(xx, _closed(density[0]), color='C0', lw=1.6)
    zeros1, = ax[1].plot([], [], 'x', color='C3', ms=5, clip_on=False)
    line2, = ax[2].plot(xx, _closed(kappa[0]), color='k', lw=1.1)
    masked2, = ax[2].plot([], [], 'x', color='0.5', ms=4)
    over2, = ax[2].plot([], [], '^', color='k', ms=4, clip_on=False)
    under2, = ax[2].plot([], [], 'v', color='k', ms=4, clip_on=False)
    name = r'$\kappa=m/(h\,q)$' if kind == 'geodesic' else r'$\kappa=m/(\tau\,\nu)$'
    ax[0].set(xlim=(-0.01, 1.01), ylim=(0, 1.05*float(density.max())), xlabel='x', ylabel='density',
              title=r'midpoint density $q^j$' if kind == 'geodesic' else r'density $\nu^k$')
    ax[1].set(xlim=(-0.01, 1.01), ylim=(low, high), xlabel='x', ylabel=r'$\log_{10}$ density',
              title=r'$\log_{10}$ density')
    ax[2].set(xlim=(-0.01, 1.01), ylim=(-limit, limit), xlabel='x', ylabel=r'$\kappa$')
    ax[2].axhline(0, color='0.5', lw=0.7)
    ax[0].legend(fontsize=7, loc='upper right')
    for a in ax:
        a.grid(alpha=0.2)
        a.title.set_fontsize(10)
    fig.text(0.5, 0.975, fields['title'], ha='center', va='top', fontsize=10)
    head = fig.text(0.5, 0.915, '', ha='center', va='top', fontsize=10, weight='bold')
    foot = fig.text(0.005, 0.012, '', ha='left', va='bottom', fontsize=8, color='0.3')
    fills = []

    def update(i):
        d, k = _closed(density[i]), _closed(kappa[i])
        bound = limit
        if kappa_limits == 'frame':
            bound = 1.05*frame_max[i] if np.isfinite(frame_max[i]) and frame_max[i] > 0 else 1.0
            ax[2].set_ylim(-bound, bound)
        ax[2].set_title(f'diffusivity {name}, axis $\\pm${bound:.3g}', fontsize=10)
        line0.set_ydata(d)
        line1.set_ydata(np.log10(np.ma.masked_less_equal(d, 0)))
        z = density[i] <= 0
        zeros1.set_data(xx[:-1][z], np.full(z.sum(), low))
        line2.set_ydata(np.clip(k, -bound, bound))
        hidden = fields['masked'][i]
        masked2.set_data(xx[:-1][hidden], np.zeros(hidden.sum()))
        up, down = k[:-1] > bound, k[:-1] < -bound
        over2.set_data(xx[:-1][up], np.full(up.sum(), bound))
        under2.set_data(xx[:-1][down], np.full(down.sum(), -bound))
        while fills:
            fills.pop().remove()
        kc = np.clip(np.nan_to_num(k), -bound, bound)
        fills.append(ax[2].fill_between(xx, 0, kc, where=kc > 0, interpolate=True, color=cmap(0.85), alpha=0.5, lw=0))
        fills.append(ax[2].fill_between(xx, 0, kc, where=kc < 0, interpolate=True, color=cmap(0.15), alpha=0.5, lw=0))
        largest = f'max|kappa| in this frame = {frame_max[i]:.3g}' if np.isfinite(frame_max[i]) else 'no kappa in this frame'
        head.set_text(f'{fields["labels"][i]}    {largest}')
        notes = [fields['note'], f'kappa axis: {rule}', 'no floor, no smoothing']
        if z.any():
            notes.append(f'{int(z.sum())} exact zeros (x on the log panel)')
        if hidden.any():
            notes.append(f'kappa not drawn at {int(hidden.sum())} nodes with density < {fields["vacuum"]:g} (grey x)')
        if up.any() or down.any():
            notes.append(f'{int(up.sum()+down.sum())} nodes beyond the kappa limits (triangles)')
        foot.set_text('; '.join(notes))

    update(0)
    return fig, update


def plot_frame(result, index=0, kappa_limits='max', vacuum=1e-10, log_decades=None):
    """One movie frame as a figure (index: slab for a geodesic, time level for JKO)."""
    fields = movie_fields(result, vacuum)
    fig, update = movie_figure(fields, kappa_limits, log_decades)
    update(max(0, min(int(index), len(fields['times'])-1)))
    return fig


def _frames(fields, every, max_frames):
    """Every 'every'-th frame and the last one, at most max_frames of them; for JKO also the
    frame of the smallest density, which can add one frame."""
    n = len(fields['times'])
    every = max(1, int(every))
    if max_frames:
        every = max(every, math.ceil((n-1)/max(int(max_frames)-1, 1)))
    chosen = set(range(0, n, every)) | {n-1}
    if fields['kind'] == 'jko':
        chosen.add(int(np.argmin(fields['density'].min(1))))   # the frame of the smallest density
    return sorted(chosen)


def write_movie(result, path=None, *, directory=None, fmt='auto', fps=12, every=1, max_frames=None,
                kappa_limits='max', vacuum=1e-10, log_decades=None, dpi=100, progress=None):
    """Write the frames density / log10 density / diffusivity to a new mp4 or gif file.

    fmt 'auto' gives mp4 when ffmpeg is installed, else gif. every keeps one frame in every
    'every', and always the last one; max_frames caps the count (gif default 120, since a gif
    holds all frames in memory); a JKO movie also keeps the frame of the smallest density.
    A new file is never written over an existing one: an existing explicit path raises
    FileExistsError, and automatic names are unique. Default directory: results/interactive/movies.
    progress(i, n) is called after each frame. Returns a dict with path, frames, seconds, bytes.
    """
    from matplotlib import animation
    fields = movie_fields(result, vacuum)
    if fmt == 'auto':
        fmt = Path(path).suffix.lstrip('.').lower() if path else (
            'mp4' if animation.writers.is_available('ffmpeg') else 'gif')
    if fmt not in ('mp4', 'gif'):
        raise ValueError("fmt must be 'mp4', 'gif' or 'auto'.")
    if fmt == 'mp4' and not animation.writers.is_available('ffmpeg'):
        raise RuntimeError('An mp4 file needs ffmpeg on the PATH; use fmt="gif".')
    if max_frames is None and fmt == 'gif':
        max_frames = 120
    frames = _frames(fields, every, max_frames)
    if path is None:
        meta = result['metadata']
        stem = Path(meta['source']).stem if meta.get('source') else f"{meta['kind']}_{meta['solver'].lower()}"
        if meta.get('parameters', {}).get('diffusivity') == 'nonnegative' and not meta.get('source'):
            stem += '_kappa-nonneg'
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        directory = Path(directory) if directory else ROOT/'results/interactive/movies'
        path = directory/f'{stem}_movie_{stamp}_{uuid.uuid4().hex[:8]}.{fmt}'
    path = Path(path)
    if path.exists():
        raise FileExistsError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, update = movie_figure(fields, kappa_limits, log_decades, dpi)
    if fmt == 'mp4':
        # libx264 needs even frame sizes; the pad filter adds at most one pixel.
        writer = animation.FFMpegWriter(fps=fps, codec='libx264', metadata=dict(title=fields['title']),
                                        extra_args=['-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2',
                                                    '-pix_fmt', 'yuv420p', '-crf', '20'])
    else:
        writer = animation.PillowWriter(fps=fps)
    start = time.perf_counter()
    try:
        with writer.saving(fig, str(path), dpi):
            for count, i in enumerate(frames, 1):
                update(i)
                writer.grab_frame()
                if progress:
                    progress(count, len(frames))
    except BaseException:
        if path.exists() and path.stat().st_size == 0:
            path.unlink()
        raise
    return dict(path=path, frames=len(frames), seconds=time.perf_counter()-start, bytes=path.stat().st_size)


def show_movie(path):
    """A display object for a written movie (embedded, so it plays from any folder)."""
    from IPython.display import Image, Video
    path = Path(path)
    if path.suffix == '.gif':
        return Image(filename=str(path))
    return Video(str(path), embed=True, html_attributes='controls loop')


def diagnostics(result):
    """Small, explicit report; preserves the sign of floating-point gaps."""
    m = result['metadata']
    print(describe(result))
    for key in ('representation', 'validation', 'mass_error', 'minimum', 'iterations', 'residual',
                'gradient_inf', 'upper', 'lower', 'relative_gap', 'history_quantity', 'elapsed_seconds'):
        if key in m:
            print(f'{key}: {m[key]}')
    if m.get('kind') == 'jko':
        steps = m.get('parameters', {}).get('steps', '?')
        print(f"steps: {m.get('steps_completed', len(result['t'])-1)} of {steps} completed")
        records = m.get('step_records') or []
        if records and not records[-1].get('accepted', True):
            print('last step:', {k: v for k, v in records[-1].items() if k not in ('attempt_log', 'proximal_checks')})
    if 'gap' in result and len(result['gap']):
        print('Floating-point gap range:', float(np.min(result['gap'])), float(np.max(result['gap'])))
        print('Negative values near roundoff are shown as computed, not clipped.')
    if 'interval_gap' in result and len(result['interval_gap']):
        print('Maximum interval gap upper bound:', float(max(result['interval_gap'])))


class NotebookApp:
    """Panel: saved results, a new solve, a time view, and movie output."""

    def __init__(self, kind, movie_dir=None, example=None):
        import ipywidgets as w
        from IPython.display import display, clear_output
        from matplotlib import animation
        self.kind, self.result, self.unsaved = kind, None, False
        self.movie_dir = Path(movie_dir) if movie_dir else None
        self._display, self._clear = display, clear_output
        geo = kind == 'geodesic'
        wide = {'description_width': '110px'}
        self.header = w.HTML('<b>No result displayed.</b>')
        # Saved results: the list loads the selected archive; no solve starts.
        self.saved = w.Dropdown(options=[('Choose a saved result', None)], description='Saved result',
                                layout=w.Layout(width='900px'), style=wide)
        self.refresh_button = w.Button(description='Refresh list', tooltip='Rescan results/interactive for saved archives.')
        # New solve.
        self.solver = w.Dropdown(options=SOLVERS, value='DR' if geo else 'IPM', description='Solver', style=wide)
        self.family = w.Dropdown(options=[('Peaked', 'peaked'), ('Box', 'creneau'), ('Diffuse', 'diffuse'),
                                          ('Convex order (narrow to wide)', 'convex')] if geo else [2, 4, 8, 16],
                                 value='peaked' if geo else 16, description='Data' if geo else 'Exponent p', style=wide)
        self.M = w.BoundedIntText(value=63 if geo else 128, min=8, max=4096, description='Space M', style=wide)
        self.count = w.BoundedIntText(value=64 if geo else 48, min=2, max=4096,
                                      description='Time cells N' if geo else 'Steps', style=wide)
        self.floor = w.FloatText(value=.01 if geo else .001, description='Cushion' if geo else 'Epsilon', style=wide)
        self.first = w.FloatText(value=1e-6, description='First time', style=wide)
        self.end = w.FloatText(value=1e-2, description='Final time', style=wide)
        self.interval = w.Checkbox(value=False, description='Interval validation (IPM)')
        self.solver_note = w.HTML()
        defaults = GEO_DEFAULTS if geo else JKO_DEFAULTS
        self.fields = {}
        for key in sorted({k for group in SOLVER_PARAMETERS[kind].values() for k in group} | {'threads'}):
            value = defaults[key]
            if key == 'diffusivity':
                self.fields[key] = w.Dropdown(options=[('signed (paper problem)', 'signed'),
                                                       ('nonnegative: m >= 0, kappa >= 0', 'nonnegative')],
                                              value=value, description=key, tooltip=PARAMETER_HELP[key],
                                              style={'description_width': '120px'})
                continue
            make = w.IntText if isinstance(value, int) else w.FloatText
            self.fields[key] = make(value=value, description=key, tooltip=PARAMETER_HELP[key],
                                    style={'description_width': '120px'})
        self.parameter_box = w.VBox()
        parameters = w.Accordion(children=[self.parameter_box], titles=('Parameters of the selected solver',))
        self.run_button = w.Button(description='Solve', button_style='primary', layout=w.Layout(width='160px'))
        self.save_button = w.Button(description='Save this result', disabled=True,
                                    tooltip='Write the displayed new result to results/interactive/.')
        self.progress = w.IntProgress(value=0, min=0, max=1, layout=w.Layout(width='300px', visibility='hidden'))
        self.log_out = w.Output()
        log = w.Accordion(children=[self.log_out], titles=('Solver log',))
        data_rows = [w.HBox([self.solver, self.family]), w.HBox([self.M, self.count, self.floor])]
        if not geo:
            data_rows.append(w.HBox([self.first, self.end, self.interval]))
        solve_tab = w.VBox(data_rows + [self.solver_note, parameters,
                                        w.HBox([self.run_button, self.save_button, self.progress]), log])
        saved_tab = w.VBox([w.HBox([self.saved, self.refresh_button])])
        tabs = w.Tab(children=[saved_tab, solve_tab], titles=('Saved results', 'New solve'))
        self.out = w.Output()
        # View of the displayed result.
        self.time = w.IntSlider(min=0, max=1, value=0, description='Time level', continuous_update=False,
                                disabled=True, style=wide, layout=w.Layout(width='520px'))
        self.time_label = w.HTML()
        self.view = w.ToggleButtons(options=['Overview', 'Movie frame'], value='Overview',
                                    tooltips=['Profile, density map and minimum',
                                              'The three movie panels: density, log10 density, diffusivity'])
        self.log = w.Checkbox(value=False, description='Log density scale')
        self.decades = w.BoundedIntText(value=0, min=0, max=320, description='Log decades (0: all)',
                                        style={'description_width': '140px'}, layout=w.Layout(width='220px'))
        self.plot_out = w.Output()
        # Movie.
        formats = ['mp4', 'gif'] if animation.writers.is_available('ffmpeg') else ['gif']
        self.movie_format = w.ToggleButtons(options=formats, value=formats[0], description='Movie',
                                            style={'button_width': '60px'})
        self.fps = w.BoundedIntText(value=12, min=1, max=60, description='Frames/s', layout=w.Layout(width='170px'))
        self.every = w.BoundedIntText(value=1, min=1, max=10000, description='Every', layout=w.Layout(width='170px'),
                                      tooltip='Keep one frame in every n.')
        self.limits = w.Dropdown(options=[('kappa axis: max over frames', 'max'), ('kappa axis: P98 (paper maps)', 'p98'),
                                          ('kappa axis: per frame', 'frame')], value='max', layout=w.Layout(width='260px'))
        self.movie_button = w.Button(description='Write movie', disabled=True,
                                     tooltip='Write density, log10 density and diffusivity frames to a new file.')
        self.movie_progress = w.IntProgress(value=0, min=0, max=1, layout=w.Layout(width='200px', visibility='hidden'))
        self.movie_out = w.Output()
        movie_rows = w.VBox([w.HBox([self.movie_format, self.fps, self.every]),
                             w.HBox([self.limits, self.movie_button, self.movie_progress]), self.movie_out])
        self.widget = w.VBox([self.header, tabs, self.out,
                              w.HBox([self.time, self.time_label]),
                              w.HBox([self.view, self.log, self.decades]),
                              self.plot_out, movie_rows])
        self.run_button.on_click(self._run)
        self.save_button.on_click(self._save)
        self.refresh_button.on_click(lambda _: self._refresh())
        self.movie_button.on_click(self._movie)
        self.saved.observe(self._load, names='value')
        for control in (self.time, self.log, self.decades, self.view, self.limits):
            control.observe(self._plot, names='value')
        self.solver.observe(self._method, names='value')
        self._method(None)
        self._refresh(select=example)

    def _refresh(self, select=None):
        """Rescan the saved archives; select (and load) 'select': a label, a path, or 'first'."""
        entries = saved_solutions(self.kind)
        self.saved.unobserve(self._load, names='value')
        current = self.saved.value
        self.saved.options = [('Choose a saved result', None)] + list(entries.items())
        self.saved.value = current if current in entries.values() else None
        self.saved.observe(self._load, names='value')
        if select == 'first':
            select = next(iter(entries), None)
            if select is None:
                with self.out:
                    print('No saved result is installed. Use the tab New solve.')
        if select is not None:
            if not isinstance(select, str) or select not in entries:
                select = Path(select).resolve() if not isinstance(select, str) or Path(select).exists() else select
            target = entries.get(select, select if select in entries.values() else None)
            if target is None:
                with self.out:
                    print(f'No saved result {select!r}.')
            else:
                self.saved.value = target

    def _method(self, _):
        solver = self.solver.value
        keys = list(SOLVER_PARAMETERS[self.kind][solver]) + ['threads']
        self.parameter_box.children = [self.fields[k] for k in keys]
        if self.kind == 'jko':
            self.interval.disabled = solver != 'IPM'
            if self.interval.disabled:
                self.interval.value = False
        notes = {('geodesic', 'IPM'): 'IPM needs an odd M.',
                 ('geodesic', 'DR'): 'DR displays its proximal density; exact zeros can occur.',
                 ('geodesic', 'NK'): 'NK: legacy Newton-Krylov method; positive softmax density.',
                 ('jko', 'NK'): 'NK: legacy Newton-Krylov method.'}
        self.solver_note.value = f'<i>{notes.get((self.kind, solver), "")}</i>'

    def show(self, result):
        """Display any result in the panel (for example one computed in a script)."""
        self._set(result, unsaved='source' not in result['metadata'])

    def _set(self, result, unsaved):
        self.result, self.unsaved = result, unsaved
        self.header.value = f'<b>Displayed:</b> {describe(result)}'
        self.time.unobserve(self._plot, names='value')
        self.time.max = len(result['t'])-1
        self.time.value = int(np.argmin(result['nu'].min(1))) if self.kind == 'jko' else self.time.max//2
        self.time.disabled = False
        self.time.observe(self._plot, names='value')
        self.save_button.disabled = not unsaved
        self.movie_button.disabled = False
        self._plot(None)

    def _run(self, _):
        p = {k: field.value for k, field in self.fields.items()}
        p['M'] = self.M.value
        if self.kind == 'geodesic':
            p.update(N=self.count.value, case=self.family.value, cushion=self.floor.value)
        else:
            p.update(steps=self.count.value, exponent=self.family.value, epsilon=self.floor.value,
                     t_first=self.first.value, t_end=self.end.value, interval=self.interval.value)
        solver = self.solver.value
        self.run_button.disabled = True
        bar = self.progress
        bar.layout.visibility = 'visible'
        bar.value, bar.max = 0, p['dr_maxit'] if self.kind == 'geodesic' else p['steps']
        bar.description = solver
        log = io.StringIO()
        with self.out:
            self._clear(wait=True)
            print(f'Solving the {self.kind} problem with {solver}, M={p["M"]} ...', flush=True)
            try:
                with contextlib.redirect_stdout(log):
                    if self.kind == 'geodesic':
                        progress = (lambda k, total, rel: setattr(bar, 'value', k)) if solver == 'DR' else None
                        result = run_geodesic(solver, progress=progress, **p)
                    else:
                        result = run_jko(solver, progress=lambda k, total, row: setattr(bar, 'value', k), **p)
                self._clear(wait=True)
                diagnostics(result)
                self._set(result, unsaved=True)
            except Exception as exc:
                print(f'{type(exc).__name__}: {exc}')
                print('The displayed result, if any, is unchanged. Correct the parameters and solve again.')
            finally:
                self.run_button.disabled = False
                bar.layout.visibility = 'hidden'
        with self.log_out:
            self._clear(wait=True)
            print(log.getvalue() or 'The solver printed nothing.')

    def _load(self, _):
        if self.saved.value is None:
            return
        with self.out:
            self._clear(wait=True)
            try:
                result = load_solution(self.saved.value)
                diagnostics(result)
                self._set(result, unsaved=False)
            except Exception as exc:
                print(f'{type(exc).__name__}: {exc}')

    def _save(self, _):
        with self.out:
            try:
                path = save_solution(self.result)
                print('Saved:', path)
                self.save_button.disabled = True
                self.result['metadata']['source'] = str(path)
                self.unsaved = False
                self.header.value = f'<b>Displayed:</b> {describe(self.result)}'
                self._refresh()
            except Exception as exc:
                print(f'{type(exc).__name__}: {exc}')

    def _level_text(self, i):
        t = self.result['t']
        if self.kind == 'geodesic':
            return f't = {t[i]:.4f} (level {i} of {len(t)-1})'
        tau = f', tau = {t[i]-t[i-1]:.3g}' if i > 0 else ''
        return f't = {t[i]:.4g} (level {i} of {len(t)-1}{tau})'

    def _plot(self, _):
        if self.result is None:
            return
        i = self.time.value
        self.time_label.value = self._level_text(i)
        decades = self.decades.value or None
        with self.plot_out:
            self._clear(wait=True)
            try:
                if self.view.value == 'Overview':
                    fig = plot_solution(self.result, i, self.log.value, decades)
                else:
                    # A geodesic frame is a time slab: level i shows the slab that starts at level i.
                    frame = min(i, len(self.result['t'])-2) if self.kind == 'geodesic' else i
                    fig = plot_frame(self.result, frame, self.limits.value, log_decades=decades)
                self._display(fig)
            except Exception as exc:
                print(f'{type(exc).__name__}: {exc}')

    def _movie(self, _):
        if self.result is None:
            return
        self.movie_button.disabled = True
        bar = self.movie_progress
        bar.layout.visibility = 'visible'
        bar.value = 0

        def progress(i, n):
            bar.max, bar.value = n, i

        with self.movie_out:
            self._clear(wait=True)
            try:
                info = write_movie(self.result, directory=self.movie_dir, fmt=self.movie_format.value,
                                   fps=self.fps.value, every=self.every.value, kappa_limits=self.limits.value,
                                   log_decades=self.decades.value or None, progress=progress)
                print(f"Wrote {info['path']} ({info['frames']} frames, {info['bytes']/1e6:.2f} MB, {info['seconds']:.1f} s)")
                self._display(show_movie(info['path']))
            except Exception as exc:
                print(f'{type(exc).__name__}: {exc}')
            finally:
                self.movie_button.disabled = False
                bar.layout.visibility = 'hidden'


def notebook_app(kind, movie_dir=None, example='first'):
    """The panel for kind 'geodesic' or 'jko'.

    movie_dir: folder of the movies (default results/interactive/movies). example: label or path
    of a saved result to display at start, 'first' for the first saved result, None for none.
    """
    if kind not in ('geodesic', 'jko'):
        raise ValueError(kind)
    return NotebookApp(kind, movie_dir, example)
