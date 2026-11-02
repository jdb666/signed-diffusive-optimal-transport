"""Figures 1 and 2 and LaTeX macros of signed-diffusive-overview.tex.

Figure 1 (geodesic_maps.pdf) shows the density curves nu^j, j=0,8,...,64, of the IPM candidate of the peaked pair at
M=255, N=64 (rows normalized to unit mass), and redraws panels (a) and (b) of fig:geocolormaps of merged.tex at a
readable size: its midpoint weights q^j and the diffusivity
kappa^j = m^j/(h q^j) with the least-action momentum of eq:geovalue. The curves kappa^j = 0 are the zero sets of the
piecewise linear interpolant of kappa^j on the grid of nodes and cell midpoint times, with periodic closure; they are
drawn on panel (c) only, so that they do not cover the low values of q^j in panel (b).
Figure 2 (jko_curves.pdf) uses the modified JKO trajectories of paper/merged-evidence/results (peaked initial density,
M=128): the densities of the n=256 trajectory at six times (one color each), and the minimum divided by its initial value for
n=16,...,256 and for the ODE reference, as in the left panel of time_minima.pdf.
Macros: the interval relative gap of this run (data/ipm_validation.json, rounded upward), the ratio enclosure of
the diffuse pair at M=127, N=128 (nonnegative-diffusivity/data/comparison.json), and the smallest and largest values over
n of the minimum ratio of Figure 2(b).
Run from this directory: python3 make_overview_data.py
"""
from pathlib import Path
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING
import json
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, Normalize

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent/'dr-ipm-evidence'
run = np.load(EVIDENCE/'data'/'diffusive_peaked_M255_N64_qdldl1_C.npz')
path = run['path']/run['path'].mean(axis=1, keepdims=True)
N, M = path.shape[0]-1, path.shape[1]
h = 1/N
k = np.arange(M//2+1, dtype=float)
symbol = np.zeros_like(k)
symbol[1:] = -1/(4*np.pi**2*k[1:]**2)
q = (path[1:]+path[:-1])/2
m_perp = np.fft.irfft(np.fft.rfft(np.diff(path, axis=0), axis=1)*symbol, n=M, axis=1)
c = -(m_perp/q).sum(axis=1, keepdims=True)/(1/q).sum(axis=1, keepdims=True)
kappa = (m_perp+c)/(h*q)
assert q.min() > 0 and abs(kappa).max() <= .15

plt.rcParams.update({'font.family': 'serif', 'font.size': 10, 'mathtext.fontset': 'cm', 'pdf.fonttype': 42})
fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.55), layout='constrained', gridspec_kw={'width_ratios': [1.1, 1, 1]})
times = plt.get_cmap('plasma')
xp = np.arange(M+1)/M
for j in range(0, N+1, 8):
    axes[0].plot(xp, np.r_[path[j], path[j, 0]], color=times(.06+.82*j/N), lw=1.2)
axes[0].set(xlim=(0, 1), ylim=(0, None), xlabel='$x$', xticks=[0, .5, 1], title=r'(a) Density $\nu^j$')
fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(0, 1), cmap=matplotlib.colors.ListedColormap(times(np.linspace(.06, .88, 256)))),
             ax=axes[0], shrink=.95, label='$t$', ticks=[0, .5, 1])
xedges = (np.arange(M+2)-.5)/M
tedges = np.linspace(0, 1, N+1)
xc = np.arange(M+1)/M
tc = (np.arange(N)+.5)/N
kc = np.c_[kappa, kappa[:, 0]]
fields = [(np.c_[q, q[:, 0]], LogNorm(1e-11, 20), 'viridis', r'Midpoint weight $q^j$', None),
          (kc, Normalize(-.15, .15), 'RdBu_r', r'Diffusivity $\kappa^j$', 'black')]
for ax, (field, norm, cmap, label, line), title in zip(axes[1:], fields, ['(b)', '(c)']):
    art = ax.pcolormesh(xedges, tedges, field, norm=norm, cmap=cmap, shading='flat', rasterized=True)
    if line:
        ax.contour(xc, tc, kc, levels=[0], colors=line, linewidths=1.0)
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel='$x$', ylabel='$t$', xticks=[0, .5, 1], yticks=[0, .5, 1])
    ax.set_title(f'{title} {label}')
    fig.colorbar(art, ax=ax, shrink=.95)
