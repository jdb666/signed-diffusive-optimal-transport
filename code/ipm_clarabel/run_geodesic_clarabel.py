#!/usr/bin/env python3
"""Solve one grid geodesic problem with Clarabel and compare it with the stored references.

Example (the six problems of the paper's Table "tab:newton"), timed on one P-core:

    export PYTHONPATH=/home/benamou/.cache/pylib-clarabel OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    for metric in diffusive w2; do for case in peaked creneau diffuse; do
        taskset -c 0 python3 run_geodesic_clarabel.py --metric $metric --case $case --M 63 --N 64 --repeat 5
    done; done

One JSON per run in results/geodesic_runs/, one .npz with the densities, the momenta, the dual
seed and the slack of the cone nu >= 0 (enough to recompute the bracket without solving again).
The record stores the CPU affinity of the process (taskset), the load average and the median and
spread of the wall times of the repeats.  The process measures its own peak resident memory, so
run one problem per process for the memory column.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import resource
import statistics
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

import geodesic_clarabel as gc  # noqa: E402

REF = gc.RESULTS
OUT = gc.HERE / "results" / "geodesic_runs"
CODE = {"diffusive": "DIFFUSIVE", "w2": "W2"}


def peak_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def cpu_model() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor()


def machine_state() -> dict:
    """Where and under which load the process runs (for the timing columns)."""
    aff = sorted(os.sched_getaffinity(0))
    return dict(cpu_affinity=aff, n_affinity=len(aff), cpu_model=cpu_model(),
                p_cores_only=all(c <= 15 for c in aff), loadavg=list(os.getloadavg()),
                OMP_NUM_THREADS=os.environ.get("OMP_NUM_THREADS"),
                MKL_NUM_THREADS=os.environ.get("MKL_NUM_THREADS"))


def timing_summary(runs: list) -> dict:
    """Median and spread of the wall times (setup + solve) of the repeats."""
    w = [r["wall_seconds"] for r in runs]
    s = [r["clarabel_solve_time"] for r in runs]
    out = dict(repeats=len(w), wall_median=statistics.median(w), wall_min=min(w), wall_max=max(w),
               solve_median=statistics.median(s))
    if len(w) >= 3:
        out["wall_median_after_first"] = statistics.median(w[1:])
    return out


def references(metric: str, case: str, M: int, N: int) -> dict:
    """Stored Newton-Krylov (newton_suite) and DR-S (dr_vs_nk) numbers, when they exist."""
    out = {}
    if (M, N) == (63, 64):
        summ = json.loads((REF / "newton_suite" / "summary.json").read_text())
        for r in summ["results"]:
            if r["metric"] == CODE[metric] and r["case"] == case:
                out.update(nk_value=r["upper_bound"], nk_lower_bound=r["lower_bound"],
                           nk_primal_seconds=r["primal_seconds"], nk_dual_seconds=r["dual_seconds"],
                           nk_outer=r["outer_iterations"], nk_threads=summ["threads"])
        out["nk_path"] = np.load(REF / "newton_suite" / f"{metric}_{case}.npz")["path"]
        drs = json.loads((REF / "dr_vs_nk" / "dr_vs_nk.json").read_text())
        op = "∂xx" if metric == "diffusive" else "−∂x"
        pair = {"creneau": "box"}.get(case, case)
        for r in drs["section2"]:
            if r["operator"] == op and r["pair"] == pair:
                out.update(drs_value=r["DR-S value"], drs_lower_bound=r["LB (DR-S seed)"],
                           drs_seconds_to_nk=r["DR-S s to NK value"],
                           drs_seconds_3000=r["DR-S s (3000 it.)"], drs_zero_values=r["DR-S zero nodes"])
        if case == "creneau":
            for r in drs["box_bounds"]:
                if r["operator"] == op:
                    out.update(drs_best_value=r["best DR-S value"],
                               strong_lower_bound=max(r["LB strong, NK seed"], r["LB strong, DR-S seed"]))
        paths = np.load(REF / "dr_vs_nk" / "paths_M63.npz")
        out["drs_path"] = paths[f"{CODE[metric]}_{case}_DRS"]
    if metric == "diffusive" and N == 64 and case in ("peaked", "diffuse"):
        # The paper's Table tab:space-refine (Newton-Krylov, refinement settings).
        for r in json.loads((REF / "refinement_v2" / "space_refine_v2.json").read_text()):
            if r["case"] == case and r["M"] == M:
                out.update(space_nk_value=r["upper"], space_nk_lower=r["lower"],
                           space_nk_primal_seconds=r["primal_seconds"],
                           space_nk_dual_seconds=r["dual_seconds"], space_nk_outer=r["outer"],
                           space_nk_capped=r["capped"], space_nk_min_density=r["interior_minimum"])
                ref_path = REF / "refinement_v2" / f"diffusive_{case}_M{M}.npz"
                if ref_path.exists():
                    out["space_nk_path"] = np.load(ref_path)["path"]
    if metric == "diffusive" and M == 63 and case in ("peaked", "diffuse"):
        # The paper's Table tab:time-refine (Newton-Krylov, refinement settings, 4 threads).
        tc = json.loads((REF / "time_convergence_v3" / "time_convergence.json").read_text())
        for r in tc["results"]:
            if r["case"] == case and r["N"] == N:
                out.update(time_nk_value=r["upper_bound"], time_nk_lower=r["lower_bound"],
                           time_nk_primal_seconds=r["primal_seconds"],
                           time_nk_dual_seconds=r["dual_seconds"], time_nk_outer=r["outer_iterations"],
                           time_nk_capped=r["capped"], time_nk_threads=tc["threads"])
    if metric == "diffusive" and N == 64 and case in ("peaked", "diffuse") and M in (63, 127, 255):
        drs = json.loads((REF / "dr_vs_nk" / "dr_vs_nk.json").read_text())
        for r in drs["refinement"]:
            if r["pair"] == case and int(r["M"]) == M:
                out.update(refine_nk_value=r["NK value (stored)"], refine_nk_lower=r["LB NK (stored)"],
                           refine_drs_value=r["DR-S value"], refine_drs_lower=r["LB DR-S"],
                           refine_nk_seconds_8thr=r["NK primal s (8 thr.)"],
                           refine_drs_seconds_to_nk=r["DR-S s to NK value"],
                           refine_drs_seconds_3000=r["DR-S s (3000 it.)"])
    return out


def distance(path: np.ndarray, ref: np.ndarray, dx: float) -> dict:
    a, b = path[1:-1], ref[1:-1]
    return dict(max_abs=float(np.max(np.abs(a - b))),
                rel_l1=float(np.sum(np.abs(a - b)) / np.sum(np.abs(b))),
                max_l1_per_density=float(np.max(np.sum(np.abs(a - b), axis=1) * dx)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--metric", choices=("diffusive", "w2"), default="diffusive")
    ap.add_argument("--case", choices=("peaked", "creneau", "diffuse"), default="peaked")
    ap.add_argument("--M", type=int, default=63)
    ap.add_argument("--N", type=int, default=64)
    ap.add_argument("--cushion", type=float, default=1.0e-2)
    ap.add_argument("--form", choices=("C", "L"), default="C")
    ap.add_argument("--relaxed", action="store_true", help="drop nu >= 0 (only omega >= 0)")
    ap.add_argument("--tol", type=float, default=1.0e-10)
    ap.add_argument("--method", default="qdldl")
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--max-iter", type=int, default=400)
    ap.add_argument("--repeat", type=int, default=2)
    ap.add_argument("--polish", action="store_true", help="also run the smoothed dual stages")
    ap.add_argument("--equilibrate", action="store_true", help="Clarabel's Ruiz equilibration (off by default)")
    ap.add_argument("--time-limit", type=float, default=540.0)
    ap.add_argument("--extra", default="", help="JSON dict of further Clarabel settings")
    ap.add_argument("--tag", default="")
    args = ap.parse_args()

    state_start = machine_state()
    mem_start = peak_mb()
    gc._ref()
    mem_imports = peak_mb()
    prob = gc.build(args.metric, args.case, args.M, args.N, args.cushion, form=args.form,
                    nonneg=not args.relaxed)
    mem_built = peak_mb()
    extra = json.loads(args.extra) if args.extra else {}
    runs = []
    res = None
    for _ in range(args.repeat):
        r = gc.solve(prob, tol=args.tol, method=args.method, threads=args.threads,
                     max_iter=args.max_iter, time_limit=args.time_limit, equilibrate=args.equilibrate,
                     **extra)
        runs.append({k: r[k] for k in ("status", "iterations", "setup_seconds", "solve_seconds",
                                       "wall_seconds", "clarabel_solve_time")})
        if res is None:
            res = r
        else:
            del r
    mem_solved = peak_mb()
    ana, u, path_f = gc.analyse(prob, res, polish=args.polish)
    ref = references(args.metric, args.case, args.M, args.N)

    record = dict(
        metric=args.metric, case=args.case, M=args.M, N=args.N, cushion=args.cushion,
        form=args.form, nonneg=not args.relaxed, tol=args.tol, method=args.method,
        equilibrate=args.equilibrate, extra_settings=extra,
        threads=args.threads, n_variables=prob["n"], n_rows=int(prob["A"].shape[0]),
        nnzA=int(prob["A"].nnz), build_seconds=prob["build_seconds"],
        runs=runs, timing=timing_summary(runs), status=res["status"], iterations=res["iterations"],
        clarabel=dict((k, res[k]) for k in ("obj_primal", "obj_dual", "r_prim", "r_dual", "gap_abs",
                                             "gap_rel", "mu", "res_primal", "res_dual", "linsolver",
                                             "threads", "nnzA", "nnzL")),
        analysis=ana,
        memory_mb=dict(start=mem_start, after_imports=mem_imports, after_build=mem_built,
                       peak=mem_solved),
        machine=dict(start=state_start, end=machine_state()),
        code_version="upper bound v2: min over clip, uniform/linear mixtures (eps search), slack",
    )
    ref_scalars = {k: v for k, v in ref.items() if not isinstance(v, np.ndarray)}
    record["references"] = ref_scalars
    if not args.relaxed:
        value = ana["J_upper"]
        for key in ("nk_value", "drs_value", "drs_best_value", "refine_nk_value", "refine_drs_value",
                    "space_nk_value", "time_nk_value"):
            if key in ref:
                record[f"rel_diff_{key}"] = (value - ref[key]) / ref[key]
        for key in ("nk_lower_bound", "drs_lower_bound", "strong_lower_bound", "refine_nk_lower",
                    "refine_drs_lower", "space_nk_lower", "time_nk_lower"):
            if key in ref:
                record[f"D_hard_minus_{key}_rel"] = (ana["D_hard"] - ref[key]) / value
    if "nk_path" in ref:
        record["distance_to_nk"] = distance(u["path"], ref["nk_path"], prob["dx"])
        record["distance_to_drs"] = distance(u["path"], ref["drs_path"], prob["dx"])
        record["nk_min_density"] = float(ref["nk_path"][1:-1].min())
        # The stored DR-S paths floor their exact zeros at 1e-12 (then renormalized): use < 1e-10.
        zero = ref["drs_path"][1:-1] < 1.0e-10
        small = u["path"][1:-1] < 1.0e-6
        record["drs_zero_values"] = int(zero.sum())
        record["drs_zero_set_clarabel_max"] = float(u["path"][1:-1][zero].max()) if zero.any() else None
        record["clarabel_below_1e-6_and_drs_zero"] = int((zero & small).sum())
        record["clarabel_below_1e-6_not_drs_zero_max_drs"] = (
            float(ref["drs_path"][1:-1][small & ~zero].max()) if (small & ~zero).any() else None)
        record["J_reference_of_drs_path"] = gc.reference_value(gc.clip_path(ref["drs_path"], prob["dx"]), args.metric)
        record["J_reference_of_nk_path"] = gc.reference_value(ref["nk_path"], args.metric)
    if "space_nk_path" in ref:
        record["distance_to_space_nk"] = distance(u["path"], ref["space_nk_path"], prob["dx"])

    OUT.mkdir(parents=True, exist_ok=True)
    stem = f"{args.metric}_{args.case}_M{args.M}_N{args.N}_{args.method}{args.threads}_{args.form}"
    stem += ("_relaxed" if args.relaxed else "") + ("_equil" if args.equilibrate else "")
    stem += (f"_tol{args.tol:.0e}" if args.tol != 1e-10 else "")
    stem += (f"_cushion{args.cushion:.0e}" if args.cushion != 1e-2 else "")
    stem += (f"_{args.tag}" if args.tag else "")
    (OUT / f"{stem}.json").write_text(json.dumps(record, indent=1) + "\n")
    np.savez_compressed(OUT / f"{stem}.npz", path=u["path"], mu=u["mu"], psi=u["psi"],
                        slack=(u["slack"] if u["slack"] is not None else np.zeros(0)),
                        upper_bound_path=path_f)
    a = record["analysis"]
    tm = record["timing"]
    head = (f"{stem}: {res['status']} it={res['iterations']} wall median {tm['wall_median']:.3f} s "
            f"[{tm['wall_min']:.3f}, {tm['wall_max']:.3f}] x{tm['repeats']} cpus={state_start['cpu_affinity']} ")
    if args.relaxed:
        body = (f"G_clarabel={a['G_clarabel']:.12e} J_relaxed_path={a['J_relaxed_path']:.12e} "
                f"min nu={a['min_nu']:.2e} (no bracket: relaxed problem)")
    else:
        body = (f"J={a['J_upper']:.13e} D={a['D_hard']:.13e} rel.bracket={a['bracket_rel']:.3e} "
                f"({a['J_choice']}) min nu={a['min_nu']:.2e} peak={mem_solved:.0f}MB nnzL={res['nnzL']}"
                + (f" relNK={record['rel_diff_nk_value']:.3e}" if 'rel_diff_nk_value' in record else ""))
    print(head + body, flush=True)


if __name__ == "__main__":
    main()
