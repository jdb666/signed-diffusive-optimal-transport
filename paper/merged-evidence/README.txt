MERGED MANUSCRIPT — 26 October 2026

Document: ../final.tex (compile in paper/). This README was written for its predecessor
../merged.tex, which is in the git history (commit 05dff73). In final.tex, Part A below is
Part B, Part B below is Sections A1-A2, and Part C is unchanged.
Title of merged.tex: Metric applications of signed diffusive transport distance: geodesics
and entropic evolution.

Part A retains the current DR/IPM numerical report and its evidence.
Part B imports the two proof sources downloaded from the authenticated Overleaf
project on 26 October 2026. The originals are in sources/. The merged document
uses one-half of the quadratic perspective integral in both scalar and tensor
actions, and changes all affected factors in the frozen-cost proof. Imported
labels are namespaced. Continuous operators, measure nodes, energy and momentum
notation are distinguished from their grid counterparts. Full proofs are in
Appendices J and K. The JKO theorem retains its uniform positivity assumption.

Part C has two explicit studies. C1 refines geodesics with fixed endpoints:
24 new local conic solves (two endpoint pairs, two spatial grids, six time meshes),
plus four tighter-tolerance repeats. Every action is checked with 40-decimal
interval arithmetic. C2 contains the original 25 modified JKO trajectories
(2480 entropic steps), each checked with the 133-bit interval evaluator. It compares
entropic steps with the fixed-grid ODE using two independently integrated Radau
tolerance levels, and includes spatial-grid comparisons and sampled minima.
Both studies hold space fixed within a time-refinement series. The differences
are not continuum error certificates. The ODE reference has a tolerance comparison,
not interval validation. The data from the original JKO study are unchanged.

RUNS
Use the versions in requirements.txt. From this directory:
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run_geodesic_refinement.py
  python3 make_geodesic_figures.py
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run_time_refinement.py
  python3 make_time_figures.py
Each driver retains complete accepted records and reruns missing cases. The JKO
driver also regenerates ODE references. For fresh runs use a separate copy with
empty geodesic-results/ and results/ directories. Figure scripts regenerate
standalone figures and table fragments; the published table fragments are
embedded in final.tex. No run changes the original solver or the earlier report.

GEODESIC STUDY
Solver snapshot: kernels/geodesic_clarabel.py, unchanged from PUBLIC. The driver
supplies explicit NumPy endpoint samples and overrides only the Fourier-symbol
helper, using 1/(2*pi*k)^2 in binary64 for the code's inverse of -L. This avoids
importing the historical Torch notebooks. The conic assembly, candidate mixtures,
clipping, normalization, positive-slack candidate and candidate selection are
unchanged. The interval evaluator kernels/geodesic_interval.py interprets the
saved density rows with exact unit-mean normalization and uses exact mathematical
pi. Thus it bounds the exact Fourier-grid action independently of the rounded
assembly operator. Endpoints do not change with N in a series.

Settings: M=63,127; N=16,32,64,128,256,512; peaked and diffuse Gaussian pairs from
Part A. Clarabel QDLDL, one thread, tolerance 1e-12, equilibration off, no warm
start, maximum 400 iterations and 180 seconds. Accept only if the interval lower
action bound is positive and the relative interval gap is at most 1e-8.
On failure, retry once at tolerance 1e-13, static_regularization_constant=1e-9,
and iterative_refinement_reltol=iterative_refinement_abstol=1e-13. Stop if both
attempts fail or no finite candidate exists. The finest time mesh is separately
repeated at tolerance 1e-13 with the same acceptance and fallback; it does not
replace the primary run in the refinement comparison.

geodesic-results/ preserves full primal, dual and slack arrays, raw and selected
densities, code momenta, endpoint data, time nodes, operator symbols, every tested
mixture and solver status. JSON records include interval action bounds, density
modifications and timings. comparisons.json records action changes, certified
intervals for changes of minimum actions, and maximum common-time L1 density
differences. validation-summary.json records action checks and the finest-mesh
tolerance repeats. These path comparisons do not certify density-path error.

Solver snapshot: kernels/jko_clarabel.py. The seven fallback variants, scaling,
clipping and normalization are documented there and in Algorithms I.12–I.14
of the manuscript. Every accepted trajectory step is subsequently interval
checked; failure stops the run. All retained raw densities were positive in these runs,
so the 1e-300 clipping branch did not change any retained candidate. Normalization remains active.
ODE stages are never clipped: a nonpositive stage terminates the run.

JKO RESULTS
The .npz files contain density and multiplier arrays, time nodes and the exact
binary64 Fourier symbols. Matching .json files retain every attempted conic
solve, fallback and second-look selection, and the interval bounds. Reference
files retain both Radau integrations. summary.json, spatial-summary.json and
aggregate.json supply the numerical tables. environment.json records numerical
library versions; plotting-environment.json records figure-generation versions.

The earlier Part A data and code remain in dr-ipm-evidence/ and PUBLIC/ and in
the existing signed-diffusive-revision-20261026.zip reproduction package.
They are not duplicated in this extension's evidence directory.

BUILD
  latexmk -pdf -interaction=nonstopmode -halt-on-error final.tex
Run that command one directory above this file. Besides merged-evidence/figures/
(four PDF figures), the document uses the two existing PDF figures under
  dr-ipm-evidence/figures/geodesic_colormaps.pdf
  dr-ipm-evidence/nonnegative-diffusivity/figures/nonnegative_diffusivity.pdf
final.tex reads these six figures through the links in ../figures/. All other numerical figures are
drawn from data in final.tex and in ../figures/.
