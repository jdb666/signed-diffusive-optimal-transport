"""Revalidate saved revision results without rerunning an optimizer.

Use --geodesic-interval for an additional baseline geodesic interval evaluation.
This script needs NumPy, SciPy, Clarabel and mpmath, but not PyTorch.
"""
from pathlib import Path
import argparse,sys,json,hashlib,time
sys.path.insert(0,str(Path(__file__).resolve().parent/'kernels'))
import numpy as np
import scipy.linalg as la
import jko_clarabel as ipm
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--geodesic-interval',action='store_true');args=parser.parse_args()
report=dict(entropic=[],geodesic=[],spectra=[])
rows=json.loads((ROOT/'results/entropic_checks.json').read_text())
for row in rows:
 tag=f"M{row['M']}_p{row['p']}_eps{row['epsilon']:g}"
 if row['solver']=='DR':
  f=ROOT/'results'/f"entropic_dr_{tag}_f{row['factor']:g}_i{row['iterations']}.npz"
  expected=row['gap_ub'];a=np.load(f)
  cert=ipm.hp_certificate(a['nu'],a['chi'],a['nu0'],float(a['tau']),a['p'])
  assert cert['gap_ub']<=1e-9
  assert abs(cert['gap_ub']-expected)<=1e-20+abs(expected)*1e-10
  report['entropic'].append(dict(file=f.name,gap_upper=cert['gap_ub'],accepted=True))
 else:
  for attempt in row['attempts']:
   f=ROOT/'results'/f"entropic_ipm_{tag}_tol{attempt['tolerance']:g}.npz";a=np.load(f)
   cert=ipm.hp_certificate(a['nu'],a['chi'],a['nu0'],float(a['tau']),a['p'])
   expected=attempt['interval_gap_upper']
   assert abs(cert['gap_ub']-expected)<=1e-20+abs(expected)*1e-10
   report['entropic'].append(dict(file=f.name,gap_upper=cert['gap_ub'],accepted=cert['gap_ub']<=1e-9))
for row in json.loads((ROOT/'results/geodesic_checks.json').read_text()):
 a=np.load(ROOT/'results'/f"checked_geodesic_{row['case']}.npz");path=a['path'];N,M=path.shape[0]-1,path.shape[1]
 k=np.arange(M//2+1,dtype=float);c=np.zeros_like(k);c[1:]=1/(2*np.pi*k[1:])**2
 q=(path[1:]+path[:-1])/2
 raw=np.fft.irfft(np.fft.rfft(path[1:]-path[:-1],axis=1)*c,n=M,axis=1)
 m=raw-(raw/q).sum(1,keepdims=True)/(1/q).sum(1,keepdims=True)
 action=float(N/(2*M)*np.sum(m*m/q));assert abs(action-row['action'])<1e-14
 nd=(N-1)*M;assert np.count_nonzero(a['proximal'][:nd]==0)==row['zeros']
 report['geodesic'].append(dict(case=row['case'],action=action,zeros=row['zeros']))
for row in json.loads((ROOT/'results/analytic_spectra.json').read_text()):
 a=np.load(ROOT/'results'/f"spectrum_beta{row['beta']:g}_b{row['b']:g}.npz");P,R,Q=a['P'],a['R'],a['fixed_basis'];I=np.eye(len(P));T=I-R+P@(2*R-I)
 assert la.norm(T-a['T'])<1e-10 and la.norm(P@P-P)<1e-9
 U=la.null_space(Q.T) if Q.shape[1] else I
 rho=float(abs(la.eigvals(U.T@T@U)).max());assert abs(rho-row['rho_analytic'])<1e-10
 report['spectra'].append(dict(beta=row['beta'],b=row['b'],rho=rho,fixed_dimension=Q.shape[1]))
if args.geodesic_interval:
 from geodesic_interval import interval_bounds
 a=np.load(ROOT/'data/diffusive_peaked_M63_N64_qdldl1_C_tol1e-12.npz')
 report['geodesic_interval']=interval_bounds(a)
 assert report['geodesic_interval']['relative_gap_upper']<1e-8
out=ROOT/'results/revalidation.json';out.write_text(json.dumps(report,indent=2))
print('Validated',len(report['entropic']),'entropic candidates including rejected IPM attempts,',len(report['geodesic']),'geodesic comparisons, and',len(report['spectra']),'analytic spectra.')
if args.geodesic_interval:print('Geodesic interval relative gap:',report['geodesic_interval']['relative_gap_upper'])
