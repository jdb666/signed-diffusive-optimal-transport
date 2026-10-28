#!/usr/bin/env python3
"""LaTeX tables of the vanishing investigation, for Appendix C of v2/jko_ipm_note/jko_clarabel.tex.

Reads results/jko_dip_study.json, results/jko_vacuum_survey.json and results/jko_inner_problem.json, and writes
the table bodies into the note's tables/ folder (the note \\input's them), so that every number comes from the data:
  vac_dip_grids.tex     the flow p = 16 of data (59): depth of the dip on six discretizations, and its extrapolation;
  vac_fixed_time.tex    min_x nu(t) at fixed times as eps -> 0 (finest grid);
  vac_survey.tex        the refinement survey: all data, three time grids, M = 256;
  vac_scaling.tex       time of the dip against delta, and the fitted exponents;
  vac_inner.tex         every run of the inner problem, with its checks and verdict.
Run:  python3 make_vacuum_tables.py
"""
import json, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "jko_ipm_note_tables")


def tex(v: float, d: int = 2, sci: bool = False) -> str:
    """v with d significant digits: plain between 1e-2 and 1e3 (unless sci), else a.b x 10^k, in LaTeX."""
    if v == 0:
        return r"\(0\)"
    v = float("%.*e" % (d - 1, v))            # round first, so that 9.98e-5 becomes 1.0e-4
    k = int(np.floor(np.log10(abs(v))))
    if not sci and -2 <= k < 3:
        return r"\(%s\)" % ("%.*f" % (max(d - 1 - k, 0), v))
    m = v / 10 ** k
    if d == 1 or abs(m - 1) < 1e-9 and d == 1:
        return r"\(10^{%d}\)" % k if abs(m - 1) < 1e-9 else r"\(%d\cdot10^{%d}\)" % (round(m), k)
    return r"\(%.*f\cdot10^{%d}\)" % (d - 1, m, k)


def fix(v: float, d: int = 3) -> str:
    return r"\(%.*f\)" % (d, v)


def extrapolate(a1: float, a2: float, a3: float):
    """Limit of a sequence with geometric differences: a3 + d2 rho / (1 - rho), rho = d2 / d1."""
    d1, d2 = a2 - a1, a3 - a2
    rho = d2 / d1 if d1 != 0 else float("nan")
    lim = a3 + d2 * rho / (1 - rho) if 0 < rho < 1 else float("nan")
    return rho, lim


def eps_tex(e: float) -> str:
    return r"\(10^{%d}\)" % round(np.log10(e))


def dip_grids():
    rows = json.load(open(os.path.join(RES, "jko_dip_study.json")))["rows"]
    get = {(r["grid"], r["eps"]): r for r in rows}
    eps = sorted({r["eps"] for r in rows}, reverse=True)
    lines = []
    for e in eps:
        v = [get[(g, e)]["ratio_min"] for g in ("paper", "fine", "early", "early2", "early4")]
        rho, lim = extrapolate(*v[2:])
        m256 = get[("M256", e)]["ratio_min"]
        r4 = get[("early4", e)]
        lines.append(" & ".join([eps_tex(e)] + [fix(x) for x in v] + [fix(m256), fix(rho, 2), fix(lim)] +
                                [tex(r4["t_min"], sci=True), tex(r4["min_value"], sci=True)]) + r"\\")
    steps = [get[(g, eps[0])]["steps"] for g in ("paper", "fine", "early", "early2", "early4")]
    open(os.path.join(OUT, "vac_dip_grids.tex"), "w").write("\n".join(lines) + "\n")
    return steps


def fixed_time():
    rows = [r for r in json.load(open(os.path.join(RES, "jko_dip_study.json")))["rows"] if r["grid"] == "early4"]
    T = (3e-6, 1e-5, 3e-5, 1e-4, 2e-4)
    lines = []
    for r in sorted(rows, key=lambda r: -r["eps"]):
        t = np.array(r["t"]); mn = np.array(r["ratio"]) * r["min0"]
        vals = [float(np.interp(np.log(s), np.log(t[1:]), mn[1:])) for s in T]
        lines.append(" & ".join([eps_tex(r["eps"]), tex(r["min0"], sci=True)] + [tex(v, sci=True) for v in vals]) + r"\\")
    open(os.path.join(OUT, "vac_fixed_time.tex"), "w").write("\n".join(lines) + "\n")


