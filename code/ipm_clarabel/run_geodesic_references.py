#!/usr/bin/env python3
"""Re-time Newton-Krylov (NK), DR-S and Clarabel on one M=63, N=64 problem, in one pinned process.

Purpose: compare the three methods under the same conditions (same core, same thread count, same
session) and at stated accuracies.  Nothing outside ipm_clarabel is written; the reference code
in ../notebook is only imported.

    export PYTHONPATH=/home/benamou/.cache/pylib-clarabel OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    taskset -c 0 python3 run_geodesic_references.py --metric diffusive --case peaked

Methods (settings of the paper):
  * NK: run_newton_benchmark_suite.solve_case with the Table tab:newton settings (newton_maxit 160,
    cg_maxit 400, gtol 1e-8, dual_maxit 500), torch on --threads threads.  primal_seconds is the
    Newton solve, dual_seconds the paper's certificate.
  * DR-S: proximal_dr_scaled.ScaledDouglasRachford(beta 1e6, prox_scale 1, clip), 3000 iterations,
    checkpoint every 100, from the linear interpolation of the endpoints (Appendix C.8 settings),
    then proximal_dr_scaled.certify with the default schedule.  Option --prox-solver selects the scalar
    proximal solver: newton18 (default; 18 Newton iterations, the solver of the reported runs, Algorithm I.3
    of the paper) or checked (Algorithm I.4; the output file name then ends with _checked).
  * Clarabel: geodesic_clarabel with qdldl on one thread at tol 1e-4, 1e-6, 1e-8, 1e-10.

Accuracy.  The accuracy of a value V is measured against D_star, the best rigorous lower bound
we have (the Clarabel run at tol 1e-12, or the best D of this script): err(V) = (V - D_star)/D_star
>= (V - G_*)/G_*.  "Time to accuracy tau" is the first checkpoint time at which DR-S's best value
satisfies err <= tau; for Clarabel it is the time of the loosest tolerance whose J satisfies it.
Writes results/geodesic_references/<metric>_<case>.json.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import math
import os
import statistics
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

import geodesic_clarabel as gc  # noqa: E402
from run_geodesic_clarabel import machine_state  # noqa: E402

OUT = gc.HERE / "results" / "geodesic_references"
RUNS = gc.HERE / "results" / "geodesic_runs"
CODE = {"diffusive": "DIFFUSIVE", "w2": "W2"}
TAUS = (1e-4, 1e-6, 1e-8)


def best_lower_bound(metric: str, case: str) -> tuple[float, str]:
    """Largest stored rigorous D (new-format records only)."""
    best, src = -math.inf, None
    for f in RUNS.glob(f"{metric}_{case}_M63_N64_qdldl1_C*.json"):
        r = json.loads(f.read_text())
        if not r.get("nonneg", True) or r.get("cushion", 1e-2) != 1e-2:
            continue
        D = r["analysis"].get("D_hard")
        if D is not None and D > best:
            best, src = D, f.name
    return best, src


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--metric", choices=("diffusive", "w2"), required=True)
    ap.add_argument("--case", choices=("peaked", "creneau", "diffuse"), required=True)
    ap.add_argument("--threads", type=int, default=1, help="torch threads for NK and DR-S")
    ap.add_argument("--repeat", type=int, default=3, help="repeats of each Clarabel solve")
    ap.add_argument("--skip-nk", action="store_true")
    ap.add_argument("--prox-solver", choices=("newton18", "checked"), default="newton18",
                    help="scalar proximal solver of DR-S: newton18 (reported runs) or checked")
    args = ap.parse_args()
    torch, rs, pds = gc._ref()
    torch.set_num_threads(args.threads)
    metric, case, code = args.metric, args.case, CODE[args.metric]
    M, N = 63, 64
    dx, h = 1.0 / M, 1.0 / N
    rec = dict(metric=metric, case=case, M=M, N=N, torch_threads=args.threads,
               machine_start=machine_state())

    # ---- Clarabel tolerance sweep (one thread, qdldl)
    prob = gc.build(metric, case, M, N)
    clar = []
    for tol in (1e-4, 1e-6, 1e-8, 1e-10):
        walls, res = [], None
        for _ in range(args.repeat):
            r = gc.solve(prob, tol=tol)
            walls.append(r["wall_seconds"])
            res = r
        a, _, _ = gc.analyse(prob, res, precision_check=False)
        clar.append(dict(tol=tol, status=res["status"], iterations=res["iterations"],
                         wall_median=statistics.median(walls), wall_min=min(walls), wall_max=max(walls),
                         J=a["J_upper"], D=a["D_hard"], bracket_rel=a["bracket_rel"]))
        print(f"clarabel tol {tol:.0e}: {res['status']} it={res['iterations']} "
              f"{statistics.median(walls):.3f} s J={a['J_upper']:.12e} bracket {a['bracket_rel']:.2e}", flush=True)
    rec["clarabel"] = clar

    # ---- DR-S
    symbol = rs.spatial_symbol(code, M, dx)
    grid = torch.arange(M, dtype=rs.DTYPE) * dx
    nu_in, nu_fin = rs.endpoints(case, grid, dx, 1e-2)
    t = torch.linspace(0.0, 1.0, N + 1, dtype=rs.DTYPE)[1:N, None]
    init = torch.cat([nu_in[None], (1 - t) * nu_in + t * nu_fin, nu_fin[None]], dim=0)
    t0 = time.perf_counter()
    drs = pds.ScaledDouglasRachford(init, symbol, h, dx, 1e6, 1.0, True,
                                    prox_solver=args.prox_solver).run(3000, checkpoint_every=100)
    drs_wall = time.perf_counter() - t0
    t0 = time.perf_counter()
    lb_drs, _ = pds.certify(drs.feasible_path, symbol, code, h, dx)
    drs_cert = time.perf_counter() - t0
    rec["drs"] = dict(prox_solver=args.prox_solver, seconds_3000=drs.seconds, wall_3000=drs_wall,
                      best_value=drs.best_action,
                      certificate_seconds=drs_cert, lower_bound=lb_drs,
                      bracket_own=(drs.best_action - lb_drs) / drs.best_action,
                      trace=[dict(iteration=r["iteration"], elapsed=r["elapsed"], best_action=r["best_action"])
                             for r in drs.trace])
    print(f"DR-S: 3000 it {drs.seconds:.2f} s best {drs.best_action:.12e} cert {drs_cert:.2f} s "
          f"LB {lb_drs:.12e}", flush=True)

    # ---- NK
    if not args.skip_nk:
        nk_args = argparse.Namespace(M=M, N=N, cushion=1e-2, newton_maxit=160, cg_maxit=400,
                                     gtol_normalized=1e-8 * 64 * 63, dual_maxit=500, proximal_maxit=0,
                                     proximal_checkpoint=100, threads=args.threads)
        torch.set_default_dtype(rs.DTYPE)
        with contextlib.redirect_stdout(io.StringIO()):
            nk = rs.solve_case(code, case, nk_args)
        rec["nk"] = {k: v for k, v in nk.items() if isinstance(v, (int, float, str, bool))}
        print(f"NK: primal {nk['primal_seconds']:.2f} s value {nk['upper_bound']:.12e} "
              f"cert {nk['dual_seconds']:.2f} s LB {nk['lower_bound']:.12e}", flush=True)

    # ---- accuracies against the best rigorous lower bound
    D_star, src = best_lower_bound(metric, case)
    D_star = max([D_star, lb_drs] + [c["D"] for c in clar] + ([rec["nk"]["lower_bound"]] if "nk" in rec else []))
    rec["D_star"], rec["D_star_source"] = D_star, src
    err = lambda v: (v - D_star) / D_star
    for c in clar:
        c["err"] = err(c["J"])
    rec["drs"]["err_best"] = err(drs.best_action)
    if "nk" in rec:
        rec["nk"]["err_value"] = err(rec["nk"]["upper_bound"])
        nk_val = rec["nk"]["upper_bound"]
    else:
        nk_val = None
    def first(trace, pred):
        for r in trace:
            if pred(r["best_action"]):
                return r["elapsed"], r["iteration"]
        return None, None
    acc = {}
    for tau in TAUS:
        t_d, it_d = first(rec["drs"]["trace"], lambda v: err(v) <= tau)
        ok = [c for c in clar if c["err"] <= tau]
        acc[f"{tau:.0e}"] = dict(drs_seconds=t_d, drs_iterations=it_d,
                                 clarabel_seconds=(ok[0]["wall_median"] if ok else None),
                                 clarabel_tol=(ok[0]["tol"] if ok else None))
    if nk_val is not None:
        t_d, it_d = first(rec["drs"]["trace"], lambda v: v <= nk_val)
        ok = [c for c in clar if c["J"] <= nk_val]
        acc["nk_value"] = dict(tau=err(nk_val), drs_seconds=t_d, drs_iterations=it_d,
                               clarabel_seconds=(ok[0]["wall_median"] if ok else None),
                               clarabel_tol=(ok[0]["tol"] if ok else None))
    rec["time_to_accuracy"] = acc
    rec["machine_end"] = machine_state()
    OUT.mkdir(parents=True, exist_ok=True)
    suffix = "" if args.prox_solver == "newton18" else f"_{args.prox_solver}"
    (OUT / f"{metric}_{case}_threads{args.threads}{suffix}.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(acc), flush=True)


if __name__ == "__main__":
    main()
