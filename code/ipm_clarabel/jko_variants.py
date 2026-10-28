#!/usr/bin/env python3
"""Which conic formulation and which Clarabel settings solve the 192 steps of the four DLSS flows (M = 128).

Each variant solves every step k of every flow from the stored Newton-Krylov density nu(t_k), with tol 1e-12.
A step "fails" when the certified gap J(nu) - D_tau(chi) exceeds 1e-13.  Variants:
  momentum scale gamma in {1, a priori estimate, sqrt(tau)}; transport constraint form L or C; entropy cone
  'abs' (z = 1) or 'kl' (z = nu^0); objective scale sigma in {1, M}; KKT solver qdldl or faer;
  static regularization 1e-11 instead of 1e-8.
Stored results (results/jko_variants.json, build agent; fail = float64 gap > 1e-13 on the 192 inputs):
  gamma = 1: 106 failures (gaps up to 7.3e-10, density errors up to 3.0e-4); the a priori gamma ('auto'): 13
  (gaps up to 3.0e-8); the gamma = sqrt(tau) variants: 0 to 11 (worst gap per variant between 1.6e-13 and 5.9e-10),
  except static regularization 1e-11 in the C form (113 and 119, gaps up to 1e299).  The four variants of the
  build agent's chain (jko_clarabel.VARIANTS_BUILD) fail on 0, 0, 2 and 1 steps.  These counts are in-sample: the
  chain was chosen on these inputs.  The chain of the fix pass (jko_clarabel.VARIANTS) was tested on 1056 steps,
  out-of-sample sets included: see jko_robustness.py.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_variants.py [--workers 6]      (about 2 minutes with 6 workers)
Writes results/jko_variants.json.
"""
import argparse, json, os, sys, time
from multiprocessing import Pool
import numpy as np

os.environ["OMP_NUM_THREADS"] = "1"
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")

VARIANTS = []
for g in (1.0, "auto", "sqrt"):
    VARIANTS.append({"form": "L", "ent": "abs", "gamma": g, "sigma": 1.0, "solver": "qdldl"})
for form in ("L", "C"):
    for ent in ("abs", "kl"):
        for sigma, solver, extra in ((1.0, "qdldl", {}), ("M", "qdldl", {}), (1.0, "faer", {}),
                                     (1.0, "qdldl", {"static_regularization_constant": 1e-11})):
            VARIANTS.append({"form": form, "ent": ent, "gamma": "sqrt", "sigma": sigma, "solver": solver, **extra})
VARIANTS = [v for i, v in enumerate(VARIANTS) if v not in VARIANTS[:i]]


def run(v):
    M = 128
    p = jc.symbol(M)
    extra = {k: val for k, val in v.items() if k not in ("form", "ent", "gamma", "sigma", "solver")}
    sigma = float(M) if v["sigma"] == "M" else float(v["sigma"])
    Ld = jc.dense_operator(p, M) if v["form"] == "L" else None
    gaps, diffs, its, status, times = [], [], [], [], []
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        nus, t = d["nus"], d["t"]
        for k in range(48):
            s = jc.default_settings(tol=1e-12, solver=v["solver"], **extra)
            r = jc.solve_step(nus[k], float(t[k + 1] - t[k]), p, form=v["form"], ent=v["ent"], gamma=v["gamma"],
                              sigma=sigma, settings=s, Ldense=Ld)
            gaps.append(r["gap_abs"]); diffs.append(float(np.abs(r["nu"] - nus[k + 1]).max()))
            its.append(r["iterations"]); status.append(r["status"]); times.append(r["solve_time"])
    g = np.array(gaps)
    failed = [(int(i // 48), int(i % 48)) for i in np.where(~(g <= 1e-13))[0]]
    return {"variant": v, "solved_status": status.count("Solved"), "almost": status.count("AlmostSolved"),
            "failed": len(failed), "failed_steps(flow index 0..3 = m16,8,4,2; step)": failed,
            "gap_max": float(np.nanmax(g)) if np.isfinite(g).any() else float("inf"),
            "gap_median": float(np.median(g)), "max_abs_diff": float(max(diffs)),
            "median_abs_diff": float(np.median(diffs)), "iterations_mean": float(np.mean(its)),
            "iterations_max": int(max(its)), "solve_time_total": float(sum(times))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    t0 = time.time()
    with Pool(a.workers) as pool:
        rows = pool.map(run, VARIANTS)
    for r in rows:
        v = r["variant"]
        print("%-2s %-3s gamma=%-4s sigma=%-3s %-5s %-22s failed %3d  gap max %.1e  max|dnu| %.1e  it %.0f"
              % (v["form"], v["ent"], str(v["gamma"])[:4], v["sigma"], v["solver"],
                 ",".join("%s=%g" % (k, x) for k, x in v.items() if k not in ("form", "ent", "gamma", "sigma", "solver")),
                 r["failed"], r["gap_max"], r["max_abs_diff"], r["iterations_mean"]))
    json.dump({"note": "solve_time_total measured with %d concurrent single-thread workers" % a.workers,
               "rows": rows, "wall": time.time() - t0},
              open(os.path.join(HERE, "results", "jko_variants.json"), "w"), indent=1)
    print("wrote results/jko_variants.json  (%.0f s)" % (time.time() - t0))


if __name__ == "__main__":
    main()
