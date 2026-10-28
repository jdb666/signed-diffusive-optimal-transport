#!/usr/bin/env python3
"""Refinement of the geodesic value, one variable at a time.

Time refinement at a fixed spatial grid and spatial refinement at a fixed time
grid, both at the tolerances of the reported runs.  Writes one JSON holding the
certified upper bounds, so that the ratios of successive increments can be read
off.
"""
import argparse, json, time
import torch

import run_newton_benchmark_suite as suite


def settings(points, slabs):
    return argparse.Namespace(
        M=points, N=slabs, cushion=1.0e-2, newton_maxit=400, cg_maxit=600,
        gtol_normalized=1.0e-8 * slabs * points, dual_maxit=60,
        proximal_maxit=0, proximal_checkpoint=100, threads=4)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="+", default=["peaked", "diffuse"])
    parser.add_argument("--metric", default="DIFFUSIVE")
    parser.add_argument("--N-list", type=int, nargs="+", default=[32, 64, 128, 256])
    parser.add_argument("--M-list", type=int, nargs="+", default=[31, 63, 127, 255])
    parser.add_argument("--M-fixed", type=int, default=63)
    parser.add_argument("--N-fixed", type=int, default=64)
    parser.add_argument("--output", default="../results/refinement/refinement.json")
    args = parser.parse_args()
    torch.set_num_threads(4)

    out = {"metric": args.metric, "M_fixed": args.M_fixed, "N_fixed": args.N_fixed,
           "time": [], "space": []}
    for case in args.cases:
        for slabs in args.N_list:
            start = time.time()
            r = suite.solve_case(args.metric, case, settings(args.M_fixed, slabs))
            out["time"].append(dict(case=case, N=slabs, M=args.M_fixed,
                                    J=r["upper_bound"], lower=r["lower_bound"],
                                    gradient=r["gradient_inf"],
                                    seconds=time.time() - start))
            print("time  %-8s N=%3d  J=%.10e  |g|=%.1e" %
                  (case, slabs, r["upper_bound"], r["gradient_inf"]), flush=True)
        for points in args.M_list:
            start = time.time()
            r = suite.solve_case(args.metric, case, settings(points, args.N_fixed))
            out["space"].append(dict(case=case, M=points, N=args.N_fixed,
                                     J=r["upper_bound"], lower=r["lower_bound"],
                                     gradient=r["gradient_inf"],
                                     seconds=time.time() - start))
            print("space %-8s M=%3d  J=%.10e  |g|=%.1e" %
                  (case, points, r["upper_bound"], r["gradient_inf"]), flush=True)
        json.dump(out, open(args.output, "w"), indent=1)

    for kind, key in (("time", "N"), ("space", "M")):
        for case in args.cases:
            rows = [r for r in out[kind] if r["case"] == case]
            inc = [rows[i]["J"] - rows[i - 1]["J"] for i in range(1, len(rows))]
            ratios = ["%.2f" % (inc[i - 1] / inc[i]) for i in range(1, len(inc))
                      if inc[i] != 0.0]
            print("%s %-8s ratios of successive increments: %s"
                  % (kind, case, ", ".join(ratios)), flush=True)
    print("wrote", args.output)


if __name__ == "__main__":
    main()
