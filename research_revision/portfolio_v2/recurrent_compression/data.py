"""Load hash-bound approved J3 development data; exact schemas before consumption."""
import math,itertools
from pathlib import Path
import numpy as np
from runtime import M,target

def load():
 m,report=target(M['reference_target']);out=Path(m['output_directory'])
 assert report['case_count']==192 and report['independent_seed_blocks']==16
 result={}
 for n in [2,3,4]:
  d=6**n;o=math.comb(n+5,5)
  shapes=dict(q=(64,4,d),approximations=(64,4,5,d),omitted=(64,4,2),forecasts=(64,4,5,2,3,o),observations=(64,16,6),path=(64,17,n),process_uniform=(64,16,n),detection_uniform=(64,16,n),case=(64,2),outcomes=(o,6),states=(d,n))
  with np.load(out/f'n{n}.npz',allow_pickle=False) as f:
   assert set(f.files)==set(shapes) and len(f.files)==len(shapes);z={k:f[k] for k in f.files}
  ints={'case','observations','path','outcomes','states'}
  for k,v in z.items():assert v.shape==shapes[k] and v.dtype==np.dtype('int64' if k in ints else 'float64') and np.isfinite(v).all(),k
  assert z['case'].tolist()==[[s,c] for s in range(63001,63017) for c in range(4)]
  assert z['states'].tolist()==list(map(list,itertools.product(range(6),repeat=n)))
  counts=np.stack([(z['states']==i).sum(1) for i in range(6)],1);assert np.array_equal(z['outcomes'],np.unique(counts,axis=0))
  for k in ['q','approximations','forecasts']:assert z[k].min()>=-1e-10 and np.max(abs(z[k].sum(-1)-1))<=1e-10,k
  for k in ['process_uniform','detection_uniform']:assert z[k].min()>=0 and z[k].max()<1
  assert z['omitted'].min()>=-1e-10 and z['omitted'].max()<=1+1e-10
  assert z['path'].min()>=0 and z['path'].max()<6 and z['observations'].min()>=0 and z['observations'].sum(-1).max()<=n
  result[n]=z
 return result
