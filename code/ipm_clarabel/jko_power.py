#!/usr/bin/env python3
"""Optional: one step with the power entropy f(r) = r^g (g = 2, 3) and the 3d power cone.

M = 128, the datum (59) with exponent 16, tau in {1e-6, 1e-4, 1e-3}.  At tau = 1e-6 and 1e-4 (g = 2) and tau = 1e-6
(g = 3) the minimizer has vacuum: the density drops to about 1e-12 (f'(0) = 0 allows nu = 0).  There the
first-order residual of jko_clarabel.first_order_residual (0.17-0.25) is not a test: it assumes nu > 0 and ignores
the complementarity on {nu = 0}.  The validation is a dual certificate: jko_clarabel.power_dual_value, the
Lagrangian dual function d(chi) = <chi, nu0> - <f*(chi + tau/2 (L chi)^2), 1> with f*(s) = (g-1)(s/g)^(g/(g-1))
for s > 0 and 0 for s <= 0, maximized over constant shifts; d(chi) <= G_* for every chi.  The upper bound is J(nu)
at the feasible density (clipped at 1e-300 and normalized).  Both are evaluated in float64; their terms are at
most about 15 at M = 128, so the rounding is about 1e-14.  Two formulations are certified (sigma = M and sigma = 1,
gamma = sqrt(tau)); for g = 2 an independent CVXPY model (r^2 as a quadratic term, no power cone, solved by
Clarabel through CVXPY) is also certified with Clarabel's multiplier.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_power.py      Writes results/jko_power.json.
"""
import json, os, time
import numpy as np
import cvxpy as cp

os.environ.setdefault("OMP_NUM_THREADS", "1")
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))


def reduced_value_pow(nu, nu0, tau, p, g):
    dx = 1.0 / nu.shape[0]
    m = jc.optimal_momentum(nu, nu0, p)
    return float(dx * np.sum(m * m / nu) / (2 * tau) + dx * np.sum(nu ** g))


def cvxpy_quadratic(nu0, tau, p):
    M = nu0.shape[0]
    dx = 1.0 / M
    L = jc.dense_operator(p, M)
    gm = np.sqrt(tau)
    nu, mp = cp.Variable(M), cp.Variable(M)          # m = sqrt(tau) m'
    action = sum(cp.quad_over_lin(mp[i], nu[i]) for i in range(M)) * (dx / 2)
    prob = cp.Problem(cp.Minimize(action + dx * cp.sum_squares(nu)), [gm * (L @ mp) == nu - nu0])
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12, max_iter=400)
    return nu.value, prob.status


def main():
    M = 128
    p = jc.symbol(M)
    Ld = jc.dense_operator(p, M)
    nu0 = jc.initial_datum(16, M)
    rows = []
    for g in (2.0, 3.0):
        for tau in (1e-6, 1e-4, 1e-3):
            row = {"power": g, "tau": tau}
            for name, sigma in (("sigmaM", float(M)), ("sigma1", 1.0)):
                s = jc.default_settings(tol=1e-12)
                r = jc.solve_step(nu0, tau, p, form="L", ent="pow", power=g, sigma=sigma, settings=s, Ldense=Ld)
                row[name] = {"status": r["status"], "iterations": r["iterations"], "solve_time": r["solve_time"],
                             "upper": r["upper"], "lower": r["lower"], "gap": r["gap_abs"],
                             "kkt_residual_positive_part_only": r["kkt_residual"], "min_nu": float(r["nu"].min()),
                             "n_below_1e-9": int((r["nu"] < 1e-9).sum())}
                row[name + "_nu"] = r["nu"]
                row[name + "_chi"] = r["chi"]
            row["upper_diff_sigmaM_sigma1"] = row["sigmaM"]["upper"] - row["sigma1"]["upper"]
            row["max_abs_diff_sigmaM_sigma1"] = float(np.abs(row.pop("sigmaM_nu") - row.pop("sigma1_nu")).max())
            if g == 2.0:
                nu_cv, st = cvxpy_quadratic(nu0, tau, p)
                nu_cv = jc.make_feasible(nu_cv)
                up = reduced_value_pow(nu_cv, nu0, tau, p, g)
                row["cvxpy"] = {"status": st, "upper": up,
                                "gap_with_clarabel_chi": up - row["sigmaM"]["lower"],
                                "max_abs_diff_vs_sigmaM": float(np.abs(nu_cv - jc.solve_step(
                                    nu0, tau, p, form="L", ent="pow", power=g, sigma=float(M),
                                    settings=jc.default_settings(tol=1e-12), Ldense=Ld)["nu"]).max())}
            row.pop("sigmaM_chi"), row.pop("sigma1_chi")
            rows.append(row)
            print(json.dumps(row), flush=True)
    summary = {"gap_max": max(max(r["sigmaM"]["gap"], r["sigma1"]["gap"]) for r in rows),
               "gap_max_no_vacuum": max(max(r["sigmaM"]["gap"], r["sigma1"]["gap"]) for r in rows
                                        if r["sigmaM"]["min_nu"] > 1e-6),
               "upper_diff_max": max(abs(r["upper_diff_sigmaM_sigma1"]) for r in rows)}
    print(json.dumps(summary))
    json.dump({"summary": summary, "rows": rows}, open(os.path.join(HERE, "results", "jko_power.json"), "w"),
              indent=1)
    print("wrote results/jko_power.json")


if __name__ == "__main__":
    main()
