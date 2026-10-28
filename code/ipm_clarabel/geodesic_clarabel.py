#!/usr/bin/env python3
"""The grid geodesic problem as a second-order cone program, solved by Clarabel.

Problem: case (a) of the Definition "Grid problem" (paper, s4_space.tex).  Grid of M points
(M odd), dx = 1/M, N time cells, h = 1/N.  Given endpoint densities nu^0, nu^N (unit mass for
<f,g> = dx sum_i f_i g_i), find interior densities nu^1..nu^{N-1} >= 0 of unit mass and momenta
m^0..m^{N-1} that minimize

    G = sum_j (1/h) dx sum_i (m^j_i)^2 / (2 omega^j_i),   omega^j = (nu^j + nu^{j+1}) / 2,

subject to L m^j = nu^{j+1} - nu^j.  The operator L is the one of the reference code.
run_newton_benchmark_suite.spatial_symbol returns the half-spectrum symbol of C_code, the inverse
of L_code on mean-free functions: 1/(2 pi k)^2 ('DIFFUSIVE') or 1/(2 pi i k) ('W2').  Hence
L_code = -d_xx or d_x, the negatives of the paper's L = d_xx and L = -d_x, and C_code = -C_paper.
The value is unchanged, because m -> -m maps one constraint onto the other and a(w, -m) = a(w, m).

Conic form (native Clarabel: min q'x s.t. A x + s = b, s in K).  Variables, in this order:

    nu   interior densities, (N-1) x M
    mu   scaled momenta mu^j = m^j / h, N x M
    tau  epigraph variables, N x M, with 2 omega^j_i tau^j_i >= (mu^j_i)^2
    c    one free constant per cell, N

Objective q'x = sum tau, so that G = h dx sum tau.

Constraints:
  * zero cone, form 'C' (default): mu^j - (1/h) C (nu^{j+1} - nu^j) - c^j 1 = 0 (N M rows) and
    dx sum_i nu^j_i = 1 (N-1 rows).  Since ker L = span{1} and the range of L is the mean-free
    functions, this is equivalent to L m^j = nu^{j+1} - nu^j: the Fourier modes k != 0 of the
    constraint are imposed through C, the mode k = 0 (the mean of nu^{j+1} - nu^j) through the
    unit masses.  The rows have full rank (identity in mu, disjoint mass rows); no row is removed.
  * zero cone, form 'L': L mu^j - (1/h)(nu^{j+1} - nu^j) = 0 (N M rows), no variable c.  Summing
    all rows against the constant vector gives a combination that is zero in the variables, so
    the system has rank N M - 1; the last row of the last cell is removed.
  * nonnegative cone: nu >= 0 ((N-1) M rows), unless nonneg=False.
  * N M second-order cones of dimension 3: ((omega + tau)/sqrt2, (omega - tau)/sqrt2, mu), whose
    membership is omega + tau >= 0 and 2 omega tau >= mu^2, i.e. omega, tau >= 0 and the epigraph.

Bracket [D, J] of the optimal value G_* (function analyse).
  * Upper bound J.  Clarabel's primal x satisfies nu >= 0 only up to the primal residual: under
    vacuum it can hold densities of order -1e-10 to -1e-7.  Clipping them at 0 can create midpoints
    with omega = 0 and a nonzero momentum, where the true value is +inf.  We therefore evaluate
    several candidate paths (function upper_bound_candidates):
      'clip'        x clipped at 0, each interior density rescaled to unit mass;
      'mix_uniform' (1 - e) clip + e 1, rescaled (the uniform density 1 has unit mass);
      'mix_linear'  (1 - e) clip + e lin, rescaled, lin^j = (1 - j/N) nu^0 + (j/N) nu^N (the
                    linear interpolation of the endpoints; used only when it is > 0 everywhere,
                    which fails with exact vacuum, cushion = 0);
      'slack'       Clarabel's slack s of the cone nu >= 0, which is strictly positive (an
                    interior iterate), rescaled.
    For the two mixtures, e is chosen by a search over the grid e = 10^(-k/2), k = 32, ..., 8
    (1e-16 to 1e-4): small e leaves midpoints where omega is tiny but the momentum is not, large
    e moves the whole path; in every run we checked, the bracket is a smooth function of e with
    one minimum.  Each
    candidate is evaluated by exact_value: the momenta are recomputed from the densities,
    m^j = C (nu^{j+1} - nu^j) + c^j 1 with the optimal constant c^j, and J = sum_j (dx/2h)
    sum_i (m^j_i)^2 / omega^j_i (the formula of proximal_dr_scaled.reduced_action, without its
    clamp omega >= 1e-14; a path with min omega <= 0 gets +inf).  J is the smallest value.
    Why J >= G_*.  Let nu~ be any candidate.  Its endpoints are nu^0 and nu^N, and each interior
    density nu~^j is >= 0 with unit mass dx sum_i nu~^j_i = 1 (a clipped density, the uniform
    density, lin^j and the slack are >= 0 with unit mass after rescaling, and a convex combination
    of two such densities is again one).  Hence nu~^{j+1} - nu~^j has mean zero, it lies in the
    range of L, and the momenta above satisfy L m^j = L C (nu~^{j+1} - nu~^j) = nu~^{j+1} - nu~^j
    (C is the inverse of L on mean-free functions; the constant c^j is in ker L).  So (nu~, m) is
    feasible for the grid problem, and G_* <= G(nu~, m) = J(nu~).  For the mixtures,
    nu~^j >= e 1 > 0 (or >= e lin^j > 0) for 1 <= j <= N-1; every midpoint omega^j contains at
    least one interior density (N >= 2), so omega^j > 0 everywhere and J(nu~) is finite.  The
    minimum of finitely many upper bounds is an upper bound.  This holds whatever Clarabel
    returns: no property of x (sign, residual, status) is used.
  * Rounding.  "Rigorous" means: rigorous up to float64 rounding.  After rescaling, the masses
    equal 1 to about 1e-16, and J and D are evaluated in float64 without interval arithmetic.
  * Lower bound D.  The hard dual function D(chi) of the paper (Proposition "Certificate for
    geodesics", exact minimum over i, no smoothing), evaluated by proximal_dr_scaled.certify with
    an empty smoothing schedule.  Weak duality gives D(chi) <= G_* for EVERY chi, so the bound
    needs neither exact dual feasibility nor the cone multipliers.  The seed is psi = L^* chi =
    z_eq, Clarabel's multipliers of the zero-cone rows mu^j - (1/h) C Delta nu^j - c^j 1 = 0
    (form 'L': psi^j = L^T z_eq^j).  At an exact KKT point z_eq^j = -mu^j/omega^j = -kappa^j, the
    paper's seed (kappa = m/(h omega)); at Clarabel's computed point the two differ near vacuum,
    and the tight bound comes from z_eq, not from -kappa.  analyse also reports D at -kappa.
  * Rounding check.  For M <= 1023 analyse recomputes J and D in long double (np.longdouble,
    80-bit on x86) with an independent dense C (closed form, angles reduced mod M) and reports the
    differences, to bound the rounding error of the bracket.  Measured: at most 3.1e-14 relative
    on the 98 records of results/geodesic_runs and results/geodesic_stress.json, at least 40
    times below the smallest bracket (1.2e-12).

Run with:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 ...  (Clarabel 0.11.1, CVXPY 1.7.5).
"""

