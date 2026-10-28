#!/usr/bin/env python3
from pathlib import Path
import json,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
R=HERE/'results'; F=HERE/'figures'; F.mkdir(exist_ok=True)
rows=json.loads((R/'summary.json').read_text())
plt.rcParams.update({'font.size':10,'axes.labelsize':11,'legend.fontsize':8,'axes.spines.top':False,'axes.spines.right':False,'savefig.bbox':'tight','pdf.fonttype':42})
colors={32:'#1f5b91',64:'#714c91',128:'#ae4233'}
fig,axes=plt.subplots(1,2,figsize=(9.6,3.35))
for ax,case,title in zip(axes,['smooth','peaked'],['Smooth positive profile','Peaked profile']):
 for M in sorted({r['M'] for r in rows if r['case']==case}):
  rr=[r for r in rows if r['case']==case and r['M']==M]
  ax.loglog([r['tau'] for r in rr],[r['final_l1_ode'] for r in rr],'-o',ms=4,color=colors[M],label=f'M = {M}')
 rr=[r for r in rows if r['case']==case and r['M']==128]
 x=np.array([r['tau'] for r in rr]);y=rr[-1]['final_l1_ode']*x/x[-1]
 ax.loglog(x,1.5*y,'--',color='.4',lw=1,label='slope 1')
 ax.set(xlabel=r'Time step $\tau$',ylabel=r'Final-time difference $E_T$',title=title)
 ax.grid(True,which='both',alpha=.18);ax.legend()
