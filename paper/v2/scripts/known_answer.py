#!/usr/bin/env python3
"""A test with a known answer: the geodesic from the uniform density to 1 + eps*u.

For the grid problem, E(1, 1 + eps u) = (eps^2/2) ||C u||^2 + O(eps^3): at leading order the
problem is the quadratic sum_j (1/2h) ||C (nu^{j+1}-nu^j)||^2, minimized by the linear path.
For u = cos(2 pi k x), (1/2)||C u||^2 = 1 / (4 (2 pi k)^4).

Usage:  python3 <this> <out.json>
"""
import argparse, json, math, sys
import torch
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import run_newton_benchmark_suite as suite

torch.set_num_threads(4)
state = {}
original = suite.endpoints
def endpoints(case, grid, dx, cushion):
    if case != "known":
        return original(case, grid, dx, cushion)
    eps, k = state["eps"], state["k"]
    one = torch.ones_like(grid)
    return one, one + eps * torch.cos(2 * math.pi * k * grid)
suite.endpoints = endpoints
suite.CASE_LABEL.setdefault("known", "known answer")

out = []
for k in (1, 3):
    for eps in (0.5, 0.1, 0.02):
        state.update(eps=eps, k=k)
        args = argparse.Namespace(M=63, N=64, cushion=0.0, newton_maxit=300, cg_maxit=400,
                                  gtol_normalized=1e-8, dual_maxit=1500, proximal_maxit=0,
                                  proximal_checkpoint=100, threads=4,
                                  gamma_schedule=tuple(10.0 ** e for e in range(3, 15)))
        r = suite.solve_case("DIFFUSIVE", "known", args)
        pred = eps ** 2 / (4 * (2 * math.pi * k) ** 4)
        rec = dict(k=k, eps=eps, upper=r["upper_bound"], lower=r["lower_bound"],
                   relative_gap=r["relative_gap"], predicted=pred,
                   relative_deviation=(r["upper_bound"] - pred) / pred,
                   outer=r["outer_iterations"])
        out.append(rec); print(json.dumps(rec), flush=True)
        json.dump(out, open(sys.argv[1], "w"), indent=1)
