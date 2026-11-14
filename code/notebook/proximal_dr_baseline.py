"""Douglas--Rachford baseline for the lifted dynamic transport problem.

The nonsmooth perspective action is handled by a pointwise proximal solve
selected by ``prox_solver`` (see ``PROX_SOLVERS``), while the continuity and
midpoint constraints are handled by an exact
FFT/DST affine projection.  Checkpoint densities are projected onto the
probability simplex and their momentum is eliminated exactly, producing a
feasible path whose action can be compared with any certified dual bound.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass
from typing import Sequence

from checked_prox import perspective_prox, record_prox

import torch


Tensor = torch.Tensor

# Scalar solvers of the pointwise perspective proximal map (Appendix I of the paper):
#   "checked"  : Algorithm I.4, bracketed Newton steps with a residual test and explicit failures (default);
#   "newton18" : Algorithm I.3, 18 Newton iterations on the cubic, clipped at zero, without residual test;
#                the solver of the reported DR runs.
PROX_SOLVERS = ("checked", "newton18")


def _dst1(values: Tensor, time_intervals: int) -> Tensor:
    """Orthonormal DST-I along the first axis, also for complex arrays."""
    extension = values.new_zeros((2 * time_intervals,) + values.shape[1:])
    extension[1:time_intervals] = values
    extension[time_intervals + 1 :] = -torch.flip(values, dims=(0,))
    transformed = torch.fft.fft(extension, dim=0)
    return 1j * transformed[1:time_intervals] / math.sqrt(2 * time_intervals)


def _simplex_project_rows(values: Tensor) -> Tensor:
    """Euclidean projection of every row onto {p >= 0, sum(p) = 1}."""
    ordered, _ = torch.sort(values, dim=1, descending=True)
    partial = torch.cumsum(ordered, dim=1) - 1.0
    indices = torch.arange(
        1, values.shape[1] + 1, dtype=values.dtype, device=values.device
    )[None]
    active = ordered - partial / indices > 0
    count = active.sum(dim=1).clamp_min(1)
    threshold = partial.gather(1, (count - 1).unsqueeze(1)).squeeze(1)
    threshold = threshold / count.to(values.dtype)
    return torch.clamp(values - threshold[:, None], min=0.0)


@dataclass
class DouglasRachfordResult:
    gamma: float
    iterations: int
    best_iteration: int
    seconds: float
    trace: Sequence[dict]
    feasible_path: Tensor


class LiftedDouglasRachford:
    """Two-proximal-map splitting; ``prox_solver`` selects the scalar solve (``PROX_SOLVERS``)."""

    def __init__(
        self,
        initial_path: Tensor,
        c_symbol: Tensor,
        h: float,
        dx: float,
        gamma: float,
        prox_solver: str = "checked",
    ) -> None:
        if initial_path.ndim != 2 or initial_path.shape[0] < 3:
            raise ValueError("initial_path must have shape (N+1, M)")
        self.initial_path = initial_path.detach().clone()
        self.c_symbol = c_symbol.detach().clone()
        self.h = float(h)
        self.dx = float(dx)
        self.gamma = float(gamma)
        if prox_solver not in PROX_SOLVERS:
            raise ValueError(f"prox_solver must be one of {PROX_SOLVERS}")
        self.prox_solver = prox_solver
        self.slabs = initial_path.shape[0] - 1
        self.points = initial_path.shape[1]
        self.frequencies = c_symbol.shape[0]
        self.action_scale = self.dx / self.h
        self.prox_scale = self.gamma * self.action_scale

        modulus_squared = self.c_symbol.abs().square().real
        diagonal = 1.5 + 2.0 * modulus_squared
        off_diagonal = 0.25 - modulus_squared
        temporal_modes = torch.arange(
            1,
            self.slabs,
            dtype=diagonal.dtype,
            device=diagonal.device,
        )
        cosine = torch.cos(math.pi * temporal_modes / self.slabs)
        self.projection_eigenvalues = (
            diagonal[None] + 2.0 * cosine[:, None] * off_diagonal[None]
        )
        self.boundary_coefficient = modulus_squared - 0.25
        self.zero_modes = self.c_symbol.abs() == 0
        self.initial_fourier = torch.fft.rfft(self.initial_path[0])
        self.final_fourier = torch.fft.rfft(self.initial_path[-1])

    def _apply_c(self, values: Tensor) -> Tensor:
        return torch.fft.irfft(
            self.c_symbol[None] * torch.fft.rfft(values, dim=1),
            n=self.points,
            dim=1,
        )

    def _perspective_prox(self, momentum: Tensor, midpoint: Tensor) -> tuple[Tensor, Tensor]:
        """Pointwise perspective proximal map by the solver named in ``self.prox_solver``."""
        if self.prox_solver == "newton18":
            return self._perspective_prox_newton18(momentum, midpoint)
        return self._perspective_prox_checked(momentum, midpoint)

    def _perspective_prox_checked(self, momentum: Tensor, midpoint: Tensor) -> tuple[Tensor, Tensor]:
        """Residual-checked scalar solve (Algorithm I.4); failures propagate to the calling iteration."""
        q, v, info = perspective_prox(midpoint, momentum, self.prox_scale)
        record_prox(self, info)
        return v, q

    def _perspective_prox_newton18(self, momentum: Tensor, midpoint: Tensor) -> tuple[Tensor, Tensor]:
        """18 Newton iterations on the cubic, clipped at zero, without residual test (Algorithm I.3)."""
        b = self.prox_scale
        density = midpoint.clamp_min(1.0e-12) + (
            0.5 * b * momentum.square()
        ).clamp_min(0.0).pow(1.0 / 3.0)
        for _ in range(18):
            shifted = density + b
            polynomial = (density - midpoint) * shifted.square()
            polynomial -= 0.5 * b * momentum.square()
            derivative = shifted * (3.0 * density + b - 2.0 * midpoint)
            density = torch.clamp(
                density - polynomial / derivative.clamp_min(1.0e-300), min=0.0
            )
        prox_momentum = momentum * density / (density + b)
        return prox_momentum, density

    def _affine_projection(
        self, density: Tensor, momentum: Tensor, midpoint: Tensor
    ) -> tuple[Tensor, Tensor, Tensor]:
        density_hat = torch.fft.rfft(density, dim=1)
        momentum_hat = torch.fft.rfft(momentum, dim=1)
        midpoint_hat = torch.fft.rfft(midpoint, dim=1)
        right = density_hat
        right = right - self.c_symbol.conj()[None] * (
            momentum_hat[1:] - momentum_hat[:-1]
        )
        right = right + 0.5 * (midpoint_hat[:-1] + midpoint_hat[1:])
        right = right.clone()
        right[0] += self.boundary_coefficient * self.initial_fourier
        right[-1] += self.boundary_coefficient * self.final_fourier

        transformed = _dst1(right, self.slabs)
        interior_hat = _dst1(
            transformed / self.projection_eigenvalues, self.slabs
        )
        interior_hat[:, self.zero_modes] = self.initial_fourier[self.zero_modes]
        path_hat = torch.cat(
            [self.initial_fourier[None], interior_hat, self.final_fourier[None]],
            dim=0,
        )
        projected_momentum_hat = self.c_symbol[None] * (
            path_hat[1:] - path_hat[:-1]
        )
        projected_momentum_hat[:, self.zero_modes] = momentum_hat[:, self.zero_modes]
        projected_midpoint_hat = 0.5 * (path_hat[1:] + path_hat[:-1])
        return (
            torch.fft.irfft(interior_hat, n=self.points, dim=1),
            torch.fft.irfft(projected_momentum_hat, n=self.points, dim=1),
            torch.fft.irfft(projected_midpoint_hat, n=self.points, dim=1),
        )

    def _feasible_path(self, affine_density: Tensor) -> Tensor:
        probabilities = _simplex_project_rows(self.dx * affine_density)
        # A negligible uniform mixture makes every midpoint strictly positive,
        # so the reduced action can be evaluated without a vacuum convention.
        probabilities = (1.0 - 1.0e-12) * probabilities + 1.0e-12 / self.points
        interior = probabilities / self.dx
        return torch.cat(
            [self.initial_path[0:1], interior, self.initial_path[-1:]], dim=0
        )

    def _feasible_action(self, path: Tensor) -> float:
        midpoint = 0.5 * (path[1:] + path[:-1])
        base_momentum = self._apply_c(path[1:] - path[:-1])
        inverse = midpoint.reciprocal()
        constant = -(
            (base_momentum * inverse).sum(dim=1) / inverse.sum(dim=1)
        )[:, None]
        momentum = base_momentum + constant
        return float(0.5 * self.action_scale * (momentum.square() * inverse).sum())

    def run(self, iterations: int, checkpoint_every: int = 100) -> DouglasRachfordResult:
        path = self.initial_path
        density = path[1:-1].clone()
        midpoint = 0.5 * (path[1:] + path[:-1])
        momentum = self._apply_c(path[1:] - path[:-1])
        inverse = midpoint.reciprocal()
        momentum += -(
            (momentum * inverse).sum(dim=1) / inverse.sum(dim=1)
        )[:, None]

        trace: list[dict] = []
        initial_residual: float | None = None
        start = time.perf_counter()
        feasible_path = self._feasible_path(density)
        best_path = feasible_path
        best_action = self._feasible_action(feasible_path)
        best_iteration = 0

        for iteration in range(1, iterations + 1):
            prox_momentum, prox_midpoint = self._perspective_prox(momentum, midpoint)
            projected_density, projected_momentum, projected_midpoint = self._affine_projection(
                density, 2.0 * prox_momentum - momentum, 2.0 * prox_midpoint - midpoint
            )

            delta_density = projected_density - density
            delta_momentum = projected_momentum - prox_momentum
            delta_midpoint = projected_midpoint - prox_midpoint
            fixed_residual = math.sqrt(
                self.dx
                * float(
                    delta_density.square().sum()
                    + delta_momentum.square().sum()
                    + delta_midpoint.square().sum()
                )
            )
            if initial_residual is None:
                initial_residual = max(fixed_residual, torch.finfo(density.dtype).eps)

            density = projected_density
            momentum = momentum + delta_momentum
            midpoint = midpoint + delta_midpoint

            if iteration == 1 or iteration % checkpoint_every == 0 or iteration == iterations:
                feasible_path = self._feasible_path(density)
                repaired_density = feasible_path[1:-1]
                repair = math.sqrt(
                    self.dx * float((repaired_density - density).square().sum())
                )
                action = self._feasible_action(feasible_path)
                if action < best_action:
                    best_action = action
                    best_iteration = iteration
                    best_path = feasible_path.detach().clone()
                trace.append(
                    {
                        "iteration": iteration,
                        "elapsed": time.perf_counter() - start,
                        "action": action,
                        "fixed_residual": fixed_residual,
                        "relative_fixed_residual": fixed_residual / initial_residual,
                        "simplex_repair": repair,
                        "minimum_affine_density": float(density.min()),
                    }
                )

        return DouglasRachfordResult(
            gamma=self.gamma,
            iterations=iterations,
            best_iteration=best_iteration,
            seconds=time.perf_counter() - start,
            trace=trace,
            feasible_path=best_path.detach(),
        )


def run_douglas_rachford(
    initial_path: Tensor,
    c_symbol: Tensor,
    h: float,
    dx: float,
    gamma: float,
    iterations: int,
    checkpoint_every: int = 100,
) -> DouglasRachfordResult:
    solver = LiftedDouglasRachford(initial_path, c_symbol, h, dx, gamma)
    return solver.run(iterations=iterations, checkpoint_every=checkpoint_every)
