#!/usr/bin/env python3
"""Which single Clarabel setting solves the DLSS steps without a fallback: the paper's inputs and high contrast.

Each setting is one variant of jko_clarabel.solve_step_robust used ALONE (no fallback, tol 1e-12).  A step fails
when its float64 certified gap J(nu) - D_tau(chi) exceeds 1e-14 (at M = 128 the float64 floor is about 1.5e-15).
Input sets (M = 128):
  A    the 192 stored Newton-Krylov inputs of the four flows of section 7 (float32 operator, as in the code);
  B    the same 192 inputs with the float64 operator (code_freq=False);
  C    192 high-contrast inputs: the 48 densities nu(t_0) ... nu(t_47) of the flow m = 16 started from data (59)
       with eps = 1e-5, 1e-6, 1e-7, 1e-8 (contrast max/min of nu_0 = 1e5 ... 1e8), computed once by the robust
       chain and stored in results/jko_contrast_inputs.npz (--make-inputs);
  D    out of sample, other exponents at contrast 1e8: the flows m = 8, 4, 2 with eps = 1e-8 (144 inputs);
  E    out of sample, M = 256: the flows m = 16 (eps = 1e-3 and 1e-8) and m = 4 (eps = 1e-3) (144 inputs);
  F    out of sample, M = 512: the flow m = 16, eps = 1e-3 (48 inputs).
  D, E, F are computed by the robust chain of jko_clarabel.VARIANTS (before sigma = 4 was chosen) and stored in
  results/jko_outsample_inputs.npz (--make-outsample).
Settings: the objective scale sigma, Clarabel's equilibration bounds, the per-point scaling of the density and
momentum variables (build(scale=...)), regularization, iterative refinement, tolerance, step fraction.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel taskset -c 24-31 python3 jko_robustness.py --make-inputs
      PYTHONPATH=/home/benamou/.cache/pylib-clarabel taskset -c 24-31 python3 jko_robustness.py --workers 8
Writes results/jko_robustness.json (times are from concurrent workers on the E-cores: indicative only).
"""
import argparse, json, os, time, warnings
from multiprocessing import Pool

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")
INPUTS = os.path.join(HERE, "results", "jko_contrast_inputs.npz")
EPS = (1e-5, 1e-6, 1e-7, 1e-8)
M = 128

