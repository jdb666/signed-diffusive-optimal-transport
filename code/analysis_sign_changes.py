#!/usr/bin/env python3
"""The field at its sign changes, and its distribution, for a computed path.

For each time slab the field kappa = m/(h*omega) is scanned for sign changes;
the density rank of each such node inside its own slab is reported, 0 % being
the smallest density of the slab.  The distribution of |kappa| over all slabs
is reported beside it.  Both halves of the sign-change table of the paper.
Run on the .npz files written by run_newton_benchmark_suite.py.
"""
import argparse
import numpy as np


def field(npz_path: str):
    """The field kappa = m/(h*omega) and the slab weights omega."""
    data = np.load(npz_path)
    path, momentum = data["path"], data["momentum"]
    slabs = path.shape[0] - 1
    weight = 0.5 * (path[:-1] + path[1:])
    return momentum / ((1.0 / slabs) * weight), weight


def ranks(npz_path: str):
    """Density rank, in percent of the slab, of every sign change of the field."""
    kappa, weight = field(npz_path)
    slabs, points = kappa.shape
    out = []
    for j in range(slabs):
        sign = np.sign(kappa[j])
        order = np.argsort(np.argsort(weight[j]))
        for i in range(points):
            if sign[i] != sign[(i + 1) % points]:
                out.append(100.0 * order[i] / (points - 1))
    return np.asarray(out)


def statistics(npz_path: str) -> dict:
    kappa, _ = field(npz_path)
    magnitude = np.abs(kappa)
    rank = ranks(npz_path)
    return {
        "rank_median": float(np.median(rank)),
        "rank_q90": float(np.percentile(rank, 90)),
        "sign_changes": int(rank.size),
        "field_median": float(np.median(magnitude)),
        "field_q90": float(np.percentile(magnitude, 90)),
        "field_max": float(magnitude.max()),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("npz", nargs="+")
    args = parser.parse_args()
    for name in args.npz:
        s = statistics(name)
        print("%-46s rank median %5.1f%% q90 %5.1f%% (%d changes)"
              "  |field| median %.4f q90 %.4f max %.3f"
              % (name, s["rank_median"], s["rank_q90"], s["sign_changes"],
                 s["field_median"], s["field_q90"], s["field_max"]))


if __name__ == "__main__":
    main()
