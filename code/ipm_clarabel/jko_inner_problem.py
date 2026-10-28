#!/usr/bin/env python3
"""The inner problem of an isolated minimum of order 2q for the DLSS flow, computed with Clarabel.

Data iso(q, delta): nu_0 ~ delta + sin(pi (x - 1/2))^(2q).  DLSS is invariant under nu -> lambda nu and under
x -> s x, t -> s^4 t.  With s = delta^(1/(2q)) = 1/L and the inner variables
    Y = (x - 1/2) L,   T = t L^4,   N = nu / min nu_0,
the datum becomes N_0(Y) = 1 + (L sin(pi Y / L))^(2q) on a periodic interval of length L, which tends to
1 + (pi Y)^(2q) on the line as L -> infinity.  So the relative depth of the dip,
    c_q(L) = inf_t min_x nu(t, x) / min_x nu_0,
and its inner time T_q(L) = t_inf L^4 should converge as L grows; their limits c_q, T_q belong to the inner problem.
Each run uses delta = L^(-2q), M points (16 or 32 per unit of Y), and a time grid scaled by L^(-4):
t_0 = 0, t_1 = T_lo L^-4, ratio 10^(1/den) up to 3e-3 L^-4 (the dip is near T = 1e-4).  Default T_lo = 1e-6,
den = 94; the time check uses T_lo = 1e-7, den = 188.  Each job writes results/inner/<key>.json and .npz as soon as
it ends; --collect merges them into results/jko_inner_problem.json and .npz.
Run:  PYTHONPATH=/home/benamou/.cache/pylib-clarabel python3 jko_inner_problem.py --batch big|small [--workers N]
      python3 jko_inner_problem.py --collect
"""
import argparse, json, os, time
from multiprocessing import Pool

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import jko_clarabel as jc

HERE = os.path.dirname(os.path.abspath(__file__))
T_HI = 3e-3

# (q, L, M, den, T_lo).  Main runs: 32 points per unit of Y for L <= 8, 16 for L = 16.
# Checks: L = 8 with 16 points per unit (M = 128), and the time check (den 188, T_lo 1e-7) at L = 8, M = 128.
BIG = [(2, 8, 256, 94, 1e-6), (2, 16, 256, 94, 1e-6), (3, 8, 256, 94, 1e-6), (3, 16, 256, 94, 1e-6),
       (4, 8, 256, 94, 1e-6), (4, 16, 256, 94, 1e-6), (6, 8, 256, 94, 1e-6)]
SMALL = [(2, 4, 128, 94, 1e-6), (2, 8, 128, 94, 1e-6), (2, 8, 128, 188, 1e-7),
         (3, 4, 128, 94, 1e-6), (4, 4, 128, 94, 1e-6), (4, 8, 128, 94, 1e-6), (4, 8, 128, 188, 1e-7),
         (6, 4, 128, 94, 1e-6), (8, 4, 128, 94, 1e-6), (8, 5, 160, 94, 1e-6)]
# Extra: the flatter minima, intermediate L, and the consistency check of the doubtful runs (rerun with it).
EXTRA = [(5, 4, 128, 94, 1e-6), (5, 6, 192, 94, 1e-6), (5, 8, 256, 94, 1e-6),
         (6, 5, 160, 94, 1e-6), (6, 6, 192, 94, 1e-6), (8, 3, 128, 94, 1e-6)]
RECHECK = [(4, 16, 256, 94, 1e-6), (6, 4, 128, 94, 1e-6), (6, 8, 256, 94, 1e-6), (8, 4, 128, 94, 1e-6)]
JOBS = BIG + SMALL + EXTRA
INNER = os.path.join(HERE, "results", "inner")


def edges(L: float, den: int, tlo: float) -> np.ndarray:
    e = 1.0 / den
    k = int(np.ceil(np.log10(T_HI / tlo) / e)) + 1
    return np.concatenate(([0.0], tlo * 10.0 ** (e * np.arange(k)) / L ** 4))


def key_of(job) -> str:
    q, L, M, den, tlo = job
    return "q%d_L%d_M%d_r%d_t%.0e" % (q, L, M, den, tlo)


def datum(q: int, L: float, M: int) -> np.ndarray:
    x = np.arange(M) / M
    nu = L ** (-2.0 * q) + np.sin(np.pi * (x - 0.5)) ** (2 * q)
    return nu / (nu.sum() / M)


