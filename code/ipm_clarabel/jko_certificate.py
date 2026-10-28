#!/usr/bin/env python3
"""Lower bounds for one DLSS step: Clarabel's multiplier in D_tau, the paper's maximized D_tau, Clarabel's dual objective.

For the 192 steps (inputs: stored Newton-Krylov densities), three lower-bound candidates for G_*:
  (a) D_tau(chi), chi = Clarabel's multiplier of the transport constraint (z of the zero cone / (sigma dx));
      valid for every chi (Proposition "Certificate for one step").
  (b) the paper's certificate: jko_dr_scaled.certify_step, D_tau maximized by L-BFGS from the momentum seed
      -(m/nu)/tau of the computed density (here, Clarabel's density), with the code's operator.
  (c) Clarabel's dual objective -b'z (+ the constant): a bound only if z were exactly dual feasible.
Upper bound: J(nu) at Clarabel's feasible density.  The interval certificate (jko_clarabel.hp_certificate) gives a
rigorous upper bound upper_ub >= J(nu) >= G_*: when Clarabel's dual objective exceeds upper_ub, it exceeds G_* for
certain, so it is not a lower bound (count_above_upper_ub).  The float64 bounds (a), (b) carry rounding errors of
about 1e-15; the rigorous gap of (a) is gap_ub.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_certificate.py      Writes results/jko_certificate.json.
"""
import json, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "results")
sys.path.insert(0, os.path.join(HERE, "..", "notebook"))
import torch
import run_jko_sweep as jko
import jko_dr_scaled as drs
import jko_clarabel as jc

torch.set_num_threads(4)


def main():
    M = 128
    p = jc.symbol(M)
    dx, _, C = jko.build(M)
    rows = []
    for ex in (16, 8, 4, 2):
        d = np.load(os.path.join(REF, "jko_notebook", "jko_m%d.npz" % ex))
        nus, t = d["nus"], d["t"]
        for k in range(48):
            tau = float(t[k + 1] - t[k])
            r = jc.solve_step_robust(nus[k], tau, p)
            h = jc.hp_certificate(r["nu"], r["chi"], nus[k], tau, p)
            t0 = time.perf_counter()
            lower_a = jc.dual_value(r["chi"], nus[k], tau, p)
            time_a = time.perf_counter() - t0
            nu_t, nuk_t = torch.tensor(r["nu"]), torch.tensor(nus[k])
            value_code, m, inv = drs.step_quantities(nu_t, nuk_t, tau, dx, C)
            t0 = time.perf_counter()
            lower_b = drs.certify_step(m, inv, nuk_t, tau, dx, C)
            time_b = time.perf_counter() - t0
            rows.append({"flow": ex, "k": k, "tau": tau, "upper": r["upper"], "code_value": value_code,
                         "lower_clarabel_chi": lower_a, "lower_lbfgs": lower_b, "clarabel_dual_obj": r["obj_dual"],
                         "gap_a": r["upper"] - lower_a, "gap_b": r["upper"] - lower_b,
                         "gap_c": r["upper"] - r["obj_dual"], "time_a": time_a, "time_b": time_b,
                         "upper_ub": h["upper_ub"], "lower_lb_clarabel_chi": h["lower_lb"], "gap_ub": h["gap_ub"],
                         "clarabel_dual_obj_minus_upper_ub": r["obj_dual"] - h["upper_ub"],
                         "lbfgs_lower_minus_upper_ub": lower_b - h["upper_ub"],
                         "sign_flipped": bool(r.get("chi_sign_flipped", False))})
    a = lambda key: np.array([x[key] for x in rows])
    summary = {
        "gap_clarabel_chi": {"max": float(a("gap_a").max()), "min": float(a("gap_a").min())},
        "gap_lbfgs": {"max": float(a("gap_b").max()), "min": float(a("gap_b").min())},
        "lbfgs_minus_clarabel_lower": {"max": float((a("lower_lbfgs") - a("lower_clarabel_chi")).max()),
                                       "min": float((a("lower_lbfgs") - a("lower_clarabel_chi")).min())},
        "clarabel_dual_obj_minus_upper": {"max": float(-a("gap_c").min()), "min": float(-a("gap_c").max()),
                                          "count_above_upper": int((a("gap_c") < 0).sum()),
                                          "count_above_upper_ub": int((a("clarabel_dual_obj_minus_upper_ub") > 0).sum()),
                                          "max_above_upper_ub": float(a("clarabel_dual_obj_minus_upper_ub").max())},
        "gap_ub_clarabel_chi": {"max": float(a("gap_ub").max()), "min": float(a("gap_ub").min())},
        "lbfgs_lower_minus_upper_ub_max": float(a("lbfgs_lower_minus_upper_ub").max()),
        "upper_minus_code_value": float(np.abs(a("upper") - a("code_value")).max()),
        "time_clarabel_chi_total": float(a("time_a").sum()), "time_lbfgs_total": float(a("time_b").sum()),
        "sign_flips": int(a("sign_flipped").sum()),
        "l1_bound_from_a_max": float(np.sqrt(2 * np.maximum(a("gap_a"), 0)).max()),
    }
    print(json.dumps(summary, indent=1))
    json.dump({"summary": summary, "rows": rows}, open(os.path.join(HERE, "results", "jko_certificate.json"), "w"),
              indent=1)
    print("wrote results/jko_certificate.json")


if __name__ == "__main__":
    main()
