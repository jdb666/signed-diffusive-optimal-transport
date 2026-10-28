#!/usr/bin/env python3
"""Independent check of the Clarabel geodesic results (geodesic_clarabel.py, results/geodesic_runs).

Subcommands (one JSON per call in results/verify_geodesic_<name>.json; nothing in geodesic_runs/ is
overwritten):

    six     the six M=63, N=64 problems: status, iterations, wall and CPU times (two solves, the
            first one is the warm-up), J and D recomputed with the reference code AND with an
            independent long-double implementation, and compared with the stored records.
    one     one problem with arbitrary options (scaling points and stress tests).
    vacuum  the upper bound under vacuum (cushion 1e-2 ... 0): clip-and-rescale against the
            strictly positive slack path (proposed fix), both evaluated in long double.

Run with:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel OMP_NUM_THREADS=1 taskset -c 0 python3 verify_geodesic_numerics.py six
(The upper bound of geodesic_clarabel is now vacuum-safe (v2); the "vacuum" subcommand still
shows the old clip-and-rescale bound against the slack path, as found in the review.)

Independent formulas (derived here, not copied from proximal_dr_scaled):
  * J(nu): with z^j = C (nu^{j+1} - nu^j), omega^j = (nu^j + nu^{j+1})/2, the momenta m^j = z^j + c^j 1
    satisfy L m^j = Delta nu^j for every constant c^j; the best c^j is -sum(z/omega)/sum(1/omega), and
    J = (dx/2h) sum (z + c)^2 / omega.  No clamping of omega.
  * D(psi): Lagrangian of G with a multiplier chi^j per cell (dx inner product), psi^j = L^T chi^j
    (mean-free).  The minimum over m is -(dx h/2) <omega^j, (psi^j)^2>; the minimum over the interior
    densities nu^k >= 0 of unit mass of dx <r^k, nu^k> is min_i r^k_i, with
    r^k = chi^k - chi^{k-1} - (h/4)((psi^{k-1})^2 + (psi^k)^2).  Weak duality gives D(psi) <= G_* for
    EVERY mean-free psi, with no dual feasibility needed.  chi^j = C^T psi^j.
"""

from __future__ import annotations

import argparse
import json
import os
import resource
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
import numpy as np  # noqa: E402

import geodesic_clarabel as gc  # noqa: E402

HERE = Path(__file__).resolve().parent
RUNS = HERE / "results" / "geodesic_runs"
OUT = HERE / "results"
LD = np.longdouble
PI_LD = LD("3.14159265358979323846264338327950288")


def peak_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


# ------------------------------------------------------------ independent long-double formulas

def c_dense_ld(metric: str, M: int) -> np.ndarray:
    """C = L^{-1} on mean-free functions, code convention, as a dense long-double matrix.
    diffusive: symbol 1/(2 pi k)^2  -> C_il = (2/M) sum_k cos(2 pi k (i-l)/M) / (2 pi k)^2
    w2:        symbol 1/(2 pi i k) -> C_il = (2/M) sum_k sin(2 pi k (i-l)/M) / (2 pi k)."""
    K = (M - 1) // 2
    d = (np.arange(M)[:, None] - np.arange(M)[None, :]).astype(LD)
    C = np.zeros((M, M), dtype=LD)
    for k in range(1, K + 1):
        w = LD(2) * PI_LD * LD(k)
        th = w * d / LD(M)
        C += (np.cos(th) / (w * w)) if metric == "diffusive" else (np.sin(th) / w)
    return LD(2) * C / LD(M)


def j_ld(path: np.ndarray, C: np.ndarray) -> tuple[float, float]:
    """J(nu) in long double; returns (J, min omega)."""
    P = path.astype(LD)
    N, M = P.shape[0] - 1, P.shape[1]
    h, dx = LD(1) / LD(N), LD(1) / LD(M)
    z = (P[1:] - P[:-1]) @ C.T
    om = LD(0.5) * (P[1:] + P[:-1])
    inv = LD(1) / om
    c = -(z * inv).sum(axis=1, keepdims=True) / inv.sum(axis=1, keepdims=True)
    return float(LD(0.5) * dx / h * ((z + c) ** 2 * inv).sum()), float(om.min())