from __future__ import annotations

import math
import os
import sys
import time
from pathlib import Path

import numpy as np
import scipy.sparse as sp

HERE = Path(__file__).resolve().parent
NOTEBOOK = HERE.parent / "notebook"
RESULTS = HERE.parent / "results"
if str(NOTEBOOK) not in sys.path:
    sys.path.insert(0, str(NOTEBOOK))

import clarabel  # noqa: E402

METRIC_CODE = {"diffusive": "DIFFUSIVE", "w2": "W2", "DIFFUSIVE": "DIFFUSIVE", "W2": "W2"}


def _ref():
    """The reference modules (imported lazily: they import torch and matplotlib)."""
    import torch
    torch.set_num_threads(min(8, int(os.environ.get("OMP_NUM_THREADS", "1"))))
    import run_newton_benchmark_suite as rs
    import proximal_dr_scaled as pds
    return torch, rs, pds


# ----------------------------------------------------------------------------------- data

def symbol_c(metric: str, M: int) -> np.ndarray:
    """Half-spectrum (rfft) symbol of C = L^{-1} on mean-free functions, from the reference code."""
    torch, rs, _ = _ref()
    return rs.spatial_symbol(METRIC_CODE[metric], M, 1.0 / M).numpy()


def circulant_from_symbol(sym: np.ndarray, M: int) -> np.ndarray:
    """Dense matrix of f -> irfft(sym * rfft(f)); column l is the image of e_l."""
    return np.fft.irfft(sym[:, None] * np.fft.rfft(np.eye(M), axis=0), n=M, axis=0)


def c_matrix(metric: str, M: int) -> np.ndarray:
    return circulant_from_symbol(symbol_c(metric, M), M)


def l_matrix(metric: str, M: int) -> np.ndarray:
    sym = symbol_c(metric, M)
    inv = np.zeros_like(sym)
    inv[1:] = 1.0 / sym[1:]
    return circulant_from_symbol(inv, M)


def endpoint_data(case: str, M: int, cushion: float = 1.0e-2):
    """nu^0, nu^N of the reference code (run_newton_benchmark_suite.endpoints)."""
    torch, rs, _ = _ref()
    dx = 1.0 / M
    grid = torch.arange(M, dtype=torch.float64) * dx
    a, b = rs.endpoints(case, grid, dx, cushion)
    return a.numpy().copy(), b.numpy().copy()


# ------------------------------------------------------------------------------- assembly

