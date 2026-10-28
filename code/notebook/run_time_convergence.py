#!/usr/bin/env python3
"""Time-refinement study for the diffusive metric at a fixed spatial grid.

The spatial grid is held at ``--M`` while the number of time slabs is doubled
through ``--N-list``.  Each solve produces a certified bracket
``[D_LB, J_UB]`` for the fully discrete value, so the refinement history is a
sequence of intervals rather than a sequence of point values.  Results are
appended to ``time_convergence.json`` after every solve, so a long sweep can be
inspected while it runs.
"""

from __future__ import annotations

import argparse
import json
import platform
import time
from pathlib import Path

import torch

import run_newton_benchmark_suite as suite


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--M", type=int, default=63)
    parser.add_argument(
        "--N-list", type=int, nargs="+",
        default=[8, 16, 32, 64, 128, 256, 512],
    )
    parser.add_argument("--metric", default="DIFFUSIVE", choices=suite.METRIC_ORDER)
    parser.add_argument(
        "--cases", nargs="+", choices=suite.CASE_ORDER, default=["peaked", "diffuse"]
    )
    parser.add_argument("--cushion", type=float, default=1.0e-2)
    parser.add_argument("--newton-maxit", type=int, default=200)
    parser.add_argument("--cg-maxit", type=int, default=400)
    # Tolerance on the MESH-NORMALIZED gradient (1/(h dx)) dJ/du, so that the
    # same number means the same accuracy on every time grid.
    parser.add_argument("--gtol-normalized", type=float, default=1.0e-6)
    parser.add_argument("--gamma-reference", type=int, default=64,
                        help="N at which the default softmin schedule was tuned")
    parser.add_argument("--dual-maxit", type=int, default=500)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--warm-start-dual", action="store_true",
                        help="seed the dual at N from the converged field at N/2")
    parser.add_argument(
        "--output-dir", type=Path, default=Path("results/time_convergence")
    )
    return parser.parse_args()


def solver_arguments(args: argparse.Namespace, slabs: int) -> argparse.Namespace:
    """A namespace shaped like the benchmark suite's, with the baseline off.

    The gradient tolerance needs no rescaling here: ``geodesic_newton_cg``
    applies it to the mesh-normalized gradient.  The softmin schedule still
    does, and is multiplied by ``N`` relative to the grid at which it was
    tuned, because the dual bracket behaves like ``N/gamma``.
    """
    scale = slabs / args.gamma_reference
    return argparse.Namespace(
        M=args.M,
        N=slabs,
        cushion=args.cushion,
        newton_maxit=args.newton_maxit,
        cg_maxit=args.cg_maxit,
        gtol_normalized=args.gtol_normalized,
        gamma_schedule=tuple(10.0 ** e * scale for e in range(3, 13)),
        dual_maxit=args.dual_maxit,
        proximal_maxit=0,
        proximal_checkpoint=100,
        threads=args.threads,
        cases=list(args.cases),
        metrics=[args.metric],
        output_dir=args.output_dir,
        figure_dir=args.output_dir,
    )


def main() -> None:
    args = parse_args()
    torch.set_num_threads(args.threads)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "time_convergence.json"

    metadata = {
        "machine": platform.platform(),
        "torch": torch.__version__,
        "threads": args.threads,
        "parameters": vars(args) | {"output_dir": str(args.output_dir)},
        "results": [],
    }

    for case in args.cases:
        previous_field, previous_slabs = None, None
        for slabs in sorted(args.N_list):
            print(
                f"\n=== {args.metric} / {case}: M={args.M}, N={slabs} ===",
                flush=True,
            )
            started = time.perf_counter()
            solver = solver_arguments(args, slabs)
            if args.warm_start_dual and previous_slabs == slabs // 2:
                # The dual field is O(1) in N and lives at slab centres, so it
                # transfers by linear interpolation in time.  Piecewise
                # constant transfer must be avoided: it leaves every second
                # slab difference zero, and the dual functional is built from
                # exactly those differences.
                solver.initial_psi = torch.nn.functional.interpolate(
                    previous_field.T.unsqueeze(0),
                    size=slabs, mode="linear", align_corners=False,
                )[0].T.contiguous()
            record = suite.solve_case(args.metric, case, solver)
            previous_field, previous_slabs = record["dual_field"], slabs
            metadata["results"].append(
                {
                    "gtol_normalized": solver.gtol_normalized,
                    "gamma_max": solver.gamma_schedule[-1],
                    "capped": record["outer_iterations"] >= args.newton_maxit,
                    "warm_start_used": record["warm_start_used"],
                    "newton_decrement": record["newton_decrement"],
                    "decrement_cg_iterations": record["decrement_cg_iterations"],
                    "decrement_cg_converged": record["decrement_cg_converged"],
                    "decrement_seconds": record["decrement_seconds"],
                    "gradient_normalized":
                        record["gradient_inf"] * slabs * args.M,
                    "metric": args.metric,
                    "case": case,
                    "M": args.M,
                    "N": slabs,
                    "h": 1.0 / slabs,
                    "lower_bound": record["lower_bound"],
                    "upper_bound": record["upper_bound"],
                    "relative_gap": record["relative_gap"],
                    "gradient_inf": record["gradient_inf"],
                    "outer_iterations": record["outer_iterations"],
                    "exact_steps": record["exact_steps"],
                    "operator_products": record["operator_products"],
                    "primal_seconds": record["primal_seconds"],
                    "dual_seconds": record["dual_seconds"],
                    "interior_minimum": float(record["path"][1:-1].min()),
                    "wall_seconds": time.perf_counter() - started,
                }
            )
            target.write_text(json.dumps(metadata, indent=2) + "\n")
            row = metadata["results"][-1]
            print(
                f"  N={slabs:4d}  D_LB={row['lower_bound']:.10e}  "
                f"J_UB={row['upper_bound']:.10e}  gap={row['relative_gap']:.3e}  "
                f"({row['wall_seconds']:.1f} s)",
                flush=True,
            )

    print(f"\nwrote {target}")


if __name__ == "__main__":
    main()
