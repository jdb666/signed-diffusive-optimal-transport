"""One step of the DLSS scheme (JKO step, Boltzmann entropy) as a conic program solved by Clarabel.

Grid problem, case (b) of Definition "Grid problem" (s4_space.tex): N = 1, theta = 1, h = tau,
nu^0 = previous density.  Unknowns: the arrival density nu (= nu^1) and the momentum m.

    minimize   G(nu, m) = (1/tau) A(nu, m) + E(nu)
               A(nu, m) = dx * sum_i m_i^2 / (2 nu_i),   E(nu) = dx * sum_i f(nu_i),  f(r) = r log r - r + 1
    subject to L m = nu - nu^0,   nu >= 0.

L is the spectral second derivative d_xx on the periodic grid x_i = i dx, dx = 1/M: its rfft symbol is
p(k) = -freq_k^2, freq_k = 2 pi k, k = 0..floor(M/2).  For even M the Nyquist mode k = M/2 is kept with the
real symbol -(pi M)^2, exactly as numpy/torch irfft(p * rfft(f)) does.  By default the frequencies are
rounded to float32 as in the reference code (run_jko_sweep.build uses torch.fft.rfftfreq, whose default dtype
is float32): this reproduces the reference operator bit for bit.  Use code_freq=False for the float64 operator.

Conic form (Clarabel: minimize 1/2 x'Px + q'x subject to A x + s = b, s in K).  Scaled variables
m = gamma * m', t = gamma^2 * t' with a momentum scale gamma > 0 (gamma = 1 is the plain form):

  action    2 nu_i t'_i >= m'_i^2       (nu_i + t'_i, nu_i - t'_i, sqrt(2) m'_i) in SOC_3
            (or, with action_cone='pow', (nu_i, t'_i, m'_i/sqrt(2)) in the 3d power cone, alpha = 1/2)
  entropy   nu_i log(nu_i / z_i) <= u_i  (-u_i, nu_i, z_i) in K_exp     [y exp(x/y) <= z]
            z_i = 1 ('abs' form) or z_i = nu^0_i ('kl' form: the relative entropy to the previous density)
  transport gamma * L m' - nu = -nu^0   (the 'L' form; M rows, full row rank because of the -I block;
            the sum of the rows is the mass constraint dx * sum(nu) = dx * sum(nu^0), since 1'L = 0)
         or gamma * m' - Cop nu - gamma * c 1 = -Cop nu^0 and dx * sum(nu) = dx * sum(nu^0)   (the 'C' form,
            Cop = inverse of L on mean-zero functions, c the free constant of Lemma "Elimination")
  objective Clarabel minimizes q'x = sigma * [ (dx gamma^2 / tau) sum t' + dx sum u + dx sum (w_i nu_i) ],
            with w = -1 ('abs') or w = log nu^0 - 1 ('kl').  Then G = q'x / sigma + 1 (the 1 is dx * sum(1)).

The kernel of L (the constants) is the free direction m -> m + c 1: in the 'L' form it is a direction of the
variables, not a rank defect of the constraint matrix.
Optional per-point scaling (build(scale=s, row_scale=True), 'L' form): the variables become the relative ones
nu/s, m'/s, t'/s, u/s and transport row i is divided by s_i.  Each 3-dimensional cone is multiplied by the positive
number s_i, so the cones are unchanged.  With s = sqrt(nu^0) this is the first variant of the chain.

Recommended use: solve_step_robust (one step) or flow (a whole flow), with gamma = sqrt(tau) so that t' and u have
the same weight dx (with gamma = 1, 106 of the 192 steps of the paper's flows stall: results/jko_variants.json).
solve_step_robust tries the VARIANTS in order.  It accepts a result when its gap J(nu) - D_tau(chi) is at most
accept = 1e-14 (float64 screen; between 1e-14 and 1e-12 the decision is taken on the rigorous interval bound, so
the float64 rounding, which grows with M, cannot cause a rejection).  When the accepted result does not have
Clarabel status Solved, it takes a second look with the next variant and keeps the smaller rigorous gap.
First variant: L form, 'kl' cone, sigma = M, relative variables scaled by s = sqrt(nu^0), qdldl, at most 150
iterations.  Alone it fails (float64 gap > 1e-14) on 2 of 1056 test steps, against 42 for the same without scaling
(the first variant before the review) and 47 for sigma = 1 (results/jko_robustness*.json).  The fallback is still
REQUIRED, and Clarabel's status is not an acceptance criterion.  Every result carries the flags certified,
fallback and second_look; flow() records them, warns (or stops, or raises) on an uncertified step, and counts
n_uncertified, n_fallbacks, n_second_looks and n_almost_solved.
Power entropy f(r) = r^power: ent='pow', cone (u_i, 1, nu_i) in the power cone with alpha = 1/power; certified by
power_dual_value (the same Lagrangian dual with the conjugate of r^power on r >= 0), evaluated in float64.

After the solve:
  * the density is made exactly feasible: clipped at a tiny positive value and normalized to unit mass;
    its reduced value J(nu) (optimal momentum, Lemma "Elimination") is an upper bound for G_*;
  * the multiplier chi of the transport constraint is read from Clarabel's dual vector z and inserted in the
    closed-form dual D_tau(chi) of Proposition "Certificate for one step" (s6_newton.tex), a lower bound for
    G_* for EVERY chi.  Clarabel's own dual objective is not a bound: it exceeds a rigorous upper bound of G_* on
    184 of the 192 steps of the paper's flows, by up to 1.4e-12 (results/jko_certificate.json);
  * in float64, J and D_tau carry rounding errors of about 1e-15 (their terms are of order one), as large as the
    gaps of well-solved steps: float64 "gaps" between -6.7e-16 and 1.5e-15 are rounding noise, not bounds.  The
    float64 gap is therefore only the acceptance screen.  The certificate is hp_certificate: J and D_tau in
    interval arithmetic (mpmath.iv, 133 bits) from the same float64 data (density, multiplier, nu^0, tau and
    symbol p, taken as exact numbers), with the exact mass of nu^0.  Its gap_ub is a rigorous upper bound of
    G(nu, m) - G_* for the grid problem defined by these data, with no rounding assumption, and l1_bound_ub
    bounds the L1 distance of the float64 density to the minimizer (Corollary "Certified step").  Cost at
    M = 128: about 0.17 s per step on a P-core (3 times the solve); it grows like M^2.
"""
from __future__ import annotations

import math
import os
import time
import warnings

