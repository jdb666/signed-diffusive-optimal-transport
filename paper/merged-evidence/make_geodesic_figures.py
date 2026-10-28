#!/usr/bin/env python3
"""Generate Part C1 tables and figures directly from the saved geodesic runs."""
from pathlib import Path
import json, hashlib, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE=Path(__file__).resolve().parent
R=HERE/'geodesic-results';F=HERE/'figures';F.mkdir(exist_ok=True)
STEPS=[16,32,64,128,256,512]
CASES=['diffuse','peaked'];GRIDS=[63,127]
(R/'plotting-environment.json').write_text(json.dumps(dict(python=sys.version,
    numpy=np.__version__,matplotlib=matplotlib.__version__),indent=2)+'\n')


def load(case,M,N,tight=False):
    tag=f'{case}_M{M}_N{N}'+('_tight' if tight else '')
    r=json.loads((R/(tag+'.json')).read_text())
    p=R/r['arrays']
    assert r['accepted'] and hashlib.sha256(p.read_bytes()).hexdigest()==r['arrays_sha256']
    a=np.load(p)['upper_bound_path'];a=a/a.mean(axis=1,keepdims=True)
    return r,a


rows=[];validation=[]
for case in CASES:
    for M in GRIDS:
        pairs=[load(case,M,N) for N in STEPS]
        for ix,N in enumerate(STEPS[:-1]):
            r,a=pairs[ix];s,b=pairs[ix+1]
            V=r['interval']['V_upper'];W=s['interval']['V_upper']
            path_differences=np.mean(np.abs(a-b[::2]),axis=1)
            diff=float(path_differences.max())
            # Certified interval for the signed change of the exact grid minimum.
            lower=float(np.nextafter(s['interval']['D_lower']-V,-np.inf))
            upper=float(np.nextafter(W-r['interval']['D_lower'],np.inf))
            d=dict(case=case,M=M,N=N,h=1/N,action_upper=V,
                   action_change=abs(W-V),relative_action_change=abs(W-V)/W,
                   minimum_action_change_lower=lower,minimum_action_change_upper=upper,
                   action_uncertainty=r['interval']['gap_upper']+s['interval']['gap_upper'],
                   path_difference=diff,maximum_difference_node=int(path_differences.argmax()),
                   maximum_difference_time=float(path_differences.argmax()/N))
            if ix:
                old=rows[-1]
                d.update(action_order=float(np.log2(old['action_change']/d['action_change'])),
                         path_order=float(np.log2(old['path_difference']/diff)))
            rows.append(d)
        rt,at=load(case,M,512,True)
        rs=[r for r,_ in pairs]
        validation.append(dict(case=case,M=M,N=512,action_upper=rs[-1]['interval']['V_upper'],
            max_relative_gap=max(float(np.nextafter((r['interval']['V_upper']-r['interval']['D_lower'])/r['interval']['D_lower'],np.inf)) for r in rs+[rt]),
            max_gap=max(float(np.nextafter(r['interval']['V_upper']-r['interval']['D_lower'],np.inf)) for r in rs+[rt]),
            max_correction=max(r['max_row_l1_correction'] for r in rs+[rt]),
            repeat_path_difference=float(np.mean(np.abs(pairs[-1][1]-at),axis=1).max()),
            min_raw=min(r['min_raw'] for r in rs+[rt]),
            statuses=sorted({r['status'] for r in rs+[rt]}),
            candidates=[r['candidate'] for r in rs+[rt]],
            fallback_count=sum(len(r['attempts'])-1 for r in rs+[rt]),
            minimum_action_increases_certified=all(r['minimum_action_change_lower']>0 for r in rows if r['case']==case and r['M']==M)))
(R/'comparisons.json').write_text(json.dumps(rows,indent=2)+'\n')
(R/'validation-summary.json').write_text(json.dumps(validation,indent=2)+'\n')

plt.rcParams.update({'font.size':10,'axes.labelsize':11,'legend.fontsize':9,
    'axes.spines.top':False,'axes.spines.right':False,'savefig.bbox':'tight','pdf.fonttype':42})
colors={63:'#1f5b91',127:'#ae4233'}
fig,axs=plt.subplots(2,2,figsize=(6.2,5.8))
for col,case in enumerate(CASES):
    for M in GRIDS:
        rr=[r for r in rows if r['case']==case and r['M']==M]
        h=np.array([r['h'] for r in rr])
        for row,key in [(0,'relative_action_change'),(1,'path_difference')]:
            axs[row,col].loglog(h,[r[key] for r in rr],'-o' if M==63 else '--s',
                               color=colors[M],ms=4,label=f'M = {M}')
    rr=[r for r in rows if r['case']==case and r['M']==127]
    h=np.array([r['h'] for r in rr]);y=rr[-1]['relative_action_change']
    axs[0,col].loglog(h,1.8*y*(h/h[-1])**2,':',color='.4',label='slope 2')
    axs[0,col].set_title(case.capitalize()+' endpoints')
    for ax in axs[:,col]:
        ax.set_xlabel(r'Geodesic time step $h=1/N$');ax.grid(True,which='both',alpha=.18);ax.legend()
