"""Douglas--Rachford splitting of the grid geodesic problem in a rescaled metric.

The iteration is the one of ``proximal_dr_baseline.LiftedDouglasRachford`` (lifted variables
(nu, m, q), pointwise proximal map of the perspective, Fourier projection on the constraints),
with two changes.

1. The metric weights the momentum block by a constant ``beta``.  Equivalently the iteration
   runs on m' = sqrt(beta) m: the constraint becomes m' = sqrt(beta) C (nu^{j+1} - nu^j) and the
   action a(q, m') / beta.  The weight is the same at every grid point, so both proximal maps stay
   explicit.  With beta = 1 this is the baseline.
2. With ``clip=True`` the interior nodes are constrained to be nonnegative; their proximal map is
   a clipping.  This removes the relaxation of the baseline, in which only the midpoints are
   constrained.

``prox_scale`` is the scalar b of the pointwise proximal map, in density units (the baseline uses
b = gamma dx / h).  ``reduced_action`` evaluates the objective of a feasible path independently of
any solver, and ``certify`` computes the dual lower bound of ``run_newton_benchmark_suite``
from an arbitrary seed path.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass, field

import torch
from torch import Tensor

from proximal_dr_baseline import LiftedDouglasRachford


def apply_c(values: Tensor, symbol: Tensor, points: int) -> Tensor:
    return torch.fft.irfft(symbol[None] * torch.fft.rfft(values, dim=1), n=points, dim=1)


def reduced_action(path: Tensor, symbol: Tensor, h: float, dx: float) -> tuple[float, Tensor, Tensor]:
    """Value J of a path with the optimal momenta (same formula as the Newton driver)."""
    points = path.shape[1]
    rho_bar = 0.5 * (path[1:] + path[:-1])
    z = apply_c(path[1:] - path[:-1], symbol, points)
    inverse = 1.0 / rho_bar.clamp_min(1.0e-14)
    constant = -((z * inverse).sum(dim=1) / inverse.sum(dim=1)).unsqueeze(1)
    momentum = z + constant
    return float(0.5 * dx / h * (momentum.square() * inverse).sum()), momentum, rho_bar


@dataclass
class ScaledResult:
    beta: float
    prox_scale: float
    clip: bool
    iterations: int
    seconds: float
    best_action: float
    best_iteration: int
    feasible_path: Tensor
    trace: list = field(default_factory=list)
    proximal_checks: dict = field(default_factory=dict)


class ScaledDouglasRachford(LiftedDouglasRachford):
    def __init__(self, initial_path: Tensor, c_symbol: Tensor, h: float, dx: float,
                 beta: float = 1.0e6, prox_scale: float = 1.0, clip: bool = True,
                 prox_solver: str = "checked") -> None:
        super().__init__(initial_path, c_symbol * math.sqrt(beta), h, dx, gamma=1.0, prox_solver=prox_solver)
        self.beta = float(beta)
        self.clip = bool(clip)
        self.action_scale = self.dx / self.h / self.beta
        self.prox_scale = float(prox_scale)
        self.gamma = self.prox_scale / self.action_scale

    def run(self, iterations: int, checkpoint_every: int = 100) -> ScaledResult:
        path = self.initial_path
        density = path[1:-1].clone()
        midpoint = 0.5 * (path[1:] + path[:-1])
        momentum = self._apply_c(path[1:] - path[:-1])
        inverse = midpoint.reciprocal()
        momentum += -((momentum * inverse).sum(dim=1) / inverse.sum(dim=1))[:, None]

        start = time.perf_counter()
        best_path = self._feasible_path(density)
        best_action = self._feasible_action(best_path)
        best_iteration = 0
        trace = [{"iteration": 0, "elapsed": 0.0, "action": best_action,
                  "best_action": best_action, "relative_fixed_residual": 1.0,
                  "minimum_density": float(density.min())}]
        initial_residual = None
        for iteration in range(1, iterations + 1):
            prox_density = density.clamp_min(0.0) if self.clip else density
            prox_momentum, prox_midpoint = self._perspective_prox(momentum, midpoint)
            projected_density, projected_momentum, projected_midpoint = self._affine_projection(
                2.0 * prox_density - density,
                2.0 * prox_momentum - momentum,
                2.0 * prox_midpoint - midpoint,
            )
            delta_density = projected_density - prox_density
            delta_momentum = projected_momentum - prox_momentum
            delta_midpoint = projected_midpoint - prox_midpoint
            density = density + delta_density
            momentum = momentum + delta_momentum
            midpoint = midpoint + delta_midpoint
            if iteration == 1 or iteration % checkpoint_every == 0 or iteration == iterations:
                residual = math.sqrt(float(delta_density.square().sum() + delta_momentum.square().sum()
                                           + delta_midpoint.square().sum()))
                if initial_residual is None:
                    initial_residual = max(residual, 1.0e-300)
                feasible = self._feasible_path(projected_density)
                action = self._feasible_action(feasible)
                if action < best_action:
                    best_action, best_iteration = action, iteration
                    best_path = feasible.detach().clone()
                trace.append({"iteration": iteration, "elapsed": time.perf_counter() - start,
                              "action": action, "best_action": best_action,
                              "relative_fixed_residual": residual / initial_residual,
                              "minimum_density": float(projected_density.min())})
        return ScaledResult(self.beta, self.prox_scale, self.clip, iterations,
                            time.perf_counter() - start, best_action, best_iteration,
                            best_path, trace, dict(getattr(self, "prox_diagnostics", {})))


def certify(path: Tensor, symbol: Tensor, metric: str, h: float, dx: float,
            dual_maxit: int = 500,
            gamma_schedule: tuple = (1.0e3, 1.0e4, 1.0e5, 1.0e6, 1.0e7, 1.0e8, 1.0e9),
            seed: Tensor | None = None) -> tuple[float, Tensor]:
    """Hard-min dual lower bound of Proposition 6.5, maximized as in run_newton_benchmark_suite.

    The seed is the momentum field of ``path`` (psi = -m / (h rho_bar)) unless ``seed`` is given.
    Returns the best hard-min value and the corresponding dual field."""
    points = path.shape[1]
    nu_in, nu_fin = path[0], path[-1]
    if seed is None:
        _, momentum, rho_bar = reduced_action(path, symbol, h, dx)
        psi = (-(momentum / (h * rho_bar.clamp_min(1.0e-14)))).detach()
    else:
        psi = seed.detach().clone()
    psi -= psi.mean(dim=1, keepdim=True)
    psi.requires_grad_(True)

    def dual_value(raw_psi: Tensor, gamma: float | None) -> Tensor:
        centered = raw_psi - raw_psi.mean(dim=1, keepdim=True)
        phi = apply_c(centered, symbol, points) if metric == "DIFFUSIVE" else -apply_c(centered, symbol, points)
        square = centered.square()
        residual = phi[1:] - phi[:-1] - 0.25 * h * (square[:-1] + square[1:])
        if gamma is None:
            slice_minimum = residual.min(dim=1).values
        else:
            slice_minimum = -torch.logsumexp(-gamma * residual, dim=1) / gamma
        return (dx * ((phi[0] - 0.25 * h * square[0]) * nu_in).sum()
                - dx * ((phi[-1] + 0.25 * h * square[-1]) * nu_fin).sum()
                + slice_minimum.sum())

    best_psi = psi.detach().clone()
    best = float(dual_value(best_psi, None))
    for gamma in gamma_schedule:
        with torch.no_grad():
            psi.copy_(best_psi)
        optimizer = torch.optim.LBFGS([psi], max_iter=dual_maxit, tolerance_grad=1.0e-15,
                                      tolerance_change=1.0e-19, history_size=100,
                                      line_search_fn="strong_wolfe")

        def closure():
            optimizer.zero_grad()
            loss = -dual_value(psi, gamma)
            loss.backward()
            return loss

        optimizer.step(closure)
        hard = float(dual_value(psi.detach(), None))
        if hard > best:
            best, best_psi = hard, psi.detach().clone()
    return best, best_psi