def run(job):
    q, L, M, den, tlo = job
    ed = edges(L, den, tlo)
    nu0 = datum(q, L, M)
    t0 = time.perf_counter()
    rec = jc.flow(16, M, edges=ed, nu_start=nu0, on_uncertified="warn")
    wall = time.perf_counter() - t0
    nus = np.asarray(rec["nus"])
    mn = nus.min(axis=1)
    k = int(np.argmin(mn))
    x = np.arange(M) / M
    # pointwise primal-dual consistency: the Gibbs density w = e^s / <e^s, 1> of the multiplier, s = chi + tau/2 (L chi)^2,
    # equals the minimizer at an exact solution; compare it with the computed density at every step
    p = jc.symbol(M)
    cons_all, cons_min = [], []
    for j, chi in enumerate(rec["chi"]):
        tau = float(ed[j + 1] - ed[j])
        sv = chi + 0.5 * tau * jc.apply_symbol(p, chi) ** 2
        w = np.exp(sv - sv.max())
        w /= w.sum() / M
        dlog = np.abs(np.log(w) - np.log(nus[j + 1]))
        cons_all.append(float(dlog.max()))
        cons_min.append(float(dlog[np.argmin(nus[j + 1])]))
    kk = max(k - 1, 0)
    row = {"key": key_of(job), "q": q, "L": L, "M": M, "den": den, "T_lo": tlo, "delta": L ** (-2.0 * q),
            "steps": len(ed) - 1, "contrast0": float(nu0.max() / mn[0]), "c": float(mn[k] / mn[0]),
            "T_inf": float(ed[k] * L ** 4), "x_inf": float(x[np.argmin(nus[k])]),
            "uncertified": int(sum(not c for c in rec["certified"])), "fallbacks": int(sum(rec["fallback"])),
            "almost_solved": int(sum(s != "Solved" for s in rec["status"])), "wall": wall,
            "logdiff_at_min_dip": cons_min[kk], "logdiff_at_min_max": float(max(cons_min)),
            "logdiff_all_max": float(max(cons_all)),
            "_cons_min": np.array(cons_min), "_cons_all": np.array(cons_all),
            "_T": ed * L ** 4, "_N": mn / mn[0], "_Y": (x - 0.5) * L, "_prof": nus[k] / mn[0], "_N0": nu0 / mn[0]}
    arrays = {k_: row.pop(k_) for k_ in [k_ for k_ in row if k_.startswith("_")]}
    os.makedirs(INNER, exist_ok=True)
    np.savez_compressed(os.path.join(INNER, row["key"] + ".npz"), **arrays)
    json.dump(row, open(os.path.join(INNER, row["key"] + ".json"), "w"), indent=1)
    return row


def collect():
    rows, arrays = [], {}
    for f in sorted(os.listdir(INNER)):
        if f.endswith(".json"):
            r = json.load(open(os.path.join(INNER, f)))
            rows.append(r)
            A = np.load(os.path.join(INNER, f[:-5] + ".npz"))
            for k in A.files:
                arrays[r["key"] + "_" + k.lstrip("_")] = A[k]
    out = os.path.join(HERE, "results", "jko_inner_problem")
    json.dump({"note": __doc__, "rows": rows}, open(out + ".json", "w"), indent=1)
    np.savez_compressed(out + ".npz", **arrays)
    rows.sort(key=lambda r: (r["q"], r["L"], r["M"], r["den"]))
    print("%-3s %-3s %-4s %-4s %-6s %-9s %-6s %-8s %-9s %-6s %s" % ("q", "L", "M", "den", "T_lo", "delta", "steps",
                                                                  "c_q(L)", "T_q(L)", "x_inf", "unc/fb/AS"))
    for r in rows:
        print("%-3d %-3d %-4d %-4d %-6.0e %-9.2e %-6d %-8.4f %-9.3e %-6.3f %d/%d/%d" % (r["q"], r["L"], r["M"], r["den"],
              r["T_lo"], r["delta"], r["steps"], r["c"], r["T_inf"], r["x_inf"], r["uncertified"], r["fallbacks"],
              r["almost_solved"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", choices=["big", "small", "extra", "recheck", "all"], default=None)
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--collect", action="store_true")
    a = ap.parse_args()
    if a.collect:
        collect()
        return
    jobs = {"big": BIG, "small": SMALL, "extra": EXTRA, "recheck": RECHECK, "all": JOBS}[a.batch or "all"]
    done = {f[:-5] for f in os.listdir(INNER)} if os.path.exists(INNER) else set()
    if a.batch != "recheck":
        jobs = [j for j in jobs if key_of(j) not in done]
    jobs.sort(key=lambda j: -(j[2] ** 3 * len(edges(j[1], j[3], j[4]))))   # longest first
    t0 = time.time()
    with Pool(a.workers or max(1, len(jobs))) as pool:
        for r in pool.imap_unordered(run, jobs):
            print("done %-28s c=%.4f T=%.3e  %.0f s" % (r["key"], r["c"], r["T_inf"], r["wall"]), flush=True)
    print("batch wall %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
