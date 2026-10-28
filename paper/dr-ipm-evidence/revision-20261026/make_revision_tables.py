"""Generate manuscript tables exclusively from stored records."""
from pathlib import Path
import json,re,math
import numpy as np
ROOT=Path(__file__).resolve().parent
D=ROOT/'results'
def sci(x,digits=2):
 if x==0:return '$0$'
 a,b=f'{x:.{digits}e}'.split('e');return '$'+a+r'\cdot10^{'+str(int(b))+'}$'
def upward(x):
 step=10.**(math.floor(math.log10(x))-1)
 return sci(math.ceil(x/step)*step,1)
def table(spec,head,body,caption,label):
 return '\n'.join([r'\begin{table}[htbp]',r'\centering\small',r'\begin{tabular}{@{}'+spec+r'@{}}',r'\toprule',head+r'\\',r'\midrule',*body,r'\bottomrule',r'\end{tabular}',r'\caption{'+caption+'}',r'\label{'+label+'}',r'\end{table}',''])
a=json.loads((D/'geodesic_checks.json').read_text());body=[]
for r in a:
 body.append(({'creneau':'Box'}.get(r['case'],r['case'].capitalize()))+f" & {r['zeros']} & {r['different_zero_nodes']} & "+sci(r['max_prox_density_difference'])+' & '+sci(r['prox_checks']['max_scalar_residual_norm'])+f" & {r['legacy_seconds']:.2f} & {r['seconds']:.2f}"+r'\\')
checked=table('lrrrrrr',r'Pair & Zeros & Changed & $\|\Delta\nu\|_\infty$ & $\max\|g\|_2$ & Old (s) & Checked (s)',body,r'Comparison of the historical and checked proximal kernels after 3000 DR iterations, with $M=63$, $N=64$, $\beta=10^6$, and $b=1$. Both start from the same linear path and use the same Fourier operator. Zeros count interior proximal density entries; Changed counts nodes where zero status differs between kernels. The density difference uses the final proximal outputs. The residual column is the largest Euclidean scalar-residual norm over checked proximal calls. Times are one local execution per kernel on logical CPU 0 with one thread; they cover the DR loop and residual recording, not the final action evaluation. No inner solve failed. The test checks reproducibility of these finite runs, not the limiting active set.','tab:checked-prox')
(D/'checked_prox_table.tex').write_text(checked)
a=json.loads((D/'analytic_spectra.json').read_text());body=[]
for r in a:
 fits=r['observed_fits'];fd=max(abs(x['rho_quotient']-r['rho_analytic']) for x in r['finite_differences'])
 body.append(sci(r['beta'],0)+f" & {r['b']:g} & {r['rho_analytic']:.7f} & {min(fits):.7f}--{max(fits):.7f} & "+sci(fd)+f" & {r['fixed_dimensions'][1]}"+r'\\')
spectrum=table('rrrrrr',r'$\beta$ & $b$ & $\rho_{\rm an}$ & Observed range & FD difference & Fixed dim.',body,r'Analytic local DR spectra for the peaked pair, $M=15$, $N=16$, using the checked proximal kernel and stopping at relative update norm $10^{-12}$ (cap 16000). No run reached the cap. No eigenvalue is removed by its modulus. Fixed-space dimensions agree at singular-value tolerances $10^{-8},10^{-10},10^{-12}$. Observed ranges use up to the last 500, 1000, and 2000 eligible updates. FD difference is the largest spectral-factor discrepancy for centered-difference steps $10^{-5},10^{-7},10^{-9}$. These are floating-point diagnostics at a final iterate, not bounds at the exact fixed point.','tab:spectralchecks')
(D/'spectral_table.tex').write_text(spectrum)
a=json.loads((D/'entropic_checks.json').read_text());body=[]
for r in a:
 f=f"{r['factor']:g}" if r['solver']=='DR' else '--'
 label=r['solver']+(f' ({f})' if r['solver']=='DR' else '')
 body.append(f"{r['M']} & {r['p']} & "+sci(r['epsilon'],0)+f" & {label} & {r['iterations']} & {r['iteration_seconds']:.3f} & {r['end_to_end_seconds']:.3f} & "+upward(r['gap_ub'])+r'\\')