import numpy as np
import scipy.sparse as sp

try:
    import clarabel
except ImportError as exc:  # pragma: no cover
    raise ImportError("clarabel not found: run with PYTHONPATH=/home/benamou/.cache/pylib-clarabel "
                      "(Clarabel 0.11.1, CVXPY 1.7.5)") from exc


# --------------------------------------------------------------------------------------------------------
# the operator L = d_xx and the paper's functions
# --------------------------------------------------------------------------------------------------------

def frequencies(M: int, code_freq: bool = True) -> np.ndarray:
    """freq_k = 2 pi k, k = 0..M//2 (rfft order).  code_freq: float32 rounding as in run_jko_sweep.build."""
    k = np.fft.rfftfreq(M, d=1.0 / M)
    if code_freq:
        return (np.float32(2 * np.pi) * k.astype(np.float32)).astype(np.float64)
    return 2 * np.pi * k


def symbol(M: int, code_freq: bool = True) -> np.ndarray:
    """rfft symbol of L = d_xx: p(k) = -freq_k^2 (real, Nyquist mode included for even M)."""
    return -frequencies(M, code_freq) ** 2


def apply_symbol(sym: np.ndarray, f: np.ndarray) -> np.ndarray:
    return np.fft.irfft(sym * np.fft.rfft(f), n=f.shape[0])


def inverse_symbol(p: np.ndarray) -> np.ndarray:
    q = np.zeros_like(p)
    q[1:] = 1.0 / p[1:]
    return q


def dense_operator(sym: np.ndarray, M: int) -> np.ndarray:
    """Dense real M x M matrix of the multiplier with rfft symbol sym."""
    return np.fft.irfft(sym[:, None] * np.fft.rfft(np.eye(M), axis=0), n=M, axis=0)


def initial_datum(exponent: int, M: int, eps: float = 1e-3) -> np.ndarray:
    """Data (59): (sqrt(eps) + ((1 + cos 2 pi x)/2)^exponent)^2, unit mass (as run_jko_sweep.initial_datum)."""
    x = np.arange(M) / M
    nu0 = (eps ** 0.5 + ((1 + np.cos(2 * np.pi * x)) / 2) ** exponent) ** 2
    return nu0 / (nu0.sum() / M)


def log_edges(steps: int = 48, t0: float = 1e-6, tend: float = 1e-2) -> np.ndarray:
    return np.concatenate(([0.0], np.geomspace(t0, tend, steps)))


def optimal_momentum(nu: np.ndarray, nu0: np.ndarray, p: np.ndarray) -> np.ndarray:
    """m = Cop(nu - nu0) + c 1 with c = -<Cop(nu - nu0)>_nu (Lemma "Elimination of the momentum")."""
    raw = apply_symbol(inverse_symbol(p), nu - nu0)
    inv = 1.0 / nu
    return raw - (raw * inv).sum() / inv.sum()


def entropy(nu: np.ndarray) -> float:
    """E(nu) = dx sum f(nu_i), f(r) = r log r - r + 1."""
    dx = 1.0 / nu.shape[0]
    with np.errstate(divide="ignore", invalid="ignore"):
        rl = np.where(nu > 0, nu * np.log(nu), 0.0)
    return float(dx * np.sum(rl - nu + 1.0))


def reduced_value(nu: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray) -> float:
    """J(nu) = min_m G(nu, m) = (dx/(2 tau)) sum m_i^2/nu_i + E(nu), for a positive nu of the mass of nu0."""
    dx = 1.0 / nu.shape[0]
    m = optimal_momentum(nu, nu0, p)
    return float(dx * np.sum(m * m / nu) / (2 * tau)) + entropy(nu)


def code_value(nu: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray) -> float:
    """The reference code's step objective (entropy sum nu log nu, no -nu+1): equal to J on unit mass."""
    dx = 1.0 / nu.shape[0]
    m = optimal_momentum(nu, nu0, p)
    return float(dx * np.sum(m * m / nu) / (2 * tau) + dx * np.sum(nu * np.log(nu)))


def logsumexp(s: np.ndarray) -> float:
    smax = float(np.max(s))
    return smax + math.log(float(np.sum(np.exp(s - smax))))


def dual_value(chi: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray) -> float:
    """D_tau(chi) = <chi, nu0> - log <exp(chi + tau/2 (L* chi)^2), 1>  (Proposition "Certificate for one step")."""
    dx = 1.0 / chi.shape[0]
    Lchi = apply_symbol(p, chi)
    s = chi + 0.5 * tau * Lchi * Lchi
    return float(dx * np.dot(chi, nu0)) - (logsumexp(s) + math.log(dx))


def power_conjugate(s: np.ndarray, g: float) -> np.ndarray:
    """f*(s) = sup_{r >= 0} (r s - r^g) = (g - 1) (s/g)^(g/(g-1)) for s > 0, and 0 for s <= 0."""
    sp_ = np.maximum(s, 0.0)
    return (g - 1.0) * (sp_ / g) ** (g / (g - 1.0))


def power_dual_value(chi: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray, g: float) -> float:
    """Lower bound for one step with the power entropy f(r) = r^g on r >= 0 (V = W = 0, case (b)).

    The Lagrangian computation of Proposition "Certificate for one step" with this f gives the dual function
    d(chi) = <chi, nu0> - <f*(chi + tau/2 (L chi)^2), 1> <= G_* for EVERY chi (weak duality; nu = 0 is allowed,
    f*(s) = 0 for s <= 0).  Constant shifts c do not change L chi; the best one solves the monotone equation
    <(f*)'(s + c), 1> = <nu0, 1>, (f*)'(s) = (max(s,0)/g)^(1/(g-1)), here by bisection.  Any c gives a valid bound."""
    dx = 1.0 / chi.shape[0]
    Lchi = apply_symbol(p, chi)
    s = chi + 0.5 * tau * Lchi * Lchi
    m0 = dx * float(np.sum(nu0))

    def h(c):
        return float(dx * np.dot(chi + c, nu0) - dx * np.sum(power_conjugate(s + c, g)))

    def dh(c):
        return m0 - dx * float(np.sum((np.maximum(s + c, 0.0) / g) ** (1.0 / (g - 1.0))))

    lo, hi = -float(s.max()), -float(s.min()) + g * (m0 + 1.0) ** (g - 1.0) + 1.0
    while dh(hi) > 0:                       # dh decreases in c
        hi = 2 * hi + 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if dh(mid) > 0:
            lo = mid
        else:
            hi = mid
    return max(h(lo), h(hi), h(0.5 * (lo + hi)))


