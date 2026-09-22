# The two notebooks of the paper

`OT-GEODESIC.ipynb` runs the six geodesic problems — three endpoint families in
the two metrics — solves each with the global–local Newton–Krylov method,
certifies it with the fixed-grid dual bracket, and produces the figures and the
sign-change statistics of the geodesic section. About three minutes on four
threads.

`OT-JKO.ipynb` runs the four DLSS data on the logarithmic time grid with one
certificate per step, measures the distance between the flows, compares three
time grids against a four-hundred-step reference, and shows the flow `m=16` and
the failure of the minimum principle. About five minutes.

Neither notebook uses external data files, and neither reimplements the solver:
both call the modules beside them.

| file | role |
|---|---|
| `geodesic_newton_cg.py` | the solver: positive model, preconditioner, conjugate gradient |
| `run_newton_benchmark_suite.py` | geodesic problems: endpoints, solve, dual certificate, Douglas–Rachford baseline |
| `run_jko_sweep.py` | the flow: one solve and one certificate per time node, on any prescribed time grid |
| `make_paper_figures.py` | the density, field and profile figures |
| `analysis_sign_changes.py` | the field at its sign changes and its distribution |
| `experiment_weighted_prec.py` | the preconditioner replaced by the exact block inverse |

Install the dependencies with:

```bash
python3 -m pip install -r requirements.txt
```

Each notebook begins with a configuration cell: grids, tolerances and the
endpoint families for the geodesics, the exponents and the time grid for the
flow. The results are written to `../results/geodesic_notebook/` and
`../results/jko_notebook/`.

To execute both notebooks and store executed copies and extracted figures in
`results/`:

```bash
python3 run_experiments.py
```

Run only one family with `--experiment geodesic` or `--experiment jko`.

The same computations without a notebook:

```bash
python3 run_newton_benchmark_suite.py --M 63 --N 64
python3 run_jko_sweep.py
```

The first writes the primal and dual traces to `../results/newton_suite/`, the
second one `.npz` per exponent and the two profile figures.