common=table('rrrlrrrr',r'$M$ & $p$ & $\varepsilon$ & Solver ($f$) & Iter. & Solve (s) & Total (s) & Gap bound',body,r'Common-input entropic comparison for \eqref{eq:flowdata} at $\tau=10^{-6}$. Displayed gap bounds are rounded upward. Every row has an interval optimization-gap bound at most $10^{-9}$, with mass corrections from \cref{app:mass} and the binary64 Fourier symbol specified in the archive. DR uses $\beta=1/\tau$ and $\omega=f\sqrt{\min\nu^{\rm old}\max\nu^{\rm old}}$, with all three tested factors reported. DR checks the gap every 25 updates. Solve time records its iteration loop, or the sum of IPM solver times over all attempts. Total time also includes initialization, assembly, candidate normalization, floating-point screening, interval validation, and candidate recording. IPM tries tolerances $10^{-7},10^{-9},10^{-11}$ until acceptance; all attempted iterations and times are counted. Times are single local executions on logical CPU 0 with one thread, not medians. The separate analytic spectral diagnostics are excluded.','tab:common-entropic')
(D/'common_entropic_table.tex').write_text(common)
# The parameter scan itself is the selection cost; expose it instead of hiding it.
body=[]
for M,p,eps in [(32,4,.001),(64,16,.001),(64,16,.000001)]:
 group=[r for r in a if r['solver']=='DR' and r['M']==M and r['p']==p and r['epsilon']==eps]
 body.append(f'{M} & {p} & '+sci(eps,0)+' & '+' / '.join(f"{r['local_rho']:.6f}" for r in group)+' & '+f"{sum(r['end_to_end_seconds'] for r in group):.3f}"+r'\\')
param=table('rrrlr',r'$M$ & $p$ & $\varepsilon$ & $\rho(T)$ for $f=0.3,1,3$ & Scan time (s)',body,r'Parameter sensitivity for the three entropic inputs in \cref{tab:common-entropic}. The spectra use analytic positive-branch proximal derivatives and the exact linear projection matrix at the final checked iterates; no unit-circle cutoff is applied. The scan time sums the complete three-run cost, before choosing a factor. The heuristic factor $f=1$ gives the fewest updates among these tests; a smaller final local spectral radius need not predict the total work from the initial iterate.','tab:entropic-parameter-check')
(D/'entropic_parameter_table.tex').write_text(param)
# Both sides of the transition in the original saved candidate arrays.
source=ROOT.parent/'data';a=json.loads((source/'diffusivity_observation.json').read_text());body=[];detail=[]
for r in a:
 M=r['M'];ar=np.load(source/f'peaked_diffusivity_M{M}_N64_j15.npz');i=int(round(r['x_left']*M));j=i+1
 dw=abs(float(ar['momentum_rate'][i]-ar['momentum_rate'][j]));detail.append(dict(M=M,index=i,q_left=float(ar['q'][i]),q_right=float(ar['q'][j]),kappa_left=float(ar['kappa'][i]),kappa_right=float(ar['kappa'][j]),momentum_rate_difference=dw))
 body.append(f'{M} & '+sci(r['q_left'])+' & '+sci(r['q_right'])+f" & {r['kappa_left']:.5f} & {r['kappa_right']:.5f} & "+sci(dw)+' & '+sci(r['dr_ipm_edge_kappa_max'])+r'\\')
transition=table('rrrrrrr',r'$M$ & $q_L$ & $q_R$ & $\kappa_L$ & $\kappa_R$ & $|w_L-w_R|$ & $e_\kappa$',body,r'Two adjacent nodes at the positive-to-negative diffusivity transition of the saved peaked IPM candidate, with $N=64$, $j=15$, and $w=m/h=q\kappa$. The subscripts $L,R$ denote $i_M,i_M+1$ in the window near $x=0.55$. The last column is the maximum DR--IPM diffusivity difference at these two nodes. The same saved candidates and their interval transition checks are used as in the original comparison; entries are displayed rounded values, not error bounds for the exact minimizing path. The complete positions, iteration counts, and interval values remain in the source record.','tab:diffusivityobservation')
(D/'transition_table.tex').write_text(transition);(D/'transition_details.json').write_text(json.dumps(detail,indent=2))
print('Generated five numerical tables and transition details.')
