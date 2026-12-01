"""Positive classical mixture with fixed exact byte coalescing and mass pruning."""
import itertools,math,time
import numpy as np
from tensor import SupportFailure,payload

def capacity(n,r):return payload(n,r)//(1+6*n)
def initial(n):
 f=np.zeros((1,n,6))
 for i in range(n):f[0,i,6*i//n]=1.
 return np.ones(1),f

def dense(state):
 w,f=state;n=f.shape[1];out=np.zeros((6,)*n)
 for mass,sites in zip(w,f):
  term=np.array(mass)
  for s in sites:term=np.multiply.outer(term,s)
  out+=term
 return out.reshape(-1)

def query(state,g):
 w,f=state;env={(0,)*6:w.copy()}
 for i in range(f.shape[1]):
  new={}
  for old,v in env.items():
   for x in range(6):
    key=list(old);key[x]+=1;key=tuple(key);term=v*f[:,i,x]
    if key in new:new[key]+=term
    else:new[key]=term
  env=new
 return np.array([env[tuple(row)].sum() for row in g['outcomes']])

def assignments(n,y):
 if sum(y)>n:return []
 # At most (n+1)^n small tuples, no model-driven candidate omission.
 cats=[-1]+[i for i,k in enumerate(y) if k]
 return [v for v in itertools.product(cats,repeat=n) if all(v.count(x)==int(y[x]) for x in range(6))]

def advance(state,operation,arg,p,r,trace):
 begin=time.perf_counter();w,f=state;n=f.shape[1];evidence=None;omitted=0.;before=len(w);merged=len(w)
 if operation=='action':
  v=np.zeros_like(f)
  for i,a in enumerate(arg):
   for e,mass in [(-1,.1),(0,.8),(1,.1)]:v[:,i]+=np.roll(f[:,i],int(a)+e,axis=1)*mass
  ww=w.copy();ff=v
 elif operation=='sensor':
  paths=assignments(n,arg);assert len(w)*len(paths)*(1+6*n)*8<=64*1024**2
  store={};before=0
  # Vectorize independent components, retaining deterministic branch/site order.
  weights=np.broadcast_to(w[:,None],(len(w),len(paths))).copy();branches=np.zeros((len(w),len(paths),n,6))
  for j,path in enumerate(paths):
   for i,x in enumerate(path):
    if x<0:
     sites=f[:,i]*(1-p);mass=sites.sum(1);positive=mass>0
     branches[positive,j,i]=sites[positive]/mass[positive,None]
    else:mass=f[:,i,x]*p[x];branches[:,j,i,x]=1.
    weights[:,j]*=mass
  for weight,component in zip(weights.reshape(-1),branches.reshape(-1,n,6)):
   if weight<=0:continue
   before+=1;key=component.tobytes()
   if key in store:store[key][0]+=float(weight)
   else:store[key]=[float(weight),component]
  merged=len(store);evidence=sum(v[0] for v in store.values())
  if not np.isfinite(evidence) or evidence<=0:raise SupportFailure('zero/nonfinite approximate evidence')
  order=sorted(store,key=lambda k:(-store[k][0],k));selected=order[:capacity(n,r)];kept=sum(store[k][0] for k in selected);omitted=1-kept/evidence
  ww=np.array([store[k][0]/kept for k in selected]);ff=np.stack([store[k][1] for k in selected])
 else:raise ValueError(operation)
 assert np.isfinite(ww).all() and np.isfinite(ff).all() and ww.min()>=0 and ff.min()>=0
 assert abs(ww.sum()-1)<=1e-10 and np.max(abs(ff.sum(-1)-1))<=1e-10
 post=(ww,ff);post_id=trace.state('mixture',post)
 return post,post_id,dict(kind='mixture',operation=operation,arg=list(map(int,arg)),evidence=evidence,omitted_mass=omitted,positive_branches=before,coalesced_components=merged,retained_components=len(ww),post=post_id,seconds=time.perf_counter()-begin)
