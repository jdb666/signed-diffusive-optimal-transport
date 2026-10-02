#!/usr/bin/env python3
"""Refinement of the DLSS flow m = 16 (data of the paper, eps = 1e-3) in time and space.

For each (M, t1, n) the flow is computed on the grid {0} u geomspace(t1, 1e-2, n) with the
Newton-Krylov step of experiment_jko_newton.py (no certificate).  Recorded: the curve
t -> min_x nu(t) and its location, the deepest minimum, the entropy, and the density at the
nodes t = 1e-5, 1e-4, 1e-3, 1e-2 (by nearest node).

Usage (from PUBLIC/notebook):  python3 <this> ../results/flow_refine
"""
import json, sys, time
from pathlib import Path
import numpy as np
import torch
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import experiment_jko_newton as nk

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(4)
configs = [(128, 1e-6, 48), (128, 1e-6, 192), (128, 1e-6, 768),
           (128, 1e-8, 64), (128, 1e-8, 256), (128, 1e-8, 1024),
           (256, 1e-6, 192), (256, 1e-8, 256), (512, 1e-8, 256)]
records = []
for M, t1, n in configs:
    edges = np.concatenate(([0.0], np.geomspace(t1, 1e-2, n)))
    t0 = time.time()
    grid, res = nk.flow_newton(16, M, edges, eps=1e-3, certify=False)
    nus = np.array(res["nus"]); t = np.array(res["t"])
    mins = nus.min(axis=1); where = grid[nus.argmin(axis=1)]
    k = int(mins.argmin())
    snaps = {}
    for ts in (1e-5, 1e-4, 1e-3, 1e-2):
        j = int(np.argmin(np.abs(np.log(np.maximum(t, 1e-300)) - np.log(ts))))
        snaps[str(ts)] = dict(t=float(t[j]), nu=nus[j].tolist())
    rec = dict(M=M, t1=t1, steps=n, seconds=time.time() - t0,
               deepest=float(mins[k]), deepest_t=float(t[k]), deepest_x=float(where[k]),
               t=t.tolist(), min_curve=mins.tolist(), argmin_x=where.tolist(),
               entropy=[float(e) for e in res["E"]], snapshots=snaps,
               newton_iters=[int(i) for i in res["iters"]], cg=[int(c) for c in res["cg"]])
    records.append(rec)
    json.dump(records, open(out / "flow_refine.json", "w"))
    print(f"M={M} t1={t1:.0e} n={n}: deepest {mins[k]:.4e} at t={t[k]:.3e}, x={where[k]:.3f}; "
          f"{time.time()-t0:.0f}s", flush=True)
