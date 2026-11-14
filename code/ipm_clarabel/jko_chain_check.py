#!/usr/bin/env python3
"""Whole DLSS flows with the fallback chains of jko_clarabel: fallbacks, uncertified steps, rigorous certificates.

Chains: 'new' = jko_clarabel.VARIANTS (scaled first variant), 'reviewer' = VARIANTS_REVIEWER (sigma = 1 inserted
second), 'build' = VARIANTS_BUILD (the chain before the review).  Each flow runs on the log grid of section 7
(t_0 = 0, t_1 = 1e-6, ..., t_48 = 1e-2 equally spaced in log t) from data (59) with the given exponent m, eps
(contrast max/min of nu_0 = ((1 + sqrt eps)/sqrt eps)^2) and M.  For each flow and chain: the number of steps
accepted on the float64 gap ('certified'), of uncertified steps, of fallbacks (attempts > 1), of accepted steps
with Clarabel status AlmostSolved, the iterations and the smallest density.  For the 'new' chain (and --iv), every
step is also certified rigorously by jko_clarabel.hp_certificate (interval arithmetic): gap_ub and l1_bound_ub.
Groups:
  paper     m = 16, 8, 4, 2, eps = 1e-3, M = 128, with the code operator (float32 frequencies) and the float64 one;
  contrast  m = 16 with eps = 1e-5 ... 1e-8, and m = 8, 4, 2 with eps = 1e-8 (M = 128);
  nk        Newton-Krylov (certify=True) and DR-S (certify=True) at eps = 1e-5 and 1e-6 (m = 16, M = 128), against
            the Clarabel flow of the 'new' chain;
  refine    m = 16, eps = 1e-3 and 1e-8 at M = --M (new chain only; against the stored DR-S flow for eps = 1e-3);
  big       m = 16, eps = 1e-3 at M = --M, steps --steps a b (new chain; resumable: the state is kept in
            results/jko_chain_big_M<M>.npz), so that each command stays short.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel taskset -c 24-31 python3 jko_chain_check.py --group paper
Writes results/jko_chain_check_<group>.json (merged by key; times on the E-cores, indicative only).
"""
import argparse, json, os, sys, time, warnings

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")
NOTEBOOK = os.path.join(HERE, "..", "notebook")
CHAINS = {"new": jc.VARIANTS, "reviewer": jc.VARIANTS_REVIEWER, "build": jc.VARIANTS_BUILD}
# the older chains are run as they were: no second look, acceptance on the float64 gap only
CHAIN_KW = {"new": {}, "reviewer": {"second_look": False, "hp_window": 0.0},
            "build": {"second_look": False, "hp_window": 0.0}}


def summarize(rec, iv=False, code_freq=True):
    st = rec["status"]
    out = {"steps": len(st), "certified": int(sum(rec["certified"])), "uncertified": rec["n_uncertified"],
           "uncertified_steps": rec["uncertified_steps"],
           "fallbacks": rec["n_fallbacks"], "fallback_steps": [k for k, f in enumerate(rec["fallback"]) if f],
           "second_looks": rec["n_second_looks"], "second_look_steps": [k for k, f in enumerate(rec["second_look"]) if f],
           "solves": int(np.sum(rec["attempts"])),
           "almost_solved": int(st.count("AlmostSolved")), "status": {u: st.count(u) for u in sorted(set(st))},
           "iterations_total": int(np.sum(rec["iterations"])), "iterations_max": int(np.max(rec["iterations"])),
           "gap64_max": float(np.max(rec["gap_abs"])), "gap64_min": float(np.min(rec["gap_abs"])),
           "gap_accept_max": float(np.max(rec["gap_accept"])), "smallest_min": float(rec["nus"].min()),
           "max_contrast_input": float((rec["nus"][:-1].max(1) / rec["nus"][:-1].min(1)).max()),
           "variants_used": [jc.VARIANTS.index(v) if v in jc.VARIANTS else str(v) for v in rec["variant"]]}
    if iv:
        t0 = time.perf_counter()
        cert = jc.flow_hp_certificates(rec, code_freq=code_freq)
        g = np.array([c["gap_ub"] for c in cert])
        out.update({"gap_ub_max": float(g.max()), "gap_ub_min": float(g.min()), "gap_hp_min": float(min(c["gap_hp"] for c in cert)),
                    "l1_bound_ub_max": float(max(c["l1_bound_ub"] for c in cert)),
                    "gap_width_max": float(max(c["gap_width"] for c in cert)), "iv_seconds": time.perf_counter() - t0,
                    "gap_ub": g.tolist()})
    return out


