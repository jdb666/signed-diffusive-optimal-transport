"""40-decimal interval bounds for the signed/nonnegative periodic geodesics."""
from pathlib import Path
import json,time,hashlib,argparse
import numpy as np
import mpmath as mp
HERE=Path(__file__).resolve().parent;OUT=HERE/'data'

def bounds(stem,positive):
    a=np.load(OUT/(stem+'.npz'));iv=mp.iv;iv.dps=40;mp.mp.dps=60
    N,M=a['path'].shape[0]-1,a['path'].shape[1]
    P=iv.matrix([[iv.mpf(float(x)) for x in row] for row in a['path']])
    for j in range(N+1):
        mass=sum(P[j,i] for i in range(M))/M
        for i in range(M):P[j,i]/=mass
    psi=iv.matrix([[iv.mpf(float(x)) for x in row] for row in a['psi']])
    for j in range(N):
        avg=sum(psi[j,i] for i in range(M))/M
        for i in range(M):psi[j,i]-=avg
    # C_code=-C_paper; use exact mathematical pi in the Fourier symbol.
    col=[sum(2*iv.cos(2*iv.pi*((k*d)%M)/M)/(2*iv.pi*k)**2 for k in range(1,(M-1)//2+1))/M for d in range(M)]
    C=iv.matrix([[col[(i-j)%M] for j in range(M)] for i in range(M)])
    delta=iv.matrix([[P[j+1,i]-P[j,i] for i in range(M)] for j in range(N)])
    Z=-delta*C.T;chi=psi*C
    def interval_min(xs):
        return iv.mpf([min(mp.mpf(x._mpi_[0]) for x in xs),min(mp.mpf(x._mpi_[1]) for x in xs)])
    def plus(x):
        return iv.mpf([max(mp.mpf(0),mp.mpf(x._mpi_[0])),max(mp.mpf(0),mp.mpf(x._mpi_[1]))])
    V=iv.mpf(0);D=iv.mpf(0)
    for j in range(N):
        q=[(P[j+1,i]+P[j,i])/2 for i in range(M)];assert all(x.a>0 for x in q)
        c=-interval_min([Z[j,i] for i in range(M)]) if positive else -sum(Z[j,i]/q[i] for i in range(M))/sum(1/x for x in q)
        V+=sum((Z[j,i]+c)**2/q[i] for i in range(M))*N/(2*M)
    sq=[[plus(psi[j,i])**2 if positive else psi[j,i]**2 for i in range(M)] for j in range(N)]
    for i in range(M):
        D+=(chi[0,i]-sq[0][i]/(4*N))*P[0,i]/M
        D-=(chi[N-1,i]+sq[N-1][i]/(4*N))*P[N,i]/M
    for j in range(1,N):
        theta=[chi[j,i]-chi[j-1,i]-(sq[j-1][i]+sq[j][i])/(4*N) for i in range(M)]
        D+=interval_min(theta)
    def upper(x):return float(np.nextafter(float(mp.mpf(x._mpi_[1])),np.inf))
    def lower(x):return float(np.nextafter(float(mp.mpf(x._mpi_[0])),-np.inf))
    return dict(M=M,N=N,nonnegative=positive,decimal_precision=40,V_upper=upper(V),D_lower=lower(D),gap_upper=upper(V-D),relative_gap_upper=upper((V-D)/D),V_interval=str(V),D_interval=str(D),data_sha256=hashlib.sha256((OUT/(stem+'.npz')).read_bytes()).hexdigest(),input='exact unit-mass normalization of saved binary64 density arrays, including endpoints',operator='exact Fourier symbol -4*pi^2*k^2')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('stem');p.add_argument('--positive',action='store_true');args=p.parse_args()
    start=time.perf_counter();res=bounds(args.stem,args.positive);res['seconds']=time.perf_counter()-start
    (OUT/(args.stem+'_interval.json')).write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res),flush=True)
