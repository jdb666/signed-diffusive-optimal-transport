#!/usr/bin/env python3
"""Collect the Clarabel geodesic results and print the tables.

Reads   results/geodesic_runs/*.json        (one record per run, vacuum-safe upper bound v2)
        results/geodesic_references/*.json  (NK, DR-S and Clarabel re-timed in one pinned process)
        results/geodesic_stress.json        (stress cases, run_geodesic_stress.py)
Writes  results/geodesic_main.json, geodesic_scaling.json, geodesic_refinement.json,
        geodesic_comparison.json.
The records of the first version (upper bound by clipping only) are kept in
results/geodesic_runs/superseded/ and are not read.

Run:  python3 make_geodesic_tables.py      (no Clarabel needed)

Conventions.  "Bracket" is the relative width (J - D)/J of the rigorous interval [D, J] for the
optimal value G_*.  Rigorous means rigorous up to float64 rounding; the long-double columns give
the change of J and D when both are recomputed in 80-bit arithmetic.  Times are wall seconds of
setup + solve (Clarabel), with the CPUs the process was pinned to (taskset): CPU 0 is one
hyperthread of P-core 0; 0-7 are P-cores 0-3 with both hyperthreads; 16-23 are E-cores.
"""

from __future__ import annotations

import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "results" / "geodesic_runs"
REFS = HERE / "results" / "geodesic_references"
STRESS = HERE / "results" / "geodesic_stress.json"
CASES = [(m, c) for m in ("diffusive", "w2") for c in ("peaked", "creneau", "diffuse")]
OP = {"diffusive": "d_xx", "w2": "-d_x"}
PAIR = {"peaked": "peaked", "creneau": "box", "diffuse": "diffuse"}


def load(stem: str):
    path = RUNS / f"{stem}.json"
    return json.loads(path.read_text()) if path.exists() else None


def e(x, d=2):
    return "--" if x is None else f"{x:.{d}e}"


def sig(x, n=7):
    return "--" if x is None else f"{x:.{n - 1}e}"


def cpus(r) -> str:
    aff = r.get("machine", {}).get("start", {}).get("cpu_affinity")
    if not aff:
        return "?"
    if len(aff) == 1:
        return f"cpu{aff[0]}"
    return f"{aff[0]}-{aff[-1]}" if aff == list(range(aff[0], aff[-1] + 1)) else ",".join(map(str, aff))


def timing(r) -> dict:
    t = r.get("timing")
    if t is None:
        w = [x["wall_seconds"] for x in r["runs"]]
        t = dict(repeats=len(w), wall_median=statistics.median(w), wall_min=min(w), wall_max=max(w))
    return t


def tstr(r) -> str:
    t = timing(r)
    if t["repeats"] == 1:
        return f"{t['wall_median']:.3g} (x1)"
    return f"{t['wall_median']:.3g} [{t['wall_min']:.3g}, {t['wall_max']:.3g}] (x{t['repeats']})"


def ld(a) -> float | None:
    x = a.get("long_double")
    if not x:
        return None
    return max(abs(x["J_minus_J_ld_rel"]), abs(x["D_minus_D_ld_rel"]))


def bracket_of(a, name):
    c = a.get("J_candidates", {}).get(name)
    if c is None or c["J"] is None:
        return None
    return (c["J"] - a["D_hard"]) / c["J"]


# ------------------------------------------------------------------------------------- rows

