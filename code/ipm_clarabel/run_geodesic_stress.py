#!/usr/bin/env python3
"""Stress cases of the Clarabel geodesic solver, with the vacuum-safe upper bound (v2).

    export PYTHONPATH=/home/benamou/.cache/pylib-clarabel OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    taskset -c 16-23 python3 run_geodesic_stress.py vacuum      # untimed: E-cores

Subcommands (each adds or replaces its rows in results/geodesic_stress.json):
  vacuum   cushion 1e-2, 1e-4, 1e-6, 0 for the -d_x box, the d_xx box and the d_xx peaked pair
           (the reviewer's cases), M=63, N=64, tol 1e-10.  For each run: the old upper bound
           (x clipped at 0, rescaled, reference reduced_action with its clamp omega >= 1e-14),
           the clip without clamp (+inf if a midpoint vanishes), the slack path, the two
           mixtures with their best eps, and the final bracket.
  robust   the -d_x box at cushion 0 and 1e-6 with other Clarabel settings (static
           regularization, tight iterative refinement, equilibration), and the setting that works
           best there applied to the six standard problems.
  tol      tol 1e-13 and 1e-14 on d_xx diffuse, d_xx box, -d_x box (the reviewer's cases).
  longN    d_xx peaked, M=63, N = 512 and 1024: tol 1e-10, and the scaled tol 1e-10 * 64/N.
  m1023    the reviewer's M=1023, N=64 solution (results/verify_geodesic_stress_M1023_faer12.npz,
           faer on 12 threads, not solved again): bracket recomputed with the v2 upper bound.
Timings in this file are informative only (E-cores, unpinned within 16-23).
"""

from __future__ import annotations

import argparse
import json
import math
import time
import warnings

warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

import geodesic_clarabel as gc  # noqa: E402
from run_geodesic_clarabel import machine_state  # noqa: E402

OUT = gc.HERE / "results" / "geodesic_stress.json"
IR = dict(iterative_refinement_reltol=1e-14, iterative_refinement_abstol=1e-14,
          iterative_refinement_max_iter=50)
ROBUST = dict(equilibrate=True, static_regularization_constant=1e-7, **IR)


def one(name, metric, case, M=63, N=64, cushion=1e-2, tol=1e-10, method="qdldl", threads=1, **kw):
    prob = gc.build(metric, case, M, N, cushion)
    t0 = time.perf_counter()
    res = gc.solve(prob, tol=tol, method=method, threads=threads, **kw)
    wall = time.perf_counter() - t0
    a, u, pub = gc.analyse(prob, res)
    J_old = gc.reference_value(gc.clip_path(u["path"], prob["dx"]), metric)
    D = a["D_hard"]
    br = lambda J: None if J is None or not math.isfinite(J) else (J - D) / J
    row = dict(name=name, metric=metric, case=case, M=M, N=N, cushion=cushion, tol=tol,
               settings={k: v for k, v in kw.items()}, method=method, threads=threads,
               status=res["status"], iterations=res["iterations"], wall_seconds=wall,
               r_prim=res["r_prim"], r_dual=res["r_dual"], gap_rel=res["gap_rel"],
               min_x_nu=a["min_nu"], count_negative=a["count_negative"],
               zero_midpoints_after_clip=a["zero_midpoints_after_clip"],
               J_old_clip_reference_code=J_old, bracket_old=br(J_old),
               bracket_clip=br(a["J_candidates"]["clip"]["J"]),
               bracket_slack=br(a["J_candidates"].get("slack", {}).get("J")),
               bracket_mix_uniform=br(a["J_candidates"]["mix_uniform"]["J"]),
               bracket_mix_linear=br(a["J_candidates"].get("mix_linear", {}).get("J")),
               mix_best_e=a.get("mix_best_e"), J_choice=a["J_choice"],
               J_upper=a["J_upper"], D_hard=D, bracket_rel=a["bracket_rel"],
               omega_min_upper_path=a["omega_min_upper_path"],
               J_upper_minus_reference_rel=a["J_upper_minus_reference_rel"],
               long_double=a.get("long_double"), mass_dev_raw=a["mass_dev_raw"],
               rescale_factor_dev=a["rescale_factor_dev"], clip_change_max=a["clip_change_max"])
    f = lambda v: "--" if v is None else f"{v:.3e}"
    print(f"{name:34s} {res['status']:13s} it={res['iterations']:3d} {wall:6.2f}s min x={a['min_nu']:.1e} "
          f"neg={a['count_negative']:3d} zero mid={a['zero_midpoints_after_clip']:3d} | old {f(row['bracket_old'])} "
          f"clip {f(row['bracket_clip'])} slack {f(row['bracket_slack'])} uni {f(row['bracket_mix_uniform'])} "
          f"lin {f(row['bracket_mix_linear'])} -> {f(row['bracket_rel'])} ({a['J_choice']})", flush=True)
    return row


