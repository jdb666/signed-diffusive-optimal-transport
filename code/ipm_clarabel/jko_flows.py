#!/usr/bin/env python3
"""The four DLSS flows of section 7 computed by Clarabel, compared with the stored Newton-Krylov flows.

Data (59) with exponents 16, 8, 4, 2 and M = 128.  Time grid: t_0 = 0, then t_1 = 1e-6, ..., t_48 = 1e-2 equally
spaced in log t, so the first step runs from 0 to 1e-6 and the 47 others between log-spaced times (first tau =
1e-6, last tau = 1.78e-3); jko_clarabel.log_edges equals the stored grid.  Each step: jko_clarabel.solve_step_robust
(default chain VARIANTS) from the previous Clarabel density.  Every step is then certified rigorously by
jko_clarabel.hp_certificate (interval arithmetic, outside the timing): gap_ub and l1_bound_ub.
Compared with results/jko_notebook/jko_m*.npz (Newton-Krylov, the paper's flows) and results/dlss_drs/flows_M128.npz
(DR-S): densities at every time in the sup norm and in the paper's dx-weighted L1 norm, the entropy, the minimum of
the density.  The wall time printed here is not pinned; the timings are in jko_timing.py.
--rerun-references also reruns the reference Newton-Krylov (experiment_jko_newton.flow_newton) and DR-S
(jko_dr_scaled.flow_drs) flows without their certificates (torch, 1 thread) and checks that Newton-Krylov
reproduces the stored flow.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_flows.py [--exponents 16 8 4 2] [--rerun-references]
Writes results/jko_flows.json and results/jko_flows_M128.npz.
"""
import argparse, json, os, sys, time
import numpy as np

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")
NOTEBOOK = os.path.join(HERE, "..", "notebook")


