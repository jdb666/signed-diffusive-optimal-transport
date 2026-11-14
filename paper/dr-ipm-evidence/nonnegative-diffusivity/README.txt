Nonnegative diffusivity in the periodic diffuse geodesic
=======================================================
Paper conventions: L=d_xx, C=L inverse on mean-zero arrays, q=(nu^j+nu^{j+1})/2,
m integrated over each time cell, kappa=m/(h*q). The closed sign constraint is m>=0.
The initial endpoint has standard deviation .20; the final endpoint has .10.

experiment.py reuses the existing affine DR projection and Clarabel cone assembly.
DR passes the paper's negative C symbol to the projection and truncates the scaled
momentum input before the perspective proximal map. The imported Clarabel code
uses -L and opposite momentum, so its added constraint is mu_code<=0.
Original solver modules are not edited. Their hashes are recorded in changes.json.
The local prox was independently checked by scalar root minimization, and the
projection by conservation/midpoint identities (data/implementation_checks.json).

Dependencies: numpy, scipy, torch, clarabel 0.11.1, mpmath, matplotlib.
The local Clarabel installation is available with
  PYTHONPATH=/home/benamou/.cache/pylib-clarabel
Set OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1 for the recorded one-thread runs.
Commands (from this directory):
  python3 experiment.py --method check
  python3 experiment.py --method ipm
  python3 experiment.py --method ipm --positive --robust
  python3 experiment.py --method dr
  python3 experiment.py --method dr --positive --beta 1e7 --maxit 150000 --tol 1e-10 --tag beta10000000_b1
  python3 experiment.py --method ipm --M 127 --N 128 --robust
  python3 experiment.py --method ipm --M 127 --N 128 --robust --positive
  python3 validate.py ipm_signed_M63_N64
  python3 validate.py ipm_positive_M63_N64_robust --positive
  python3 validate.py ipm_signed_M127_N128_robust
  python3 validate.py ipm_positive_M127_N128_robust --positive
  python3 analyse_plot.py

Convex-order pair and reversed pair (Section A4.9, rows of tab:positive-cost):
  for P in convex convex_reversed; do for G in "63 64" "127 128"; do set -- $G
    python3 experiment.py --method ipm --M $1 --N $2 --robust --endpoints $P
    python3 experiment.py --method ipm --M $1 --N $2 --robust --positive --endpoints $P
    python3 validate.py ipm_signed_${P}_M$1_N$2_robust
    python3 validate.py ipm_positive_${P}_M$1_N$2_robust --positive
  done; done
  for P in convex convex_reversed; do
    python3 experiment.py --method ipm --M 127 --N 128 --robust --positive --no-equilibrate --endpoints $P
    python3 validate.py ipm_positive_${P}_M127_N128_robust_noeq --positive
  done
  python3 convex_order.py
  python3 experiment.py --method dr --positive --beta 1e7 --maxit 150000 --tol 1e-10 --tag beta10000000_b1 --endpoints convex
  python3 experiment.py --method dr --endpoints convex     # signed DR, beta=1e6, b=1, tol 1e-11 (added 7 Nov 2026)
  python3 analyse_plot.py
analyse_plot.py draws the four rows of the figure (diffuse pair signed, diffuse pair m>=0, convex-order pair signed,
convex-order pair m>=0; density curves left, diffusivity map right, one color bar per row, the same scale for the two
signed maps) and writes data/figure_macros.tex (DR-IPM agreement of the two convex-order solutions and their extreme
diffusivities), whose macros are pasted in the preamble of merged.tex. It also asserts the statements of the text on
the signed convex-order diffusivities (negative exactly at the nodes farthest from (M-1)/(2M) in every cell, minimum in
the first cell at x=0 and x=(M-1)/M).
The convex-order pair has the Gaussian profiles of standard deviations .10 (nu^0) and .20 (nu^N), centred at
the node centre (M-1)/(2M), with the cushion 1e-2 of the diffuse data; the reversed pair exchanges them.
The offsets (2i-M+1)/(2M) are exactly antisymmetric in binary64, so both arrays are exactly symmetric.
With Clarabel equilibration, the two M=127 positive solves stop at AlmostSolved; without it ('_noeq') they
reach Solved. Both records are kept; convex_order.py uses the narrower interval enclosure of each solve.
convex_order.py checks the convex order in exact rational arithmetic (equal means, call functions at every
node) and writes data/convex_order.json and data/convex_order_macros.tex, whose macros are pasted in the
preamble of merged.tex.

All parameter trials, including capped DR runs and the first AlmostSolved IPM
attempt, remain in data/. The selected runs are recorded in comparison.json.
Timings are descriptive: some independent runs were concurrent, so these are not
controlled wall-time benchmarks. Reported extra cost means action, not runtime.

For action evaluation, candidate densities are nonnegative and normalized; DR
uses a 1e-12 uniform mixture. At fixed positive midpoint density, the signed
momentum constant minimizes the quadratic action, whereas the nonnegative
constant is -min(C Delta nu). Arrays retain raw solver outputs separately.
IPM positive candidates require no additional positive mixture. Figures use these
action-evaluation arrays, with no interpolation other than joining spatial nodes
and periodic closure. DR symbols are sampled every fourth spatial node.

validate.py uses 40-decimal-digit outward interval arithmetic, exact binary64
input arrays normalized to exact unit mass, and mathematical pi in the Fourier
operator. It modifies the primal constant and the negative-part dual explicitly.
The cost-ratio lower bound divides the positive-action lower bound by the signed
action upper bound. The upper ratio uses the other two endpoints. This certifies
the fixed-grid action comparison, not density errors or a continuum limit.

The constraint is feasible on the circle because constants belong to ker(L).
It is not a discrete real-line martingale constraint: the diffuse endpoint laws on [0,1)
fail convex order, and the Fourier Laplacian is not a Markov generator. The paper
explains this distinction and cites Huesmann--Trevisan (2019).
