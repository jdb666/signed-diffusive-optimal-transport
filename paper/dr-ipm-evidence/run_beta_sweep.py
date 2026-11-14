"""Fresh DR beta comparison, fixed b and common IPM objective reference."""
import os,sys,json,time,hashlib
from pathlib import Path
import numpy as np
import torch
from evidence_paths import public_root
ROOT=public_root()
sys.path.insert(0,str(ROOT/'notebook'))
from proximal_dr_scaled import ScaledDouglasRachford as BaseScaledDouglasRachford
class ScaledDouglasRachford(BaseScaledDouglasRachford):
    # Algorithm I.3 of the paper: 18 Newton iterations without residual test.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, prox_solver="newton18", **kwargs)
from run_newton_benchmark_suite import spatial_symbol
OUT=Path(__file__).resolve().parent/'data'
torch.set_num_threads(1)
cpu=min(os.sched_getaffinity(0));os.sched_setaffinity(0,{cpu})
M,N=63,64
sym=spatial_symbol('DIFFUSIVE',M,1/M)
rows=[]
for case in ['peaked','creneau','diffuse']:
 stem=ROOT/'ipm_clarabel/results/geodesic_runs'/f'diffusive_{case}_M63_N64_qdldl1_C_tol1e-12'
 a=np.load(str(stem)+'.npz')
 ref=json.loads(Path(str(stem)+'.json').read_text())['analysis']['D_hard']
 endpoints=torch.from_numpy(a['path'][[0,-1]].copy())
 t=torch.linspace(0,1,N+1,dtype=torch.float64)[:,None]
 initial=(1-t)*endpoints[0]+t*endpoints[1]
 # Warm up the kernels outside reported timings.
 ScaledDouglasRachford(initial,sym,1/N,1/M,beta=1e6,prox_scale=1,clip=True).run(2)
 for beta in [1.,1e2,1e4,1e5,3e5,1e6,3e6,1e8,1e10,1e12]:
  result=ScaledDouglasRachford(initial,sym,1/N,1/M,beta=beta,prox_scale=1,clip=True).run(3000,100)
  for entry in result.trace:entry['relative_gap']=(entry['best_action']-ref)/ref
  row=dict(case=case,M=M,N=N,beta=beta,b=1,threads=1,cpu=cpu,iterations=3000,seconds=result.seconds,D_ref=ref,best_action=result.best_action,best_iteration=result.best_iteration,trace=result.trace,relative_gap=(result.best_action-ref)/ref)
  rows.append(row)
  np.savez_compressed(OUT/f'beta_{case}_{beta:.0e}.npz',path=result.feasible_path.numpy())
  (OUT/'beta_sweep.json').write_text(json.dumps(rows,indent=2))
  print(case,beta,row['relative_gap'],result.seconds,flush=True)
print('COMPLETE',len(rows),flush=True)
