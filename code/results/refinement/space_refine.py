import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "notebook"))
"""Spatial refinement of the diffusive geodesic value at a fixed time grid."""
import argparse, json, time
import torch
import run_newton_benchmark_suite as suite

base = dict(N=64, cushion=1.0e-2, newton_maxit=400, cg_maxit=600,
            gtol_normalized=1.0e-8 * 64 * 63, dual_maxit=60,
            proximal_maxit=0, proximal_checkpoint=100, threads=4)
torch.set_num_threads(4)
out = []
for points in (31, 63, 127, 255):
    for case in ("peaked", "diffuse"):
        args = argparse.Namespace(M=points, **base)
        start = time.time()
        r = suite.solve_case("DIFFUSIVE", case, args)
        out.append(dict(M=points, case=case, upper=r["upper_bound"], lower=r["lower_bound"],
                        grad=r["gradient_inf"], outer=r["outer_iterations"],
                        seconds=time.time() - start))
        print("M=%3d %-8s J=%.10e  |g|=%.1e  outer=%d  %.0fs"
              % (points, case, r["upper_bound"], r["gradient_inf"],
                 r["outer_iterations"], time.time() - start), flush=True)
        json.dump(out, open("/tmp/claude-1001/-home-benamou-BBD-martingale-calibration-Z/afd97b45-3cc2-40d4-a179-3f4b046063fe/scratchpad/space_refine.json", "w"), indent=1)
