#!/usr/bin/env python3
"""Jacobian of one DR-S iteration at its limit on small grids, against the pointwise prediction (Appendix C.6).

For each (M, N, beta, b): run DR-S (clipped nodes) on the diffusive peaked pair until the residual is 1e-13
of the first one; take the Jacobian J of one iteration at the limit by centered finite differences; compare
- the observed asymptotic rate,
- rho(J), and rho(J) without the eigenvalues within 1e-6 of 1 (directions along the set of fixed points),
- the pointwise prediction max_i max(1/(1+lambda_i), lambda_i/(1+lambda_i)), lambda_i = b (1+s_i^2)/q_i
  (Lemma C.3), over all cells and over quantiles of lambda,
and describe where the dominant eigenvector lives: its share in the blocks (nu, m', q), and the values of
lambda, q, s at the cells that carry its (q, m') part.
Usage:  python3 dr_jacobian_local.py [threads]
"""
import json, math, os, sys
import numpy as np
import torch

sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_newton_benchmark_suite as suite
from proximal_dr_scaled import ScaledDouglasRachford

OUT = "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/results/dr_conditioning"
torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)


def problem(metric, case, M, N):
    dx, h = 1.0 / M, 1.0 / N
    grid = torch.arange(M, dtype=suite.DTYPE) * dx
    symbol = suite.spatial_symbol(metric, M, dx)
    nu_in, nu_fin = suite.endpoints(case, grid, dx, 1e-2)
    t = torch.linspace(0.0, 1.0, N + 1, dtype=suite.DTYPE)[1:N, None]
    init = torch.cat([nu_in[None], (1 - t) * nu_in + t * nu_fin, nu_fin[None]], dim=0)
    return dx, h, symbol, init


def step(S, z):
    n1, m = S.slabs, S.points
    dens = z[:(n1 - 1) * m].reshape(n1 - 1, m)
    mom = z[(n1 - 1) * m:(2 * n1 - 1) * m].reshape(n1, m)
    mid = z[(2 * n1 - 1) * m:].reshape(n1, m)
    xd = dens.clamp_min(0.0)
    pm, pq = S._perspective_prox(mom, mid)
    d2, m2, q2 = S._affine_projection(2 * xd - dens, 2 * pm - mom, 2 * pq - mid)
    return torch.cat([(dens + d2 - xd).reshape(-1), (mom + m2 - pm).reshape(-1), (mid + q2 - pq).reshape(-1)])


def factor(lam):
    return np.maximum(1 / (1 + lam), lam / (1 + lam))


def case_run(metric, case, M, N, beta, b, cap=200000):
    dx, h, symbol, init = problem(metric, case, M, N)
    S = ScaledDouglasRachford(init, symbol, h, dx, beta, b, clip=True)
    mid = 0.5 * (init[1:] + init[:-1]); mom = S._apply_c(init[1:] - init[:-1]); inv = mid.reciprocal()
    mom = mom - ((mom * inv).sum(1) / inv.sum(1))[:, None]
    z = torch.cat([init[1:-1].reshape(-1), mom.reshape(-1), mid.reshape(-1)])
    res = []
    for _ in range(cap):
        z1 = step(S, z); res.append(float((z1 - z).norm())); z = z1
        if res[-1] < 1e-13 * res[0]:
            break
    res = np.array(res)
    tail = res[(res > 1e3 * res.min()) & (np.arange(len(res)) > len(res) // 3)]
    L = min(2000, len(tail) - 1)
    rho_obs = float((tail[-1] / tail[-1 - L]) ** (1.0 / L))
    n = z.numel(); J = np.zeros((n, n)); eps = 1e-7
    for i in range(n):
        e = torch.zeros(n, dtype=suite.DTYPE); e[i] = eps
        J[:, i] = ((step(S, z + e) - step(S, z - e)) / (2 * eps)).numpy()
    w, V = np.linalg.eig(J)
    mod = np.abs(w)
    inner = mod < 1 - 1e-6
    i_dom = int(np.argmax(np.where(inner, mod, -1)))
    v = V[:, i_dom]; nd = (N - 1) * M
    energy = np.abs(v) ** 2
    blocks = dict(nu=float(energy[:nd].sum()), m=float(energy[nd:nd + N * M].sum()), q=float(energy[nd + N * M:].sum()))
    # pointwise sizes at the limit (output of the proximal map)
    n1 = N
    pm, pq = S._perspective_prox(z[nd:nd + N * M].reshape(N, M), z[nd + N * M:].reshape(N, M))
    q = pq.numpy().ravel(); mp = pm.numpy().ravel()
    pos = q > 1e-12
    s = np.zeros_like(q); s[pos] = np.abs(mp[pos]) / q[pos]
    lam = np.full_like(q, np.inf); lam[pos] = b * (1 + s[pos] ** 2) / q[pos]
    cell = energy[nd:nd + N * M] + energy[nd + N * M:]           # (m', q) part of the eigenvector, per cell
    cell_w = cell / cell.sum()
    top = np.argsort(cell_w)[::-1]
    k90 = int(np.searchsorted(np.cumsum(cell_w[top]), 0.9)) + 1   # cells carrying 90 % of it
    carriers = top[:k90]
    lp = lam[pos]
    out = dict(metric=metric, case=case, M=M, N=N, beta=beta, b=b, size=n, iterations=len(res),
               observed_rate=rho_obs, rho_J=float(mod.max()), n_unit=int((~inner).sum()),
               rho_J_inner=float(mod[i_dom]), dominant_eigenvalue=[float(w[i_dom].real), float(w[i_dom].imag)],
               eigvec_blocks=blocks, vacuum_cells=int((~pos).sum()),
               pred_all_cells=float(factor(lp).max()),
               pred_q01_q99=float(max(factor(np.quantile(lp, 0.01)), factor(np.quantile(lp, 0.99)))),
               pred_q10_q90=float(max(factor(np.quantile(lp, 0.10)), factor(np.quantile(lp, 0.90)))),
               lambda_quantiles={p: float(np.quantile(lp, p / 100)) for p in (0, 1, 10, 50, 90, 99, 100)},
               carriers=k90,
               carriers_lambda_median=float(np.median(lam[carriers][np.isfinite(lam[carriers])])) if np.isfinite(lam[carriers]).any() else None,
               carriers_q_median=float(np.median(q[carriers])), carriers_s_median=float(np.median(s[carriers])),
               carriers_vacuum=int((~pos[carriers]).sum()),
               carriers_pred=float(np.sum(cell_w[pos] * factor(lam[pos]))),
               grid_q_median=float(np.median(q[pos])), grid_s_median=float(np.median(s[pos])))
    np.savez_compressed(f"{OUT}/jac_{metric}_{case}_M{M}_N{N}_beta{beta:g}_b{b:g}.npz",
                        eigenvalues=w, dominant=v, lam=lam, q=q, s=s, residual=res)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for M, N in ((15, 16), (31, 16)):
        for beta in (1e4, 1e6):
            for b in (0.1, 1.0, 10.0):
                r = case_run("DIFFUSIVE", "peaked", M, N, beta, b)
                rows.append(r)
                print(json.dumps({k: r[k] for k in ("M", "beta", "b", "iterations", "observed_rate", "rho_J_inner",
                                                    "n_unit", "pred_all_cells", "pred_q01_q99", "pred_q10_q90",
                                                    "carriers_pred", "eigvec_blocks", "carriers_lambda_median",
                                                    "carriers_q_median", "carriers_s_median", "carriers_vacuum")}), flush=True)
                json.dump(rows, open(f"{OUT}/jacobian_local.json", "w"), indent=1)
