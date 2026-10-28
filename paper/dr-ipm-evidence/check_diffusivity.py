"""Compare saved positive geodesic candidates; no new optimization is performed.

The paper convention is L = d_xx and m is integrated over a time cell.
All row masses are normalized. The least-action momentum is reconstructed
from this path; raw conic momenta and DR auxiliary momenta are not plotted.
The checks concern computed candidates, not enclosures of exact minimizers.
"""
from pathlib import Path
import hashlib
import json
import os

import numpy as np
import mpmath as mp

HERE = Path(__file__).resolve().parent
OUT = HERE / 'data'
OUT.mkdir(exist_ok=True)
from evidence_paths import public_root
ROOT = public_root()
LD = np.longdouble
PI = LD('3.1415926535897932384626433832795028841971693993751')
N = 64
J = 15
MS = [63, 127, 255]


def evaluate(path):
    p = path.astype(LD)
    p /= p.mean(axis=1, keepdims=True)
    n, m = p.shape[0] - 1, p.shape[1]
    d = np.arange(m)
    col = np.zeros(m, dtype=LD)
    for k in range(1, (m-1)//2+1):
        col -= (LD(2)/m) * np.cos(2*PI*((k*d) % m)/m)/(2*PI*k)**2
    C = col[(d[:, None]-d[None, :]) % m]
    q = (p[:-1]+p[1:])/2
    z = (p[1:]-p[:-1]) @ C.T
    c = -(z/q).sum(axis=1, keepdims=True)/(1/q).sum(axis=1, keepdims=True)
    rate = n*(z+c)
    assert np.all(q > 0)
    return q, rate, rate/q


def interval_edge(path, i):
    """Enclose the displayed candidate's diagnostics, exact binary64 inputs."""
    iv = mp.iv
    iv.dps = 40
    mp.mp.dps = 60
    m = path.shape[1]
    rows = [[iv.mpf(float(v)) for v in path[j]] for j in (J, J+1)]
    rows = [[v/(sum(row)/m) for v in row] for row in rows]
    q = [(rows[0][k]+rows[1][k])/2 for k in range(m)]
    delta = [rows[1][k]-rows[0][k] for k in range(m)]
    col = [-sum(2*iv.cos(2*iv.pi*((k*d) % m)/m)/(2*iv.pi*k)**2
                for k in range(1, (m-1)//2+1))/m for d in range(m)]
    z = [sum(col[(k-l) % m]*delta[l] for l in range(m)) for k in range(m)]
    c = -sum(z[k]/q[k] for k in range(m))/sum(1/v for v in q)
    kap = [N*(z[k]+c)/q[k] for k in (i, i+1)]
    assert kap[0].a > 0 and kap[1].b < 0
    def endpoints(v):
        return [str(mp.mpf(v._mpi_[0])), str(mp.mpf(v._mpi_[1]))]
    return dict(decimal_precision=40,
                kappa_left=endpoints(kap[0]), kappa_right=endpoints(kap[1]),
                difference=endpoints(kap[0]-kap[1]),
                q_left=endpoints(q[i]), q_right=endpoints(q[i+1]),
                scope='normalized saved candidate, not exact minimizing path')


rows = []
plots = {}
for m in MS:
    stem = f'diffusive_peaked_M{m}_N64_qdldl1_C'+('_tol1e-12' if m == 63 else '')
    ipmfile = ROOT/'ipm_clarabel/results/geodesic_runs'/(stem+'.npz')
    drfile = ROOT/f'results/drs_refine/geo_peaked_M{m}_N64.npz'
    ipm = np.load(ipmfile)
    dr = np.load(drfile)
    raw = ipm['upper_bound_path']
    q, rate, kap = evaluate(raw)
    dq, drate, dkap = evaluate(dr['path'])
    x = np.arange(m)/m
    edges = np.flatnonzero((kap[J, :-1] > 0) & (kap[J, 1:] < 0)
                          & (x[:-1] >= .50) & (x[1:] <= .59))
    assert len(edges) == 1
    i = int(edges[0])
    # The comparison threshold excludes unstable divisions near a zero weight.
    mask = np.minimum(q, dq) >= LD('0.001')
    endpoints = np.maximum(abs(raw[[0, -1]]/raw[[0, -1]].mean(axis=1, keepdims=True)
                               - dr['path'][[0, -1]]/dr['path'][[0, -1]].mean(axis=1, keepdims=True)), 0)
    r = dict(M=m, N=N, cell_index=J, cell_time=(J+.5)/N,
             x_left=float(x[i]), x_right=float(x[i+1]), edge_width=1/m,
             q_left=float(q[J,i]), q_right=float(q[J,i+1]),
             q_edge_min=float(min(q[J,i],q[J,i+1])),
             kappa_left=float(kap[J,i]), kappa_right=float(kap[J,i+1]),
             kappa_difference=float(kap[J,i]-kap[J,i+1]),
             endpoint_difference=float(endpoints.max()),
             dr_ipm_q_max=float(abs(q-dq).max()),
             dr_ipm_rate_max=float(abs(rate-drate).max()),
             dr_ipm_kappa_max_q_at_least_1e_minus3=float(abs(kap-dkap)[mask].max()),
             dr_ipm_edge_kappa_max=float(abs(kap[J,i:i+2]-dkap[J,i:i+2]).max()),
             dr_iterations=int(dr['iterations']), dr_beta=float(dr['beta']),
             dr_relative_residual=float(dr['residual'][-1]),
             dr_value=float(dr['value']), dr_lower=float(dr['lower']),
             ipm_tolerance=1e-12 if m == 63 else 1e-10,
             sources=[dict(path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest())
                      for f in (ipmfile,drfile)])
    r['interval_edge'] = interval_edge(raw, i)
    rows.append(r)
    plots[m] = (x, np.asarray(q[J],float), np.asarray(rate[J],float), np.asarray(kap[J],float))
    np.savez_compressed(OUT/f'peaked_diffusivity_M{m}_N64_j15.npz',
                        x=x,q=q[J].astype(float),momentum_rate=rate[J].astype(float),
                        kappa=kap[J].astype(float),dr_q=dq[J].astype(float),
                        dr_momentum_rate=drate[J].astype(float),dr_kappa=dkap[J].astype(float))
    print(m, 'edge',x[i:i+2], 'min q',r['q_edge_min'],
          'difference',r['kappa_difference'], 'DR-IPM',r['dr_ipm_edge_kappa_max'], flush=True)
(OUT/'diffusivity_observation.json').write_text(json.dumps(rows,indent=2)+'\n')

# Publication figure: same time cell and same raw grid nodes in each column.
# Match the manuscript path-time scale; grids use line styles and markers.
styles = ['solid','dashed','dashdotted']
markers = ['*','square*','triangle*']
parts = [r'\begin{figure}[p]',r'\centering',r'\begin{tikzpicture}',
 r'\begin{groupplot}[group style={group size=2 by 3,horizontal sep=1.5cm,vertical sep=1.7cm},',
 r'width=.43\textwidth,height=4.6cm,legend columns=3,legend style={draw=none},scaled ticks=false]']
letters = iter('abcdef')
for row, label in enumerate([r'$q^{15}$',r'$m^{15}/h$',r'$\kappa^{15}$']):
    for zoom in [False, True]:
        title = f'({next(letters)}) '+(['Midpoint density','Momentum per unit time','Signed diffusivity'][row])
        if zoom: title = f'({chr(ord("a")+2*row+1)}) Detail near the minimum'
        opts = [f'title={{{title}}}',f'ylabel={{{label}}}' if not zoom else 'ylabel={}',
                'xmin=.50,xmax=.59,xtick={.50,.53,.56,.59}' if zoom else 'xmin=0,xmax=1,xtick={0,.25,.5,.75,1}',
                'xlabel={$x$}' if row == 2 else 'xlabel={}']
        if row == 0: opts += ['ymode=log,ymin=1e-12,ymax=10,ytick={1e-9,1e-6,1e-3,1}'] if not zoom else ['ymode=log,ymin=.001,ymax=1,ytick={.001,.01,.1,1}']
        elif row == 1: opts += ['ymin=-.025,ymax=.025,ytick={-.02,0,.02},yticklabels={-0.02,0,0.02}'] if zoom else ['ymin=-.07,ymax=.13,ytick={-.05,0,.05,.10},yticklabels={-0.05,0,0.05,0.10}']
        else: opts += ['ymin=-.085,ymax=.065,ytick={-.08,-.04,0,.04},yticklabels={-0.08,-0.04,0,0.04}']
        if row == 0 and not zoom: opts += ['legend to name=legend:diffusivityobservation']
        parts.append(r'\nextgroupplot['+','.join(opts)+']')
        for m,linestyle,marker in zip(MS,styles,markers):
            arr = plots[m]
            x,y = arr[0],arr[row+1]
            if not zoom: x=np.r_[x,1];y=np.r_[y,y[0]]
            coords=' '.join(f'({a:.11g},{b:.11g})' for a,b in zip(x,y))
            style='geotimeTransition,'+linestyle+',thick'+(',mark='+marker+',mark size=1.0pt' if zoom else '')
            parts.append(r'\addplot['+style+'] coordinates {'+coords+'};')
            if row==0 and not zoom:parts.append(r'\addlegendentry{$M='+str(m)+'$}')
parts += [r'\end{groupplot}',r'\end{tikzpicture}',r'\pgfplotslegendfromname{legend:diffusivityobservation}',
 '\\caption{Density minimum and diffusivity sign change for the peaked geodesic.',
 'The three IPM runs use $N=64$ and the same cell $j=15$, with midpoint time $31/128$.',
 'All curves use the color of this time on the scale of \\cref{fig:positive-diffusivity}; solid, dashed and dash-dotted lines denote $M=63,127,255$.',
 'Left: the full periodic interval. Right: the same arrays near the sign change at $x\\simeq0.55$; markers show grid nodes.',
 'The midpoint density $q^{15}$ is positive and is shown on a logarithmic scale.',
 'The momentum is reconstructed from the normalized positive candidates of \\cref{tab:ipmvalidation} by \\eqref{eq:geovalue}; $\\kappa^{15}=m^{15}/(hq^{15})$.',
 'The IPM tolerances are $10^{-12}$ for $M=63$ and $10^{-10}$ for $M=127,255$.',
 'Lines connect the computed nodes, with no smoothing or density floor.',
 'The right panels resolve the density minimum and momentum near the diffusivity sign change.}',
 r'\label{fig:diffusivityobservation}',r'\end{figure}']
(HERE/'diffusivity_figure.tex').write_text('\n'.join(parts)+'\n')

# Quick preview; the manuscript uses the embedded PGF coordinates above.
os.environ.setdefault('MPLCONFIGDIR','/tmp/geodesic-vacuum-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
path_cmap = LinearSegmentedColormap.from_list('path_times',plt.get_cmap('plasma')(np.linspace(.06,.88,256)))
color = path_cmap((J+.5)/64)
fig, axes = plt.subplots(3,2,figsize=(9,9),layout='constrained')
for row in range(3):
    for col in range(2):
        ax=axes[row,col]
        for m,linestyle,marker in zip(MS,['-','--','-.'],['o','s','^']):
            x,*ys=plots[m]; y=ys[row]
            ax.plot(x,y,color=color,linestyle=linestyle,marker=marker if col else None,markersize=3,label=f'M={m}')
        ax.set_xlim((.5,.59) if col else (0,1))
        if row==0: ax.set_yscale('log');ax.set_ylim((.001,1) if col else (1e-12,10))
        elif row==1:ax.set_ylim((-.025,.025) if col else (-.07,.13))
        else:ax.set_ylim(-.085,.065)
        ax.set_ylabel(['q','m/h','kappa'][row]);ax.grid(alpha=.2)
axes[0,0].legend();fig.savefig(HERE/'preview.png',dpi=150)
