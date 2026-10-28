"""Operator-initialized L-BFGS for the certified geodesic notebook.

The module is deliberately self-contained.  It supplies three initial metrics:

* IdentityMetric: persistent-history, gauge-projected L-BFGS;
* SpectralMetric: the regularized inverse of h^{-1} D_t^* C^* C D_t;
* CurrentPathMetric: a PCG inverse of the current positive logit Gram metric
  h^{-1} S_rho^* B_kappa^* G_W B_kappa S_rho + delta P.

Only the L-BFGS initial inverse metric changes.  Objective values and gradients
still come from the notebook's exact reduced action and PyTorch autograd.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import torch
from torch.optim.lbfgs import _strong_wolfe


Tensor = torch.Tensor


def project_logit_gauge(x: Tensor, shape: Tuple[int, int]) -> Tensor:
    """Use the Euclidean mean-zero representative on every time slice."""
    rows = x.reshape(shape)
    return (rows - rows.mean(dim=1, keepdim=True)).reshape(-1)


def dst1(x: Tensor, time_intervals: int) -> Tensor:
    """Orthonormal DST-I along axis zero for interior Dirichlet time data."""
    expected = time_intervals - 1
    if x.shape[0] != expected:
        raise ValueError(f"DST-I expected {expected} interior rows, got {x.shape[0]}")
    extension = x.new_zeros((2 * time_intervals,) + x.shape[1:])
    extension[1:time_intervals] = x
    extension[time_intervals + 1 :] = -torch.flip(x, dims=(0,))
    transformed = torch.fft.fft(extension, dim=0)
    return -transformed.imag[1:time_intervals] / math.sqrt(2 * time_intervals)


class IdentityMetric:
    """Identity Hessian model for persistent, gauge-centered L-BFGS."""

    kind = "identity"

    def __init__(self, shape: Tuple[int, int]):
        self.shape = shape

    def apply_Q(self, vector: Tensor) -> Tensor:
        return project_logit_gauge(vector, self.shape)

    def apply_inverse(self, vector: Tensor) -> Tensor:
        return project_logit_gauge(vector, self.shape)


class SpectralMetric:
    """Regularized uniform zero-flux space-time Hessian and its inverse."""

    kind = "spectral"

    def __init__(
        self,
        time_intervals: int,
        spatial_points: int,
        h: float,
        c_symbol: Tensor,
        floor_relative: float = 1.0e-4,
        dx: Optional[float] = None,
    ):
        self.time_intervals = int(time_intervals)
        self.spatial_points = int(spatial_points)
        self.h = float(h)
        self.dx = float(1.0 / spatial_points if dx is None else dx)
        self.shape = (self.time_intervals - 1, self.spatial_points)
        self.c_symbol = c_symbol.detach().clone()

        p = torch.arange(
            1,
            self.time_intervals,
            dtype=self.c_symbol.real.dtype,
            device=self.c_symbol.device,
        )
        temporal = 4.0 * torch.sin(math.pi * p / (2.0 * self.time_intervals)) ** 2
        spatial = self.c_symbol.abs() ** 2
        # PyTorch gradients use the Euclidean dot product; the notebook action
        # contains an explicit dx.  Keeping it here matches autograd exactly.
        self.eigenvalues = self.dx * temporal[:, None] * spatial[None, :] / self.h
        positive = self.eigenvalues[self.eigenvalues > 0]
        if positive.numel() == 0:
            raise ValueError("the spectral Hessian has no positive mode")
        self.lambda_max = float(positive.max())
        self.delta = float(floor_relative) * self.lambda_max
        if self.delta <= 0:
            raise ValueError("floor_relative must be positive")

    def _apply_multiplier(self, vector: Tensor, multiplier: Tensor) -> Tensor:
        rows = project_logit_gauge(vector, self.shape).reshape(self.shape)
        coefficients = torch.fft.rfft(dst1(rows, self.time_intervals), dim=1)
        coefficients = coefficients * multiplier
        # The spatially constant logit mode is an exact gauge, not a delta mode.
        coefficients[:, 0] = 0
        result = dst1(
            torch.fft.irfft(coefficients, n=self.spatial_points, dim=1),
            self.time_intervals,
        )
        return project_logit_gauge(result.reshape(-1), self.shape)

    def apply_Q(self, vector: Tensor) -> Tensor:
        return self._apply_multiplier(vector, self.eigenvalues + self.delta)

    def apply_inverse(self, vector: Tensor) -> Tensor:
        return self._apply_multiplier(vector, 1.0 / (self.eigenvalues + self.delta))

    def apply_diagonal_inverse(self, vector: Tensor, diagonal: Tensor) -> Tensor:
        """Apply a supplied positive sine--Fourier diagonal inverse."""
        return self._apply_multiplier(vector, 1.0 / diagonal)


class CurrentPathMetric:
    """Current positive Gram metric, inverted approximately by PCG.

    The softmax chain-curvature is intentionally omitted: it is indefinite away
    from stationarity.  L-BFGS curvature pairs learn that residual correction.
    """

    kind = "current"

    def __init__(
        self,
        logits_flat: Tensor,
        nu_in: Tensor,
        nu_fin: Tensor,
        h: float,
        dx: float,
        c_symbol: Tensor,
        spectral_preconditioner: SpectralMetric,
        pcg_iterations: int = 12,
        pcg_tolerance: float = 1.0e-2,
    ):
        self.nu_in = nu_in.detach()
        self.nu_fin = nu_fin.detach()
        self.h = float(h)
        self.dx = float(dx)
        self.c_symbol = c_symbol.detach()
        self.spectral = spectral_preconditioner
        self.shape = self.spectral.shape
        self.pcg_iterations = int(pcg_iterations)
        self.pcg_tolerance = float(pcg_tolerance)
        self.delta = self.spectral.delta
        self.last_pcg_iterations = 0
        self.last_pcg_relative_residual = math.inf

        logits = project_logit_gauge(logits_flat, self.shape).reshape(self.shape)
        self.rho_interior = torch.softmax(logits, dim=1) / self.dx
        path = torch.cat(
            [self.nu_in[None], self.rho_interior, self.nu_fin[None]], dim=0
        )
        self.rho_bar = 0.5 * (path[1:] + path[:-1])
        self.weight = 1.0 / self.rho_bar.clamp_min(1.0e-14)
        z = self._C(path[1:] - path[:-1])
        constant = -(
            (z * self.weight).sum(dim=1) / self.weight.sum(dim=1)
        ).unsqueeze(1)
        momentum = z + constant
        self.kappa = momentum / (self.h * self.rho_bar)

        # Homogenized symbol of the current Gram metric.  The first term is the
        # Green/time spectrum pulled through softmax; the second models the
        # order-zero h*kappa contribution and prevents PCG from using an
        # overaggressive pure inverse-Green preconditioner at high frequency.
        p = torch.arange(
            1,
            self.spectral.time_intervals,
            dtype=self.c_symbol.real.dtype,
            device=self.c_symbol.device,
        )
        temporal_average = torch.cos(
            math.pi * p / (2.0 * self.spectral.time_intervals)
        ) ** 2
        density_scale = self.rho_interior.mean()
        kappa_energy = (self.rho_bar * self.kappa.square()).mean()
        self.current_diagonal = (
            density_scale * self.spectral.eigenvalues
            + self.dx * self.h * kappa_energy * temporal_average[:, None]
            + self.delta
        )

    def _C(self, values: Tensor) -> Tensor:
        coefficients = torch.fft.rfft(values, dim=1)
        return torch.fft.irfft(
            self.c_symbol[None] * coefficients,
            n=self.shape[1],
            dim=1,
        )

    def _Cadjoint(self, values: Tensor) -> Tensor:
        coefficients = torch.fft.rfft(values, dim=1)
        return torch.fft.irfft(
            self.c_symbol.conj()[None] * coefficients,
            n=self.shape[1],
            dim=1,
        )

    def _S(self, values: Tensor) -> Tensor:
        rho_mean = self.dx * (self.rho_interior * values).sum(dim=1, keepdim=True)
        return self.rho_interior * (values - rho_mean)

    @staticmethod
    def _Dt(values: Tensor) -> Tensor:
        endpoints = values.new_zeros((1, values.shape[1]))
        full = torch.cat([endpoints, values, endpoints], dim=0)
        return full[1:] - full[:-1]

    @staticmethod
    def _Et(values: Tensor) -> Tensor:
        endpoints = values.new_zeros((1, values.shape[1]))
        full = torch.cat([endpoints, values, endpoints], dim=0)
        return 0.5 * (full[1:] + full[:-1])

    @staticmethod
    def _Dt_adjoint(values: Tensor) -> Tensor:
        return values[:-1] - values[1:]

    @staticmethod
    def _Et_adjoint(values: Tensor) -> Tensor:
        return 0.5 * (values[:-1] + values[1:])

    def _B(self, values: Tensor) -> Tensor:
        return self._C(self._Dt(values)) - self.h * self.kappa * self._Et(values)

    def _B_adjoint(self, values: Tensor) -> Tensor:
        return self._Dt_adjoint(self._Cadjoint(values)) - self.h * self._Et_adjoint(
            self.kappa * values
        )

    def _G(self, values: Tensor) -> Tensor:
        weighted = self.weight * values
        coefficient = weighted.sum(dim=1, keepdim=True) / self.weight.sum(
            dim=1, keepdim=True
        )
        return weighted - self.weight * coefficient

    def apply_Q(self, vector: Tensor) -> Tensor:
        rows = project_logit_gauge(vector, self.shape).reshape(self.shape)
        density_tangent = self._S(rows)
        gram = (
            self.dx
            * self._S(self._B_adjoint(self._G(self._B(density_tangent))))
            / self.h
        )
        result = gram.reshape(-1) + self.delta * project_logit_gauge(vector, self.shape)
        return project_logit_gauge(result, self.shape)

    def apply_inverse(self, vector: Tensor) -> Tensor:
        """Approximately solve the regularized current metric with PCG."""
        right = project_logit_gauge(vector, self.shape)
        right_norm = float(torch.linalg.vector_norm(right))
        if right_norm == 0:
            return torch.zeros_like(right)

        solution = torch.zeros_like(right)
        residual = right.clone()
        preconditioned = self.spectral.apply_diagonal_inverse(
            residual, self.current_diagonal
        )
        direction = preconditioned.clone()
        rz = torch.dot(residual, preconditioned)

        for iteration in range(1, self.pcg_iterations + 1):
            q_direction = self.apply_Q(direction)
            denominator = torch.dot(direction, q_direction)
            if float(denominator) <= torch.finfo(denominator.dtype).eps:
                break
            alpha = rz / denominator
            solution.add_(direction, alpha=alpha)
            residual.add_(q_direction, alpha=-alpha)
            relative = float(torch.linalg.vector_norm(residual)) / right_norm
            self.last_pcg_iterations = iteration
            self.last_pcg_relative_residual = relative
            if relative <= self.pcg_tolerance:
                break
            preconditioned = self.spectral.apply_diagonal_inverse(
                residual, self.current_diagonal
            )
            rz_new = torch.dot(residual, preconditioned)
            if abs(float(rz)) <= torch.finfo(rz.dtype).eps:
                break
            beta = rz_new / rz
            direction = preconditioned + beta * direction
            rz = rz_new

        return project_logit_gauge(solution, self.shape)


@dataclass
class LBFGSResult:
    x: Tensor
    fun: float
    gradient_inf: float
    iterations: int
    evaluations: int
    accepted_pairs: int
    skipped_pairs: int
    history_length: int
    trace: Sequence[float]


def operator_lbfgs(
    x0: Tensor,
    objective: Callable[[Tensor], Tensor],
    metric_factory: Callable[[Tensor], object],
    shape: Tuple[int, int],
    max_iterations: int = 4000,
    max_evaluations: int = 8000,
    history_size: int = 100,
    tolerance_grad: float = 1.0e-12,
    tolerance_change: float = 1.0e-18,
    curvature_tolerance: float = 1.0e-12,
    progress: Optional[Callable[[Dict[str, float]], None]] = None,
) -> LBFGSResult:
    """Persistent gauge-projected L-BFGS with an operator initial inverse.

    ``objective`` receives a flat, centered logit tensor and returns a scalar.
    The strong-Wolfe implementation is the same routine used by PyTorch LBFGS.
    """

    evaluations = 0
    trace: List[float] = []

    def value_gradient(point: Tensor) -> Tuple[Tensor, float, Tensor]:
        nonlocal evaluations
        centered = project_logit_gauge(point, shape).detach().requires_grad_(True)
        value_tensor = objective(centered)
        gradient = torch.autograd.grad(value_tensor, centered)[0]
        gradient = project_logit_gauge(gradient.detach(), shape)
        value = float(value_tensor.detach())
        evaluations += 1
        trace.append(value)
        return centered.detach(), value, gradient

    x, value, gradient = value_gradient(x0.reshape(-1))
    old_steps: List[Tensor] = []
    old_grad_differences: List[Tensor] = []
    inverse_curvatures: List[Tensor] = []
    accepted_pairs = 0
    skipped_pairs = 0
    completed_iterations = 0

    for iteration in range(max_iterations):
        gradient_inf = float(gradient.abs().max())
        if gradient_inf <= tolerance_grad or evaluations >= max_evaluations:
            break

        metric = metric_factory(x)
        q = -gradient.clone()
        alphas: List[Tensor] = [q.new_zeros(()) for _ in old_steps]
        for index in range(len(old_steps) - 1, -1, -1):
            alphas[index] = inverse_curvatures[index] * torch.dot(old_steps[index], q)
            q.add_(old_grad_differences[index], alpha=-alphas[index])

        scale = 1.0
        if old_steps:
            last_s = old_steps[-1]
            last_y = old_grad_differences[-1]
            ys = torch.dot(last_y, last_s)
            if getattr(metric, "kind", "") == "identity":
                denominator = torch.dot(last_y, last_y)
                if float(denominator) > 0:
                    scale = float(ys / denominator)
            else:
                model_energy = torch.dot(last_s, metric.apply_Q(last_s))
                if float(ys) > 0 and float(model_energy) > 0:
                    scale = float(model_energy / ys)
            scale = min(max(scale, 1.0e-8), 1.0e8)

        direction = scale * metric.apply_inverse(q)
        for index in range(len(old_steps)):
            beta = inverse_curvatures[index] * torch.dot(
                old_grad_differences[index], direction
            )
            direction.add_(old_steps[index], alpha=alphas[index] - beta)
        direction = project_logit_gauge(direction, shape)

        directional_derivative = torch.dot(gradient, direction)
        if float(directional_derivative) >= -tolerance_change:
            old_steps.clear()
            old_grad_differences.clear()
            inverse_curvatures.clear()
            direction = project_logit_gauge(-metric.apply_inverse(gradient), shape)
            directional_derivative = torch.dot(gradient, direction)
        if float(directional_derivative) >= 0:
            direction = -gradient
            directional_derivative = -torch.dot(gradient, gradient)

        remaining = max_evaluations - evaluations
        if remaining <= 0:
            break
        initial_step = 1.0
        if iteration == 0 and getattr(metric, "kind", "") == "identity":
            initial_step = min(1.0, 1.0 / max(float(gradient.abs().sum()), 1.0e-30))

        base = x.clone()

        def line_objective(base_point: Tensor, step: float, search_direction: Tensor):
            trial = base_point + step * search_direction
            _, trial_value, trial_gradient = value_gradient(trial)
            return trial_value, trial_gradient

        new_value, new_gradient, step, _ = _strong_wolfe(
            line_objective,
            base,
            initial_step,
            direction,
            value,
            gradient,
            directional_derivative,
            tolerance_change=tolerance_change,
            max_ls=max(1, min(25, remaining)),
        )
        new_x = project_logit_gauge(base + step * direction, shape)
        new_gradient = project_logit_gauge(new_gradient, shape)
        new_value = float(new_value)

        step_vector = new_x - x
        gradient_difference = new_gradient - gradient
        ys = torch.dot(gradient_difference, step_vector)
        pair_scale = float(torch.linalg.vector_norm(step_vector)) * float(
            torch.linalg.vector_norm(gradient_difference)
        )
        if float(ys) > curvature_tolerance * max(pair_scale, 1.0e-30):
            if len(old_steps) == history_size:
                old_steps.pop(0)
                old_grad_differences.pop(0)
                inverse_curvatures.pop(0)
            old_steps.append(step_vector)
            old_grad_differences.append(gradient_difference)
            inverse_curvatures.append(1.0 / ys)
            accepted_pairs += 1
        else:
            skipped_pairs += 1

        step_inf = float(step_vector.abs().max())
        value_change = abs(new_value - value)
        x, value, gradient = new_x, new_value, new_gradient
        completed_iterations = iteration + 1

        if progress is not None:
            progress(
                {
                    "iteration": float(completed_iterations),
                    "evaluations": float(evaluations),
                    "value": value,
                    "gradient_inf": float(gradient.abs().max()),
                    "history": float(len(old_steps)),
                    "scale": scale,
                }
            )

        if step_inf <= tolerance_change or value_change <= tolerance_change:
            break

    return LBFGSResult(
        x=x.detach(),
        fun=float(value),
        gradient_inf=float(gradient.abs().max()),
        iterations=completed_iterations,
        evaluations=evaluations,
        accepted_pairs=accepted_pairs,
        skipped_pairs=skipped_pairs,
        history_length=len(old_steps),
        trace=tuple(trace),
    )
