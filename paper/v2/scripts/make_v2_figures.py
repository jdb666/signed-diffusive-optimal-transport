#!/usr/bin/env python3
"""Field figures of the v2 manuscript, in the sign convention of the paper.

The solver code imposes L m = nu^{j+1} - nu^j with L = -d_xx (diffusive) and
L = d_x (W2), whereas the paper uses L = d_xx and L = -d_x.  Values are
unchanged, the momentum changes sign.  This script reads the stored runs and
plots kappa = -m_code/(h omega), the field of the paper.

Usage (from ~/BBD/antidiffusive-optimal-transport/PUBLIC):
  python3 <this> results/geodesic_notebook results/jko_notebook <outdir>
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CASES = ["peaked", "creneau", "diffuse"]
METRICS = [("w2", "$W_2$"), ("diffusive", "diffusive")]


def load(directory, metric, case):
    data = np.load(os.path.join(directory, "%s_%s.npz" % (metric, case)))
    path, momentum, grid = data["path"], data["momentum"], data["grid"]
    slabs = path.shape[0] - 1
    weight = 0.5 * (path[:-1] + path[1:])
    field = -momentum / ((1.0 / slabs) * weight)      # sign of the paper
    return path, field, grid, slabs


def field_figure(directory):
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


def profile_figure(directory):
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
        ax.legend(frameon=False, fontsize=8)
        if col == 0:
            ax.set_ylabel(r"$\kappa$")
    fig.tight_layout()
    return fig


def flow_figure(directory, steps=48):
    r = np.load(os.path.join(directory, "jko_m16.npz"))
    kappa = -r["kappa"]                                # sign of the paper
    fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.0))
    axis = np.maximum(r["t"], r["t"][1] * 0.5)
    image = ax[0].pcolormesh(r["grid"], axis, r["nus"], cmap="magma", shading="nearest")
    ax[0].set_yscale("log"); plt.colorbar(image, ax=ax[0], pad=0.02)
    ax[0].set_xlabel("$x$"); ax[0].set_ylabel("$t$"); ax[0].set_title(r"$\nu(t,x)$", fontsize=10)
    for j in (0, steps // 8, steps // 3, 2 * steps // 3, steps):
        ax[1].plot(r["grid"], r["nus"][j], lw=1.1, label="$t=%.2g$" % r["t"][j])
    ax[1].set_xlabel("$x$"); ax[1].set_xlim(0, 1); ax[1].legend(frameon=False, fontsize=8)
    ax[1].grid(alpha=0.3); ax[1].set_title("density profiles", fontsize=10)
    saturation = np.percentile(np.abs(kappa), 98)
    image = ax[2].pcolormesh(r["grid"], axis[1:], kappa, cmap="RdBu_r",
                             shading="nearest", vmin=-saturation, vmax=saturation)
    ax[2].set_yscale("log"); plt.colorbar(image, ax=ax[2], pad=0.02)
    ax[2].set_xlabel("$x$"); ax[2].set_ylabel("$t$")
    ax[2].set_title(r"signed diffusivity $\kappa$", fontsize=10)
    fig.tight_layout()
    minima = r["nus"].min(axis=1)
    deepest = int(minima.argmin())
    field = kappa[deepest - 1]
    print("m=16, deepest minimum %.3e at t=%.2e: kappa > 0 on %.0f %% of the circle, "
          "range [%.1f, %.1f]" % (minima[deepest], r["t"][deepest],
                                  100 * (field > 0).mean(), field.min(), field.max()))
    return fig


def main():
    geodesics, flows, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    for name, fig in (("figV2_field.pdf", field_figure(geodesics)),
                      ("figV2_profiles.pdf", profile_figure(geodesics)),
                      ("figV2_jkoflow.png", flow_figure(flows))):
        fig.savefig(os.path.join(out, name), bbox_inches="tight", dpi=130)
        plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    main()