def build(metric: str, case: str, M: int, N: int, cushion: float = 1.0e-2,
          form: str = "C", nonneg: bool = True, endpoints=None) -> dict:
    """Assemble (P, q, A, b, cones) of the SOCP.  Vectorized: no Python loop over grid values."""
    if M % 2 == 0:
        raise ValueError("M must be odd")
    if N < 2:
        raise ValueError("N >= 2 (at least one interior density)")
    t0 = time.perf_counter()
    dx, h = 1.0 / M, 1.0 / N
    nu0, nuN = endpoint_data(case, M, cushion) if endpoints is None else endpoints
    nI = N - 1                       # interior densities
    n_nu, n_mu, n_tau = nI * M, N * M, N * M
    n_c = N if form == "C" else 0
    off_nu, off_mu, off_tau, off_c = 0, n_nu, n_nu + n_mu, n_nu + n_mu + n_tau
    n = off_c + n_c

    # D (N x (N-1)): row j has -1 on nu^{j+1} (column j, j <= N-2) and +1 on nu^j (column j-1).
    jj = np.arange(N)
    rows = np.concatenate([jj[:N - 1], jj[1:]])
    cols = np.concatenate([jj[:N - 1], jj[1:] - 1])
    vals = np.concatenate([-np.ones(N - 1), np.ones(N - 1)])
    D = sp.csr_matrix((vals, (rows, cols)), shape=(N, nI))

    blocks = []
    rhs = []
    if form == "C":
        C = c_matrix(metric, M)
        eq_nu = sp.kron(D, sp.csr_matrix(C / h))                    # -(1/h) C nu^{j+1} + (1/h) C nu^j
        eq_mu = sp.identity(N * M, format="csr")
        eq_tau = sp.csr_matrix((N * M, n_tau))
        eq_c = -sp.kron(sp.identity(N), sp.csr_matrix(np.ones((M, 1))))
        A_eq = sp.hstack([eq_nu, eq_mu, eq_tau, eq_c], format="csr")
        b_eq = np.zeros((N, M))
        b_eq[0] -= C @ nu0 / h
        b_eq[N - 1] += C @ nuN / h
        b_eq = b_eq.ravel()
        mass = sp.hstack([dx * sp.kron(sp.identity(nI), sp.csr_matrix(np.ones((1, M)))),
                          sp.csr_matrix((nI, n - n_nu))], format="csr")
        A_zero = sp.vstack([A_eq, mass], format="csr")
        b_zero = np.concatenate([b_eq, np.ones(nI)])
        n_eq_rows = N * M
    elif form == "L":
        L = l_matrix(metric, M)
        eq_nu = sp.kron(D, sp.identity(M) / h)                      # -(1/h)(nu^{j+1} - nu^j)
        eq_mu = sp.kron(sp.identity(N), sp.csr_matrix(L))
        eq_tau = sp.csr_matrix((N * M, n_tau))
        A_eq = sp.hstack([eq_nu, eq_mu, eq_tau], format="csr")
        b_eq = np.zeros((N, M))
        b_eq[0] -= nu0 / h
        b_eq[N - 1] += nuN / h
        b_eq = b_eq.ravel()
        keep = np.arange(N * M - 1)                                  # drop one redundant row
        A_zero, b_zero = A_eq[keep], b_eq[keep]
        n_eq_rows = N * M - 1
    else:
        raise ValueError(form)
    blocks.append(A_zero)
    rhs.append(b_zero)
    cones = [clarabel.ZeroConeT(A_zero.shape[0])]

    if nonneg:
        A_nn = sp.hstack([-sp.identity(n_nu), sp.csr_matrix((n_nu, n - n_nu))], format="csr")
        blocks.append(A_nn)
        rhs.append(np.zeros(n_nu))
        cones.append(clarabel.NonnegativeConeT(n_nu))

    # Second-order cones, one per (j, i): rows 3p, 3p+1, 3p+2 with p = j M + i.
    p = np.arange(N * M)
    j_of_p, i_of_p = p // M, p % M
    r2 = 1.0 / math.sqrt(2.0)
    R, Cc, V = [], [], []
    # tau
    R += [3 * p, 3 * p + 1]
    Cc += [off_tau + p, off_tau + p]
    V += [np.full(p.size, -r2), np.full(p.size, r2)]
    # mu
    R += [3 * p + 2]
    Cc += [off_mu + p]
    V += [np.full(p.size, -1.0)]
    # nu^j (j >= 1) and nu^{j+1} (j + 1 <= N - 1) enter omega^j with weight 1/2
    for sel, kk in ((j_of_p >= 1, j_of_p - 1), (j_of_p + 1 <= N - 1, j_of_p)):
        ps, col = p[sel], off_nu + kk[sel] * M + i_of_p[sel]
        R += [3 * ps, 3 * ps + 1]
        Cc += [col, col]
        V += [np.full(ps.size, -0.5 * r2), np.full(ps.size, -0.5 * r2)]
    A_soc = sp.csr_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(Cc))),
                          shape=(3 * N * M, n))
    omega_const = np.zeros((N, M))
    omega_const[0] += 0.5 * nu0
    omega_const[N - 1] += 0.5 * nuN
    b_soc = np.zeros((N * M, 3))
    b_soc[:, 0] = r2 * omega_const.ravel()
    b_soc[:, 1] = r2 * omega_const.ravel()
    blocks.append(A_soc)
    rhs.append(b_soc.ravel())
    cones += [clarabel.SecondOrderConeT(3)] * (N * M)

    A = sp.vstack(blocks, format="csc")
    b = np.concatenate(rhs)
    q = np.zeros(n)
    q[off_tau:off_tau + n_tau] = 1.0
    P = sp.csc_matrix((n, n))
    return dict(metric=METRIC_CODE[metric], case=case, M=M, N=N, dx=dx, h=h, cushion=cushion,
                form=form, nonneg=nonneg, nu0=nu0, nuN=nuN, P=P, q=q, A=A, b=b, cones=cones,
                n=n, n_eq_rows=n_eq_rows, off=dict(nu=off_nu, mu=off_mu, tau=off_tau, c=off_c),
                build_seconds=time.perf_counter() - t0)


