#!/usr/bin/env python3
"""Independent check of the Clarabel formulation of one DLSS (JKO) step, against the reference code.

Problem (paper, Definition "Grid problem", case (b): N = 1, theta = 1, h = tau, I = {1}):
    minimize  G(nu, m) = (1/tau) dx sum_i m_i^2/(2 nu_i) + dx sum_i (nu_i log nu_i - nu_i + 1)
    s.t.      L m = nu - nu^0,  nu >= 0  (unit mass follows from 1'L = 0 and dx sum nu^0 = 1).
L = d_xx, rfft symbol -freq_k^2; the reference code (run_jko_sweep.build) rounds freq to float32.

What this script does, without using jko_clarabel for any evaluation:
  1. Extracts the reference objective and dual (entropy, momentum, primal, dual) from the SOURCE of
     run_jko_sweep.flow and experiment_jko_newton.flow_newton, and checks that the two are identical.
  2. Builds its own conic program (variables (w, nu, t, u), m = sqrt(tau) w, rotated cone written as
     (t + nu, t - nu, sqrt2 w), its own dense L from the torch reference symbol), and solves the first step and a
     set of steps with it; compares with jko_clarabel and the stored Newton-Krylov density.
  3. Runs jko_clarabel.solve_step_robust (the method under review) on the 192 stored inputs and evaluates, with the
     reference functions only: the reference objective at Clarabel's density, at the stored NK density, the
     reference dual at Clarabel's multiplier, the unreduced G at Clarabel's raw (nu, m) and its constraint residual.
  4. Runs the four Clarabel flows and compares them with the stored NK flows (reference entropy and objective).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 verify_jko_formulation.py      Writes results/verify_jko_formulation.json.
"""
import inspect, json, math, os, sys, textwrap, time
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")
sys.path.insert(0, os.path.join(HERE, "..", "notebook"))
import torch
import clarabel
import run_jko_sweep as jko
import experiment_jko_newton as nk
import jko_clarabel as jc            # used ONLY to run the solver under review (solve_step_robust, flow)

torch.set_num_threads(4)
M = 128
DX = 1.0 / M


# ---------------------------------------------------------------------------------------------------------
# 1. the reference functions, taken from the reference source
# ---------------------------------------------------------------------------------------------------------
def inner_defs(func, names):
    lines = inspect.getsource(func).splitlines()
    blocks = {}
    for name in names:
        start = next(i for i, l in enumerate(lines) if l.strip().startswith("def %s(" % name))
        indent = len(lines[start]) - len(lines[start].lstrip())
        end = start + 1
        while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) > indent):
            end += 1
        blocks[name] = textwrap.dedent("\n".join(lines[start:end]))
    return blocks


NAMES = ("entropy", "momentum", "primal", "dual")
src_lbfgs = inner_defs(jko.flow, NAMES)
src_nk = inner_defs(nk.flow_newton, NAMES)
dx_t, grid_t, C = jko.build(M)
ns = {"torch": torch, "math": math, "dx": dx_t, "C": C}
for name in NAMES:
    exec(src_lbfgs[name], ns)
ref_entropy, ref_primal, ref_dual, ref_momentum = ns["entropy"], ns["primal"], ns["dual"], ns["momentum"]

# reference operator L (the code only has C; L is the multiplier with the same frequencies, symbol -freq^2)
freq = (2 * math.pi * torch.fft.rfftfreq(M, d=dx_t)).to(torch.float64)


def L_ref(f):
    f = torch.as_tensor(f, dtype=torch.float64)
    return torch.fft.irfft((-freq ** 2).to(torch.complex128) * torch.fft.rfft(f), n=M)


def T(a):
    return torch.as_tensor(np.asarray(a, dtype=np.float64))


def P(nu, nuk, h):         # reference step objective (sum nu log nu, equals J on unit mass)
    return float(ref_primal(T(nu), T(nuk), float(h)))


def D(chi, nuk, h):        # reference dual at chi: psi = -L chi, so that C(psi) = chi - mean(chi), psi^2 = (L chi)^2
    psi = -L_ref(chi)
    return float(ref_dual(psi, T(nuk), float(h)))


def G_full(nu, m, h):      # the unreduced objective of the grid problem, f(r) = r log r - r + 1
    nu = np.asarray(nu); m = np.asarray(m)
    with np.errstate(divide="ignore", invalid="ignore"):
        act = np.where(nu > 0, m * m / (2 * nu), np.where(m == 0, 0.0, np.inf))
        ent = np.where(nu > 0, nu * np.log(nu), 0.0) - nu + 1.0
    return float(DX * act.sum() / h + DX * ent.sum())


