#!/usr/bin/env python3
"""Spectrum of the positive model H_+ = DS* J'' DS (Euclidean logit coordinates, on the gauge
quotient) at stored geodesic paths, with and without the preconditioner (53).

Usage:  python3 <this> <path.npz> <DIFFUSIVE|W2>
"""
import sys, math
import numpy as np
import torch
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import run_newton_benchmark_suite as suite
from geodesic_newton_cg import CurrentPositiveGram, CurrentSpectralPreconditioner, project_logit_gauge

torch.set_num_threads(8)
d = np.load(sys.argv[1]); metric = sys.argv[2]
path = torch.tensor(d["path"]); N = path.shape[0] - 1; M = path.shape[1]
dx, h = 1.0 / M, 1.0 / N
symbol = suite.spatial_symbol(metric, M, dx)
shape = (N - 1, M)
logits = torch.log(path[1:-1]).reshape(-1)
gram = CurrentPositiveGram(N, M, h, dx, symbol); gram.update(logits, path[0], path[-1])
prec = CurrentSpectralPreconditioner(N, M, h, dx, symbol, floor_relative=1e-3); prec.update(logits, path[0], path[-1])
n = (N - 1) * M
# orthonormal basis of the gauge quotient: per slice, mean-zero vectors
Q1 = np.linalg.qr(np.eye(M)[:, :M - 1] - 1.0 / M)[0]          # M x (M-1), columns orthogonal to 1
def embed(y):                                                     # (N-1)(M-1) -> (N-1)M
    return (Q1 @ y.reshape(N - 1, M - 1).T).T.reshape(-1)
def restrict(v):
    return (Q1.T @ v.reshape(N - 1, M).T).T.reshape(-1)
k = (N - 1) * (M - 1)
H = np.zeros((k, k)); Pinv = np.zeros((k, k))
for i in range(k):
    e = np.zeros(k); e[i] = 1.0
    v = torch.tensor(embed(e))
    H[:, i] = restrict(gram.apply(v).numpy())
    Pinv[:, i] = restrict(prec.apply_inverse(v, 0.0).numpy())
H = 0.5 * (H + H.T); Pinv = 0.5 * (Pinv + Pinv.T)
ev = np.linalg.eigvalsh(H)
w, U = np.linalg.eigh(Pinv); R = U @ np.diag(np.sqrt(np.maximum(w, 0))) @ U.T
evp = np.linalg.eigvalsh(R @ H @ R)
print(f"{sys.argv[1].split('/')[-1]}: dim {k}; H+ eigenvalues min {ev[0]:.3e} max {ev[-1]:.3e} cond {ev[-1]/ev[0]:.3e}; "
      f"preconditioned min {evp[0]:.3e} max {evp[-1]:.3e} cond {evp[-1]/evp[0]:.3e}; "
      f"negative {int((ev<0).sum())}")