def main_rows(suffix: str = "qdldl1_C"):
    rows = []
    for metric, case in CASES:
        r = load(f"{metric}_{case}_M63_N64_{suffix}")
        if r is None:
            continue
        a, ref = r["analysis"], r["references"]
        row = dict(
            metric=metric, case=case, M=63, N=64, status=r["status"], iterations=r["iterations"],
            cpus=cpus(r), timing=timing(r), loadavg=r.get("machine", {}).get("start", {}).get("loadavg"),
            method=r["method"], threads=r["threads"], settings=r.get("extra_settings"),
            G_clarabel=a["G_clarabel"], G_clarabel_dual=a["G_clarabel_dual"],
            min_nu=a["min_nu"], smallest=a["smallest_densities"][:4], count_below=a["count_below"],
            count_midpoint_below=a["count_midpoint_below"], count_negative=a["count_negative"],
            nk_value=ref.get("nk_value"), nk_lower_bound=ref.get("nk_lower_bound"),
            nk_rel_gap=((ref["nk_value"] - ref["nk_lower_bound"]) / ref["nk_value"]) if "nk_value" in ref else None,
            nk_primal_seconds=ref.get("nk_primal_seconds"), nk_dual_seconds=ref.get("nk_dual_seconds"),
            drs_value=ref.get("drs_best_value", ref.get("drs_value")),
            drs_seconds_to_nk=ref.get("drs_seconds_to_nk"), drs_seconds_3000=ref.get("drs_seconds_3000"),
            r_prim=r["clarabel"]["r_prim"], r_dual=r["clarabel"]["r_dual"], gap_rel=r["clarabel"]["gap_rel"],
            peak_mb=r["memory_mb"]["peak"], nnzA=r["nnzA"], nnzL=r["clarabel"]["nnzL"],
        )
        if r.get("nonneg", True):
            row.update(
                J=a["J_upper"], D_hard=a["D_hard"], bracket_rel=a["bracket_rel"],
                J_choice=a["J_choice"], mix_best_e=a.get("mix_best_e"),
                bracket_clip=bracket_of(a, "clip"), bracket_slack=bracket_of(a, "slack"),
                bracket_mix_uniform=bracket_of(a, "mix_uniform"), bracket_mix_linear=bracket_of(a, "mix_linear"),
                zero_midpoints_after_clip=a.get("zero_midpoints_after_clip"),
                mass_dev_raw=a["mass_dev_raw"], rescale_factor_dev=a["rescale_factor_dev"],
                clip_change_max=a["clip_change_max"], path_change_max=a["path_change_max"],
                J_minus_reference_code_rel=a["J_upper_minus_reference_rel"],
                reference_clamp_inactive=a["reference_clamp_inactive"],
                long_double_max_rel=ld(a), bracket_rel_ld=(a.get("long_double") or {}).get("bracket_rel_ld"),
                D_kappa_seed=a.get("D_kappa_seed"), bracket_kappa_seed=a.get("bracket_kappa_seed"),
                seed_minus_kappa_rel=a.get("seed_minus_kappa_rel"), D_polished=a.get("D_polished"),
                rel_diff_nk=r.get("rel_diff_nk_value"),
                rel_diff_drs=r.get("rel_diff_drs_best_value", r.get("rel_diff_drs_value")),
                inside_paper_bracket=(bool(ref["nk_lower_bound"] <= a["D_hard"] and a["J_upper"] <= ref["nk_value"])
                                      if "nk_value" in ref else None),
            )
            if "distance_to_nk" in r:
                row.update(dist_nk=r["distance_to_nk"], dist_drs=r["distance_to_drs"],
                           nk_min_density=r["nk_min_density"], drs_zero_values=r["drs_zero_values"],
                           both=r["clarabel_below_1e-6_and_drs_zero"])
        else:
            row.update(J_relaxed_path=a["J_relaxed_path"])
        rows.append(row)
    return rows


def relaxed_rows(main, relaxed):
    """Effect of nu >= 0: uncertified decrease (J - G_relaxed)/J, and a certified lower bound
    (D_nonneg - J_relaxed_path)/J of the true decrease G_* - G_*^relaxed."""
    out = []
    by = {(x["metric"], x["case"]): x for x in main}
    for x in relaxed:
        m = by.get((x["metric"], x["case"]))
        if m is None:
            continue
        out.append(dict(metric=x["metric"], case=x["case"], status=x["status"], min_nu=x["min_nu"],
                        G_relaxed=x["G_clarabel"], J_relaxed_path=x["J_relaxed_path"],
                        J_nonneg=m["J"], D_nonneg=m["D_hard"],
                        decrease_uncertified=(m["J"] - x["G_clarabel"]) / m["J"],
                        decrease_certified_lower=(m["D_hard"] - x["J_relaxed_path"]) / m["J"]))
    return out


