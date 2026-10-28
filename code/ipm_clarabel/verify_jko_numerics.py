#!/usr/bin/env python3
"""Independent check of the Clarabel JKO claims (reviewer script; does not overwrite the agent's results).

Subcommands (each writes results/verify_jko_<name>.json):
  perstep   rerun the 192 per-step solves from the stored Newton-Krylov inputs (jko_clarabel.solve_step_robust),
            compare statuses, iterations, gaps, density differences with results/jko_per_step.json; time with a
            warm-up, OMP/MKL/OpenBLAS = 1 thread.
  flows     rerun the Clarabel flows, then re-time Newton-Krylov and DR-S (no certificate) with torch 1 and 4 threads,
            interleaved, `--repeat` times.
  hpcert    the certificate in 40-digit arithmetic: J(nu) and D_tau(chi) recomputed with mpmath from the float64
            data (nu, chi, nu0, symbol), with the exact mass of nu0 (no unit-mass assumption); also the plain
            Lagrangian dual <chi,nu0> + 1 - <exp s,1> and Clarabel's own dual objective.
  stress    harder cases: float64 operator on the 192 inputs; Clarabel tol 1e-14 primary variant only; primary
            variant alone (no fallback); higher contrast eps = 1e-5, 1e-6 (flow m=16, against Newton-Krylov);
            first step tau = 1e-8; a single step at a given M.
  bigflow   the whole m = 16 flow at a given M (default 1024) with the robust solver.
  misc      float32 vs float64 operator (sup and dx-weighted L1), gamma = 1 on the 192 inputs, contrast 1e5 flow against
            a DR-S flow (--drs-nus, saved by the reviewer), the M = 256 flow (--flow256).
  contrastfix  contrast 1e7, 1e8: the fallback chain with and without (L, kl, sigma = 1); Newton-Krylov's own
            certificate at contrast 1e5.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 verify_jko_numerics.py <subcommand> [options]
Note (fix pass): the 'primary only' and 'orig' chains refer to jko_clarabel.VARIANTS_BUILD, the chain reviewed
here; the default chain of jko_clarabel (VARIANTS) has changed since, so the other subcommands now test the new
chain.
"""
import argparse, json, math, os, sys, time, resource

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")
NOTEBOOK = os.path.join(HERE, "..", "notebook")
EXPS = (16, 8, 4, 2)


def save(name, obj):
    path = os.path.join(HERE, "results", "verify_jko_%s.json" % name)
    json.dump(obj, open(path, "w"), indent=1, default=float)
    print("wrote", path, flush=True)


def stored_inputs(ex):
    d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
    return d["nus"], d["t"]


# ------------------------------------------------------------------------------------------------------------
def cmd_perstep(a):
    M = 128
    p = jc.symbol(M)
    stored = json.load(open(os.path.join(HERE, "results", "jko_per_step.json")))["flows"]
    nus, t = stored_inputs(16)
    jc.solve_step_robust(nus[5], float(t[6] - t[5]), p)          # warm-up
    out = {"threads": 1, "flows": {}}
    for ex in EXPS:
        nus, t = stored_inputs(ex)
        rows = []
        t0 = time.perf_counter()
        for k in range(48):
            tau = float(t[k + 1] - t[k])
            r = jc.solve_step_robust(nus[k], tau, p)
            ref = nus[k + 1]
            Jref = jc.reduced_value(ref, nus[k], tau, p)
            rows.append({"k": k, "status": r["status"], "iterations": r["iterations"], "attempts": r["attempts"],
                         "gap": r["gap_abs"], "upper": r["upper"], "lower": r["lower"], "Jref": Jref,
                         "dnu": float(np.abs(r["nu"] - ref).max()),
                         "rel_l1": float(np.abs(r["nu"] - ref).sum() / np.abs(ref).sum()),
                         "wall": r["total_wall_time"], "solve": r["total_solve_time"],
                         "clar_dual_minus_upper": r["obj_dual"] - r["upper"], "r_dual": r["r_dual"],
                         "flip": bool(r.get("chi_sign_flipped", False))})
        wall = time.perf_counter() - t0
        srows = stored["m%d" % ex]
        same_status = sum(x["status"] == y["status"] for x, y in zip(rows, srows))
        same_iter = sum(x["iterations"] == y["iterations"] for x, y in zip(rows, srows))
        g = np.array([x["gap"] for x in rows])
        st = [x["status"] for x in rows]
        s = {"status": {u: st.count(u) for u in set(st)}, "same_status_as_stored": same_status,
             "same_iterations_as_stored": same_iter, "iter_min": min(x["iterations"] for x in rows),
             "iter_max": max(x["iterations"] for x in rows), "iter_mean": float(np.mean([x["iterations"] for x in rows])),
             "gap_min": float(g.min()), "gap_max": float(g.max()),
             "l1_bound_max": float(np.sqrt(2 * np.maximum(g, 0)).max()),
             "dnu_max": max(x["dnu"] for x in rows), "rel_l1_max": max(x["rel_l1"] for x in rows),
             "upper_minus_Jref": [float(min(x["upper"] - x["Jref"] for x in rows)),
                                  float(max(x["upper"] - x["Jref"] for x in rows))],
             "attempts_gt1": sum(x["attempts"] > 1 for x in rows), "wall_48": wall,
             "sum_wall_steps": sum(x["wall"] for x in rows), "stored_sum_wall_steps": sum(y["total_wall_time"] for y in srows),
             "clar_dual_above_upper": sum(x["clar_dual_minus_upper"] > 0 for x in rows),
             "clar_dual_minus_upper_max": max(x["clar_dual_minus_upper"] for x in rows),
             "r_dual_max": max(x["r_dual"] for x in rows), "flips": sum(x["flip"] for x in rows),
             "k0": rows[0]}
        out["flows"]["m%d" % ex] = {"summary": s, "rows": rows}
        print("m=%d" % ex, json.dumps({k: v for k, v in s.items() if k != "k0"}), flush=True)
        print("   k0", json.dumps(rows[0]), flush=True)
    save("perstep", out)