# ---------------------------------------------------------------------------------- solve

def settings(tol: float = 1.0e-10, method: str = "qdldl", threads: int = 1, max_iter: int = 400,
             verbose: bool = False, time_limit: float = 550.0, equilibrate: bool = False, **extra):
    """Clarabel settings.  Ruiz equilibration is OFF by default: with it and the other settings
    at Clarabel's defaults, the three diffusive problems at M=63, N=64 stop after 14-15
    iterations with status AlmostSolved (brackets 1e-4 to 4e-4), while without it all six reach
    Solved at 1e-10.  Equilibration works when combined with static_regularization_constant=1e-7
    and tight iterative refinement (run_geodesic_stress.ROBUST): all six Solved, and the best
    bracket for the -d_x box with exact vacuum (cushion 0)."""
    s = clarabel.DefaultSettings()
    s.verbose = verbose
    s.equilibrate_enable = equilibrate
    s.tol_gap_abs = tol
    s.tol_gap_rel = tol
    s.tol_feas = tol
    s.max_iter = max_iter
    s.direct_solve_method = method
    s.max_threads = threads
    s.time_limit = time_limit
    for key, value in extra.items():
        setattr(s, key, value)
    return s


def solve(prob: dict, **kw) -> dict:
    """Solve; return the raw solution arrays, Clarabel's info and the wall times."""
    s = settings(**kw)
    t0 = time.perf_counter()
    solver = clarabel.DefaultSolver(prob["P"], prob["q"], prob["A"], prob["b"], prob["cones"], s)
    t1 = time.perf_counter()
    sol = solver.solve()
    t2 = time.perf_counter()
    info = solver.get_info()
    lin = info.linsolver
    return dict(
        status=str(sol.status), iterations=int(sol.iterations),
        setup_seconds=t1 - t0, solve_seconds=t2 - t1, wall_seconds=t2 - t0,
        clarabel_solve_time=float(sol.solve_time),
        x=np.asarray(sol.x), z=np.asarray(sol.z), s=np.asarray(sol.s),
        obj_primal=float(sol.obj_val), obj_dual=float(sol.obj_val_dual),
        r_prim=float(sol.r_prim), r_dual=float(sol.r_dual),
        gap_abs=float(info.gap_abs), gap_rel=float(info.gap_rel), mu=float(info.mu),
        res_primal=float(info.res_primal), res_dual=float(info.res_dual),
        linsolver=str(lin.name), threads=int(lin.threads), nnzA=int(lin.nnzA), nnzL=int(lin.nnzL),
    )


def unpack(prob: dict, x: np.ndarray, z: np.ndarray, s: np.ndarray | None = None) -> dict:
    """Densities (N+1) x M, scaled momenta, epigraph, the seed psi = L^* chi = z_eq, and (when
    s is given and nu >= 0 is imposed) the slack of the cone nu >= 0, (N-1) x M."""
    M, N = prob["M"], prob["N"]
    o = prob["off"]
    nu = x[o["nu"]:o["mu"]].reshape(N - 1, M)
    mu = x[o["mu"]:o["tau"]].reshape(N, M)
    tau = x[o["tau"]:o["tau"] + N * M].reshape(N, M)
    path = np.vstack([prob["nu0"][None], nu, prob["nuN"][None]])
    z_eq = np.zeros(N * M)
    z_eq[:prob["n_eq_rows"]] = z[:prob["n_eq_rows"]]
    z_eq = z_eq.reshape(N, M)
    if prob["form"] == "C":
        psi = z_eq
    else:
        L = l_matrix(prob["metric"], M)
        psi = z_eq @ L                       # rows: (L^T z^j)^T
    out = dict(path=path, mu=mu, tau=tau, psi=psi, slack=None)
    if s is not None and prob["nonneg"]:
        n_zero = prob["n_eq_rows"] + (N - 1 if prob["form"] == "C" else 0)
        out["slack"] = s[n_zero:n_zero + (N - 1) * M].reshape(N - 1, M).copy()
    return out


# ------------------------------------------------------------------------- evaluation

def unit_mass(path: np.ndarray, dx: float) -> np.ndarray:
    """Rescale the interior densities to unit mass (endpoints unchanged)."""
    out = path.copy()
    out[1:-1] = out[1:-1] / (out[1:-1].sum(axis=1, keepdims=True) * dx)
    return out


