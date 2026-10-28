"""Recompute same-grid solver agreement and temporal refinement differences."""
from pathlib import Path
import numpy as np,json,hashlib
W=Path(__file__).resolve().parent;D=W/'data'
from evidence_paths import public_root
ROOT=public_root()
cross={};refine={}
for case in ['peaked','creneau','diffuse']:
 source=ROOT/'results/dr_conditioning'/f'bsweep_DIFFUSIVE_{case}_b1.npz'
 a=np.load(source);x=np.maximum(a['density'],0)
 p=np.load(D/f'diffusive_{case}_M63_N64_qdldl1_C_tol1e-12.npz')['path']
 cross[case]=dict(max_L1=float(abs(x-p[1:-1]).mean(1).max()),max_abs=float(abs(x-p[1:-1]).max()),max_IPM_at_DR_zero=float(p[1:-1][x==0].max()),DR_zero_count=int((x==0).sum()),DR_source=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest())
 if case!='creneau':
  paths={64:p}
  for n in [128,256]:paths[n]=np.load(D/f'diffusive_{case}_M63_N{n}_qdldl1_C.npz')['path']
  refine[case]={}
  for n in [64,128]:
   delta=abs(paths[n]-paths[2*n][::2]).mean(1)
   refine[case][str(n)]=dict(max_L1=float(delta.max()),j=int(delta.argmax()),N=n,time=float(delta.argmax()/n),history=delta.tolist())
(D/'crosscheck.json').write_text(json.dumps(cross,indent=2))
(D/'temporal_refinement.json').write_text(json.dumps(refine,indent=2))
print('Compared three DR/IPM path pairs and four temporal refinement pairs.')
