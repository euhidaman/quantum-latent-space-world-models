"""Read only frozen approved J7/J3 evidence; no model or data downloads."""
import json,time,zipfile,math
from pathlib import Path
import numpy as np
from runtime import M,target,deadline

ORIGINS=(4,8,12,16)
IDENTITIES=[(n,s,c) for n in (2,3,4) for s in range(63001,63017) for c in range(4)]
def bindings():
 begin=time.perf_counter()
 for key in ['source_target','accepted_audit_target','reference_target']:target(M[key])
 return time.perf_counter()-begin

def reference():
 m=json.loads(Path(M['reference_target']['manifest']['path']).read_text());out=Path(m['output_directory']);result={}
 for n in (2,3,4):
  with np.load(out/f'n{n}.npz',allow_pickle=False) as z:result[n]={k:z[k] for k in ['q','case','forecasts']}
  d=result[n];assert d['case'].dtype==np.int64 and d['case'].shape==(64,2) and d['case'].tolist()==[[s,c] for s in range(63001,63017) for c in range(4)]
  for k,shape in [('q',(64,4,6**n)),('forecasts',(64,4,5,2,3,math.comb(n+5,5)))]:
   a=d[k];assert a.dtype==np.float64 and a.shape==shape and np.isfinite(a).all() and a.min()>=0 and np.max(abs(a.sum(-1)-1))<=1e-10
 return result

def selected(n,seed,ci):
 deadline();m=json.loads(Path(M['source_target']['manifest']['path']).read_text());out=Path(m['output_directory']);name=f'n{n}_s{seed}_c{ci}'
 p=out/(name+'.json');assert p.stat().st_size<=64*1024**2;meta=json.loads(p.read_text());assert (meta['n'],meta['seed'],meta['condition'])==(n,seed,ci)
 history=meta['arms']['purified2']['history'];assert len(history)==16 and not meta['arms']['purified2']['failures'];choices=[];keys=set()
 for t in ORIGINS:
  h=history[t-1];assert h['t']==t and h['post']==h['operations'][-1]['post'];op=h['operations'][-1]
  assert op['context']==dict(phase='history',t=t) and op['kind']=='tensor'
  expected='action' if meta['gap'] and 5<=t<=8 else 'sensor';assert op['operation']==expected
  states={phase:meta['states'][op[phase]] for phase in ['pre','post']}
  for st in states.values():assert st['kind']=='tensor' and len(st['arrays'])==n;keys.update(st['arrays'])
  choices.append((t,op,states))
 with zipfile.ZipFile(out/(name+'.npz')) as z:
  info={i.filename:i for i in z.infolist()};assert len(info)==len(z.infolist());assert all(info[k+'.npy'].file_size<=64*1024**2+1024 for k in keys)
 with np.load(out/(name+'.npz'),allow_pickle=False) as z:arrays={k:z[k] for k in keys}
 for a in arrays.values():assert a.dtype==np.float64 and np.isfinite(a).all() and a.nbytes<=64*1024**2
 result=[]
 for t,op,states in choices:
  values={k:[arrays[a] for a in st['arrays']] for k,st in states.items()}
  for k,cs in values.items():
   validate_cores(cs,n);assert sum(c.nbytes for c in cs)==states[k]['bytes']
   assert [list(c.shape) for c in cs]==[d['pre_shape' if k=='pre' else 'post_shape'] for d in op['auxiliary_before' if k=='pre' else 'auxiliary_after']]
  result.append(dict(origin=t,operation=op['operation'],pre_id=op['pre'],post_id=op['post'],pre=values['pre'],post=values['post']))
 return result

def write_case(out,name,arrays,metadata,storage):
 assert all(a.dtype==np.float64 and np.isfinite(a).all() and a.nbytes<=64*1024**2 for a in arrays.values())
 doc=json.dumps(metadata,allow_nan=False);storage(sum(a.nbytes for a in arrays.values())+len(arrays)*1024+len(doc.encode())+4096)
 with (out/(name+'.npz')).open('xb') as f:np.savez(f,**arrays)
 with (out/(name+'.json')).open('x') as f:f.write(doc)
 return sum((out/(name+s)).stat().st_size for s in ['.npz','.json'])

def load_case(out,name):
 assert (out/(name+'.json')).stat().st_size<=4*1024**2
 with zipfile.ZipFile(out/(name+'.npz')) as z:
  assert len(z.namelist())==len(set(z.namelist())) and all(i.file_size<=64*1024**2+1024 for i in z.infolist()) and sum(i.file_size for i in z.infolist())<=128*1024**2
 with np.load(out/(name+'.npz'),allow_pickle=False) as z:arrays={k:z[k] for k in z.files}
 return arrays,json.loads((out/(name+'.json')).read_text())

def validate_cores(cs,n):
 assert len(cs)==n and cs[0].shape[0]==cs[-1].shape[-1]==1
 for i,c in enumerate(cs):
  assert c.ndim==4 and c.shape[1]==6 and min(c.shape)>0 and c.dtype==np.float64 and np.isfinite(c).all() and c.nbytes<=64*1024**2
  if i:assert cs[i-1].shape[-1]==c.shape[0]

def validate_output(z,n):
 expected={};S=6**n;O=math.comb(n+5,5)
 for oi in range(4):
  for k,shape in {'probabilities':(4,S),'truth':(S,),'forecasts':(4,2,3,O),'true_forecast':(2,3,O),'raw_diagnostics':(2,5),'local_future_tv':(4,2,3),'total_future_tv':(4,2,3),'local_state_tv':(4,),'local_h2':(4,),'total_state_tv':(4,)}.items():expected[f'o{oi}_{k}']=shape
  for name in ['root4','direct4']:
   left=1;reverse=[]
   for j in range(n-1):
    rows=left*6;cols=6**(n-j-1);k=min(4,rows,cols);reverse.append((left,6,k));expected[f'o{oi}_{name}_spectrum{j}']=(min(rows,cols),);left=k
   reverse.append((left,6,1))
   for j,shape in enumerate(reverse[::-1]):expected[f'o{oi}_{name}_core{j}']=(shape[2],6,shape[0])
 assert set(z)==set(expected)
 for k,shape in expected.items():
  a=z[k];assert a.dtype==np.float64 and a.shape==shape and np.isfinite(a).all() and a.nbytes<=64*1024**2,k
 for oi in range(4):
  for key in ['probabilities','truth','forecasts','true_forecast']:
   a=z[f'o{oi}_{key}'];assert a.min()>=0 and np.max(abs(a.sum(-1)-1))<=1e-10
