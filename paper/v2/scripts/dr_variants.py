#!/usr/bin/env python3
"""Douglas-Rachford on the peaked pair (M = 63, N = 64): step-size sweep, and the variant in
which the interior nodes are constrained to be nonnegative (prox = clipping), which removes the
relaxation of Section 5.1.  Gaps are measured against the lower bounds of Table 1.

Usage (from anywhere):  python3 <this> <out.json>
"""
import json, math, sys, time
import torch
sys.path.insert(0, "/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook")
import run_newton_benchmark_suite as suite
from proximal_dr_baseline import LiftedDouglasRachford

torch.set_num_threads(4)
LOWER = {"W2": 0.08595730832113688, "DIFFUSIVE": 0.0015337129522670786}
M, N, cushion, iters = 63, 64, 1e-2, 25000

class Clipped(LiftedDouglasRachford):
    def run(self, iterations, checkpoint_every=100):
        path = self.initial_path
        density = path[1:-1].clone()
        midpoint = 0.5 * (path[1:] + path[:-1])
        momentum = self._apply_c(path[1:] - path[:-1])
        inverse = midpoint.reciprocal()
        momentum += -((momentum * inverse).sum(dim=1) / inverse.sum(dim=1))[:, None]
        best = self._feasible_action(self._feasible_path(density))
        mins = []
        for it in range(1, iterations + 1):
            prox_density = density.clamp_min(0.0)
            prox_momentum, prox_midpoint = self._perspective_prox(momentum, midpoint)
            pd, pm, pq = self._affine_projection(2.0 * prox_density - density,
                                                 2.0 * prox_momentum - momentum,
                                                 2.0 * prox_midpoint - midpoint)
            density = density + pd - prox_density
            momentum = momentum + pm - prox_momentum
            midpoint = midpoint + pq - prox_midpoint
            if it % checkpoint_every == 0 or it == iterations:
                best = min(best, self._feasible_action(self._feasible_path(pd)))
                mins.append(float(pd.min()))
        return best, min(mins)

def setup(metric):
    dx, h = 1.0 / M, 1.0 / N
    grid = torch.arange(M, dtype=suite.DTYPE) * dx
    symbol = suite.spatial_symbol(metric, M, dx)
    nu_in, nu_fin = suite.endpoints("peaked", grid, dx, cushion)
    tt = torch.linspace(0.0, 1.0, N + 1, dtype=suite.DTYPE)[1:N, None]
    init = torch.cat([nu_in[None], (1 - tt) * nu_in + tt * nu_fin, nu_fin[None]], dim=0)
    return init, symbol, h, dx

out = json.load(open(sys.argv[1])) if len(sys.argv) > 2 else []
PLAN = {"DIFFUSIVE": (8.0, 16.0, 32.0), "W2": (8.0, 16.0)} if len(sys.argv) > 2 else None
for metric in ("DIFFUSIVE", "W2"):
    init, symbol, h, dx = setup(metric)
    base = suite.PROXIMAL_GAMMA[metric]
    for factor in (PLAN[metric] if PLAN else (0.25, 0.5, 1.0, 2.0, 4.0)):
        gamma = base * factor
        t0 = time.time()
        solver = LiftedDouglasRachford(init, symbol, h, dx, gamma)
        res = solver.run(iters, checkpoint_every=100)
        best = min(r["action"] for r in res.trace)
        rec = dict(metric=metric, variant="relaxed", gamma=gamma, iterations=iters,
                   best_action=best, gap=(best - LOWER[metric]) / best,
                   min_node=min(r["minimum_affine_density"] for r in res.trace),
                   seconds=time.time() - t0)
        out.append(rec); print(json.dumps(rec), flush=True)
        if factor == 1.0:
            t0 = time.time()
            best, mn = Clipped(init, symbol, h, dx, gamma).run(iters)
            rec = dict(metric=metric, variant="clipped", gamma=gamma, iterations=iters,
                       best_action=best, gap=(best - LOWER[metric]) / best, min_node=mn,
                       seconds=time.time() - t0)
            out.append(rec); print(json.dumps(rec), flush=True)
        json.dump(out, open(sys.argv[1], "w"), indent=1)
