#!/usr/bin/env python3
"""Certified DLSS/JKO flows for the Matthes data, one run per exponent.

Softmax parametrization, one warm-started L-BFGS solve per step, closed-form
smooth dual for the per-step certificate.  Writes one .npz per exponent and two
figures: the density profiles of every run, and the pointwise minimum of each.
"""
import argparse, math, time
import numpy as np
import torch
import matplotlib.pyplot as plt

torch.set_num_threads(4)
DTYPE, CDTYPE = torch.float64, torch.complex128


def build(points):
    dx = 1.0 / points
    grid = torch.arange(points, dtype=DTYPE) * dx
    freq = (2 * math.pi * torch.fft.rfftfreq(points, d=dx)).to(DTYPE)
    symbol = torch.zeros(freq.shape[0], dtype=CDTYPE)
    symbol[1:] = (1.0 / freq[1:] ** 2).to(CDTYPE)          # C = (-d_xx)^{-1}: d_xx has symbol -freq^2
    def C(f):
        return torch.fft.irfft(symbol * torch.fft.rfft(f), n=points)
    return dx, grid, C


def initial_datum(exponent, points, eps=1e-3):
    dx = 1.0 / points
    grid = torch.arange(points, dtype=DTYPE) * dx
    nu0 = (eps ** 0.5 + ((1 + torch.cos(2 * math.pi * grid)) / 2) ** exponent) ** 2
    return nu0 / (nu0.sum() * dx)


def flow(exponent, points, edges, eps=1e-3, rounds=2, maxit=600, certify=True):
    """The JKO flow on a prescribed time grid, one certificate per step."""
    dx, grid, C = build(points)
    nu0 = initial_datum(exponent, points, eps)

    def entropy(nu):
        return (nu * torch.log(nu.clamp(min=1e-300))).sum() * dx

    def momentum(nu, nuk):
        raw = C(nu - nuk)
        inv = 1.0 / nu.clamp(min=1e-14)
        return raw - (raw * inv).sum() / inv.sum(), inv

    def primal(nu, nuk, h):
        m, inv = momentum(nu, nuk)
        return (0.5 / h) * ((m * m * inv).sum() * dx) + entropy(nu)

    def dual(psi_raw, nuk, h):
        psi = psi_raw - psi_raw.mean()
        phi = C(psi)
        s = phi + 0.5 * h * psi * psi
        return (phi * nuk).sum() * dx - (torch.logsumexp(s, 0) + math.log(dx))

    edges = np.asarray(edges, dtype=float)
    nuk, u = nu0.clone(), torch.log(nu0.clamp(min=1e-12))
    out = {"t": edges, "nus": [nu0.numpy().copy()], "E": [float(entropy(nu0))],
           "gaps": [], "kappa": [], "seconds": []}
    for h in np.diff(edges):
        start = time.time()
        u = u.detach().clone().requires_grad_(True)
        for _ in range(rounds):
            opt = torch.optim.LBFGS([u], max_iter=maxit, tolerance_grad=1e-16,
                                    tolerance_change=1e-20, line_search_fn="strong_wolfe",
                                    history_size=60)
            def closure():
                opt.zero_grad()
                value = primal(torch.softmax(u, 0) / dx, nuk, float(h))
                value.backward()
                return value
            opt.step(closure)
        out["seconds"].append(time.time() - start)
        nu = torch.softmax(u.detach(), 0) / dx
        value = float(primal(nu, nuk, float(h)))
        m, inv = momentum(nu, nuk)
        if certify:
            psi = (-(m * inv) / float(h)).detach().requires_grad_(True)
            optd = torch.optim.LBFGS([psi], max_iter=maxit, tolerance_grad=1e-16,
                                     tolerance_change=1e-20, line_search_fn="strong_wolfe",
                                     history_size=60)
            def dual_closure():
                optd.zero_grad()
                value_d = -dual(psi, nuk, float(h))
                value_d.backward()
                return value_d
            optd.step(dual_closure)
            bound = float(dual(psi.detach(), nuk, float(h)))
            out["gaps"].append((value - bound) / max(abs(value), 1e-30))
        out["E"].append(float(entropy(nu)))
        out["kappa"].append((m * inv / float(h)).numpy())
        out["nus"].append(nu.numpy().copy())
        nuk = nu
    return grid.numpy(), out


def log_edges(steps, t0, tend):
    return np.concatenate(([0.0], np.geomspace(t0, tend, steps)))