def scaling_rows():
    rows = []
    for f in sorted(RUNS.glob("*_M*_N*_*_C.json")):
        r = json.loads(f.read_text())
        a, ref = r["analysis"], r["references"]
        rows.append(dict(
            file=f.name, metric=r["metric"], case=r["case"], M=r["M"], N=r["N"], method=r["method"],
            threads=r["threads"], cpus=cpus(r), status=r["status"], iterations=r["iterations"],
            timing=timing(r), loadavg=r.get("machine", {}).get("start", {}).get("loadavg"),
            seconds_per_iteration=timing(r)["wall_median"] / max(r["iterations"], 1),
            J=a["J_upper"], D_hard=a["D_hard"], bracket_rel=a["bracket_rel"], J_choice=a["J_choice"],
            long_double_max_rel=ld(a), min_nu=a["min_nu"], count_below=a["count_below"],
            peak_mb=r["memory_mb"]["peak"], after_imports_mb=r["memory_mb"]["after_imports"],
            nnzA=r["nnzA"], nnzL=r["clarabel"]["nnzL"], n_variables=r["n_variables"], n_rows=r["n_rows"],
            references={k: v for k, v in ref.items() if k.startswith(("space_", "time_", "refine_", "nk_", "drs_"))},
            rel_diff_space_nk=r.get("rel_diff_space_nk_value"), rel_diff_time_nk=r.get("rel_diff_time_nk_value"),
            rel_diff_refine_drs=r.get("rel_diff_refine_drs_value"),
        ))
    return rows


def refinement_changes():
    """Certified intervals [D_new - J_old, J_new - D_old] for the change of the grid value."""
    out = []

    def get(case, M, N):
        for suf in ("qdldl1_C", "faer8_C"):
            r = load(f"diffusive_{case}_M{M}_N{N}_{suf}")
            if r is not None:
                return r["analysis"]["J_upper"], r["analysis"]["D_hard"], suf
        return None
    for case in ("peaked", "diffuse"):
        for kind, grid in (("time, M=63", [(63, N) for N in (32, 64, 128, 256, 512, 1024)]),
                           ("space, N=64", [(M, 64) for M in (63, 127, 255, 511)])):
            prev = None
            for M, N in grid:
                cur = get(case, M, N)
                if cur is None:
                    continue
                row = dict(case=case, refinement=kind, M=M, N=N, J=cur[0], D=cur[1],
                           bracket_rel=(cur[0] - cur[1]) / cur[0], run=cur[2])
                if prev is not None:
                    lo, hi = cur[1] - prev[0], cur[0] - prev[1]
                    row.update(change_low=lo, change_high=hi, change_mid=0.5 * (lo + hi),
                               change_half_width_rel=0.5 * (hi - lo) / abs(0.5 * (lo + hi)))
                    if out and "change_low" in out[-1] and out[-1]["case"] == case and out[-1]["refinement"] == kind:
                        row["ratio_previous_change"] = out[-1]["change_mid"] / row["change_mid"]
                        row["ratio_bounds"] = [out[-1]["change_low"] / hi, out[-1]["change_high"] / lo]
                out.append(row)
                prev = cur
    return out