L_KL = {"form": "L", "ent": "kl", "solver": "qdldl"}
EQ8 = {"equilibrate_max_scaling": 1e8, "equilibrate_min_scaling": 1e-8}
SETTINGS = {
    "sigmaM": dict(L_KL, sigma="M"),
    "sigma1": dict(L_KL, sigma=1.0),
    "sigma4": dict(L_KL, sigma=4.0),
    "sigma16": dict(L_KL, sigma=16.0),
    "sigma32": dict(L_KL, sigma=32.0),
    "sigmaM_abs": dict(L_KL, ent="abs", sigma="M"),
    "sigmaM_equil1e8": dict(L_KL, sigma="M", settings=EQ8),
    "sigmaM_equil_off": dict(L_KL, sigma="M", settings={"equilibrate_enable": False}),
    "sigmaM_equil_it50": dict(L_KL, sigma="M", settings={"equilibrate_max_iter": 50}),
    "sigmaM_scale_nu0": dict(L_KL, sigma="M", scale="nu0"),
    "sigmaM_scale_nu0_rows": dict(L_KL, sigma="M", scale="nu0", row_scale=True),
    "sigmaM_scale_sqrt": dict(L_KL, sigma="M", scale="sqrt"),
    "sigmaM_scale_sqrt_rows": dict(L_KL, sigma="M", scale="sqrt", row_scale=True),
    "sigma1_scale_nu0": dict(L_KL, sigma=1.0, scale="nu0"),
    "sigma1_scale_sqrt_rows": dict(L_KL, sigma=1.0, scale="sqrt", row_scale=True),
    "sigma1_equil1e8": dict(L_KL, sigma=1.0, settings=EQ8),
    "sigmaM_static1e-10": dict(L_KL, sigma="M", settings={"static_regularization_constant": 1e-10}),
    "sigmaM_dyn_eps1e-15": dict(L_KL, sigma="M", settings={"dynamic_regularization_eps": 1e-15,
                                                          "dynamic_regularization_delta": 2e-9}),
    "sigmaM_refine": dict(L_KL, sigma="M", settings={"iterative_refinement_reltol": 1e-16,
                                                    "iterative_refinement_abstol": 1e-16,
                                                    "iterative_refinement_max_iter": 50}),
    "sigmaM_tol1e-13": dict(L_KL, sigma="M", tol=1e-13),
    "sigmaM_step0.95": dict(L_KL, sigma="M", settings={"max_step_fraction": 0.95}),
    "sigmaM_presolve_off": dict(L_KL, sigma="M", settings={"presolve_enable": False}),
    "sigma1_refine": dict(L_KL, sigma=1.0, settings={"iterative_refinement_reltol": 1e-16,
                                                    "iterative_refinement_abstol": 1e-16,
                                                    "iterative_refinement_max_iter": 50}),
    "C_kl_sigma1_faer": {"form": "C", "ent": "kl", "sigma": 1.0, "solver": "faer"},
    "sigma2": dict(L_KL, sigma=2.0),
    "sigma3": dict(L_KL, sigma=3.0),
    "sigma6": dict(L_KL, sigma=6.0),
    "sigma8": dict(L_KL, sigma=8.0),
    "sigma4_scale_sqrt_rows": dict(L_KL, sigma=4.0, scale="sqrt", row_scale=True),
    "sigmaM/32": dict(L_KL, sigma="M/32"),
    "sigmaM_scale_pow0.25_rows": dict(L_KL, sigma="M", scale="pow0.25", row_scale=True),
    "sigmaM_scale_pow0.375_rows": dict(L_KL, sigma="M", scale="pow0.375", row_scale=True),
    "sigmaM_scale_pow0.625_rows": dict(L_KL, sigma="M", scale="pow0.625", row_scale=True),
    "sigmaM_scale_pow0.75_rows": dict(L_KL, sigma="M", scale="pow0.75", row_scale=True),
    "sigmaM/4_scale_sqrt_rows": dict(L_KL, sigma="M/4", scale="sqrt", row_scale=True),
    "sigma4M_scale_sqrt_rows": dict(L_KL, sigma="M/0.25", scale="sqrt", row_scale=True),
    "sigma1_scale_sqrt_rows_faer": dict(L_KL, sigma=1.0, scale="sqrt", row_scale=True, solver="faer"),
    "sigmaM_scale_sqrt_rows_faer": dict(L_KL, sigma="M", scale="sqrt", row_scale=True, solver="faer"),
}


def make_inputs():
    """The flows m = 16 at eps = 1e-5 ... 1e-8 by the robust chain; their 48 inputs nu(t_0..t_47) per eps."""
    warnings.simplefilter("ignore")
    out = {}
    for eps in EPS:
        t0 = time.perf_counter()
        rec = jc.flow(16, M, nu_start=jc.initial_datum(16, M, eps), on_uncertified="ignore")
        out["eps%g_nus" % eps] = rec["nus"]
        out["eps%g_certified" % eps] = np.array(rec["certified"])
        print("eps %g: %.1f s, uncertified %d, fallbacks %d" % (eps, time.perf_counter() - t0, rec["n_uncertified"],
              int(np.sum(np.array(rec["attempts"]) > 1))), flush=True)
    np.savez_compressed(INPUTS, t=jc.log_edges(), **out)
    print("wrote", INPUTS)


OUTSAMPLE = os.path.join(HERE, "results", "jko_outsample_inputs.npz")
OUT_FLOWS = {"D": [(8, 128, 1e-8), (4, 128, 1e-8), (2, 128, 1e-8)],
             "E": [(16, 256, 1e-3), (16, 256, 1e-8), (4, 256, 1e-3)],
             "F": [(16, 512, 1e-3)]}


def flow_key(ex, M1, eps):
    return "m%d_M%d_eps%g" % (ex, M1, eps)


def make_outsample(which):
    warnings.simplefilter("ignore")
    out = dict(np.load(OUTSAMPLE)) if os.path.exists(OUTSAMPLE) else {}
    out.pop("t", None)
    for key in which:
        for (ex, M1, eps) in OUT_FLOWS[key]:
            t0 = time.perf_counter()
            rec = jc.flow(ex, M1, nu_start=jc.initial_datum(ex, M1, eps), on_uncertified="ignore")
            out[flow_key(ex, M1, eps) + "_nus"] = rec["nus"]
            out[flow_key(ex, M1, eps) + "_attempts"] = np.array(rec["attempts"])
            out[flow_key(ex, M1, eps) + "_certified"] = np.array(rec["certified"])
            print("%s: %.1f s, uncertified %d, fallbacks %d" % (flow_key(ex, M1, eps), time.perf_counter() - t0,
                  rec["n_uncertified"], int(np.sum(np.array(rec["attempts"]) > 1))), flush=True)
            np.savez_compressed(OUTSAMPLE, t=jc.log_edges(), **out)
    print("wrote", OUTSAMPLE)


