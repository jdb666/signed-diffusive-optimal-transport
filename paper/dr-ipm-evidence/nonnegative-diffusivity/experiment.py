"""Compare signed and nonnegative momentum in the report's periodic diffuse case.

Paper convention: L=d_xx, m/h is momentum per unit time, kappa=m/(h*q).
The imported Clarabel implementation has the opposite momentum sign, so its
added inequality is mu_code<=0. DR uses the paper's negative inverse symbol.
Install the dependencies listed in the reproduction package.
"""
from pathlib import Path
import os,sys,json,time,hashlib,argparse
os.environ.setdefault('MPLCONFIGDIR','/tmp/mpl-nonnegative-diffusivity')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from evidence_paths import public_root
ROOT=public_root()
sys.path[:0]=[str(ROOT/'notebook'),str(ROOT/'ipm_clarabel')]
import numpy as np
import torch
import scipy.sparse as sp
import clarabel
import geodesic_clarabel as gc
from proximal_dr_scaled import ScaledDouglasRachford
from scipy.optimize import brentq
HERE=Path(__file__).resolve().parent
OUT=HERE/'data'
OUT.mkdir(exist_ok=True)
torch.set_num_threads(1)


def symbols(M):
    k=np.arange(M//2+1,dtype=float)
    C=np.zeros_like(k);C[1:]=-1/(4*np.pi**2*k[1:]**2)
    L=-4*np.pi**2*k**2
    return C,L

def apply(a,sym):
    return np.fft.irfft(np.fft.rfft(a,axis=-1)*sym,n=a.shape[-1],axis=-1)

def evaluate(path,nonnegative):
    N,M=path.shape[0]-1,path.shape[1];h=1/N
    C,L=symbols(M);q=(path[1:]+path[:-1])/2
    if q.min()<=0:raise ValueError('Evaluation requires positive midpoint density')
    m0=apply(np.diff(path,axis=0),C)
    # The positive rescaling avoids overflow when densities are small.
    wt=q.min(axis=1,keepdims=True)/q
    c=-(m0*wt).sum(axis=1)/wt.sum(axis=1)
    if nonnegative:c=-m0.min(axis=1)
    m=m0+c[:,None]
    action=float(np.sum(m*m/q)/(2*h*M))
    return dict(action=action,m=m,q=q,kappa=m/(h*q),constant=c,
        conservation=float(np.max(np.abs(apply(m,L)-np.diff(path,axis=0)))),
        mass=float(np.max(np.abs(path.mean(axis=1)-1))),minimum_density=float(path.min()),
        minimum_momentum=float(m.min()),maximum_diffusivity=float(np.max(m/(h*q))))

def candidate(raw,nonnegative):
    N=raw.shape[0]-1
    clipped=raw.copy();clipped[1:-1]=np.maximum(clipped[1:-1],0)
    clipped[1:-1]/=clipped[1:-1].mean(axis=1,keepdims=True)
    best=None
    for eps in [0,1e-14,1e-12,1e-10,1e-8]:
        path=clipped.copy();path[1:-1]=(1-eps)*path[1:-1]+eps
        if np.min((path[:-1]+path[1:])/2)<=0:continue
        ev=evaluate(path,nonnegative)
        if best is None or ev['action']<best[1]['action']:best=(path,ev,eps)
    return best

def dual(psi,nonnegative):
    # chi=C_code psi=-C_paper psi; L_paper chi=-psi.
    N,M=psi.shape;C,_=symbols(M)
    psi=psi-psi.mean(axis=1,keepdims=True)
    chi=-apply(psi,C)
    square=np.maximum(psi,0)**2 if nonnegative else psi**2
    return chi,square

def dual_value(psi,path,nonnegative):
    N,M=psi.shape;h=1/N;chi,square=dual(psi,nonnegative)
    theta=chi[1:]-chi[:-1]-h/4*(square[1:]+square[:-1])
    return float(np.mean((chi[0]-h/4*square[0])*path[0])-np.mean((chi[-1]+h/4*square[-1])*path[-1])+theta.min(axis=1).sum())

def convex_endpoints(M,cushion=1e-2):
    # Gaussians of standard deviations .10 and .20 centred at the node centre (M-1)/(2M), with the cushion of
    # the diffuse data. The offsets (2i-M+1)/(2M) are exactly antisymmetric in binary64, so both arrays are
    # exactly symmetric about the centre; convex_order.py checks the convex order in exact arithmetic.
    offset=(2*np.arange(M)-M+1)/(2*M)
    def gaussian(sigma):
        values=cushion+np.exp(-0.5*(offset/sigma)**2)
        return values/values.mean()
    return gaussian(.10),gaussian(.20)

def endpoints(pair,M):
    # 'convex': narrow to wide, in convex order on [0,1); 'convex_reversed': the same laws exchanged.
    if pair=='diffuse':return None
    narrow,wide=convex_endpoints(M)
    return (narrow,wide) if pair=='convex' else (wide,narrow)

def run_ipm(M,N,nonnegative,tol=1e-11,robust=False,pair='diffuse',equilibrate=True):
    prob=gc.build('diffusive','diffuse',M,N,endpoints=endpoints(pair,M))
    if nonnegative:
        rows=np.arange(N*M);cols=prob['off']['mu']+rows
        extra=sp.csc_matrix((np.ones(N*M),(rows,cols)),shape=(N*M,prob['n']))
        prob['A']=sp.vstack([prob['A'],extra],format='csc')
        prob['b']=np.concatenate([prob['b'],np.zeros(N*M)])
        prob['cones']=prob['cones']+[clarabel.NonnegativeConeT(N*M)]
    extra=dict(equilibrate=equilibrate,static_regularization_constant=1e-7,iterative_refinement_reltol=1e-14,iterative_refinement_abstol=1e-14,iterative_refinement_max_iter=50) if robust else {}
    sol=gc.solve(prob,tol=tol,max_iter=300,time_limit=180,verbose=False,threads=1,**extra)
    unpack=gc.unpack(prob,sol['x'],sol['z'],sol['s'])
    path,ev,eps=candidate(unpack['path'],nonnegative)
    D=dual_value(unpack['psi'],path,nonnegative)
    raw_m=-unpack['mu']/N
    C,L=symbols(M)
    result={k:v for k,v in sol.items() if k not in ['x','z','s']}
    result.update(method='IPM',M=M,N=N,pair=pair,nonnegative=nonnegative,tolerance=tol,settings=extra,
        action=ev['action'],dual=D,relative_gap=(ev['action']-D)/ev['action'],mixture=eps,
        minimum_density=ev['minimum_density'],minimum_momentum=ev['minimum_momentum'],
        conservation=ev['conservation'],mass=ev['mass'],raw_minimum_density=float(unpack['path'].min()),
        raw_minimum_momentum=float(raw_m.min()),raw_conservation=float(np.max(np.abs(apply(raw_m,L)-np.diff(unpack['path'],axis=0)))))
    stem=f'ipm_{"positive" if nonnegative else "signed"}'+('' if pair=='diffuse' else '_'+pair)+f'_M{M}_N{N}'+('_robust' if robust else '')+('' if equilibrate else '_noeq')
    np.savez_compressed(OUT/(stem+'.npz'),path=path,m=ev['m'],q=ev['q'],kappa=ev['kappa'],raw_path=unpack['path'],raw_m=raw_m,psi=unpack['psi'])
    (OUT/(stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
    return result

class PositiveDR(ScaledDouglasRachford):
    def __init__(self,*args,nonnegative=False,**kw):
        super().__init__(*args,prox_solver='newton18',**kw);self.nonnegative=nonnegative
    def _perspective_prox(self,momentum,midpoint):
        v=momentum.clamp_min(0) if self.nonnegative else momentum
        m,q=super()._perspective_prox_newton18(v,midpoint)
        zero=(2*self.prox_scale*midpoint+v.square()<=0)
        return torch.where(zero,0.,m),torch.where(zero,0.,q)

def run_dr(M,N,nonnegative,beta=1e6,b=1.,tol=1e-11,maxit=60000,tag="",pair='diffuse'):
    nu0,nuN=gc.endpoint_data('diffuse',M) if pair=='diffuse' else endpoints(pair,M)
    t=np.linspace(0,1,N+1)[:,None];initial=(1-t)*nu0+t*nuN
    C,L=symbols(M)
    obj=PositiveDR(torch.from_numpy(initial),torch.from_numpy(C),1/N,1/M,beta=beta,prox_scale=b,clip=True,nonnegative=nonnegative)
    density=torch.from_numpy(initial[1:-1].copy());midpoint=torch.from_numpy((initial[1:]+initial[:-1])/2)
    initial_eval=evaluate(initial,nonnegative)
    momentum=torch.from_numpy(initial_eval['m'])*np.sqrt(beta)
    trace=[];r0=None;start=time.perf_counter()
    for it in range(1,maxit+1):
        pd=density.clamp_min(0);pm,pq=obj._perspective_prox(momentum,midpoint)
        yd,ym,yq=obj._affine_projection(2*pd-density,2*pm-momentum,2*pq-midpoint)
        dd,dm,dq=yd-pd,ym-pm,yq-pq
        density+=dd;momentum+=dm;midpoint+=dq
        if it==1 or it%100==0:
            r=float(torch.sqrt(dd.square().sum()+dm.square().sum()+dq.square().sum()))
            if r0 is None:r0=r
            rel=r/r0
            if it==1 or it%1000==0 or rel<=tol:
                path=obj._feasible_path(yd).numpy();ev=evaluate(path,nonnegative)
                trace.append(dict(iteration=it,relative_residual=rel,action=ev['action'],seconds=time.perf_counter()-start))
            if rel<=tol:break
    path=obj._feasible_path(yd).numpy();ev=evaluate(path,nonnegative)
    proximal=np.vstack([nu0,pd.numpy(),nuN]);prox_m=pm.numpy()/np.sqrt(beta);prox_q=pq.numpy()
    result=dict(method='DR',M=M,N=N,pair=pair,nonnegative=nonnegative,beta=beta,b=b,tolerance=tol,max_iterations=maxit,
        iterations=it,converged=rel<=tol,relative_residual=rel,seconds=time.perf_counter()-start,
        action=ev['action'],minimum_density=ev['minimum_density'],minimum_momentum=ev['minimum_momentum'],
        conservation=ev['conservation'],mass=ev['mass'],mixture=1e-12,
        raw_minimum_momentum=float(prox_m.min()),raw_conservation=float(np.max(np.abs(apply(prox_m,L)-np.diff(proximal,axis=0)))),
        raw_midpoint_defect=float(np.max(np.abs(prox_q-(proximal[:-1]+proximal[1:])/2))),trace=trace)
    stem=f'dr_{"positive" if nonnegative else "signed"}'+('' if pair=='diffuse' else '_'+pair)+f'_M{M}_N{N}'+('_'+tag if tag else '')
    np.savez_compressed(OUT/(stem+'.npz'),path=path,m=ev['m'],q=ev['q'],kappa=ev['kappa'],proximal_path=proximal,proximal_m=prox_m,proximal_q=prox_q)
    (OUT/(stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='trace'}),flush=True)
    return result

def checks():
    # Independent scalar minimizers and signed spectral projection check.
    rng=np.random.default_rng(42);M,N=15,8
    a,z=gc.endpoint_data('diffuse',M);t=np.linspace(0,1,N+1)[:,None];ini=(1-t)*a+t*z
    C,L=symbols(M);obj=PositiveDR(torch.tensor(ini),torch.tensor(C),1/N,1/M,beta=1e6,prox_scale=1,nonnegative=True)
    qhat=rng.normal(size=100);vhat=rng.normal(size=100)
    v,q=obj._perspective_prox(torch.tensor(vhat),torch.tensor(qhat));errors=[]
    for aa,bb,qq,vv in zip(qhat,vhat,q.numpy(),v.numpy()):
        bb=max(bb,0);f=lambda x:x-aa-bb*bb/(2*(x+1)**2)
        root=0 if f(0)>=0 else brentq(f,0,max(10,abs(aa)+abs(bb)+2),xtol=1e-14)
        errors.append(max(abs(qq-root),abs(vv-bb*root/(root+1))))
    assert max(errors)<1e-12,max(errors)
    r=[torch.tensor(rng.normal(size=shape)) for shape in [(N-1,M),(N,M),(N,M)]]
    yd,ym,yq=obj._affine_projection(*r);pp=np.vstack([a,yd.numpy(),z]);mom=ym.numpy()/1e3
    defect=max(np.max(np.abs(apply(mom,L)-np.diff(pp,axis=0))),np.max(np.abs(yq.numpy()-(pp[:-1]+pp[1:])/2)))
    assert defect<1e-11,defect
    rec=dict(proximal_error=max(errors),projection_constraint_error=float(defect))
    (OUT/'implementation_checks.json').write_text(json.dumps(rec,indent=2)+'\n');print(rec,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--M',type=int,default=63);p.add_argument('--N',type=int,default=64)
    p.add_argument('--method',choices=['ipm','dr','check'],required=True);p.add_argument('--positive',action='store_true');p.add_argument('--robust',action='store_true')
    p.add_argument('--tol',type=float,default=1e-11);p.add_argument('--maxit',type=int,default=60000)
    p.add_argument('--beta',type=float,default=1e6);p.add_argument('--b',type=float,default=1.)
    p.add_argument('--tag',default='');p.add_argument('--endpoints',choices=['diffuse','convex','convex_reversed'],default='diffuse')
    p.add_argument('--no-equilibrate',action='store_true',help='robust settings without Clarabel equilibration')
    args=p.parse_args()
    if args.method=='check':checks()
    elif args.method=='ipm':run_ipm(args.M,args.N,args.positive,args.tol,args.robust,args.endpoints,not args.no_equilibrate)
    else:run_dr(args.M,args.N,args.positive,beta=args.beta,b=args.b,tol=args.tol,maxit=args.maxit,tag=args.tag,pair=args.endpoints)
