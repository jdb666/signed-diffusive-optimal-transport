# The manuscript and its numerical evidence

- `final.tex`, `final.pdf`: *Martingale and signed diffusive optimal transport: geodesics and gradient
  flows*. Part A proves the time limit and the joint space–time limit of signed geodesics (A1), the time
  limit of the modified JKO scheme (A2), and the convergence of two discretizations of martingale
  transport and of martingale minimizing movements (A3–A5), with the detailed proofs in Appendices J,
  K and L. Part B is the numerical study (Douglas–Rachford and conic interior-point solvers,
  certificates, geodesic vacuum, minimum density of the entropic evolution). Part C contains the
  time-refinement experiments of geodesics (C1) and of modified JKO flows (C2). Build here with
  `latexmk -pdf -interaction=nonstopmode final.tex`.
- `figures/`: links to the six figures of `dr-ipm-evidence/` and `merged-evidence/` used by `final.tex`,
  and the two pgfplots data files of its entropic density profiles.
- `audit-theory-2026-11-13.md`: the audit of the theorems and proofs of `final.tex` (13 November 2026).
  Its line numbers refer to `final.tex` in commit 772366a; its corrections are applied in the current
  version.
- `dr-ipm-evidence/`: the evidence of Part B (beta sweep of DR, validation of the IPM, diffusivity
  checks, nonnegative-diffusivity experiment, experiment tables). See its `README.txt`.
- `merged-evidence/`: the evidence of Part C (scripts, conic and interval kernels, results, figures,
  verification records) and, in `sources/`, the proof sources of Sections A1–A2. See its `README.txt`.
- `overview/`: a four-page overview of the manuscript for applied mathematicians,
  `signed-diffusive-overview.tex` and `.pdf`. `make_overview_data.py` draws its Figure 1 (`geodesic_maps.pdf`) and
  writes `overview_macros.tex`; the other values come from the macro files of `dr-ipm-evidence/nonnegative-diffusivity/data/`.
  Build in that folder with `latexmk -pdf signed-diffusive-overview.tex`.
- `notes/`: the companion implementation notes `dr_geodesics/dr_geodesics.tex` (DR geodesics) and
  `jko_clarabel/jko_clarabel.tex` (the conic JKO solver), with their PDFs; build each in its folder.
- `relecture-writing-rules-2026-10-30.md` and `corrections-non-appliquees-2026-10-31.md`: the review of the
  earlier manuscript `merged.tex` against the writing rules (628 points, applied on 31 October 2026) and
  the 76 corrections not applied or applied in part, with reasons. `merged.tex` and the versions before
  and after this review are in the git history (last version: commit 05dff73).
- `PUBLIC`: a link to `../code`, where the evidence scripts find the solver code and the saved runs.
- `numerical_part_dr_ipm.tex`, `.pdf`: the earlier numerical report with DR and IPM only
  (65 pages); Part B of `final.tex` continues it.
- `numerical_part_rewrite.tex`, `.pdf`: the earlier report with the Newton–Krylov method (61 pages).

The Overleaf project of the paper holds the co-author's file `numerical part fx/merged.tex`, from which
`final.tex` was derived on 11 November 2026. The changes made to `final.tex` since then are not on
Overleaf.