def comparison_rows():
    rows = []
    for metric, case in CASES:
        f = REFS / f"{metric}_{case}_threads1.json"
        if not f.exists():
            continue
        r = json.loads(f.read_text())
        clar = {c["tol"]: c for c in r["clarabel"]}
        c10 = clar[1e-10]
        rows.append(dict(
            metric=metric, case=case, cpus=",".join(map(str, r["machine_start"]["cpu_affinity"])),
            D_star=r["D_star"],
            clarabel_seconds=c10["wall_median"], clarabel_bracket=c10["bracket_rel"], clarabel_err=c10["err"],
            clarabel_sweep=[dict(tol=c["tol"], seconds=c["wall_median"], iterations=c["iterations"],
                                 err=c["err"], bracket=c["bracket_rel"]) for c in r["clarabel"]],
            nk_primal_seconds=r["nk"]["primal_seconds"], nk_cert_seconds=r["nk"]["dual_seconds"],
            nk_err=r["nk"]["err_value"],
            nk_bracket=(r["nk"]["upper_bound"] - r["nk"]["lower_bound"]) / r["nk"]["upper_bound"],
            drs_seconds_3000=r["drs"]["seconds_3000"], drs_cert_seconds=r["drs"]["certificate_seconds"],
            drs_err_3000=r["drs"]["err_best"], drs_bracket_own=r["drs"]["bracket_own"],
            time_to_accuracy=r["time_to_accuracy"],
        ))
    return rows


# ----------------------------------------------------------------------------------- printing

