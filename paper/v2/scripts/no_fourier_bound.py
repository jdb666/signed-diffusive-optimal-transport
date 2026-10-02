#!/usr/bin/env python3
"""Right-hand side of the Fourier-preconditioner lower bound (Proposition no-fourier)
on a stored geodesic path.

For every time slice j the weight is the midpoint density nubar^j; the bound is
    max_{s} max_i [4ab/(a+b)] / min_{i'} (a'+b'),
with a = 1/w_i, b = 1/w_{i+s}, a' = 1/w_{i'}, b' = 1/w_{i'+s}.

Usage: python3 no_fourier_bound.py PUBLIC/results/newton_suite/diffusive_peaked.npz
"""
import sys
import numpy as np

path = np.load(sys.argv[1])["path"]          # shape (N+1, M), grid densities
weights = 0.5 * (path[1:] + path[:-1])       # midpoint densities
best, where = 0.0, None
for j, w in enumerate(weights):
    a = 1.0 / w
    for s in range(1, w.size):
        b = np.roll(a, -s)
        value = (4 * a * b / (a + b)).max() / (a + b).min()
        if value > best:
            best, where = value, (j, s)
print(f"bound {best:.3e} at slice j={where[0]}, offset s={where[1]}; "
      f"min midpoint density {weights.min():.2e}")
