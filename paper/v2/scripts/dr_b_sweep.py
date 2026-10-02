#!/usr/bin/env python3
"""Sweep of the proximal step b of DR-S at fixed beta on the geodesic benchmarks (Appendix C.6).

For each pair and each b: run DR-S (clipped nodes) from the linear interpolation until the relative
fixed-point residual is 1e-12 or the iteration cap is reached; record the residual at every iteration and
the number of iterations per decade over the window 1e-5 -> 1e-9.  At the limit, record the distribution of
the pointwise size lambda = b (1 + s^2) / q of Lemma C.3 (q, m' the output of the proximal map, s = m'/q).
Usage:  python3 dr_b_sweep.py [threads] [processes]
"""
import json, math, os, sys, time
import numpy as np
import torch
from multiprocessing import Pool

sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import run_newton_benchmark_suite as suite
from proximal_dr_scaled import ScaledDouglasRachford

OUT = "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/results/dr_conditioning"
THREADS = int(sys.argv[1]) if len(sys.argv) > 1 else 4
PROCS = int(sys.argv[2]) if len(sys.argv) > 2 else 6
BETA, M, N, CAP = 1e6, 63, 64, 60000
PAIRS = [("DIFFUSIVE", "peaked"), ("DIFFUSIVE", "creneau"), ("DIFFUSIVE", "diffuse")]
BS = (0.03, 0.1, 0.3, 1.0, 3.0, 10.0)


def problem(metric, case):
    dx, h = 1.0 / M, 1.0 / N
    grid = torch.arange(M, dtype=suite.DTYPE) * dx
    symbol = suite.spatial_symbol(metric, M, dx)
    nu_in, nu_fin = suite.endpoints(case, grid, dx, 1e-2)
    t = torch.linspace(0.0, 1.0, N + 1, dtype=suite.DTYPE)[1:N, None]
    init = torch.cat([nu_in[None], (1 - t) * nu_in + t * nu_fin, nu_fin[None]], dim=0)
    return dx, h, symbol, init


def per_decade(res, hi=1e-5, lo=1e-9):
    k = np.arange(len(res))
    a = np.nonzero(res <= hi)[0]; c = np.nonzero(res <= lo)[0]
    if len(a) == 0 or len(c) == 0:
        # not reached: slope over the last half of the run
        half = len(res) // 2
        slope = (math.log10(res[-1]) - math.log10(res[half])) / (len(res) - 1 - half)
        return (-1.0 / slope if slope < 0 else float("inf")), False
    return float((k[c[0]] - k[a[0]]) / math.log10(hi / lo)), True


def run(task):
    metric, case, b = task
    torch.set_num_threads(THREADS)
    dx, h, symbol, init = problem(metric, case)
    S = ScaledDouglasRachford(init, symbol, h, dx, BETA, b, clip=True)
    density = init[1:-1].clone()
    midpoint = 0.5 * (init[1:] + init[:-1])
    momentum = S._apply_c(init[1:] - init[:-1])
    inv = midpoint.reciprocal()
    momentum = momentum - ((momentum * inv).sum(1) / inv.sum(1))[:, None]
    res = []
    t0 = time.perf_counter()
    for it in range(CAP):
        x_nu = density.clamp_min(0.0)
        x_m, x_q = S._perspective_prox(momentum, midpoint)
        y_nu, y_m, y_q = S._affine_projection(2 * x_nu - density, 2 * x_m - momentum, 2 * x_q - midpoint)
        d_nu, d_m, d_q = y_nu - x_nu, y_m - x_m, y_q - x_q
        res.append(math.sqrt(float(d_nu.square().sum() + d_m.square().sum() + d_q.square().sum())))
        density, momentum, midpoint = density + d_nu, momentum + d_m, midpoint + d_q
        if res[-1] <= 1e-12 * res[0]:
            break
    seconds = time.perf_counter() - t0
    res = np.array(res) / res[0]
    x_m, x_q = S._perspective_prox(momentum, midpoint)
    q = x_q.numpy().ravel(); mp = x_m.numpy().ravel()
    pos = q > 1e-12
    s = np.abs(mp[pos]) / q[pos]
    lam = b * (1 + s ** 2) / q[pos]
    pd_, reached = per_decade(res)
    quant = {f"lambda_q{p}": float(np.quantile(lam, p / 100)) for p in (1, 10, 50, 90, 99)}
    squant = {f"s_q{p}": float(np.quantile(s, p / 100)) for p in (10, 50, 90)}
    qquant = {f"q_q{p}": float(np.quantile(q[pos], p / 100)) for p in (1, 10, 50, 90, 99)}
    out = dict(metric=metric, case=case, beta=BETA, b=b, iterations=len(res), seconds=seconds,
               final_residual=float(res[-1]), per_decade=pd_, window_reached=reached,
               vacuum_midpoints=int((~pos).sum()), lambda_min=float(lam.min()), lambda_max=float(lam.max()),
               **quant, **squant, **qquant)
    np.savez_compressed(f"{OUT}/bsweep_{metric}_{case}_b{b:g}.npz", residual=res,
                        density=density.numpy(), x_q=x_q.numpy(), x_m=x_m.numpy())
    print(json.dumps({k: out[k] for k in ("case", "b", "iterations", "per_decade", "window_reached",
                                          "final_residual", "seconds")}), flush=True)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tasks = [(m, c, b) for (m, c) in PAIRS for b in BS]
    with Pool(PROCS) as pool:
        rows = pool.map(run, tasks, chunksize=1)
    json.dump(rows, open(f"{OUT}/b_sweep.json", "w"), indent=1)