def main() -> None:
    main_data = dict(qdldl=main_rows("qdldl1_C"), faer8=main_rows("faer8_C"),
                     tol1e12=main_rows("qdldl1_C_tol1e-12"), relaxed=main_rows("qdldl1_C_relaxed"),
                     polish=main_rows("qdldl1_C_polish"), equilibrated=main_rows("qdldl1_C_equil"))
    main_data["relaxed_effect"] = relaxed_rows(main_data["qdldl"], main_data["relaxed"])
    (HERE / "results" / "geodesic_main.json").write_text(json.dumps(main_data, indent=1) + "\n")
    sc = scaling_rows()
    (HERE / "results" / "geodesic_scaling.json").write_text(json.dumps(sc, indent=1) + "\n")
    rc = refinement_changes()
    (HERE / "results" / "geodesic_refinement.json").write_text(json.dumps(rc, indent=1) + "\n")
    cmp_ = comparison_rows()
    (HERE / "results" / "geodesic_comparison.json").write_text(json.dumps(cmp_, indent=1) + "\n")

    print("## Six problems, M=63, N=64, tol 1e-10, qdldl, one thread")
    print("| op. | pair | status | it. | wall s, median [min, max] | CPUs | J | D | bracket | long double | NK value (paper) | paper bracket | (J-NK)/NK |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for x in main_data["qdldl"]:
        r = load(f"{x['metric']}_{x['case']}_M63_N64_qdldl1_C")
        print(f"| {OP[x['metric']]} | {PAIR[x['case']]} | {x['status']} | {x['iterations']} | {tstr(r)} | {x['cpus']} | "
              f"{x['J']:.12e} | {x['D_hard']:.12e} | {e(x['bracket_rel'])} | {e(x['long_double_max_rel'], 1)} | "
              f"{x['nk_value']:.9e} | {e(x['nk_rel_gap'], 1)} | {e(x['rel_diff_nk'])} |")

    print("\n## Upper bound: candidate paths (relative brackets) and the size of clip + rescale")
    print("| op. | pair | clip | mix uniform (eps) | mix linear (eps) | slack | chosen | zero midpoints after clip | mass dev. of x | rescale factor - 1 | max clip change | J vs reference code |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for x in main_data["qdldl"]:
        me = x.get("mix_best_e") or {}
        print(f"| {OP[x['metric']]} | {PAIR[x['case']]} | {e(x['bracket_clip'], 3)} | {e(x['bracket_mix_uniform'], 3)} ({e(me.get('uniform'), 0)}) | "
              f"{e(x['bracket_mix_linear'], 3)} ({e(me.get('linear'), 0)}) | {e(x['bracket_slack'], 3)} | {x['J_choice']} | {x['zero_midpoints_after_clip']} | "
              f"{e(x['mass_dev_raw'], 1)} | {e(x['rescale_factor_dev'], 1)} | {e(x['clip_change_max'], 1)} | {e(x['J_minus_reference_code_rel'], 1)} |")

    print("\n## Seeds of the dual: Clarabel's equality multipliers against the paper's -kappa")
    for x in main_data["qdldl"]:
        print(f"  {OP[x['metric']]:5s} {PAIR[x['case']]:8s} bracket z_eq {e(x['bracket_rel'])}  bracket -kappa {e(x['bracket_kappa_seed'])}  "
              f"max|z_eq + kappa|/max|z_eq| {e(x['seed_minus_kappa_rel'], 1)}")

    print("\n## Distances of the densities and vacuum")
    print("| op. | pair | max abs to NK | max abs to DR-S | min nu | #<1e-4 | #<1e-6 | DR-S zeros | both | NK min |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for x in main_data["qdldl"]:
        cb = x["count_below"]
        print(f"| {OP[x['metric']]} | {PAIR[x['case']]} | {e(x['dist_nk']['max_abs'], 1)} | {e(x['dist_drs']['max_abs'], 1)} | "
              f"{e(x['min_nu'], 1)} | {cb['1e-04']} | {cb['1e-06']} | {x['drs_zero_values']} | {x['both']} | {e(x['nk_min_density'], 1)} |")

    for key, title in (("faer8", "faer, 8 threads"), ("tol1e12", "tol 1e-12 (untimed, E-cores)"),
                       ("equilibrated", "Ruiz equilibration on, other settings default (untimed)"),
                       ("polish", "smoothing stages of the paper from the Clarabel seed (untimed)")):
        print(f"\n## {title}")
        for x in main_data[key]:
            r = load(f"{x['metric']}_{x['case']}_M63_N64_" + {"faer8": "faer8_C", "tol1e12": "qdldl1_C_tol1e-12",
                                                               "equilibrated": "qdldl1_C_equil", "polish": "qdldl1_C_polish"}[key])
            extra = ""
            if key == "polish":
                extra = f" D_polished - D = {(x['D_polished'] - x['D_hard']) / x['J']:.1e} (relative)"
            print(f"  {OP[x['metric']]:5s} {PAIR[x['case']]:8s} {x['status']:13s} it={x['iterations']:3d} wall {tstr(r)} {x['cpus']} "
                  f"J={x['J']:.12e} D={x['D_hard']:.12e} bracket={e(x['bracket_rel'])}{extra}")

    print("\n## Without nu >= 0 (relaxed problem, only omega >= 0; no bracket for the relaxed problem)")
    for x in main_data["relaxed_effect"]:
        print(f"  {OP[x['metric']]:5s} {PAIR[x['case']]:8s} {x['status']:8s} min nu={x['min_nu']:.2e} G_relaxed={x['G_relaxed']:.12e} "
              f"decrease (J-G_relaxed)/J={x['decrease_uncertified']:.2e} (uncertified); certified decrease >= {x['decrease_certified_lower']:.2e}")

    print("\n## Scaling (all runs; CPUs = taskset)")
    print("| op. | pair | M | N | solver | CPUs | status | it. | wall s, median [min, max] | s/it. | peak MB | nnz(L) | bracket | long double |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    order = sorted(sc, key=lambda x: (x["metric"], x["case"], x["method"], x["N"] != 64, x["M"], x["N"]))
    for x in order:
        r = json.loads((RUNS / x["file"]).read_text())
        print(f"| {OP[x['metric']]} | {PAIR[x['case']]} | {x['M']} | {x['N']} | {x['method']} {x['threads']} | {x['cpus']} | {x['status']} | "
              f"{x['iterations']} | {tstr(r)} | {x['seconds_per_iteration']:.3g} | {x['peak_mb']:.0f} | {x['nnzL']:.3e} | "
              f"{e(x['bracket_rel'], 2)} | {e(x['long_double_max_rel'], 1)} |")

    print("\n## Certified changes of the value under refinement (diffusive; 7 significant digits)")
    for x in rc:
        s = f"  {x['case']:8s} {x['refinement']:12s} M={x['M']:4d} N={x['N']:5d} J={x['J']:.12e} D={x['D']:.12e} bracket={x['bracket_rel']:.1e}"
        if "change_low" in x:
            s += (f" | change in [{sig(x['change_low'])}, {sig(x['change_high'])}]"
                  f" = {x['change_mid']:.6e} +- {x['change_half_width_rel']:.1e} rel.")
        if "ratio_previous_change" in x:
            s += f" | ratio {x['ratio_previous_change']:.3f} (certified in [{x['ratio_bounds'][0]:.3f}, {x['ratio_bounds'][1]:.3f}])"
        print(s)

    if cmp_:
        print("\n## NK, DR-S and Clarabel, M=63, N=64, re-timed in one process pinned to CPU 0, one thread")
        print("Accuracy of a value V: err = (V - D_star)/D_star >= (V - G_*)/G_*, D_star = best rigorous lower bound.")
        print("| op. | pair | Clarabel s (tol 1e-10) | its bracket | NK primal + cert. s | NK err | NK bracket | DR-S 3000 it. + cert. s | DR-S err | DR-S bracket |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for x in cmp_:
            print(f"| {OP[x['metric']]} | {PAIR[x['case']]} | {x['clarabel_seconds']:.2f} | {e(x['clarabel_bracket'], 1)} | "
                  f"{x['nk_primal_seconds']:.1f} + {x['nk_cert_seconds']:.1f} | {e(x['nk_err'], 1)} | {e(x['nk_bracket'], 1)} | "
                  f"{x['drs_seconds_3000']:.2f} + {x['drs_cert_seconds']:.1f} | {e(x['drs_err_3000'], 1)} | {e(x['drs_bracket_own'], 1)} |")
        print("\nTime (s) to reach a value with err <= tau (DR-S: first checkpoint, every 100 iterations; "
              "Clarabel: loosest of tol 1e-4, 1e-6, 1e-8, 1e-10 that reaches it; '--' = not within 3000 DR-S iterations)")
        print("| op. | pair | tau = NK err | DR-S | Clarabel | tau = 1e-4 | DR-S | Clarabel | tau = 1e-6 | DR-S | Clarabel | tau = 1e-8 | DR-S | Clarabel |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for x in cmp_:
            t = x["time_to_accuracy"]
            f = lambda v: "--" if v is None else f"{v:.2f}"
            cells = [f"{e(t['nk_value']['tau'], 1)} | {f(t['nk_value']['drs_seconds'])} | {f(t['nk_value']['clarabel_seconds'])}"]
            for tau in ("1e-04", "1e-06", "1e-08"):
                cells.append(f"{tau} | {f(t[tau]['drs_seconds'])} | {f(t[tau]['clarabel_seconds'])}")
            print(f"| {OP[x['metric']]} | {PAIR[x['case']]} | " + " | ".join(cells) + " |")

    if STRESS.exists():
        st = json.loads(STRESS.read_text())
        print("\n## Stress cases (untimed, E-cores 16-23)")
        for section in ("vacuum", "robust", "tol", "longN"):
            if section not in st:
                continue
            print(f"  [{section}]")
            for x in st[section]["rows"]:
                print(f"    {x['name']:52s} {x['status']:13s} it={x['iterations']:3d} min x={x['min_x_nu']:.1e} "
                      f"neg={x['count_negative']:3d} zero mid.={x['zero_midpoints_after_clip']:3d} | old {e(x['bracket_old'])} "
                      f"clip {e(x['bracket_clip'])} slack {e(x['bracket_slack'])} mix uni {e(x['bracket_mix_uniform'])} "
                      f"mix lin {e(x['bracket_mix_linear'])} -> {e(x['bracket_rel'])} ({x['J_choice']})")
        if "m1023" in st:
            x = st["m1023"]["rows"][0]
            print(f"  [m1023] {x['name']}: {x['status']} it={x['iterations']} reviewer wall {x['reviewer_wall']} s, "
                  f"peak {x['reviewer_peak_mb']:.0f} MB; v2 bracket {e(x['bracket_rel'])} ({x['J_choice']}), "
                  f"long double {e(max(abs(x['long_double']['J_minus_J_ld_rel']), abs(x['long_double']['D_minus_D_ld_rel'])), 1)}")


if __name__ == "__main__":
    main()
