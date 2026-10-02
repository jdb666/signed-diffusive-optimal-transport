#!/usr/bin/env python3
"""Absolute gaps and certified L1 distances for every step of the stored DLSS flows.

For one step with the Boltzmann entropy, G(nu) - G_* >= KL(nu || nu_*) >= 1/2 ||nu - nu_*||_{L1}^2,
so ||nu - nu_*||_{L1} <= sqrt(2 (J_UB - D_LB)).  The stored relative gaps are multiplied by the
step values, recomputed from the stored densities with the formulas of the solver.

Usage (from PUBLIC):  python3 <this> results/jko_notebook
"""
import sys, math
import numpy as np
import torch
sys.path.insert(0, "notebook")
import run_jko_sweep as jko

def main(folder):
    for m in (16, 8, 4, 2):
        d = np.load(f"{folder}/jko_m{m}.npz")
        nus, t, gaps = d["nus"], d["t"], d["gaps"]
        M = nus.shape[1]
        dx, grid, C = jko.build(M)
        vals, absg = [], []
        for k in range(len(t) - 1):
            h = float(t[k + 1] - t[k])
            nuk = torch.tensor(nus[k]); nu = torch.tensor(nus[k + 1])
            raw = C(nu - nuk); inv = 1.0 / nu.clamp(min=1e-14)
            mom = raw - (raw * inv).sum() / inv.sum()
            ent = (nu * torch.log(nu.clamp(min=1e-300))).sum() * dx
            val = float((0.5 / h) * ((mom * mom * inv).sum() * dx) + ent)
            vals.append(val); absg.append(gaps[k] * abs(val))
        vals, absg = np.array(vals), np.array(absg)
        l1 = np.sqrt(2 * np.maximum(absg, 0))
        print(f"m={m:2d}: step values {vals.min():.2e}..{vals.max():.2e}; "
              f"abs gap max {absg.max():.2e} (step {absg.argmax()}), min {absg.min():.2e}; "
              f"L1 bound max {l1.max():.2e} at step {l1.argmax()}, "
              f"median {np.median(l1):.2e}")

if __name__ == "__main__":
    main(sys.argv[1])
