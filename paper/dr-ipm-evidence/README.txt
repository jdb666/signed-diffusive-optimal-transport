Current revision — 26 October 2026

Start with revision-20261026/README.txt for the checked kernels, common-gap
experiments, analytic spectra, generated tables, and portable validation commands.
The original records below are retained as provenance for the historical figures
and tables. Their dated page/figure counts are not current manuscript metadata.
The evidence_paths.py helper removes the original user-specific repository paths.

DR and IPM report evidence — 12 October 2026

Report: ../numerical_part_dr_ipm.tex and ../numerical_part_dr_ipm.pdf.
The earlier numerical_part_rewrite files are preserved.

New work
- 30 fresh DR solves: three endpoint pairs, ten fixed beta values, M=63, N=64,
  b=1, 3000 iterations, one computational thread. Initialization is the same
  linear density interpolation for every weight. Checkpoints: 0, 1, then every 100.
- Independent validation of eleven stored IPM geodesics, including separate space
  and time refinements. No new IPM solve was needed: complete saved primal and
  dual arrays were available.
- Outward-rounded mpmath.iv calculations at 40 decimal digits bound primal and
  analytic dual actions. The endpoints are the exact unit-mass normalization of
  supplied binary64 arrays. The Fourier operator uses mathematical pi.
  These are fixed-grid objective bounds, not density or continuum error bounds.
- Same-grid DR/IPM density comparisons and common-time IPM refinement differences.

Reproduction (Python 3, NumPy, PyTorch, mpmath)
  python3 run_beta_sweep.py
  python3 validate_ipm.py
  python3 compute_comparisons.py

The scripts find PUBLIC beside this evidence directory in the reproduction
archive, or use SIGNED_DIFFUSIVE_PUBLIC when it is explicitly set. The historical
beta and nonnegative-diffusivity drivers explicitly select the retained legacy
proximal kernels. The validation script reuses interval results only when case,
grid, and source archive SHA-256 match. Remove data/ipm_validation.json to force
all interval computations again.

Data
- beta_sweep.json: complete saved histories, timing, parameters, selected CPU.
- beta_*.npz: best-action density paths from the parameter sweep.
- ipm_validation.json: source paths and hashes, positive-path correction sizes,
  raw constraint defects, interval endpoints and relative gap upper bounds.
- diffusive_*.npz: raw and normalized IPM densities, raw scaled momentum, multiplier.
  The positive plotted density is path; raw_path is the original solver density.
- crosscheck.json: DR/IPM maximum-in-time L1 differences, pointwise differences,
  and the largest IPM density on the saved DR exact-zero nodes.
- temporal_refinement.json: differences on common time levels for N and 2N.
- interval_precision_check.json: baseline comparison at 40 and 60 decimal digits.
- historical_fine_comparison.json: retained DR/IPM rows used in the older timing
  comparison. Historical DR uses four threads, IPM one; these are not matched
  common-accuracy speedups.
- manifest.json: runtime versions and hashes of the source manuscript and kernels.

The new parameter sweep records one solve per configuration. Its elapsed times
include checkpoint action evaluation but exclude initialization and the IPM
reference solve. It is separate from historical matched one-core benchmarks.
The plots join actual recorded values, with no invented iteration histories.
All figure coordinates are embedded in the standalone LaTeX source.

Diffusivity transition study — same report, 12 October 2026
  python3 check_diffusivity.py
Requires NumPy, mpmath and Matplotlib; no solver is rerun. This adds Figure 9
and Table 6 using peaked IPM/DR candidates at N64, j15, M63/127/255. The
script reconstructs the least-action momentum in the paper sign convention.
data/diffusivity_observation.json records archive hashes, DR-IPM comparisons,
and interval enclosures of the computed candidate values at the transition.
data/peaked_diffusivity_M*_N64_j15.npz contains every plotted node and value,
plus corresponding DR candidate values. No pointwise enclosure of an exact
minimizer or proof of continuum vacuum is asserted. The DR comparison paths
include their existing 1e-12 mixture; the IPM plots use no added density floor.
The page and figure counts in this dated record describe the historical export;
the revision manifest records the current source and PDF hashes.

Latest editorial integration and spectral checks — 12 October 2026
The active report includes the continuity explanation and the fixed-iteration
comparison clarification. The small-grid spectral diagnostic is now Appendix B.7.
data/spectral_comparison_check.json records an independent recalculation of the
twelve archived spectral and observed contraction factors, source hashes, and
termination information. One run reaches its 200000-iteration cap; eleven meet
the 1e-13 relative residual threshold. No solver experiment was rerun.
All fourteen figure blocks, nine tables, and six propositions are preserved.