def clip_path(path: np.ndarray, dx: float) -> np.ndarray:
    """Interior densities clipped at 0, then rescaled to unit mass.  Under vacuum this can create
    midpoints with omega = 0 (value +inf): use upper_bound_candidates, not this path alone."""
    out = path.copy()
    out[1:-1] = np.clip(out[1:-1], 0.0, None)
    return unit_mass(out, dx)


# Kept for the old callers (crosscheck_cvxpy.py, run_geodesic_clarabel.py of the first version).
feasible_path = clip_path


def exact_value(path: np.ndarray, metric: str, sym: np.ndarray | None = None,
                require_nonneg: bool = True) -> tuple[float, float]:
    """J(nu) = min over the momenta of G, for a path with nonnegative densities, and min omega.

    The momenta that satisfy L m^j = Delta nu^j are m^j = C Delta nu^j + c^j 1 (ker L = span{1});
    the best constant is c^j = -sum(z/omega)/sum(1/omega) with z = C Delta nu^j, and
    J = (dx/2h) sum (z + c)^2 / omega.  Same formula as proximal_dr_scaled.reduced_action, but
    with NO clamp of omega.  If min omega <= 0, J = +inf is returned.  This is conservative: the
    true value is finite only if z^j is constant on the zero set of omega^j (then c^j can cancel
    it), which is exceptional; +inf is always a valid upper bound.  With require_nonneg (the
    default) a path with a negative density is infeasible and also gets +inf; the relaxed problem
    passes False."""
    N, M = path.shape[0] - 1, path.shape[1]
    if require_nonneg and np.any(path[1:-1] < 0.0):
        return math.inf, float(np.min(0.5 * (path[1:] + path[:-1])))
    sym = symbol_c(metric, M) if sym is None else sym
    omega = 0.5 * (path[1:] + path[:-1])
    om_min = float(omega.min())
    if not om_min > 0.0:
        return math.inf, om_min
    z = np.fft.irfft(sym[None] * np.fft.rfft(path[1:] - path[:-1], axis=1), n=M, axis=1)
    inv = 1.0 / omega
    c = -(z * inv).sum(axis=1, keepdims=True) / inv.sum(axis=1, keepdims=True)
    value = 0.5 * (1.0 / M) * N * float(((z + c) ** 2 * inv).sum())
    return (value if math.isfinite(value) else math.inf), om_min


MIX_GRID = tuple(10.0 ** (-k / 2.0) for k in range(32, 7, -1))      # 1e-16 ... 1e-4


def positive_bases(prob: dict) -> dict:
    """Strictly positive feasible paths used as mixing targets: the uniform density, and the
    linear interpolation of the endpoints when it is > 0 at every interior point."""
    N = prob["N"]
    uni = np.ones((N + 1, prob["M"]))
    uni[0], uni[-1] = prob["nu0"], prob["nuN"]
    out = {"uniform": uni}
    t = (np.arange(N + 1) / N)[:, None]
    lin = (1.0 - t) * prob["nu0"][None] + t * prob["nuN"][None]      # rows 0 and N: the endpoints
    if np.all(lin[1:-1] > 0.0):
        out["linear"] = unit_mass(lin, prob["dx"])
    return out


def mix(clip: np.ndarray, base: np.ndarray, e: float, dx: float) -> np.ndarray:
    """(1 - e) clip + e base on the interior densities, rescaled to unit mass."""
    out = clip.copy()
    out[1:-1] = (1.0 - e) * clip[1:-1] + e * base[1:-1]
    return unit_mass(out, dx)


def upper_bound_candidates(prob: dict, u: dict, sym: np.ndarray) -> tuple[dict, dict]:
    """Feasible candidate paths (nonnegative densities of unit mass) and the eps searches.
    See the module docstring.  Returns (paths, searches): searches[base] lists (e, J(e))."""
    dx, metric = prob["dx"], prob["metric"]
    cands, searches = {}, {}
    if not prob["nonneg"]:
        # Relaxed problem (only omega >= 0): x itself, rescaled, is feasible when omega > 0.
        cands["x"] = unit_mass(u["path"], dx)
        return cands, searches
    clip = clip_path(u["path"], dx)
    cands["clip"] = clip
    for name, base in positive_bases(prob).items():
        curve = [(e, exact_value(mix(clip, base, e, dx), metric, sym)[0]) for e in MIX_GRID]
        searches[name] = curve
        e_best = min(curve, key=lambda t: t[1])[0]
        cands[f"mix_{name}"] = mix(clip, base, e_best, dx)
        searches[name + "_best_e"] = e_best
    if u.get("slack") is not None:
        sl = np.vstack([prob["nu0"][None], u["slack"], prob["nuN"][None]])
        if np.all(sl[1:-1] > 0.0):
            cands["slack"] = unit_mass(sl, dx)
    return cands, searches


def reference_value(path: np.ndarray, metric: str) -> float:
    """J(nu) with the reference code (proximal_dr_scaled.reduced_action, which clamps omega at
    1e-14).  Equal to exact_value when min omega > 1e-14; used only as a cross-check."""
    torch, rs, pds = _ref()
    N, M = path.shape[0] - 1, path.shape[1]
    sym = rs.spatial_symbol(METRIC_CODE[metric], M, 1.0 / M)
    value, _, _ = pds.reduced_action(torch.from_numpy(path), sym, 1.0 / N, 1.0 / M)
    return float(value)


