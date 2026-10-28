"""Exact benchmark: the heat semigroup is a diffusive geodesic (MRS, Example 8).

If nu1 = exp(alpha d_xx) nu0 then the path s -> exp(s alpha d_xx) nu0 has
kappa = alpha and action alpha^2/2.  Refine M and N against that value.
"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "notebook"))
import argparse, json, math, time
import torch
import run_newton_benchmark_suite as suite

DTYPE = suite.DTYPE
ALPHA = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01

def heat_pair(case, grid, dx, cushion):
    points = grid.shape[0]
    nu0 = 1.0 + 0.5 * torch.cos(2 * math.pi * grid)
    nu0 = nu0 / (nu0.sum() * dx)
    freq = (2 * math.pi * torch.fft.rfftfreq(points, d=float(dx))).to(DTYPE)
    nu1 = torch.fft.irfft(torch.exp(-freq.square() * ALPHA).to(torch.complex128)
                          * torch.fft.rfft(nu0), n=points)
    return nu0, nu1 / (nu1.sum() * dx)

suite.endpoints = heat_pair
suite.CASE_LABEL["heat"] = "heat semigroup"
torch.set_num_threads(4)
exact = 0.5 * ALPHA ** 2
print("alpha=%g   exact action = %.10e" % (ALPHA, exact), flush=True)
rows = []
for points in (31, 63, 127, 255):
    for slabs in (16, 32, 64):
        args = argparse.Namespace(M=points, N=slabs, cushion=0.0, newton_maxit=400,
                                  cg_maxit=600, gtol_normalized=1.0e-9 * slabs * points,
                                  dual_maxit=60, proximal_maxit=0,
                                  proximal_checkpoint=100, threads=4)
        start = time.time()
        r = suite.solve_case("DIFFUSIVE", "heat", args)
        rows.append(dict(M=points, N=slabs, J=r["upper_bound"], exact=exact,
                         rel=(r["upper_bound"] - exact) / exact))
        print("M=%3d N=%3d  J=%.10e  (J-exact)/exact=%+.3e  %.0fs"
              % (points, slabs, r["upper_bound"], rows[-1]["rel"], time.time() - start),
              flush=True)
        json.dump(rows, open("/tmp/claude-1001/-home-benamou-BBD-martingale-calibration-Z/afd97b45-3cc2-40d4-a179-3f4b046063fe/scratchpad/heat_bench_%g.json" % ALPHA, "w"), indent=1)
