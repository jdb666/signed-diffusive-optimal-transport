#!/usr/bin/env python3
"""How deep does the minimum of the DLSS flow dip, as a function of the floor eps of data (59), p = 16?

For eps = 1e-3 ... 1e-8 the flow is run by Clarabel (jko_clarabel.flow) on four discretizations, up to t = 2e-4
(the dip ends before 1e-4):
  paper   M = 128, the grid of the paper: t_0 = 0, t_1 = 1e-6, ratio 10^(4/47) between times;
  fine    M = 128, t_1 = 1e-6, ratio 10^(1/47) (4 times more steps);
  early   M = 128, t_1 = 1e-8, ratio 10^(1/47) (smaller first step as well);
  M256    M = 256, the grid of the paper;
  early2  M = 128, t_1 = 1e-9, ratio 10^(1/94);   early4  M = 128, t_1 = 1e-10, ratio 10^(1/188).
For each run: min_x nu(t_k) / min_x nu_0 at its smallest over k, the time and the place, and the certification flags.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel taskset -c 0-15 python3 jko_dip_study.py [grid names]
Writes results/jko_dip_study.json.
"""
import json, os, time
from multiprocessing import Pool

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = [1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8]
TEND = 2e-4


def grid(t1: float, ratio_exp: float) -> np.ndarray:
    n = int(np.ceil(np.log10(TEND / t1) / ratio_exp)) + 1
    return np.concatenate(([0.0], t1 * 10.0 ** (ratio_exp * np.arange(n))))


GRIDS = {"paper": (128, grid(1e-6, 4 / 47)), "fine": (128, grid(1e-6, 1 / 47)),
         "early": (128, grid(1e-8, 1 / 47)), "M256": (256, grid(1e-6, 4 / 47)),
         "early2": (128, grid(1e-9, 1 / 94)), "early4": (128, grid(1e-10, 1 / 188))}


def run(job):
    name, eps = job
    M, edges = GRIDS[name]
    nu0 = jc.initial_datum(16, M, eps)
    t0 = time.perf_counter()
    rec = jc.flow(16, M, edges=edges, nu_start=nu0, on_uncertified="warn")
    wall = time.perf_counter() - t0
    nus = np.asarray(rec["nus"])
    mn = nus.min(axis=1)
    r = mn / mn[0]
    k = int(np.argmin(r))
    return {"grid": name, "eps": eps, "M": M, "steps": len(edges) - 1, "min0": float(mn[0]),
            "ratio_min": float(r[k]), "min_value": float(mn[k]), "t_min": float(edges[k]), "k_min": k,
            "x_min": float(np.argmin(nus[k]) / M), "uncertified": int(sum(not c for c in rec["certified"])),
            "fallbacks": int(sum(rec["fallback"])), "wall": wall,
            "t": [float(x) for x in edges], "ratio": [float(x) for x in r]}


def main():
    import sys
    names = sys.argv[1:] or list(GRIDS)
    jobs = [(g, e) for g in names for e in EPS]
    with Pool(12) as pool:
        rows = pool.map(run, jobs)
    out = os.path.join(HERE, "results", "jko_dip_study.json")
    old = json.load(open(out))["rows"] if os.path.exists(out) else []
    keep = [r for r in old if r["grid"] not in names]
    json.dump({"note": __doc__, "rows": keep + rows}, open(out, "w"))
    print("%-6s %-6s %5s  %-8s %-9s %-9s %-6s %s" % ("grid", "eps", "steps", "ratio", "min", "t_min", "x_min", "uncert/fallb"))
    for r in rows:
        print("%-6s %-6.0e %5d  %-8.4f %-9.3e %-9.2e %-6.3f %d/%d" % (r["grid"], r["eps"], r["steps"], r["ratio_min"],
              r["min_value"], r["t_min"], r["x_min"], r["uncertified"], r["fallbacks"]))


if __name__ == "__main__":
    main()
