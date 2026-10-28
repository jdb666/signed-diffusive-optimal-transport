# Code

The solvers, drivers and saved runs of the manuscript, in the layout of the former package `PUBLIC`
(the notebooks and `paper_notebook_tools.py` find it as the folder that contains `notebook/` and
`ipm_clarabel/`). `CONVENTIONS.md` fixes the grid, mass, action and Fourier conventions; read it
before changing a formula or a reported value.

```bash
python3 -m pip install -r notebook/requirements.txt    # Clarabel 0.11.1; Python 3.10 was used
```

## `notebook/`: Douglas–Rachford and Newton–Krylov solvers, drivers, interface

| module | role |
|---|---|
| `paper_notebook_tools.py` | interface of the two notebooks: solver wrappers `run_geodesic` and `run_jko`, saved runs, plots, movies (`write_movie`), the panel |
| `proximal_dr_scaled.py` | Douglas–Rachford splitting of the grid geodesic problem in a rescaled metric |
| `checked_prox.py` | checked perspective proximal maps (binary64 residual checks, not interval bounds) |
| `proximal_dr_baseline.py` | Douglas–Rachford baseline for the lifted dynamic transport problem |
| `jko_dr_scaled.py` | one step of the DLSS (JKO) scheme, and whole flows, by the rescaled Douglas–Rachford splitting |
| `drs_refine.py`, `run_drs_refine.py` | refinement studies with the rescaled DR (geodesics and DLSS flows); results in `results/drs_refine/` |
| `run_jko_sweep.py` | DLSS/JKO flows for the data of Matthes et al., one run per exponent; shared grid and operator `build` |
| `run_newton_benchmark_suite.py` | Newton benchmark suite; also the shared Fourier symbols (`spatial_symbol`) and endpoints |
| `geodesic_newton_cg.py`, `geodesic_operator_lbfgs.py` | Newton-CG and operator-initialized L-BFGS for the flux-eliminated logit geodesic action (legacy NK) |
| `experiment_jko_newton.py`, `experiment_weighted_prec.py` | Newton–Krylov for one DLSS step; cushion sweep with the weighted block preconditioner |
| `run_refinement.py`, `run_time_convergence.py`, `analyse_time_convergence.py` | refinement studies of the geodesic value and their tables and figures |
| `make_paper_figures.py`, `analysis_sign_changes.py` | figures of densities and of the field m/(h q); sign changes of the field |
| `run_experiments.py` | executes copies of the two notebooks of `../notebooks/` and extracts their figures |
| `DR-S.ipynb`, `DLSS-DR-S.ipynb`, `DR-S-refinement.ipynb`, `DR-vs-NK.ipynb` | earlier study notebooks, stored with their outputs and HTML exports |

## `ipm_clarabel/`: conic interior-point solvers

| module | role |
|---|---|
| `geodesic_clarabel.py` | the grid geodesic problem as a second-order cone program, solved by Clarabel |
| `jko_clarabel.py` | one DLSS (JKO) step as a conic program, with the fallback chain and the high-precision certificate |
| `verify_*`, `crosscheck_cvxpy.py`, `jko_cvxpy_check.py`, `jko_operator_check.py` | independent checks of the formulations and of the results (CVXPY models, reference operators) |
| `run_geodesic_*`, `jko_*` studies | the runs behind the IPM tables: flows, per-step accuracy, robustness, scaling, timings, vacuum survey, dip study |
| `make_geodesic_tables.py`, `make_vacuum_tables.py`, `jko_figures.py` | tables and figures from the stored results |

## Saved runs

`results/` holds the runs of the drivers above (one folder per study); `ipm_clarabel/results/` holds
the IPM runs. The notebooks read `results/drs_refine/geo_*.npz`, `results/interactive/` and
`ipm_clarabel/results/jko_chain_big_M1024.npz`; the evidence scripts of `../paper/` read further folders.

## Sign conventions

The Torch solvers use the momentum sign of $-L$; `paper_notebook_tools.py` stores momenta and
diffusivities with $L=\partial_{xx}$. The IPM geodesic needs an odd number $M$ of space nodes, and the
Wasserstein symbol of `run_newton_benchmark_suite.spatial_symbol` needs an odd $M$ as well.
