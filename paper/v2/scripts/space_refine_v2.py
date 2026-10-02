#!/usr/bin/env python3
"""Space refinement of the diffusive geodesic values at N = 64, with the settings of the time
refinement (normalized gradient tolerance 1e-6, at most 500 outer and 600 inner iterations,
smoothing parameters 1e3..1e12, 1500 dual iterations per stage).  Stores every path.

Cases: peaked, diffuse (the non-periodic Gaussians of the benchmark, with a kink at x = 0 on the
torus), and diffusep (the same Gaussians periodized).

Usage (from PUBLIC/notebook):  python3 <this> ../results/refinement_v2
"""
import argparse, json, math, sys, time
from pathlib import Path
import numpy as np
import torch
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import run_newton_benchmark_suite as suite

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(8)
original = suite.endpoints

def endpoints(case, grid, dx, cushion):
    if case != "diffusep":
        return original(case, grid, dx, cushion)
    def periodic(center, sigma):
        v = cushion + sum(torch.exp(-0.5 * ((grid - center + n) / sigma).square())
                          for n in range(-3, 4))
        return v / (v.sum() * dx)
    return periodic(0.5, 0.20), periodic(0.5, 0.10)

suite.endpoints = endpoints
suite.CASE_LABEL.setdefault("diffusep", "diffuse (sum over images)")
CASES = tuple(sys.argv[2].split(",")) if len(sys.argv) > 2 else ("peaked", "diffusep", "diffuse")
records = json.load(open(out / "space_refine_v2.json")) if (out / "space_refine_v2.json").exists() else []
records = [r for r in records if r["case"] not in CASES]
for case in CASES:
    for M in (31, 63, 127, 255):
        args = argparse.Namespace(M=M, N=64, cushion=1e-2, newton_maxit=500, cg_maxit=600,
                                  gtol_normalized=1e-6, dual_maxit=1500, proximal_maxit=0,
                                  proximal_checkpoint=100, threads=8,
                                  gamma_schedule=tuple(10.0 ** e for e in range(3, 13)))
        t0 = time.time()
        r = suite.solve_case("DIFFUSIVE", case, args)
        path = r["path"]
        rec = dict(M=M, case=case, upper=r["upper_bound"], lower=r["lower_bound"],
                   relative_gap=r["relative_gap"], gradient_inf=r["gradient_inf"],
                   outer=r["outer_iterations"], exact_steps=r["exact_steps"],
                   capped=r["outer_iterations"] >= 500, interior_minimum=float(path[1:-1].min()),
                   primal_seconds=r["primal_seconds"], dual_seconds=r["dual_seconds"],
                   wall_seconds=time.time() - t0)
        records.append(rec)
        np.savez_compressed(out / f"diffusive_{case}_M{M}.npz", path=path, momentum=r["momentum"],
                            grid=r["grid"])
        json.dump(records, open(out / "space_refine_v2.json", "w"), indent=1)
        print(json.dumps(rec), flush=True)