def hard_dual(path: np.ndarray, psi: np.ndarray | None, metric: str, polish: bool = False,
              dual_maxit: int = 500) -> float:
    """The paper's dual function D at L^* chi = psi (exact min, no smoothing).

    D depends only on the endpoints path[0], path[-1] and on psi.  With psi = None the reference
    seed -kappa (the momenta of `path`, psi = -m/(h omega)) is used.  With polish=True, the
    smoothing stages of the reference certificate are run from this seed and the best hard value
    is returned."""
    torch, rs, pds = _ref()
    N, M = path.shape[0] - 1, path.shape[1]
    sym = rs.spatial_symbol(METRIC_CODE[metric], M, 1.0 / M)
    schedule = (1.0e3, 1.0e4, 1.0e5, 1.0e6, 1.0e7, 1.0e8, 1.0e9) if polish else ()
    seed = None if psi is None else torch.from_numpy(np.ascontiguousarray(psi))
    value, _ = pds.certify(torch.from_numpy(path), sym, METRIC_CODE[metric], 1.0 / N, 1.0 / M,
                           dual_maxit=dual_maxit, gamma_schedule=schedule, seed=seed)
    return float(value)


# ------------------------------------------------------------ long-double rounding check

LD = np.longdouble


def c_matrix_ld(metric: str, M: int) -> np.ndarray:
    """Dense C_code in long double, from its closed form, with angles reduced mod M:
    diffusive C_il = (2/M) sum_k cos(2 pi k d/M)/(2 pi k)^2, w2 C_il = (2/M) sum_k sin(2 pi k d/M)/(2 pi k),
    d = i - l, k = 1..(M-1)/2.  Independent of numpy's FFT and of the reference symbol."""
    pi = LD("3.14159265358979323846264338327950288")
    K = (M - 1) // 2
    ang = LD(2) * pi * np.arange(M, dtype=LD) / LD(M)
    trig = np.cos(ang) if METRIC_CODE[metric] == "DIFFUSIVE" else np.sin(ang)
    d = np.arange(M)
    col = np.zeros(M, dtype=LD)
    for k in range(1, K + 1):
        w = LD(2) * pi * LD(k)
        col += trig[(k * d) % M] / (w * w if METRIC_CODE[metric] == "DIFFUSIVE" else w)
    col *= LD(2) / LD(M)
    return col[(d[:, None] - d[None, :]) % M]


def value_ld(path: np.ndarray, Cld: np.ndarray) -> float:
    P = path.astype(LD)
    N, M = P.shape[0] - 1, P.shape[1]
    om = LD(0.5) * (P[1:] + P[:-1])
    if not om.min() > 0:
        return math.inf
    z = (P[1:] - P[:-1]) @ Cld.T
    inv = LD(1) / om
    c = -(z * inv).sum(axis=1, keepdims=True) / inv.sum(axis=1, keepdims=True)
    return float(LD(0.5) * LD(N) / LD(M) * ((z + c) ** 2 * inv).sum())


def dual_ld(psi: np.ndarray, nu0: np.ndarray, nuN: np.ndarray, Cld: np.ndarray) -> float:
    """The hard dual function D in long double: phi^j = C^T psi^j (psi centred), r^k = phi^k -
    phi^{k-1} - (h/4)((psi^{k-1})^2 + (psi^k)^2), D = dx<phi^0 - (h/4)(psi^0)^2, nu^0>
    - dx<phi^{N-1} + (h/4)(psi^{N-1})^2, nu^N> + sum_k min_i r^k_i."""
    Ps = psi.astype(LD)
    Ps = Ps - Ps.mean(axis=1, keepdims=True)
    N, M = Ps.shape
    h, dx = LD(1) / LD(N), LD(1) / LD(M)
    phi = Ps @ Cld
    sq = Ps ** 2
    r = phi[1:] - phi[:-1] - LD(0.25) * h * (sq[:-1] + sq[1:])
    return float(dx * ((phi[0] - LD(0.25) * h * sq[0]) * nu0.astype(LD)).sum()
                 - dx * ((phi[-1] + LD(0.25) * h * sq[-1]) * nuN.astype(LD)).sum()
                 + r.min(axis=1).sum())


# --------------------------------------------------------------------------- analysis

def own_objective(prob: dict, sol_unpacked: dict) -> float:
    """G at Clarabel's own (nu, m): h dx sum mu^2 / (2 omega) (informative only)."""
    path, mu = sol_unpacked["path"], sol_unpacked["mu"]
    omega = 0.5 * (path[1:] + path[:-1])
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(prob["h"] * prob["dx"] * np.sum(mu ** 2 / (2.0 * omega)))