def run(exponent, points, steps, t0, tend, eps=1e-3, rounds=2, maxit=600):
    return flow(exponent, points, log_edges(steps, t0, tend), eps=eps,
                rounds=rounds, maxit=maxit)


def profiles_figure(runs, exponents):
    """Density profiles of every run, log scale, graded by time."""
    columns = 2
    rows = int(np.ceil(len(exponents) / columns))
    fig, axes = plt.subplots(rows, columns, figsize=(5.4 * columns, 3.6 * rows),
                             sharey=True, sharex=True)
    flat = np.atleast_1d(axes).ravel()
    for ax, exponent in zip(flat, exponents):
        grid, times, nus, minima = runs[exponent]
        colours = plt.cm.viridis(np.linspace(0, 1, nus.shape[0]))
        for j in range(nus.shape[0]):
            ax.semilogy(grid, np.maximum(nus[j], 1e-4), color=colours[j], lw=0.8)
        ax.axhline(minima[0], color="crimson", ls="--", lw=1.0)
        ax.set_title("$m=%d$" % exponent, fontsize=11)
        ax.set_xlabel("$x$"); ax.set_xlim(0, 1); ax.grid(alpha=0.25, which="both")
    for ax in flat[len(exponents):]:
        ax.set_visible(False)
    for index, ax in enumerate(flat[:len(exponents)]):
        if index % columns == 0:
            ax.set_ylabel(r"$\nu(t,\cdot)$")
    fig.tight_layout()
    return fig


def minimum_figure(runs, exponents):
    """The pointwise minimum of each run, relative to its initial value."""
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    for exponent in exponents:
        grid, times, nus, minima = runs[exponent]
        ax.loglog(np.maximum(times, times[1] * 0.5), minima / minima[0], "o-", ms=2.5,
                  label="$m=%d$" % exponent)
    ax.axhline(1.0, color="k", lw=0.6, ls=":")
    ax.set_xlabel("$t$"); ax.set_ylabel(r"$\min_x\nu(t)/\min_x\nu_0$")
    ax.legend(frameon=False, fontsize=8); ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    return fig


def main() -> None:
    import matplotlib
    matplotlib.use("Agg")
    parser = argparse.ArgumentParser()
    parser.add_argument("--exponents", type=int, nargs="+", default=[16, 8, 4, 2])
    parser.add_argument("--M", type=int, default=128)
    parser.add_argument("--steps", type=int, default=48)
    parser.add_argument("--t0", type=float, default=1e-6)
    parser.add_argument("--tend", type=float, default=1e-2)
    parser.add_argument("--prefix", default="")
    parser.add_argument("--replot", action="store_true",
                        help="reuse the stored .npz files instead of solving again")
    args = parser.parse_args()

    runs = {}
    if args.replot:
        for exponent in args.exponents:
            data = np.load(args.prefix + "jko_m%d.npz" % exponent)
            nus = data["nus"]
            runs[exponent] = (data["grid"], data["t"], nus, nus.min(axis=1))
    for exponent in (() if args.replot else args.exponents):
        start = time.time()
        grid, out = run(exponent, args.M, args.steps, args.t0, args.tend)
        gaps, nus = np.array(out["gaps"]), np.array(out["nus"])
        kappa = np.array(out["kappa"])
        minima = nus.min(axis=1)
        deepest = int(minima.argmin())
        print("m=%2d  E0=%.4f -> E(T)=%.2e  monotone=%s  gap max=%.2e median=%.2e"
              "  gauge=%.2e  min nu0=%.3e deepest=%.3e at t=%.2e  [%.0fs]"
              % (exponent, out["E"][0], out["E"][-1],
                 bool(np.all(np.diff(out["E"]) <= 1e-14)), gaps.max(), np.median(gaps),
                 np.abs(kappa.sum(1) / args.M).max(), minima[0], minima[deepest],
                 out["t"][deepest], time.time() - start))
        np.savez_compressed(args.prefix + "jko_m%d.npz" % exponent, grid=grid,
                            t=out["t"], nus=nus, E=np.array(out["E"]), gaps=gaps,
                            kappa=kappa)
        runs[exponent] = (grid, out["t"], nus, minima)

    for name, figure in (("figJKO_profiles.pdf", profiles_figure(runs, args.exponents)),
                         ("figJKO_minimum.pdf", minimum_figure(runs, args.exponents))):
        figure.savefig(args.prefix + name, bbox_inches="tight")
        plt.close(figure)
    print("wrote figJKO_profiles.pdf and figJKO_minimum.pdf")


if __name__ == "__main__":
    main()