def rerun_references(exponent, M, edges):
    sys.path.insert(0, NOTEBOOK)
    import torch
    import experiment_jko_newton as nk
    import jko_dr_scaled as drs
    torch.set_num_threads(1)
    t0 = time.perf_counter()
    _, out_nk = nk.flow_newton(exponent, M, edges, certify=False)
    t_nk = time.perf_counter() - t0
    t0 = time.perf_counter()
    _, out_drs = drs.flow_drs(exponent, M, len(edges) - 1, certify=False)
    t_drs = time.perf_counter() - t0
    return {"nk_wall": t_nk, "nk_step_seconds": float(np.sum(out_nk["seconds"])),
            "drs_wall": t_drs, "drs_step_seconds": float(np.sum(out_drs["seconds"])),
            "nk_vs_stored": float(np.abs(np.array(out_nk["nus"]) -
                                         np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % exponent))["nus"]).max())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exponents", type=int, nargs="+", default=[16, 8, 4, 2])
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--rerun-references", action="store_true")
    a = ap.parse_args()
    M = 128
    edges = jc.log_edges(48, 1e-6, 1e-2)
    drs = np.load(os.path.join(REF, "dlss_drs", "flows_M128.npz"))
    nk_times = json.load(open(os.path.join(REF, "jko_solver", "solver_M128.json")))["times"]
    summary, arrays = {}, {}
    for ex in a.exponents:
        ref = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        assert np.allclose(ref["t"], edges, rtol=0, atol=0)
        t0 = time.perf_counter()
        rec = jc.flow(ex, M, edges, threads=a.threads)
        wall = time.perf_counter() - t0
        t0 = time.perf_counter()
        cert = jc.flow_hp_certificates(rec)
        iv_seconds = time.perf_counter() - t0
        gub = np.array([c["gap_ub"] for c in cert])
        l1ub = np.array([c["l1_bound_ub"] for c in cert])
        nus, nus_ref, nus_drs = rec["nus"], ref["nus"], drs["m%d_nus" % ex]
        diff = np.abs(nus - nus_ref).max(axis=1)
        l1diff = np.abs(nus - nus_ref).sum(axis=1) / M
        rel_l1 = np.abs(nus - nus_ref).sum(axis=1) / np.abs(nus_ref).sum(axis=1)
        E = np.array(rec["E"])
        E_ref = np.array([float((n * np.log(n)).sum() / M) for n in nus_ref])      # code entropy (sum nu log nu dx)
        mins, mins_ref = nus.min(axis=1), nus_ref.min(axis=1)
        k_min, k_min_ref = int(mins.argmin()), int(mins_ref.argmin())
        probe = {}
        for target in (1.05e-5, 1.10e-4, 1.16e-3):
            j = int(np.argmin(np.abs(edges - target)))
            probe["t=%.2e" % edges[j]] = float(diff[j])
        row = {
            "exponent": ex, "M": M, "steps": 48, "wall_time": wall,
            "solve_time_sum": float(np.sum(rec["solve_time"])), "total_solve_time_sum": float(np.sum(rec["total_solve_time"])),
            "total_wall_time_sum": float(np.sum(rec["total_wall_time"])),
            "iterations_total": int(np.sum(rec["iterations"])), "iterations_mean": float(np.mean(rec["iterations"])),
            "iterations_min": int(np.min(rec["iterations"])), "iterations_max": int(np.max(rec["iterations"])),
            "solves": int(np.sum(rec["attempts"])), "fallbacks": rec["n_fallbacks"],
            "second_looks": rec["n_second_looks"], "uncertified": rec["n_uncertified"],
            "almost_solved": rec["n_almost_solved"],
            "status": {s: rec["status"].count(s) for s in set(rec["status"])},
            "gap64_max": float(np.max(rec["gap_abs"])), "gap64_min": float(np.min(rec["gap_abs"])),
            "gap_ub_max": float(gub.max()), "gap_ub_min": float(gub.min()), "l1_bound_ub_max": float(l1ub.max()),
            "iv_certificate_seconds": iv_seconds,
            "max_abs_diff_vs_nk_all_times": float(diff.max()), "max_abs_diff_vs_nk_final": float(diff[-1]),
            "L1_diff_vs_nk_all_times": float(l1diff.max()), "L1_diff_vs_nk_final": float(l1diff[-1]),
            "rel_l1_diff_vs_nk_max": float(rel_l1.max()), "max_abs_diff_vs_drs_all_times": float(np.abs(nus - nus_drs).max()),
            "diff_vs_nk_at_probe_times": probe,
            "E0": float(E[0]), "E_final": float(E[-1]), "E_final_ref": float(ref["E"][-1]),
            "E_max_abs_diff": float(np.abs(E - E_ref).max()), "E_monotone": bool(np.all(np.diff(E) <= 1e-14)),
            "min_nu0": float(mins[0]), "smallest_min": float(mins[k_min]), "t_smallest_min": float(edges[k_min]),
            "smallest_min_ref": float(mins_ref[k_min_ref]), "t_smallest_min_ref": float(edges[k_min_ref]),
            "max_contrast_input": float((nus[:-1].max(1) / nus[:-1].min(1)).max()),
            "nk_stored_step_seconds": float(np.sum(nk_times["Newton-CG, m=%d" % ex])),
            "drs_stored_step_seconds": float(np.sum(drs["m%d_seconds" % ex])),
            "drs_stored_iterations": int(np.sum(drs["m%d_iterations" % ex])),
            "per_step": dict({k: [x if not isinstance(x, (np.floating, np.integer)) else float(x) for x in rec[k]]
                              for k in ("iterations", "solve_time", "gap_abs", "attempts", "status", "fallback",
                                        "second_look")}, gap_ub=gub.tolist(), l1_bound_ub=l1ub.tolist()),
            "per_time_max_abs_diff": diff.tolist(), "per_time_L1_diff": l1diff.tolist(), "E": E.tolist()}
        if a.rerun_references:
            row["rerun"] = rerun_references(ex, M, edges)
        summary["m%d" % ex] = row
        arrays["m%d_nus" % ex] = nus
        arrays["m%d_gap" % ex] = np.array(rec["gap_abs"])
        arrays["m%d_gap_ub" % ex] = gub
        print("m=%2d  %.2fs (solve %.2fs, %d IPM iterations, %d solves, fallbacks %d, second looks %d, uncertified %d, "
              "AlmostSolved %d)  gap_ub max %.1e  L1 bound max %.1e  max|nu-nu_NK| %.1e (final %.1e)  L1 %.1e  "
              "E(T) %.4e vs %.4e  min %.3e at t=%.2e (NK %.3e at %.2e)  NK stored %.2fs  DR-S stored %.2fs%s"
              % (ex, wall, row["solve_time_sum"], row["iterations_total"], row["solves"], row["fallbacks"],
                 row["second_looks"], row["uncertified"], row["almost_solved"], row["gap_ub_max"],
                 row["l1_bound_ub_max"], row["max_abs_diff_vs_nk_all_times"], row["max_abs_diff_vs_nk_final"],
                 row["L1_diff_vs_nk_all_times"],
                 row["E_final"], row["E_final_ref"], row["smallest_min"], row["t_smallest_min"],
                 row["smallest_min_ref"], row["t_smallest_min_ref"], row["nk_stored_step_seconds"],
                 row["drs_stored_step_seconds"],
                 ("  rerun NK %.2fs DR-S %.2fs" % (row["rerun"]["nk_step_seconds"], row["rerun"]["drs_step_seconds"]))
                 if a.rerun_references else ""), flush=True)
    tag = "" if a.exponents == [16, 8, 4, 2] else "_" + "_".join(map(str, a.exponents))
    json.dump(summary, open(os.path.join(HERE, "results", "jko_flows%s.json" % tag), "w"), indent=1)
    np.savez_compressed(os.path.join(HERE, "results", "jko_flows_M128%s.npz" % tag), t=edges, **arrays)
    print("wrote results/jko_flows%s.json and results/jko_flows_M128%s.npz" % (tag, tag))


if __name__ == "__main__":
    main()
