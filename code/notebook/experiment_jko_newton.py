#!/usr/bin/env python3
"""Newton--Krylov against L-BFGS for one step of the DLSS scheme.

Same chart, same step objective and the same dual certificate as
``run_jko_sweep.py``; only the primal solver changes.  The Newton step uses the
positive Gram model D S* J'' D S of the paper, formed by automatic
differentiation, preconditioned conjugate gradient on the mean-zero subspace,
and an Armijo line search.
"""
import argparse, math, time
import numpy as np
import torch

import run_jko_sweep as jko

DTYPE = jko.DTYPE


def centre(v):
    return v - v.mean()


def step_solver_newton(u0, nuk, h, dx, C, symbol_inv, maxit=60, tol=1e-11,
                       cg_maxit=200):
    """One JKO step by preconditioned Newton--CG in the softmax variables."""
    u = centre(u0.detach().clone())

    def density(uu):
        return torch.softmax(uu, 0) / dx

    def objective(nu):
        raw = C(nu - nuk)
        inv = 1.0 / nu.clamp(min=1e-14)
        m = raw - (raw * inv).sum() / inv.sum()
        entropy = (nu * torch.log(nu.clamp(min=1e-300))).sum() * dx
        return (0.5 / h) * ((m * m * inv).sum() * dx) + entropy

    def value(uu):
        return objective(density(uu))

    precond = symbol_inv / h + 1.0
    precond = precond / precond.max()

    def apply_precond_inv(v):
        f = torch.fft.rfft(v) / precond.to(torch.complex128)
        return centre(torch.fft.irfft(f, n=v.shape[0]))

    iterations, cg_total = 0, 0
    for _ in range(maxit):
        nu = density(u).detach().requires_grad_(True)
        val = objective(nu)
        (gnu,) = torch.autograd.grad(val, nu, create_graph=True)
        nu_d = nu.detach()

        def DS(w):                       # differential of the chart, self-adjoint
            return nu_d * w - nu_d * (nu_d * w).sum() * dx

        g = centre(DS(gnu.detach()))
        if g.abs().max().item() <= tol:
            break
        iterations += 1

        def gram(v):                     # D S* J'' D S v
            w = DS(v)
            (hw,) = torch.autograd.grad(gnu, nu, grad_outputs=w, retain_graph=True)
            return centre(DS(hw.detach()))

        eta = min(0.1, float(g.norm()) ** 0.5)
        b = -g
        p = torch.zeros_like(b)
        r = b.clone()
        z = apply_precond_inv(r)
        d = z.clone()
        rz = (r * z).sum()
        for _cg in range(cg_maxit):
            Hd = gram(d)
            dHd = (d * Hd).sum()
            if dHd.item() <= 0:
                if _cg == 0:
                    p = apply_precond_inv(b)
                break
            alpha = rz / dHd
            p = p + alpha * d
            r = r - alpha * Hd
            cg_total += 1
            if r.norm().item() <= eta * b.norm().item():
                break
            z = apply_precond_inv(r)
            rz_new = (r * z).sum()
            d = z + (rz_new / rz) * d
            rz = rz_new

        slope = (g * p).sum().item()
        if slope >= 0:
            p = apply_precond_inv(b)
            slope = (g * p).sum().item()
        t, base = 1.0, val.item()
        with torch.no_grad():
            while t > 1e-14 and value(centre(u + t * p)).item() > base + 1e-4 * t * slope:
                t *= 0.5
        u = centre(u + t * p).detach()
    return u.detach(), iterations, cg_total


def flow_newton(exponent, points, edges, eps=1e-3, maxit=600, certify=True):
    dx, grid, C = jko.build(points)
    nu0 = jko.initial_datum(exponent, points, eps)
    freq = (2 * math.pi * torch.fft.rfftfreq(points, d=float(dx))).to(DTYPE)
    symbol_inv = torch.zeros(freq.shape[0], dtype=DTYPE)
    symbol_inv[1:] = 1.0 / freq[1:] ** 4          # |p(k)|^{-2}
    symbol_inv[0] = symbol_inv[1]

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
           "gaps": [], "kappa": [], "iters": [], "cg": [], "seconds": []}
    for h in np.diff(edges):
        start = time.time()
        u, iters, cg = step_solver_newton(u, nuk, float(h), dx, C, symbol_inv)
        out["seconds"].append(time.time() - start)
        nu = torch.softmax(u, 0) / dx
        value = float(primal(nu, nuk, float(h)))
        m, inv = momentum(nu, nuk)
        if not certify:
            out["E"].append(float(entropy(nu)))
            out["kappa"].append((m * inv / float(h)).numpy())
            out["nus"].append(nu.numpy().copy())
            out["iters"].append(iters)
            out["cg"].append(cg)
            nuk = nu
            continue
        psi = (-(m * inv) / float(h)).detach().requires_grad_(True)
        optd = torch.optim.LBFGS([psi], max_iter=maxit, tolerance_grad=1e-16,
                                 tolerance_change=1e-20, line_search_fn="strong_wolfe",
                                 history_size=60)

        def dual_closure():
            optd.zero_grad()
            v = -dual(psi, nuk, float(h))
            v.backward()
            return v
        optd.step(dual_closure)
        bound = float(dual(psi.detach(), nuk, float(h)))
        out["gaps"].append((value - bound) / max(abs(value), 1e-30))
        out["E"].append(float(entropy(nu)))
        out["kappa"].append((m * inv / float(h)).numpy())
        out["nus"].append(nu.numpy().copy())
        out["iters"].append(iters)
        out["cg"].append(cg)
        nuk = nu
    return grid.numpy(), out


