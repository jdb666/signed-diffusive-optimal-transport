from pathlib import Path
import difflib, hashlib, json, re, shutil
import numpy as np

w=Path(__file__).resolve().parent
r=Path(__file__).resolve().parents[2]  # the paper folder
code=r/'PUBLIC'/'ipm_clarabel'
w.mkdir(exist_ok=True);(w/'build').mkdir(exist_ok=True)
for src,dst in [('numerical_part_dr_ipm.tex','before.tex'),('numerical_part_dr_ipm.pdf','before.pdf'),('RESEARCH_CONTEXT.md','before-context.md'),('dr-ipm-evidence/verification.json','before-verification.json')]:
    if not (w/dst).exists():shutil.copy2(r/src,w/dst)
base=code/'results/jko_vacuum_survey'
data=json.loads(base.with_suffix('.json').read_text())
arrays=np.load(base.with_suffix('.npz'))
rows=[v for v in data['rows'] if v['kind']=='iso' and v['M']==128]
assert len(rows)==36
grids={}
for v in rows:
    k=v['key'];t=arrays[k+'_t'];mn=arrays[k+'_min'];j=int(np.argmin(mn))
    assert len(t)==len(mn)==v['steps']+1
    assert v['k']==j and v['uncertified']==0
    assert np.isclose(v['ratio'],mn[j]/mn[0],rtol=1e-14)
    assert np.isclose(v['t_inf'],t[j],rtol=1e-14,atol=0)
    assert np.isclose(arrays[k+'_prof'].min(),mn[j],rtol=1e-14)
    grids[v['level']]={'steps':v['steps'],'first_positive_time':float(t[1]),'last_time':float(t[-1]),'ratio':float(t[2]/t[1])}

def sci(x, digits=3):
    if x==0:return '0'
    mant,exp=f'{x:.{digits-1}e}'.split('e')
    return mant+r'\cdot10^{'+str(int(exp))+'}'

body=[]
fits={}
for order in (2,4,8,16):
    times=[]
    if order!=2:body.append(r'\addlinespace')
    for delta in (1e-2,1e-4,1e-6):
        rr=[next(v for v in rows if v['a']==order//2 and v['b']==delta and v['level']==lev) for lev in ('L1','L2','L3')]
        body.append(f'{order} & $10^{{{int(round(np.log10(delta)))}}}$ & '+ ' & '.join(f"{v['ratio']:.4f}" for v in rr)+' & $'+sci(rr[2]['t_inf'])+r'$\\')
        times.append(rr[2]['t_inf'])
    if order>2:fits[str(order)]=float(np.polyfit(np.log([1e-2,1e-4,1e-6]),np.log(times),1)[0])
table=r'''\begin{table}[htbp]
\centering\small
\begin{tabular}{@{}rrrrrr@{}}
\toprule
$2r$ & $\delta$ & $d_1$ & $d_2$ & $d_3$ & $t_{\rm dip}$ on $\mathcal T_3$\\
\midrule
'''+ '\n'.join(body)+r'''
\bottomrule
\end{tabular}
\caption{Initial-minimum experiment for \eqref{eq:isolated}: 36 IPM trajectories with $M=128$.
Here $d_j=d_{128,\mathcal T_j}$ is the relative minimum from \eqref{eq:dip}, evaluated at every recorded time, including $t=0$.
The three time grids start at $10^{-8}$, $10^{-9}$ and $10^{-10}$, with successive positive-time ratios $10^{1/47}$, $10^{1/94}$ and $10^{1/188}$; they end at $10^{-3}$ after 236, 565 and 1317 steps.
The last column gives the dip time on the finest grid; zero means that the recorded minimum is attained initially.
The stored densities are obtained by replacing entries below $10^{-300}$ by $10^{-300}$ and normalizing to unit quadrature mass.
The runs use the reference rounded Fourier operator, solver tolerance $10^{-12}$ and step-gap acceptance threshold $10^{-14}$.
No step failed the acceptance test; the displayed minima are not interval-certified.
The source records are listed in \cref{app:source-records}.}
\label{tab:isolatedsurvey}
\end{table}
'''
old=r'''The saved survey extends to $t=10^{-3}$.
For quadratic minima, it records no density value below the initial minimum during this time interval.
Higher-order minima decrease below their initial values, with deeper decreases as the positive floor is reduced.
The observed dip time also decreases.
These observations apply to the tested grids and time windows.'''
new=r'''\Cref{tab:isolatedsurvey} reports the relative minima and dip times for \eqref{eq:isolated} on three time grids.
Quadratic minima do not decrease at the recorded nodes and times.
For $2r=8$ and $16$, decreasing $\delta$ gives earlier and deeper decreases on each tested grid.
For $2r=4$ and $\delta=10^{-6}$, only the finest time grid records a decrease.

'''+table
a=(w/'before.tex').read_text();s=a
edits=[(old,new),
 (r'The measured exponents are fitted numerical estimates; the predicted exponent assumes',r'The measured exponents are least-squares slopes of $\log t_{\rm dip}$ against $\log\delta$, using the $\mathcal T_3$ times in \cref{tab:isolatedsurvey}; the predicted exponent assumes'),
 (r'\subsection{Source records}',r'\subsection{Source records}\label{app:source-records}'),
 (r''' \item \nolinkurl{ipm_clarabel/results/jko_inner_problem.json}:''',r''' \item \nolinkurl{ipm_clarabel/results/jko_vacuum_survey.json} and \nolinkurl{jko_vacuum_survey.npz} in the same directory:
 minimum histories and profiles for \cref{tab:isolatedsurvey,tab:dipscaling}.
 \item \nolinkurl{ipm_clarabel/results/jko_inner_problem.json}:''')]
for old,new in edits:
    assert s.count(old)==1,old[:80]
    s=s.replace(old,new)
(w/'numerical_part_dr_ipm.tex').write_text(s)
(w/'changes.diff').write_text(''.join(difflib.unified_diff(a.splitlines(True),s.splitlines(True),fromfile='before.tex',tofile='numerical_part_dr_ipm.tex')))
preserved={}
for env in ['figure','equation','proposition','lemma','tikzpicture']:
    pat=r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}'
    original=re.findall(pat,a,re.S);assert original==re.findall(pat,s,re.S);preserved[env]=len(original)
original=re.findall(r'\\begin\{table\}.*?\\end\{table\}',a,re.S)
updated=re.findall(r'\\begin\{table\}.*?\\end\{table\}',s,re.S)
assert len(original)==22 and len(updated)==23
assert sum(v in updated for v in original)==21
preserved['unchanged_tables']=21
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
audit={'selected_runs':rows,'time_grids':grids,'checked_summaries_against_npz':36,
       'fitted_exponents':fits,'source_hashes':{str(p):sha(p) for p in [base.with_suffix('.json'),base.with_suffix('.npz'),code/'jko_vacuum_survey.py',code/'jko_clarabel.py']},
       'preserved_blocks':preserved,'new_solver_runs':0,'new_tables':1,
       'corrected_conclusion':'Decrease with delta is not monotone for order 4; only the finest time grid records the dip at delta=1e-6.'}
(w/'data-audit.json').write_text(json.dumps(audit,indent=2)+'\n')
shutil.copy2(w.parent/'dip_time_scaling/check_pages.py',w/'check_pages.py')
for p in (w.parent/'dip_time_scaling/build').iterdir():
    if p.suffix in ['.aux','.toc','.out']:shutil.copy2(p,w/'build'/p.name)
print(json.dumps({'rows_verified':36,'new_tables':1,'fits':fits,'preserved':preserved},indent=2))
