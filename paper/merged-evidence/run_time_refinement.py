#!/usr/bin/env python3
"""Reproduce Part C2 (modified JKO). Save candidates, multipliers, intervals and attempts."""
from pathlib import Path
import os,sys,time,json,hashlib,platform
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
import scipy
from scipy.integrate import solve_ivp
import clarabel,mpmath
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'kernels'))
import jko_clarabel as jc
OUT=HERE/'results';OUT.mkdir(exist_ok=True)
STEPS=[16,32,64,128,256]

def clean(v):
 if isinstance(v,np.ndarray):return v.tolist()
 if isinstance(v,np.generic):return v.item()
 if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [clean(x) for x in v]
 return v

summary=[]
for case,grids,T in [('smooth',[32,64,128],1e-4),('peaked',[64,128],8e-5)]:
 for M in grids:
  x=np.arange(M)/M
  nu0=1+.5*np.cos(2*np.pi*x) if case=='smooth' else jc.initial_datum(16,M,1e-3)
  nu0=jc.make_feasible(nu0)
  p=jc.symbol(M,False)
  L=jc.dense_operator(p,M)
  def rhs(t,u):
   if u.min()<=0:raise RuntimeError('Nonpositive Radau stage; no clipping permitted.')
   return -jc.apply_symbol(p,u*jc.apply_symbol(p,np.log(u)))
  def jac(t,u):
   v=jc.apply_symbol(p,np.log(u))
   return -(L*v[None,:])-((L*u[None,:])@L)/u[None,:]
  tgrid=np.linspace(0,T,max(STEPS)+1)
  refs=[];refstats=[]
  for tol in [1e-10,1e-12]:
   t0=time.perf_counter()
   sol=solve_ivp(rhs,(0,T),nu0,method='Radau',jac=jac,t_eval=tgrid,rtol=tol,atol=tol*1e-2)
   if not sol.success:raise RuntimeError(sol.message)
   refs.append(sol.y.T)
   refstats.append(dict(rtol=tol,atol=tol*1e-2,nfev=sol.nfev,njev=sol.njev,nlu=sol.nlu,wall_time=time.perf_counter()-t0,min_density=float(sol.y.min())))
  refdiff=float(np.max(np.mean(np.abs(refs[0]-refs[1]),axis=1)))
  np.savez_compressed(OUT/f'{case}_M{M}_reference.npz',t=tgrid,nu0=nu0,p=p,rho=refs[1],rho_looser=refs[0])
  (OUT/f'{case}_M{M}_reference.json').write_text(json.dumps(dict(runs=refstats,max_l1_tolerance_difference=refdiff),indent=2))
  runs={}
  for n in STEPS:
   stem=f'{case}_M{M}_n{n}'
   f=OUT/(stem+'.npz');j=OUT/(stem+'.json')
   if f.exists() and j.exists():
    runs[n]=np.load(f)['rho'];record=json.loads(j.read_text());summary.append(record['summary']);continue
   edges=np.linspace(0,T,n+1);nu=nu0.copy();nus=[nu.copy()];chis=[];checks=[];attempts=[]
   t0=time.perf_counter()
   for k,tau in enumerate(np.diff(edges)):
    r=jc.solve_step_robust(nu,float(tau),p,accept=1e-14,tol=1e-12,threads=1)
    h=jc.hp_certificate(r['nu'],r['chi'],nu,float(tau),p)
    if not np.isfinite(h['gap_ub']) or h['gap_ub']>1e-14:raise RuntimeError(f'{stem} step {k}: interval gap {h["gap_ub"]}')
    checks.append(h)
    attempts.append({key:r[key] for key in ['status','iterations','attempts','attempt_log','variant','min_nu_raw','mass_error','fallback','second_look','total_solve_time','total_wall_time']})
    nu=r['nu'];nus.append(nu.copy());chis.append(r['chi'].copy())
   rho=np.array(nus);runs[n]=rho
   reference=refs[1][::max(STEPS)//n]
   errors=np.mean(np.abs(rho-reference),axis=1)
   row=dict(case=case,M=M,n=n,T=T,tau=T/n,max_l1_ode=float(errors.max()),final_l1_ode=float(errors[-1]),minimum=float(rho.min()),relative_minimum=float(rho.min()/nu0.min()),minimum_time=float(edges[np.argmin(rho.min(axis=1))]),max_gap=max(z['gap_ub'] for z in checks),max_step_l1=max(z['l1_bound_ub'] for z in checks),max_mass_error=float(np.abs(rho.mean(axis=1)-1).max()),max_entropy_increase=float(np.diff([jc.entropy(z) for z in rho]).max()),fallbacks=sum(z['fallback'] for z in attempts),second_looks=sum(z['second_look'] for z in attempts),minimum_raw=min(z['min_nu_raw'] for z in attempts),wall_seconds=time.perf_counter()-t0,reference_tolerance_difference=refdiff)
   np.savez_compressed(f,t=edges,rho=rho,chi=np.array(chis),p=p,nu0=nu0)
   j.write_text(json.dumps(clean(dict(summary=row,checks=checks,steps=attempts)),indent=2))
   summary.append(row)
   print(json.dumps(row),flush=True)
  selected=[r for r in summary if r['case']==case and r['M']==M]
  for r in selected:
   n=r['n']
   if 2*n in runs:r['max_l1_halving']=float(np.max(np.mean(np.abs(runs[n]-runs[2*n][::2]),axis=1)))
   if n//2 in runs:r['observed_order_ode']=float(np.log2(next(a['max_l1_ode'] for a in selected if a['n']==n//2)/r['max_l1_ode']))
  (OUT/'summary.json').write_text(json.dumps(summary,indent=2))
meta=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,clarabel=clarabel.__version__,mpmath=mpmath.__version__,platform=platform.platform(),threads=1,steps=STEPS,solver_sha256=hashlib.sha256((HERE/'kernels/jko_clarabel.py').read_bytes()).hexdigest(),driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(OUT/'environment.json').write_text(json.dumps(meta,indent=2))
print('ALL TIME-REFINEMENT RUNS COMPLETE',flush=True)
