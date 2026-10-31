# The two interactive notebooks

- `OT-GEODESIC.ipynb`: signed diffusive geodesics, with **DR**, **IPM** or **NK**.
- `OT-JKO.ipynb`: arrival-frozen entropic JKO steps, with **IPM**, **DR** or **NK**.

Both notebooks are front ends to `../code/notebook/paper_notebook_tools.py` (panel, plots, movies).
The solver kernels are `proximal_dr_scaled.py`, `run_newton_benchmark_suite.py`, `jko_dr_scaled.py`,
`run_jko_sweep.py` and `experiment_jko_newton.py` in `../code/notebook/`, and `geodesic_clarabel.py`
and `jko_clarabel.py` in `../code/ipm_clarabel/`.

## Launch

```bash
python3 -m pip install -r ../code/notebook/requirements.txt
python3 -m jupyter lab OT-GEODESIC.ipynb OT-JKO.ipynb
```

Run All. The setup cell finds `../code` (the folder that contains `notebook/` and `ipm_clarabel/`); set
`PUBLIC` in the setup cell, or the environment variable `ANTIDIFFUSIVE_PUBLIC`, for another layout.
Run All displays the first saved result and starts no solve. The interactive panel needs an active
kernel with ipywidgets. Clarabel is also found in `~/.cache/pylib-clarabel` when it is not on the
Python path; nothing is installed automatically. mp4 movies need the `ffmpeg` program; without it,
movies are written as gif.

## The panel

- **Saved results**: the saved runs of `../code/results/` and `../code/ipm_clarabel/results/`, and every
  archive written by **Save this result**. A choice loads at once.
- **New solve**: solver, grid, data, and the parameters that the selected solver reads, with a
  description of each. For the geodesic with DR or IPM, **diffusivity** selects the problem: `signed` (the problem
  of the paper) or `nonnegative`, which adds the constraint $m\ge0$, that is $\kappa\ge0$ (Section A4.9 of the
  paper). The data include, besides the peaked, box and diffuse pairs of the paper, a pair in convex order:
  Gaussian profiles of standard deviations 0.10 ($\nu^0$) and 0.20 ($\nu^N$) with the same center, checked on the
  grid (`Convex order` in the Data list, `case='convex'`). `OT-GEODESIC.ipynb` also has an optional cell, *Nonnegative diffusivity*, that solves this problem
  with IPM, compares its action with the signed geodesic and writes its movie. A progress bar follows DR iterations (geodesic) and JKO steps. An interrupt of
  the kernel stops a DR geodesic or a JKO chain and keeps the iterate or the completed steps. The
  output that a solver prints goes to **Solver log**.
- **View**: a time slider; **Overview** (density profile, space–time density map, minimum over the
  nodes) or **Movie frame** (the three movie panels); logarithmic scale and its number of decades.
- **Movie**: format, frames per second, frame step and the rule of the diffusivity axis, then
  **Write movie**.

## Movies

Each frame has three panels: the density, its $\log_{10}$, and the signed diffusivity $\kappa$.
On a geodesic, frame $j$ is the time slab $j$, at $t=(j+1/2)/N$, with the midpoint density
$q^j=(\nu^j+\nu^{j+1})/2$ and $\kappa^j=m^j/(hq^j)$. In a JKO chain, frame $k$ is the level $t_k$, with
the arrival density $\nu^k$ and $\kappa^k=m^k/(\tau_k\nu^k)$; frame 0 is the initial density. The
momentum $m$ is the least-action momentum of a positive path, with $L=\partial_{xx}$; $\kappa$ is not
drawn where the density is below $10^{-10}$. All frames share their axes. The notebooks write movies
to `movies/` in this folder. From a script run in `../code/notebook/`:

```python
import paper_notebook_tools as paper
paper.configure()
result = paper.load_solution(next(iter(paper.saved_solutions("jko").values())))
info = paper.write_movie(result, directory="movies", fps=12, every=2)
print(info["path"], info["frames"])
```

`write_movie` never replaces a file. Its options: `fmt` (`mp4`, `gif`), `every`, `max_frames`
(gif: 120 by default), `kappa_limits` (`max`, `p98`, `frame` or a number), `vacuum` and `log_decades`.

## Outputs and interpretation

- A new result stays in memory until **Save this result**. The archive
  `../code/results/interactive/<kind>_<solver>_<UTC time>_<id>.npz` holds all profiles, time levels,
  solver settings and diagnostics. No existing file is replaced.
- The saved DR geodesics (`../code/results/drs_refine/geo_*.npz`) stopped at their cap of 60,000
  iterations, with final relative residuals from $2.2\cdot10^{-11}$ to $5.9\cdot10^{-9}$. Each stores
  the feasible path of the best checkpoint of its run (smallest action): a simplex projection mixed
  with the uniform density with weight $10^{-12}$. Their minimum $10^{-12}$ is this weight, not exact
  vacuum. The `diffusep` archive has smoothly periodized endpoints, which differ from the **Diffuse**
  data.
- The saved DR JKO run has $M=1024$ and 384 steps with all 385 levels; the saved IPM run has $M=1024$
  and the 48-step time grid.
- Gaps are floating-point duality gaps, not interval certificates, except the optional 133-bit
  interval bounds of IPM JKO steps.

The appendix *Interactive notebooks and implementation algorithms* of `../paper/merged.tex` gives the
algorithms, the parameters, the stopping tests, the floors, the repairs, the dual checks and the
fallback rules.

## Batch execution

```bash
python3 ../code/notebook/run_experiments.py --experiment all --results /tmp/notebook-results
```

The driver executes copies of both notebooks and extracts the figures of the cells *Without the panel*
as PNG files. It never edits the notebooks. Set `MAKE_MOVIE` or `RUN_COMPARISON` to `True` in a copy to
include a movie or a solver comparison.