def power_reduced_value(nu: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray, g: float) -> float:
    """J(nu) = min_m G(nu, m) for f(r) = r^g, for a positive nu of the mass of nu0."""
    dx = 1.0 / nu.shape[0]
    m = optimal_momentum(nu, nu0, p)
    return float(dx * np.sum(m * m / nu) / (2 * tau) + dx * np.sum(nu ** g))


_HP_CACHE: dict = {}


def _hp_columns(p: np.ndarray, M: int, prec: int):
    """Interval enclosures (mpmath.iv, prec bits) of the first columns of the circulant matrices with rfft symbols
    p (= L) and 1/p on k >= 1 (= Cop, the inverse of L on mean-zero functions).  The float64 entries of p are taken
    as exact numbers.  col[d] = (1/M) sum_k w_k s_k cos(2 pi k d / M), with w_0 = 1, w_k = 2, and w = 1 for the
    Nyquist mode of an even M (the real operator irfft(s * rfft(f))).  The columns are symmetric (col[d] =
    col[M - d]) and are returned doubled, so that row i of the matrix is a slice."""
    from mpmath import iv
    key = (M, prec, p.tobytes())
    if key in _HP_CACHE:
        return _HP_CACHE[key]
    old = iv.prec
    iv.prec = prec
    try:
        K = M // 2 + 1
        w = [1] + [2] * (K - 1)
        if M % 2 == 0:
            w[-1] = 1
        cosd = [iv.cos(2 * iv.pi * d / M) for d in range(M)]
        sL = [iv.mpf(float(v)) for v in p]
        sC = [iv.mpf(0)] + [1 / v for v in sL[1:]]

        def column(s):
            half = [iv.fsum(w[k] * s[k] * cosd[(k * d) % M] for k in range(K)) / M for d in range(M // 2 + 1)]
            return half + [half[M - d] for d in range(M // 2 + 1, M)]

        colL, colC = column(sL), column(sC)
    finally:
        iv.prec = old
    _HP_CACHE[key] = (colL + colL, colC + colC)
    return _HP_CACHE[key]


def hp_certificate(nu: np.ndarray, chi: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray, prec: int = 133,
                   check: bool = False) -> dict:
    """A rigorous certificate of one step: interval arithmetic (mpmath.iv, prec bits; 133 bits = 40 digits).

    The float64 arrays nu, chi, nu0, the float64 tau and the float64 symbol p are taken as exact numbers: they
    define the grid problem (input nu0, operator L with symbol p) and the two test points.  Every quantity below is
    an interval that contains its exact real value (outward rounding of every operation, including cos, exp, log).
      * nu* = s nu with s = m0 / (dx sum nu) and m0 = dx sum nu0 has exactly the mass m0, and m* = Cop(nu* - nu0) - c
        (c as in Lemma "Elimination") satisfies L m* = nu* - nu0 exactly; so (nu*, m*) is feasible and
        upper_ub >= G(nu*, m*) = J(nu*) >= G_*.
      * lower_lb <= g(chi + c*) <= G_*, where g(chi) = <chi, nu0> + 1 - <exp(chi + tau/2 (L chi)^2), 1> is the
        Lagrangian dual function (weak duality holds for every chi) and c* = log(m0 / Z) its best constant shift;
        for m0 = 1, g(chi + c*) = D_tau(chi) of Proposition "Certificate for one step".
    Hence gap_ub = upper_ub - lower_lb >= G(nu*, m*) - G_* holds without any rounding assumption, and by
    Corollary "Certified step" (Pinsker, mass m0) the minimizer nu_opt satisfies
        <|nu* - nu_opt|, 1> <= sqrt(2 m0 gap_ub)      and      <|nu - nu_opt|, 1> <= l1_bound_ub,
    l1_bound_ub = sqrt(2 m0 gap_ub) + |s - 1| <nu, 1> (the second term accounts for the rescaling of the float64
    density nu).  gap_hp is the midpoint of the gap interval (the 40-digit value); gap_width its width.
    With check=True, constraint_ub bounds max_i |(L m*)_i - (nu*_i - nu0_i)| computed in intervals (it must be tiny:
    the exact value is 0)."""
    from mpmath import iv
    M = nu.shape[0]
    rowsL, rowsC = _hp_columns(p, M, prec)
    old = iv.prec
    iv.prec = prec
    try:
        dx = iv.mpf(1) / M
        tau_h = iv.mpf(float(tau))

        def apply(cols, f):                                    # (circulant f)_i = sum_j col[(i - j) % M] f_j
            return [iv.fdot(cols[M - i: 2 * M - i], f) for i in range(M)]

        nu_f = [iv.mpf(float(v)) for v in nu]
        nu0_h = [iv.mpf(float(v)) for v in nu0]
        chi_h = [iv.mpf(float(v)) for v in chi]
        m0 = dx * iv.fsum(nu0_h)
        mass_nu = dx * iv.fsum(nu_f)
        s = m0 / mass_nu
        nu_h = [v * s for v in nu_f]
        raw = apply(rowsC, [a - b for a, b in zip(nu_h, nu0_h)])
        inv = [1 / v for v in nu_h]
        c = iv.fdot(raw, inv) / iv.fsum(inv)
        m = [r - c for r in raw]
        action = dx * iv.fsum(mi * mi * vi for mi, vi in zip(m, inv)) / (2 * tau_h)
        ent = dx * iv.fsum(v * iv.log(v) - v + 1 for v in nu_h)
        upper = action + ent
        Lchi = apply(rowsL, chi_h)
        sv = [a + tau_h / 2 * b * b for a, b in zip(chi_h, Lchi)]
        shift = iv.mpf(max(float(v.mid) for v in sv))         # any constant: log Z = shift + log(sum exp(s - shift))
        Z = dx * iv.fsum(iv.exp(v - shift) for v in sv)
        logZ = shift + iv.log(Z)
        base = dx * iv.fdot(chi_h, nu0_h)
        lower = base + 1 - m0 + m0 * iv.log(m0) - m0 * logZ
        gap = upper - lower
        gap_ub = gap.b
        l1 = iv.sqrt(2 * m0 * iv.mpf(gap_ub)) + abs(s - 1) * mass_nu if gap_ub >= 0 else None
        out = {"upper_ub": float(upper.b), "upper_hp": float(upper.mid), "lower_lb": float(lower.a),
               "lower_hp": float(lower.mid), "gap_hp": float(gap.mid), "gap_ub": float(iv.mpf(gap_ub).b),
               "gap_width": float(gap.delta), "l1_bound_ub": float(l1.b) if l1 is not None else float("nan"),
               "mass_nu0_minus_1": float((m0 - 1).mid), "rescale_minus_1": float((s - 1).mid), "prec_bits": prec}
        # float(x.b) rounds to nearest: add one float64 ulp so that the reported float64 numbers stay bounds
        out["gap_ub"] = float(np.nextafter(out["gap_ub"], np.inf))
        out["upper_ub"] = float(np.nextafter(out["upper_ub"], np.inf))
        out["lower_lb"] = float(np.nextafter(out["lower_lb"], -np.inf))
        if l1 is not None:
            out["l1_bound_ub"] = float(np.nextafter(out["l1_bound_ub"], np.inf))
        if check:
            Lm = apply(rowsL, m)
            out["constraint_ub"] = float(max(abs(Lm[i] - (nu_h[i] - nu0_h[i])).b for i in range(M)))
    finally:
        iv.prec = old
    return out


def first_order_residual(nu: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray, ent: str = "abs",
                         power: float = 2.0) -> float:
    """Optimality defect of a positive density: with the optimal momentum m and chi = -Cop(m/(tau nu)), the function
    f'(nu) - (m/nu)^2/(2 tau) - chi must be constant (its multiplier is the mass constraint); returns
    max |r - mean r| / max(1, max |f'(nu)|)."""
    m = optimal_momentum(nu, nu0, p)
    v = m / nu
    chi = -apply_symbol(inverse_symbol(p), v / tau)
    fp = power * nu ** (power - 1) if ent == "pow" else np.log(nu)
    r = fp - v * v / (2 * tau) - chi
    return float(np.abs(r - r.mean()).max() / max(1.0, np.abs(fp).max()))


def make_feasible(nu: np.ndarray, floor: float = 1e-300) -> np.ndarray:
    nu = np.maximum(nu, floor)
    return nu / (nu.sum() / nu.shape[0])


# --------------------------------------------------------------------------------------------------------
# the conic program
# --------------------------------------------------------------------------------------------------------

def default_settings(tol: float = 1e-12, max_iter: int = 400, solver: str = "qdldl", threads: int = 1,
                     verbose: bool = False, **extra) -> "clarabel.DefaultSettings":
    s = clarabel.DefaultSettings()
    s.verbose = verbose
    s.tol_gap_abs = tol
    s.tol_gap_rel = tol
    s.tol_feas = tol
    s.max_iter = max_iter
    s.direct_solve_method = solver
    s.max_threads = threads
    for key, value in extra.items():
        setattr(s, key, value)
    return s


def build(nu0: np.ndarray, tau: float, p: np.ndarray, form: str = "L", gamma: float = 1.0,
          sigma: float = 1.0, ent: str = "abs", action_cone: str = "soc", Ldense: np.ndarray | None = None,
          power: float = 2.0, scale: np.ndarray | None = None, row_scale: bool = False):
    """Clarabel data (P, q, A, b, cones) and the index map of one step.

    scale (optional, 'L' form only): a positive vector s.  The variables are then the relative ones
    r = nu / s, m'/s, t'/s, u/s.  Each 3-dimensional cone is scaled by the positive number s_i, so it is unchanged;
    the objective and the transport rows absorb s.  row_scale=True also divides transport row i by s_i."""
    M = nu0.shape[0]
    dx = 1.0 / M
    if scale is not None:
        if form != "L" or ent == "pow":
            raise ValueError("scale is implemented for the 'L' form with the entropy cones only")
        return _build_scaled(nu0, tau, p, gamma, sigma, ent, action_cone, Ldense, np.asarray(scale, float), row_scale)
    I = sp.identity(M, format="csc")
    Z = sp.csc_matrix((M, M))
    if form == "L":
        names = ["nu", "m", "t", "u"]
    elif form == "C":
        names = ["nu", "m", "c", "t", "u"]
    else:
        raise ValueError(form)
    sizes = {"nu": M, "m": M, "c": 1, "t": M, "u": M}
    offset, idx = 0, {}
    for name in names:
        idx[name] = slice(offset, offset + sizes[name])
        offset += sizes[name]
    n = offset

    def block(rows: int, parts: dict) -> sp.csc_matrix:
        cols = [parts.get(name, sp.csc_matrix((rows, sizes[name]))) for name in names]
        return sp.hstack(cols, format="csc")

    # objective
    q = np.zeros(n)
    q[idx["t"]] = sigma * dx * gamma ** 2 / tau
    q[idx["u"]] = sigma * dx
    if ent == "abs":
        q[idx["nu"]] = -sigma * dx
        zvals = np.ones(M)
        constant = 1.0                                   # dx * sum(1)
    elif ent == "kl":
        q[idx["nu"]] = sigma * dx * (np.log(nu0) - 1.0)
        zvals = nu0.copy()
        constant = 1.0
    elif ent == "pow":                                   # f(r) = r^power: (u, 1, nu) in the power cone, alpha = 1/power
        constant = 0.0
    else:
        raise ValueError(ent)
    P = sp.csc_matrix((n, n))

    blocks, rhs, cones = [], [], []
    # transport constraint (zero cone)
    if form == "L":
        if Ldense is None:
            Ldense = dense_operator(p, M)
        blocks.append(block(M, {"nu": -I, "m": sp.csc_matrix(gamma * Ldense)}))
        rhs.append(-nu0)
        cones.append(clarabel.ZeroConeT(M))
        n_eq = M
    else:
        Cd = dense_operator(inverse_symbol(p), M)
        blocks.append(block(M, {"nu": sp.csc_matrix(-Cd), "m": gamma * I,
                                "c": sp.csc_matrix(-gamma * np.ones((M, 1)))}))
        rhs.append(-Cd @ nu0)
        blocks.append(block(1, {"nu": sp.csc_matrix(dx * np.ones((1, M)))}))
        rhs.append(np.array([dx * nu0.sum()]))
        cones.append(clarabel.ZeroConeT(M + 1))
        n_eq = M + 1

    # action cones, interleaved per point: rows 3i, 3i+1, 3i+2
    rows_i = np.arange(M)
    if action_cone == "soc":
        # s = (nu + t', nu - t', sqrt2 m') = -A x  (b = 0)
        r = np.concatenate([3 * rows_i, 3 * rows_i, 3 * rows_i + 1, 3 * rows_i + 1, 3 * rows_i + 2])
        c = np.concatenate([idx["nu"].start + rows_i, idx["t"].start + rows_i,
                            idx["nu"].start + rows_i, idx["t"].start + rows_i, idx["m"].start + rows_i])
        v = np.concatenate([-np.ones(M), -np.ones(M), -np.ones(M), np.ones(M), -math.sqrt(2) * np.ones(M)])
        blocks.append(sp.csc_matrix((v, (r, c)), shape=(3 * M, n)))
        rhs.append(np.zeros(3 * M))
        cones += [clarabel.SecondOrderConeT(3)] * M
    elif action_cone == "pow":
        # s = (nu, t', m'/sqrt2): nu^(1/2) t'^(1/2) >= |m'|/sqrt2
        r = np.concatenate([3 * rows_i, 3 * rows_i + 1, 3 * rows_i + 2])
        c = np.concatenate([idx["nu"].start + rows_i, idx["t"].start + rows_i, idx["m"].start + rows_i])
        v = np.concatenate([-np.ones(M), -np.ones(M), -np.ones(M) / math.sqrt(2)])
        blocks.append(sp.csc_matrix((v, (r, c)), shape=(3 * M, n)))
        rhs.append(np.zeros(3 * M))
        cones += [clarabel.PowerConeT(0.5)] * M
    else:
        raise ValueError(action_cone)

    if ent == "pow":
        # s = (u, 1, nu): u^(1/power) * 1^(1 - 1/power) >= |nu|  <=>  u >= |nu|^power
        r = np.concatenate([3 * rows_i, 3 * rows_i + 2])
        c = np.concatenate([idx["u"].start + rows_i, idx["nu"].start + rows_i])
        v = -np.ones(2 * M)
        blocks.append(sp.csc_matrix((v, (r, c)), shape=(3 * M, n)))
        bpow = np.zeros(3 * M)
        bpow[3 * rows_i + 1] = 1.0
        rhs.append(bpow)
        cones += [clarabel.PowerConeT(1.0 / power)] * M
    else:
        # entropy cones: s = (-u, nu, z) in K_exp
        r = np.concatenate([3 * rows_i, 3 * rows_i + 1])
        c = np.concatenate([idx["u"].start + rows_i, idx["nu"].start + rows_i])
        v = np.concatenate([np.ones(M), -np.ones(M)])
        blocks.append(sp.csc_matrix((v, (r, c)), shape=(3 * M, n)))
        bexp = np.zeros(3 * M)
        bexp[3 * rows_i + 2] = zvals
        rhs.append(bexp)
        cones += [clarabel.ExponentialConeT()] * M

    A = sp.vstack(blocks, format="csc")
    b = np.concatenate(rhs)
    meta = {"idx": idx, "n_eq": n_eq, "constant": constant, "sigma": sigma, "gamma": gamma, "form": form,
            "ent": ent, "action_cone": action_cone, "n": n, "rows": A.shape[0], "nnzA": A.nnz}
    return P, q, A, b, cones, meta


def _build_scaled(nu0, tau, p, gamma, sigma, ent, action_cone, Ldense, s, row_scale):
    """The 'L' form in the relative variables nu = s r, m' = s mu, t' = s theta, u = s v (see build)."""
    M = nu0.shape[0]
    dx = 1.0 / M
    idx = {"nu": slice(0, M), "m": slice(M, 2 * M), "t": slice(2 * M, 3 * M), "u": slice(3 * M, 4 * M)}
    n = 4 * M
    q = np.zeros(n)
    q[idx["t"]] = sigma * dx * gamma ** 2 / tau * s
    q[idx["u"]] = sigma * dx * s
    if ent == "abs":
        q[idx["nu"]] = -sigma * dx * s
        zvals = 1.0 / s
    elif ent == "kl":
        q[idx["nu"]] = sigma * dx * (np.log(nu0) - 1.0) * s
        zvals = nu0 / s
    else:
        raise ValueError(ent)
    if Ldense is None:
        Ldense = dense_operator(p, M)
    T = gamma * Ldense * s[None, :]                           # gamma L diag(s)
    D = -np.diag(s)
    rhs_eq = -nu0.copy()
    if row_scale:
        T = T / s[:, None]
        D = -np.eye(M)
        rhs_eq = rhs_eq / s
    Aeq = sp.hstack([sp.csc_matrix(D), sp.csc_matrix(T), sp.csc_matrix((M, 2 * M))], format="csc")
    rows_i = np.arange(M)
    if action_cone != "soc":
        raise ValueError(action_cone)
    r = np.concatenate([3 * rows_i, 3 * rows_i, 3 * rows_i + 1, 3 * rows_i + 1, 3 * rows_i + 2])
    c = np.concatenate([rows_i, 2 * M + rows_i, rows_i, 2 * M + rows_i, M + rows_i])
    v = np.concatenate([-np.ones(M), -np.ones(M), -np.ones(M), np.ones(M), -math.sqrt(2) * np.ones(M)])
    Asoc = sp.csc_matrix((v, (r, c)), shape=(3 * M, n))
    r = np.concatenate([3 * rows_i, 3 * rows_i + 1])
    c = np.concatenate([3 * M + rows_i, rows_i])
    v = np.concatenate([np.ones(M), -np.ones(M)])
    Aexp = sp.csc_matrix((v, (r, c)), shape=(3 * M, n))
    bexp = np.zeros(3 * M)
    bexp[3 * rows_i + 2] = zvals
    A = sp.vstack([Aeq, Asoc, Aexp], format="csc")
    b = np.concatenate([rhs_eq, np.zeros(3 * M), bexp])
    cones = [clarabel.ZeroConeT(M)] + [clarabel.SecondOrderConeT(3)] * M + [clarabel.ExponentialConeT()] * M
    meta = {"idx": idx, "n_eq": M, "constant": 1.0, "sigma": sigma, "gamma": gamma, "form": "L", "ent": ent,
            "action_cone": action_cone, "n": n, "rows": A.shape[0], "nnzA": A.nnz, "scale": s,
            "row_scale": row_scale}
    return sp.csc_matrix((n, n)), q, A, b, cones, meta


def momentum_scale(nu0: np.ndarray, tau: float, p: np.ndarray) -> float:
    """A priori size of the momentum: linearized implicit step m_hat(k) = -tau p(k) (nu0 kappa0)^(k)/(1 + tau p(k)^2),
    kappa0 = L log nu0; returns rms(m_pred)/rms(nu0) (clipped below at 1e-12)."""
    kappa0 = apply_symbol(p, np.log(nu0))
    flux = nu0 * kappa0                                       # m ~ -tau nu kappa
    damp = 1.0 / (1.0 + tau * p * p)
    m_pred = apply_symbol(-tau * damp, flux)
    return max(float(np.sqrt(np.mean(m_pred ** 2)) / np.sqrt(np.mean(nu0 ** 2))), 1e-12)


def solve_step(nu0: np.ndarray, tau: float, p: np.ndarray | None = None, form: str = "L",
               gamma: float | str = "sqrt", sigma: float = 1.0, ent: str = "abs", action_cone: str = "soc",
               settings=None, Ldense=None, certify: bool = True, power: float = 2.0, scale=None,
               row_scale: bool = False) -> dict:
    """Solve one step; returns the density, momentum, multiplier, Clarabel report and the certificate.
    scale: None, 'nu0', 'sqrt' (= sqrt(nu0)) or a positive vector (relative variables, see build)."""
    M = nu0.shape[0]
    dx = 1.0 / M
    if p is None:
        p = symbol(M)
    if gamma == "sqrt":                       # default: gamma^2 = tau, so t' and u have the same weight dx
        gamma = math.sqrt(tau)
    elif gamma == "auto":
        gamma = momentum_scale(nu0, tau, p)
    if settings is None:
        settings = default_settings()
    if isinstance(scale, str):                 # 'nu0', 'sqrt' or 'pow<a>' (= nu0^a)
        scale = nu0 ** float(scale[3:]) if scale.startswith("pow") else {"nu0": nu0, "sqrt": np.sqrt(nu0)}[scale]
    t_build = time.perf_counter()
    P, q, A, b, cones, meta = build(nu0, tau, p, form, gamma, sigma, ent, action_cone, Ldense, power,
                                    scale, row_scale)
    t_build = time.perf_counter() - t_build
    t0 = time.perf_counter()
    solver = clarabel.DefaultSolver(P, q, A, b, cones, settings)
    sol = solver.solve()
    wall = time.perf_counter() - t0
    info = solver.get_info()
    x, z = np.asarray(sol.x), np.asarray(sol.z)
    idx = meta["idx"]
    sv = np.ones(M) if scale is None else scale
    nu_raw = sv * x[idx["nu"]]
    m_raw = gamma * sv * x[idx["m"]]
    out = {"status": str(sol.status), "iterations": int(sol.iterations), "solve_time": float(sol.solve_time),
           "wall_time": wall, "build_time": t_build, "gamma": float(gamma), "tau": float(tau), "M": M,
           "obj_primal": sol.obj_val / sigma + meta["constant"],
           "obj_dual": sol.obj_val_dual / sigma + meta["constant"],
           "r_prim": float(sol.r_prim), "r_dual": float(sol.r_dual), "gap_abs_clarabel": float(info.gap_abs),
           "gap_rel_clarabel": float(info.gap_rel), "nu_raw": nu_raw, "m_raw": m_raw,
           "mass_error": float(dx * nu_raw.sum() - dx * nu0.sum()), "min_nu_raw": float(nu_raw.min()),
           "form": form, "ent": ent, "action_cone": action_cone, "sigma": sigma, "nnzA": meta["nnzA"],
           "kkt_rows": meta["rows"], "n": meta["n"]}
    # multiplier chi of the transport constraint (paper's normalization, <f,g> = dx f.g)
    zeq = z[: meta["n_eq"]]
    if form == "L":
        chi = zeq / (sigma * dx)
        if scale is not None and row_scale:
            chi = chi / scale
    else:
        chi = apply_symbol(inverse_symbol(p), zeq[:M]) / (sigma * dx)
    out["chi"] = chi
    nu = make_feasible(nu_raw)
    out["nu"] = nu
    out["kkt_residual"] = first_order_residual(nu, nu0, tau, p, ent, power)
    if certify and ent != "pow":
        upper = reduced_value(nu, nu0, tau, p)
        lower = dual_value(chi, nu0, tau, p)
        lower_neg = dual_value(-chi, nu0, tau, p)
        if lower_neg > lower:                     # sign convention guard (should not trigger)
            out["chi_sign_flipped"] = True
            chi, lower = -chi, lower_neg
            out["chi"] = chi
        out["upper"] = upper
        out["lower"] = lower
        out["gap_abs"] = upper - lower
        out["l1_bound"] = math.sqrt(2 * max(upper - lower, 0.0))
    elif certify and ent == "pow":
        upper = power_reduced_value(nu, nu0, tau, p, power)
        lower = max(power_dual_value(chi, nu0, tau, p, power), power_dual_value(-chi, nu0, tau, p, power))
        out["upper"] = upper
        out["lower"] = lower
        out["gap_abs"] = upper - lower
    return out


def certify_polish(chi: np.ndarray, nu0: np.ndarray, tau: float, p: np.ndarray, newton_steps: int = 5) -> float:
    """Optional: a few damped Newton steps on the smooth concave dual D_tau from Clarabel's chi (dense Hessian).
    The returned value is still a valid lower bound (D_tau at some chi)."""
    M = chi.shape[0]
    dx = 1.0 / M
    Ld = dense_operator(p, M)
    best = dual_value(chi, nu0, tau, p)
    for _ in range(newton_steps):
        Lchi = Ld @ chi
        s = chi + 0.5 * tau * Lchi ** 2
        w = np.exp(s - s.max())
        w = w / w.sum()                                    # Gibbs weights, sum 1
        J = np.eye(M) + tau * Ld * Lchi[:, None]           # ds/dchi (Ld symmetric)
        grad = dx * nu0 - J.T @ w
        H = -(J.T @ (w[:, None] * J) - np.outer(J.T @ w, J.T @ w)) - tau * Ld @ (w[:, None] * Ld)
        H = H - 1e-14 * np.eye(M)
        step = np.linalg.lstsq(-H, grad, rcond=1e-13)[0]
        a = 1.0
        while a > 1e-6:
            trial = chi + a * step
            v = dual_value(trial, nu0, tau, p)
            if v >= best:
                chi, best = trial, v
                break
            a *= 0.5
        else:
            break
    return best


# Variants tried in order by solve_step_robust (fields: transport form, entropy cone, objective scale sigma, KKT
# solver; optional: scale and row_scale (relative variables, see build), max_iter, tol, settings = extra Clarabel
# settings).  Each variant alone, on 1056 steps (results/jko_robustness*.json, jko_robustness.py): the 192 inputs
# of the paper's flows (M = 128, code operator), the same with the float64 operator, 192 inputs at contrast 1e5
# to 1e8 (m = 16), 144 at contrast 1e8 (m = 8, 4, 2), 144 at M = 256 and 48 at M = 512.  A step fails when its
# float64 gap exceeds 1e-14.
#   1. L, kl, sigma = M, relative variables with s = sqrt(nu0), rows divided by s: fails on 2 of 1056 steps.
#      Every scale s = nu0^a with a in [0.25, 0.75] and sigma in [M/4, 4M] fails on 1 to 6.
#   2. L, kl, sigma = M, no scaling (the primary variant before the review): fails on 42, mostly at contrast 1e8,
#      where it stalls at max_iter.
#   3. L, kl, sigma = 1 (the reviewer's fix for contrast 1e7 to 1e8): fails on 47, mostly on the paper's inputs.
#   4. the first one with the faer KKT solver; 5 to 7: the 'C' forms (they break down at contrast 1e8:
#      NumericalError, huge gaps), kept as last resorts.
# The failed steps of variant 1 are disjoint from those of every other variant tested.  The scale was chosen on
# these inputs too, so its failure counts are in-sample; the flows of jko_chain_check.py test the chain again.
# Variants 1 and 2 are capped at 150 iterations: on the steps they certify they never need more than 109, and a
# stalled run otherwise spends 400 iterations before the fallback.  Clarabel 0.11 has no warm start.
VARIANTS = (
    {"form": "L", "ent": "kl", "sigma": "M", "scale": "sqrt", "row_scale": True, "solver": "qdldl", "max_iter": 150},
    {"form": "L", "ent": "kl", "sigma": "M", "solver": "qdldl", "max_iter": 150},
    {"form": "L", "ent": "kl", "sigma": 1.0, "solver": "qdldl"},
    {"form": "L", "ent": "kl", "sigma": "M", "scale": "sqrt", "row_scale": True, "solver": "faer"},
    {"form": "C", "ent": "kl", "sigma": 1.0, "solver": "faer"},
    {"form": "C", "ent": "kl", "sigma": 1.0, "solver": "qdldl"},
    {"form": "C", "ent": "abs", "sigma": "M", "solver": "qdldl"},
)
# The chain of the build agent (before the review), and the chain with the reviewer's fix (L, kl, sigma = 1)
# inserted second; both are kept for the comparison in jko_chain_check.py.
VARIANTS_BUILD = (
    {"form": "L", "ent": "kl", "sigma": "M", "solver": "qdldl"},
    {"form": "C", "ent": "kl", "sigma": 1.0, "solver": "faer"},
    {"form": "C", "ent": "kl", "sigma": 1.0, "solver": "qdldl"},
    {"form": "C", "ent": "abs", "sigma": "M", "solver": "qdldl"},
)
VARIANTS_REVIEWER = (
    {"form": "L", "ent": "kl", "sigma": "M", "solver": "qdldl", "max_iter": 150},
    {"form": "L", "ent": "kl", "sigma": 1.0, "solver": "qdldl"},
) + VARIANTS_BUILD[1:]
VARIANTS_OLD = VARIANTS_BUILD


def variant_sigma(v: dict, M: int) -> float:
    """The objective scale of a variant: a number, 'M' or 'M/k'."""
    s = v.get("sigma", 1.0)
    if isinstance(s, str):
        if s == "M":
            return float(M)
        if s.startswith("M/"):
            return M / float(s[2:])
        raise ValueError(s)
    return float(s)


def _finite(g: float) -> float:
    return g if (g is not None and math.isfinite(g)) else math.inf


def solve_step_robust(nu0: np.ndarray, tau: float, p: np.ndarray | None = None, accept: float = 1e-14,
                      variants=VARIANTS, tol: float = 1e-12, threads: int = 1, gamma="sqrt",
                      hp_window: float = 1e-12, second_look: bool = True) -> dict:
    """Solve with the first variant; while the step is not accepted, try the next one.

    A result is accepted when its gap J(nu) - D_tau(chi) is at most `accept`.  The gap is first evaluated in
    float64 (a screen, not a bound: its rounding error is about 1e-15 at M = 128 and 7e-15 at M = 1024, and it
    grows with M).  When the float64 gap lies in (accept, hp_window], the rounding may be the only reason for the
    rejection: the gap is then bounded rigorously by hp_certificate (interval arithmetic) and its upper bound
    gap_ub decides (hp_window = 0 disables this).  So the threshold does not have to grow with M.
    second_look: when the accepted result does not have Clarabel status Solved (the interior-point iteration
    stopped early, typically AlmostSolved), the next variant is tried once more and the result with the smaller
    rigorous gap gap_ub is kept.  The first variant otherwise stops on a few steps at gaps near 1e-15 to 1e-14,
    where the second one reaches 1e-20 or less.
    Returns the accepted result or, if no variant is accepted, the one with the smallest gap, with
      certified        True if the returned result was accepted (gap_accept <= accept);
      gap_accept       the gap used for the decision (gap_ub if it was evaluated, else the float64 gap);
      fallback         True if the first variant was rejected; second_look True if a second look was taken;
      attempts, attempt_log, total_solve_time, total_wall_time (all attempts, the interval evaluations included).
    A step accepted on its float64 gap is not yet rigorously certified: flow(..., hp=True) or hp_certificate gives
    the rigorous bound."""
    M = nu0.shape[0]
    if p is None:
        p = symbol(M)
    best, log, total_solve, total_wall = None, [], 0.0, 0.0
    Ld = None
    first_ok = None                                  # an accepted result whose status is not Solved

    def rigorous(r):
        nonlocal total_wall
        if "gap_ub" not in r:
            t0 = time.perf_counter()
            r.update(hp_certificate(r["nu"], r["chi"], nu0, tau, p))
            r["hp_time"] = time.perf_counter() - t0
            total_wall += r["hp_time"]
        return _finite(r["gap_ub"])

    for i, v in enumerate(variants):
        sigma = variant_sigma(v, M)
        s = default_settings(tol=float(v.get("tol", tol)), solver=v.get("solver", "qdldl"), threads=threads,
                             max_iter=int(v.get("max_iter", 400)), **v.get("settings", {}))
        if v["form"] == "L" and Ld is None:
            Ld = dense_operator(p, M)
        r = solve_step(nu0, tau, p, form=v["form"], ent=v["ent"], sigma=sigma, gamma=gamma, settings=s,
                       Ldense=Ld if v["form"] == "L" else None, scale=v.get("scale"),
                       row_scale=bool(v.get("row_scale", False)))
        total_solve += r["solve_time"]
        total_wall += r["wall_time"] + r["build_time"]
        r["variant"] = dict(v)
        g = _finite(r["gap_abs"])
        entry = {"variant": dict(v), "status": r["status"], "iterations": r["iterations"], "gap_abs": r["gap_abs"]}
        if accept < g <= hp_window:
            g = rigorous(r)
            entry["gap_ub"] = r["gap_ub"]
        log.append(entry)
        r["gap_accept"] = g
        r["certified"] = bool(g <= accept)
        entry["accepted"] = r["certified"]
        if first_ok is not None:                     # this solve was the second look
            best = first_ok
            if r["certified"]:
                g_first, g_second = rigorous(first_ok), rigorous(r)
                entry["gap_ub"], log[-2]["gap_ub"] = r["gap_ub"], first_ok["gap_ub"]
                if g_second < g_first:
                    best = r
                best["gap_accept"] = min(g_first, g_second)
                best["certified"] = bool(best["gap_accept"] <= accept)
            break
        if best is None or g < best["gap_accept"]:
            best = r
        if r["certified"]:
            if second_look and r["status"] != "Solved" and i + 1 < len(variants):
                first_ok = r
                continue
            break
    best["attempts"] = len(log)
    best["attempt_log"] = log
    best["fallback"] = not log[0]["accepted"]
    best["second_look"] = first_ok is not None
    best["total_solve_time"] = total_solve
    best["total_wall_time"] = total_wall
    return best


def flow(exponent: int, M: int = 128, edges: np.ndarray | None = None, code_freq: bool = True,
         nu_start: np.ndarray | None = None, on_uncertified: str = "warn", hp: bool = False, **kw) -> dict:
    """The DLSS flow by Clarabel on a prescribed time grid (solve_step_robust at each step).

    Each step starts from the previous feasible density (clipped at 1e-300 and normalized: the change is at the
    level of Clarabel's primal residual).  Every step carries the flags certified (accepted: gap_accept <= accept),
    fallback (the first variant was rejected) and second_look.  on_uncertified, for a step that no variant brings
    to gap_accept <= accept: 'warn' (default: a RuntimeWarning, and the flow goes on from the best result),
    'stop' (the flow stops there; rec['stopped_at'] = k, and the uncertified step is the last one recorded),
    'raise' (RuntimeError) or 'ignore'.  The record counts n_uncertified, n_fallbacks, n_second_looks and
    n_almost_solved, and lists uncertified_steps.
    hp=True also certifies every step rigorously (hp_certificate, interval arithmetic), after the step and
    outside its timing: rec['gap_ub'], rec['l1_bound_ub'].  rec['chi'] keeps the multipliers, so that this can also
    be done after the flow (flow_hp_certificates)."""
    if on_uncertified not in ("warn", "stop", "raise", "ignore"):
        raise ValueError(on_uncertified)
    if edges is None:
        edges = log_edges()
    p = symbol(M, code_freq)
    nu = initial_datum(exponent, M) if nu_start is None else nu_start.copy()
    keys = ("status", "iterations", "solve_time", "wall_time", "build_time", "total_solve_time", "total_wall_time",
            "attempts", "upper", "lower", "gap_abs", "l1_bound", "obj_primal", "obj_dual", "r_prim", "r_dual",
            "gamma", "min_nu_raw", "mass_error", "certified", "gap_accept", "fallback", "second_look")
    rec = {"t": np.asarray(edges), "nus": [nu.copy()], "E": [entropy(nu)], "variant": [], "chi": [],
           "attempt_log": [], "gap_ub": [], "l1_bound_ub": [], "stopped_at": None}
    rec.update({key: [] for key in keys})
    for k, tau in enumerate(np.diff(edges)):
        nu_in = nu
        r = solve_step_robust(nu_in, float(tau), p, **kw)
        for key in keys:
            rec[key].append(r[key])
        rec["variant"].append(r["variant"])
        rec["attempt_log"].append(r["attempt_log"])
        rec["chi"].append(r["chi"].copy())
        if hp:
            h = r if "gap_ub" in r else hp_certificate(r["nu"], r["chi"], nu_in, float(tau), p)
            rec["gap_ub"].append(h["gap_ub"])
            rec["l1_bound_ub"].append(h["l1_bound_ub"])
        nu = r["nu"]
        rec["nus"].append(nu.copy())
        rec["E"].append(entropy(nu))
        if not r["certified"]:
            msg = ("step %d (t = %.3e, tau = %.3e) is not certified: best gap %.2e after %d variants"
                   % (k, edges[k + 1], tau, r["gap_accept"], r["attempts"]))
            if on_uncertified == "raise":
                raise RuntimeError(msg)
            if on_uncertified == "warn":
                warnings.warn(msg, RuntimeWarning, stacklevel=2)
            if on_uncertified == "stop":
                warnings.warn(msg + "; the flow stops", RuntimeWarning, stacklevel=2)
                rec["stopped_at"] = k
                break
    rec["nus"] = np.array(rec["nus"])
    rec["chi"] = np.array(rec["chi"])
    rec["uncertified_steps"] = [k for k, c in enumerate(rec["certified"]) if not c]
    rec["n_uncertified"] = len(rec["uncertified_steps"])
    rec["n_fallbacks"] = int(sum(rec["fallback"]))
    rec["n_second_looks"] = int(sum(rec["second_look"]))
    rec["n_almost_solved"] = int(sum(s == "AlmostSolved" for s in rec["status"]))
    return rec


def flow_hp_certificates(rec: dict, code_freq: bool = True, prec: int = 133) -> list:
    """The rigorous certificate (hp_certificate, interval arithmetic) of every step of a flow computed by flow():
    step k goes from nus[k] to nus[k + 1] with the multiplier chi[k]."""
    nus, chis, t = rec["nus"], rec["chi"], rec["t"]
    p = symbol(nus.shape[1], code_freq)
    return [hp_certificate(nus[k + 1], chis[k], nus[k], float(t[k + 1] - t[k]), p, prec) for k in range(len(chis))]


def thread_env(threads: int = 12) -> None:
    for var in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ.setdefault(var, str(threads))
