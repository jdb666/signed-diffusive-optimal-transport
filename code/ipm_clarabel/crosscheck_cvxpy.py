#!/usr/bin/env python3
"""Cross-check of geodesic_clarabel on small grids against an independent CVXPY model.

The CVXPY model uses the original variables (nu, m), the atom quad_over_lin for each grid value,
the constraint L m^j = nu^{j+1} - nu^j with all N M rows (L built here from the frequencies, not
from the reference symbol), and nu >= 0.  CVXPY hands it to two solvers:
  * Clarabel (tol 1e-11 gap and feasibility, 1e-14 absolute gap, qdldl, one thread).  This checks
    the formulation, not the solver: it is the same interior-point code as the native model.
  * SCS 3.3.1 (operator splitting, eps_abs = eps_rel = 1e-10, up to 2e6 iterations), a solver
    independent of Clarabel.  Its value is not certified; it is compared with the native bracket.
The native solve (tol 1e-11) gives the rigorous bracket [D, J] of geodesic_clarabel.analyse.

Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel taskset -c 16-23 python3 crosscheck_cvxpy.py
Writes results/geodesic_crosscheck.json.
"""

from __future__ import annotations

import json
import time
import warnings

import numpy as np

warnings.filterwarnings("ignore")
import cvxpy as cp  # noqa: E402

import geodesic_clarabel as gc  # noqa: E402


def l_operator(metric: str, M: int) -> np.ndarray:
    k = np.fft.rfftfreq(M, d=1.0 / M)                 # 0..K
    w = 2.0 * np.pi * k
    sym = w ** 2 if metric == "diffusive" else 1j * w  # -d_xx and d_x, the code's sign convention
    return np.fft.irfft(sym[:, None] * np.fft.rfft(np.eye(M), axis=0), n=M, axis=0)


def cvxpy_solve(metric: str, case: str, M: int, N: int, solver: str = "CLARABEL"):
    dx, h = 1.0 / M, 1.0 / N
    nu0, nuN = gc.endpoint_data(case, M)
    L = l_operator(metric, M)
    nu = cp.Variable((N - 1, M), nonneg=True)
    m = cp.Variable((N, M))
    rows = [nu0] + [nu[j] for j in range(N - 1)] + [nuN]
    terms, cons = [], []
    for j in range(N):
        omega = 0.5 * (rows[j] + rows[j + 1])
        cons.append(L @ m[j] == rows[j + 1] - rows[j])
        for i in range(M):
            terms.append(cp.quad_over_lin(m[j, i], omega[i]))
    objective = cp.Minimize(dx / (2.0 * h) * cp.sum(cp.hstack(terms)))
    problem = cp.Problem(objective, cons)
    t0 = time.perf_counter()
    if solver == "CLARABEL":
        problem.solve(solver=cp.CLARABEL, tol_gap_abs=1e-14, tol_gap_rel=1e-11, tol_feas=1e-11,
                      direct_solve_method="qdldl", max_threads=1)
    else:
        problem.solve(solver=cp.SCS, eps_abs=1e-10, eps_rel=1e-10, max_iters=2_000_000,
                      acceleration_lookback=10)
    seconds = time.perf_counter() - t0
    path = np.vstack([nu0[None], nu.value, nuN[None]])
    return problem.status, float(problem.value), path, seconds


def main() -> None:
    out = []
    for metric in ("diffusive", "w2"):
        for case in ("peaked", "creneau", "diffuse"):
            for M, N in ((15, 8), (21, 6)):
                status, value, path_cvx, t_cvx = cvxpy_solve(metric, case, M, N)
                s_status, s_value, s_path, t_scs = cvxpy_solve(metric, case, M, N, solver="SCS")
                prob = gc.build(metric, case, M, N)
                res = gc.solve(prob, tol=1e-11)
                ana, u, path_f = gc.analyse(prob, res)
                J, D = ana["J_upper"], ana["D_hard"]
                inner_c, inner_x, inner_s = u["path"][1:-1], path_cvx[1:-1], s_path[1:-1]
                row = dict(metric=metric, case=case, M=M, N=N,
                           cvxpy_status=status, cvxpy_value=value, cvxpy_seconds=t_cvx,
                           scs_status=s_status, scs_value=s_value, scs_seconds=t_scs,
                           native_status=res["status"], native_value=ana["G_clarabel"],
                           native_J_upper=J, native_D_hard=D, native_bracket_rel=ana["bracket_rel"],
                           cvxpy_J_exact=gc.exact_value(gc.clip_path(path_cvx, 1.0 / M), metric)[0],
                           rel_diff_value=abs(value - J) / J,
                           scs_rel_diff_value=(s_value - J) / J,
                           scs_value_minus_D_rel=(s_value - D) / J,
                           D_below_cvxpy=bool(D <= value), D_below_scs=bool(D <= s_value),
                           max_density_diff=float(np.max(np.abs(inner_c - inner_x))),
                           scs_max_density_diff=float(np.max(np.abs(inner_c - inner_s))),
                           native_iterations=res["iterations"])
                out.append(row)
                print({k: (f"{v:.10e}" if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
    (gc.HERE / "results").mkdir(exist_ok=True)
    (gc.HERE / "results" / "geodesic_crosscheck.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
