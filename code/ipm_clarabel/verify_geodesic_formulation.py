#!/usr/bin/env python3
"""Reviewer's independent check of the Clarabel geodesic formulation (geodesic_clarabel.py).

Everything marked "paper" is built here from the definitions of s4_space.tex and s6_newton.tex, with
the paper's own signs (L = d_xx and L = -d_x), without the reference code:
  * the DFT  f^(k) = dx sum_i f_i exp(-2 pi i k x_i), |k| <= K, and its inverse;
  * L with symbol p(k) = -(2 pi k)^2 or -2 pi i k, C = L^{-1} on mean-free functions (symbol 1/p);
  * J(nu) = sum_j (1/2h) ||C (nu^{j+1}-nu^j)||^2_{omega^j}   (eq. reduced-geodesic);
  * D(chi) of eq. (dual-functional), with L^* = L^T for <f,g> = dx sum f g.

Checks:
  1. data: endpoints, unit masses, the reference symbol against -1/p(k), the stored NK paths;
  2. J and D of the paper against proximal_dr_scaled.reduced_action / certify;
  3. the agent's matrices: s = b - A x at a known point, the cone blocks, the ranks;
  4. the stored Clarabel solutions: constraint residuals with the paper's L, KKT seed, J, D;
  5. re-solve the six problems with the agent's build (equilibration off / on);
  6. an independent SOCP: paper sign, Fourier rows (orthonormal), cones (w+t, w-t, sqrt2 mu);
  7. a CVXPY model (quad_over_lin, all rows of L m = dnu with the paper's L) on small grids.

Usage: PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 verify_geodesic_formulation.py [--skip-cvxpy]
"""

from __future__ import annotations

import json
import math
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402

HERE = Path(__file__).resolve().parent
NOTEBOOK = HERE.parent / "notebook"
REF = HERE.parent / "results"
RUNS = HERE / "results" / "geodesic_runs"
sys.path.insert(0, str(NOTEBOOK))
sys.path.insert(0, str(HERE))

import torch  # noqa: E402

torch.set_num_threads(4)
import clarabel  # noqa: E402
import run_newton_benchmark_suite as rs  # noqa: E402
import proximal_dr_scaled as pds  # noqa: E402

CODE = {"diffusive": "DIFFUSIVE", "w2": "W2"}
CASES = ("peaked", "creneau", "diffuse")
METRICS = ("diffusive", "w2")
OUT = {}


# ------------------------------------------------------------------ paper objects, from scratch

def paper_ops(metric: str, M: int):
    """L, C (real M x M) of the paper (s4_space.tex) with the paper's signs, and p(k)."""
    assert M % 2 == 1
    K = (M - 1) // 2
    dx = 1.0 / M
    k = np.arange(-K, K + 1)
    x = np.arange(M) * dx
    F = dx * np.exp(-2j * np.pi * np.outer(k, x))
    Finv = np.exp(2j * np.pi * np.outer(x, k))
    p = -(2 * np.pi * k) ** 2 + 0j if metric == "diffusive" else -2j * np.pi * k
    invp = np.zeros(M, complex)
    invp[k != 0] = 1.0 / p[k != 0]
    L = Finv @ np.diag(p) @ F
    C = Finv @ np.diag(invp) @ F
    assert np.abs(L.imag).max() < 1e-8 * max(1, np.abs(L.real).max()) and np.abs(C.imag).max() < 1e-12
    return L.real, C.real, k, p, F


def J_paper(path: np.ndarray, C: np.ndarray, h: float, dx: float) -> float:
    N = path.shape[0] - 1
    tot = 0.0
    for j in range(N):
        om = 0.5 * (path[j] + path[j + 1])
        f = C @ (path[j + 1] - path[j])
        w = 1.0 / om
        mean = (f * w).sum() / w.sum()
        tot += dx * ((f - mean) ** 2 * w).sum() / (2.0 * h)
    return float(tot)


def D_paper(chi: np.ndarray, L: np.ndarray, nu0, nuN, h: float, dx: float) -> float:
    """eq. (dual-functional): chi has shape (N, M)."""
    N = chi.shape[0]
    sq = (chi @ L) ** 2                         # rows (L^T chi^j)^2 = (L^* chi^j)^2
    val = dx * ((chi[0] - h / 4 * sq[0]) * nu0).sum() - dx * ((chi[-1] + h / 4 * sq[-1]) * nuN).sum()
    for kk in range(1, N):
        val += (chi[kk] - chi[kk - 1] - h / 4 * (sq[kk - 1] + sq[kk])).min()
    return float(val)