fig.tight_layout();fig.savefig(F/'time_convergence.pdf');fig.savefig(F/'time_convergence.png',dpi=140);plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(9.6,3.35))
ref=np.load(R/'peaked_M128_reference.npz');refv=ref['rho'];tref=ref['t'];ini=ref['nu0'].min()
steps=[16,32,64,128,256];palette=plt.cm.plasma(np.linspace(.06,.88,len(steps)))
for n,col in zip(steps,palette):
 d=np.load(R/f'peaked_M128_n{n}.npz');t=d['t'];rho=d['rho'];reference=refv[::256//n]
 axes[0].plot(t*1e5,rho.min(axis=1)/ini,color=col,label=f'n = {n}')
 axes[1].plot(t*1e5,np.mean(np.abs(rho-reference),axis=1),color=col)
axes[0].plot(tref*1e5,refv.min(axis=1)/ini,'--',color='black',lw=1,label='ODE reference')
axes[0].set(xlabel=r'Time $t$ ($10^{-5}$)',ylabel=r'$\min_i\nu_i(t)\,/\,\min_i\nu_i(0)$',title='Density minimum')
axes[1].set(xlabel=r'Time $t$ ($10^{-5}$)',ylabel=r'$\|\nu(t_k)-u_M(t_k)\|_{1,M}$',title='Difference along the trajectory')
for ax in axes:ax.grid(alpha=.2)
axes[0].legend(ncol=2)
fig.tight_layout();fig.savefig(F/'time_minima.pdf');fig.savefig(F/'time_minima.png',dpi=140);plt.close(fig)

def sci(v):
 if v==0:return '$0$'
 mant,exp=f'{v:.2e}'.split('e');return f'${mant}\\cdot10^{{{int(exp)}}}$'
lines=[r'\begin{table}[htbp]',r'\centering\small',r'\begin{tabular}{@{}lrrrrrr@{}}',r'\toprule',r'Profile & $n$ & $\tau$ & $E_T$ & $r_T$ & $E_{\rm path}$ & $D_{\tau}$\\',r'\midrule']
for case in ['smooth','peaked']:
 rr=[r for r in rows if r['case']==case and r['M']==128]
 for ix,r in enumerate(rr):
  rate='---' if ix==0 else f"{np.log2(rr[ix-1]['final_l1_ode']/r['final_l1_ode']):.2f}"
  halving=sci(r['max_l1_halving']) if 'max_l1_halving' in r else '---'
  lines.append(('Smooth' if case=='smooth' else 'Peaked')+f" & {r['n']} & {sci(r['tau'])} & {sci(r['final_l1_ode'])} & {rate} & {sci(r['max_l1_ode'])} & {halving}"+r'\\')
 if case=='smooth':lines.append(r'\midrule')
lines+= [r'\bottomrule',r'\end{tabular}',r'\caption{Time refinement at $M=128$. The final-time difference $E_T$, the maximum difference at computed times $E_{\rm path}$, and the comparison $D_\tau$ between consecutive time meshes are defined in \eqref{eq:merged-errors}. The observed final-time order is $r_T=\log_2(E_T(2\tau)/E_T(\tau))$. The reference is the fixed-grid ODE solution computed with the tighter tolerances in \cref{tab:merged-protocol}. No reference at a finer entropic mesh is available in the last row of each profile.}',r'\label{tab:merged-convergence}',r'\end{table}']
(R/'convergence-table.tex').write_text('\n'.join(lines))
lines=[r'\begin{table}[htbp]',r'\centering\small',r'\begin{tabular}{@{}lrrrr@{}}',r'\toprule',r'Profile & $M$ & Maximum interval gap & Maximum step $L^1$ bound & ODE tolerance difference\\',r'\midrule']
spatial=[]
for case in ['smooth','peaked']:
 for M in sorted({r['M'] for r in rows if r['case']==case}):
  rr=[r for r in rows if r['case']==case and r['M']==M]
  lines.append(('Smooth' if case=='smooth' else 'Peaked')+f" & {M} & {sci(max(r['max_gap'] for r in rr))} & {sci(max(r['max_step_l1'] for r in rr))} & {sci(rr[0]['reference_tolerance_difference'])}"+r'\\')
  d=np.load(R/f'{case}_M{M}_n256.npz');ref=np.load(R/f'{case}_M{M}_reference.npz')
  v=dict(case=case,M=M,minimum_ratio=float(d['rho'].min()/d['nu0'].min()),ode_minimum_ratio=float(ref['rho'].min()/ref['nu0'].min()))
  if M<128:
   f=np.load(R/f'{case}_M{2*M}_n256.npz')
   v['spatial_l1']=float(np.mean(np.abs(d['rho']-f['rho'][:,::2]),axis=1).max())
  spatial.append(v)
lines += [r'\bottomrule',r'\end{tabular}',r'\caption{Accuracy checks over all five time meshes for each profile and spatial grid. Interval gaps and step density bounds concern the minimizer with the recorded input density, as in \cref{app:mass}; they are not trajectory error bounds. The last column is the maximum grid $L^1$ difference between the two Radau reference integrations at the 257 common times. All entropic steps satisfy the prescribed interval acceptance test.}',r'\label{tab:merged-validation}',r'\end{table}']
(R/'validation-table.tex').write_text('\n'.join(lines))
lines=[r'\begin{table}[htbp]',r'\centering\small',r'\begin{tabular}{@{}lrrrr@{}}',r'\toprule',r'Profile & $M$ & Computed minimum ratio & ODE minimum ratio & $S_M$\\',r'\midrule']
for r in spatial:
 lines.append(('Smooth' if r['case']=='smooth' else 'Peaked')+f" & {r['M']} & {r['minimum_ratio']:.6f} & {r['ode_minimum_ratio']:.6f} & "+(sci(r['spatial_l1']) if 'spatial_l1' in r else '---')+r'\\')
lines += [r'\bottomrule',r'\end{tabular}',r'\caption{Spatial comparison and density minima at $n=256$. Each minimum ratio divides the smallest sampled density, including the initial time, by the initial minimum on that grid. The ODE reference is sampled at the same times. The nested-grid difference $S_M$ is defined in \eqref{eq:merged-spatial}; no grid with $M=256$ was computed. This comparison tests spatial sensitivity at a prescribed time step and does not bound continuum discretization error.}',r'\label{tab:merged-minima}',r'\end{table}']
(R/'minima-table.tex').write_text('\n'.join(lines))
(R/'spatial-summary.json').write_text(json.dumps(spatial,indent=2))
meta=dict(steps=sum(r['n'] for r in rows),runs=len(rows),fallbacks=sum(r['fallbacks'] for r in rows),second_looks=sum(r['second_looks'] for r in rows),min_raw=min(r['minimum_raw'] for r in rows),max_mass_error=max(r['max_mass_error'] for r in rows),max_entropy_increase=max(r['max_entropy_increase'] for r in rows))
(R/'aggregate.json').write_text(json.dumps(meta,indent=2))
macros='\n'.join([f'\\newcommand{{\\MergedRunCount}}{{{meta["runs"]}}}',f'\\newcommand{{\\MergedStepCount}}{{{meta["steps"]}}}',f'\\newcommand{{\\MergedFallbackCount}}{{{meta["fallbacks"]}}}',f'\\newcommand{{\\MergedSecondLookCount}}{{{meta["second_looks"]}}}'])
(R/'macros.tex').write_text(macros+'\n')
print(json.dumps({'aggregate':meta,'spatial':spatial},indent=2))
