"""Refinement studies with the rescaled Douglas--Rachford splitting (DR-S): geodesics and DLSS flows.

Geodesics: DR-S of proximal_dr_scaled with clipped nodes, b = 1 and beta = beta0 (N/64)^2, which keeps
sqrt(beta) h |kappa| of order one when h = 1/N decreases (DR-S.ipynb section 4).  The run stops when the
relative fixed-point residual ||z^{k+1} - z^k|| / ||z^1 - z^0|| is below tol, or after maxit iterations.
The value is that of the feasible path extracted from the projection output (simplex projection of each
node, mixing with 1e-12 of the uniform density), the lower bound that of the dual function of
Proposition 6.5 seeded by the multiplier of the DR-S state, L* chi = -(z_m' - x_m')/(h b sqrt(beta)) (1500 L-BFGS iterations per smoothing stage, gamma up to 1e12).
"""

from __future__ import annotations

import math
import time

import numpy as np
import torch

import run_newton_benchmark_suite as suite
from proximal_dr_scaled import ScaledDouglasRachford, reduced_action, certify

DTYPE = torch.float64


def endpoints(case: str, M: int, cushion: float = 1e-2):
    dx = 1.0 / M
    grid = torch.arange(M, dtype=DTYPE) * dx
    if case != "diffusep":
        return suite.endpoints(case, grid, dx, cushion)

    def periodic(center, sigma):
        v = cushion + sum(torch.exp(-0.5 * ((grid - center + n) / sigma).square()) for n in range(-3, 4))
        return v / (v.sum() * dx)
    return periodic(0.5, 0.20), periodic(0.5, 0.10)


def geodesic_drs(case: str, M: int, N: int, beta0: float = 1e6, b: float = 1.0, tol: float = 1e-12,
                 maxit: int = 40000, checkpoint: int = 100, metric: str = "DIFFUSIVE",
                 prox_solver: str = "newton18"):
    dx, h = 1.0 / M, 1.0 / N
    symbol = suite.spatial_symbol(metric, M, dx)
    nu_in, nu_fin = endpoints(case, M)
    t = torch.linspace(0.0, 1.0, N + 1, dtype=DTYPE)[1:N, None]
    init = torch.cat([nu_in[None], (1 - t) * nu_in + t * nu_fin, nu_fin[None]], dim=0)
    beta = beta0 * (N / 64) ** 2
    S = ScaledDouglasRachford(init, symbol, h, dx, beta, b, clip=True, prox_solver=prox_solver)
    density = init[1:-1].clone()
    midpoint = 0.5 * (init[1:] + init[:-1])
    momentum = S._apply_c(init[1:] - init[:-1])
    inverse = midpoint.reciprocal()
    momentum = momentum - ((momentum * inverse).sum(1) / inverse.sum(1))[:, None]
    residual, values = [], []
    best_value, best_path = float("inf"), None
    start = time.perf_counter()
    r0 = None
    for k in range(maxit):
        x_nu = density.clamp_min(0.0)
        x_m, x_q = S._perspective_prox(momentum, midpoint)
        y_nu, y_m, y_q = S._affine_projection(2 * x_nu - density, 2 * x_m - momentum, 2 * x_q - midpoint)
        d_nu, d_m, d_q = y_nu - x_nu, y_m - x_m, y_q - x_q
        r = math.sqrt(float(d_nu.square().sum() + d_m.square().sum() + d_q.square().sum()))
        r0 = r0 or max(r, 1e-300)
        residual.append(r / r0)
        density, momentum, midpoint = density + d_nu, momentum + d_m, midpoint + d_q
        last = residual[-1] <= tol or k == maxit - 1
        if k % checkpoint == 0 or last:
            path = S._feasible_path(y_nu)
            value = S._feasible_action(path)
            values.append((k + 1, value))
            if value < best_value:
                best_value, best_path = value, path.detach().clone()
        if last:
            break
    seconds = time.perf_counter() - start
    # multiplier from the state of the iteration: at a fixed point z_m' - x_m' = b m'/q at regular points, and
    # L* chi^j = -m^j/(h q^j) = -(z_m' - x_m')^j / (h b sqrt(beta)); at vacuum midpoints (x_q = x_m' = 0) it stays finite
    x_m, x_q = S._perspective_prox(momentum, midpoint)
    psi_dr = (-(momentum - x_m) / (h * b * math.sqrt(beta))).detach()
    return dict(case=case, M=M, N=N, beta=beta, b=b, prox_solver=prox_solver, iterations=len(residual), seconds=seconds,
                residual=np.array(residual), values=np.array(values), value=best_value, path=best_path,
                symbol=symbol, h=h, dx=dx, psi_dr=psi_dr)


def certify_geodesic(run: dict, metric: str = "DIFFUSIVE"):
    start = time.perf_counter()
    lower, _ = certify(run["path"], run["symbol"], metric, run["h"], run["dx"], dual_maxit=1500,
                       gamma_schedule=tuple(10.0 ** e for e in range(3, 13)), seed=run.get("psi_dr"))
    return lower, time.perf_counter() - start
