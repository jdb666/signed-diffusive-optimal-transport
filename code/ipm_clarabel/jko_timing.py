#!/usr/bin/env python3
"""Pinned, interleaved, repeated timings of the four DLSS flows at M = 128: Clarabel, Newton-Krylov, DR-S.

Each (method, threads) runs in its own process, pinned with taskset, with OMP/MKL/OpenBLAS threads and
torch.set_num_threads set to the same number.  The process first runs a warm-up (a 3-step flow), then times the
four whole flows m = 16, 8, 4, 2 (wall time of the flow call).  Methods are rotated between repeats, so that a
drift of the machine load affects all of them.
  clarabel   jko_clarabel.flow (default chain VARIANTS, Clarabel/qdldl 1 thread): building, solving and the float64
             gap of every step are included; the interval certificate is not.
  nk         experiment_jko_newton.flow_newton(certify=False): the paper's Newton-Krylov flows.
  drs        jko_dr_scaled.flow_drs(certify=False): the DR-S flows of Appendix C.  Option --prox-solver selects
             the scalar proximal solver: newton_step (default; the solver of the reported runs, Algorithm I.10
             of the paper) or checked (Algorithm I.11); each drs row records it.
With --eps (default 1e-3, the paper's data) the flows start from data (59) with that eps; for eps != 1e-3 only
the flow m = 16 is timed.  With --cert the three methods are also timed with their certificates (Clarabel: the interval certificate of
every step, jko_clarabel.flow_hp_certificates; Newton-Krylov: L-BFGS on D_tau; DR-S: its own certificate).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_timing.py --repeats 3 --configs clarabel:1 nk:1 drs:1
Writes results/jko_timing.json (merged over runs: the rows are appended).
"""
import argparse, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
NOTEBOOK = os.path.join(HERE, "..", "notebook")
OUT = os.path.join(HERE, "results", "jko_timing.json")
EXPS = (16, 8, 4, 2)


def worker(method, threads, cert, eps, prox_solver="newton_step"):
    for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[v] = str(threads)
    import warnings
    warnings.simplefilter("ignore")
    import numpy as np
    sys.path.insert(0, NOTEBOOK)
    import torch
    torch.set_num_threads(threads)
    import jko_clarabel as jc
    edges = jc.log_edges()
    out = {"method": method, "threads": threads, "cert": cert, "eps": eps, "cpus": sorted(os.sched_getaffinity(0)),
           "flows": {}}
    exps = EXPS if eps == 1e-3 else (16,)
    if method == "drs":
        out["prox_solver"] = prox_solver
    if method == "clarabel":
        jc.flow(16, 128, edges[:4])
        for ex in exps:
            t0 = time.perf_counter()
            rec = jc.flow(ex, 128, edges, nu_start=jc.initial_datum(ex, 128, eps))
            w = time.perf_counter() - t0
            row = {"wall": w, "iterations": int(np.sum(rec["iterations"])), "solves": int(np.sum(rec["attempts"])),
                   "fallbacks": rec["n_fallbacks"], "second_looks": rec["n_second_looks"],
                   "uncertified": rec["n_uncertified"]}
            if cert:
                t0 = time.perf_counter()
                c = jc.flow_hp_certificates(rec)
                row["certificate_seconds"] = time.perf_counter() - t0
                row["gap_ub_max"] = max(x["gap_ub"] for x in c)
            out["flows"]["m%d" % ex] = row
    elif method == "nk":
        import experiment_jko_newton as nk
        nk.flow_newton(16, 128, edges[:4], certify=False)
        for ex in exps:
            t0 = time.perf_counter()
            _, o = nk.flow_newton(ex, 128, edges, eps=eps, certify=cert)
            out["flows"]["m%d" % ex] = {"wall": time.perf_counter() - t0, "step_seconds": float(np.sum(o["seconds"])),
                                        "newton_iterations": int(np.sum(o["iters"]))}
    elif method == "drs":
        import jko_dr_scaled as drs
        drs.flow_drs(16, 128, 3, certify=False, prox_solver=prox_solver)
        for ex in exps:
            t0 = time.perf_counter()
            _, o = drs.flow_drs(ex, 128, 48, eps=eps, certify=cert, prox_solver=prox_solver)
            out["flows"]["m%d" % ex] = {"wall": time.perf_counter() - t0, "step_seconds": float(np.sum(o["seconds"])),
                                        "iterations": int(np.sum(o["iterations"]))}
    else:
        raise ValueError(method)
    print("RESULT " + json.dumps(out), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", nargs=2, metavar=("method", "threads"))
    ap.add_argument("--cert", action="store_true")
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--configs", nargs="+", default=["clarabel:1", "nk:1", "drs:1"])
    ap.add_argument("--cpus1", default="8")
    ap.add_argument("--cpus4", default="8,10,12,14")
    ap.add_argument("--tag", default="")
    ap.add_argument("--eps", type=float, default=1e-3)
    ap.add_argument("--prox-solver", choices=("newton_step", "checked"), default="newton_step",
                    help="scalar proximal solver of DR-S: newton_step (reported runs) or checked")
    a = ap.parse_args()
    if a.worker:
        worker(a.worker[0], int(a.worker[1]), a.cert, a.eps, a.prox_solver)
        return
    rows = json.load(open(OUT))["rows"] if os.path.exists(OUT) else []
    configs = [(c.split(":")[0], int(c.split(":")[1])) for c in a.configs]
    for rep in range(a.repeats):
        order = configs[rep % len(configs):] + configs[:rep % len(configs)]
        for method, th in order:
            cpus = a.cpus1 if th == 1 else a.cpus4
            cmd = ["taskset", "-c", cpus, sys.executable, os.path.abspath(__file__), "--worker", method, str(th),
                   "--eps", repr(a.eps), "--prox-solver", a.prox_solver]
            if a.cert:
                cmd.append("--cert")
            res = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ))
            line = [l for l in res.stdout.splitlines() if l.startswith("RESULT ")]
            if not line:
                print("ERROR", method, th, res.stderr[-800:], flush=True)
                continue
            row = json.loads(line[-1][7:])
            row.update({"repeat": rep, "tag": a.tag, "load_average": os.getloadavg(), "time": time.time()})
            rows.append(row)
            print("rep %d %-8s th=%d cpus=%s  " % (rep, method, th, cpus) +
                  "  ".join("%s %.2fs" % (k, v["wall"]) for k, v in row["flows"].items()), flush=True)
            json.dump({"rows": rows}, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