axs[0,0].set_ylabel(r'Relative action change $a_N/V_{2N}$')
axs[0,1].set_ylabel(r'Relative action change $a_N/V_{2N}$')
for ax in axs[1,:]:ax.set_ylabel(r'Path difference $\Delta_N$')
fig.tight_layout();fig.savefig(F/'geodesic_time_convergence.pdf');fig.savefig(F/'geodesic_time_convergence.png',dpi=150);plt.close(fig)

# Time-colored curves, as in Part A; line style identifies the time mesh.
fig,axs=plt.subplots(1,2,figsize=(6.2,3.0))
ts=[1/64,.25,.5];palette=plt.cm.plasma(np.linspace(.08,.85,3))
for ax,case in zip(axs,CASES):
    x=np.arange(127)/127
    for N,style in [(64,'--'),(512,'-')]:
        _,a=load(case,127,N)
        for t,color in zip(ts,palette):
            ax.plot(x,a[round(t*N)],style,color=color,lw=1.35)
    ax.set(xlabel=r'$x$',ylabel=r'Density $\nu_i(t)$',title=case.capitalize()+' endpoints')
    ax.grid(alpha=.2)
handles=[Line2D([],[],color=c,label=fr'$t={label}$') for label,c in zip(['1/64','1/4','1/2'],palette)]
handles += [Line2D([],[],color='.25',linestyle=style,label=fr'$N={N}$') for N,style in [(64,'--'),(512,'-')]]
fig.legend(handles=handles,loc='lower center',ncol=5,fontsize=9,frameon=False,bbox_to_anchor=(.5,.015))
fig.tight_layout(rect=(0,.10,1,1));fig.savefig(F/'geodesic_time_profiles.pdf');fig.savefig(F/'geodesic_time_profiles.png',dpi=150);plt.close(fig)


def sci(v,digits=2):
    if v==0:return '$0$'
    mant,exp=f'{v:.{digits}e}'.split('e');return f'${mant}\\cdot10^{{{int(exp)}}}$'


lines=[r'\begin{table}[!htbp]',r'\centering\small',r'\begin{tabular}{@{}llrrrr@{}}',r'\toprule',
       r'Pair & $N$ & $a_N/V_{2N}$ & $r_A$ & $\Delta_N$ & $r_\nu$\\',r'\midrule']
for case in CASES:
    for r in rows:
        if r['case']!=case or r['M']!=127:continue
        rate=lambda k:'---' if k not in r else f'{r[k]:.2f}'
        lines.append(case.capitalize()+f" & {r['N']} & {sci(r['relative_action_change'])} & {rate('action_order')} & {sci(r['path_difference'])} & {rate('path_order')}"+r'\\')
    if case==CASES[0]:lines.append(r'\midrule')
lines += [r'\bottomrule',r'\end{tabular}',
    r'\caption{Geodesic time refinement at $M=127$. Each row compares $N$ and $2N$ time cells with the same endpoints and spatial operator. The action change $a_N$ and common-node path difference $\Delta_N$ are defined in \eqref{eq:geo-time-differences}. The empirical orders are $r_A=\log_2(a_{N/2}/a_N)$ and $r_\nu=\log_2(\Delta_{N/2}/\Delta_N)$; their first values require an uncomputed coarser mesh. The final row of each pair compares $N=256$ with $N=512$. These are successive-mesh differences, not errors relative to an exact geodesic.}',
    r'\label{tab:geo-time-convergence}',r'\end{table}']
(R/'convergence-table.tex').write_text('\n'.join(lines)+'\n')
lines=[r'\begin{table}[!htbp]',r'\centering\small',r'\begin{tabular}{@{}llrrrr@{}}',r'\toprule',
    r'Pair & $M$ & $V_{512}$ & $\max_N g_N$ & $\max_N c_N$ & $R_{512}$\\',r'\midrule']
for r in validation:
    lines.append(r['case'].capitalize()+f" & {r['M']} & {sci(r['action_upper'],7)} & {sci(r['max_relative_gap'])} & {sci(r['max_correction'])} & {sci(r['repeat_path_difference'])}"+r'\\')
lines += [r'\bottomrule',r'\end{tabular}',
    r'\caption{Optimization checks for the geodesic refinement series. $V_{512}$ is the interval upper action bound on the finest time mesh. The maximum relative interval gap $g_N=(V_N-D_N)/D_N$ and the maximum path modification $c_N$ in \eqref{eq:geo-time-correction} include all six time meshes and the tighter repeat. $R_{512}$ is the maximum common-time grid $L^1$ difference between the selected paths at conic tolerances $10^{-12}$ and $10^{-13}$, with $N=512$. The gap bounds certify action accuracy; the repeat tests numerical stability of the selected density path and does not certify its distance to a minimizer.}',
    r'\label{tab:geo-time-validation}',r'\end{table}']
(R/'validation-table.tex').write_text('\n'.join(lines)+'\n')
print(json.dumps(dict(validation=validation,finest_comparisons=[r for r in rows if r['N']==256]),indent=2))
