#!/usr/bin/env python3
"""Figures of the DLSS densities computed by Clarabel, for the note v2/jko_ipm_note/jko_clarabel.tex.

Reads results/jko_flows_M128.npz (the four flows of section 7, M = 128) and results/jko_contrast_inputs.npz
(the flow p = 16 from data (59) with eps = 1e-5 ... 1e-8).  Writes three PDF files into the note's figs/:
  dlss_profiles.pdf          the density at all 49 times, one panel per flow (as Figure 7 of V2);
  dlss_minimum.pdf           min_x nu(t) / min_x nu(0) along the four flows;
  dlss_minimum_contrast.pdf  the same ratio for the flow p = 16 and eps = 1e-3 ... 1e-8;
  dlss_vacuum_survey.pdf     depth and time of the dip for data delta + sin^(2q) (results/jko_vacuum_survey.json);
  dlss_inner_problem.pdf     c_q(L) and the profiles at the dip in inner variables (results/jko_inner_problem.*);
  dlss_eps_merge.pdf         min_x nu(t) for the floors eps = 1e-3 ... 1e-8 (results/jko_dip_study.json).
Run:  python3 jko_figures.py      (numpy and matplotlib only)
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import json

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "jko_ipm_note_figs")
os.makedirs(OUT, exist_ok=True)

# palette (dataviz reference instance, light mode; validated: categorical 4 slots, ordinal 5 steps)
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]          # p = 16, 8, 4, 2
RAMP = ["#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#0d366b"]  # ordinal, light -> dark

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
    "mathtext.fontset": "cm", "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.minor.width": 0.4, "ytick.minor.width": 0.4,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
LW = 1.1
FLOWS = [16, 8, 4, 2]


def sci(v: float) -> str:
    """10^k for an exact power of ten, else a.b x 10^k, as mathtext."""
    k = int(np.floor(np.log10(v) + 1e-12))
    a = v / 10 ** k
    return r"$10^{%d}$" % k if abs(a - 1) < 0.05 else r"$%.1f\cdot10^{%d}$" % (a, k)


def nearest(t: np.ndarray, target: float) -> int:
    return int(np.argmin(np.abs(np.log(t[1:]) - np.log(target)))) + 1


def closed(nu: np.ndarray):
    M = nu.shape[0]
    return np.arange(M + 1) / M, np.append(nu, nu[0])


def profiles(F, t):
    """All 49 times of each flow, as in Figure 7 of V2: one-hue ramp, light (early) to dark (late)."""
    from matplotlib.colors import LinearSegmentedColormap, LogNorm
    from matplotlib.cm import ScalarMappable
    cmap = LinearSegmentedColormap.from_list("blue_ramp", RAMP)
    norm = LogNorm(vmin=t[1], vmax=t[-1])
    fig, axes = plt.subplots(2, 2, figsize=(6.2, 4.4), sharex=True, sharey=True)
    for ax, p in zip(axes.flat, FLOWS):
        nus = F["m%d_nus" % p]
        for k in range(nus.shape[0]):
            x, y = closed(nus[k])
            c = cmap(0.0) if k == 0 else cmap(norm(t[k]))
            ax.plot(x, y, color=c, lw=0.55, solid_capstyle="round", zorder=2 + k / 100)
        ax.axhline(nus[0].min(), color=INK2, lw=0.7, ls=(0, (4, 3)), zorder=5)
        ax.set_yscale("log")
        ax.set_ylim(1e-3, 20)
        ax.set_xlim(0, 1)
        ax.set_title(r"$p=%d$" % p, color=INK, loc="left", pad=3)
    for ax in axes[1]:
        ax.set_xlabel(r"$x$")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"density $\nu(t,x)$")
    fig.tight_layout(rect=(0, 0, 0.9, 1), h_pad=0.8, w_pad=0.8)
    cax = fig.add_axes([0.915, 0.14, 0.018, 0.78])
    cb = fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), cax=cax)
    cb.set_label(r"time $t$ (the datum $t=0$: lightest)", color=INK)
    cb.outline.set_linewidth(0.4)
    cb.ax.tick_params(labelsize=7.5, colors=INK2)
    fig.savefig(os.path.join(OUT, "dlss_profiles.pdf"))
    plt.close(fig)
    return [float(s) for s in t]


def ratio_curves(ax, curves, t, legend_only):
    """curves: list of (label, color, nus); plots min_x nu(t_k) / min_x nu(0) for k >= 1 against t_k."""
    ax.axhline(1.0, color=INK2, lw=0.7, ls=(0, (4, 3)))
    ax.text(1.08e-6, 1.06, "initial minimum", color=INK2, fontsize=7.5, va="bottom")
    for lab, c, nus in curves:
        mn = nus.min(axis=1)
        r = mn[1:] / mn[0]
        ax.plot(t[1:], r, color=c, lw=LW, solid_capstyle="round", label=lab)
        i = int(np.argmin(r))
        ax.plot(t[1 + i], r[i], "o", ms=3.6, color=c, mec="white", mew=0.6, zorder=3)
        if not legend_only:
            ax.annotate(lab, (t[-1], r[-1]), xytext=(4, 0), textcoords="offset points", ha="left",
                        va="center", fontsize=7.5, color=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel(r"time $t$")
    ax.set_ylabel(r"$\min_x\nu(t,x)\,/\,\min_x\nu_0(x)$")


def minimum(F, t):
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    curves = [(r"$p=%d$" % p, c, F["m%d_nus" % p]) for p, c in zip(FLOWS, CAT)]
    ratio_curves(ax, curves, t, legend_only=False)
    ax.set_xlim(1e-6, 1e-2)
    ax.set_ylim(0.2, 600)
    fig.savefig(os.path.join(OUT, "dlss_minimum.pdf"))
    plt.close(fig)


def minimum_contrast(F, C, t):
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    curves = [(r"$\varepsilon=10^{-3}$", RAMP[0], F["m16_nus"])]
    for c, e in zip(RAMP[1:], ("1e-05", "1e-06", "1e-07", "1e-08")):
        curves.append((r"$\varepsilon=10^{%d}$" % int(e.split("e")[1]), c, C["eps%s_nus" % e]))
    ratio_curves(ax, curves, t, legend_only=True)
    ax.set_xlim(1e-6, 2e-4)
    ax.set_ylim(0.03, 3)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), handlelength=1.6, labelcolor=INK,
              title=r"data (59), $p=16$", title_fontsize=7.5)
    fig.savefig(os.path.join(OUT, "dlss_minimum_contrast.pdf"))
    plt.close(fig)


RAMP4 = ["#86b6ef", "#3987e5", "#1c5cab", "#0d366b"]   # ordinal, validated
RAMP3 = ["#86b6ef", "#2a78d6", "#0d366b"]              # ordinal, validated


def vacuum_survey():
    """Depth and time of the dip against delta, data delta + sin^(2q)(pi (x - 1/2)), finest time grid, M = 128."""
    path = os.path.join(RES, "jko_vacuum_survey.json")
    if not os.path.exists(path):
        return
    rows = [r for r in json.load(open(path))["rows"] if r["kind"] == "iso" and r["level"] == "L3" and r["M"] == 128]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.7))
    for c, q in zip(RAMP4, (1, 2, 4, 8)):
        rr = sorted([r for r in rows if r["a"] == q], key=lambda r: -r["b"])
        d = np.array([r["b"] for r in rr]); c_ = np.array([r["ratio"] for r in rr]); ti = np.array([r["t_inf"] for r in rr])
        lab = r"$2q=%d$" % (2 * q)
        a1.plot(d, c_, "-o", color=c, lw=LW, ms=3.6, mec="white", mew=0.6)
        a1.annotate(lab, (d[-1], c_[-1]), xytext=(5, 0), textcoords="offset points", va="center", fontsize=7.5,
                    color=INK)
        if q > 1:
            a2.plot(d, ti, "-o", color=c, lw=LW, ms=3.6, mec="white", mew=0.6)
            ref = ti[0] * (d / d[0]) ** (2.0 / q)
            a2.plot(d, ref, color=INK2, lw=0.6, ls=(0, (3, 2)))
            a2.annotate(lab, (d[-1], ti[-1]), xytext=(5, 0), textcoords="offset points", va="center",
                        fontsize=7.5, color=INK)
    for ax in (a1, a2):
        ax.set_xscale("log")
        ax.set_xlabel(r"$\delta$")
        ax.invert_xaxis()
    a1.set_ylim(0, 1.08)
    a1.set_ylabel(r"$\inf_t\min_x\nu\,/\,\min_x\nu_0$")
    a2.set_yscale("log")
    a2.set_ylabel(r"time of the dip")
    for ax in (a1, a2):
        ax.set_xlim(2e-2, 2e-7)
    fig.tight_layout(w_pad=2.5)
    fig.savefig(os.path.join(OUT, "dlss_vacuum_survey.pdf"))
    plt.close(fig)


def reliable(r) -> bool:
    """A run of the inner problem is kept if every step is certified and the computed density agrees pointwise at its
    minimum with the Gibbs density of the multiplier (log difference below 1e-3 at the dip, when it was measured)."""
    return r["uncertified"] == 0 and r.get("logdiff_at_min_dip", 0.0) < 1e-3


def main_run(r) -> bool:
    return r["den"] == 94 and r["T_lo"] == 1e-6 and (r["M"] == max(128, 32 * r["L"]) or (r["L"] == 16 and r["M"] == 256))


def inner_problem():
    """c_q(L) against L; the best c_q against the order 2q; the profiles at the dip in inner variables (q = 4)."""
    path = os.path.join(RES, "jko_inner_problem.json")
    if not os.path.exists(path):
        return
    rows = [r for r in json.load(open(path))["rows"] if main_run(r)]
    A = np.load(os.path.join(RES, "jko_inner_problem.npz"))
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(6.4, 2.45), gridspec_kw={"width_ratios": [1.15, 1, 1]})
    best = []
    for c, q in zip(RAMP, (2, 3, 4, 5, 6)):
        rr = sorted([r for r in rows if r["q"] == q and reliable(r)], key=lambda r: r["L"])
        Ls, cs = [r["L"] for r in rr], [r["c"] for r in rr]
        a1.plot(Ls, cs, "-o", color=c, lw=LW, ms=3.4, mec="white", mew=0.6)
        a1.annotate(r"$%d$" % (2 * q), (Ls[-1], cs[-1]), xytext=(4, 0), textcoords="offset points", va="center",
                    fontsize=7.5, color=INK)
        best.append((2 * q, cs[-1], q <= 5))
    r8 = [r for r in rows if r["q"] == 8 and reliable(r)]
    if r8:
        best.append((16, max(r8, key=lambda r: r["L"])["c"], False))
    a1.set_xscale("log", base=2)
    a1.set_xticks([4, 8, 16]); a1.set_xticklabels(["4", "8", "16"])
    a1.set_xlim(3.6, 22)
    a1.set_ylim(0, 0.9)
    a1.set_xlabel(r"inner length $L$")
    a1.set_ylabel(r"$c_q(L)$, labels: order $2q$")
    o = np.array([b[0] for b in best]); v = np.array([b[1] for b in best]); conv = np.array([b[2] for b in best])
    a2.plot(o, v, color=RAMP[2], lw=LW)
    a2.plot(o[conv], v[conv], "o", color=RAMP[2], ms=4, mec="white", mew=0.6)
    a2.plot(o[~conv], v[~conv], "o", color="white", ms=4, mec=RAMP[2], mew=1.0)
    a2.set_yscale("log")
    a2.set_xticks(o)
    a2.set_xlabel(r"order $2q$ of the minimum")
    a2.set_ylabel(r"$c_q$ (largest reliable $L$)")
    for c, L in zip(RAMP3, (4, 8, 16)):
        key = "q4_L%d_M%d_r94_t1e-06" % (L, 128 if L == 4 else 256)
        if key + "_Y" not in A:
            continue
        Y, N = A[key + "_Y"], A[key + "_prof"]
        k = np.argsort(Y)
        a3.plot(Y[k], N[k], color=c, lw=LW, label=r"$L=%d$" % L)
    Yr = np.linspace(-2, 2, 400)
    a3.plot(Yr, 1 + (np.pi * Yr) ** 8, color=INK2, lw=0.6, ls=(0, (3, 2)), label=r"$T=0$")
    a3.set_yscale("log"); a3.set_xlim(-1.5, 1.5); a3.set_ylim(0.1, 1e3)
    a3.set_xlabel(r"$Y=(x-\frac{1}{2})L$")
    a3.set_ylabel(r"$N$ at the dip, $2q=8$")
    a3.legend(loc="lower left", handlelength=1.4, labelcolor=INK, fontsize=7)
    fig.tight_layout(w_pad=0.9)
    fig.savefig(os.path.join(OUT, "dlss_inner_problem.pdf"))
    plt.close(fig)


def eps_merge():
    """min_x nu(t) against t for the flow p = 16 of data (59) with the floors eps, finest grid of jko_dip_study."""
    path = os.path.join(RES, "jko_dip_study.json")
    if not os.path.exists(path):
        return
    rows = {r["eps"]: r for r in json.load(open(path))["rows"] if r["grid"] == "early4"}
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    for c, e in zip(RAMP, (1e-3, 1e-4, 1e-5, 1e-6, 1e-8)):
        r = rows[e]
        t = np.array(r["t"][1:]); mn = np.array(r["ratio"][1:]) * r["min0"]
        ax.plot(t, mn, color=c, lw=LW, solid_capstyle="round")
        ax.annotate(r"$\varepsilon=10^{%d}$" % round(np.log10(e)), (t[0], mn[0]), xytext=(3, 4),
                    textcoords="offset points", fontsize=7.5, color=INK, va="bottom")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(1e-10, 2e-4); ax.set_ylim(1e-9, 0.3)
    ax.set_xlabel(r"time $t$")
    ax.set_ylabel(r"$\min_x\nu(t,x)$")
    fig.savefig(os.path.join(OUT, "dlss_eps_merge.pdf"))
    plt.close(fig)


def main():
    os.makedirs(OUT, exist_ok=True)
    F = np.load(os.path.join(RES, "jko_flows_M128.npz"))
    C = np.load(os.path.join(RES, "jko_contrast_inputs.npz"))
    t = F["t"]
    assert np.allclose(t, C["t"])
    times = profiles(F, t)
    minimum(F, t)
    minimum_contrast(F, C, t)
    vacuum_survey()
    inner_problem()
    eps_merge()
    print("profile times: %d, from %.3g to %.3g" % (len(times), times[1], times[-1]))
    print("wrote", ", ".join(sorted(os.listdir(OUT))))


if __name__ == "__main__":
    main()