def run_flow(ex, M, eps, chain, code_freq=True, iv=False):
    warnings.simplefilter("ignore")
    t0 = time.perf_counter()
    rec = jc.flow(ex, M, code_freq=code_freq, nu_start=jc.initial_datum(ex, M, eps), variants=CHAINS[chain],
                  on_uncertified="ignore", **CHAIN_KW[chain])
    wall = time.perf_counter() - t0
    s = summarize(rec, iv, code_freq)
    s.update({"m": ex, "M": M, "eps": eps, "chain": chain, "code_freq": code_freq, "wall": wall,
              "contrast0": float(rec["nus"][0].max() / rec["nus"][0].min())})
    return s, rec


def show(key, s):
    print("%-30s cert %2d/%d  uncert %d %s  fallbacks %2d  2nd %d  AS %2d  it %5d (max %3d)  gap64 max %.1e%s  min %.2e  %.1fs"
          % (key, s["certified"], s["steps"], s["uncertified"], s["uncertified_steps"] or "", s["fallbacks"],
             s["second_looks"], s["almost_solved"], s["iterations_total"], s["iterations_max"], s["gap64_max"],
             ("  gap_ub max %.1e  L1_ub max %.1e" % (s["gap_ub_max"], s["l1_bound_ub_max"])) if "gap_ub_max" in s else "",
             s["smallest_min"], s["wall"]), flush=True)


def merge(group, rows):
    path = os.path.join(HERE, "results", "jko_chain_check_%s.json" % group)
    allr = json.load(open(path)) if os.path.exists(path) else {}
    allr.update(rows)
    json.dump(allr, open(path, "w"), indent=1, default=float)


def group_paper(a):
    rows = {}
    for code_freq in (True, False):
        for ex in (16, 8, 4, 2):
            for chain in a.chains:
                s, _ = run_flow(ex, 128, 1e-3, chain, code_freq, iv=(chain == "new"))
                key = "m%d_%s_%s" % (ex, "code" if code_freq else "f64", chain)
                show(key, s)
                rows[key] = s
    merge("paper", rows)


def group_contrast(a):
    rows = {}
    for ex, eps in [(16, 1e-5), (16, 1e-6), (16, 1e-7), (16, 1e-8), (8, 1e-8), (4, 1e-8), (2, 1e-8)]:
        for chain in a.chains:
            s, _ = run_flow(ex, 128, eps, chain, iv=(chain == "new"))
            key = "m%d_eps%g_%s" % (ex, eps, chain)
            show(key, s)
            rows[key] = s
    merge("contrast", rows)


def group_nk(a):
    sys.path.insert(0, NOTEBOOK)
    import torch
    import experiment_jko_newton as nk
    import jko_dr_scaled as drs
    torch.set_num_threads(1)
    rows = {}
    edges = jc.log_edges()
    for eps in a.eps:
        s, rec = run_flow(16, 128, eps, "new", iv=True)
        show("clarabel_eps%g" % eps, s)
        row = {"clarabel": s}
        t0 = time.perf_counter()
        _, o = nk.flow_newton(16, 128, edges, eps=eps, certify=True)
        g = np.array(o["gaps"])
        nk_nus = np.array(o["nus"])
        row["nk"] = {"wall": time.perf_counter() - t0, "rel_gap_max": float(g.max()), "rel_gap_min": float(g.min()),
                     "rel_gap_median": float(np.median(g)), "newton_iters_max": int(max(o["iters"])),
                     "newton_iters_min": int(min(o["iters"])), "steps_at_maxit_60": int(sum(i >= 60 for i in o["iters"])),
                     "smallest_min": float(nk_nus.min()),
                     "sup_diff_vs_clarabel": float(np.abs(nk_nus - rec["nus"]).max()),
                     "l1_diff_vs_clarabel_max": float((np.abs(nk_nus - rec["nus"]).sum(1) / 128).max())}
        print("  NK", json.dumps(row["nk"]), flush=True)
        t0 = time.perf_counter()
        _, o = drs.flow_drs(16, 128, 48, eps=eps, certify=True, prox_solver=a.prox_solver)
        v, l = np.array(o["values"]), np.array(o["lower"])
        dn = np.array(o["nus"])
        row["drs"] = {"prox_solver": a.prox_solver, "wall": time.perf_counter() - t0,
                      "step_seconds": float(np.sum(o["seconds"])),
                      "iterations_total": int(np.sum(o["iterations"])), "gap_max": float((v - l).max()),
                      "n_gap_gt_1e-14": int(((v - l) > 1e-14).sum()), "smallest_min": float(dn.min()),
                      "sup_diff_vs_clarabel": float(np.abs(dn - rec["nus"]).max()),
                      "l1_diff_vs_clarabel_max": float((np.abs(dn - rec["nus"]).sum(1) / 128).max()),
                      "rel_sup_diff_vs_clarabel": float((np.abs(dn - rec["nus"]).max(1) / dn.max(1)).max())}
        print("  DR-S", json.dumps(row["drs"]), flush=True)
        rows["eps%g" % eps] = row
    merge("nk", rows)


