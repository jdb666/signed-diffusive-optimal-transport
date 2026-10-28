"""Independent primal/dual evaluations of saved IPM paths; no solver status is used as a bound."""
from pathlib import Path
import numpy as np,json,hashlib,time,shutil
import mpmath as mp
W=Path(__file__).resolve().parent;OUT=W/'data'
from evidence_paths import public_root
ROOT=public_root()
RUNS=ROOT/'ipm_clarabel/results/geodesic_runs'
LD=np.longdouble;PI=LD('3.1415926535897932384626433832795028841971693993751')

def matrices(M):
 d=np.arange(M);r=(d[:,None]-d[None,:])%M
 col=np.zeros(M,dtype=LD);lc=col.copy()
 for k in range(1,(M-1)//2+1):
  w=2*PI*k;tr=np.cos(2*PI*((k*d)%M)/M)
  col+=2/M*tr/(w*w);lc+=2/M*tr*(w*w)
 return col[r],lc[r]

def evaluate(a,C,L):
 raw=a['path'].astype(LD);P=a['upper_bound_path'].astype(LD)
 P=P/(P.sum(axis=1,keepdims=True)/P.shape[1])
 N,M=P.shape[0]-1,P.shape[1];dx=LD(1)/M;h=LD(1)/N
 q=(P[1:]+P[:-1])/2; z=(P[1:]-P[:-1])@C.T
 assert q.min()>0
 c=-(z/q).sum(1,keepdims=True)/(1/q).sum(1,keepdims=True);m=z+c
 V=dx/(2*h)*((m*m)/q).sum()
 psi=a['psi'].astype(LD);psi-=psi.mean(1,keepdims=True)
 chi=psi@C; sq=psi*psi
 theta=chi[1:]-chi[:-1]-h/4*(sq[1:]+sq[:-1])
 D=dx*((chi[0]-h/4*sq[0])*P[0]).sum()-dx*((chi[-1]+h/4*sq[-1])*P[-1]).sum()+theta.min(1).sum()
 cons=(a['mu'].astype(LD)*h)@L.T-(raw[1:]-raw[:-1])
 f=lambda x:float(x)
 return dict(V=f(V),D=f(D),relative_gap=f((V-D)/D),mass_defect_raw=f(abs(raw.mean(1)-1).max()),conservation_defect_raw=f(abs(cons).max()),conservation_defect_corrected=f(abs(m@L.T-(P[1:]-P[:-1])).max()),min_raw=f(raw[1:-1].min()),min_positive=f(P[1:-1].min()),min_midpoint=f(q.min()),density_change_max=f(abs(P-raw).max()),endpoint_normalization_change=f(abs(P[[0,-1]]-raw[[0,-1]]).max())),np.asarray(P,dtype=float)

def interval_bounds(a):
 # Exact-real input = each saved binary64 density divided by its exact row average.
 # Fourier operator uses mathematical pi, not a rounded FFT matrix.
 iv=mp.iv;iv.dps=40;mp.mp.dps=60
 N,M=a['path'].shape[0]-1,a['path'].shape[1]
 P=iv.matrix([[iv.mpf(float(x)) for x in row] for row in a['upper_bound_path']])
 for j in range(N+1):
  mass=sum(P[j,i] for i in range(M))/M
  for i in range(M):P[j,i]/=mass
 psi=iv.matrix([[iv.mpf(float(x)) for x in row] for row in a['psi']])
 for j in range(N):
  avg=sum(psi[j,i] for i in range(M))/M
  for i in range(M):psi[j,i]-=avg
 col=[sum(2*iv.cos(2*iv.pi*((k*d)%M)/M)/(2*iv.pi*k)**2 for k in range(1,(M-1)//2+1))/M for d in range(M)]
 C=iv.matrix([[col[(i-j)%M] for j in range(M)] for i in range(M)])
 delta=iv.matrix([[P[j+1,i]-P[j,i] for i in range(M)] for j in range(N)])
 Z=delta*C.T;chi=psi*C
 V=iv.mpf(0);D=iv.mpf(0)
 for j in range(N):
  q=[(P[j+1,i]+P[j,i])/2 for i in range(M)]
  assert all(x.a>0 for x in q)
  c=-sum(Z[j,i]/q[i] for i in range(M))/sum(1/x for x in q)
  V+=sum((Z[j,i]+c)**2/q[i] for i in range(M))*N/(2*M)
 for i in range(M):
  D+=(chi[0,i]-psi[0,i]**2/(4*N))*P[0,i]/M
  D-=(chi[N-1,i]+psi[N-1,i]**2/(4*N))*P[N,i]/M
 for j in range(1,N):
  r=[chi[j,i]-chi[j-1,i]-(psi[j-1,i]**2+psi[j,i]**2)/(4*N) for i in range(M)]
  lo=min(mp.mpf(x._mpi_[0]) for x in r);hi=min(mp.mpf(x._mpi_[1]) for x in r)
  D+=iv.mpf([lo,hi])
 def upper(x):return float(np.nextafter(float(mp.mpf(x._mpi_[1])),np.inf))
 def lower(x):return float(np.nextafter(float(mp.mpf(x._mpi_[0])),-np.inf))
 assert lower(D)>0
 return dict(decimal_precision=40,V_upper=upper(V),D_lower=lower(D),gap_upper=upper(V-D),relative_gap_upper=upper((V-D)/D),V_interval=str(V),D_interval=str(D),input='exact unit-mass normalization of saved binary64 arrays',operator='exact Fourier symbol -4*pi^2*k^2')

cached=json.loads((OUT/'ipm_validation.json').read_text()) if (OUT/'ipm_validation.json').exists() else []
rows=[]
for case in ['peaked','creneau','diffuse']:
 for M,N in [(63,64),(127,64),(255,64),(63,128),(63,256)]:
  stem=f'diffusive_{case}_M{M}_N{N}_qdldl1_C'+('_tol1e-12' if (M,N)==(63,64) else '')
  p=RUNS/(stem+'.npz')
  if not p.exists():continue
  a=np.load(p);meta=json.loads(p.with_suffix('.json').read_text())
  C,L=matrices(M);row,P=evaluate(a,C,L)
  row.update(case=case,M=M,N=N,source=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),tol=meta['tol'],iterations=meta['iterations'],status=meta['status'],seconds=meta['timing'].get('median_wall',meta['timing']))
  np.savez_compressed(OUT/(stem+'.npz'),path=P,raw_path=a['path'],psi=a['psi'],mu=a['mu'])
  previous=next((x for x in cached if x['case']==case and x['M']==M and x['N']==N and x.get('sha256')==row['sha256'] and 'interval' in x),None)
  if previous:
   row['interval']=previous['interval'];row['validation_seconds']=previous['validation_seconds']
  else:
   start=time.perf_counter();row['interval']=interval_bounds(a);row['validation_seconds']=time.perf_counter()-start
  rows.append(row);(OUT/'ipm_validation.json').write_text(json.dumps(rows,indent=2))
  print(case,M,N,'gap',row['relative_gap'],'interval',row.get('interval',{}).get('relative_gap_upper'),'cons',row['conservation_defect_raw'],flush=True)
print('COMPLETE',len(rows),flush=True)