def d_ld(psi: np.ndarray, nu0: np.ndarray, nuN: np.ndarray, C: np.ndarray) -> float:
    """Lagrangian dual function D(psi) in long double (see the module docstring)."""
    Ps = psi.astype(LD)
    Ps = Ps - Ps.mean(axis=1, keepdims=True)
    N, M = Ps.shape
    h, dx = LD(1) / LD(N), LD(1) / LD(M)
    chi = Ps @ C                     # row j: (C^T psi^j)^T
    sq = Ps ** 2
    r = chi[1:] - chi[:-1] - LD(0.25) * h * (sq[:-1] + sq[1:])
    val = (dx * ((chi[0] - LD(0.25) * h * sq[0]) * nu0.astype(LD)).sum()
           - dx * ((chi[-1] + LD(0.25) * h * sq[-1]) * nuN.astype(LD)).sum()
           + r.min(axis=1).sum())
    return float(val)


def d_terms_scale(psi: np.ndarray, C: np.ndarray) -> float:
    """Largest |term| entering D (for a rounding-error estimate of the float64 value)."""
    Ps = psi - psi.mean(axis=1, keepdims=True)
    N = Ps.shape[0]
    chi = Ps @ np.asarray(C, dtype=float)
    return float(max(np.abs(chi).max(), 0.25 / N * (Ps ** 2).max()))


# ------------------------------------------------------------------------------- one problem

def run_one(metric, case, M, N, tol=1e-10, method="qdldl", threads=1, equilibrate=False,
            cushion=1e-2, repeat=2, form="C", max_iter=400, time_limit=3600.0, extra=None,
            independent=True) -> dict:
    mem0 = peak_mb()
    gc._ref()
    t0 = time.perf_counter()
    prob = gc.build(metric, case, M, N, cushion, form=form)
    t_build = time.perf_counter() - t0
    mem_built = peak_mb()
    runs, res = [], None
    for _ in range(repeat):
        c0, w0 = time.process_time(), time.perf_counter()
        r = gc.solve(prob, tol=tol, method=method, threads=threads, max_iter=max_iter,
                     time_limit=time_limit, equilibrate=equilibrate, **(extra or {}))
        runs.append(dict(status=r["status"], iterations=r["iterations"],
                         wall=r["wall_seconds"], setup=r["setup_seconds"],
                         cpu=time.process_time() - c0, wall_check=time.perf_counter() - w0))
        res = r
    mem_solved = peak_mb()
    ana, u, path_f = gc.analyse(prob, res)
    out = dict(metric=metric, case=case, M=M, N=N, tol=tol, method=method, threads=threads,
               equilibrate=equilibrate, cushion=cushion, form=form, build_seconds=t_build,
               runs=runs, status=res["status"], iterations=res["iterations"],
               obj_dual_scaled=ana["G_clarabel_dual"], obj_primal_scaled=ana["G_clarabel"],
               r_prim=res["r_prim"], r_dual=res["r_dual"], gap_rel=res["gap_rel"], nnzL=res["nnzL"],
               J_ref=ana["J_reference"], D_ref=ana["D_hard"], bracket_ref=ana["bracket_rel"],
               min_nu=ana["min_nu"], eq_inf=ana["eq_inf"], mass_dev=ana["mass_dev"],
               count_below=ana["count_below"],
               clip_change=float(np.max(np.abs(path_f - u["path"]))),
               memory_mb=dict(start=mem0, built=mem_built, peak=mem_solved),
               omp=os.environ.get("OMP_NUM_THREADS"))
    if independent and M <= 255:
        C = c_dense_ld(metric, M)
        J2, om_min = j_ld(path_f, C)
        D2 = d_ld(u["psi"], prob["nu0"], prob["nuN"], C)
        out.update(J_ld=J2, D_ld=D2, omega_min=om_min, bracket_ld=(J2 - D2) / J2,
                   J_ref_minus_J_ld_rel=(out["J_ref"] - J2) / J2,
                   D_ref_minus_D_ld_rel=(out["D_ref"] - D2) / J2,
                   D_term_scale=d_terms_scale(u["psi"], C),
                   psi_max=float(np.abs(u["psi"]).max()))
        # weak duality sanity check: D at perturbed seeds stays below J
        rng = np.random.default_rng(0)
        out["D_ld_perturbed_max"] = max(
            d_ld(u["psi"] * (1 + 1e-3 * rng.standard_normal(u["psi"].shape)), prob["nu0"], prob["nuN"], C)
            for _ in range(3))
    return out, u