def label(r) -> str:
    if r["kind"] == "iso":
        return r"\(\delta+\sin^{%d}\), \(\delta=%s\)" % (2 * r["a"], eps_tex(r["b"])[2:-2])
    if r["kind"] == "two":
        return r"two bumps, \(\varepsilon=%s\)" % eps_tex(r["b"])[2:-2]
    return r"data (59), \(p=%d\), \(\varepsilon=%s\)" % (r["a"], eps_tex(r["b"])[2:-2])


def survey():
    rows = json.load(open(os.path.join(RES, "jko_vacuum_survey.json")))["rows"]
    order = []
    for r in rows:
        if r["datum"] not in order:
            order.append(r["datum"])
    def key(d):
        r = next(x for x in rows if x["datum"] == d)
        return ({"iso": 0, "two": 1, "dlss": 2}[r["kind"]], r["a"], -r["b"])
    lines = []
    for d in sorted(order, key=key):
        rr = {(x["level"], x["M"]): x for x in rows if x["datum"] == d}
        v = [rr[(l, 128)]["ratio"] for l in ("L1", "L2", "L3")]
        rho, lim = extrapolate(*v)
        r3 = rr[("L3", 128)]
        m256 = fix(rr[("L3", 256)]["ratio"], 4) if ("L3", 256) in rr else "--"
        fb = max(x["fallbacks"] for x in rr.values())
        unc = sum(x["uncertified"] for x in rr.values())
        dip = v[2] < 0.9999
        lines.append(" & ".join([label(r3), tex(r3["contrast0"], 1, sci=True)] + [fix(x, 4) for x in v] +
                                [fix(rho, 2) if dip and np.isfinite(rho) else "--", m256,
                                 tex(r3["t_inf"], sci=True) if dip else "--", fix(r3["x_inf"]) if dip else "--",
                                 r"\(%d\,/\,%d\)" % (unc, fb)]) + r"\\")
    open(os.path.join(OUT, "vac_survey.tex"), "w").write("\n".join(lines) + "\n")


def scaling():
    rows = [r for r in json.load(open(os.path.join(RES, "jko_vacuum_survey.json")))["rows"]
            if r["kind"] == "iso" and r["level"] == "L3" and r["M"] == 128 and r["a"] > 1]
    lines = []
    for q in (2, 4, 8):
        rr = sorted([r for r in rows if r["a"] == q], key=lambda r: -r["b"])
        d = np.array([r["b"] for r in rr]); t = np.array([r["t_inf"] for r in rr])
        slope = np.polyfit(np.log(d), np.log(t), 1)[0]
        T = t * d ** (-2.0 / q)
        lines.append(" & ".join([r"\(%d\)" % (2 * q)] + [tex(x, sci=True) for x in t] + [fix(slope, 2), fix(2.0 / q, 2)] +
                                [tex(x, sci=True) for x in T]) + r"\\")
    open(os.path.join(OUT, "vac_scaling.tex"), "w").write("\n".join(lines) + "\n")


def inner():
    rows = json.load(open(os.path.join(RES, "jko_inner_problem.json")))["rows"]
    lines = []
    for r in sorted(rows, key=lambda r: (r["q"], r["L"], r["M"], r["den"])):
        ld = r.get("logdiff_at_min_dip")
        bad = r["uncertified"] > 0 or (ld is not None and ld >= 1e-3)
        main = r["den"] == 94 and (r["M"] == max(128, 32 * r["L"]) or (r["L"] == 16 and r["M"] == 256))
        role = "discarded" if bad else ("main" if main else ("space check" if r["den"] == 94 else "time check"))
        lines.append(" & ".join([r"\(%d\)" % (2 * r["q"]), r"\(%d\)" % r["L"], r"\(%d\)" % r["M"],
                                 r"\(%d\)" % r["steps"], tex(r["delta"], sci=True), tex(r["contrast0"], 1, sci=True), fix(r["c"], 4),
                                 tex(r["T_inf"], sci=True), r"\(%d\,/\,%d\,/\,%d\)" % (r["uncertified"], r["fallbacks"],
                                                                           r["almost_solved"]),
                                 tex(ld, 1, sci=True) if ld is not None else "--", role]) + r"\\")
    open(os.path.join(OUT, "vac_inner.tex"), "w").write("\n".join(lines) + "\n")


def main():
    os.makedirs(OUT, exist_ok=True)
    steps = dip_grids()
    fixed_time()
    survey()
    scaling()
    inner()
    print("steps of the dip-study grids (to t = 2e-4):", steps)
    print("wrote", sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
