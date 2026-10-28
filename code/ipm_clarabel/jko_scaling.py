#!/usr/bin/env python3
"""Single DLSS steps by Clarabel as M grows: iterations, time, memory, qdldl against faer.

Two steps for the datum (59) with exponent 16 at M points:
  'first'  : from nu_0, tau = t_1 - t_0 = 1e-6 (contrast 1064);
  'deepest': from the DR-S density at the time of the smallest minimum (results/drs_refine/dlss_m16_M*_S48.npz,
             key at_min, step k_min), tau = t_{k_min+1} - t_{k_min} (available for M = 256 ... 2048);
             at M = 128 the stored Newton-Krylov density at the same step is used.
Each configuration runs in a fresh process (peak resident memory from getrusage).  One variant of
jko_clarabel.VARIANTS (--variant-index; 0 = the first variant of the chain: L form, kl entropy cone, sigma = M,
relative variables scaled by sqrt(nu0); 1 = the same without scaling, the first variant before the review) with
the KKT solver and threads given; the float64 gap J(nu) - D_tau(chi) is reported (with --iv also the rigorous
gap_ub of jko_clarabel.hp_certificate, outside the timing).  Pin the run with taskset for timings.
The cost per iteration grows like M^3 because the spectral L is a dense M x M block of the constraint matrix and
Clarabel factors the KKT system with a direct sparse solver (qdldl or faer); this is not a property of the
interior-point method itself (a banded finite-difference L would keep the KKT system sparse).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel taskset -c 8 python3 jko_scaling.py [--Ms 128 256 512 1024 2048]
          [--solvers qdldl faer] [--threads 1 12] [--variant-index 0] [--iv]
Writes results/jko_scaling_new.json (the stored results/jko_scaling.json is the run of the build agent: old first
variant, unpinned).
"""
import argparse, json, os, resource, subprocess, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")


def datum(M, case):
    import jko_clarabel as jc
    edges = jc.log_edges()
    if case == "first":
        return jc.initial_datum(16, M), float(edges[1] - edges[0]), 0
    if M == 128:
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m16.npz"))
        k = int(d["nus"].min(axis=1).argmin())
        return d["nus"][k], float(edges[k + 1] - edges[k]), k
    d = np.load(os.path.join(REF, "drs_refine", "dlss_m16_M%d_S48.npz" % M))
    k = int(d["k_min"])
    return d["at_min"], float(d["t"][k + 1] - d["t"][k]), k


def single(M, case, solver, threads, vindex, iv):
    import jko_clarabel as jc
    v = jc.VARIANTS[vindex]
    form, ent = v["form"], v["ent"]
    nu0, tau, k = datum(M, case)
    p = jc.symbol(M)
    t0 = time.perf_counter()
    Ld = jc.dense_operator(p, M) if form == "L" else None
    s = jc.default_settings(tol=1e-12, solver=solver, threads=threads, max_iter=400)
    r = jc.solve_step(nu0, tau, p, form=form, ent=ent, sigma=jc.variant_sigma(v, M), settings=s, Ldense=Ld,
                      scale=v.get("scale"), row_scale=bool(v.get("row_scale", False)))
    total = time.perf_counter() - t0
    out = {"M": M, "case": case, "k": k, "tau": tau, "contrast": float(nu0.max() / nu0.min()), "solver": solver,
           "threads": threads, "variant_index": vindex, "variant": {x: y for x, y in v.items() if x != "solver"},
           "form": form, "ent": ent, "sigma": v["sigma"], "status": r["status"],
           "iterations": r["iterations"], "solve_time": r["solve_time"], "setup_and_solve_time": total,
           "build_time": r["build_time"], "gap_abs": r["gap_abs"], "l1_bound": r["l1_bound"], "upper": r["upper"],
           "nnzA": r["nnzA"], "n": r["n"], "rows": r["kkt_rows"],
           "peak_rss_MB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
           "cpus": sorted(os.sched_getaffinity(0)), "time_per_iteration": r["solve_time"] / max(r["iterations"], 1)}
    if iv:
        t0 = time.perf_counter()
        h = jc.hp_certificate(r["nu"], r["chi"], nu0, tau, p)
        out.update({"gap_ub": h["gap_ub"], "l1_bound_ub": h["l1_bound_ub"], "iv_seconds": time.perf_counter() - t0})
    print(json.dumps(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--single", nargs=6, metavar=("M", "case", "solver", "threads", "variant_index", "iv"))
    ap.add_argument("--Ms", type=int, nargs="+", default=[128, 256, 512, 1024, 2048])
    ap.add_argument("--cases", nargs="+", default=["first", "deepest"])
    ap.add_argument("--solvers", nargs="+", default=["qdldl", "faer"])
    ap.add_argument("--threads", type=int, nargs="+", default=[1, 12])
    ap.add_argument("--variant-index", type=int, default=0)
    ap.add_argument("--iv", action="store_true")
    ap.add_argument("--out", default="jko_scaling_new.json")
    ap.add_argument("--timeout", type=float, default=580)
    a = ap.parse_args()
    if a.single:
        M, case, solver, threads, vindex, iv = a.single
        single(int(M), case, solver, int(threads), int(vindex), iv == "1")
        return
    path = os.path.join(HERE, "results", a.out)
    rows = json.load(open(path))["rows"] if os.path.exists(path) else []
    for M in a.Ms:
        for case in a.cases:
            for solver in a.solvers:
                for th in (a.threads if solver == "faer" else [1]):
                    env = dict(os.environ, OMP_NUM_THREADS=str(th), MKL_NUM_THREADS=str(th),
                               OPENBLAS_NUM_THREADS=str(th))
                    cmd = [sys.executable, os.path.abspath(__file__), "--single", str(M), case, solver, str(th),
                           str(a.variant_index), "1" if a.iv else "0"]
                    try:
                        res = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=a.timeout)
                        line = [l for l in res.stdout.splitlines() if l.startswith("{")]
                        row = json.loads(line[-1]) if line else {"M": M, "case": case, "solver": solver,
                                                                  "threads": th, "error": res.stderr[-500:]}
                    except subprocess.TimeoutExpired:
                        row = {"M": M, "case": case, "solver": solver, "threads": th, "error": "timeout %gs" % a.timeout}
                    rows = [r for r in rows if not (r.get("M") == M and r.get("case") == case and
                                                    r.get("solver") == solver and r.get("threads") == th and
                                                    r.get("variant_index") == a.variant_index)]
                    row.setdefault("variant_index", a.variant_index)
                    rows.append(row)
                    if "error" in row:
                        print("M=%5d %-7s %-5s th=%2d  ERROR %s" % (M, case, solver, th, row["error"][-200:]), flush=True)
                    else:
                        print("M=%5d %-7s %-5s th=%2d  %-12s it=%3d  solve %7.2fs  total %7.2fs  gap %.1e  "
                              "L1 bound %.1e  nnzA %d  peak %.0f MB"
                              % (M, case, solver, th, row["status"], row["iterations"], row["solve_time"],
                                 row["setup_and_solve_time"], row["gap_abs"], row["l1_bound"], row["nnzA"],
                                 row["peak_rss_MB"]), flush=True)
                    json.dump({"rows": rows}, open(path, "w"), indent=1)
    print("wrote results/" + a.out)


if __name__ == "__main__":
    main()
