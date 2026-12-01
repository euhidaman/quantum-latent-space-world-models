"""Finite per-case arrays and inspectable numeric trace; no object pickle."""
import json,time
import numpy as np
class Trace:
 def __init__(self):self.arrays={};self.states={};self.total=0
 def array(self,a):
  a=np.asarray(a);assert a.dtype==np.float64 and np.isfinite(a).all() and a.nbytes<=64*1024**2
  self.total+=a.nbytes;assert self.total<=512*1024**2
  key=f'a{len(self.arrays)}';self.arrays[key]=a.copy();return key
 def state(self,kind,value):
  key=f's{len(self.states)}'
  arrays=[self.array(a) for a in value]
  self.states[key]=dict(kind=kind,arrays=arrays,bytes=sum(self.arrays[k].nbytes for k in arrays));return key
 def values(self,key):return [self.arrays[k] for k in self.states[key]['arrays']]
 def write(self,out,name,meta,storage):
  begin=time.perf_counter();document=json.dumps(dict(states=self.states,**meta),indent=2,allow_nan=False);storage(self.total+1024*len(self.arrays)+len(document.encode())+4096)
  with (out/(name+'.npz')).open('xb') as f:np.savez(f,**self.arrays)
  with (out/(name+'.json')).open('x') as f:f.write(document)
  return time.perf_counter()-begin

class Seen(dict):
 def __init__(self,*a):super().__init__(*a);self.used=set()
 def __getitem__(self,key):self.used.add(key);return super().__getitem__(key)

def compact(meta):
 return dict(n=meta['n'],seed=meta['seed'],condition=meta['condition'],arms={a:dict(failures=z['failures'],forecasts=[dict(origin=b['origin'],plan=b['plan'],queries=[dict(h=q['h'],tv=q['tv']) for q in b['queries']]) for b in z['forecasts']]) for a,z in meta['arms'].items()})

def read_trace(out,name):
 import zipfile
 # Check declared uncompressed allocation before load, plus archive container size.
 with zipfile.ZipFile(out/(name+'.npz')) as z:
  assert len(z.namelist())==len(set(z.namelist()))
  assert sum(i.file_size for i in z.infolist())<=512*1024**2+1024*len(z.namelist())
 assert (out/(name+'.json')).stat().st_size<=64*1024**2
 trace=Trace()
 with np.load(out/(name+'.npz'),allow_pickle=False) as z:trace.arrays=Seen({k:z[k] for k in z.files})
 meta=json.loads((out/(name+'.json')).read_text());trace.states=Seen(meta.pop('states'));trace.total=sum(a.nbytes for a in trace.arrays.values());assert trace.total<=512*1024**2
 return trace,meta
