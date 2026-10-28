"""Cross-check of jko_clarabel.build/solve_step against an independent CVXPY model (solver CLARABEL).

Small instances (M = 16 and 15, the data (59) with exponent 16, tau = 1e-4 and 1e-6).  CVXPY model:
  minimize (dx/tau) sum_i quad_over_lin(m_i, 2 nu_i)... written as (dx/(2 tau)) sum_i quad_over_lin(m_i, nu_i)
           + dx sum_i (-entr(nu_i) - nu_i + 1)
  subject to L m == nu - nu0.
The native model is run with the momentum scales gamma = 1, the a priori estimate, and sqrt(tau) (default).
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_cvxpy_check.py
Writes results/jko_cvxpy_check.json.
"""
import json, math, os, sys, time
import numpy as np
import cvxpy as cp
import jko_clarabel as jc


def cvxpy_step(nu0, tau, p):
    M = nu0.shape[0]
    dx = 1.0 / M
    L = jc.dense_operator(p, M)
    nu, m = cp.Variable(M), cp.Variable(M)
    action = sum(cp.quad_over_lin(m[i], nu[i]) for i in range(M)) * (dx / (2 * tau))
    ent = dx * cp.sum(-cp.entr(nu) - nu + 1)
    prob = cp.Problem(cp.Minimize(action + ent), [L @ m == nu - nu0])
    t0 = time.perf_counter()
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12, max_iter=400)
    return prob.value, nu.value, m.value, prob.status, time.perf_counter() - t0


HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rows = []
    for M in (16, 15):
        p = jc.symbol(M)
        nu0 = jc.initial_datum(16, M)
        for tau in (1e-4, 1e-6):
            val_cv, nu_cv, m_cv, st_cv, t_cv = cvxpy_step(nu0, tau, p)
            res = {}
            for form in ("L", "C"):
                for gamma in (1.0, "auto", "sqrt"):
                    r = jc.solve_step(nu0, tau, p, form=form, gamma=gamma)
                    res["%s_gamma%s" % (form, gamma)] = {
                        "status": r["status"], "iterations": r["iterations"], "obj_primal": r["obj_primal"],
                        "upper": r["upper"], "lower": r["lower"],
                        "obj_minus_cvxpy": r["obj_primal"] - val_cv,
                        "max_abs_nu_diff": float(np.abs(r["nu_raw"] - nu_cv).max()),
                        "max_abs_m_diff": float(np.abs(r["m_raw"] - m_cv).max())}
            J_cv = jc.reduced_value(jc.make_feasible(nu_cv), nu0, tau, p)
            row = {"M": M, "tau": tau, "cvxpy_status": st_cv, "cvxpy_value": val_cv, "cvxpy_reduced_J": J_cv,
                   "cvxpy_time": t_cv, "native": res}
            rows.append(row)
            print("M=%d tau=%.0e cvxpy %s value %.15f" % (M, tau, st_cv, val_cv))
            for k, v in res.items():
                print("   %-12s %-8s it=%3d  obj-cvx=% .2e  |dnu|=%.2e |dm|=%.2e  upper-lower=%.2e"
                      % (k, v["status"], v["iterations"], v["obj_minus_cvxpy"], v["max_abs_nu_diff"],
                         v["max_abs_m_diff"], v["upper"] - v["lower"]))
    json.dump(rows, open(os.path.join(HERE, "results", "jko_cvxpy_check.json"), "w"), indent=1)
    print("wrote results/jko_cvxpy_check.json")


if __name__ == "__main__":
    main()
