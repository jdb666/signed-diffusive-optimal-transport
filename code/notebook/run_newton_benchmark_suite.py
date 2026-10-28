#!/usr/bin/env python3
"""Reproduce the pure Wasserstein/diffusive Newton benchmark suite.

The script solves six fixed-grid geodesic problems with the global--local
Newton--CG method, constructs a hard-min dual lower bound, and writes the
tables and figures used by ``doc/globalized_newton_dynamic_OT.tex``.
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import numpy.ma as ma
import torch
from matplotlib.colors import LogNorm

from geodesic_newton_cg import (
    CurrentPositiveGram,
    preconditioned_cg,
    CurrentSpectralPreconditioner,
    global_local_newton_cg,
    project_logit_gauge,
)
from proximal_dr_baseline import run_douglas_rachford


DTYPE = torch.float64
CDTYPE = torch.complex128
CASE_ORDER = ("peaked", "creneau", "diffuse")
METRIC_ORDER = ("W2", "DIFFUSIVE")
CASE_LABEL = {"peaked": "peaked", "creneau": "cr\N{LATIN SMALL LETTER E WITH ACUTE}neau", "diffuse": "diffuse"}
METRIC_LABEL = {"W2": "Wasserstein", "DIFFUSIVE": "diffusive"}
METRIC_MATH = {"W2": r"$W_2$", "DIFFUSIVE": "diffusive"}
PROXIMAL_GAMMA = {"W2": 204.8, "DIFFUSIVE": 409.6}
# Antipodal peak displacement, as in the companion paper's Figure 3: the
# shortest periodic arc is then the leftward one through the seam, so the
# geodesic crosses the periodic boundary and periodicity becomes visible.
PEAK_IN, PEAK_FIN, PEAK_SIGMA = 0.25, 0.75, 0.025


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--M", type=int, default=63)
    parser.add_argument("--N", type=int, default=64)
    parser.add_argument("--cushion", type=float, default=1.0e-2)
    parser.add_argument("--newton-maxit", type=int, default=160)
    parser.add_argument("--cg-maxit", type=int, default=400)
    # Tolerance on the mesh-normalized gradient (1/(h dx)) dPhi/du.  The
    # default is the exact equivalent of the absolute 1e-8 used for the
    # published 63x64 suite, so those results reproduce unchanged.  The flag
    # is renamed so that an old --gtol invocation fails loudly rather than
    # silently applying a 4032x looser criterion.
    parser.add_argument("--gtol-normalized", type=float, default=1.0e-8 * 64 * 63)
    parser.add_argument("--dual-maxit", type=int, default=500)
    parser.add_argument("--proximal-maxit", type=int, default=10000)
    parser.add_argument("--proximal-checkpoint", type=int, default=100)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument(
        "--cases", nargs="+", choices=CASE_ORDER, default=list(CASE_ORDER)
    )
    parser.add_argument(
        "--metrics", nargs="+", choices=METRIC_ORDER, default=list(METRIC_ORDER)
    )
    parser.add_argument("--output-dir", type=Path, default=Path("results/newton_suite"))
    parser.add_argument("--figure-dir", type=Path, default=Path("doc"))
    return parser.parse_args()


def spatial_symbol(metric: str, points: int, dx: float) -> torch.Tensor:
    frequencies = 2.0 * math.pi * torch.fft.rfftfreq(points, d=dx).to(DTYPE)
    symbol = torch.zeros(frequencies.shape[0], dtype=CDTYPE)
    if metric == "DIFFUSIVE":
        symbol[1:] = (1.0 / frequencies[1:].square()).to(CDTYPE)
    else:
        if points % 2 == 0:
            raise ValueError("the Wasserstein Fourier discretization requires odd M")
        symbol[1:] = (1.0 / (1j * frequencies[1:])).to(CDTYPE)
    return symbol


def apply_c(values: torch.Tensor, symbol: torch.Tensor, points: int) -> torch.Tensor:
    return torch.fft.irfft(
        symbol[None] * torch.fft.rfft(values, dim=1), n=points, dim=1
    )


def endpoints(case: str, grid: torch.Tensor, dx: float, cushion: float):
    def normalize(values: torch.Tensor) -> torch.Tensor:
        return values / (values.sum() * dx)

    def periodic_gaussian(center: float, sigma: float) -> torch.Tensor:
        distance = (grid - center + 0.5) % 1.0 - 0.5
        return normalize(cushion + torch.exp(-0.5 * (distance / sigma).square()))

    def gaussian(center: float, sigma: float) -> torch.Tensor:
        return normalize(cushion + torch.exp(-0.5 * ((grid - center) / sigma).square()))

    def box(left: float, right: float) -> torch.Tensor:
        indicator = ((grid >= left) & (grid <= right)).to(DTYPE)
        return normalize(cushion + indicator)

    if case == "peaked":
        return (
            periodic_gaussian(PEAK_IN, PEAK_SIGMA),
            periodic_gaussian(PEAK_FIN, PEAK_SIGMA),
        )
    if case == "creneau":
        return box(0.20, 0.40), box(0.60, 0.80)
    if case == "diffuse":
        return gaussian(0.50, 0.20), gaussian(0.50, 0.10)
    raise ValueError(case)


def solve_case(metric: str, case: str, args: argparse.Namespace) -> dict:
    points, slabs = args.M, args.N
    dx, h = 1.0 / points, 1.0 / slabs
    grid = torch.arange(points, dtype=DTYPE) * dx
    symbol = spatial_symbol(metric, points, dx)
    nu_in, nu_fin = endpoints(case, grid, dx, args.cushion)
    shape = (slabs - 1, points)
    interior_times = torch.linspace(0.0, 1.0, slabs + 1, dtype=DTYPE)[1:slabs, None]
    initial_density = (1.0 - interior_times) * nu_in + interior_times * nu_fin
    if metric == "W2" and case == "peaked":
        # Rigid translation along a shortest periodic arc.  At the antipodal
        # displacement the two arcs are equally short and this selects the
        # leftward one, which wraps through the seam.
        peak_delta = (PEAK_FIN - PEAK_IN + 0.5) % 1.0 - 0.5
        translated = []
        for time_value in interior_times[:, 0]:
            center = PEAK_IN + peak_delta * float(time_value)
            distance = (grid - center + 0.5) % 1.0 - 0.5
            values = args.cushion + torch.exp(
                -0.5 * (distance / PEAK_SIGMA).square()
            )
            translated.append(values / (values.sum() * dx))
        initial_density = torch.stack(translated)
    elif metric == "W2" and case == "creneau":
        # On this 63-point grid the two sampled boxes differ by 25 cells.
        # Fractional convex interpolation of adjacent rolls stays positive.
        source_index = int(torch.nonzero(nu_in > nu_in.min() + 0.5 * (nu_in.max() - nu_in.min()))[0])
        target_index = int(torch.nonzero(nu_fin > nu_fin.min() + 0.5 * (nu_fin.max() - nu_fin.min()))[0])
        total_shift = target_index - source_index
        translated = []
        for time_value in interior_times[:, 0]:
            shift = total_shift * float(time_value)
            lower = math.floor(shift)
            fraction = shift - lower
            values = (1.0 - fraction) * torch.roll(nu_in, lower) + fraction * torch.roll(nu_in, lower + 1)
            translated.append(values)
        initial_density = torch.stack(translated)

    def unpack(logits_flat: torch.Tensor) -> torch.Tensor:
        logits = project_logit_gauge(logits_flat, shape).reshape(shape)
        return torch.softmax(logits, dim=1) / dx

    def action_of_path(path: torch.Tensor):
        rho_bar = 0.5 * (path[1:] + path[:-1])
        z = apply_c(path[1:] - path[:-1], symbol, points)
        inverse = 1.0 / rho_bar.clamp_min(1.0e-14)
        constant = -(
            (z * inverse).sum(dim=1) / inverse.sum(dim=1)
        ).unsqueeze(1)
        momentum = z + constant
        action = 0.5 * dx / h * (momentum.square() * inverse).sum()
        return action, momentum, rho_bar

    def objective(logits_flat: torch.Tensor) -> torch.Tensor:
        density = unpack(logits_flat)
        path = torch.cat([nu_in[None], density, nu_fin[None]], dim=0)
        return action_of_path(path)[0]

    initial_path = torch.cat([nu_in[None], initial_density, nu_fin[None]], dim=0)
    logits0 = project_logit_gauge(torch.log(initial_density).reshape(-1), shape)
    gram = CurrentPositiveGram(slabs, points, h, dx, symbol)
    preconditioner = CurrentSpectralPreconditioner(
        slabs, points, h, dx, symbol, floor_relative=1.0e-3
    )

    def update_coefficients(logits_flat: torch.Tensor) -> None:
        gram.update(logits_flat, nu_in, nu_fin)
        preconditioner.update(logits_flat, nu_in, nu_fin)

    def progress(row: dict) -> None:
        iteration = int(row["iteration"])
        if (
            iteration < 3
            or iteration % 20 == 0
            or row.get("gradient_normalized", float("inf")) <= args.gtol_normalized
        ):
            phase = "exact" if row.get("phase") == 1.0 else "Gram"
            print(
                f"  k={iteration:3d} J={row['value']:.8e} "
                f"|g|inf={row['gradient_inf']:.2e} {phase} "
                f"CG={row.get('cg_iterations', float('nan')):.0f}",
                flush=True,
            )

    print(
        f"\n{METRIC_LABEL[metric]} / {CASE_LABEL[case]}: M={points}, N={slabs}",
        flush=True,
    )
    primal_start = time.perf_counter()
    result = global_local_newton_cg(
        logits0,
        objective,
        gram,
        preconditioner,
        update_coefficients,
        shape,
        maximum_iterations=args.newton_maxit,
        maximum_cg_iterations=args.cg_maxit,
        tolerance_gradient=args.gtol_normalized,
        cg_minimum_relative_tolerance=1.0e-7,
        progress=progress,
    )
    primal_seconds = time.perf_counter() - primal_start

    # Newton decrement (1/2) g^T H^{-1} g at the final iterate, an estimate of
    # the primal suboptimality J_UB - E.  The positive Gram model is used for
    # H; it coincides with the exact logit Hessian at a positive stationary
    # point, which is where this is evaluated.  It is an estimator, not a
    # bound, and is reported alongside the certified bracket for calibration.
    decrement_start = time.perf_counter()
    update_coefficients(result.x)
    x_final = result.x.detach().clone().requires_grad_(True)
    final_value = objective(x_final)
    (final_gradient,) = torch.autograd.grad(final_value, x_final)
    final_gradient = project_logit_gauge(final_gradient.detach(), shape)
    decrement_solve = preconditioned_cg(
        lambda vector: gram.apply(vector),
        final_gradient,
        lambda vector: preconditioner.apply_inverse(vector, 0.0),
        0.0,
        1.0e-10,
        4 * args.cg_maxit,
        shape,
    )
    newton_decrement = 0.5 * float(
        torch.dot(final_gradient, decrement_solve.step)
    )
    decrement_seconds = time.perf_counter() - decrement_start

    density = unpack(result.x).detach()
    path = torch.cat([nu_in[None], density, nu_fin[None]], dim=0)
    action, momentum, rho_bar = action_of_path(path)
    upper_bound = float(action)

    # The momentum stationarity equation gives a natural mean-free dual seed.
    psi = (-(momentum / (h * rho_bar))).detach()
    psi -= psi.mean(dim=1, keepdim=True)
    psi.requires_grad_(True)
    # A refinement study can supply the converged dual field of the previous
    # (coarser) time grid.  It is kept only if it is the better of the two
    # seeds under the hard functional, so warm starting can never degrade the
    # certificate.
    warm_psi = getattr(args, "initial_psi", None)
    warm_start_used = False

    def dual_value(raw_psi: torch.Tensor, gamma: float | None) -> torch.Tensor:
        centered = raw_psi - raw_psi.mean(dim=1, keepdim=True)
        phi = (
            apply_c(centered, symbol, points)
            if metric == "DIFFUSIVE"
            else -apply_c(centered, symbol, points)
        )
        square = centered.square()
        residual = phi[1:] - phi[:-1] - 0.25 * h * (square[:-1] + square[1:])
        if gamma is None:
            slice_minimum = residual.min(dim=1).values
        else:
            slice_minimum = -torch.logsumexp(-gamma * residual, dim=1) / gamma
        return (
            dx * ((phi[0] - 0.25 * h * square[0]) * nu_in).sum()
            - dx * ((phi[-1] + 0.25 * h * square[-1]) * nu_fin).sum()
            + slice_minimum.sum()
        )

    dual_start = time.perf_counter()
    hard_values = [float(dual_value(psi.detach(), None))]
    best_psi = psi.detach().clone()
    if warm_psi is not None and tuple(warm_psi.shape) == tuple(psi.shape):
        warm = warm_psi.detach().clone()
        warm -= warm.mean(dim=1, keepdim=True)
        warm_hard = float(dual_value(warm, None))
        print(
            f"    dual seeds: momentum={hard_values[0]:.8e}, "
            f"warm start={warm_hard:.8e}",
            flush=True,
        )
        if warm_hard > hard_values[0]:
            hard_values.append(warm_hard)
            best_psi = warm
            warm_start_used = True
    dual_trace = []
    # The softmin error is O(1/gamma) per slab and there are N slabs, so a
    # schedule that does not grow with N leaves a bracket proportional to
    # N/gamma.  Callers that refine in time pass a scaled schedule.
    gamma_schedule = getattr(args, "gamma_schedule", None) or (
        1.0e3, 1.0e4, 1.0e5, 1.0e6, 1.0e7, 1.0e8, 1.0e9
    )
    for gamma in gamma_schedule:
        # Safeguard the rigorous certificate: a smooth stage is warm-started
        # from the best hard-min iterate found so far and is retained only if
        # its hard-min value improves.
        with torch.no_grad():
            psi.copy_(best_psi)
        optimizer = torch.optim.LBFGS(
            [psi],
            max_iter=args.dual_maxit,
            tolerance_grad=1.0e-15,
            tolerance_change=1.0e-19,
            history_size=100,
            line_search_fn="strong_wolfe",
        )

        def closure():
            optimizer.zero_grad()
            loss = -dual_value(psi, gamma)
            loss.backward()
            dual_trace.append(float(-loss.detach()))
            return loss

        optimizer.step(closure)
        hard = float(dual_value(psi.detach(), None))
        hard_values.append(hard)
        if hard > max(hard_values[:-1]):
            best_psi = psi.detach().clone()
        print(f"    gamma={gamma:.0e}: hard dual={hard:.8e}", flush=True)
    dual_seconds = time.perf_counter() - dual_start
    lower_bound = max(hard_values)
    relative_gap = (upper_bound - lower_bound) / upper_bound
    final_trace = result.trace[-1]
    exact_steps = sum(row.get("phase") == 1.0 for row in result.trace)
    print(
        f"  bracket [{lower_bound:.8e}, {upper_bound:.8e}], "
        f"gap={100.0 * relative_gap:.3f}%, primal={primal_seconds:.2f}s, "
        f"dual={dual_seconds:.2f}s",
        flush=True,
    )

    proximal_baseline = None
    proximal_path = None
    if case == "peaked" and args.proximal_maxit > 0:
        gamma = PROXIMAL_GAMMA[metric]
        print(
            f"  nonsmooth Douglas--Rachford baseline: gamma={gamma:g}, "
            f"iterations={args.proximal_maxit}",
            flush=True,
        )
        proximal_result = run_douglas_rachford(
            initial_path,
            symbol,
            h,
            dx,
            gamma,
            args.proximal_maxit,
            args.proximal_checkpoint,
        )
        proximal_trace = []
        for row in proximal_result.trace:
            certified_gap = max(
                (row["action"] - lower_bound) / row["action"], 0.0
            )
            proximal_trace.append(
                {
                    **row,
                    "certified_relative_gap": certified_gap,
                }
            )
        best_row = min(proximal_trace, key=lambda row: row["action"])
        proximal_baseline = {
            "method": "Douglas--Rachford",
            "gamma": gamma,
            "iterations": proximal_result.iterations,
            "best_iteration": proximal_result.best_iteration,
            "seconds": proximal_result.seconds,
            "best_action": best_row["action"],
            "certified_relative_gap": best_row["certified_relative_gap"],
            "fixed_residual": best_row["fixed_residual"],
            "relative_fixed_residual": best_row["relative_fixed_residual"],
            "simplex_repair": best_row["simplex_repair"],
            "minimum_affine_density": best_row["minimum_affine_density"],
            "trace": proximal_trace,
        }
        proximal_path = proximal_result.feasible_path.cpu().numpy()
        print(
            f"    best feasible J={best_row['action']:.8e} at "
            f"k={proximal_result.best_iteration}, certified gap="
            f"{100.0 * best_row['certified_relative_gap']:.3f}%, "
            f"time={proximal_result.seconds:.2f}s",
            flush=True,
        )

    record = {
        "metric": metric,
        "case": case,
        "M": points,
        "N": slabs,
        "cushion": args.cushion,
        "upper_bound": upper_bound,
        "lower_bound": lower_bound,
        "relative_gap": relative_gap,
        "gradient_inf": float(final_trace["gradient_inf"]),
        "dual_field": best_psi.detach().cpu().clone(),
        "newton_decrement": newton_decrement,
        "decrement_cg_iterations": decrement_solve.iterations,
        "decrement_cg_converged": bool(decrement_solve.converged),
        "decrement_seconds": decrement_seconds,
        "warm_start_used": warm_start_used,
        "outer_iterations": result.iterations,
        "operator_products": result.hessian_vector_products,
        "exact_steps": exact_steps,
        "primal_seconds": primal_seconds,
        "dual_seconds": dual_seconds,
        "trace": [
            {
                "iteration": int(row["iteration"]),
                "value": float(row["value"]),
                "gradient_inf": float(row["gradient_inf"]),
                "elapsed": float(row["elapsed"]),
                "phase": "exact" if row.get("phase") == 1.0 else "Gram",
            }
            for row in result.trace
        ],
        "dual_trace": dual_trace,
        "hard_dual_stages": hard_values,
        "path": path.detach().cpu().numpy(),
        "momentum": momentum.detach().cpu().numpy(),
        "grid": grid.detach().cpu().numpy(),
    }
    if proximal_baseline is not None:
        record["proximal_baseline"] = proximal_baseline
        record["proximal_path"] = proximal_path
    return record


def midpoint_field(result: dict):
    """Half-step density and the field m/(h rho_bar), masked on the vacuum.

    The mask threshold and the 98th-percentile symmetric scale reproduce the
    convention used for Figure 3 of the companion paper.
    """
    path = result["path"]
    slabs = path.shape[0] - 1
    rho_bar = 0.5 * (path[1:] + path[:-1])
    field = result["momentum"] / (rho_bar / slabs)
    masked = ma.masked_where(rho_bar < 1.0e-3 * rho_bar.max(), field)
    scale = (
        np.percentile(np.abs(masked.compressed()), 98) if masked.count() else 1.0
    )
    return masked, float(scale)


def panel_title(metric: str, case: str) -> str:
    return f"{METRIC_MATH[metric]} {CASE_LABEL[case]}"


def write_results(results: list[dict], args: argparse.Namespace) -> None:
    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.figure_dir.mkdir(parents=True, exist_ok=True)
    serializable = []
    for result in results:
        arrays = {"path", "momentum", "grid", "proximal_path"}
        serializable.append({key: value for key, value in result.items() if key not in arrays})
        stem = f"{result['metric'].lower()}_{result['case']}"
        stored_arrays = {
            "path": result["path"],
            "momentum": result["momentum"],
            "grid": result["grid"],
        }
        if "proximal_path" in result:
            stored_arrays["proximal_path"] = result["proximal_path"]
        np.savez_compressed(args.output_dir / f"{stem}.npz", **stored_arrays)
    metadata = {
        "machine": platform.platform(),
        "processor": platform.processor(),
        "torch": torch.__version__,
        "threads": args.threads,
        "parameters": vars(args) | {"output_dir": str(args.output_dir), "figure_dir": str(args.figure_dir)},
        "results": serializable,
    }
    (args.output_dir / "summary.json").write_text(json.dumps(metadata, indent=2) + "\n")

    by_key = {(result["metric"], result["case"]): result for result in results}
    available_metrics = [m for m in METRIC_ORDER if any(r["metric"] == m for r in results)]
    available_cases = [c for c in CASE_ORDER if any(r["case"] == c for r in results)]

    fig, axes = plt.subplots(
        len(available_metrics), len(available_cases),
        figsize=(4.5 * len(available_cases), 3.6 * len(available_metrics)),
        squeeze=False,
    )
    for row, metric in enumerate(available_metrics):
        for col, case in enumerate(available_cases):
            result = by_key[(metric, case)]
            path = result["path"]
            image = axes[row, col].imshow(
                path, origin="lower", aspect="auto", extent=(0, 1, 0, 1),
                cmap="viridis", norm=LogNorm(vmin=path.min(), vmax=path.max()),
            )
            axes[row, col].set_title(
                panel_title(metric, case) + ": certified $\\nu^\\ast(t,x)$\n"
                f"$J^\\ast\\in[{result['lower_bound']:.5e},\\,"
                f"{result['upper_bound']:.5e}]$",
                fontsize=9,
            )
            axes[row, col].set_xlabel("x")
            if col == 0:
                axes[row, col].set_ylabel("t")
            fig.colorbar(image, ax=axes[row, col], pad=0.02)
    fig.tight_layout()
    fig.savefig(args.figure_dir / "fig_newton_geodesic_maps.pdf", bbox_inches="tight")
    fig.savefig(args.figure_dir / "fig_newton_geodesic_maps.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(
        len(available_metrics), len(available_cases),
        figsize=(4.5 * len(available_cases), 3.6 * len(available_metrics)),
        squeeze=False,
    )
    for row, metric in enumerate(available_metrics):
        for col, case in enumerate(available_cases):
            result = by_key[(metric, case)]
            path = result["path"]
            slabs = path.shape[0] - 1
            indices = np.linspace(0, slabs, 9, dtype=int)
            colors = plt.cm.viridis(np.linspace(0, 1, indices.size))
            for index, color in zip(indices, colors):
                axes[row, col].plot(
                    result["grid"], path[index], color=color,
                    label=f"t={index / slabs:.3g}",
                )
            axes[row, col].set_yscale("log", base=10)
            axes[row, col].set_title(
                panel_title(metric, case) + ": 9 density slices (log10 scale)",
                fontsize=9,
            )
            axes[row, col].set_xlabel("x")
            if col == 0:
                axes[row, col].set_ylabel(r"$\rho_t(x)$")
            axes[row, col].grid(alpha=0.3, which="both")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(
        handles, labels, fontsize=7, ncol=9, loc="lower center",
        bbox_to_anchor=(0.5, -0.02), frameon=False,
    )
    fig.tight_layout()
    fig.savefig(args.figure_dir / "fig_newton_geodesic_profiles.pdf", bbox_inches="tight")
    fig.savefig(args.figure_dir / "fig_newton_geodesic_profiles.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(
        len(available_metrics), len(available_cases),
        figsize=(4.5 * len(available_cases), 3.6 * len(available_metrics)),
        squeeze=False,
    )
    colormap = plt.cm.RdBu_r.copy()
    colormap.set_bad("0.75")
    for row, metric in enumerate(available_metrics):
        for col, case in enumerate(available_cases):
            result = by_key[(metric, case)]
            masked, scale = midpoint_field(result)
            image = axes[row, col].imshow(
                masked, origin="lower", aspect="auto", extent=(0, 1, 0, 1),
                cmap=colormap, vmin=-scale, vmax=scale,
            )
            field = (
                r"$\kappa=m/(h\bar\nu)$" if metric == "DIFFUSIVE"
                else r"$v=m/(h\bar\nu)$"
            )
            axes[row, col].set_title(
                f"{panel_title(metric, case)}: {field} (grey = vacuum)",
                fontsize=9,
            )
            axes[row, col].set_xlabel("x")
            if col == 0:
                axes[row, col].set_ylabel("t")
            fig.colorbar(image, ax=axes[row, col], pad=0.02)
    fig.tight_layout()
    fig.savefig(args.figure_dir / "fig_newton_geodesic_fields.pdf", bbox_inches="tight")
    fig.savefig(args.figure_dir / "fig_newton_geodesic_fields.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(
        2, len(available_metrics),
        figsize=(5.5 * len(available_metrics), 7.2), squeeze=False,
    )
    for col, metric in enumerate(available_metrics):
        for case in available_cases:
            result = by_key[(metric, case)]
            values = np.asarray([row["value"] for row in result["trace"]])
            gradients = np.asarray([row["gradient_inf"] for row in result["trace"]])
            certified_error = np.maximum(
                (values - result["lower_bound"]) / result["upper_bound"], 1.0e-14
            )
            iterations = np.arange(values.size)
            line, = axes[0, col].semilogy(
                iterations, certified_error, label=CASE_LABEL[case]
            )
            # Final bracket of this case: below it the iterate and the optimum
            # are indistinguishable to the certificate.
            axes[0, col].axhline(
                certified_error[-1], color=line.get_color(), linestyle=":",
                linewidth=0.9,
            )
            axes[1, col].semilogy(iterations, gradients, label=CASE_LABEL[case])
        top, bottom = "abcdefgh"[col], "abcdefgh"[len(available_metrics) + col]
        axes[0, col].set_title(
            f"({top}) primal convergence, {METRIC_MATH[metric]}\n"
            "(dotted = attained certification bracket)",
            fontsize=9,
        )
        axes[1, col].set_title(
            f"({bottom}) projected gradient, {METRIC_MATH[metric]}", fontsize=9
        )
        axes[0, col].set_ylabel(r"certified $(J_k-D_{\rm LB})/J_{\rm UB}$")
        axes[1, col].set_ylabel(r"$\|g_k\|_\infty$")
        axes[1, col].set_xlabel("outer iteration")
        for row in range(2):
            axes[row, col].grid(True, which="both", alpha=0.3)
            axes[row, col].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(args.figure_dir / "fig_newton_convergence.pdf", bbox_inches="tight")
    fig.savefig(args.figure_dir / "fig_newton_convergence.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    proximal_results = [result for result in results if "proximal_baseline" in result]
    if proximal_results:
        fig, axes = plt.subplots(
            2, len(proximal_results), figsize=(6.0 * len(proximal_results), 7.0),
            squeeze=False,
        )
        for col, result in enumerate(proximal_results):
            baseline = result["proximal_baseline"]
            newton_time = np.asarray([row["elapsed"] for row in result["trace"]])
            newton_value = np.asarray([row["value"] for row in result["trace"]])
            newton_gap = np.maximum(
                (newton_value - result["lower_bound"]) / newton_value, 1.0e-8
            )
            proximal_time = np.asarray([row["elapsed"] for row in baseline["trace"]])
            proximal_gap = np.maximum(
                [row["certified_relative_gap"] for row in baseline["trace"]],
                1.0e-8,
            )
            axes[0, col].semilogy(newton_time, newton_gap, label="Newton--Krylov")
            axes[0, col].semilogy(
                proximal_time, proximal_gap, label="nonsmooth DR", linewidth=1.8
            )
            axes[0, col].set_title(panel_title(result["metric"], result["case"]), fontsize=10)
            axes[0, col].set_xlabel("wall time (s)")
            axes[0, col].set_ylabel(r"certified $(J-D_{\rm LB})/J$")
            axes[0, col].grid(True, which="both", alpha=0.3)
            axes[0, col].legend(fontsize=8)

            middle = result["path"].shape[0] // 2
            axes[1, col].semilogy(
                result["grid"], result["path"][middle], label="certified Newton path"
            )
            axes[1, col].semilogy(
                result["grid"], result["proximal_path"][middle],
                "--", label=f"DR after {baseline['iterations']:,} iterations",
            )
            axes[1, col].set_xlabel("x")
            axes[1, col].set_ylabel(r"$\rho_{1/2}(x)$")
            axes[1, col].grid(True, which="both", alpha=0.3)
            axes[1, col].legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(args.figure_dir / "fig_proximal_baseline.pdf", bbox_inches="tight")
        fig.savefig(
            args.figure_dir / "fig_proximal_baseline.png", dpi=160, bbox_inches="tight"
        )
        plt.close(fig)

    lines = [
        r"\begin{tabular}{@{}llrrrrrrrr@{}}",
        r"\toprule",
        r"metric & data & $D_{\rm LB}$ & $J_{\rm UB}$ & gap (\%) & outer & exact & products & primal (s) & dual (s)\\",
        r"\midrule",
    ]
    for metric in available_metrics:
        for case in available_cases:
            result = by_key[(metric, case)]
            metric_tex = r"$W_2$" if metric == "W2" else "diffusive"
            case_tex = r"cr\'eneau" if case == "creneau" else case
            lines.append(
                f"{metric_tex} & {case_tex} & {result['lower_bound']:.6e} & "
                f"{result['upper_bound']:.6e} & {100.0 * result['relative_gap']:.3f} & "
                f"{result['outer_iterations']} & {result['exact_steps']} & "
                f"{result['operator_products']} & {result['primal_seconds']:.2f} & "
                f"{result['dual_seconds']:.2f}\\\\"
            )
        if metric != available_metrics[-1]:
            lines.append(r"\addlinespace")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (args.output_dir / "benchmark_table.tex").write_text("\n".join(lines) + "\n")


def main() -> None:
    args = parse_args()
    torch.set_num_threads(args.threads)
    torch.set_default_dtype(DTYPE)
    results = []
    for metric in args.metrics:
        for case in args.cases:
            results.append(solve_case(metric, case, args))
    write_results(results, args)
    print(f"\nWrote benchmark data to {args.output_dir} and figures to {args.figure_dir}")


if __name__ == "__main__":
    main()