def save(rows, section):
    data = json.loads(OUT.read_text()) if OUT.exists() else {}
    data[section] = dict(rows=rows, machine=machine_state())
    OUT.write_text(json.dumps(data, indent=1) + "\n")


def cmd_vacuum():
    rows = []
    for metric, case in (("w2", "creneau"), ("diffusive", "creneau"), ("diffusive", "peaked")):
        for cushion in (1e-2, 1e-4, 1e-6, 0.0):
            rows.append(one(f"{metric} {case} cushion {cushion:.0e}", metric, case, cushion=cushion))
    save(rows, "vacuum")


def cmd_robust():
    rows = []
    variants = (("static 1e-7", dict(static_regularization_constant=1e-7)),
                ("tight refinement", IR),
                ("equilibrate", dict(equilibrate=True)),
                ("tight refinement + static 1e-8", dict(static_regularization_constant=1e-8, **IR)),
                ("equil + static 1e-7 + tight refinement", ROBUST))
    for cushion in (0.0, 1e-6):
        for label, kw in variants:
            rows.append(one(f"w2 creneau c{cushion:.0e} {label}", "w2", "creneau", cushion=cushion, **kw))
    for metric in ("diffusive", "w2"):
        for case in ("peaked", "creneau", "diffuse"):
            rows.append(one(f"{metric} {case} robust setting", metric, case, **ROBUST))
    save(rows, "robust")


def cmd_tol():
    rows = []
    for metric, case in (("diffusive", "diffuse"), ("diffusive", "creneau"), ("w2", "creneau")):
        for tol in (1e-13, 1e-14):
            rows.append(one(f"{metric} {case} tol {tol:.0e}", metric, case, tol=tol))
    save(rows, "tol")


def cmd_longN():
    rows = []
    for N in (512, 1024):
        for tol in (1e-10, 1e-10 * 64 / N):
            rows.append(one(f"diffusive peaked N{N} tol {tol:.1e}", "diffusive", "peaked", N=N, tol=tol))
    save(rows, "longN")


def cmd_m1023():
    f = gc.HERE / "results" / "verify_geodesic_stress_M1023_faer12.npz"
    meta = json.loads((gc.HERE / "results" / "verify_geodesic_stress_M1023_faer12.json").read_text())
    z = np.load(f)
    t0 = time.perf_counter()
    b = gc.bracket_from_arrays("diffusive", z["path"], z["psi"])
    b.update(name="diffusive peaked M1023 N64 (reviewer's solve, re-bracketed)", source=f.name,
             status=meta.get("status"), iterations=meta.get("iterations"),
             reviewer_wall=[r.get("wall") for r in meta.get("runs", [])],
             reviewer_peak_mb=meta.get("memory_mb", {}).get("peak"),
             reviewer_J=meta.get("J_ref"), reviewer_D=meta.get("D_ref"),
             reviewer_bracket=meta.get("bracket_ref"), seconds=time.perf_counter() - t0)
    print(json.dumps({k: v for k, v in b.items() if k != "J_candidates"}, indent=1), flush=True)
    save([b], "m1023")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("vacuum", "robust", "tol", "longN", "m1023"))
    args = ap.parse_args()
    gc._ref()
    {"vacuum": cmd_vacuum, "robust": cmd_robust, "tol": cmd_tol, "longN": cmd_longN,
     "m1023": cmd_m1023}[args.cmd]()
