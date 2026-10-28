Signed diffusive numerical revision — 26 October 2026, revision 1

This directory contains the experiments added after the mock review. It is
self-contained except for make_revision_tables.py, which also reads the sibling
historical data/ directory distributed in the complete archive. No user-specific
path is required by the supported commands below.

FAST VALIDATION (no optimizer rerun, no PyTorch required)
  python -m pip install -r requirements-validation.txt
  OPENBLAS_NUM_THREADS=1 python validate_saved.py
  OPENBLAS_NUM_THREADS=1 python validate_saved.py --geodesic-interval
The first command re-evaluates all 14 entropic candidate gaps, including rejected
IPM attempts; checks the three checked geodesic actions and zero counts; and
reconstructs four analytic spectra. The option adds an interval evaluation of
the baseline peaked geodesic. results/revalidation.json is the output.

RERUNS (PyTorch and Matplotlib also required)
  python -m pip install -r requirements-rerun.txt
  python check_prox.py
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run_geodesic_checks.py
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run_entropic_checks.py
  python make_revision_tables.py
Run the timing drivers sequentially. Each driver uses one PyTorch thread and,
on Linux, pins itself to the smallest CPU permitted by its affinity mask.
The environment records the selected CPU and package versions. These are local
CPU measurements; imports and the later spectral analysis are outside solve
and total timing. The drivers overwrite only their revision results, not the
historical data. Preserve a copy if comparing a new environment.

CHECKED PROXIMAL MAPS
kernels/checked_prox.py implements the exact analytic action zero branch and
bracketed Newton solves, with a residual check and explicit errors at the cap,
underflow or nonfinite values. Positive-branch residuals use the rational
stationarity equation, not the cubic polynomial. The kernel records residuals
in binary64; these are not interval certificates. The defaults are fixed
absolute and relative tolerances of 2e-14. They are not a summable outer error
schedule. The manuscript proves the exact-arithmetic residual-to-error bound
and states separately the sufficient summable schedule.
The two retained methods with suffix _legacy are the original finite-iteration
kernels. New geodesic comparisons use both on the same input/operator. Original
plot data and historical timings have not been relabelled as checked results.

OPERATOR AND VARIABLES
New tests use binary64 frequencies 2*pi*k and the periodic Fourier second
 derivative p(k)=-(2*pi*k)^2; the zero symbol is exactly zero. M is the spatial
node count. The mean of a density is its grid mass. Odd geodesic M is used.
The entropic benchmark includes the even-M Nyquist mode with its real symbol.
The archived Torch kernels use the opposite momentum sign from the paper.
Scaled momentum is sqrt(beta)*m_code. Densities are unaffected by this sign
convention. The interval entropic validator treats stored binary64 inputs,
p(k), and tau as exact data and restores the exact mass of the input density.
The historical geodesic interval test instead uses mathematical pi, as stated
in its original source. Do not mix these two definitions of the operator.

COMMON-GAP COMPARISON
The prescribed old density is (sqrt(epsilon)+((1+cos(2*pi*x))/2)^p)^2,
normalized to mean one. tau=1e-6. Each DR run starts from (nu_old,0), uses
beta=1/tau and omega=f*sqrt(min(nu_old)*max(nu_old)), f in {0.3,1,3}.
No unreported search is used. The three-run selection cost is reported.
The DR multiplier trial is (z_density-prox_density)/omega; no extra dual
optimizer is used. A positive normalized candidate and least-action momentum
are evaluated every 25 updates. A binary64 gap <=1e-9 triggers interval
validation, and only an interval upper gap <=1e-9 is accepted.
The IPM test uses the L formulation, relative-entropy exponential cones,
momentum scale sqrt(tau), objective scale M, sqrt(nu_old) relative variables
and row scaling. QDLDL, one thread, cap 300. Tolerances 1e-7,1e-9,1e-11 are
tried in order until the same interval test passes. All candidate arrays and
attempt logs, including rejected attempts, are retained. This deliberately
simple policy is distinct from the historical seven-variant trajectory driver.
There are no omitted attempts or failed inner solves in these revision runs.

SPECTRA
The analytic matrix is I-R+P(2R-I). P is assembled by applying the linear part
of the FFT/DST projection to coordinate vectors. R uses positive action
Hessians, zero blocks at strict zero branches, and nodal projection derivatives.
The two kernel intersections in the manuscript identify numerical fixed
directions, at three singular-value thresholds. No eigenvalue is discarded
because its modulus is close to one. Stored matrices and inputs allow rechecks.
Branch margins at the last iterate are diagnostics, not certificates at the
unknown limiting fixed point. The saved old jac_*.npz data are provenance for
the superseded finite-difference table, not evidence for the new matrices.

SCOPE
The new tests do not prove continuum vacuum, a limiting relative minimum,
joint mesh convergence, or a global speed advantage. Historical accepted and
rejected investigations are included elsewhere in the complete archive where
recorded; missing diagnostics in those older records have not been fabricated.
