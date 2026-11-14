# Martingale and signed diffusive optimal transport: geodesics and gradient flows

Aymeric Baradat, Jean-David Benamou, François-Xavier Vialard.

The manuscript *Martingale and signed diffusive optimal transport: geodesics and gradient flows*
(November 2026), its numerical evidence, the two interactive notebooks and the solver
code. Everything needed to build the manuscript, run the notebooks and rerun the evidence scripts is
in this directory.

## Layout

| path | content |
|---|---|
| `paper/final.tex`, `paper/final.pdf` | the manuscript |
| `paper/figures/` | links to the six figures of the evidence folders read by the manuscript, and two pgfplots data files |
| `paper/audit-theory-2026-11-13.md` | the audit of the theorems and proofs of the manuscript (13 November 2026) |
| `paper/dr-ipm-evidence/` | evidence of Part B (Douglas–Rachford and interior-point solvers): scripts, figures, data, verification records |
| `paper/merged-evidence/` | evidence of Part C (time refinement of geodesics and of modified JKO flows) and the proof sources of Sections A1–A2 |
| `paper/notes/` | the two companion implementation notes: DR geodesics (`dr_geodesics/`) and the conic JKO solver (`jko_clarabel/`) |
| `paper/numerical_part_dr_ipm.*`, `paper/numerical_part_rewrite.*` | the earlier numerical reports: DR and IPM (65 pages); with Newton–Krylov (61 pages) |
| `paper/PUBLIC` | a link to `code/`, used by the evidence scripts |
| `notebooks/` | the interactive notebooks `OT-GEODESIC.ipynb` (geodesics) and `OT-JKO.ipynb` (entropic JKO steps) |
| `movies/` | movies of the simulations (density, $\log_{10}$ density, signed diffusivity), with stills, the runs of the new solves and a README; made by `code/notebook/make_movies.py` |
| `code/notebook/` | DR and Newton–Krylov solvers, drivers, `paper_notebook_tools.py` (panel, plots, movies), the earlier study notebooks |
| `code/ipm_clarabel/` | the conic interior-point solvers (Clarabel) and their independent checks |
| `code/results/`, `code/ipm_clarabel/results/` | saved runs, read by the notebooks and by the evidence scripts |
| `code/CONVENTIONS.md` | the grid, mass, action and Fourier conventions of the code |
| `AGENTS.md`, `CLAUDE.md` | instructions for AI assistants (Codex reads `AGENTS.md`, Claude Code reads `CLAUDE.md`) |
| `RESEARCH_CONTEXT.md` | the dated record of the research decisions, runs and checks |
| `writing-rules.md` | the author's writing rules |

## Build the manuscript

```bash
cd paper
latexmk -pdf -interaction=nonstopmode final.tex
```

pdfLaTeX with standard packages; the bibliography is in the source. The manuscript reads six figures
from the two evidence folders, through the links in `paper/figures/`; all other plots are drawn by pgfplots from coordinates in the source and in the two data files of
`paper/figures/`.

## Run the notebooks

```bash
python3 -m pip install -r code/notebook/requirements.txt
cd notebooks
python3 -m jupyter lab OT-GEODESIC.ipynb OT-JKO.ipynb
```

Run All. Each notebook displays a saved run and starts no solve; its panel computes new solves and
writes movies of the density, its logarithm and the signed diffusivity. `notebooks/README.md`
describes the panel. mp4 movies need the `ffmpeg` program.

## Rerun the evidence

`paper/dr-ipm-evidence/README.txt` and `paper/merged-evidence/README.txt` give the commands, the
software versions and the checks of each study. The scripts find the solver code through the link
`paper/PUBLIC`.

## Origin

Assembled on 28 October 2026 from the working folders `antidiffusive-paper/numerical-rewrite`
(manuscript and evidence) and `antidiffusive-optimal-transport/PUBLIC` (code, notebooks, saved runs),
and on 29 October 2026 from `antidiffusive-paper/v2` (the two companion notes). Since 29 October 2026 this
repository is the working copy: the manuscript gives every path relative to its root, and the folders
above are no longer updated.
The rest of the v2 draft, the executed copies of the earlier certified notebooks and the compilation bundle
`merged-bundle.zip` are not included. Earlier commits of this repository hold the September
versions of the paper (`paper/Main.tex`) and of the v2 draft.