# ------------------------------------------------------------------------------------------------------------
def cmd_flows(a):
    sys.path.insert(0, NOTEBOOK)
    import torch
    import experiment_jko_newton as nk
    import jko_dr_scaled as drs
    M = 128
    edges = jc.log_edges(48, 1e-6, 1e-2)
    # warm-ups
    jc.flow(16, M, edges[:4])
    torch.set_num_threads(1)
    nk.flow_newton(16, M, edges[:4], certify=False)
    drs.flow_drs(16, M, 3, certify=False)
    res = {}
    for ex in a.exponents:
        ref = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        row = {"clarabel": [], "nk1": [], "nk4": [], "drs1": [], "drs4": []}
        for rep in range(a.repeat):
            t0 = time.perf_counter()
            rec = jc.flow(ex, M, edges)
            w = time.perf_counter() - t0
            st = rec["status"]
            row["clarabel"].append(w)
            if rep == 0:
                row["clarabel_status"] = {u: st.count(u) for u in set(st)}
                row["clarabel_attempts_gt1"] = int(np.sum(np.array(rec["attempts"]) > 1))
                row["clarabel_iter_total"] = int(np.sum(rec["iterations"]))
                row["clarabel_gap_max"] = float(np.max(rec["gap_abs"]))
                row["clarabel_l1_bound_max"] = float(np.max(rec["l1_bound"]))
                diff = np.abs(rec["nus"] - ref["nus"]).max(axis=1)
                row["diff_vs_nk_max"] = float(diff.max())
                row["diff_vs_nk_final"] = float(diff[-1])
                row["E_final"] = float(rec["E"][-1])
                mins = rec["nus"].min(axis=1)
                row["smallest_min"] = [float(mins.min()), float(edges[int(mins.argmin())])]
                mref = ref["nus"].min(axis=1)
                row["smallest_min_nk"] = [float(mref.min()), float(edges[int(mref.argmin())])]
            for th in (1, 4):
                torch.set_num_threads(th)
                t0 = time.perf_counter()
                _, o = nk.flow_newton(ex, M, edges, certify=False)
                row["nk%d" % th].append({"wall": time.perf_counter() - t0, "step_seconds": float(np.sum(o["seconds"]))})
                t0 = time.perf_counter()
                _, o = drs.flow_drs(ex, M, len(edges) - 1, certify=False)
                row["drs%d" % th].append({"wall": time.perf_counter() - t0, "step_seconds": float(np.sum(o["seconds"])),
                                          "iterations": int(np.sum(o["iterations"]))})
        res["m%d" % ex] = row
        print("m=%d" % ex, json.dumps(row), flush=True)
    res["load_average"] = os.getloadavg()
    save("flows" + ("_" + a.tag if a.tag else ""), res)


