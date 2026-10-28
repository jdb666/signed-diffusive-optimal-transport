"""Common-input, common-interval-gap benchmark; all parameter choices reported."""
from pathlib import Path
import sys,json,time,os,platform
sys.path.insert(0,str(Path(__file__).resolve().parent/'kernels'))
import numpy as np
import scipy.linalg as la
import torch
import jko_clarabel as ipm
from jko_dr_scaled import JKOStepDR
ROOT=Path(__file__).resolve().parent
torch.set_num_threads(1)
if hasattr(os, 'sched_getaffinity'):
    cpu=min(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu})
else: cpu=None
(ROOT/'results'/('environment_'+Path(__file__).stem+'.json')).write_text(json.dumps(dict(python=sys.version,numpy=np.__version__,torch=torch.__version__,platform=platform.platform(),cpu=cpu,threads=1),indent=2))
TARGET=1e-9
rows=[]
# Warm up solver imports and tiny arithmetic outside the reported per-case times.
for M,power,eps in [(32,4,1e-3),(64,16,1e-3),(64,16,1e-6)]:
 tau=1e-6;p=ipm.symbol(M,code_freq=False);nu0=ipm.initial_datum(power,M,eps)
 c=-ipm.inverse_symbol(p);e0=float(np.sqrt(nu0.min()*nu0.max()))
 for factor in [.3,1.,3.]:
  start=time.perf_counter();e=factor*e0
  op=JKOStepDR(torch.from_numpy(nu0),torch.from_numpy(c),1/M,tau,1/tau,e)
  zq=torch.from_numpy(nu0.copy());zv=torch.zeros(M,dtype=torch.float64)
  iteration_seconds=0.;validation_seconds=0.;logs=[];residuals=[];success=False
  for it in range(1,30001):
   tick=time.perf_counter();q,v=op.prox(zq,zv);aq,av=op.project(2*q-zq,2*v-zv);dq,dv=aq-q,av-v
   r=float(torch.sqrt(dq.square().sum()+dv.square().sum()));residuals.append(r)
   if it%25==0:
    chi=((zq-q)/e).numpy().copy();candidate=q.numpy().copy();candidate/=candidate.mean()
   zq,zv=zq+dq,zv+dv;iteration_seconds+=time.perf_counter()-tick
   if it%25:continue
   tick=time.perf_counter()
   gap=ipm.reduced_value(candidate,nu0,tau,p)-ipm.dual_value(chi,nu0,tau,p)
   entry=dict(iteration=it,float_gap=gap)
   if gap<=TARGET:
    cert=ipm.hp_certificate(candidate,chi,nu0,tau,p);entry['interval_gap_upper']=cert['gap_ub']
    success=cert['gap_ub']<=TARGET
    np.savez_compressed(ROOT/'results'/f'entropic_dr_M{M}_p{power}_eps{eps:g}_f{factor:g}_i{it}.npz',nu=candidate,chi=chi,nu0=nu0,p=p,tau=tau)
   logs.append(entry);validation_seconds+=time.perf_counter()-tick
   if success:break
  endtoend=time.perf_counter()-start
  # Analytic derivative at the last checked proximal input/output.
  qn=q.numpy();vn=v.numpy();R=np.zeros((2*M,2*M));I=np.eye(2*M)
  for i in range(M):
   H=np.array([[e/qn[i]+op.b*vn[i]**2/qn[i]**3,-op.b*vn[i]/qn[i]**2],[-op.b*vn[i]/qn[i]**2,op.b/qn[i]]])
   ids=[i,M+i];R[np.ix_(ids,ids)]=la.inv(np.eye(2)+H)
  base=torch.zeros(M,dtype=torch.float64)
  p0=np.concatenate([x.numpy() for x in op.project(base,base)])
  P=np.column_stack([np.concatenate([x.numpy() for x in op.project(torch.from_numpy(I[:M,j]),torch.from_numpy(I[M:,j]))])-p0 for j in range(2*M)])
  spectral=float(abs(la.eigvals(I-R+P@(2*R-I))).max())
  row=dict(solver='DR',M=M,p=power,epsilon=eps,tau=tau,factor=factor,omega=e,iterations=it,success=success,gap_ub=cert['gap_ub'] if success else None,iteration_seconds=iteration_seconds,validation_seconds=validation_seconds,end_to_end_seconds=endtoend,local_rho=spectral,model_factor=max(float(nu0.max()/(nu0.max()+e)),float(e/(nu0.min()+e))),inner=op.prox_diagnostics,checks=logs)
  rows.append(row);(ROOT/'results/entropic_checks.json').write_text(json.dumps(rows,indent=2));print({k:v for k,v in row.items() if k not in ['checks','inner']},flush=True)
 # Same input and same acceptance test for conic method; all trials retained.
 start=time.perf_counter();logs=[];solve_seconds=0.;validation_seconds=0.
 for tol in [1e-7,1e-9,1e-11]:
  r=ipm.solve_step(nu0,tau,p,form='L',gamma='sqrt',sigma=M,ent='kl',scale='sqrt',row_scale=True,settings=ipm.default_settings(tol=tol,max_iter=300,threads=1))
  solve_seconds+=r['solve_time'];tick=time.perf_counter();cert=ipm.hp_certificate(r['nu'],r['chi'],nu0,tau,p);validation_seconds+=time.perf_counter()-tick
  entry={k:r[k] for k in ['status','iterations','build_time','wall_time','solve_time','gap_abs']};entry.update(tolerance=tol,interval_gap_upper=cert['gap_ub']);logs.append(entry)
  np.savez_compressed(ROOT/'results'/f'entropic_ipm_M{M}_p{power}_eps{eps:g}_tol{tol:g}.npz',nu=r['nu'],raw_nu=r['nu_raw'],chi=r['chi'],nu0=nu0,p=p,tau=tau)
  if cert['gap_ub']<=TARGET:break
 row=dict(solver='IPM',M=M,p=power,epsilon=eps,tau=tau,iterations=sum(r['iterations'] for r in logs),success=cert['gap_ub']<=TARGET,gap_ub=cert['gap_ub'],iteration_seconds=solve_seconds,validation_seconds=validation_seconds,end_to_end_seconds=time.perf_counter()-start,attempts=logs)
 rows.append(row);(ROOT/'results/entropic_checks.json').write_text(json.dumps(rows,indent=2));print(row,flush=True)
