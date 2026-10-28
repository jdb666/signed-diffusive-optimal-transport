# Interior-point method (Clarabel) for the grid problems

Tests of the interior-point solver Clarabel on the two grid problems of the v2 draft, and the study of whether
the DLSS flow can vanish at a point. The write-up is the note `jko_ipm_note/jko_clarabel.pdf` in
`jdb666/signed-diffusive-optimal-transport`, folder `paper/v2/`.

## Requirements

```bash
python3 -m pip install --target ~/.cache/pylib-clarabel clarabel==0.11.1 cvxpy==1.7.5
export PYTHONPATH=~/.cache/pylib-clarabel      # every script below needs it
```

`mpmath` (interval certificate), numpy, scipy, torch and matplotlib are taken from the system Python. The
scripts import the reference code from `../notebook/`.

## Contents

| file | role |
|---|---|
| `geodesic_clarabel.py`, `run_geodesic_clarabel.py`, `run_geodesic_six.sh` | the geodesic problem as a second-order cone program, the six problems, scaling runs |
| `crosscheck_cvxpy.py`, `make_geodesic_tables.py`, `verify_geodesic_*.py` | cross-check with CVXPY and SCS, tables, the two reviews |
| `jko_clarabel.py` | one JKO step with the entropy (exponential cones): the conic program, the list of variants, the acceptance on the certificate, the interval-arithmetic certificate, the flow |
| `jko_per_step.py`, `jko_flows.py`, `jko_timing.py`, `jko_chain_check.py`, `jko_robustness.py`, `jko_variants.py`, `jko_scaling.py`, `jko_flows_refined.py` | the numbers of Section 5 of the note |
| `jko_certificate.py`, `jko_operator_check.py`, `jko_cvxpy_check.py`, `jko_power.py`, `verify_jko_*.py` | certificate, operator, cross-checks, power entropies, the two reviews |
| `jko_dip_study.py`, `jko_vacuum_survey.py`, `jko_inner_problem.py` | the vanishing question: Section 6 and Appendix C of the note |
| `jko_figures.py`, `make_vacuum_tables.py` | the figures and the tables of the note (written into the note's folder) |
| `results/` | raw results (`.json`); `results/workflow/` holds the summaries of the agents that built and reviewed the code |

Appendix B of the note lists the command behind each table and figure. Pin timed runs to one core
(`taskset -c 8`); on this machine the P-cores are the logical CPUs 0-15.

## Not committed

The `.npz` files (curves, profiles, densities) are excluded by the repository's `.gitignore`. Rerun the
corresponding script to regenerate them before `jko_figures.py`, `make_vacuum_tables.py` or the stress checks.
The reference results that the scripts read in `../results/` (Newton–Krylov and DR-S runs) are not
committed either.
