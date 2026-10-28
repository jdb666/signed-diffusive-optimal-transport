#!/usr/bin/env python3
"""Refinement studies with DR-S; results in ../results/drs_refine/ (one .npz per run, skipped if present).

usage:  python3 run_drs_refine.py geodesic <case> <study> [threads]     case: peaked | diffusep | diffuse
        python3 run_drs_refine.py dlss <exponent> <study> [threads]
        study: space | time | joint
"""
import os
import sys
import time

import numpy as np
import torch

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "drs_refine")
GEO = {"space": [(M, 64) for M in (31, 63, 127, 255, 511, 1023)],
       "time": [(63, N) for N in (16, 32, 64, 128, 256, 512, 1024)],
       "joint": [(31, 16), (63, 32), (127, 64), (255, 128), (511, 256)]}
FLOW = {"space": [(M, 48) for M in (128, 256, 512, 1024, 2048)],
        "time": [(128, S) for S in (48, 96, 192, 384, 768, 1536)],
        "joint": [(128, 48), (256, 96), (512, 192), (1024, 384), (2048, 768)]}


def geodesic(case, study):
    from drs_refine import geodesic_drs, certify_geodesic
    for M, N in GEO[study]:
        out = os.path.join(RESULTS, f"geo_{case}_M{M}_N{N}.npz")
        if os.path.exists(out):
            continue
        run = geodesic_drs(case, M, N, tol=1e-12, maxit=60000)
        lower, cert_s = certify_geodesic(run)
        np.savez_compressed(out, case=case, M=M, N=N, beta=run["beta"], iterations=run["iterations"],
                            seconds=run["seconds"], residual=run["residual"].astype(np.float32),
                            values=run["values"], value=run["value"], lower=lower, certificate_seconds=cert_s,
                            path=run["path"].numpy(), psi_dr=run["psi_dr"].numpy())
        print(f"{case} M={M} N={N}: {run['iterations']} it., {run['seconds']:.0f} s, residual {run['residual'][-1]:.1e}, "
              f"J {run['value']:.12e}, D {lower:.12e}, gap {(run['value'] - lower) / run['value']:.1e} ({cert_s:.0f} s)", flush=True)


def dlss(exponent, study):
    from jko_dr_scaled import flow_drs
    for M, steps in FLOW[study]:
        out = os.path.join(RESULTS, f"dlss_m{exponent}_M{M}_S{steps}.npz")
        if os.path.exists(out):
            continue
        start = time.perf_counter()
        grid, o = flow_drs(exponent, M, steps)
        dx = 1.0 / M
        nus = o["nus"]
        entropy = dx * np.sum(nus * np.log(nus) - nus + 1, axis=1)
        mins = nus.min(axis=1)
        kmin = int(mins.argmin())
        gaps = np.array(o["values"]) - np.array(o["lower"])
        np.savez_compressed(out, exponent=exponent, M=M, steps=steps, t=o["t"], min=mins, entropy=entropy,
                            final=nus[-1], at_min=nus[kmin], k_min=kmin, gaps=gaps,
                            iterations=np.array(o["iterations"]), seconds=np.array(o["seconds"]),
                            total_seconds=time.perf_counter() - start)
        print(f"dlss m={exponent} M={M} steps={steps}: {sum(o['iterations'])} it., {sum(o['seconds']):.1f} s, "
              f"min {mins.min():.6e} at t={o['t'][kmin]:.3e}, max gap {gaps.max():.1e}", flush=True)


if __name__ == "__main__":
    os.makedirs(RESULTS, exist_ok=True)
    threads = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    torch.set_num_threads(threads)
    if sys.argv[1] == "geodesic":
        geodesic(sys.argv[2], sys.argv[3])
    else:
        dlss(int(sys.argv[2]), sys.argv[3])