def residuals(prob: dict, x: np.ndarray) -> dict:
    """Constraint residuals of the returned primal point, in the original units."""
    A, b = prob["A"], prob["b"]
    r = b - A @ x                               # = s
    n_zero = prob["n_eq_rows"] + (prob["N"] - 1 if prob["form"] == "C" else 0)
    eq = r[:n_zero]
    M, N = prob["M"], prob["N"]
    nu = x[prob["off"]["nu"]:prob["off"]["mu"]].reshape(N - 1, M)
    return dict(eq_inf=float(np.max(np.abs(eq))),
                mass_dev=float(np.max(np.abs(nu.sum(axis=1) * prob["dx"] - 1.0))),
                min_nu=float(nu.min()))


def _finite(v):
    """JSON-friendly float: None for +-inf and nan."""
    return float(v) if math.isfinite(v) else None


def clip_measures(path: np.ndarray, dx: float) -> dict:
    """How much clipping at 0 and rescaling to unit mass change Clarabel's densities."""
    inner = path[1:-1]
    pos = np.clip(inner, 0.0, None)
    mass_raw = inner.sum(axis=1) * dx
    mass_pos = pos.sum(axis=1) * dx
    clip = clip_path(path, dx)[1:-1]
    return dict(mass_dev_raw=float(np.max(np.abs(mass_raw - 1.0))),
                rescale_factor_dev=float(np.max(np.abs(1.0 / mass_pos - 1.0))),
                clip_change_max=float(np.max(np.abs(clip - inner))),
                clip_change_rel=float(np.max(np.abs(clip - inner)) / np.max(np.abs(inner))))


def analyse(prob: dict, res: dict, polish: bool = False, precision_check: bool | None = None):
    """Bracket [D, J] (see the module docstring), residuals and the smallest densities.

    Returns (record, unpacked solution, upper-bound path).  For nonneg=False (relaxed problem) the
    keys J_upper/D_hard/bracket_rel are NOT written: J_relaxed_path is a feasible value of the
    relaxed problem (x rescaled; omega > 0 is checked).  With D_hard of the run WITH nu >= 0,
    D_hard - J_relaxed_path is a certified lower bound of the decrease of the optimal value when
    nu >= 0 is dropped."""
    u = unpack(prob, res["x"], res["z"], res.get("s"))
    metric, M = prob["metric"], prob["M"]
    sym = symbol_c(metric, M)
    out = dict(G_clarabel=res["obj_primal"] * prob["h"] * prob["dx"],
               G_clarabel_dual=res["obj_dual"] * prob["h"] * prob["dx"],
               G_own=own_objective(prob, u), **residuals(prob, res["x"]),
               **clip_measures(u["path"], prob["dx"]))
    cands, searches = upper_bound_candidates(prob, u, sym)
    vals = {}
    for name, cp_ in cands.items():
        J, om = exact_value(cp_, metric, sym, require_nonneg=prob["nonneg"])
        vals[name] = dict(J=_finite(J), omega_min=float(om))
    best = min(vals, key=lambda k: math.inf if vals[k]["J"] is None else vals[k]["J"])
    path_ub = cands[best]
    J_upper = math.inf if vals[best]["J"] is None else vals[best]["J"]
    out["J_candidates"] = vals
    out["J_choice"] = best
    for name in ("uniform", "linear"):
        if name in searches:
            out.setdefault("mix_best_e", {})[name] = searches[name + "_best_e"]
            out.setdefault("mix_search", {})[name] = [[e, _finite(J)] for e, J in searches[name]]
    out["path_change_max"] = float(np.max(np.abs(path_ub[1:-1] - u["path"][1:-1])))
    if u["slack"] is not None:
        out["slack_min"] = float(u["slack"].min())
        out["slack_minus_x_max"] = float(np.max(np.abs(u["slack"] - u["path"][1:-1])))
    omega_ub = 0.5 * (path_ub[1:] + path_ub[:-1])
    out["omega_min_upper_path"] = float(omega_ub.min())
    # The reference reduced action on the chosen path.  Its clamp omega >= 1e-14 is inactive when
    # omega_min_upper_path > 1e-14, and then it is the same number as J_upper up to rounding.
    J_ref = reference_value(path_ub, metric) if math.isfinite(J_upper) else math.inf
    out["J_reference_code"] = _finite(J_ref)
    out["reference_clamp_inactive"] = bool(omega_ub.min() > 1.0e-14)
    out["J_upper_minus_reference_rel"] = ((J_upper - J_ref) / J_upper if math.isfinite(J_upper) else None)
    t0 = time.perf_counter()
    D = hard_dual(path_ub, u["psi"], metric)
    out["dual_eval_seconds"] = time.perf_counter() - t0
    D_kappa = hard_dual(path_ub, None, metric) if math.isfinite(J_upper) else -math.inf
    if prob["nonneg"]:
        out.update(J_upper=_finite(J_upper), D_hard=D,
                   bracket_rel=_finite((J_upper - D) / J_upper),
                   D_kappa_seed=_finite(D_kappa),
                   bracket_kappa_seed=_finite((J_upper - D_kappa) / J_upper))
        # Old key, kept so that older readers find the upper bound under its first name.
        out["J_reference"] = out["J_upper"]
    else:
        out.update(J_relaxed_path=_finite(J_upper), D_of_nonneg_problem_at_relaxed_seed=D,
                   note_relaxed="J_relaxed_path >= relaxed optimum (no lower bound of the relaxed "
                                "optimum is computed); D_of_nonneg_problem_at_relaxed_seed is the "
                                "dual function of the problem WITH nu >= 0 at the relaxed "
                                "multipliers, a valid but weak lower bound of that problem.  A "
                                "certified lower bound of the decrease is D_hard(nonneg run) - "
                                "J_relaxed_path (make_geodesic_tables.py)")
    if polish:
        t0 = time.perf_counter()
        out["D_polished"] = hard_dual(path_ub, u["psi"], metric, polish=True)
        out["polish_seconds"] = time.perf_counter() - t0
    if precision_check is None:
        precision_check = M <= 1023
    if precision_check and math.isfinite(J_upper):
        t0 = time.perf_counter()
        Cld = c_matrix_ld(metric, M)
        J_ld = value_ld(path_ub, Cld)
        D_ld = dual_ld(u["psi"], prob["nu0"], prob["nuN"], Cld)
        out["long_double"] = dict(J=J_ld, D=D_ld, J_minus_J_ld_rel=(J_upper - J_ld) / J_ld,
                                  D_minus_D_ld_rel=(D - D_ld) / J_ld,
                                  bracket_rel_ld=(J_ld - D_ld) / J_ld,
                                  seconds=time.perf_counter() - t0)
    # Kappa defect: z_eq against -mu/omega (equal only at an exact KKT point).
    omega_x = 0.5 * (u["path"][1:] + u["path"][:-1])
    with np.errstate(divide="ignore", invalid="ignore"):
        kap = u["mu"] / omega_x
    psi_c = u["psi"] - u["psi"].mean(axis=1, keepdims=True)
    kap_c = kap - kap.mean(axis=1, keepdims=True)
    if np.all(np.isfinite(kap_c)):
        out["seed_minus_kappa_rel"] = float(np.max(np.abs(psi_c + kap_c)) / np.max(np.abs(psi_c)))
    inner = u["path"][1:-1]
    srt = np.sort(inner.ravel())
    out.update(smallest_densities=srt[:8].tolist(),
               count_below={f"{t:.0e}": int((inner < t).sum()) for t in (1e-4, 1e-6, 1e-8, 1e-10)},
               count_midpoint_below={f"{t:.0e}": int((omega_x < t).sum()) for t in (1e-6, 1e-8, 1e-10)},
               count_negative=int((inner < 0).sum()),
               zero_midpoints_after_clip=int((0.5 * (cands["clip"][1:] + cands["clip"][:-1]) <= 0).sum())
               if "clip" in cands else None)
    return out, u, path_ub


