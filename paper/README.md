# The manuscript and its numerical evidence

- `merged.tex`, `merged.pdf`: *Metric applications of signed diffusive transport distance: geodesics
  and entropic evolution*. Part A is the numerical report (Douglas–Rachford and conic interior-point
  solvers, geodesic vacuum, minimum density of the entropic evolution); Part B proves the convergence
  in time of geodesics (B1) and of the modified JKO scheme (B2), with the detailed proofs in
  Appendices J and K; Part C contains the time-refinement experiments of geodesics (C1) and of
  modified JKO flows (C2). Build here with `latexmk -pdf -interaction=nonstopmode merged.tex`.
- `dr-ipm-evidence/`: the evidence of Part A (beta sweep of DR, validation of the IPM, diffusivity
  checks, nonnegative-diffusivity experiment, experiment tables). See its `README.txt`.
- `merged-evidence/`: the evidence of Part C (scripts, conic and interval kernels, results, figures,
  verification records) and, in `sources/`, the proof sources of Part B. See its `README.txt`.
- `overview/`: a four-page overview of the manuscript for applied mathematicians,
  `signed-diffusive-overview.tex` and `.pdf`. `make_overview_data.py` draws its Figure 1 (`geodesic_maps.pdf`) and
  writes `overview_macros.tex`; the other values come from the macro files of `dr-ipm-evidence/nonnegative-diffusivity/data/`.
  Build in that folder with `latexmk -pdf signed-diffusive-overview.tex`.
- `notes/`: the companion implementation notes `dr_geodesics/dr_geodesics.tex` (DR geodesics) and
  `jko_clarabel/jko_clarabel.tex` (the conic JKO solver), with their PDFs; build each in its folder.
- `relecture-writing-rules-2026-10-30.md`: the review of `merged.tex` against the writing rules (628 points).
  All points were accepted on 31 October 2026 and applied; `merged-avant-relecture.tex` and `.pdf` are the version
  before the review, `merged-diff.pdf` shows the changes (additions blue, deletions red), and
  `corrections-non-appliquees-2026-10-31.md` lists the 76 corrections not applied or applied in part, with reasons.
- `PUBLIC`: a link to `../code`, where the evidence scripts find the solver code and the saved runs.
- `numerical_part_dr_ipm.tex`, `.pdf`: the earlier numerical report with DR and IPM only
  (65 pages); Part A of `merged.tex` continues it.
- `numerical_part_rewrite.tex`, `.pdf`: the earlier report with the Newton–Krylov method (61 pages).

The Overleaf project of the paper holds a portable copy of `merged.tex` (`numerical part/merged.tex`),
synchronised on 31 October 2026; it differs from this one only in the loading of `lineno`, the figure
paths and two plot blocks kept in `figures/*.tex`.
