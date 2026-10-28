#!/usr/bin/env python3
"""The flow m = 16 by Clarabel at M = 256, 512 (48 steps), against the DR-S flows of results/drs_refine.

Compared: the final density, the density at the time of the smallest minimum (key at_min), the minimum and the
entropy at every time, and the time (DR-S total_seconds stored).  The chain is jko_clarabel.VARIANTS; the
stored results/jko_flows_refined.json of the build agent used the old chain (VARIANTS_BUILD).  The rigorous
certificates of these flows are in results/jko_chain_check_refine.json (jko_chain_check.py --group refine --iv).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_flows_refined.py [--Ms 256 512]     Writes results/jko_flows_refined.json.
"""
import argparse, json, os, time
import numpy as np

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--Ms", type=int, nargs="+", default=[256, 512])
    a = ap.parse_args()
    path = os.path.join(HERE, "results", "jko_flows_refined.json")
    out = json.load(open(path)) if os.path.exists(path) else {}
    for M in a.Ms:
        d = np.load(os.path.join(REF, "drs_refine", "dlss_m16_M%d_S48.npz" % M))
        edges = jc.log_edges()
        assert np.allclose(d["t"], edges)
        t0 = time.perf_counter()
        rec = jc.flow(16, M, edges)
        wall = time.perf_counter() - t0
        nus = rec["nus"]
        k = int(d["k_min"])
        E = np.array(rec["E"])
        row = {"M": M, "wall_time": wall, "solve_time_sum": float(np.sum(rec["total_solve_time"])),
               "iterations_mean": float(np.mean(rec["iterations"])), "iterations_max": int(np.max(rec["iterations"])),
               "fallbacks": rec["n_fallbacks"], "second_looks": rec["n_second_looks"],
               "uncertified": rec["n_uncertified"], "almost_solved": rec["n_almost_solved"],
               "solves": int(np.sum(rec["attempts"])), "chain": "VARIANTS (scaled first variant, second look)",
               "gap64_max": float(np.max(rec["gap_abs"])),
               "final_max_abs_diff_vs_drs": float(np.abs(nus[-1] - d["final"]).max()),
               "at_min_max_abs_diff_vs_drs": float(np.abs(nus[k] - d["at_min"]).max()),
               "min_curve_max_abs_diff": float(np.abs(nus.min(axis=1) - d["min"]).max()),
               "entropy_curve_max_abs_diff": float(np.abs(E - d["entropy"]).max()),
               "smallest_min": float(nus.min()), "smallest_min_drs": float(d["min"].min()),
               "drs_total_seconds": float(d["total_seconds"]), "drs_gap_max": float(d["gaps"].max())}
        out["M%d" % M] = row
        print(json.dumps(row), flush=True)
        json.dump(out, open(path, "w"), indent=1)


if __name__ == "__main__":
    main()
