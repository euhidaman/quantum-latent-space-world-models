"""Independent saved-core verification; no producer inference imports or refitting."""
import itertools,json,math
from pathlib import Path
import numpy as np
from runtime import OUT,target,deadline,main,progress
P=np.array([.95,.95,.05,.05,.75,.25]);MAX=0.

CONTEXT={'stage':'startup'}
def check(a,b):
 global MAX
 a=np.asarray(a);b=np.asarray(b)
 valid=a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all()
 error=float(np.max(abs(a-b))) if valid else None
 if not valid or error>1e-10:
  progress('numerical_discrepancy',context=CONTEXT,shape_a=list(a.shape),shape_b=list(b.shape),maximum_error=error)
  raise AssertionError(('J5 independent discrepancy',CONTEXT,error))
 MAX=max(MAX,error)

def xs(n):return np.array(list(itertools.product(range(6),repeat=n)))
def prior(n,seed):
 p=np.random.default_rng(seed).uniform(.1,1,(2,n,6));p=p/p.sum(2)[:,:,None]
 q=np.zeros(6**n);grid=xs(n)
 for z in range(2):
  v=np.full(6**n,.5)
  for i in range(n):v*=p[z,i,grid[:,i]]
  q+=v
 return p,q

def advance(q,u):
 v=q.reshape((6,)*len(u))
 for i,a in enumerate(u):
  t=np.zeros((6,6))
  for x in range(6):
   for e,w in [(-1,.1),(0,.8),(1,.1)]:t[x,(x+a+e)%6]+=w
  v=np.moveaxis(np.tensordot(v,t,axes=(i,0)),-1,i)
 return v.reshape(-1)

def likelihood(n,y):
 grid=xs(n);c=np.stack([np.sum(grid==x,axis=1) for x in range(6)],axis=1)
 out=np.ones(len(grid))
 for i in range(6):
  table=np.array([math.comb(j,y[i])*P[i]**y[i]*(1-P[i])**(j-y[i]) if j>=y[i] else 0 for j in range(n+1)])
  out*=table[c[:,i]]
 return out

def block(e,c,purified):
 if not purified:return np.tensordot(e,c,axes=(0,0))
 # Distinct paired contractions; no explicit double-layer transfer.
 tmp=np.tensordot(e,c,axes=(1,0))
 return np.tensordot(c,tmp,axes=([0,1],[0,1]))

def query(cs,cell,flag):
 env={0:np.ones((1,1) if flag else (1,))}
 for c in cs:
  nxt={}
  for k,e in env.items():
   for x in range(6):
    out=block(e,c[:,x],flag);key=k+int(x==cell)
    nxt[key]=nxt.get(key,0)+out
  env=nxt
 return np.array([env[i].item() for i in range(len(cs)+1)])

def diag(cs,flag):
 out=[]
 for config in itertools.product(range(6),repeat=len(cs)):
  e=np.ones((1,1) if flag else (1,))
  for i,x in enumerate(config):e=block(e,cs[i][:,x],flag)
  out.append(e.item())
 return np.array(out)

def keys(n,total):
 # All count outcomes with sum<=n, recursive independent enumeration.
 if total==1:return [(i,) for i in range(n+1)]
 return [(i,)+tail for i in range(n+1) for tail in keys(n-i,total-1)]