def solver_figure(record):
    """Per-step certified gap, and cumulative solve time."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.0))
    for label, run in record["gaps"].items():
        newton = label.startswith("Newton")
        ax[0].loglog(run["t"], np.maximum(run["gap"], 1e-17),
                     "--" if "1e-08" in label else "-",
                     color="C0" if newton else "C3", marker="s" if newton else "o",
                     ms=3, lw=1.0, label=label)
    ax[0].set_xlabel("$t$"); ax[0].set_ylabel("certified relative gap per step")
    ax[0].grid(alpha=0.3, which="both"); ax[0].legend(frameon=False, fontsize=8)
    for label, times in record["times"].items():
        newton = label.startswith("Newton")
        ax[1].plot(np.arange(1, len(times) + 1), np.cumsum(times),
                   color="C0" if newton else "C3", lw=1.2,
                   marker="s" if newton else "o", ms=3, label=label)
    ax[1].set_xlabel("step"); ax[1].set_ylabel("cumulative solve time (s)")
    ax[1].grid(alpha=0.3); ax[1].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    return fig


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exponents", type=int, nargs="+", default=[16, 8, 4, 2])
    parser.add_argument("--M", type=int, default=128)
    parser.add_argument("--steps", type=int, default=48)
    parser.add_argument("--t0", type=float, default=1e-6)
    parser.add_argument("--tend", type=float, default=1e-2)
    parser.add_argument("--save", default="")
    args = parser.parse_args()
    torch.set_num_threads(4)
    record = {"M": args.M, "steps": args.steps, "t0": args.t0, "tend": args.tend,
              "rows": [], "gaps": {}, "times": {}}

    print("M=%d, %d steps, t in [%g, %g]" % (args.M, args.steps, args.t0, args.tend))
    header = "%3s  %-10s %8s %10s %11s %11s %10s" % (
        "m", "solver", "time", "steps/iter", "max gap", "median gap", "max |dnu|")
    print(header); print("-" * len(header))
    for exponent in args.exponents:
        edges = jko.log_edges(args.steps, args.t0, args.tend)
        start = time.time()
        _, ref = jko.flow(exponent, args.M, edges)
        t_lbfgs = time.time() - start
        start = time.time()
        _, new = flow_newton(exponent, args.M, edges)
        t_newton = time.time() - start
        a, b = np.array(ref["nus"]), np.array(new["nus"])
        diff = np.abs(a - b).max()
        record["gaps"]["L-BFGS, m=%d, t0=%.0e" % (exponent, args.t0)] = {
            "t": list(ref["t"][1:]), "gap": list(map(float, ref["gaps"]))}
        record["gaps"]["Newton-CG, m=%d, t0=%.0e" % (exponent, args.t0)] = {
            "t": list(new["t"][1:]), "gap": list(map(float, new["gaps"]))}
        record["times"]["L-BFGS, m=%d" % exponent] = list(map(float, ref["seconds"]))
        record["times"]["Newton-CG, m=%d" % exponent] = list(map(float, new["seconds"]))
        record["rows"].append({"m": exponent, "lbfgs_time": t_lbfgs,
                               "newton_time": t_newton,
                               "lbfgs_max": float(np.max(ref["gaps"])),
                               "newton_max": float(np.max(new["gaps"])),
                               "lbfgs_median": float(np.median(ref["gaps"])),
                               "newton_median": float(np.median(new["gaps"])),
                               "newton_iters": float(np.mean(new["iters"])),
                               "newton_cg": float(np.mean(new["cg"])),
                               "path_difference": float(diff)})
        for name, res, t, extra in (("L-BFGS", ref, t_lbfgs, ""),
                                    ("Newton-CG", new, t_newton,
                                     "%.1f/%.0f" % (np.mean(res_i := new["iters"]),
                                                    np.mean(new["cg"])) if new["iters"] else "")):
            gaps = np.array(res["gaps"])
            print("%3d  %-10s %7.1fs %10s %11.1e %11.1e %10.1e"
                  % (exponent, name, t, extra, gaps.max(), np.median(gaps),
                     diff if name != "L-BFGS" else float("nan")), flush=True)
    if args.save:
        import json
        json.dump(record, open(args.save + ".json", "w"), indent=1)
        import matplotlib
        matplotlib.use("Agg")
        figure = solver_figure(record)
        figure.savefig(args.save + ".png", dpi=130)
        print("wrote", args.save + ".json and", args.save + ".png")


if __name__ == "__main__":
    main()
