#!/usr/bin/env python3
"""Checks of the operator L and of the scalings against the reference code (run_jko_sweep.build), M = 128.

  * L = d_xx with rfft symbol -freq_k^2, Nyquist mode k = M/2 kept with -(pi M)^2: symmetric, rank M - 1, L 1 = 0;
    the rank of the equality block [-I, gamma L] of the conic program is M (no rank defect);
  * the code's C (symbol +1/freq^2) satisfies C L f = -(f - mean f): its momenta are the negatives of the paper's;
  * the code computes freq in float32 (torch.fft.rfftfreq default dtype): relative symbol error 1.5e-7 (measured,
    float32_symbol_relative_error_max).  Effect of the float64 operator on one step (the first step of m = 16,
    tau = 1e-6, and the last step), in the sup norm AND in the paper's dx-weighted L1 norm <|.|, 1> (the norm of
    Corollary "Certified step"), and on the whole m = 16 flow.  This perturbs the grid problem; it is not a defect
    of the certificate, which certifies the problem with the operator actually used;
  * the reduced value J of jko_clarabel equals the code's step objective at the same density.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_operator_check.py
Writes results/jko_operator_check.json.
"""
import json, math, os, sys, warnings
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "notebook"))


def main():
    import torch
    import run_jko_sweep as jko
    import jko_clarabel as jc
    torch.set_num_threads(4)
    M = 128
    l1 = lambda a, b: float(np.abs(a - b).sum() / M)
    p32, p64 = jc.symbol(M, True), jc.symbol(M, False)
    L = jc.dense_operator(p32, M)
    dx, grid, C = jko.build(M)
    f = np.random.default_rng(0).standard_normal(M)
    Cf = C(torch.tensor(jc.apply_symbol(p32, f))).numpy()
    freq_code = (2 * math.pi * torch.fft.rfftfreq(M, d=dx)).to(torch.float64).numpy()
    gamma = 1e-3
    eq = np.hstack([-np.eye(M), gamma * L])
    out = {
        "L_symmetric_defect": float(np.abs(L - L.T).max()), "L_rank": int(np.linalg.matrix_rank(L)),
        "L_times_one": float(np.abs(L @ np.ones(M)).max()), "L_max_entry": float(np.abs(L).max()),
        "nyquist_symbol": float(p32[-1]), "minus_pi_M_squared": -(math.pi * M) ** 2,
        "rank_equality_block": int(np.linalg.matrix_rank(eq)),
        "code_C_L_plus_P0_defect": float(np.abs(Cf + (f - f.mean())).max()),
        "replica_of_code_frequencies_defect": float(np.abs(jc.frequencies(M, True) - freq_code).max()),
        "float32_symbol_relative_error_max": float(np.abs(p32[1:] / p64[1:] - 1).max()),
        "initial_datum_vs_code": float(np.abs(jc.initial_datum(16, M) - jko.initial_datum(16, M).numpy()).max()),
        "log_edges_vs_code": float(np.abs(jc.log_edges() - jko.log_edges(48, 1e-6, 1e-2)).max()),
    }
    d = np.load(os.path.join(HERE, "..", "results", "jko_notebook", "jko_m16.npz"))
    for k in (0, 47):
        tau = float(d["t"][k + 1] - d["t"][k])
        r32 = jc.solve_step_robust(d["nus"][k], tau, p32)
        r64 = jc.solve_step_robust(d["nus"][k], tau, p64)
        h32 = jc.hp_certificate(r32["nu"], r32["chi"], d["nus"][k], tau, p32)
        out["step%d" % k] = {"tau": tau,
                             "sup_nu_float64_minus_float32_operator": float(np.abs(r64["nu"] - r32["nu"]).max()),
                             "L1_nu_float64_minus_float32_operator": l1(r64["nu"], r32["nu"]),
                             "value_difference": r64["upper"] - r32["upper"],
                             "sup_nu32_minus_stored": float(np.abs(r32["nu"] - d["nus"][k + 1]).max()),
                             "L1_nu32_minus_stored": l1(r32["nu"], d["nus"][k + 1]),
                             "sup_nu64_minus_stored": float(np.abs(r64["nu"] - d["nus"][k + 1]).max()),
                             "L1_nu64_minus_stored": l1(r64["nu"], d["nus"][k + 1]),
                             "rigorous_L1_bound_float32_step": h32["l1_bound_ub"],
                             "gap32": r32["gap_abs"], "gap64": r64["gap_abs"]}
        nu_t = torch.tensor(r32["nu"]); nuk_t = torch.tensor(d["nus"][k])
        raw = C(nu_t - nuk_t); inv = 1.0 / nu_t
        m = raw - (raw * inv).sum() / inv.sum()
        code_val = float((0.5 / tau) * ((m * m * inv).sum() * dx) + (nu_t * torch.log(nu_t)).sum() * dx)
        out["step%d" % k]["J_minus_code_objective"] = r32["upper"] - code_val
    warnings.simplefilter("ignore")
    f32, f64 = jc.flow(16, M, code_freq=True), jc.flow(16, M, code_freq=False)
    dn = np.abs(f64["nus"] - f32["nus"])
    out["flow_m16"] = {"sup_max_over_times": float(dn.max()), "L1_max_over_times": float((dn.sum(1) / M).max()),
                       "sup_final": float(dn[-1].max()), "L1_final": float(dn[-1].sum() / M)}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "results", "jko_operator_check.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