def bracket_from_arrays(metric: str, path: np.ndarray, psi: np.ndarray,
                        slack: np.ndarray | None = None, precision_check: bool = True) -> dict:
    """The bracket [D, J] from stored arrays, without solving or assembling the SOCP: path is a
    returned x-path ((N+1) x M, rows 0 and N the endpoints), psi the seed, slack (optional) the
    slack of the cone nu >= 0.  Same upper bound and lower bound as analyse."""
    N, M = path.shape[0] - 1, path.shape[1]
    prob = dict(metric=METRIC_CODE[metric], M=M, N=N, dx=1.0 / M, h=1.0 / N,
                nu0=path[0].copy(), nuN=path[-1].copy(), nonneg=True)
    sym = symbol_c(metric, M)
    u = dict(path=path, psi=psi, slack=(slack if slack is not None and slack.size else None))
    cands, searches = upper_bound_candidates(prob, u, sym)
    vals = {}
    for name, cp_ in cands.items():
        J, om = exact_value(cp_, prob["metric"], sym)
        vals[name] = dict(J=_finite(J), omega_min=float(om))
    best = min(vals, key=lambda k: math.inf if vals[k]["J"] is None else vals[k]["J"])
    path_ub = cands[best]
    J_upper = math.inf if vals[best]["J"] is None else vals[best]["J"]
    D = hard_dual(path_ub, psi, prob["metric"])
    out = dict(J_upper=_finite(J_upper), D_hard=D, bracket_rel=_finite((J_upper - D) / J_upper),
               J_choice=best, J_candidates=vals,
               mix_best_e={k: searches[k + "_best_e"] for k in ("uniform", "linear") if k in searches},
               J_old_clip_reference_code=reference_value(clip_path(path, 1.0 / M), prob["metric"]),
               zero_midpoints_after_clip=int((0.5 * (cands["clip"][1:] + cands["clip"][:-1]) <= 0).sum()),
               min_nu=float(path[1:-1].min()), count_negative=int((path[1:-1] < 0).sum()),
               **clip_measures(path, 1.0 / M))
    if precision_check and math.isfinite(J_upper):
        Cld = c_matrix_ld(prob["metric"], M)
        J_ld, D_ld = value_ld(path_ub, Cld), dual_ld(psi, prob["nu0"], prob["nuN"], Cld)
        out["long_double"] = dict(J=J_ld, D=D_ld, J_minus_J_ld_rel=(J_upper - J_ld) / J_ld,
                                  D_minus_D_ld_rel=(D - D_ld) / J_ld, bracket_rel_ld=(J_ld - D_ld) / J_ld)
    return out