# --------------------------------------------------------------------------------- commands

CASES = [(m, c) for m in ("diffusive", "w2") for c in ("peaked", "creneau", "diffuse")]


def cmd_six(args):
    rows = []
    for metric, case in CASES:
        r, u = run_one(metric, case, 63, 64, tol=args.tol, equilibrate=args.equilibrate, repeat=2)
        stem = f"{metric}_{case}_M63_N64_qdldl1_C" + ("_equil" if args.equilibrate else "") + \
               (f"_tol{args.tol:.0e}" if args.tol != 1e-10 else "")
        f = RUNS / f"{stem}.json"
        if f.exists():
            s = json.loads(f.read_text())
            sa = s["analysis"]
            r["stored"] = dict(status=s["status"], iterations=s["iterations"],
                               wall=[x["wall_seconds"] for x in s["runs"]], J=sa["J_reference"],
                               D=sa["D_hard"], bracket=sa["bracket_rel"],
                               nk_value=s["references"].get("nk_value"),
                               nk_lower=s["references"].get("nk_lower_bound"))
            r["J_vs_stored_rel"] = (r["J_ref"] - sa["J_reference"]) / sa["J_reference"]
            r["D_vs_stored_rel"] = (r["D_ref"] - sa["D_hard"]) / sa["J_reference"]
            ref = s["references"]
            if "nk_value" in ref:
                r["nk_minus_J_rel"] = (ref["nk_value"] - r["J_ref"]) / r["J_ref"]
                r["inside_paper_bracket"] = bool(ref["nk_lower_bound"] <= r["D_ref"] and r["J_ref"] <= ref["nk_value"])
                r["paper_bracket"] = (ref["nk_value"] - ref["nk_lower_bound"]) / ref["nk_value"]
        print(json.dumps({k: v for k, v in r.items() if k in (
            "metric", "case", "status", "iterations", "runs", "J_ref", "D_ref", "bracket_ref",
            "bracket_ld", "J_ref_minus_J_ld_rel", "D_ref_minus_D_ld_rel", "J_vs_stored_rel",
            "D_vs_stored_rel", "stored", "nk_minus_J_rel", "inside_paper_bracket", "min_nu", "omega_min",
            "D_term_scale", "obj_dual_scaled", "r_dual", "D_ld_perturbed_max")}), flush=True)
        rows.append(r)
    name = args.name or ("six" + ("_equil" if args.equilibrate else "") + (f"_tol{args.tol:.0e}" if args.tol != 1e-10 else ""))
    (OUT / f"verify_geodesic_{name}.json").write_text(json.dumps(rows, indent=1) + "\n")


def cmd_one(args):
    extra = json.loads(args.extra) if args.extra else None
    r, u = run_one(args.metric, args.case, args.M, args.N, tol=args.tol, method=args.method,
                   threads=args.threads, equilibrate=args.equilibrate, cushion=args.cushion,
                   repeat=args.repeat, max_iter=args.max_iter, time_limit=args.time_limit, extra=extra)
    print(json.dumps(r), flush=True)
    name = args.name or f"{args.metric}_{args.case}_M{args.M}_N{args.N}_{args.method}{args.threads}"
    path = OUT / f"verify_geodesic_{name}.json"
    path.write_text(json.dumps(r, indent=1) + "\n")
    np.savez_compressed(OUT / f"verify_geodesic_{name}.npz", path=u["path"], psi=u["psi"])