# ------------------------------------------------------------------------------------------------------------
def hp_tools(M, sym, dps=40):
    import mpmath as mp
    mp.mp.dps = dps
    dx = mp.mpf(1) / M
    # circulant first column of the real multiplier with rfft symbol sym (Nyquist included for even M)
    w = [1] + [2] * (M // 2 - 1) + ([1] if M % 2 == 0 else [2])
    if M % 2 == 1:
        w = [1] + [2] * (M // 2)
    cosd = [mp.cos(2 * mp.pi * d / M) for d in range(M)]

    def column(s):
        col = []
        for d in range(M):
            acc = mp.mpf(0)
            for k in range(len(s)):
                acc += w[k] * s[k] * cosd[(k * d) % M]
            col.append(acc / M)
        return col

    symL = [mp.mpf(float(v)) for v in sym]                   # the float64 symbol, taken as exact
    symC = [mp.mpf(0)] + [1 / v for v in symL[1:]]            # its exact inverse on mean-zero functions
    colL = column(symL)
    colC = column(symC)

    def apply(col, f):
        return [mp.fsum(col[(i - j) % M] * f[j] for j in range(M)) for i in range(M)]

    def J(nu, nu0, tau):
        nu = [mp.mpf(float(v)) for v in nu]
        nu0 = [mp.mpf(float(v)) for v in nu0]
        m0 = dx * mp.fsum(nu0)
        scale = m0 / (dx * mp.fsum(nu))
        nu = [v * scale for v in nu]                  # same mass as nu0, exactly (to 40 digits)
        raw = apply(colC, [a_ - b_ for a_, b_ in zip(nu, nu0)])
        inv = [1 / v for v in nu]
        c = mp.fsum(r * i for r, i in zip(raw, inv)) / mp.fsum(inv)
        m = [r - c for r in raw]
        # check the constraint L m = nu - nu0 to hp
        Lm = apply(colL, m)
        cons = max(abs(Lm[i] - (nu[i] - nu0[i])) for i in range(M))
        A = dx * mp.fsum(mi * mi / v for mi, v in zip(m, nu)) / (2 * mp.mpf(tau))
        E = dx * mp.fsum(v * mp.log(v) - v + 1 for v in nu)
        return A + E, cons, m0

    def D(chi, nu0, tau):
        chi = [mp.mpf(float(v)) for v in chi]
        nu0 = [mp.mpf(float(v)) for v in nu0]
        m0 = dx * mp.fsum(nu0)
        Lchi = apply(colL, chi)
        s = [c + mp.mpf(tau) / 2 * l * l for c, l in zip(chi, Lchi)]
        Z = dx * mp.fsum(mp.exp(v) for v in s)
        base = dx * mp.fsum(c * n for c, n in zip(chi, nu0))
        plain = base + 1 - Z                                   # plain Lagrangian dual, valid for every chi
        best = base + 1 - m0 + m0 * mp.log(m0) - m0 * mp.log(Z)  # sup over constant shifts, exact mass m0
        return best, plain

    return mp, J, D


def cmd_hpcert(a):
    M = 128
    p = jc.symbol(M)
    mp, J, D = hp_tools(M, p, a.dps)
    rows = []
    for ex in a.exponents:
        nus, t = stored_inputs(ex)
        ks = range(48) if a.all else a.steps
        for k in ks:
            tau = float(t[k + 1] - t[k])
            r = jc.solve_step_robust(nus[k], tau, p)
            Jh, cons, m0 = J(r["nu"], nus[k], tau)
            Dh, plain = D(r["chi"], nus[k], tau)
            # Clarabel's own dual objective, and the NK stored density's value
            Jnk, _, _ = J(nus[k + 1], nus[k], tau)
            row = {"ex": ex, "k": k, "tau": tau, "J64": r["upper"], "D64": r["lower"], "gap64": r["gap_abs"],
                   "Jhp_minus_J64": float(Jh - r["upper"]), "Dhp_minus_D64": float(Dh - r["lower"]),
                   "gap_hp": float(Jh - Dh), "plain_dual_gap_hp": float(Jh - plain), "constraint_hp": float(cons),
                   "mass_nu0_minus_1": float(m0 - 1), "clarabel_dual_obj_minus_Jhp": float(r["obj_dual"] - Jh),
                   "Jnk_hp_minus_Dhp": float(Jnk - Dh), "status": r["status"]}
            rows.append(row)
            print(json.dumps(row), flush=True)
    g = np.array([x["gap_hp"] for x in rows])
    summ = {"n": len(rows), "gap_hp_min": float(g.min()), "gap_hp_max": float(g.max()),
            "negative_gap_hp": int((g < 0).sum()),
            "max_abs_J_rounding": max(abs(x["Jhp_minus_J64"]) for x in rows),
            "max_abs_D_rounding": max(abs(x["Dhp_minus_D64"]) for x in rows),
            "l1_bound_hp_max": float(np.sqrt(2 * np.maximum(g, 0)).max()),
            "clarabel_dual_above_Jhp": sum(x["clarabel_dual_obj_minus_Jhp"] > 0 for x in rows),
            "clarabel_dual_minus_Jhp_max": max(x["clarabel_dual_obj_minus_Jhp"] for x in rows),
            "Jnk_minus_D_min": min(x["Jnk_hp_minus_Dhp"] for x in rows)}
    print(json.dumps(summ), flush=True)
    save("hpcert" + ("_" + a.tag if a.tag else ""), {"summary": summ, "rows": rows})


# ------------------------------------------------------------------------------------------------------------
def run192(p, solver_fn):
    rows = []
    for ex in EXPS:
        nus, t = stored_inputs(ex)
        for k in range(48):
            tau = float(t[k + 1] - t[k])
            r = solver_fn(nus[k], tau, p)
            rows.append({"ex": ex, "k": k, "status": r["status"], "iterations": r["iterations"],
                         "gap": r["gap_abs"], "attempts": r.get("attempts", 1),
                         "dnu_vs_stored": float(np.abs(r["nu"] - nus[k + 1]).max()), "solve": r["solve_time"]})
    g = np.array([x["gap"] for x in rows])
    st = [x["status"] for x in rows]
    return {"status": {u: st.count(u) for u in set(st)}, "gap_max": float(g.max()), "gap_min": float(g.min()),
            "n_gap_gt_1e-14": int((g > 1e-14).sum()), "n_gap_gt_1e-13": int((g > 1e-13).sum()),
            "attempts_gt1": sum(x["attempts"] > 1 for x in rows),
            "iter_max": max(x["iterations"] for x in rows), "dnu_vs_stored_max": max(x["dnu_vs_stored"] for x in rows),
            "solve_total": sum(x["solve"] for x in rows),
            "worst": sorted(rows, key=lambda x: -x["gap"])[:5]}


def cmd_stress(a):
    out = {}
    M = 128
    if "f64" in a.cases:
        p64 = jc.symbol(M, code_freq=False)
        out["f64_robust"] = run192(p64, lambda nu, tau, p: jc.solve_step_robust(nu, tau, p))
        print("f64_robust", json.dumps({k: v for k, v in out["f64_robust"].items() if k != "worst"}), flush=True)
        out["f64_primary_only"] = run192(p64, lambda nu, tau, p: jc.solve_step_robust(nu, tau, p, variants=jc.VARIANTS_BUILD[:1]))
        print("f64_primary_only", json.dumps({k: v for k, v in out["f64_primary_only"].items() if k != "worst"}), flush=True)
    if "tol14" in a.cases:
        p = jc.symbol(M)
        out["tol1e-14_primary"] = run192(p, lambda nu, tau, p: jc.solve_step_robust(nu, tau, p, tol=1e-14,
                                                                                       variants=jc.VARIANTS_BUILD[:1]))
        print("tol1e-14_primary", json.dumps({k: v for k, v in out["tol1e-14_primary"].items() if k != "worst"}), flush=True)
        out["tol1e-10_primary"] = run192(p, lambda nu, tau, p: jc.solve_step_robust(nu, tau, p, tol=1e-10,
                                                                                       variants=jc.VARIANTS_BUILD[:1]))
        print("tol1e-10_primary", json.dumps({k: v for k, v in out["tol1e-10_primary"].items() if k != "worst"}), flush=True)
    if "contrast" in a.cases:
        sys.path.insert(0, NOTEBOOK)
        import torch
        import experiment_jko_newton as nk
        torch.set_num_threads(1)
        p = jc.symbol(M)
        edges = jc.log_edges()
        for eps in a.eps:
            nu0 = jc.initial_datum(16, M, eps)
            t0 = time.perf_counter()
            rec = jc.flow(16, M, edges, nu_start=nu0)
            w = time.perf_counter() - t0
            row = {"eps": eps, "contrast0": float(nu0.max() / nu0.min()), "wall": w,
                   "status": {u: rec["status"].count(u) for u in set(rec["status"])},
                   "attempts_gt1": int(np.sum(np.array(rec["attempts"]) > 1)),
                   "gap_max": float(np.max(rec["gap_abs"])), "n_gap_gt_1e-14": int(np.sum(np.array(rec["gap_abs"]) > 1e-14)),
                   "iter_max": int(np.max(rec["iterations"])), "iter_total": int(np.sum(rec["iterations"])),
                   "smallest_min": float(rec["nus"].min()),
                   "max_contrast": float((rec["nus"].max(1) / rec["nus"].min(1)).max()),
                   "gaps": [float(x) for x in rec["gap_abs"]], "statuses": rec["status"]}
            try:
                t0 = time.perf_counter()
                _, o = nk.flow_newton(16, M, edges, eps=eps, certify=False)
                row["nk_wall"] = time.perf_counter() - t0
                nk_nus = np.array(o["nus"])
                row["diff_vs_nk_max"] = float(np.abs(rec["nus"] - nk_nus).max())
                row["diff_vs_nk_final"] = float(np.abs(rec["nus"][-1] - nk_nus[-1]).max())
                row["nk_smallest_min"] = float(nk_nus.min())
                # certify the NK steps with the paper's dual at Clarabel's chi is not possible; report J(NK) - D(Clarabel chi)
            except Exception as exc:  # pragma: no cover
                row["nk_error"] = repr(exc)
            out["contrast_eps%g" % eps] = row
            print("contrast", json.dumps({k: v for k, v in row.items() if k not in ("gaps", "statuses")}), flush=True)
    if "tau8" in a.cases:
        p = jc.symbol(M)
        rows = []
        for ex in EXPS:
            nu0 = jc.initial_datum(ex, M)
            for tau in (1e-8, 1e-10):
                r = jc.solve_step_robust(nu0, tau, p)
                rows.append({"ex": ex, "tau": tau, "status": r["status"], "iterations": r["iterations"],
                             "gap": r["gap_abs"], "attempts": r["attempts"], "variant": r["variant"],
                             "dnu_vs_nu0": float(np.abs(r["nu"] - nu0).max()), "wall": r["total_wall_time"]})
                print("tau", json.dumps(rows[-1]), flush=True)
        out["small_tau"] = rows
    if "single" in a.cases:
        for M1 in a.Ms:
            p = jc.symbol(M1)
            nu0 = jc.initial_datum(16, M1)
            Ld = jc.dense_operator(p, M1)
            jc.solve_step(jc.initial_datum(16, 64), 1e-6, jc.symbol(64), form="L", ent="kl", sigma=64.0,
                          settings=jc.default_settings())                # warm-up
            t0 = time.perf_counter()
            r = jc.solve_step(nu0, 1e-6, p, form="L", ent="kl", sigma=float(M1),
                              settings=jc.default_settings(tol=1e-12, solver="qdldl", threads=1), Ldense=Ld)
            w = time.perf_counter() - t0
            row = {"M": M1, "status": r["status"], "iterations": r["iterations"], "solve_time": r["solve_time"],
                   "wall": w, "gap": r["gap_abs"], "upper": r["upper"], "nnzA": r["nnzA"],
                   "peak_rss_MB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
                   "load": os.getloadavg()}
            out["single_M%d" % M1] = row
            print("single", json.dumps(row), flush=True)
    save("stress" + ("_" + a.tag if a.tag else ""), out)


def cmd_bigflow(a):
    M = a.M
    edges = jc.log_edges()
    t0 = time.perf_counter()
    p = jc.symbol(M)
    nu = jc.initial_datum(16, M)
    rows = []
    for k, tau in enumerate(np.diff(edges)):
        r = jc.solve_step_robust(nu, float(tau), p)
        nu = r["nu"]
        rows.append({"k": k, "status": r["status"], "iterations": r["iterations"], "attempts": r["attempts"],
                     "gap": r["gap_abs"], "wall": r["total_wall_time"], "min": float(nu.min()),
                     "elapsed": time.perf_counter() - t0})
        print(json.dumps(rows[-1]), flush=True)
        save("bigflow_M%d" % M, {"M": M, "rows": rows, "partial": k < 47})
    d = np.load(os.path.join(REF, "drs_refine", "dlss_m16_M%d_S48.npz" % M))
    summ = {"M": M, "wall": time.perf_counter() - t0, "attempts_gt1": sum(x["attempts"] > 1 for x in rows),
            "gap_max": max(x["gap"] for x in rows), "n_gap_gt_1e-14": sum(x["gap"] > 1e-14 for x in rows),
            "final_diff_vs_drs": float(np.abs(nu - d["final"]).max()), "drs_total_seconds": float(d["total_seconds"]),
            "peak_rss_MB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0}
    print(json.dumps(summ), flush=True)
    save("bigflow_M%d" % M, {"summary": summ, "rows": rows, "partial": False})


def cmd_misc(a):
    out = {}
    M = 128
    p32, p64 = jc.symbol(M), jc.symbol(M, code_freq=False)
    nus, t = stored_inputs(16)
    # (a) float32 against float64 operator, first step: sup and L1 (dx-weighted) differences
    r32 = jc.solve_step_robust(nus[0], float(t[1] - t[0]), p32)
    r64 = jc.solve_step_robust(nus[0], float(t[1] - t[0]), p64)
    d = r64["nu"] - r32["nu"]
    out["f32_vs_f64_step0"] = {"sup": float(np.abs(d).max()), "L1_dx": float(np.abs(d).sum() / M),
                               "sup_vs_stored_64": float(np.abs(r64["nu"] - nus[1]).max()),
                               "L1_vs_stored_64": float(np.abs(r64["nu"] - nus[1]).sum() / M),
                               "L1_vs_stored_32": float(np.abs(r32["nu"] - nus[1]).sum() / M)}
    print("f32_vs_f64", json.dumps(out["f32_vs_f64_step0"]), flush=True)
    # (b) gamma = 1 (plain conic form), L/abs/sigma=1/qdldl, on the 192 stored inputs
    def g1(nu, tau, p):
        r = jc.solve_step(nu, tau, p, form="L", ent="abs", gamma=1.0, sigma=1.0,
                          settings=jc.default_settings(tol=1e-12), Ldense=jc.dense_operator(p, M))
        return r
    res = run192(p32, g1)
    out["gamma1"] = {k: v for k, v in res.items() if k != "worst"}
    print("gamma1", json.dumps(out["gamma1"]), flush=True)
    # (c) contrast 1e5: Clarabel flow against a DR-S flow saved by the reviewer (if present)
    path = a.drs_nus
    if path and os.path.exists(path):
        nu0 = jc.initial_datum(16, M, 1e-5)
        rec = jc.flow(16, M, jc.log_edges(), nu_start=nu0)
        dn = np.load(path)
        out["contrast1e5_vs_drs"] = {"sup_all_times": float(np.abs(rec["nus"] - dn).max()),
                                     "sup_final": float(np.abs(rec["nus"][-1] - dn[-1]).max()),
                                     "rel_sup_all_times": float((np.abs(rec["nus"] - dn).max(1) / dn.max(1)).max())}
        print("contrast1e5_vs_drs", json.dumps(out["contrast1e5_vs_drs"]), flush=True)
    # (d) the M = 256 flow (claimed 13.6 s, 1 fallback)
    if a.flow256:
        d256 = np.load(os.path.join(REF, "drs_refine", "dlss_m16_M256_S48.npz"))
        t0 = time.perf_counter()
        rec = jc.flow(16, 256, jc.log_edges())
        out["flow_M256"] = {"wall": time.perf_counter() - t0, "attempts_gt1": int(np.sum(np.array(rec["attempts"]) > 1)),
                            "gap_max": float(np.max(rec["gap_abs"])),
                            "final_diff_vs_drs": float(np.abs(rec["nus"][-1] - d256["final"]).max()),
                            "drs_total_seconds": float(d256["total_seconds"]),
                            "status": {u: rec["status"].count(u) for u in set(rec["status"])}}
        print("flow_M256", json.dumps(out["flow_M256"]), flush=True)
    save("misc", out)


def cmd_contrastfix(a):
    """Contrast 1e7, 1e8 (eps = 1e-7, 1e-8): VARIANTS against VARIANTS with (L, kl, sigma = 1, qdldl) inserted second;
    the first step at eps = 1e-8 under several settings; Newton-Krylov's own certificate at eps = 1e-5."""
    M = 128
    edges = jc.log_edges()
    p = jc.symbol(M)
    out = {}
    ext = jc.VARIANTS_BUILD[:1] + ({"form": "L", "ent": "kl", "sigma": 1.0, "solver": "qdldl"},) + jc.VARIANTS_BUILD[1:]
    for eps in (1e-7, 1e-8):
        for name, var in (("orig", jc.VARIANTS_BUILD), ("ext", ext)):
            t0 = time.perf_counter()
            rec = jc.flow(16, M, edges, nu_start=jc.initial_datum(16, M, eps), variants=var, second_look=False,
                          hp_window=0.0, on_uncertified="ignore")
            g = np.array(rec["gap_abs"])
            row = {"wall": time.perf_counter() - t0, "n_gap_gt_1e-14": int((g > 1e-14).sum()), "gap_max": float(g.max()),
                   "fallbacks": int(np.sum(np.array(rec["attempts"]) > 1)), "iter_max": int(max(rec["iterations"])),
                   "smallest_min": float(rec["nus"].min())}
            out["eps%g_%s" % (eps, name)] = row
            print(eps, name, json.dumps(row), flush=True)
    nu0 = jc.initial_datum(16, M, 1e-8)
    tau = float(edges[1] - edges[0])
    Ld = jc.dense_operator(p, M)
    for name, kw in (("L_kl_sigmaM", dict(sigma=float(M))), ("L_kl_sigma1", dict(sigma=1.0))):
        r = jc.solve_step(nu0, tau, p, form="L", ent="kl", settings=jc.default_settings(tol=1e-12, max_iter=1000),
                          Ldense=Ld, **kw)
        out["first_step_eps1e-8_" + name] = {"status": r["status"], "iterations": r["iterations"], "gap": r["gap_abs"]}
        print(name, json.dumps(out["first_step_eps1e-8_" + name]), flush=True)
    sys.path.insert(0, NOTEBOOK)
    import torch
    import experiment_jko_newton as nk
    torch.set_num_threads(4)
    t0 = time.perf_counter()
    _, o = nk.flow_newton(16, M, edges, eps=1e-5, certify=True)
    g = np.array(o["gaps"])
    out["nk_eps1e-5"] = {"wall": time.perf_counter() - t0, "rel_gap_max": float(g.max()), "rel_gap_min": float(g.min()),
                         "newton_iters_max": int(max(o["iters"])), "steps_at_maxit_60": int(sum(i >= 60 for i in o["iters"])),
                         "smallest_min": float(np.array(o["nus"]).min())}
    print("nk", json.dumps(out["nk_eps1e-5"]), flush=True)
    save("contrastfix", out)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("perstep")
    f = sub.add_parser("flows")
    f.add_argument("--exponents", type=int, nargs="+", default=list(EXPS))
    f.add_argument("--repeat", type=int, default=1)
    f.add_argument("--tag", default="")
    h = sub.add_parser("hpcert")
    h.add_argument("--exponents", type=int, nargs="+", default=list(EXPS))
    h.add_argument("--steps", type=int, nargs="+", default=[0, 16, 19, 47])
    h.add_argument("--all", action="store_true")
    h.add_argument("--dps", type=int, default=40)
    h.add_argument("--tag", default="")
    s = sub.add_parser("stress")
    s.add_argument("--cases", nargs="+", default=["f64", "tol14", "contrast", "tau8"])
    s.add_argument("--eps", type=float, nargs="+", default=[1e-5, 1e-6])
    s.add_argument("--Ms", type=int, nargs="+", default=[1024])
    s.add_argument("--tag", default="")
    b = sub.add_parser("bigflow")
    b.add_argument("--M", type=int, default=1024)
    c = sub.add_parser("misc")
    c.add_argument("--drs-nus", default="")
    c.add_argument("--flow256", action="store_true")
    sub.add_parser("contrastfix")
    a = ap.parse_args()
    {"perstep": cmd_perstep, "flows": cmd_flows, "hpcert": cmd_hpcert, "stress": cmd_stress,
     "bigflow": cmd_bigflow, "misc": cmd_misc, "contrastfix": cmd_contrastfix}[a.cmd](a)


if __name__ == "__main__":
    main()
