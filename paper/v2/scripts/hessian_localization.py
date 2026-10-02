#!/usr/bin/env python3
"""Smallest eigenvectors of H_+ (logit variables) and spectrum of J'' (density variables) at a
stored geodesic path.  Usage:  python3 <this> <path.npz> <DIFFUSIVE|W2>"""
import sys
import numpy as np
import torch
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import run_newton_benchmark_suite as suite
from geodesic_newton_cg import CurrentPositiveGram

torch.set_num_threads(8)
d = np.load(sys.argv[1]); metric = sys.argv[2]
path = torch.tensor(d["path"]); N = path.shape[0] - 1; M = path.shape[1]
dx, h = 1.0 / M, 1.0 / N
symbol = suite.spatial_symbol(metric, M, dx)
logits = torch.log(path[1:-1]).reshape(-1)
gram = CurrentPositiveGram(N, M, h, dx, symbol); gram.update(logits, path[0], path[-1])
Q1 = np.linalg.qr(np.eye(M)[:, :M - 1] - 1.0 / M)[0]
k = (N - 1) * (M - 1)
embed = lambda y: (Q1 @ y.reshape(N - 1, M - 1).T).T.reshape(-1)
restrict = lambda v: (Q1.T @ v.reshape(N - 1, M).T).T.reshape(-1)
def build(apply):
    H = np.zeros((k, k))
    for i in range(k):
        e = np.zeros(k); e[i] = 1.0
        H[:, i] = restrict(apply(torch.tensor(embed(e))).numpy())
    return 0.5 * (H + H.T)
H = build(gram.apply)
w, V = np.linalg.eigh(H)
nu = d["path"][1:-1].reshape(-1)
low = nu < 1e-3
for r in range(3):
    v = embed(V[:, r]); p = v ** 2 / (v ** 2).sum()
    print(f"H+ eigenvalue {w[r]:.2e}: weight on nodes with nu<1e-3: {p[low].sum():.3f}; "
          f"top node nu={nu[p.argmax()]:.2e}")
print(f"nodes with nu<1e-3: {int(low.sum())} of {nu.size}")
# density variables: J'' on the tangent space (S replaced by the projection on mean-zero slices)
gram._S = lambda values: values - values.mean(dim=1, keepdim=True)
J = build(gram.apply)
ev = np.linalg.eigvalsh(J)
print(f"J'' (density variables): min {ev[0]:.3e} max {ev[-1]:.3e} cond {ev[-1]/ev[0]:.3e} negative {int((ev < 0).sum())}")
