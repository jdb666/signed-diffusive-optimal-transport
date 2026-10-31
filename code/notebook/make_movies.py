"""Movies of the simulations: density, log10 density and signed diffusivity in each frame.

python3 make_movies.py [--out DIR] [--only NAME ...] [--fps 12] [--threads 1]

For each simulation of SIMULATIONS: load the saved run or solve it, then write DIR/<name>.mp4 (and, for a
JKO flow, DIR/<name>_kappa-per-frame.mp4 with the diffusivity axis scaled in each frame), DIR/<name>.png
(one frame), and the archive DIR/runs/<name>.npz of a new solve. A file that exists is kept, not
replaced. Last, DIR/README.md lists every movie with its run, frames and axis rules.
Default DIR: the folder movies/ of the repository (two levels above this file).
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

import paper_notebook_tools as paper

HERE = Path(__file__).resolve().parent
SIMULATIONS = [
    # Saved runs of code/results and code/ipm_clarabel/results.
    dict(name='geodesic_peaked_M255_N128_DR', saved='results/drs_refine/geo_peaked_M255_N128.npz'),
    dict(name='geodesic_peaked_M511_N256_DR', saved='results/drs_refine/geo_peaked_M511_N256.npz'),
    dict(name='geodesic_peaked_M1023_N64_DR', saved='results/drs_refine/geo_peaked_M1023_N64.npz'),
    dict(name='geodesic_diffuse-periodized_M255_N128_DR', saved='results/drs_refine/geo_diffusep_M255_N128.npz'),
    dict(name='jko_p16_M1024_S384_DR', saved='results/interactive/jko_dr_p16_M1024_S384.npz'),
    dict(name='jko_p16_M1024_S48_IPM', saved='ipm_clarabel/results/jko_chain_big_M1024.npz'),
    # New solves: the three geodesic data families and the four exponents of the DLSS flows.
    dict(name='geodesic_peaked_M255_N128_IPM', kind='geodesic', solver='IPM', parameters=dict(M=255, N=128, case='peaked')),
    dict(name='geodesic_box_M255_N128_IPM', kind='geodesic', solver='IPM', parameters=dict(M=255, N=128, case='creneau')),
    dict(name='geodesic_diffuse_M255_N128_IPM', kind='geodesic', solver='IPM', parameters=dict(M=255, N=128, case='diffuse')),
    # The same geodesics with the constraint m >= 0, that is kappa >= 0 (Section A4.9 of the paper).
    dict(name='geodesic_peaked_M255_N128_IPM_kappa-nonneg', kind='geodesic', solver='IPM',
         parameters=dict(M=255, N=128, case='peaked', diffusivity='nonnegative')),
    dict(name='geodesic_box_M255_N128_IPM_kappa-nonneg', kind='geodesic', solver='IPM',
         parameters=dict(M=255, N=128, case='creneau', diffusivity='nonnegative')),
    dict(name='geodesic_diffuse_M255_N128_IPM_kappa-nonneg', kind='geodesic', solver='IPM',
         parameters=dict(M=255, N=128, case='diffuse', diffusivity='nonnegative')),
    # Endpoints in convex order (narrow Gaussian to wide Gaussian, same centre), signed and with kappa >= 0.
    dict(name='geodesic_convex_M255_N128_IPM', kind='geodesic', solver='IPM', parameters=dict(M=255, N=128, case='convex')),
    dict(name='geodesic_convex_M255_N128_IPM_kappa-nonneg', kind='geodesic', solver='IPM',
         parameters=dict(M=255, N=128, case='convex', diffusivity='nonnegative')),
    dict(name='jko_p2_M512_S96_IPM', kind='jko', solver='IPM', parameters=dict(M=512, steps=96, exponent=2)),
    dict(name='jko_p4_M512_S96_IPM', kind='jko', solver='IPM', parameters=dict(M=512, steps=96, exponent=4)),
    dict(name='jko_p8_M512_S96_IPM', kind='jko', solver='IPM', parameters=dict(M=512, steps=96, exponent=8)),
    dict(name='jko_p16_M512_S96_IPM', kind='jko', solver='IPM', parameters=dict(M=512, steps=96, exponent=16)),
]


def obtain(sim, runs, threads):
    """The result of one simulation: the saved run, the archive of an earlier solve, or a new solve."""
    if 'saved' in sim:
        return paper.load_solution(paper.ROOT/sim['saved']), 'saved run', 0.0
    archive = runs/f"{sim['name']}.npz"
    if archive.exists():
        return paper.load_solution(archive), 'archive of an earlier solve', 0.0
    start = time.perf_counter()
    solve = paper.run_geodesic if sim['kind'] == 'geodesic' else paper.run_jko
    result = solve(sim['solver'], threads=threads, **sim['parameters'])
    seconds = time.perf_counter()-start
    written = paper.save_solution(result, runs)
    written.rename(archive)
    result['metadata']['source'] = str(archive)
    return result, 'new solve', seconds


def poster_index(fields):
    """The frame shown as a still: the smallest density of a JKO flow, the middle slab of a geodesic."""
    if fields['kind'] == 'jko':
        return int(np.argmin(fields['density'].min(1)))
    return len(fields['times'])//2


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--out', type=Path, default=HERE.parents[1]/'movies')
    parser.add_argument('--only', nargs='*', help='names of the simulations to make (default: all)')
    parser.add_argument('--fps', type=int, default=12)
    parser.add_argument('--threads', type=int, default=1)
    args = parser.parse_args()
    paper.configure(HERE.parent)
    out = args.out.resolve()
    runs = out/'runs'
    runs.mkdir(parents=True, exist_ok=True)
    selected = [s for s in SIMULATIONS if not args.only or s['name'] in args.only]
    records = []
    index_file = out/'movies.json'
    if index_file.exists():
        records = [r for r in json.loads(index_file.read_text()) if r['name'] not in {s['name'] for s in selected}]
    for sim in selected:
        result, origin, seconds = obtain(sim, runs, args.threads)
        fields = paper.movie_fields(result)
        variants = [('', 'max')] + ([('_kappa-per-frame', 'frame')] if fields['kind'] == 'jko' else [])
        for suffix, limits in variants:
            path = out/f"{sim['name']}{suffix}.mp4"
            if path.exists():
                print('kept', path.name)
                continue
            info = paper.write_movie(result, path, fps=args.fps, kappa_limits=limits)
            print(f"wrote {path.name}: {info['frames']} frames, {info['bytes']/1e6:.2f} MB, {info['seconds']:.1f} s", flush=True)
        poster = out/f"{sim['name']}.png"
        if not poster.exists():
            fig = paper.plot_frame(result, poster_index(fields))
            fig.savefig(poster, dpi=80)
        meta = result['metadata']
        records.append(dict(name=sim['name'], description=paper.describe(result), origin=origin,
                            solve_seconds=round(seconds, 1), frames=len(fields['times']),
                            masked=int(fields['masked'].sum()), poster_frame=fields['labels'][poster_index(fields)],
                            kind=fields['kind'], status=meta.get('status', ''),
                            variants=[f"{sim['name']}{suffix}.mp4" for suffix, _ in variants]))
        index_file.write_text(json.dumps(records, indent=1)+'\n')
    write_readme(out, sorted(records, key=lambda r: [s['name'] for s in SIMULATIONS].index(r['name'])), args.fps)


def write_readme(out, records, fps):
    lines = ['# Movies of the simulations', '',
             'Each frame has three panels: the density, its $\\log_{10}$, and the signed diffusivity $\\kappa$',
             '(red: $\\kappa>0$, diffusion; blue: $\\kappa<0$, anti-diffusion). On a geodesic, frame $j$ is the time slab $j$,',
             'at $t=(j+1/2)/N$, with the midpoint density $q^j=(\\nu^j+\\nu^{j+1})/2$ and $\\kappa^j=m^j/(hq^j)$; the',
             'endpoints $\\nu^0$ (dashed) and $\\nu^N$ (dotted) are drawn for reference. In a JKO flow, frame $k$ is the',
             'time level $t_k$, with the arrival density $\\nu^k$ and $\\kappa^k=m^k/(\\tau_k\\nu^k)$; frame 0 is the initial',
             'density $\\nu^0$, without $\\kappa$. $\\kappa$ is not drawn where the density is below $10^{-10}$ (grey x). All',
             f'frames of a movie share their axes; the $\\kappa$ axis is $\\pm1.05\\max|\\kappa|$ over the frames, except in the',
             f'`_kappa-per-frame` movies, which scale it in each frame. {fps} frames per second.', '',
             'The `_kappa-nonneg` geodesics solve the same problem with the constraint $m^j\\ge0$, that is $\\kappa\\ge0$',
             '(Section A4.9 of the paper): their diffusivity panel is red only, and in each slab $\\kappa$ vanishes at the',
             'node where the mean-zero solution $v^j$ of $Lv^j=\\nu^{j+1}-\\nu^j$ is smallest ($m^j=v^j-\\min_iv_i^j$).', '',
             'The `convex` geodesics join two Gaussians with the same centre, of standard deviations $0.10$ ($\\nu^0$) and',
             '$0.20$ ($\\nu^N$): $\\nu^0$ is smaller than $\\nu^N$ in convex order (checked on the grid on the call functions).',
             'They are the diffuse data in reverse order, centred at the centre of the grid.', '',
             'Made by `code/notebook/make_movies.py` (the run of each new solve is in `runs/`). The still `<name>.png`',
             'shows the middle slab of a geodesic and the frame of the smallest density of a JKO flow.', '',
             '| movie | run | frames | still |', '|---|---|---|---|']
    for r in records:
        movies = ', '.join(f'[`{v}`]({v})' for v in r['variants'])
        run = r['description'] + (f"; new solve in {r['solve_seconds']} s" if r['origin'] == 'new solve' else '')
        if r['masked']:
            run += f"; kappa not drawn at {r['masked']} nodes"
        lines.append(f"| {movies} | {run} | {r['frames']} | [{r['name']}.png]({r['name']}.png): {r['poster_frame']} |")
    lines += ['', 'The saved DR geodesics hold the best checkpoint of each run, a simplex projection mixed with the',
              'uniform density with weight $10^{-12}$: their minimum $10^{-12}$ is this weight, not computed vacuum.',
              'Gaps are floating-point duality gaps, not interval certificates.']
    (out/'README.md').write_text('\n'.join(lines)+'\n')


if __name__ == '__main__':
    main()
