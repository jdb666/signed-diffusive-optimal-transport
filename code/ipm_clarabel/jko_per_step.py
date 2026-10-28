#!/usr/bin/env python3
"""Per-step accuracy of Clarabel on the four DLSS flows of section 7 (M = 128, 48 steps on the log grid).

For each flow (exponent 16, 8, 4, 2) and each step k, the stored Newton-Krylov density nu(t_k)
(results/jko_notebook/jko_m*.npz) is the input; Clarabel solves the step with tau = t_{k+1} - t_k, and the
result is compared with the stored nu(t_{k+1}) (max abs, relative L1) and with the reference step value
J_ref = J(nu_ref(t_{k+1})) computed with the reference operator (float32 frequencies, as in the code).
The DR-S values and lower bounds stored in results/dlss_drs/flows_M128.npz are also reported, as drs_value and
drs_lower; they are NOT bounds for these steps: their inputs are the DR-S densities, which differ from the
Newton-Krylov ones by up to 1.1e-8.

Each step is solved by jko_clarabel.solve_step_robust (default chain VARIANTS: first variant L form, kl entropy
cone, sigma = M, relative variables scaled by sqrt(nu0); fallbacks while the gap exceeds 1e-14; a second look when
the accepted result is not Solved).  The certificate is then evaluated rigorously (jko_clarabel.hp_certificate,
interval arithmetic with 133 bits, outside the timing): gap_ub >= J(nu) - D_tau(chi) at Clarabel's density and
multiplier, and nk_gap_ub >= J(nu_NK) - D_tau(chi), which certifies the stored Newton-Krylov density of the paper
with Clarabel's multiplier.  l1_bound_ub and nk_l1_bound_ub are the rigorous L1 bounds of Corollary "Certified step".
The float64 gap_abs is the acceptance screen only (rounding about 1e-15).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_per_step.py [--tol 1e-12] [--threads 1] [--tag name]
Writes results/jko_per_step[_tag].json.
"""
import argparse, json, math, os, sys, time
import numpy as np

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tol", type=float, default=1e-12)
    ap.add_argument("--accept", type=float, default=1e-14)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--exponents", type=int, nargs="+", default=[16, 8, 4, 2])
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    M = 128
    p = jc.symbol(M)
    drs = np.load(os.path.join(REF, "dlss_drs", "flows_M128.npz"))
    record = {"settings": {"variants": list(jc.VARIANTS), "tol": a.tol, "accept": a.accept, "threads": a.threads},
              "flows": {}, "summary": {}}
    for ex in a.exponents:
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        nus, t = d["nus"], d["t"]
        rows = []
        for k in range(48):
            tau = float(t[k + 1] - t[k])
            r = jc.solve_step_robust(nus[k], tau, p, accept=a.accept, tol=a.tol, threads=a.threads)
            ref = nus[k + 1]
            Jref = jc.reduced_value(ref, nus[k], tau, p)
            hp = jc.hp_certificate(r["nu"], r["chi"], nus[k], tau, p)
            hp_nk = jc.hp_certificate(ref, r["chi"], nus[k], tau, p)
            rows.append({
                "k": k, "tau": tau, "certified": r["certified"], "gap_accept": r["gap_accept"],
                "fallback": r["fallback"], "second_look": r["second_look"],
                "upper_ub": hp["upper_ub"], "lower_lb": hp["lower_lb"], "gap_ub": hp["gap_ub"], "gap_hp": hp["gap_hp"],
                "l1_bound_ub": hp["l1_bound_ub"], "nk_upper_ub": hp_nk["upper_ub"], "nk_gap_ub": hp_nk["gap_ub"],
                "nk_gap_hp": hp_nk["gap_hp"], "nk_l1_bound_ub": hp_nk["l1_bound_ub"],
                "J64_minus_Jhp": r["upper"] - hp["upper_hp"],
                "D64_minus_Dhp": r["lower"] - hp["lower_hp"],
                "clarabel_dual_minus_upper_hp": r["obj_dual"] - hp["upper_hp"], "contrast_in": float(nus[k].max() / nus[k].min()),
                "status": r["status"], "iterations": r["iterations"], "solve_time": r["solve_time"],
                "wall_time": r["wall_time"] + r["build_time"], "attempts": r["attempts"],
                "variant": r["variant"], "total_solve_time": r["total_solve_time"],
                "total_wall_time": r["total_wall_time"],
                "upper": r["upper"], "lower": r["lower"], "gap_abs": r["gap_abs"], "l1_bound": r["l1_bound"],
                "J_ref": Jref, "code_value_ref": jc.code_value(ref, nus[k], tau, p),
                "upper_minus_Jref": r["upper"] - Jref, "Jref_minus_lower": Jref - r["lower"],
                "drs_value": float(drs["m%d_values" % ex][k]), "drs_lower": float(drs["m%d_lower" % ex][k]),
                "max_abs_diff": float(np.abs(r["nu"] - ref).max()),
                "rel_l1_diff": float(np.abs(r["nu"] - ref).sum() / np.abs(ref).sum()),
                "clarabel_obj_primal": r["obj_primal"], "clarabel_obj_dual": r["obj_dual"],
                "clarabel_dual_minus_lower": r["obj_dual"] - r["lower"],
                "clarabel_dual_minus_upper": r["obj_dual"] - r["upper"],
                "r_prim": r["r_prim"], "r_dual": r["r_dual"], "mass_error": r["mass_error"],
                "min_nu_raw": r["min_nu_raw"], "gamma": r["gamma"]})
        g = np.array([x["gap_abs"] for x in rows])
        ghp = np.array([x["gap_ub"] for x in rows])
        gnk = np.array([x["nk_gap_ub"] for x in rows])
        st = [x["status"] for x in rows]
        summary = {
            "status": {u: st.count(u) for u in sorted(set(st))}, "certified": sum(x["certified"] for x in rows),
            "fallbacks": sum(x["fallback"] for x in rows), "second_looks": sum(x["second_look"] for x in rows),
            "solves": sum(x["attempts"] for x in rows), "uncertified": sum(not x["certified"] for x in rows),
            "almost_solved": st.count("AlmostSolved"),
            "iterations": [min(x["iterations"] for x in rows), max(x["iterations"] for x in rows),
                           float(np.mean([x["iterations"] for x in rows]))],
            "gap64": [float(g.min()), float(g.max())], "l1_bound64_max": max(x["l1_bound"] for x in rows),
            "gap_ub": [float(ghp.min()), float(ghp.max())], "negative_gap_ub": int((ghp < 0).sum()),
            "gap_hp_min": min(x["gap_hp"] for x in rows), "l1_bound_ub_max": max(x["l1_bound_ub"] for x in rows),
            "nk_gap_ub": [float(gnk.min()), float(gnk.max())], "nk_l1_bound_ub_max": max(x["nk_l1_bound_ub"] for x in rows),
            "J64_rounding_max": max(abs(x["J64_minus_Jhp"]) for x in rows),
            "D64_rounding_max": max(abs(x["D64_minus_Dhp"]) for x in rows),
            "max_abs_diff": max(x["max_abs_diff"] for x in rows), "rel_l1_diff_max": max(x["rel_l1_diff"] for x in rows),
            "upper_minus_Jref": [min(x["upper_minus_Jref"] for x in rows), max(x["upper_minus_Jref"] for x in rows)],
            "clarabel_dual_above_upper_hp": sum(x["clarabel_dual_minus_upper_hp"] > 0 for x in rows),
            "clarabel_dual_minus_upper_hp_max": max(x["clarabel_dual_minus_upper_hp"] for x in rows),
            "total_wall_time": sum(x["total_wall_time"] for x in rows),
            "max_contrast_input": max(x["contrast_in"] for x in rows), "k0": {
                key: rows[0][key] for key in ("status", "iterations", "total_wall_time", "upper", "J_ref", "gap_ub",
                                              "max_abs_diff")}}
        record["flows"]["m%d" % ex] = rows
        record["summary"]["m%d" % ex] = summary
        dn = np.array([x["max_abs_diff"] for x in rows])
        st = [x["status"] for x in rows]
        print("m=%2d Solved %2d/48 (AlmostSolved %d)  certified %2d/48  fallbacks %d  second looks %d  gap64 max %.1e  "
              "gap_ub [%.1e, %.1e]  L1 bound ub max %.1e  NK gap_ub max %.1e  NK L1 ub max %.1e  max|nu-ref| %.1e  "
              "it %d-%d (mean %.1f)  solves %d  solve %.2fs  wall %.2fs"
              % (ex, st.count("Solved"), st.count("AlmostSolved"), summary["certified"], summary["fallbacks"],
                 summary["second_looks"], g.max(), ghp.min(), ghp.max(), summary["l1_bound_ub_max"],
                 gnk.max(), summary["nk_l1_bound_ub_max"], dn.max(),
                 min(x["iterations"] for x in rows), max(x["iterations"] for x in rows),
                 np.mean([x["iterations"] for x in rows]), summary["solves"],
                 sum(x["total_solve_time"] for x in rows), sum(x["total_wall_time"] for x in rows)), flush=True)
    name = "jko_per_step%s.json" % (("_" + a.tag) if a.tag else "")
    json.dump(record, open(os.path.join(HERE, "results", name), "w"), indent=1)
    print("wrote results/" + name)


if __name__ == "__main__":
    main()
