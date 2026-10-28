#!/usr/bin/env python3
"""Can the DLSS flow from positive data reach zero at a point?  A refinement survey with Clarabel.

The scheme cannot reach zero (every step is positive), so vanishing of the continuous flow would show as
inf_{t,x} nu(t,x) -> 0 under refinement in tau (and M), at a converged time t* > 0.  For each datum we compute
r = inf_k min_x nu(t_k, x) / min_x nu_0 on three time grids (and on M = 256 for some data) and look at its limit.

Data (unit mass, M points), all positive, with an isolated minimum and no plateau, or with colliding fronts:
  iso(q, delta)    nu_0 ~ delta + sin(pi (x - 1/2))^(2q):  minimum delta at x = 1/2, zero of order 2q if delta = 0;
  two(p, eps)      nu_0 ~ (sqrt(eps) + cos(pi x)^(2p) + 0.6 cos(pi (x - 0.4))^(2p))^2: two bumps at 0 and 0.4, so
                   the gaps between them have lengths 0.4 and 0.6 and the fronts collide off-center;
  dlss(p, eps)     data (59) of the paper, for comparison.
Time grids: t_0 = 0, then t_1 = T1 and a constant ratio 10^(1/47 n) up to TEND = 1e-3, with
  L1: T1 = 1e-8, n = 1;   L2: T1 = 1e-9, n = 2;   L3: T1 = 1e-10, n = 4   (235, 545, 1316 steps).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_vacuum_survey.py [--workers 24] [--only name ...]
Writes results/jko_vacuum_survey.json (summary) and results/jko_vacuum_survey.npz (curves and profiles).
"""
import argparse, json, os, time
from multiprocessing import Pool

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
TEND = 1e-3
LEVELS = {"L1": (1e-8, 1), "L2": (1e-9, 2), "L3": (1e-10, 4)}


def grid(level: str) -> np.ndarray:
    t1, n = LEVELS[level]
    e = 1.0 / (47 * n)
    k = int(np.ceil(np.log10(TEND / t1) / e)) + 1
    return np.concatenate(([0.0], t1 * 10.0 ** (e * np.arange(k))))


def datum(kind: str, a: float, b: float, M: int) -> np.ndarray:
    x = np.arange(M) / M
    if kind == "iso":
        nu = b + np.sin(np.pi * (x - 0.5)) ** (2 * int(a))
    elif kind == "two":
        g = np.cos(np.pi * x) ** (2 * int(a)) + 0.6 * np.cos(np.pi * (x - 0.4)) ** (2 * int(a))
        nu = (np.sqrt(b) + g) ** 2
    elif kind == "dlss":
        return jc.initial_datum(int(a), M, b)
    else:
        raise ValueError(kind)
    return nu / (nu.sum() / M)


DATA = [("iso", q, d) for q in (1, 2, 4, 8) for d in (1e-2, 1e-4, 1e-6)] + \
       [("two", 8, 1e-4), ("two", 8, 1e-6), ("dlss", 16, 1e-6)]
FINE_M = [("iso", 1, 1e-6), ("iso", 8, 1e-6), ("two", 8, 1e-6)]


def name(d) -> str:
    return "%s_%d_%.0e" % d


def run(job):
    d, level, M = job
    edges = grid(level)
    nu0 = datum(*d, M)
    t0 = time.perf_counter()
    rec = jc.flow(16, M, edges=edges, nu_start=nu0, on_uncertified="warn")
    wall = time.perf_counter() - t0
    nus = np.asarray(rec["nus"])
    mn = nus.min(axis=1)
    k = int(np.argmin(mn))
    return {"key": "%s_%s_M%d" % (name(d), level, M), "datum": name(d), "kind": d[0], "a": d[1], "b": d[2],
            "level": level, "M": M, "steps": len(edges) - 1, "min0": float(mn[0]), "contrast0": float(nu0.max() / mn[0]),
            "ratio": float(mn[k] / mn[0]), "inf": float(mn[k]), "k": k, "t_inf": float(edges[k]),
            "x_inf": float(np.argmin(nus[k]) / M), "uncertified": int(sum(not c for c in rec["certified"])),
            "fallbacks": int(sum(rec["fallback"])), "wall": wall,
            "_t": edges, "_min": mn, "_xmin": np.argmin(nus, axis=1) / M, "_prof": nus[k], "_nu0": nu0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--only", nargs="+", default=None)
    a = ap.parse_args()
    data = [d for d in DATA if a.only is None or name(d) in a.only]
    jobs = [(d, lev, 128) for d in data for lev in LEVELS] + [(d, "L3", 256) for d in FINE_M if d in data]
    jobs.sort(key=lambda j: -(len(grid(j[1])) * (6 if j[2] == 256 else 1)))   # longest first
    t0 = time.time()
    with Pool(a.workers) as pool:
        rows = pool.map(run, jobs, chunksize=1)
    arrays = {}
    for r in rows:
        for key in [k for k in r if k.startswith("_")]:
            arrays[r["key"] + key] = r.pop(key)
    out = os.path.join(HERE, "results", "jko_vacuum_survey")
    json.dump({"note": __doc__, "levels": {k: list(v) for k, v in LEVELS.items()}, "tend": TEND,
               "rows": rows, "wall": time.time() - t0}, open(out + ".json", "w"), indent=1)
    np.savez_compressed(out + ".npz", **arrays)
    rows.sort(key=lambda r: (r["datum"], r["M"], r["level"]))
    print("%-16s %-3s %4s %5s  %-9s %-10s %-9s %-6s %s" % ("datum", "lev", "M", "steps", "ratio", "inf", "t_inf",
                                                         "x_inf", "unc/fb"))
    for r in rows:
        print("%-16s %-3s %4d %5d  %-9.4f %-10.3e %-9.2e %-6.3f %d/%d" % (r["datum"], r["level"], r["M"], r["steps"],
              r["ratio"], r["inf"], r["t_inf"], r["x_inf"], r["uncertified"], r["fallbacks"]))
    print("wall %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