def chi_from_psi(psi_code: np.ndarray, C_paper: np.ndarray) -> np.ndarray:
    """The reference seed psi is L_code^* chi = -L_paper^* chi; chi = -C_paper^T psi_c."""
    psi_c = psi_code - psi_code.mean(axis=1, keepdims=True)
    return -(psi_c @ C_paper)


def ref_J(path, metric):
    M, N = path.shape[1], path.shape[0] - 1
    sym = rs.spatial_symbol(CODE[metric], M, 1.0 / M)
    return float(pds.reduced_action(torch.from_numpy(path), sym, 1.0 / N, 1.0 / M)[0])


def ref_D(path, psi, metric):
    M, N = path.shape[1], path.shape[0] - 1
    sym = rs.spatial_symbol(CODE[metric], M, 1.0 / M)
    return float(pds.certify(torch.from_numpy(path), sym, CODE[metric], 1.0 / N, 1.0 / M,
                             gamma_schedule=(), seed=torch.from_numpy(np.ascontiguousarray(psi)))[0])


def endpoints(case, M, cushion=1e-2):
    dx = 1.0 / M
    a, b = rs.endpoints(case, torch.arange(M, dtype=torch.float64) * dx, dx, cushion)
    return a.numpy().copy(), b.numpy().copy()


def feasible(path, dx):
    out = path.copy()
    inner = np.clip(out[1:-1], 0, None)
    out[1:-1] = inner / (inner.sum(axis=1, keepdims=True) * dx)
    return out


# ------------------------------------------------------------------ 1-2. data, J, D

