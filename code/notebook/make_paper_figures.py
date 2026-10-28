#!/usr/bin/env python3
"""The six-case figures of the paper: densities and eliminated fields.

Reads the .npz files written by run_newton_benchmark_suite.py for the three
endpoint families and the two metrics, and writes two figures:
  figGEO_density.pdf   log-density of every path
  figGEO_field.pdf     the field m/(h*omega): a velocity for W2, a diffusivity
                       for the diffusive metric, with its zero level drawn
"""
import argparse
import os
import numpy as np
import matplotlib.pyplot as plt

CASES = ["peaked", "creneau", "diffuse"]
METRICS = [("w2", "$W_2$"), ("diffusive", "diffusive")]


def load(directory, metric, case):
    data = np.load(os.path.join(directory, "%s_%s.npz" % (metric, case)))
    path, momentum, grid = data["path"], data["momentum"], data["grid"]
    slabs = path.shape[0] - 1
    weight = 0.5 * (path[:-1] + path[1:])
    field = momentum / ((1.0 / slabs) * weight)
    return path, field, grid, slabs


def density_figure(directory: str):
    """Figure 1: the log-density of the six paths."""
    fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=True, sharey=True)
    for row, (metric, label) in enumerate(METRICS):
        for col, case in enumerate(CASES):
            path, _, grid, slabs = load(directory, metric, case)
            ax = axes[row][col]
            image = ax.pcolormesh(grid, np.linspace(0, 1, slabs + 1),
                                  np.log10(np.maximum(path, 1e-6)), shading="auto",
                                  cmap="viridis")
            ax.set_title("%s, %s" % (label, case), fontsize=9)
            if col == 0:
                ax.set_ylabel("$t$")
            if row == 1:
                ax.set_xlabel("$x$")
            plt.colorbar(image, ax=ax, pad=0.02)
    fig.tight_layout()
    return fig


def field_figure(directory: str):
    """Figure 2: the field m/(h omega), with its zero level."""
    fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=True, sharey=True)
    for row, (metric, label) in enumerate(METRICS):
        for col, case in enumerate(CASES):
            path, field, grid, slabs = load(directory, metric, case)
            times = (np.arange(slabs) + 0.5) / slabs
            ax = axes[row][col]
            saturation = np.percentile(np.abs(field), 98)
            image = ax.pcolormesh(grid, times, field, shading="auto", cmap="RdBu_r",
                                  vmin=-saturation, vmax=saturation)
            ax.contour(grid, times, field, levels=[0.0], colors="k", linewidths=0.6)
            ax.set_title("%s, %s" % (label, case), fontsize=9)
            if col == 0:
                ax.set_ylabel("$t$")
            if row == 1:
                ax.set_xlabel("$x$")
            plt.colorbar(image, ax=ax, pad=0.02)
    fig.tight_layout()
    return fig


def profile_figure(directory: str):
    """Figure 3: three sections of the diffusive fields."""
    fig, axes = plt.subplots(1, 3, figsize=(11, 2.9), sharey=False)
    for col, case in enumerate(CASES):
        path, field, grid, slabs = load(directory, "diffusive", case)
        ax = axes[col]
        for t, colour in zip([0.13, 0.51, 0.88], ["#1b7837", "#762a83", "#b35806"]):
            j = min(slabs - 1, max(0, int(round(t * slabs - 0.5))))
            ax.plot(grid, field[j], color=colour, label="$t=%.2f$" % ((j + 0.5) / slabs))
        ax.axhline(0, color="k", lw=0.6)
        ax.set_title("diffusive, %s" % case, fontsize=9)
        ax.set_xlabel("$x$"); ax.set_xlim(0, 1)
        if col == 0:
            ax.set_ylabel(r"$\kappa$"); ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    return fig


def main() -> None:
    import matplotlib
    matplotlib.use("Agg")
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", help="directory holding the six .npz files")
    parser.add_argument("--prefix", default="")
    args = parser.parse_args()

    for name, maker in (("figGEO_density.pdf", density_figure),
                        ("figGEO_field.pdf", field_figure),
                        ("figGEO_profiles.pdf", profile_figure)):
        figure = maker(args.directory)
        figure.savefig(args.prefix + name, bbox_inches="tight")
        plt.close(figure)
    print("wrote figGEO_density.pdf, figGEO_field.pdf and figGEO_profiles.pdf")


if __name__ == "__main__":
    main()
