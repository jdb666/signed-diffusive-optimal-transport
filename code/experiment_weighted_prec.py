"""Cushion sweep with the exact weighted block preconditioner of Prop. 5.3.

Replaces the homogenized sine-Fourier preconditioner by the node-diagonal
inverse  h * DS^{-1} L M_omegatilde L^* DS^{-1},  where omegatilde is the
half-harmonic mean of the two slab weights adjacent to a node.  Everything
else in the benchmark driver is untouched.
"""
import math, sys, argparse
from pathlib import Path
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import torch
import geodesic_newton_cg as gnc
import run_newton_benchmark_suite as suite


class WeightedBlockPreconditioner:
    """Weighted node-diagonal inverse, optionally added to the homogenized one."""

    additive = True     # P^{-1} = P_homogenized^{-1} + P_weighted^{-1}

    def __init__(self, time_intervals, spatial_points, h, dx, c_symbol, floor_relative=1.0e-3):
        self.homogenized = gnc.CurrentSpectralPreconditioner(
            time_intervals, spatial_points, h, dx, c_symbol, floor_relative)
        self.time_intervals = int(time_intervals)
        self.spatial_points = int(spatial_points)
        self.shape = (self.time_intervals - 1, self.spatial_points)
        self.h = float(h); self.dx = float(dx)
        self.c_symbol = c_symbol.detach()
        # symbol of L on the nonzero modes (C = L^{-1}); zero mode annihilated
        inv = torch.zeros_like(self.c_symbol)
        nz = self.c_symbol.abs() > 0
        inv[nz] = 1.0 / self.c_symbol[nz]
        self.l_symbol = inv
        self.floor_relative = float(floor_relative)
        self.nu = None; self.omega_tilde = None
        self.lambda_max = 1.0
        self.floor = self.floor_relative

    def update(self, logits_flat, nu_in, nu_fin):
        self.homogenized.update(logits_flat, nu_in, nu_fin)
        logits = gnc.project_logit_gauge(logits_flat, self.shape).reshape(self.shape)
        density = torch.softmax(logits, dim=1) / self.dx           # interior nodes
        path = torch.cat([nu_in[None], density, nu_fin[None]], dim=0)
        omega = 0.5 * (path[1:] + path[:-1])                        # slab weights
        a = omega[:-1].clamp_min(1e-14); b = omega[1:].clamp_min(1e-14)  # slabs around each interior node
        self.omega_tilde = (a * b) / (a + b)
        self.nu = density.clamp_min(1e-14)

    def _multiplier(self, rows, symbol):
        return torch.fft.irfft(symbol[None] * torch.fft.rfft(rows, dim=1),
                               n=self.spatial_points, dim=1)

    def apply_inverse(self, vector, damping):
        rows = gnc.project_logit_gauge(vector, self.shape).reshape(self.shape)
        if self.nu is None:
            return gnc.project_logit_gauge(rows.reshape(-1), self.shape)
        r = rows / self.nu                                  # DS^{-1}
        r = self._multiplier(r, self.l_symbol)              # L
        r = r * self.omega_tilde                            # M_omega
        r = self._multiplier(r, self.l_symbol.conj())       # L^*
        r = self.h * r / self.nu                            # DS^{-1}
        out = gnc.project_logit_gauge(r.reshape(-1), self.shape)
        if self.additive:
            out = out + self.homogenized.apply_inverse(vector, damping)
        return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cushion", type=float, required=True)
    ap.add_argument("--weighted", type=int, default=1)
    ap.add_argument("--out", type=str, required=True)
    known, rest = ap.parse_known_args()
    if known.weighted:
        suite.CurrentSpectralPreconditioner = WeightedBlockPreconditioner
    sys.argv = ["run_newton_benchmark_suite.py", "--M", "63", "--N", "64",
                "--cases", "peaked", "--metrics", "DIFFUSIVE", "--proximal-maxit", "0",
                "--gtol-normalized", "1e-8", "--cushion", str(known.cushion),
                "--output-dir", known.out, "--figure-dir", known.out + "_fig"]
    try:
        suite.main()
    except TypeError as exc:      # the driver's known JSON-serialisation bug
        print("(summary.json not written: %s)" % exc)
