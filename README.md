# Signed Diffusive Optimal Transport: Discrete Geodesics and Gradient Flows

Aymeric Baradat, Jean-David Benamou, François-Xavier Vialard.

The manuscript and the code that produces every number and figure in it.

The metric is the diffusive transport distance of Matthes, Rott and Schlichting:
the continuity equation is `d_t rho = d_xx m`, the flux is `-d_x m`, and with
`m = rho kappa` the field `kappa` is a signed diffusion coefficient. The paper
discretizes the corresponding action in time and space, proves Γ-convergence of
the time-discrete functional, and solves the discrete problems with a
global–local Newton–Krylov method in exponential coordinates, each run bracketed
by a dual certificate.

## Layout

| | |
|---|---|
| `paper/` | the LaTeX sources, the figures and `Main.pdf` |
| `paper/v2/` | the self-contained v2 draft (`V2.tex`, `V2.pdf`), its round-1 review, and two notes: `dr_note/` (why Douglas–Rachford is slow on diffusive geodesics) and `jko_ipm_note/` (the JKO steps with an interior-point method, Clarabel) |
| `code/` | the solver, the drivers and the two notebooks |

## The paper

```bash
cd paper
latexmk -pdf Main.tex
```

`Main.pdf` is committed, so the build is only needed after an edit.

## The code

```bash
cd code
python3 -m pip install -r requirements.txt
jupyter notebook OT-GEODESIC.ipynb     # the six geodesic problems, about 3 min
jupyter notebook OT-JKO.ipynb          # the four DLSS flows, about 5 min
```

The same computations without a notebook:

```bash
python3 run_newton_benchmark_suite.py --M 63 --N 64
python3 run_jko_sweep.py
```

Both notebooks write their paths, flows and figures to `results/`. Appendix A of
the paper says which table or figure comes from which cell or command, what the
options change, and how to read a run. `code/README.md` lists the files.

Requirements: Python 3.10, PyTorch (CPU is enough), NumPy, Matplotlib, Jupyter.
The reported runs use four threads and double precision throughout.
