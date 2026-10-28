"""Checked/legacy DR comparison and analytic local spectra on explicit small grids."""
from pathlib import Path
import sys,json,time,os,platform,types
sys.path.insert(0,str(Path(__file__).resolve().parent/'kernels'))
import numpy as np
import scipy.linalg as la
import torch
from proximal_dr_scaled import ScaledDouglasRachford
ROOT=Path(__file__).resolve().parent
torch.set_num_threads(1)
if hasattr(os, 'sched_getaffinity'):
    cpu=min(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu})
else: cpu=None
(ROOT/'results'/('environment_'+Path(__file__).stem+'.json')).write_text(json.dumps(dict(python=sys.version,numpy=np.__version__,torch=torch.__version__,platform=platform.platform(),cpu=cpu,threads=1),indent=2))

def initial(case,M,N):
 if M==63:
  endpoints=np.load(ROOT/'data'/f'diffusive_{case}_M63_N64_qdldl1_C_tol1e-12.npz')['path'][[0,-1]]
 else:
  x=np.arange(M)/M
  # Peaked pair from the archived definition, centers 0.25 and 0.75.
  endpoints=[]
  for center in [.25,.75]:
   d=(x-center+.5)%1-.5
   a=.01+np.exp(-.5*(d/.025)**2);endpoints.append(a/a.mean())
  endpoints=np.array(endpoints)
 t=np.linspace(0,1,N+1)[:,None]
 path=torch.from_numpy((1-t)*endpoints[0]+t*endpoints[1])
 k=torch.arange(M//2+1,dtype=torch.float64)
 c=torch.zeros_like(k);c[1:]=1/(2*np.pi*k[1:])**2
 return path,c

def run(case,M,N,beta,b,legacy=False,cap=12000,tol=1e-11):
 path,c=initial(case,M,N);op=ScaledDouglasRachford(path,c,1/N,1/M,beta,b,True)
 if legacy:op._perspective_prox=op._perspective_prox_legacy
 nd=(N-1)*M;nm=N*M
 znu=path[1:-1].clone();zq=(path[1:]+path[:-1])/2;zv=op._apply_c(path[1:]-path[:-1]);zv-=((zv/zq).sum(1)/(1/zq).sum(1))[:,None]
 def unpack(z):return z[:nd].reshape(N-1,M),z[nd:nd+nm].reshape(N,M),z[nd+nm:].reshape(N,M)
 def flat(a):return torch.cat([x.reshape(-1) for x in a])
 def prox(z):
  dn,v,q=unpack(z);pv,pq=op._perspective_prox(v,q)
  return flat((dn.clamp_min(0),pv,pq))
 def project(z):return flat(op._affine_projection(*unpack(z)))
 z=flat((znu,zv,zq));hist=[];start=time.perf_counter()
 for it in range(1,cap+1):
  x=prox(z);y=project(2*x-z);d=y-x;r=float(torch.linalg.vector_norm(d));hist.append(r);z=z+d
  if r<=tol*hist[0]:break
 seconds=time.perf_counter()-start
 x=prox(z);xp=unpack(x);yp=unpack(project(2*x-z));feasible=op._feasible_path(yp[0]);action=op._feasible_action(feasible)
 meta=dict(case=case,M=M,N=N,beta=beta,b=b,legacy=legacy,iterations=it,seconds=seconds,residual=hist[-1]/hist[0],action=action,zeros=int((xp[0]==0).sum()),prox_checks=getattr(op,'prox_diagnostics',None))
 return op,z,prox,project,np.array(hist),feasible,x,meta

comparison=[]
for case in ['peaked','creneau','diffuse']:
 checked=run(case,63,64,1e6,1,cap=3000,tol=0)
 old=run(case,63,64,1e6,1,legacy=True,cap=3000,tol=0)
 *_,path,x,meta=checked;oldx=old[-2]
 meta.update(legacy_seconds=old[-1]['seconds'],legacy_action=old[-1]['action'],legacy_zeros=old[-1]['zeros'],max_prox_density_difference=float((x[:63*63]-oldx[:63*63]).abs().max()),different_zero_nodes=int(((x[:63*63]==0)!=(oldx[:63*63]==0)).sum()))
 np.savez_compressed(ROOT/'results'/f'checked_geodesic_{case}.npz',path=path.numpy(),z=checked[1].numpy(),proximal=x.numpy(),legacy_proximal=oldx.numpy(),residual=checked[4])
 comparison.append(meta);print('comparison',meta,flush=True)
(ROOT/'results/geodesic_checks.json').write_text(json.dumps(comparison,indent=2))

spectra=[]
for beta,b in [(1e4,1.),(1e4,10.),(1e6,.1),(1e6,1.)]:
 op,z,prox,project,hist,path,x,meta=run('peaked',15,16,beta,b,cap=16000,tol=1e-12)
 M,N=15,16;nd=(N-1)*M;nm=N*M;d=len(z);zn=z.numpy();xn=x.numpy();I=np.eye(d)
 p0=project(torch.zeros(d,dtype=torch.float64)).numpy()
 P=np.column_stack([project(torch.from_numpy(I[:,j].copy())).numpy()-p0 for j in range(d)])
 R=np.zeros((d,d));R[np.arange(nd),np.arange(nd)]=(zn[:nd]>0)
 F=[];Z=[]
 for i in range(nd):(F if zn[i]>0 else Z).append(I[:,i])
 branch=zn[nd+nm:]+zn[nd:nd+nm]**2/(2*b)
 for i in range(nm):
  ids=[nd+i,nd+nm+i];q=xn[ids[1]];v=xn[ids[0]]
  if q==0:
   for j in ids:Z.append(I[:,j])
  else:
   s=v/q;w=np.array([1.,-s]);R[np.ix_(ids,ids)]=np.eye(2)-(b/q)/(1+(b/q)*(1+s*s))*np.outer(w,w)
   vec=np.zeros(d);vec[ids]=[s,1];F.append(vec/np.linalg.norm(vec))
 T=I-R+P@(2*R-I)
 F=np.column_stack(F) if F else np.zeros((d,0));Z=np.column_stack(Z) if Z else np.zeros((d,0))
 def intersect(A,W,tol):
  if W.shape[1]==0:return W
  U,s,Vh=la.svd(A@W,full_matrices=False)
  return W@Vh[s<tol].T
 dimensions=[];Qs=[]
 for tol in [1e-8,1e-10,1e-12]:
  Q=np.column_stack([intersect(I-P,F,tol),intersect(P,Z,tol)])
  if Q.shape[1]:Q=la.qr(Q,mode='economic')[0]
  dimensions.append(Q.shape[1]);Qs.append(Q)
 Q=Qs[1];U=la.null_space(Q.T) if Q.shape[1] else I
 E=la.eigvals(U.T@T@U);rho=float(abs(E).max());fixeddef=float(la.norm((T-I)@Q,2)) if Q.shape[1] else 0.
 fd=[]
 for eps in [1e-5,1e-7,1e-9]:
  # Pointwise finite differences of the local prox, then exact linear P.
  def fdprox(delta):return (prox(z+delta)-prox(z-delta)).numpy()/(2*eps)
  Rh=np.zeros_like(R)
  for k in range(3):
   delta=torch.zeros_like(z)
   if k==0:delta[:nd]=eps
   elif k==1:delta[nd:nd+nm]=eps
   else:delta[nd+nm:]=eps
   y=fdprox(delta)
   if k==0:Rh[np.arange(nd),np.arange(nd)]=y[:nd]
   else:
    cols=nd+np.arange(nm)+(nm if k==2 else 0)
    Rh[nd+np.arange(nm),cols]=y[nd:nd+nm];Rh[nd+nm+np.arange(nm),cols]=y[nd+nm:]
  Th=I-Rh+P@(2*Rh-I)
  fd.append(dict(epsilon=eps,relative_frobenius_error=float(la.norm(Th-T)/la.norm(T)),rho_quotient=float(abs(la.eigvals(U.T@Th@U)).max())))
 valid=np.flatnonzero((np.arange(len(hist))>len(hist)//3)&(hist>1000*hist.min()))
 fits=[]
 for length in [500,1000,2000]:
  v=valid[-length-1:]
  fits.append(float((hist[v[-1]]/hist[v[0]])**(1/(v[-1]-v[0]))))
 meta.update(rho_analytic=rho,fixed_dimensions=dimensions,fixed_residual=fixeddef,observed_fits=fits,finite_differences=fd,minimum_nodal_input_margin=float(abs(zn[:nd]).min()),minimum_action_branch_margin=float(abs(branch).min()),projector_defect=float(la.norm(P@P-P)),eigenvalues_removed_by_old_cutoff=int((abs(la.eigvals(T))>=1-1e-6).sum()))
 spectra.append(meta)
 np.savez_compressed(ROOT/'results'/f'spectrum_beta{beta:g}_b{b:g}.npz',z=zn,proximal=xn,residual=hist,P=P,R=R,T=T,fixed_basis=Q,quotient_eigenvalues=E)
 (ROOT/'results/analytic_spectra.json').write_text(json.dumps(spectra,indent=2));print('spectrum',meta,flush=True)
