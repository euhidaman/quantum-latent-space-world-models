"""Dense diagnostic reference, never called from compact inference functions."""
import itertools,math
import numpy as np

def states(n):return np.array(list(itertools.product(range(6),repeat=n)))
def initial(p):return sum(.5*np.prod(np.stack([p[z,i,states(p.shape[1])[:,i]] for i in range(p.shape[1])]),axis=0) for z in range(2))
def step(q,u):
 n=len(u);v=q.reshape((6,)*n)
 for i,a in enumerate(u):v=sum(w*np.roll(v,int(a)+e,axis=i) for e,w in zip((-1,0,1),(.1,.8,.1)))
 return v.reshape(-1)
def likelihood(n,y,p):
 counts=np.stack([(states(n)==c).sum(1) for c in range(6)],1);v=np.ones(len(counts))
 for c in range(6):v*=np.array([math.comb(int(k),int(y[c])) if k>=y[c] else 0 for k in counts[:,c]])*p[c]**y[c]*(1-p[c])**np.maximum(counts[:,c]-y[c],0)
 return v
def condition(q,y,p,n):
 if y is None:return q.copy(),1.
 v=q*likelihood(n,y,p);z=v.sum();return (v/z if z>0 else None),float(z)
def readout(q,n,cell):return np.bincount((states(n)==cell).sum(1),weights=q,minlength=n+1)
def outcomes(n):return [y for y in itertools.product(range(n+1),repeat=6) if sum(y)<=n]
