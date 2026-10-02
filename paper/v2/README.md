# Signed Diffusive Optimal Transport — draft v2

Self-contained source of the v2 manuscript. Build inside this directory:

```bash
latexmk -pdf V2.tex
```

(pdflatex + BibTeX through biblatex; no other file outside this directory is read).

## Contents

- `V2.tex` — master file (preamble, macros); inputs the files below.
- `abstract.tex`, `s1_intro.tex` … `s8_conclusion.tex`, `appA_jko.tex` (proof of the convergence of
  the scheme), `appB_code.tex` (code and stored results).
- `biblio-v2.bib` — bibliography.
- `figs/` — every figure of the paper:
  - `figV2_field.pdf`, `figV2_profiles.pdf`, `figV2_jkoflow.png`: `scripts/make_v2_figures.py`;
  - `figGEO_density.pdf`: `make_paper_figures.py` / `OT-GEODESIC.ipynb`;
  - `figJKO_sweep.png`, `figJKO_timegrid.png`: `OT-JKO.ipynb`;
  - `figJKO_profiles.pdf`, `figJKO_minimum.pdf`: `run_jko_sweep.py` / `OT-JKO.ipynb`

  (the last three sources are in `antidiffusive-optimal-transport/PUBLIC/notebook`).
- `scripts/` — the computations added for v2 (list in Appendix B, Table 15). They import the solver
  from `antidiffusive-optimal-transport/PUBLIC/notebook` and write to its `results/` directory.
- `review/` — the simulated review cycles: frozen snapshots of the manuscript (`V2_round*.pdf/.txt`),
  referee reports, author notes and responses.
- `V2.pdf` — the compiled manuscript.
