#!/usr/bin/env python3
"""Turn a time-refinement sweep into the table and figure of the companion paper.

The observed order is estimated from successive increments
``J_UB(2N) - J_UB(N)``, which needs no reference value and therefore does not
force the finest grids to zero error.  Each increment is compared with the
certified bracket at the same refinement: once the bracket is wider than the
increment, the two-sided certificate can no longer resolve the difference
between consecutive time grids, and the order estimate rests on the primal
bound alone.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

CASE_LABEL = {"peaked": "peaked", "diffuse": "diffuse"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input", type=Path,
        default=Path("results/time_convergence_v2/time_convergence.json"),
    )
    parser.add_argument(
        "--compare", type=Path, default=None,
        help="a second sweep of the same grids, solved with different solver "
             "settings; the difference in J_UB measures the reproducibility "
             "floor of the increments",
    )
    parser.add_argument("--figure-dir", type=Path, default=Path("doc"))
    parser.add_argument(
        "--table", type=Path,
        default=Path("results/time_convergence_v2/time_table.tex"),
    )
    return parser.parse_args()


def analyse(rows: list[dict], reference: dict | None = None) -> list[dict]:
    """Attach increment, bracket width, and increment-based order to each row."""
    out = []
    for index, row in enumerate(rows):
        width = row["upper_bound"] - row["lower_bound"]
        increment = (
            rows[index]["upper_bound"] - rows[index - 1]["upper_bound"]
            if index else None
        )
        order = None
        if index >= 2:
            previous = rows[index - 1]["upper_bound"] - rows[index - 2]["upper_bound"]
            if previous != 0.0 and increment not in (None, 0.0):
                ratio = previous / increment
                if ratio > 0:
                    order = math.log2(ratio)
        # The bracket bounds the suboptimality of a single grid, but an
        # increment is a difference of two of them and the suboptimality
        # largely cancels.  The honest floor is how much J_UB itself moves when
        # the same problem is solved with different solver settings.
        floor = (
            abs(row["upper_bound"] - reference[row["N"]])
            if reference is not None and row["N"] in reference
            else float("nan")
        )
        out.append(
            {
                **row,
                "width": width,
                "relative_gap_percent": 100.0 * width / row["upper_bound"],
                "floor": floor,
                "increment": increment,
                "order": order,
                "resolved": (
                    increment is not None
                    and not (abs(increment) <= floor)
                ),
            }
        )
    return out


def main() -> None:
    args = parse_args()
    data = json.loads(args.input.read_text())
    other = json.loads(args.compare.read_text()) if args.compare else None
    cases = []
    for case in ("peaked", "diffuse"):
        rows = sorted(
            [r for r in data["results"] if r["case"] == case], key=lambda r: r["N"]
        )
        reference = (
            {r["N"]: r["upper_bound"] for r in other["results"] if r["case"] == case}
            if other else None
        )
        if rows:
            cases.append((case, analyse(rows, reference)))

    lines = [
        r"\begin{tabular}{@{}rrrrrrrr@{}}", r"\toprule",
        r"$N$ & $D_{\rm LB}$ & $J_{\rm UB}$ & bracket & gap (\%)"
        r" & $\|\hat g\|_\infty$ & increment & order\\",
        r"\midrule",
    ]
    for index, (case, rows) in enumerate(cases):
        if index:
            lines.append(r"\addlinespace")
        lines.append(
            rf"\multicolumn{{8}}{{@{{}}l}}{{\emph{{{CASE_LABEL[case]}}}}}\\"
        )
        for row in rows:
            increment = "---" if row["increment"] is None else f"{row['increment']:+.3e}"
            order = "---" if row["order"] is None else f"{row['order']:.2f}"
            attained = row.get("gradient_normalized", float("nan"))
            stop = f"{attained:.1e}" + (r"$^{\ast}$" if row.get("capped") else "")
            lines.append(
                rf"{row['N']} & {row['lower_bound']:.9e} & {row['upper_bound']:.9e} "
                rf"& {row['width']:.2e} & {row['relative_gap_percent']:.5f} "
                rf"& {stop} & {increment} & {order}\\"
            )
    lines += [r"\bottomrule", r"\end{tabular}"]
    args.table.parent.mkdir(parents=True, exist_ok=True)
    args.table.write_text("\n".join(lines) + "\n")
    print(f"wrote {args.table}")

    fig, axes = plt.subplots(
        1, len(cases), figsize=(5.4 * len(cases), 4.2), squeeze=False
    )
    for column, (case, rows) in enumerate(cases):
        axis = axes[0, column]
        pairs = [r for r in rows if r["increment"] is not None]
        steps = np.array([1.0 / r["N"] for r in pairs])
        increments = np.array([abs(r["increment"]) for r in pairs])
        widths = np.array([r["width"] for r in pairs])
        axis.loglog(steps, increments, "o-", color="C0",
                    label=r"$|J_{\rm UB}(h)-J_{\rm UB}(2h)|$")
        axis.loglog(steps, widths, "^:", color="0.55", linewidth=1.0,
                    label=r"certified bracket $w(N)$")
        # Anchor the guide on the finest increment, which lies in the
        # asymptotic range; the coarsest grids need not be there yet.
        axis.loglog(steps, increments[-1] * (steps / steps[-1]) ** 2, ":",
                    color="0.35", linewidth=1.2, label=r"slope $2$")
        axis.set_xlabel(r"time step $h=1/N$")
        if column == 0:
            axis.set_ylabel("increment between consecutive time grids")
        axis.set_title(f"diffusive {CASE_LABEL[case]}", fontsize=10)
        axis.grid(True, which="both", alpha=0.3)
        axis.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    args.figure_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.figure_dir / "fig_time_convergence.pdf", bbox_inches="tight")
    fig.savefig(args.figure_dir / "fig_time_convergence.png", dpi=160,
                bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {args.figure_dir}/fig_time_convergence.pdf")

    for case, rows in cases:
        print(f"\n=== {case} ===")
        for row in rows:
            increment = "  ---     " if row["increment"] is None else f"{row['increment']:+.3e}"
            order = " --- " if row["order"] is None else f"{row['order']:5.2f}"
            flag = "" if row["increment"] is None or row["resolved"] else "  <- below floor"
            print(f"  N={row['N']:4d}  J_UB={row['upper_bound']:.12e}  "
                  f"inc={increment}  width={row['width']:.2e}  order={order}{flag}")


if __name__ == "__main__":
    main()
