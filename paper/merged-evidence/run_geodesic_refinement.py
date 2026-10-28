#!/usr/bin/env python3
"""Geodesic time refinement for Part C1. Saved arrays, not solver status, certify actions.

The unchanged conic backend is used with a NumPy definition of its Fourier symbol
and explicitly supplied endpoints. This avoids importing its historical Torch
notebook dependencies. The interval evaluator uses the exact mathematical symbol.
Run from any directory; --grids and --steps can restrict a diagnostic run.
"""
from pathlib import Path
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')
import argparse, hashlib, json, platform, sys, time
import numpy as np
import scipy, clarabel, mpmath

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'kernels'))
import geodesic_clarabel as gc
import geodesic_interval as gi
OUT = HERE / 'geodesic-results'
OUT.mkdir(exist_ok=True)


def symbol(metric, M):
    assert metric == 'diffusive'
    c = np.zeros(M // 2 + 1, dtype=np.complex128)
    c[1:] = 1 / (2 * np.pi * np.arange(1, M // 2 + 1)) ** 2
    return c


gc.symbol_c = symbol


def endpoints(case, M):
    x = np.arange(M) / M
    if case == 'peaked':
        raw = [1e-2 + np.exp(-0.5 * (((x - c + .5) % 1 - .5) / .025) ** 2)
               for c in [.25, .75]]
    elif case == 'diffuse':
        raw = [1e-2 + np.exp(-.5 * ((x - .5) / sigma) ** 2) for sigma in [.20, .10]]
    else:
        raise ValueError(case)
    return tuple(y / y.mean() for y in raw)


def clean(v):
    if isinstance(v, np.ndarray): return clean(v.tolist())
    if isinstance(v, np.generic): return clean(v.item())
    if isinstance(v, dict): return {k: clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)): return [clean(x) for x in v]
    if isinstance(v, float) and not np.isfinite(v): return None
    return v


def save_json(path, data):
    path.write_text(json.dumps(clean(data), indent=2, allow_nan=False) + '\n')


def run(case, M, N, tight=False):
    tag = f'{case}_M{M}_N{N}' + ('_tight' if tight else '')
    record_path = OUT / (tag + '.json')
    if record_path.exists():
        record = json.loads(record_path.read_text())
        if record.get('accepted'):
            assert hashlib.sha256((OUT / record['arrays']).read_bytes()).hexdigest() == record['arrays_sha256']
            return record
    prob = gc.build('diffusive', case, M, N, form='C', endpoints=endpoints(case, M))
    sym = symbol('diffusive', M)
    variants = [dict(tol=1e-13 if tight else 1e-12),
                dict(tol=1e-13, static_regularization_constant=1e-9,
                     iterative_refinement_reltol=1e-13, iterative_refinement_abstol=1e-13)]
    attempts = []
    for attempt, variant in enumerate(variants):
        res = gc.solve(prob, method='qdldl', threads=1, max_iter=400,
                       time_limit=180, equilibrate=False, **variant)
        u = gc.unpack(prob, res['x'], res['z'], res['s'])
        candidates, searches = gc.upper_bound_candidates(prob, u, sym)
        values = {k: gc.exact_value(v, 'diffusive', sym)[0] for k, v in candidates.items()}
        selected = min(values, key=values.get)
        if not np.isfinite(values[selected]):
            raise RuntimeError(f'{tag}: no finite feasible candidate')
        arrays = dict(path=u['path'], upper_bound_path=candidates[selected], psi=u['psi'],
                      mu=u['mu'], slack=u['slack'], x=res['x'], z=res['z'], s=res['s'],
                      inverse_symbol=sym, time_nodes=np.arange(N + 1) / N)
        array_path = OUT / f'{tag}_attempt{attempt}.npz'
        np.savez_compressed(array_path, **arrays)
        start = time.perf_counter()
        bounds = gi.interval_bounds(arrays)
        # This acceptance concerns the action only, never density-path accuracy.
        accepted = bounds['D_lower'] > 0 and bounds['relative_gap_upper'] <= 1e-8
        p = candidates[selected]
        density = p / p.mean(axis=1, keepdims=True)
        record = dict(case=case, M=M, N=N, h=1/N, tight=tight, variant=variant,
                      status=res['status'], iterations=res['iterations'],
                      solve_seconds=res['wall_seconds'], interval_seconds=time.perf_counter()-start,
                      interval=bounds, accepted=accepted, candidate=selected,
                      candidate_values=values, mixture_searches=searches,
                      min_raw=float(u['path'][1:-1].min()), min_density=float(density[1:-1].min()),
                      negative_raw_count=int(np.sum(u['path'][1:-1] < 0)),
                      max_density_correction=float(np.abs(density-u['path']).max()),
                      max_row_l1_correction=float(np.abs(density-u['path']).mean(axis=1).max()),
                      raw_mass_defect=float(np.abs(u['path'].mean(axis=1)-1).max()),
                      arrays=array_path.name, arrays_sha256=hashlib.sha256(array_path.read_bytes()).hexdigest(),
                      solver_diagnostics={k:v for k,v in res.items() if k not in ['x','z','s']})
        attempts.append(record)
        save_json(OUT / f'{tag}_attempt{attempt}.json', record)
        print(tag, attempt, res['status'], 'action', bounds['V_upper'],
              'relative gap', bounds['relative_gap_upper'], 'candidate', selected,
              'seconds', round(res['wall_seconds']+record['interval_seconds'], 2), flush=True)
        if accepted:
            record = dict(record, attempts=[{k:v for k,v in a.items() if k not in ['mixture_searches','solver_diagnostics']} for a in attempts])
            save_json(record_path, record)
            return record
    save_json(record_path, dict(accepted=False, attempts=attempts))
    raise RuntimeError(f'{tag}: interval action acceptance failed for every variant')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--grids', type=int, nargs='+', default=[63,127])
    ap.add_argument('--steps', type=int, nargs='+', default=[16,32,64,128,256,512])
    ap.add_argument('--cases', nargs='+', default=['diffuse','peaked'])
    ap.add_argument('--no-tight', action='store_true')
    args = ap.parse_args()
    save_json(OUT / 'environment.json', dict(python=sys.version, numpy=np.__version__,
        scipy=scipy.__version__, clarabel=clarabel.__version__, mpmath=mpmath.__version__,
        platform=platform.platform(), processor=platform.processor(), argv=sys.argv,
        kernels={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in [HERE/'kernels/geodesic_clarabel.py', HERE/'kernels/geodesic_interval.py']},
        operator='Paper L has symbol -(2*pi*k)^2. Conic code uses inverse of -L; interval evaluation uses exact pi.',
        endpoints='Binary64 analytic samples, subsequently interpreted with exact unit-mean normalization.'))
    records=[]
    for case in args.cases:
        for M in args.grids:
            for N in args.steps:
                records.append(run(case,M,N))
            if not args.no_tight:
                records.append(run(case,M,max(args.steps),tight=True))
    save_json(OUT/'run-summary.json', records)
    print('COMPLETE',len(records),flush=True)


if __name__ == '__main__': main()