fig.savefig(HERE/'geodesic_maps.pdf')
plt.close(fig)

RESULTS = HERE.parent/'merged-evidence'/'results'
reference = np.load(RESULTS/'peaked_M128_reference.npz')
initial_min = reference['nu0'].min()
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.7), layout='constrained')
trajectory = np.load(RESULTS/'peaked_M128_n256.npz')
xg = np.arange(trajectory['rho'].shape[1]+1)/trajectory['rho'].shape[1]
levels = [0, 16, 32, 64, 128, 256]
level_colors = times(np.linspace(.06, .88, len(levels)))
for k, color in zip(levels, level_colors):
    axes[0].semilogy(xg, np.r_[trajectory['rho'][k], trajectory['rho'][k, 0]], color=color, lw=1.2)
axes[0].set(xlim=(0, 1), xlabel='$x$', xticks=[0, .25, .5, .75, 1], title=r'(a) Density $\nu(t)$, $n=256$ steps')
bar = fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(-.5, len(levels)-.5), cmap=matplotlib.colors.ListedColormap(level_colors)),
                   ax=axes[0], shrink=.95, label=r'$t$ ($10^{-5}$)', ticks=range(len(levels)))
bar.set_ticklabels([f"{trajectory['t'][k]*1e5:g}" for k in levels])
steps = [16, 32, 64, 128, 256]
minimum_ratios = []
for n, col in zip(steps, plt.get_cmap('viridis')(np.linspace(.1, .85, len(steps)))):
    d = np.load(RESULTS/f'peaked_M128_n{n}.npz')
    minimum_ratios.append(d['rho'].min()/initial_min)
    axes[1].plot(d['t']*1e5, d['rho'].min(axis=1)/initial_min, color=col, lw=1.2, label=f'$n={n}$')
axes[1].plot(reference['t']*1e5, reference['rho'].min(axis=1)/initial_min, '--', color='black', lw=1, label='ODE reference')
axes[1].set(xlabel=r'$t$ ($10^{-5}$)', ylabel=r'$\min_i\nu_i(t)/\min_i\nu_i(0)$', title='(b) Density minimum')
axes[1].legend(fontsize=8, ncol=2)
for ax in axes:
    ax.grid(alpha=.15)
fig.savefig(HERE/'jko_curves.pdf')
plt.close(fig)


def outward(lower, upper, digits):
    quantum = Decimal(1).scaleb(-digits)
    return (f'[{Decimal(lower).quantize(quantum, rounding=ROUND_FLOOR)},'
            f'{Decimal(upper).quantize(quantum, rounding=ROUND_CEILING)}]')


def upward3(x):
    e = math.floor(math.log10(x))
    return f'{math.ceil(x/10**e*100-1e-9)/100:.2f}\\cdot10^{{{e}}}'


runs = json.loads((EVIDENCE/'data'/'ipm_validation.json').read_text())
peaked = [r for r in runs if r['case'] == 'peaked' and r['M'] == 255 and r['N'] == 64]
assert len(peaked) == 1 and peaked[0]['sha256'].startswith('d4ef3cad')
bounds = json.loads((EVIDENCE/'nonnegative-diffusivity'/'data'/'comparison.json').read_text())['cost_bounds']
fine = [b for b in bounds if b['M'] == 127]
assert len(fine) == 1
macros = ['% Generated by paper/overview/make_overview_data.py',
          f"\\newcommand{{\\OverviewPeakedGap}}{{{upward3(peaked[0]['relative_gap'])}}}",
          f"\\newcommand{{\\OverviewDiffuseRatioFine}}{{{outward(fine[0]['ratio_lower'], fine[0]['ratio_upper'], 5)}}}",
          f"\\newcommand{{\\OverviewMinimumRatioLow}}{{{min(minimum_ratios):.2f}}}",
          f"\\newcommand{{\\OverviewMinimumRatioHigh}}{{{max(minimum_ratios):.2f}}}"]
(HERE/'overview_macros.tex').write_text('\n'.join(macros)+'\n')
print('\n'.join(macros))
print('kappa range', kappa.min(), kappa.max())
