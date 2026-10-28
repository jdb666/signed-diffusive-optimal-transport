"""Independent high-precision scalar references, zero branch, and failure tests."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent/'kernels'))
import numpy as np
import torch
import mpmath as mp
from checked_prox import perspective_prox,ProximalSolveError
ROOT=Path(__file__).resolve().parent
mp.mp.dps=70
rng=np.random.default_rng(26)
rows=[]
for omega in [0.,.01,1.,10.]:
 for b in [.001,1.,100.]:
  for qh,vh in zip(rng.uniform(-2,3,12),rng.normal(0,4,12)):
   qt=torch.tensor([qh],dtype=torch.float64);vt=torch.tensor([vh],dtype=torch.float64)
   q,v,info=perspective_prox(qt,vt,b,omega)
   bh,eh,ah,ch=map(mp.mpf,[b,omega,float(qh),float(vh)])
   if omega==0 and ah+ch*ch/(2*bh)<=0: qr=mp.mpf(0)
   else:
    def fun(x):
     qq=mp.exp(x) if omega else x
     return qq-ah-bh*ch*ch/(2*(qq+bh)**2)+(eh*x if omega else 0)
    lo=mp.mpf(-1000) if omega else mp.mpf(0)
    hi=mp.mpf(1000) if omega else max(mp.mpf(0),ah)+(bh*ch*ch/2)**(mp.mpf(1)/3)+1
    for _ in range(300):
     mid=(lo+hi)/2
     if fun(mid)>0:hi=mid
     else:lo=mid
    qr=mp.exp((lo+hi)/2) if omega else (lo+hi)/2
   vr=ch*qr/(qr+bh)
   err=float(mp.sqrt((mp.mpf(float(q))-qr)**2+(mp.mpf(float(v))-vr)**2))
   assert err<3e-12*(1+abs(qh)+abs(vh)),(b,omega,qh,vh,err)
   rows.append(dict(b=b,omega=omega,qhat=float(qh),vhat=float(vh),error=err,**info))
# Explicit branch boundary and strict sides at moderate scale.
for qh,expected in [(-.500001,True),(-.5,True),(-.499999,False),(2.,False)]:
 q,v,_=perspective_prox(torch.tensor([qh],dtype=torch.float64),torch.ones(1,dtype=torch.float64),1.)
 assert (float(q)==0)==expected
failures=[]
for args in [dict(maxit=1),dict(omega=.0001)]:
 try: perspective_prox(torch.tensor([1. if 'maxit' in args else -2.],dtype=torch.float64),torch.tensor([1.],dtype=torch.float64),1.,**args)
 except ProximalSolveError as exc:failures.append(str(exc))
 else:raise AssertionError('Expected explicit inner-solve failure')
result=dict(cases=len(rows),maximum_pair_error=max(r['error'] for r in rows),max_inner_iterations=max(r['iterations'] for r in rows),expected_failures=failures,rows=rows)
(ROOT/'results/prox_checks.json').write_text(json.dumps(result,indent=2))
print({k:v for k,v in result.items() if k!='rows'})