def check_data_and_functions():
    print("== 1-2. data, symbol, J and D against the reference functions", flush=True)
    rec = {}
    for metric in METRICS:
        M = 63
        L, C, k, p, _ = paper_ops(metric, M)
        sym = rs.spatial_symbol(CODE[metric], M, 1.0 / M).numpy()
        kpos = np.arange(0, (M - 1) // 2 + 1)
        p_pos = p[(M - 1) // 2:]                     # k = 0..K
        sym_dev = np.max(np.abs(sym[1:] + 1.0 / p_pos[1:])) / np.max(np.abs(sym[1:]))
        print(f"  {metric}: max |sym_code + 1/p_paper| / max|sym| = {sym_dev:.1e}  (code C = -C_paper)")
        assert kpos.size == sym.size
        rec[f"{metric}_symbol_minus"] = sym_dev
        for case in CASES:
            nu0, nuN = endpoints(case, M)
            nk = np.load(REF / "newton_suite" / f"{metric}_{case}.npz")
            path_nk, mom_nk = nk["path"], nk["momentum"]
            dx, N = 1.0 / M, path_nk.shape[0] - 1
            h = 1.0 / N
            e_dev = max(np.abs(path_nk[0] - nu0).max(), np.abs(path_nk[-1] - nuN).max())
            mass = [abs(dx * nu0.sum() - 1), abs(dx * nuN.sum() - 1)]
            # sign convention of the stored momenta: L_code m = dnu <=> L_paper (-m) = dnu
            dnu = path_nk[1:] - path_nk[:-1]
            r_code = np.abs((-(mom_nk @ L.T)) - dnu).max()   # L_paper(-m) - dnu
            r_paper = np.abs((mom_nk @ L.T) - dnu).max()     # L_paper(m) - dnu
            Jp, Jr = J_paper(path_nk, C, h, dx), ref_J(path_nk, metric)
            summ = json.loads((REF / "newton_suite" / "summary.json").read_text())
            ub = [r["upper_bound"] for r in summ["results"] if r["metric"] == CODE[metric] and r["case"] == case][0]
            lb = [r["lower_bound"] for r in summ["results"] if r["metric"] == CODE[metric] and r["case"] == case][0]
            # D of the paper at the NK momentum seed psi = -m/(h omega) (code convention)
            om = 0.5 * (path_nk[1:] + path_nk[:-1])
            psi = -(mom_nk / (h * om))
            Dp = D_paper(chi_from_psi(psi, C), L, nu0, nuN, h, dx)
            Dr = ref_D(path_nk, psi, metric)
            print(f"  {metric:9s} {case:8s} endpoints dev {e_dev:.1e} mass dev {max(mass):.1e} N={N} | "
                  f"L_paper(-m_NK)-dnu {r_code:.1e}, L_paper(m_NK)-dnu {r_paper:.1e} | "
                  f"J paper {Jp:.13e} ref {Jr:.13e} stored UB {ub:.13e} | "
                  f"D paper {Dp:.13e} ref {Dr:.13e} (stored LB {lb:.6e})", flush=True)
            rec[f"{metric}_{case}"] = dict(endpoint_dev=e_dev, mass_dev=max(mass), N=N,
                                           res_code_sign=r_code, res_paper_sign=r_paper,
                                           J_paper=Jp, J_ref=Jr, nk_ub=ub, D_paper=Dp, D_ref=Dr, nk_lb=lb)
    OUT["data_functions"] = rec


# ------------------------------------------------------------------ 3. the agent's matrices

def check_agent_matrices():
    import geodesic_clarabel as gc
    print("== 3. agent's A, b at a known point; ranks", flush=True)
    rec = {}
    rng = np.random.default_rng(0)
    for metric in METRICS:
        for form in ("C", "L"):
            M, N = 15, 6
            dx, h = 1.0 / M, 1.0 / N
            nu0, nuN = endpoints("peaked", M)
            prob = gc.build(metric, "peaked", M, N, form=form)
            Lp, Cp, *_ = paper_ops(metric, M)
            # a known feasible point: random positive unit-mass interior densities
            inner = rng.uniform(0.2, 2.0, size=(N - 1, M))
            inner /= inner.sum(axis=1, keepdims=True) * dx
            path = np.vstack([nu0, inner, nuN])
            m_code = -(np.diff(path, axis=0) @ Cp.T)          # C_code dnu with C_code = -C_paper
            const = rng.normal(size=N)
            m_code = m_code + h * const[:, None]                # any element of the solution line
            mu = m_code / h
            om = 0.5 * (path[1:] + path[:-1])
            tau = mu ** 2 / (2 * om) + rng.uniform(0.0, 1.0, size=mu.shape)
            parts = [inner.ravel(), mu.ravel(), tau.ravel()] + ([const] if form == "C" else [])
            x = np.concatenate(parts)
            s = prob["b"] - prob["A"] @ x
            nz = prob["n_eq_rows"] + (N - 1 if form == "C" else 0)
            nn = (N - 1) * M
            zero_res = np.abs(s[:nz]).max()
            nn_dev = np.abs(s[nz:nz + nn] - inner.ravel()).max()
            soc = s[nz + nn:].reshape(N * M, 3)
            r2 = 1 / math.sqrt(2)
            soc_dev = max(np.abs(soc[:, 0] - r2 * (om + tau).ravel()).max(),
                          np.abs(soc[:, 1] - r2 * (om - tau).ravel()).max(),
                          np.abs(soc[:, 2] - mu.ravel()).max())
            in_soc = bool(np.all(soc[:, 0] >= np.linalg.norm(soc[:, 1:], axis=1)))
            # violate the epigraph: tau slightly below mu^2/(2 om) must leave the cone
            tau_bad = mu ** 2 / (2 * om) * 0.9
            xb = np.concatenate([inner.ravel(), mu.ravel(), tau_bad.ravel()] + ([const] if form == "C" else []))
            sb = (prob["b"] - prob["A"] @ xb)[nz + nn:].reshape(N * M, 3)
            out_soc = bool(np.all(sb[:, 0] < np.linalg.norm(sb[:, 1:], axis=1) + 1e-15) )
            # the paper's constraint for the code momentum with the paper's L
            Lres = np.abs(-(m_code @ Lp.T) - np.diff(path, axis=0)).max()
            # rank of the zero-cone block
            Az = prob["A"][:nz].toarray()
            rank = np.linalg.matrix_rank(Az, tol=1e-9 * np.abs(Az).max())
            if form == "L":
                # the dropped row (cell N-1, point M-1) must be minus the sum of the kept rows
                Lc = gc.l_matrix(metric, M)
                row = np.zeros(prob["n"])
                row[prob["off"]["mu"] + (N - 1) * M:prob["off"]["mu"] + N * M] = Lc[M - 1]
                row[(N - 2) * M + M - 1] = 1.0 / h
                bd = nuN[M - 1] / h
                dev = max(np.abs(-Az.sum(axis=0) - row).max(), abs(-prob["b"][:nz].sum() - bd))
                print(f"  {metric:9s} form L: dropped row = -(sum of kept rows) to {dev:.1e}")
                rec[f"{metric}_L_dropped_row_dev"] = dev
            # cone list
            ck = [type(c).__name__ for c in prob["cones"]]
            print(f"  {metric:9s} form {form}: zero-rows |s| {zero_res:.1e}, nonneg s-nu {nn_dev:.1e}, "
                  f"SOC dev {soc_dev:.1e}, in SOC {in_soc}, tau<epigraph leaves SOC {out_soc}, "
                  f"L_paper(-m)-dnu {Lres:.1e}, zero block {Az.shape} rank {rank}, "
                  f"cones {ck[0]},{ck[1]}..x{ck.count('SecondOrderConeT')} SOC", flush=True)
            rec[f"{metric}_{form}"] = dict(zero_res=zero_res, nn_dev=nn_dev, soc_dev=soc_dev, in_soc=in_soc,
                                           out_soc=out_soc, rows=Az.shape[0], rank=int(rank), Lres=Lres)
    OUT["agent_matrices"] = rec


# ------------------------------------------------------------------ 4. stored solutions

def check_stored():
    print("== 4. stored Clarabel solutions (M=63, N=64, qdldl, tol 1e-10)", flush=True)
    rec = {}
    summ = json.loads((REF / "newton_suite" / "summary.json").read_text())
    paper = {("w2", "peaked"): (8.595940e-2, 8.595731e-2), ("w2", "creneau"): (6.505132e-2, 6.435832e-2),
             ("w2", "diffuse"): (3.531298e-3, 3.531072e-3), ("diffusive", "peaked"): (1.533851e-3, 1.533713e-3),
             ("diffusive", "creneau"): (1.680451e-3, 1.679785e-3),
             ("diffusive", "diffuse"): (6.321705e-5, 6.305976e-5)}
    for metric in METRICS:
        M, N = 63, 64
        dx, h = 1.0 / M, 1.0 / N
        L, C, *_ = paper_ops(metric, M)
        for case in CASES:
            stem = f"{metric}_{case}_M63_N64_qdldl1_C"
            js = json.loads((RUNS / f"{stem}.json").read_text())
            d = np.load(RUNS / f"{stem}.npz")
            path, mu, psi = d["path"], d["mu"], d["psi"]
            nu0, nuN = endpoints(case, M)
            e_dev = max(np.abs(path[0] - nu0).max(), np.abs(path[-1] - nuN).max())
            dnu = np.diff(path, axis=0)
            Lres = np.abs(-(h * mu) @ L.T - dnu).max() / np.abs(dnu).max()   # L_paper(-h mu) = dnu
            mass = np.abs(path[1:-1].sum(axis=1) * dx - 1).max()
            om = 0.5 * (path[1:] + path[:-1])
            kkt = np.abs(psi + mu / om).max() / np.abs(mu / om).max()
            pf = feasible(path, dx)
            Jp, Jr = J_paper(pf, C, h, dx), ref_J(pf, metric)
            Dp = D_paper(chi_from_psi(psi, C), L, nu0, nuN, h, dx)
            Dr = ref_D(pf, psi, metric)
            G_own = h * dx * np.sum(mu ** 2 / (2 * om))
            ub = [r["upper_bound"] for r in summ["results"] if r["metric"] == CODE[metric] and r["case"] == case][0]
            pj, pd = paper[(metric, case)]
            inside = pd <= Jr <= pj and pd <= Dr
            print(f"  {metric:9s} {case:8s} {js['status']} it={js['iterations']} | endpoints {e_dev:.0e} "
                  f"mass {mass:.0e} rel|L(-h mu)-dnu| {Lres:.1e} min nu {path[1:-1].min():.1e} "
                  f"rel|psi+mu/om| {kkt:.1e} | J paper {Jp:.12e} ref {Jr:.12e} G_own {G_own:.12e} "
                  f"(stored {js['analysis']['J_reference']:.12e}) | D paper {Dp:.12e} ref {Dr:.12e} "
                  f"(stored {js['analysis']['D_hard']:.12e}) bracket {(Jr - Dr) / Jr:.1e} | "
                  f"(J-NK)/NK {(Jr - ub) / ub:.2e} inside paper bracket {inside}", flush=True)
            rec[stem] = dict(status=js["status"], it=js["iterations"], endpoint_dev=e_dev, mass=mass,
                             Lres_rel=Lres, kkt_rel=kkt, J_paper=Jp, J_ref=Jr, G_own=G_own,
                             J_stored=js["analysis"]["J_reference"], D_paper=Dp, D_ref=Dr,
                             D_stored=js["analysis"]["D_hard"], bracket=(Jr - Dr) / Jr,
                             rel_nk=(Jr - ub) / ub, inside_paper_bracket=inside, min_nu=float(path[1:-1].min()))
    OUT["stored"] = rec


# ------------------------------------------------------------------ 5. re-solve with agent's code

def resolve_agent():
    import geodesic_clarabel as gc
    print("== 5. re-solve with the agent's build (qdldl, 1 thread)", flush=True)
    rec = {}
    for equil in (False, True):
        for metric in METRICS:
            for case in CASES:
                M, N = 63, 64
                prob = gc.build(metric, case, M, N)
                r = gc.solve(prob, tol=1e-10, method="qdldl", threads=1, equilibrate=equil)
                u = gc.unpack(prob, r["x"], r["z"])
                pf = feasible(u["path"], prob["dx"])
                J, D = ref_J(pf, metric), ref_D(pf, u["psi"], metric)
                key = f"{metric}_{case}_equil{int(equil)}"
                print(f"  {key:28s} {r['status']:13s} it={r['iterations']:3d} wall={r['wall_seconds']:.2f}s "
                      f"J={J:.12e} D={D:.12e} bracket={(J - D) / J:.1e}", flush=True)
                rec[key] = dict(status=r["status"], it=r["iterations"], wall=r["wall_seconds"], J=J, D=D,
                                bracket=(J - D) / J)
    OUT["agent_resolve"] = rec


# ------------------------------------------------------------------ 6. independent SOCP

def build_own(metric, case, M, N):
    """Paper sign; variables [nu (N-1)M, mu NM (mu = m/h), t NM]; objective sum t, G = h dx sum t.
    Rows: for each j, Q mu^j - Q_p (nu^{j+1}-nu^j)/h = 0, with Q the orthonormal real Fourier rows
    k = 1..K (sqrt2 Re, sqrt2 Im of the unitary DFT) and Q_p the same rows multiplied by 1/p(k);
    dx sum nu^j = 1; nu >= 0; cones (omega + t, omega - t, sqrt2 mu) in SOC(3)."""
    dx, h = 1.0 / M, 1.0 / N
    L, C, k, p, F = paper_ops(metric, M)
    nu0, nuN = endpoints(case, M)
    U = F * math.sqrt(M)                                    # unitary rows
    pos = k > 0
    Up, invp = U[pos], 1.0 / p[pos]
    Q = np.vstack([math.sqrt(2) * Up.real, math.sqrt(2) * Up.imag])
    Qp = np.vstack([math.sqrt(2) * (invp[:, None] * Up).real, math.sqrt(2) * (invp[:, None] * Up).imag])
    nI, nr = N - 1, M - 1
    n_nu, n_mu = nI * M, N * M
    n = n_nu + 2 * n_mu
    # zero cone
    Dm = sp.lil_matrix((N, nI))
    for j in range(N):
        if j <= N - 2:
            Dm[j, j] = -1.0          # -nu^{j+1}
        if j >= 1:
            Dm[j, j - 1] = 1.0       # +nu^j      => Dm nu = -(dnu interior part)
    A1 = sp.hstack([sp.kron(Dm.tocsr(), sp.csr_matrix(Qp / h)), sp.kron(sp.identity(N), sp.csr_matrix(Q)),
                    sp.csr_matrix((N * nr, n_mu))])
    b1 = np.zeros((N, nr))
    b1[0] += -(Qp @ nu0) / h
    b1[-1] += (Qp @ nuN) / h
    A2 = sp.hstack([sp.kron(sp.identity(nI), sp.csr_matrix(dx * np.ones((1, M)))), sp.csr_matrix((nI, 2 * n_mu))])
    b2 = np.ones(nI)
    # nonneg
    A3 = sp.hstack([-sp.identity(n_nu), sp.csr_matrix((n_nu, 2 * n_mu))])
    b3 = np.zeros(n_nu)
    # SOC: s = (om + t, om - t, sqrt2 mu); om = 0.5 nu^j + 0.5 nu^{j+1}
    rows, cols, vals = [], [], []
    bs = np.zeros((N * M, 3))
    for j in range(N):
        for i in range(M):
            pidx = j * M + i
            for lev, wgt in ((j, 0.5), (j + 1, 0.5)):
                if 1 <= lev <= N - 1:
                    col = (lev - 1) * M + i
                    rows += [3 * pidx, 3 * pidx + 1]; cols += [col, col]; vals += [-wgt, -wgt]
                else:
                    end = nu0 if lev == 0 else nuN
                    bs[pidx, 0] += wgt * end[i]; bs[pidx, 1] += wgt * end[i]
            tcol = n_nu + n_mu + pidx
            rows += [3 * pidx, 3 * pidx + 1]; cols += [tcol, tcol]; vals += [-1.0, 1.0]
            rows += [3 * pidx + 2]; cols += [n_nu + pidx]; vals += [-math.sqrt(2)]
    A4 = sp.csr_matrix((vals, (rows, cols)), shape=(3 * N * M, n))
    A = sp.vstack([A1, A2, A3, A4], format="csc")
    b = np.concatenate([b1.ravel(), b2, b3, bs.ravel()])
    q = np.zeros(n); q[n_nu + n_mu:] = 1.0
    cones = [clarabel.ZeroConeT(N * nr + nI), clarabel.NonnegativeConeT(n_nu)] + [clarabel.SecondOrderConeT(3)] * (N * M)
    return dict(A=A, b=b, q=q, cones=cones, n=n, nu0=nu0, nuN=nuN, L=L, C=C, dx=dx, h=h, n_nu=n_nu, n_mu=n_mu,
                nzero=N * nr + nI, M=M, N=N)


def solve_own(pr, equil, tol=1e-10):
    s = clarabel.DefaultSettings()
    s.verbose = False
    s.equilibrate_enable = equil
    s.tol_gap_abs = s.tol_gap_rel = s.tol_feas = tol
    s.max_iter = 400
    s.max_threads = 1
    t0 = time.perf_counter()
    solver = clarabel.DefaultSolver(sp.csc_matrix((pr["n"], pr["n"])), pr["q"], pr["A"], pr["b"], pr["cones"], s)
    sol = solver.solve()
    wall = time.perf_counter() - t0
    x = np.asarray(sol.x)
    M, N = pr["M"], pr["N"]
    nu = x[:pr["n_nu"]].reshape(N - 1, M)
    mu = x[pr["n_nu"]:pr["n_nu"] + pr["n_mu"]].reshape(N, M)
    path = np.vstack([pr["nu0"], nu, pr["nuN"]])
    return str(sol.status), int(sol.iterations), wall, path, mu, float(sol.obj_val) * pr["h"] * pr["dx"]


def own_socp():
    print("== 6. independent SOCP (paper sign, Fourier rows, (w+t, w-t, sqrt2 mu))", flush=True)
    rec = {}
    for metric in METRICS:
        for case in CASES:
            M, N = 63, 64
            pr = build_own(metric, case, M, N)
            agent = np.load(RUNS / f"{metric}_{case}_M63_N64_qdldl1_C.npz")["path"]
            agentJ = json.loads((RUNS / f"{metric}_{case}_M63_N64_qdldl1_C.json").read_text())["analysis"]["J_reference"]
            for equil in (False, True):
                st, it, wall, path, mu, G = solve_own(pr, equil)
                pf = feasible(path, pr["dx"])
                Jp = J_paper(pf, pr["C"], pr["h"], pr["dx"])
                Jr = ref_J(pf, metric)
                # seed: paper's L^* chi = -kappa, kappa = m/(h om) = mu/om (paper sign)
                om = 0.5 * (pf[1:] + pf[:-1])
                kap = mu / om
                kap_c = kap - kap.mean(axis=1, keepdims=True)
                chi = -(kap_c @ pr["C"])                    # L^T chi = -kap_c
                Dp = D_paper(chi, pr["L"], pr["nu0"], pr["nuN"], pr["h"], pr["dx"])
                # same bound with the reference certify: psi_code = L_code^* chi = -L_paper^* chi = kap
                Dr = ref_D(pf, kap, metric)
                dpath = np.abs(path[1:-1] - agent[1:-1]).max()
                key = f"{metric}_{case}_equil{int(equil)}"
                print(f"  {key:28s} {st:13s} it={it:3d} wall={wall:.2f}s J paper {Jp:.12e} ref {Jr:.12e} "
                      f"D paper {Dp:.12e} ref {Dr:.12e} bracket {(Jp - Dp) / Jp:.1e} | "
                      f"(J-J_agent)/J {(Jp - agentJ) / Jp:+.1e} max|nu-nu_agent| {dpath:.1e} "
                      f"min nu {path[1:-1].min():.1e}", flush=True)
                rec[key] = dict(status=st, it=it, wall=wall, J_paper=Jp, J_ref=Jr, D_paper=Dp, D_ref=Dr,
                                bracket=(Jp - Dp) / Jp, rel_to_agent=(Jp - agentJ) / Jp, max_dnu_agent=dpath)
    OUT["own_socp"] = rec


# ------------------------------------------------------------------ 7. CVXPY, small grids

def cvxpy_small():
    try:
        import cvxpy as cp
    except ImportError:
        print("== 7. cvxpy not available, skipped")
        return
    import geodesic_clarabel as gc
    print("== 7. CVXPY (paper L, quad_over_lin, all rows) against the agent's build, small grids", flush=True)
    rec = {}
    for (M, N) in ((15, 8), (21, 6)):
        for metric in METRICS:
            L, C, *_ = paper_ops(metric, M)
            dx, h = 1.0 / M, 1.0 / N
            for case in CASES:
                nu0, nuN = endpoints(case, M)
                nu = cp.Variable((N - 1, M))
                m = cp.Variable((N, M))
                full = [nu0] + [nu[j] for j in range(N - 1)] + [nuN]
                obj, cons = 0, [nu >= 0]
                for j in range(N):
                    om = 0.5 * (full[j] + full[j + 1])
                    cons.append(L @ m[j] == full[j + 1] - full[j])
                    obj += sum(cp.quad_over_lin(m[j, i], om[i]) for i in range(M)) * dx / (2 * h)
                for j in range(N - 1):
                    cons.append(dx * cp.sum(nu[j]) == 1)
                pb = cp.Problem(cp.Minimize(obj), cons)
                pb.solve(solver=cp.CLARABEL, tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12)
                prob = gc.build(metric, case, M, N)
                r = gc.solve(prob, tol=1e-11)
                u = gc.unpack(prob, r["x"], r["z"])
                pf = feasible(u["path"], dx)
                Ja = J_paper(pf, C, h, dx)
                path_cv = np.vstack([nu0, nu.value, nuN])
                Jc = J_paper(feasible(path_cv, dx), C, h, dx)
                Da = ref_D(pf, u["psi"], metric)
                key = f"{metric}_{case}_M{M}_N{N}"
                print(f"  {key:28s} cvxpy {pb.status:8s} {pb.value:.12e} J(cvx) {Jc:.12e} | agent {r['status']:12s} "
                      f"J {Ja:.12e} D {Da:.12e} | rel {(Ja - Jc) / Jc:+.1e} D<=Jcvx {Da <= Jc * (1 + 1e-13)}",
                      flush=True)
                rec[key] = dict(cvx_status=pb.status, cvx_value=pb.value, J_cvx=Jc, agent_status=r["status"],
                                J_agent=Ja, D_agent=Da, rel=(Ja - Jc) / Jc)
    OUT["cvxpy_small"] = rec


if __name__ == "__main__" and "--stored-only" not in sys.argv:
    t0 = time.perf_counter()
    check_data_and_functions()
    check_agent_matrices()
    check_stored()
    resolve_agent()
    own_socp()
    if "--skip-cvxpy" not in sys.argv:
        cvxpy_small()
    (HERE / "results" / "verify_geodesic_formulation.json").write_text(json.dumps(OUT, indent=1, default=float) + "\n")
    print(f"done in {time.perf_counter() - t0:.1f} s", flush=True)


# ------------------------------------------------------------------ 8. all stored runs; rounding

PI_LD = np.longdouble("3.14159265358979323846264338327950288")


def paper_ops_ld(metric: str, M: int):
    """L and C of the paper in extended precision, from the real Fourier sums."""
    K = (M - 1) // 2
    d = (np.arange(M)[:, None] - np.arange(M)[None, :]) % M
    C = np.zeros((M, M), np.longdouble)
    L = np.zeros((M, M), np.longdouble)
    dx = np.longdouble(1) / M
    for k in range(1, K + 1):
        th = 2 * PI_LD * ((k * d) % M) / M
        w = 2 * PI_LD * k
        if metric == "diffusive":     # p = -(2 pi k)^2, even: 2 sum_{k>0} p cos
            C += 2 * (-np.cos(th) / w ** 2)
            L += 2 * (-(w ** 2) * np.cos(th))
        else:                         # p = -2 pi i k: C_il = dx sum_k -sin/(2 pi k), L_il = dx sum 2 pi k sin
            C += 2 * (-np.sin(th) / w)
            L += 2 * (w * np.sin(th))
    return L * dx, C * dx


def J_ld(path, C, h, dx):
    tot = np.longdouble(0)
    for j in range(path.shape[0] - 1):
        om = (path[j] + path[j + 1]) / 2
        f = C @ (path[j + 1] - path[j])
        w = 1 / om
        mean = (f * w).sum() / w.sum()
        tot += dx * ((f - mean) ** 2 * w).sum() / (2 * h)
    return tot


def D_ld(chi, L, nu0, nuN, h, dx):
    sq = (chi @ L) ** 2
    val = dx * ((chi[0] - h / 4 * sq[0]) * nu0).sum() - dx * ((chi[-1] + h / 4 * sq[-1]) * nuN).sum()
    for kk in range(1, chi.shape[0]):
        val += (chi[kk] - chi[kk - 1] - h / 4 * (sq[kk - 1] + sq[kk])).min()
    return val


def all_stored_runs():
    print("== 8. every stored C-form, nonneg run: J, D recomputed (paper, float64 and extended)", flush=True)
    rec = {}
    for f in sorted(RUNS.glob("*.json")):
        js = json.loads(f.read_text())
        if js.get("form") != "C" or not js.get("nonneg", True):
            continue
        d = np.load(f.with_suffix(".npz"))
        metric, M, N = js["metric"], js["M"], js["N"]
        path, psi = d["path"], d["psi"]
        dx, h = 1.0 / M, 1.0 / N
        L, C, *_ = paper_ops(metric, M)
        pf = feasible(path, dx)
        om_min = float((0.5 * (pf[1:] + pf[:-1])).min())
        Jp = J_paper(pf, C, h, dx)
        Dp = D_paper(chi_from_psi(psi, C), L, pf[0], pf[-1], h, dx)
        # extended precision from the same float64 inputs
        Lq, Cq = paper_ops_ld(metric, M)
        pq = path.astype(np.longdouble)
        inner = np.clip(pq[1:-1], 0, None)
        pq[1:-1] = inner / (inner.sum(axis=1, keepdims=True) * (np.longdouble(1) / M))
        dxq, hq = np.longdouble(1) / M, np.longdouble(1) / N
        Jq = J_ld(pq, Cq, hq, dxq)
        psq = psi.astype(np.longdouble)
        psq = psq - psq.mean(axis=1, keepdims=True)
        chiq = -(psq @ Cq)
        Dq = D_ld(chiq, Lq, pq[0], pq[-1], hq, dxq)
        Js, Ds = js["analysis"]["J_reference"], js["analysis"]["D_hard"]
        gap_q = float((Jq - Dq) / Jq)
        err = max(abs(float(Jq) - Js), abs(float(Dq) - Ds)) / float(Jq)
        print(f"  {f.stem:46s} {js['status']:12s} J dev(stored) {abs(Jp - Js) / Js:.0e} D dev {abs(Dp - Ds) / Js:.0e} "
              f"| extended: bracket {gap_q:.2e} (stored {js['analysis']['bracket_rel']:.2e}) "
              f"float64 err/J {err:.0e} | min omega {om_min:.1e} chi max {float(np.abs(chiq).max()):.1e}",
              flush=True)
        rec[f.stem] = dict(status=js["status"], J_dev=abs(Jp - Js) / Js, D_dev=abs(Dp - Ds) / Js,
                           bracket_ext=gap_q, bracket_stored=js["analysis"]["bracket_rel"],
                           float64_err_rel=err, min_omega=om_min, D_ext=float(Dq), J_ext=float(Jq))
    OUT["all_stored"] = rec


if __name__ == "__main__" and "--stored-only" in sys.argv:
    all_stored_runs()
    (HERE / "results" / "verify_geodesic_formulation_stored.json").write_text(json.dumps(OUT, indent=1, default=float) + "\n")
