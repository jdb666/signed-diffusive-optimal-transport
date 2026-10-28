"""Exact damped Newton-CG for the flux-eliminated logit geodesic action.

The outer method uses exact PyTorch Hessian-vector products.  A positive
sine--Fourier model is used only as a preconditioner for the inner linear
solve; it never replaces the true Hessian.  Levenberg damping globalizes the
iterations and is removed after the full Newton model becomes reliable.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import torch


Tensor = torch.Tensor


def project_logit_gauge(vector: Tensor, shape: Tuple[int, int]) -> Tensor:
    rows = vector.reshape(shape)
    return (rows - rows.mean(dim=1, keepdim=True)).reshape(-1)


def dst1(values: Tensor, time_intervals: int) -> Tensor:
    """Orthonormal DST-I along the first axis."""
    if values.shape[0] != time_intervals - 1:
        raise ValueError("DST-I input has the wrong number of interior time rows")
    extension = values.new_zeros((2 * time_intervals,) + values.shape[1:])
    extension[1:time_intervals] = values
    extension[time_intervals + 1 :] = -torch.flip(values, dims=(0,))
    return -torch.fft.fft(extension, dim=0).imag[1:time_intervals] / math.sqrt(
        2 * time_intervals
    )


class CurrentSpectralPreconditioner:
    """Positive homogenized symbol for the exact Newton system."""

    def __init__(
        self,
        time_intervals: int,
        spatial_points: int,
        h: float,
        dx: float,
        c_symbol: Tensor,
        floor_relative: float = 1.0e-3,
    ):
        self.time_intervals = int(time_intervals)
        self.spatial_points = int(spatial_points)
        self.shape = (self.time_intervals - 1, self.spatial_points)
        self.h = float(h)
        self.dx = float(dx)
        self.c_symbol = c_symbol.detach()

        p = torch.arange(
            1,
            self.time_intervals,
            dtype=self.c_symbol.real.dtype,
            device=self.c_symbol.device,
        )
        angle = math.pi * p / (2.0 * self.time_intervals)
        self.temporal_difference = 4.0 * torch.sin(angle) ** 2
        self.temporal_average = torch.cos(angle) ** 2
        self.base_eigenvalues = (
            self.dx
            * self.temporal_difference[:, None]
            * self.c_symbol.abs()[None, :].square()
            / self.h
        )
        positive = self.base_eigenvalues[self.base_eigenvalues > 0]
        if positive.numel() == 0:
            raise ValueError("the Green/time preconditioner has no positive mode")
        self.lambda_max = float(positive.max())
        self.floor = float(floor_relative) * self.lambda_max
        if self.floor <= 0:
            raise ValueError("floor_relative must be positive")
        self.diagonal = self.base_eigenvalues + self.floor

    def _C(self, values: Tensor) -> Tensor:
        return torch.fft.irfft(
            self.c_symbol[None] * torch.fft.rfft(values, dim=1),
            n=self.spatial_points,
            dim=1,
        )

    def update(self, logits_flat: Tensor, nu_in: Tensor, nu_fin: Tensor) -> None:
        """Update the averaged density and nonzero-flux part of the symbol."""
        logits = project_logit_gauge(logits_flat, self.shape).reshape(self.shape)
        density = torch.softmax(logits, dim=1) / self.dx
        path = torch.cat([nu_in[None], density, nu_fin[None]], dim=0)
        rho_bar = 0.5 * (path[1:] + path[:-1])
        weight = 1.0 / rho_bar.clamp_min(1.0e-14)
        z = self._C(path[1:] - path[:-1])
        constant = -(
            (z * weight).sum(dim=1) / weight.sum(dim=1)
        ).unsqueeze(1)
        momentum = z + constant
        kappa = momentum / (self.h * rho_bar)

        density_scale = density.mean()
        kappa_energy = (rho_bar * kappa.square()).mean()
        self.diagonal = (
            density_scale * self.base_eigenvalues
            + self.dx
            * self.h
            * kappa_energy
            * self.temporal_average[:, None]
            + self.floor
        )

    def apply_inverse(self, vector: Tensor, damping: float) -> Tensor:
        rows = project_logit_gauge(vector, self.shape).reshape(self.shape)
        coefficients = torch.fft.rfft(dst1(rows, self.time_intervals), dim=1)
        coefficients = coefficients / (self.diagonal + float(damping))
        coefficients[:, 0] = 0
        result = dst1(
            torch.fft.irfft(coefficients, n=self.spatial_points, dim=1),
            self.time_intervals,
        )
        return project_logit_gauge(result.reshape(-1), self.shape)


class CurrentPositiveGram:
    """Exact positive pullback Hessian ``S^* H_rho S`` at a fixed path.

    The coefficients are detached when :meth:`update` is called.  Subsequent
    calls to :meth:`apply` therefore implement the linear operator in the
    five-step Gram formula, rather than differentiating the logit chart a
    second time.  This is the curvature model used by the global phase.
    """

    def __init__(
        self,
        time_intervals: int,
        spatial_points: int,
        h: float,
        dx: float,
        c_symbol: Tensor,
    ):
        self.time_intervals = int(time_intervals)
        self.spatial_points = int(spatial_points)
        self.shape = (self.time_intervals - 1, self.spatial_points)
        self.h = float(h)
        self.dx = float(dx)
        self.c_symbol = c_symbol.detach()
        self.rho_interior: Optional[Tensor] = None
        self.weight: Optional[Tensor] = None
        self.kappa: Optional[Tensor] = None

    def _C(self, values: Tensor) -> Tensor:
        return torch.fft.irfft(
            self.c_symbol[None] * torch.fft.rfft(values, dim=1),
            n=self.spatial_points,
            dim=1,
        )

    def _C_adjoint(self, values: Tensor) -> Tensor:
        return torch.fft.irfft(
            self.c_symbol.conj()[None] * torch.fft.rfft(values, dim=1),
            n=self.spatial_points,
            dim=1,
        )

    def update(self, logits_flat: Tensor, nu_in: Tensor, nu_fin: Tensor) -> None:
        logits = project_logit_gauge(logits_flat, self.shape).reshape(self.shape)
        density = (torch.softmax(logits, dim=1) / self.dx).detach()
        path = torch.cat([nu_in[None], density, nu_fin[None]], dim=0)
        rho_bar = 0.5 * (path[1:] + path[:-1])
        weight = 1.0 / rho_bar.clamp_min(1.0e-14)
        z = self._C(path[1:] - path[:-1])
        constant = -(
            (z * weight).sum(dim=1) / weight.sum(dim=1)
        ).unsqueeze(1)
        momentum = z + constant
        self.rho_interior = density
        self.weight = weight
        self.kappa = momentum / (self.h * rho_bar)

    def _S(self, values: Tensor) -> Tensor:
        if self.rho_interior is None:
            raise RuntimeError("update must be called before apply")
        rho_mean = self.dx * (self.rho_interior * values).sum(
            dim=1, keepdim=True
        )
        return self.rho_interior * (values - rho_mean)

    @staticmethod
    def _D(values: Tensor) -> Tensor:
        endpoint = values.new_zeros((1, values.shape[1]))
        full = torch.cat([endpoint, values, endpoint], dim=0)
        return full[1:] - full[:-1]

    @staticmethod
    def _A(values: Tensor) -> Tensor:
        endpoint = values.new_zeros((1, values.shape[1]))
        full = torch.cat([endpoint, values, endpoint], dim=0)
        return 0.5 * (full[1:] + full[:-1])

    @staticmethod
    def _D_adjoint(values: Tensor) -> Tensor:
        return values[:-1] - values[1:]

    @staticmethod
    def _A_adjoint(values: Tensor) -> Tensor:
        return 0.5 * (values[:-1] + values[1:])

    def apply(self, vector: Tensor) -> Tensor:
        """Apply the exact positive Gram matrix on the logit quotient."""
        if self.weight is None or self.kappa is None:
            raise RuntimeError("update must be called before apply")
        rows = project_logit_gauge(vector, self.shape).reshape(self.shape)
        density_tangent = self._S(rows)
        residual = self._C(self._D(density_tangent)) - self.h * self.kappa * self._A(
            density_tangent
        )
        weighted = self.weight * residual
        kernel_coefficient = weighted.sum(dim=1, keepdim=True) / self.weight.sum(
            dim=1, keepdim=True
        )
        projected = weighted - self.weight * kernel_coefficient
        density_image = (
            self._D_adjoint(self._C_adjoint(projected))
            - self.h * self._A_adjoint(self.kappa * projected)
        ) / self.h
        result = self.dx * self._S(density_image)
        return project_logit_gauge(result.reshape(-1), self.shape)


@dataclass
class CGResult:
    step: Tensor
    iterations: int
    relative_residual: float
    converged: bool
    negative_curvature: bool
    curvature_breakdown: bool
    curvature_estimate: float


def preconditioned_cg(
    hessian_vector: Callable[[Tensor], Tensor],
    right_hand_side: Tensor,
    precondition: Callable[[Tensor], Tensor],
    damping: float,
    relative_tolerance: float,
    maximum_iterations: int,
    shape: Tuple[int, int],
) -> CGResult:
    """Solve (H + damping I) step = right_hand_side on the gauge quotient.

    Negative and numerically zero search-direction curvature are distinguished:
    the latter is a singular-system breakdown caught before the CG step-length
    division.
    """
    rhs = project_logit_gauge(right_hand_side, shape)
    rhs_norm = float(torch.linalg.vector_norm(rhs))
    if rhs_norm == 0:
        return CGResult(
            torch.zeros_like(rhs), 0, 0.0, True, False, False, math.inf
        )

    step = torch.zeros_like(rhs)
    residual = rhs.clone()
    z = precondition(residual)
    direction = z.clone()
    rz = torch.dot(residual, z)
    relative_residual = 1.0

    for iteration in range(1, maximum_iterations + 1):
        image = hessian_vector(direction) + float(damping) * direction
        curvature = torch.dot(direction, image)
        direction_norm_sq = torch.dot(direction, direction)
        rayleigh = float(curvature / direction_norm_sq)
        curvature_tolerance = 100.0 * torch.finfo(curvature.dtype).eps * max(
            1.0, float(direction_norm_sq)
        )
        if float(curvature) < -curvature_tolerance:
            return CGResult(
                step,
                iteration - 1,
                relative_residual,
                False,
                True,
                False,
                rayleigh,
            )
        if abs(float(curvature)) <= curvature_tolerance:
            return CGResult(
                step,
                iteration - 1,
                relative_residual,
                False,
                False,
                True,
                rayleigh,
            )

        alpha = rz / curvature
        step.add_(direction, alpha=alpha)
        residual.add_(image, alpha=-alpha)
        relative_residual = float(torch.linalg.vector_norm(residual)) / rhs_norm
        if relative_residual <= relative_tolerance:
            return CGResult(
                project_logit_gauge(step, shape),
                iteration,
                relative_residual,
                True,
                False,
                False,
                rayleigh,
            )

        z = precondition(residual)
        rz_new = torch.dot(residual, z)
        if abs(float(rz)) <= torch.finfo(rz.dtype).tiny:
            break
        beta = rz_new / rz
        direction = z + beta * direction
        rz = rz_new

    return CGResult(
        project_logit_gauge(step, shape),
        maximum_iterations,
        relative_residual,
        False,
        False,
        False,
        math.inf,
    )


@dataclass
class NewtonResult:
    x: Tensor
    fun: float
    gradient_inf: float
    iterations: int
    objective_evaluations: int
    gradient_evaluations: int
    hessian_vector_products: int
    accepted_steps: int
    rejected_steps: int
    trace: Sequence[Dict[str, float]]


def damped_newton_cg(
    x0: Tensor,
    objective: Callable[[Tensor], Tensor],
    preconditioner: CurrentSpectralPreconditioner,
    preconditioner_update: Callable[[Tensor], None],
    shape: Tuple[int, int],
    maximum_iterations: int = 100,
    maximum_cg_iterations: int = 200,
    tolerance_gradient: float = 1.0e-10,
    cg_maximum_relative_tolerance: float = 1.0e-1,
    cg_minimum_relative_tolerance: float = 1.0e-8,
    initial_damping_relative: float = 1.0e-3,
    undamped_retry_reduction: float = 0.25,
    acceptance_ratio: float = 1.0e-4,
    maximum_damping_attempts: int = 10,
    progress: Optional[Callable[[Dict[str, float]], None]] = None,
) -> NewtonResult:
    """Globally damped exact Newton-CG with local undamped convergence.

    An undamped solve is tried initially.  If the exact Hessian has negative
    curvature, it is retried only after the gradient has fallen by
    ``undamped_retry_reduction``.  Thus globalization does not pay for a doomed
    undamped solve at every iteration.  Once an undamped step is accepted, the
    CG forcing tolerance is proportional to the gradient norm; the resulting
    Newton-system residual is O(||g||^2), as required for local quadratic
    convergence.
    """

    if not 0.0 < undamped_retry_reduction < 1.0:
        raise ValueError("undamped_retry_reduction must lie strictly between 0 and 1")
    if not 0.0 < cg_minimum_relative_tolerance <= cg_maximum_relative_tolerance:
        raise ValueError("invalid CG relative-tolerance interval")

    # ``tolerance_gradient`` is applied to the mesh-normalized gradient
    # (1/(h dx)) dPhi/du.  The discrete objective is a Riemann sum whose
    # terms carry the space-time cell volume h*dx = 1/(N M), so a partial
    # derivative is that volume times a gradient density.  Testing the raw
    # partial derivatives against a fixed number would tighten the
    # criterion under refinement, and on a fine grid it can be satisfied by
    # the initial guess.
    cell_volume = 1.0 / ((shape[0] + 1) * shape[1])
    x = project_logit_gauge(x0.reshape(-1), shape).detach()
    objective_evaluations = 0
    gradient_evaluations = 0
    hessian_vector_products = 0
    accepted_steps = 0
    rejected_steps = 0
    trace: List[Dict[str, float]] = []
    initial_gradient_norm: Optional[float] = None
    damping: Optional[float] = None
    undamped_active = False
    next_undamped_relative_gradient = 1.0

    def value_only(point: Tensor) -> float:
        nonlocal objective_evaluations
        with torch.no_grad():
            value = float(objective(project_logit_gauge(point, shape)))
        objective_evaluations += 1
        return value

    completed_iterations = 0
    final_value = math.inf
    final_gradient = torch.full_like(x, math.inf)

    for outer_iteration in range(maximum_iterations + 1):
        x_graph = project_logit_gauge(x, shape).detach().requires_grad_(True)
        value_tensor = objective(x_graph)
        objective_evaluations += 1
        raw_gradient = torch.autograd.grad(value_tensor, x_graph, create_graph=True)[0]
        gradient_evaluations += 1
        gradient = project_logit_gauge(raw_gradient.detach(), shape)
        value = float(value_tensor.detach())
        gradient_norm = float(torch.linalg.vector_norm(gradient))
        gradient_inf = float(gradient.abs().max())
        gradient_normalized = gradient_inf / cell_volume
        final_value, final_gradient = value, gradient

        if initial_gradient_norm is None:
            initial_gradient_norm = max(gradient_norm, torch.finfo(gradient.dtype).eps)

        entry: Dict[str, float] = {
            "iteration": float(outer_iteration),
            "value": value,
            "gradient_norm": gradient_norm,
            "gradient_inf": gradient_inf,
            "damping": 0.0 if damping is None else damping,
            "objective_evaluations": float(objective_evaluations),
            "hessian_vector_products": float(hessian_vector_products),
            "gradient_normalized": gradient_normalized,
        }
        trace.append(entry)

        if (
            gradient_normalized <= tolerance_gradient
            or outer_iteration == maximum_iterations
        ):
            if progress is not None:
                progress(entry)
            completed_iterations = outer_iteration
            break

        preconditioner_update(x)
        if damping is None:
            damping = initial_damping_relative * max(
                preconditioner.lambda_max, preconditioner.floor
            )

        relative_gradient = gradient_norm / initial_gradient_norm
        # Loose solves are enough during globalization.  In the undamped
        # Newton phase eta_k = O(||g_k||), so ||H p + g|| = O(||g||^2).
        if undamped_active:
            forcing = max(
                cg_minimum_relative_tolerance,
                min(cg_maximum_relative_tolerance, relative_gradient),
            )
        else:
            forcing = max(
                cg_minimum_relative_tolerance,
                min(cg_maximum_relative_tolerance, math.sqrt(relative_gradient)),
            )

        def exact_hessian_vector(vector: Tensor) -> Tensor:
            nonlocal hessian_vector_products
            vector = project_logit_gauge(vector, shape)
            product = torch.autograd.grad(
                torch.dot(raw_gradient, vector),
                x_graph,
                retain_graph=True,
            )[0]
            hessian_vector_products += 1
            return project_logit_gauge(product.detach(), shape)

        accepted = False
        try_undamped = (
            undamped_active
            or relative_gradient <= next_undamped_relative_gradient
        )
        trial_damping = 0.0 if try_undamped else max(damping, preconditioner.floor)
        for _ in range(maximum_damping_attempts):
            cg = preconditioned_cg(
                exact_hessian_vector,
                -gradient,
                lambda vector: preconditioner.apply_inverse(vector, trial_damping),
                trial_damping,
                forcing,
                maximum_cg_iterations,
                shape,
            )
            if cg.negative_curvature or cg.curvature_breakdown:
                if trial_damping == 0.0:
                    undamped_active = False
                    next_undamped_relative_gradient = (
                        undamped_retry_reduction * relative_gradient
                    )
                    # Return to the last successful global damping.  A failed
                    # zero-damping probe is not evidence that it should grow.
                    trial_damping = max(
                        damping,
                        -cg.curvature_estimate + preconditioner.floor,
                        preconditioner.floor,
                    )
                else:
                    trial_damping = max(
                        4.0 * max(trial_damping, preconditioner.floor),
                        trial_damping
                        - cg.curvature_estimate
                        + preconditioner.floor,
                    )
                rejected_steps += 1
                continue

            step = project_logit_gauge(cg.step, shape)
            hessian_step = exact_hessian_vector(step)
            predicted_reduction = float(
                -torch.dot(gradient, step)
                - 0.5 * torch.dot(step, hessian_step)
            )
            if not math.isfinite(predicted_reduction) or predicted_reduction <= 0:
                if trial_damping == 0.0:
                    undamped_active = False
                    next_undamped_relative_gradient = (
                        undamped_retry_reduction * relative_gradient
                    )
                trial_damping = 4.0 * max(
                    trial_damping, damping, preconditioner.floor
                )
                rejected_steps += 1
                continue

            trial = project_logit_gauge(x + step, shape)
            trial_value = value_only(trial)
            actual_reduction = value - trial_value
            ratio = actual_reduction / predicted_reduction
            if math.isfinite(trial_value) and ratio > acceptance_ratio:
                x = trial.detach()
                accepted_steps += 1
                accepted = True
                entry.update(
                    {
                        "step_norm": float(torch.linalg.vector_norm(step)),
                        "predicted_reduction": predicted_reduction,
                        "actual_reduction": actual_reduction,
                        "ratio": ratio,
                        "cg_iterations": float(cg.iterations),
                        "cg_relative_residual": cg.relative_residual,
                        "accepted_damping": trial_damping,
                    }
                )
                if trial_damping == 0.0 and ratio > 0.75 and cg.converged:
                    undamped_active = True
                    damping = 0.0
                else:
                    undamped_active = False
                    if trial_damping == 0.0:
                        next_undamped_relative_gradient = (
                            undamped_retry_reduction * relative_gradient
                        )
                        damping = max(preconditioner.floor, 0.0)
                    else:
                        damping = trial_damping
                    if ratio < 0.25:
                        damping = 4.0 * max(damping, preconditioner.floor)
                completed_iterations = outer_iteration + 1
                break

            rejected_steps += 1
            if trial_damping == 0.0:
                undamped_active = False
                next_undamped_relative_gradient = (
                    undamped_retry_reduction * relative_gradient
                )
            trial_damping = 4.0 * max(
                trial_damping, damping, preconditioner.floor
            )

        if not accepted:
            # A guaranteed descent fallback keeps the global method moving.
            damping = max(trial_damping, damping, preconditioner.floor)
            direction = -preconditioner.apply_inverse(gradient, damping)
            directional_derivative = float(torch.dot(gradient, direction))
            step_length = 1.0
            for _ in range(25):
                trial = project_logit_gauge(x + step_length * direction, shape)
                trial_value = value_only(trial)
                if trial_value <= value + 1.0e-4 * step_length * directional_derivative:
                    x = trial.detach()
                    accepted_steps += 1
                    accepted = True
                    entry.update(
                        {
                            "step_norm": step_length
                            * float(torch.linalg.vector_norm(direction)),
                            "actual_reduction": value - trial_value,
                            "ratio": math.nan,
                            "cg_iterations": 0.0,
                            "cg_relative_residual": math.nan,
                            "accepted_damping": damping,
                        }
                    )
                    completed_iterations = outer_iteration + 1
                    break
                step_length *= 0.5
            if not accepted:
                if progress is not None:
                    progress(entry)
                break

        if progress is not None:
            progress(entry)

    return NewtonResult(
        x=x.detach(),
        fun=float(final_value),
        gradient_inf=float(final_gradient.abs().max()),
        iterations=completed_iterations,
        objective_evaluations=objective_evaluations,
        gradient_evaluations=gradient_evaluations,
        hessian_vector_products=hessian_vector_products,
        accepted_steps=accepted_steps,
        rejected_steps=rejected_steps,
        trace=tuple(trace),
    )


def global_local_newton_cg(
    x0: Tensor,
    objective: Callable[[Tensor], Tensor],
    positive_gram: CurrentPositiveGram,
    preconditioner: CurrentSpectralPreconditioner,
    coefficient_update: Callable[[Tensor], None],
    shape: Tuple[int, int],
    maximum_iterations: int = 100,
    maximum_cg_iterations: int = 500,
    tolerance_gradient: float = 1.0e-10,
    cg_maximum_relative_tolerance: float = 1.0e-1,
    cg_minimum_relative_tolerance: float = 1.0e-10,
    exact_retry_reduction: float = 0.25,
    acceptance_ratio: float = 1.0e-4,
    armijo_constant: float = 1.0e-4,
    maximum_backtracks: int = 30,
    progress: Optional[Callable[[Dict[str, float]], None]] = None,
) -> NewtonResult:
    """Positive-Gram globalization followed by undamped exact Newton-CG.

    An exact-Hessian probe is made initially and again after each prescribed
    reduction of the gradient norm.  A failed or indefinite probe is replaced
    by a PCG solve with the positive Gram operator and Armijo backtracking.
    Once an accurate exact step has ratio greater than ``0.75``, subsequent
    iterations remain in the undamped local Newton phase unless a probe fails.
    """

    if not 0.0 < exact_retry_reduction < 1.0:
        raise ValueError("exact_retry_reduction must lie strictly between 0 and 1")
    if not 0.0 < cg_minimum_relative_tolerance <= cg_maximum_relative_tolerance:
        raise ValueError("invalid CG relative-tolerance interval")

    # ``tolerance_gradient`` is applied to the mesh-normalized gradient
    # (1/(h dx)) dPhi/du.  The discrete objective is a Riemann sum whose
    # terms carry the space-time cell volume h*dx = 1/(N M), so a partial
    # derivative is that volume times a gradient density.  Testing the raw
    # partial derivatives against a fixed number would tighten the
    # criterion under refinement, and on a fine grid it can be satisfied by
    # the initial guess.
    cell_volume = 1.0 / ((shape[0] + 1) * shape[1])
    x = project_logit_gauge(x0.reshape(-1), shape).detach()
    objective_evaluations = 0
    gradient_evaluations = 0
    hessian_vector_products = 0
    accepted_steps = 0
    rejected_steps = 0
    trace: List[Dict[str, float]] = []
    initial_gradient_norm: Optional[float] = None
    exact_phase = False
    next_exact_relative_gradient = 1.0
    start_time = time.perf_counter()

    def value_only(point: Tensor) -> float:
        nonlocal objective_evaluations
        with torch.no_grad():
            value = float(objective(project_logit_gauge(point, shape)))
        objective_evaluations += 1
        return value

    completed_iterations = 0
    final_value = math.inf
    final_gradient = torch.full_like(x, math.inf)

    for outer_iteration in range(maximum_iterations + 1):
        x_graph = project_logit_gauge(x, shape).detach().requires_grad_(True)
        value_tensor = objective(x_graph)
        objective_evaluations += 1
        raw_gradient = torch.autograd.grad(value_tensor, x_graph, create_graph=True)[0]
        gradient_evaluations += 1
        gradient = project_logit_gauge(raw_gradient.detach(), shape)
        value = float(value_tensor.detach())
        gradient_norm = float(torch.linalg.vector_norm(gradient))
        gradient_inf = float(gradient.abs().max())
        gradient_normalized = gradient_inf / cell_volume
        final_value, final_gradient = value, gradient

        if initial_gradient_norm is None:
            initial_gradient_norm = max(gradient_norm, torch.finfo(gradient.dtype).eps)
        relative_gradient = gradient_norm / initial_gradient_norm
        forcing = max(
            cg_minimum_relative_tolerance,
            min(cg_maximum_relative_tolerance, relative_gradient),
        )
        entry: Dict[str, float] = {
            "iteration": float(outer_iteration),
            "value": value,
            "gradient_norm": gradient_norm,
            "gradient_inf": gradient_inf,
            "objective_evaluations": float(objective_evaluations),
            "hessian_vector_products": float(hessian_vector_products),
            "forcing": forcing,
            "gradient_normalized": gradient_normalized,
            "elapsed": time.perf_counter() - start_time,
        }
        trace.append(entry)

        if (
            gradient_normalized <= tolerance_gradient
            or outer_iteration == maximum_iterations
        ):
            if progress is not None:
                progress(entry)
            completed_iterations = outer_iteration
            break

        coefficient_update(x)

        def exact_hessian_vector(vector: Tensor) -> Tensor:
            nonlocal hessian_vector_products
            vector = project_logit_gauge(vector, shape)
            product = torch.autograd.grad(
                torch.dot(raw_gradient, vector),
                x_graph,
                retain_graph=True,
            )[0]
            hessian_vector_products += 1
            return project_logit_gauge(product.detach(), shape)

        def positive_hessian_vector(vector: Tensor) -> Tensor:
            nonlocal hessian_vector_products
            hessian_vector_products += 1
            return positive_gram.apply(vector)

        precondition = lambda vector: preconditioner.apply_inverse(vector, 0.0)
        accepted = False

        if exact_phase or relative_gradient <= next_exact_relative_gradient:
            exact_cg = preconditioned_cg(
                exact_hessian_vector,
                -gradient,
                precondition,
                0.0,
                forcing,
                maximum_cg_iterations,
                shape,
            )
            if not (exact_cg.negative_curvature or exact_cg.curvature_breakdown):
                step = project_logit_gauge(exact_cg.step, shape)
                hessian_step = exact_hessian_vector(step)
                predicted_reduction = float(
                    -torch.dot(gradient, step)
                    - 0.5 * torch.dot(step, hessian_step)
                )
                if math.isfinite(predicted_reduction) and predicted_reduction > 0:
                    trial = project_logit_gauge(x + step, shape)
                    trial_value = value_only(trial)
                    actual_reduction = value - trial_value
                    ratio = actual_reduction / predicted_reduction
                    if math.isfinite(trial_value) and ratio > acceptance_ratio:
                        x = trial.detach()
                        accepted_steps += 1
                        accepted = True
                        exact_phase = bool(exact_cg.converged and ratio > 0.75)
                        if not exact_phase:
                            next_exact_relative_gradient = (
                                exact_retry_reduction * relative_gradient
                            )
                        entry.update(
                            {
                                "phase": 1.0,
                                "step_length": 1.0,
                                "predicted_reduction": predicted_reduction,
                                "actual_reduction": actual_reduction,
                                "ratio": ratio,
                                "cg_iterations": float(exact_cg.iterations),
                                "cg_relative_residual": exact_cg.relative_residual,
                            }
                        )
            if not accepted:
                exact_phase = False
                next_exact_relative_gradient = exact_retry_reduction * relative_gradient
                rejected_steps += 1

        if not accepted:
            gram_cg = preconditioned_cg(
                positive_hessian_vector,
                -gradient,
                precondition,
                0.0,
                forcing,
                maximum_cg_iterations,
                shape,
            )
            step = project_logit_gauge(gram_cg.step, shape)
            directional_derivative = float(torch.dot(gradient, step))
            if (
                gram_cg.negative_curvature
                or gram_cg.curvature_breakdown
                or not math.isfinite(directional_derivative)
                or directional_derivative >= 0
            ):
                step = -precondition(gradient)
                directional_derivative = float(torch.dot(gradient, step))

            step_length = 1.0
            for _ in range(maximum_backtracks):
                trial = project_logit_gauge(x + step_length * step, shape)
                trial_value = value_only(trial)
                if (
                    math.isfinite(trial_value)
                    and trial_value
                    <= value + armijo_constant * step_length * directional_derivative
                ):
                    x = trial.detach()
                    accepted_steps += 1
                    accepted = True
                    entry.update(
                        {
                            "phase": 0.0,
                            "step_length": step_length,
                            "actual_reduction": value - trial_value,
                            "ratio": math.nan,
                            "cg_iterations": float(gram_cg.iterations),
                            "cg_relative_residual": gram_cg.relative_residual,
                        }
                    )
                    break
                step_length *= 0.5

        if not accepted:
            if progress is not None:
                progress(entry)
            break

        completed_iterations = outer_iteration + 1
        entry["elapsed"] = time.perf_counter() - start_time
        entry["hessian_vector_products"] = float(hessian_vector_products)
        if progress is not None:
            progress(entry)

    return NewtonResult(
        x=x.detach(),
        fun=float(final_value),
        gradient_inf=float(final_gradient.abs().max()),
        iterations=completed_iterations,
        objective_evaluations=objective_evaluations,
        gradient_evaluations=gradient_evaluations,
        hessian_vector_products=hessian_vector_products,
        accepted_steps=accepted_steps,
        rejected_steps=rejected_steps,
        trace=tuple(trace),
    )