# ---------------------------------------------------------------------------------------------------------
# 2. an independent conic program
# ---------------------------------------------------------------------------------------------------------
Lmat = np.stack([L_ref(e).numpy() for e in np.eye(M)], axis=1)          # column j = L e_j


def my_build(nu0, tau, ent="abs"):
    """x = (w, nu, t, u), m = sqrt(tau) w; objective M * (G - 1) = sum t + sum u + sum c_i nu_i."""
    g = math.sqrt(tau)
    n = 4 * M
    W, N, Tt, U = (slice(k * M, (k + 1) * M) for k in range(4))
    q = np.zeros(n); q[Tt] = 1.0; q[U] = 1.0
    q[N] = -1.0 if ent == "abs" else np.log(nu0) - 1.0
    zval = np.ones(M) if ent == "abs" else nu0
    rows, cols, vals, b = [], [], [], []
    # zero cone: sqrt(tau) L w - nu = -nu0
    Aeq = np.zeros((M, n)); Aeq[:, W] = g * Lmat; Aeq[:, N] = -np.eye(M)
    blocks = [sp.csc_matrix(Aeq)]; b.append(-nu0)
    # SOC_3: s = (t + nu, t - nu, sqrt2 w) = -A x
    i = np.arange(M)
    r = np.concatenate([3 * i, 3 * i, 3 * i + 1, 3 * i + 1, 3 * i + 2])
    c = np.concatenate([2 * M + i, M + i, 2 * M + i, M + i, i])
    v = np.concatenate([-np.ones(M), -np.ones(M), -np.ones(M), np.ones(M), -math.sqrt(2) * np.ones(M)])
    blocks.append(sp.csc_matrix((v, (r, c)), shape=(3 * M, n))); b.append(np.zeros(3 * M))
    # K_exp: s = (-u, nu, z): nu exp(-u/nu) <= z  <=>  u >= nu log(nu/z)
    r = np.concatenate([3 * i, 3 * i + 1]); c = np.concatenate([3 * M + i, M + i])
    v = np.concatenate([np.ones(M), -np.ones(M)])
    blocks.append(sp.csc_matrix((v, (r, c)), shape=(3 * M, n)))
    bexp = np.zeros(3 * M); bexp[3 * i + 2] = zval; b.append(bexp)
    cones = [clarabel.ZeroConeT(M)] + [clarabel.SecondOrderConeT(3)] * M + [clarabel.ExponentialConeT()] * M
    return sp.csc_matrix((n, n)), q, sp.vstack(blocks, format="csc"), np.concatenate(b), cones


def my_solve(nu0, tau, ent="abs", tol=1e-12):
    Pm, q, A, b, cones = my_build(nu0, tau, ent)
    s = clarabel.DefaultSettings(); s.verbose = False
    s.tol_gap_abs = s.tol_gap_rel = s.tol_feas = tol; s.max_iter = 400
    sol = clarabel.DefaultSolver(Pm, q, A, b, cones, s).solve()
    x, z = np.asarray(sol.x), np.asarray(sol.z)
    w, nu, t, u = (x[k * M:(k + 1) * M] for k in range(4))
    m = math.sqrt(tau) * w
    zval = np.ones(M) if ent == "abs" else nu0
    chi = z[:M]                                   # sigma = M, sigma dx = 1
    with np.errstate(divide="ignore", invalid="ignore"):
        slack_t = float(np.max(np.abs(t - w * w / (2 * nu))))
        slack_u = float(np.max(np.abs(u - nu * np.log(nu / zval))))
    nu_f = np.maximum(nu, 1e-300); nu_f = nu_f / (nu_f.sum() * DX)
    return {"status": str(sol.status), "iterations": int(sol.iterations), "nu_raw": nu, "m_raw": m, "nu": nu_f,
            "chi": chi, "obj": sol.obj_val / M + 1.0, "slack_t": slack_t, "slack_u": slack_u,
            "res_eq": float(np.abs(L_ref(m).numpy() - (nu - nu0)).max())}