def slack_path(prob: dict, res: dict) -> np.ndarray:
    """A strictly positive feasible path from Clarabel's slack of the cone nu >= 0 (s in int K),
    rescaled to unit mass.  Proposed replacement of gc.feasible_path (clip at 0), which creates
    exact zeros of the midpoint density when Clarabel's x has small negative densities."""
    M, N, dx = prob["M"], prob["N"], prob["dx"]
    n_zero = prob["n_eq_rows"] + (N - 1 if prob["form"] == "C" else 0)
    s = res["s"][n_zero:n_zero + (N - 1) * M].reshape(N - 1, M)
    path = np.vstack([prob["nu0"][None], s / (s.sum(axis=1, keepdims=True) * dx), prob["nuN"][None]])
    return path


def cmd_vacuum(args):
    """Upper bound under vacuum: clip-and-rescale (agent) against the slack path (proposed)."""
    rows = []
    for metric, case in (("w2", "creneau"), ("diffusive", "creneau"), ("diffusive", "peaked")):
        for cushion in (1e-2, 1e-4, 1e-6, 0.0):
            prob = gc.build(metric, case, 63, 64, cushion)
            res = gc.solve(prob, tol=1e-10)
            ana, u, path_f = gc.analyse(prob, res)
            C = c_dense_ld(metric, 63)
            om_clip = 0.5 * (path_f[1:] + path_f[:-1])
            q = slack_path(prob, res)
            Jq, omq = j_ld(q, C)
            D2 = d_ld(u["psi"], prob["nu0"], prob["nuN"], C)
            row = dict(metric=metric, case=case, cushion=cushion, status=res["status"],
                       iterations=res["iterations"], min_x_nu=float(u["path"][1:-1].min()),
                       zero_midpoints_after_clip=int((om_clip <= 0).sum()),
                       J_clip_reference=ana["J_reference"], J_slack_ld=Jq, omega_min_slack=omq,
                       D_ld=D2, bracket_clip=(ana["J_reference"] - D2) / ana["J_reference"],
                       bracket_slack=(Jq - D2) / Jq,
                       clip_bound_rigorous=bool((om_clip <= 0).sum() == 0))
            print(json.dumps(row), flush=True)
            rows.append(row)
    (OUT / "verify_geodesic_vacuum.json").write_text(json.dumps(rows, indent=1) + "\n")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("vacuum")
    a6 = sub.add_parser("six")
    a6.add_argument("--tol", type=float, default=1e-10)
    a6.add_argument("--equilibrate", action="store_true")
    a6.add_argument("--name", default="")
    a1 = sub.add_parser("one")
    a1.add_argument("--metric", default="diffusive")
    a1.add_argument("--case", default="peaked")
    a1.add_argument("--M", type=int, default=63)
    a1.add_argument("--N", type=int, default=64)
    a1.add_argument("--tol", type=float, default=1e-10)
    a1.add_argument("--method", default="qdldl")
    a1.add_argument("--threads", type=int, default=1)
    a1.add_argument("--equilibrate", action="store_true")
    a1.add_argument("--cushion", type=float, default=1e-2)
    a1.add_argument("--repeat", type=int, default=1)
    a1.add_argument("--max-iter", type=int, default=400)
    a1.add_argument("--time-limit", type=float, default=3600.0)
    a1.add_argument("--extra", default="", help="JSON dict of further Clarabel settings")
    a1.add_argument("--name", default="")
    args = ap.parse_args()
    {"six": cmd_six, "one": cmd_one, "vacuum": cmd_vacuum}[args.cmd](args)


if __name__ == "__main__":
    main()