def input_sets(which=("A", "B", "C")):
    sets = {"A": [], "B": [], "C": []}
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        for k in range(48):
            tau = float(d["t"][k + 1] - d["t"][k])
            sets["A"].append(("m%d" % ex, k, d["nus"][k], tau))
            sets["B"].append(("m%d" % ex, k, d["nus"][k], tau))
    c = np.load(INPUTS)
    for eps in EPS:
        nus, t = c["eps%g_nus" % eps], c["t"]
        for k in range(48):
            sets["C"].append(("eps%g" % eps, k, nus[k], float(t[k + 1] - t[k])))
    if any(w in OUT_FLOWS for w in which):
        o = np.load(OUTSAMPLE)
        for key in OUT_FLOWS:
            if key not in which:
                continue
            sets[key] = []
            for (ex, M1, eps) in OUT_FLOWS[key]:
                nus, t = o[flow_key(ex, M1, eps) + "_nus"], o["t"]
                for k in range(48):
                    sets[key].append((flow_key(ex, M1, eps), k, nus[k], float(t[k + 1] - t[k])))
    return {w: sets[w] for w in which}


def run(job):
    name, which = job
    warnings.simplefilter("ignore")
    v = dict(SETTINGS[name], max_iter=400)
    sets = input_sets(which)
    out = {"name": name, "variant": v}
    for key, items in sets.items():
        fails, gaps, its, times = [], [], [], []
        for (flow, k, nu0, tau) in items:
            p = jc.symbol(nu0.shape[0], code_freq=(key != "B"))
            r = jc.solve_step_robust(nu0, tau, p, variants=(v,), hp_window=0.0)
            g = r["gap_accept"]
            gaps.append(g)
            its.append(r["iterations"])
            times.append(r["total_wall_time"])
            if not g <= 1e-14:
                fails.append([flow, k, float(g), r["status"], r["iterations"]])
        sub = {}
        for (flow, k, nu0, tau), g in zip(items, gaps):
            sub.setdefault(flow, []).append(g)
        out[key] = {"fails": len(fails), "failed": fails, "gap_max": float(np.max(gaps)),
                    "fails_by_flow": {f: int(np.sum(~(np.array(gs) <= 1e-14))) for f, gs in sub.items()},
                    "iter_mean": float(np.mean(its)), "iter_max": int(np.max(its)), "wall_sum": float(np.sum(times))}
    print("%-24s " % name + "  ".join("%s %3d (it %.0f)" % (key, out[key]["fails"], out[key]["iter_mean"])
                                      for key in sets), " ", {key: out[key]["fails_by_flow"] for key in sets
                                                                if out[key]["fails"]}, flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--make-inputs", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--make-outsample", nargs="+", default=None, choices=list(OUT_FLOWS))
    ap.add_argument("--only", nargs="+", default=None)
    ap.add_argument("--sets", nargs="+", default=["A", "B", "C"])
    ap.add_argument("--out", default="jko_robustness.json")
    a = ap.parse_args()
    if a.make_inputs:
        make_inputs()
        return
    if a.make_outsample:
        make_outsample(a.make_outsample)
        return
    names = a.only or list(SETTINGS)
    t0 = time.time()
    with Pool(a.workers) as pool:
        rows = pool.map(run, [(n, tuple(a.sets)) for n in names], chunksize=1)
    path = os.path.join(HERE, "results", a.out)
    old = json.load(open(path))["rows"] if os.path.exists(path) else []
    keep = [r for r in old if r["name"] not in names]
    json.dump({"note": "each setting alone, tol 1e-12, max_iter 400; fail = float64 gap > 1e-14; times from "
                       "%d concurrent single-thread workers on the E-cores (indicative)" % a.workers,
               "rows": keep + rows, "wall": time.time() - t0},
              open(path, "w"), indent=1, default=float)
    print("wrote", path, "(%.0f s)" % (time.time() - t0))


if __name__ == "__main__":
    main()