# ---------------------------------------------------------------------------------------------------------
def main():
    out = {"setup": {}, "own_formulation": {}, "per_step": {}, "flows": {}}
    st = out["setup"]
    st["reference_objective_source_identical_lbfgs_vs_nk"] = all(src_lbfgs[k] == src_nk[k] for k in NAMES)
    st["freq_dtype_from_rfftfreq"] = str(torch.fft.rfftfreq(M, d=dx_t).dtype)
    f = np.random.default_rng(1).standard_normal(M)
    st["C_of_Lref_plus_P0f"] = float(np.abs(C(L_ref(f)).numpy() + (f - f.mean())).max())     # C = -Cop
    st["Lref_vs_jc_dense"] = float(np.abs(Lmat - jc.dense_operator(jc.symbol(M), M)).max())
    st["Lref_rank"] = int(np.linalg.matrix_rank(Lmat))
    st["eq_block_rank_tau1e-6"] = int(np.linalg.matrix_rank(np.hstack([1e-3 * Lmat, -np.eye(M)])))
    st["ones_Lref_max"] = float(np.abs(np.ones(M) @ Lmat).max())
    st["nyquist_symbol"] = float(-freq[-1] ** 2); st["minus_piM2"] = -(math.pi * M) ** 2
    edges = jko.log_edges(48, 1e-6, 1e-2)
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        st["m%d_edges_vs_stored" % ex] = float(np.abs(d["t"] - edges).max())
        st["m%d_datum_vs_stored" % ex] = float(np.abs(jko.initial_datum(ex, M).numpy() - d["nus"][0]).max())
        st["m%d_contrast" % ex] = float(d["nus"][0].max() / d["nus"][0].min())
    st["first_tau"] = float(edges[1] - edges[0]); st["last_tau"] = float(edges[-1] - edges[-2])

    # ---- 2. own conic program on a sample of steps
    drs = np.load(os.path.join(REF, "dlss_drs", "flows_M128.npz"))
    own = []
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        nus, t = d["nus"], d["t"]
        for k in (0, 1, 5, 16, 30, 47):
            tau = float(t[k + 1] - t[k])
            for ent in ("abs", "kl"):
                r = my_solve(nus[k], tau, ent)
                up = P(r["nu"], nus[k], tau); lo = D(r["chi"], nus[k], tau)
                own.append({"m": ex, "k": k, "ent": ent, "status": r["status"], "it": r["iterations"],
                            "G_raw": G_full(r["nu_raw"], r["m_raw"], tau), "obj": r["obj"],
                            "ref_primal": up, "ref_dual": lo, "gap": up - lo,
                            "ref_primal_NK": P(nus[k + 1], nus[k], tau),
                            "max_abs_vs_NK": float(np.abs(r["nu"] - nus[k + 1]).max()),
                            "slack_t": r["slack_t"], "slack_u": r["slack_u"], "res_eq": r["res_eq"],
                            "min_nu_raw": float(r["nu_raw"].min())})
    out["own_formulation"]["rows"] = own
    g = np.array([x["gap"] for x in own])
    out["own_formulation"]["summary"] = {"n": len(own), "gap_max": float(g.max()), "gap_min": float(g.min()),
                                         "n_gap_gt_1e-13": int((g > 1e-13).sum()),
                                         "max_abs_vs_NK_when_certified": float(max(
                                             x["max_abs_vs_NK"] for x in own if x["gap"] <= 1e-13)),
                                         "max_obj_minus_Graw": float(max(abs(x["obj"] - x["G_raw"]) for x in own))}

    # ---- 3. the method under review, evaluated with the reference functions
    rows = []
    t0 = time.time()
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        nus, t = d["nus"], d["t"]
        for k in range(48):
            tau = float(t[k + 1] - t[k])
            r = jc.solve_step_robust(nus[k], tau)
            up = P(r["nu"], nus[k], tau)
            lo = D(r["chi"], nus[k], tau)
            up_nk = P(nus[k + 1], nus[k], tau)
            diff = r["nu"] - nus[k + 1]
            rows.append({"m": ex, "k": k, "tau": tau, "status": r["status"], "attempts": r["attempts"],
                         "variant": r["variant"], "iterations": r["iterations"],
                         "ref_primal_clarabel": up, "ref_dual_clarabel_chi": lo, "ref_gap": up - lo,
                         "ref_primal_NK": up_nk, "NK_gap_with_clarabel_chi": up_nk - lo,
                         "jc_upper_minus_ref": r["upper"] - up, "jc_lower_minus_ref": r["lower"] - lo,
                         "G_raw": G_full(r["nu_raw"], r["m_raw"], tau),
                         "obj_primal": r["obj_primal"], "obj_dual": r["obj_dual"],
                         "res_eq_raw": float(np.abs(L_ref(r["m_raw"]).numpy() - (r["nu_raw"] - nus[k])).max()),
                         "mass_raw_minus_1": float(r["nu_raw"].sum() * DX - 1.0),
                         "min_nu_raw": float(r["nu_raw"].min()),
                         "max_abs_vs_NK": float(np.abs(diff).max()), "l1_vs_NK": float(DX * np.abs(diff).sum()),
                         "drs_value": float(drs["m%d_values" % ex][k]), "drs_lower": float(drs["m%d_lower" % ex][k]),
                         "NK_stored_rel_gap": float(d["gaps"][k])})
    a = lambda key: np.array([x[key] for x in rows], dtype=float)
    out["per_step"]["rows"] = rows
    out["per_step"]["summary"] = {
        "time_s": time.time() - t0,
        "status": {s: [x["status"] for x in rows].count(s) for s in set(x["status"] for x in rows)},
        "attempts_gt1": int((a("attempts") > 1).sum()),
        "ref_gap_max": float(a("ref_gap").max()), "ref_gap_min": float(a("ref_gap").min()),
        "ref_l1_bound_max": float(np.sqrt(2 * np.maximum(a("ref_gap"), 0)).max()),
        "NK_gap_with_clarabel_chi_max": float(a("NK_gap_with_clarabel_chi").max()),
        "NK_gap_with_clarabel_chi_min": float(a("NK_gap_with_clarabel_chi").min()),
        "clarabel_minus_NK_value": [float((a("ref_primal_clarabel") - a("ref_primal_NK")).min()),
                                    float((a("ref_primal_clarabel") - a("ref_primal_NK")).max())],
        "jc_upper_minus_ref_absmax": float(np.abs(a("jc_upper_minus_ref")).max()),
        "jc_lower_minus_ref_absmax": float(np.abs(a("jc_lower_minus_ref")).max()),
        "obj_primal_minus_Graw_absmax": float(np.abs(a("obj_primal") - a("G_raw")).max()),
        "Graw_minus_refprimal": [float((a("G_raw") - a("ref_primal_clarabel")).min()),
                                 float((a("G_raw") - a("ref_primal_clarabel")).max())],
        "res_eq_raw_max": float(a("res_eq_raw").max()), "mass_raw_absmax": float(np.abs(a("mass_raw_minus_1")).max()),
        "min_nu_raw": float(a("min_nu_raw").min()),
        "max_abs_vs_NK": float(a("max_abs_vs_NK").max()), "l1_vs_NK_max": float(a("l1_vs_NK").max()),
        "clarabel_dual_obj_above_upper_count": int((a("obj_dual") > a("ref_primal_clarabel")).sum()),
        "clarabel_dual_obj_minus_upper_max": float((a("obj_dual") - a("ref_primal_clarabel")).max()),
        "clarabel_value_minus_drs_value": [float((a("ref_primal_clarabel") - a("drs_value")).min()),
                                           float((a("ref_primal_clarabel") - a("drs_value")).max())],
    }

    # ---- 4. flows
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        t0 = time.perf_counter()
        rec = jc.flow(ex, M, edges)
        wall = time.perf_counter() - t0
        nus = rec["nus"]
        assert np.abs(nus[0] - d["nus"][0]).max() < 1e-13
        E = np.array([float(ref_entropy(T(n))) for n in nus])
        steps_gap = [P(nus[k + 1], nus[k], edges[k + 1] - edges[k]) for k in range(48)]
        diff = np.abs(nus - d["nus"]).max(axis=1)
        out["flows"]["m%d" % ex] = {
            "wall_s": wall, "status": {s: rec["status"].count(s) for s in set(rec["status"])},
            "attempts_gt1": int(np.sum(np.array(rec["attempts"]) > 1)),
            "gap_abs_max_jc": float(np.max(rec["gap_abs"])),
            "E_final_ref_fn": float(E[-1]), "E_final_NK_stored": float(d["E"][-1]),
            "E_absdiff_max": float(np.abs(E - d["E"]).max()), "E_monotone": bool(np.all(np.diff(E) <= 1e-14)),
            "max_abs_vs_NK_any_time": float(diff.max()), "max_abs_vs_NK_final": float(diff[-1]),
            "smallest_min": float(nus.min()), "t_smallest_min": float(edges[int(nus.min(axis=1).argmin())]),
            "smallest_min_NK": float(d["nus"].min()), "t_smallest_min_NK": float(edges[int(d["nus"].min(axis=1).argmin())]),
            "E0_ref_fn": float(E[0])}

    # float64 operator (exact symbol) for the first step of m = 16: L1 vs sup norm
    d = np.load(os.path.join(REF, "jko_notebook", "jko_m16.npz"))
    r32 = jc.solve_step_robust(d["nus"][0], 1e-6, jc.symbol(M, True))
    r64 = jc.solve_step_robust(d["nus"][0], 1e-6, jc.symbol(M, False))
    dd = r64["nu"] - r32["nu"]
    out["setup"]["float64_vs_float32_first_step"] = {"sup": float(np.abs(dd).max()), "L1_dx_sum": float(DX * np.abs(dd).sum()),
                                                     "gap32": r32["gap_abs"], "gap64": r64["gap_abs"]}
    json.dump(out, open(os.path.join(HERE, "results", "verify_jko_formulation.json"), "w"), indent=1, default=str)
    print(json.dumps({"setup": out["setup"], "own": out["own_formulation"]["summary"],
                      "per_step": out["per_step"]["summary"], "flows": out["flows"]}, indent=1, default=str))


if __name__ == "__main__":
    main()