def group_refine(a):
    rows = {}
    for eps in a.eps:
        s, rec = run_flow(16, a.M, eps, "new", iv=a.iv)
        if eps == 1e-3:
            d = np.load(os.path.join(REF, "drs_refine", "dlss_m16_M%d_S48.npz" % a.M))
            s["final_sup_diff_vs_drs"] = float(np.abs(rec["nus"][-1] - d["final"]).max())
            s["final_l1_diff_vs_drs"] = float(np.abs(rec["nus"][-1] - d["final"]).sum() / a.M)
            s["drs_total_seconds"] = float(d["total_seconds"])
        key = "m16_M%d_eps%g" % (a.M, eps)
        show(key, s)
        rows[key] = s
    merge("refine", rows)


def group_big(a):
    warnings.simplefilter("ignore")
    M = a.M
    state = os.path.join(HERE, "results", "jko_chain_big_M%d.npz" % M)
    edges = jc.log_edges()
    if os.path.exists(state) and a.steps[0] > 0:
        st = dict(np.load(state, allow_pickle=True))
        nus = list(st["nus"])
        log = json.loads(str(st["log"]))
        assert len(nus) == a.steps[0] + 1, (len(nus), a.steps)
    else:
        nus, log = [jc.initial_datum(16, M)], []
    p = jc.symbol(M)
    for k in range(a.steps[0], a.steps[1]):
        t0 = time.perf_counter()
        r = jc.solve_step_robust(nus[-1], float(edges[k + 1] - edges[k]), p)
        nus.append(r["nu"])
        log.append({"k": k, "status": r["status"], "iterations": r["iterations"], "attempts": r["attempts"],
                    "certified": r["certified"], "fallback": r["fallback"], "second_look": r["second_look"],
                    "gap64": r["gap_abs"], "gap_accept": r["gap_accept"],
                    "wall": time.perf_counter() - t0, "attempt_log": r["attempt_log"]})
        print(json.dumps({x: y for x, y in log[-1].items() if x != "attempt_log"}), flush=True)
        np.savez(state, nus=np.array(nus), log=json.dumps(log, default=float))
    if len(log) == 48:
        d = np.load(os.path.join(REF, "drs_refine", "dlss_m16_M%d_S48.npz" % M))
        s = {"M": M, "steps": 48, "certified": sum(x["certified"] for x in log),
             "uncertified": sum(not x["certified"] for x in log), "fallbacks": sum(x["fallback"] for x in log),
             "fallback_steps": [x["k"] for x in log if x["fallback"]],
             "second_looks": sum(x["second_look"] for x in log), "solves": sum(x["attempts"] for x in log),
             "almost_solved": sum(x["status"] == "AlmostSolved" for x in log),
             "iterations_total": sum(x["iterations"] for x in log), "gap64_max": max(x["gap64"] for x in log),
             "wall_sum_E_cores": sum(x["wall"] for x in log),
             "final_sup_diff_vs_drs": float(np.abs(nus[-1] - d["final"]).max()),
             "final_l1_diff_vs_drs": float(np.abs(nus[-1] - d["final"]).sum() / M),
             "drs_total_seconds": float(d["total_seconds"])}
        print(json.dumps(s), flush=True)
        merge("big", {"m16_M%d_eps0.001" % M: s})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True, choices=["paper", "contrast", "nk", "refine", "big"])
    ap.add_argument("--chains", nargs="+", default=["new", "reviewer", "build"])
    ap.add_argument("--eps", type=float, nargs="+", default=None)
    ap.add_argument("--M", type=int, default=256)
    ap.add_argument("--iv", action="store_true")
    ap.add_argument("--steps", type=int, nargs=2, default=[0, 48])
    ap.add_argument("--prox-solver", choices=("newton_step", "checked"), default="newton_step",
                    help="scalar proximal solver of the DR-S flows (group nk): newton_step (reported runs) or checked")
    a = ap.parse_args()
    if a.eps is None:
        a.eps = [1e-5, 1e-6] if a.group == "nk" else [1e-3, 1e-8]
    {"paper": group_paper, "contrast": group_contrast, "nk": group_nk, "refine": group_refine,
     "big": group_big}[a.group](a)


if __name__ == "__main__":
    main()
