"""Producer constructive compression; right-to-left fixed sweep."""
import numpy as np
def decompose(value,n,rank):
    carry=value.reshape(1,-1);cores=[];spectra=[];left=1
    for site in range(n-1):
        matrix=carry.reshape(left*6,-1);u,s,vh=np.linalg.svd(matrix,full_matrices=False)
        k=min(rank,len(s));cores.append(u[:,:k].reshape(left,6,k));spectra.append(s)
        carry=s[:k,None]*vh[:k];left=k
    cores.append(carry.reshape(left,6,1));return cores,spectra

def contract(cores):
    a=cores[0][0]
    for g in cores[1:]:a=np.tensordot(a,g,axes=([-1],[0]))
    return a[...,0].reshape(-1)

def decode(cores,root):
    raw=contract(cores);assert np.isfinite(raw).all()
    if root:v=raw*raw
    else:v=np.maximum(raw,0)
    mass=v.sum();assert mass>0 and np.isfinite(mass);p=v/mass
    return p,np.array([raw.sum(),np.linalg.norm(raw),-np.minimum(raw,0).sum(),mass,abs(p-(raw*raw if root else raw)).sum()])
def dense(a):
 # Diagnostic only, not used in state updates or compact forecast readout.
 e=np.ones((1,1,1))
 for c in a:
  l,_,k,r=c.shape;assert e.shape[1:]==(l,l)
  assert e.shape[0]*6*r*r*8<=64*1024**2
  v=np.einsum('nab,axkr,bxks->nxrs',e,c,c,optimize=True)
  e=v.reshape(-1,r,r)
 return e[:,0,0]

def compress(q,n,root):
 value=np.sqrt(q) if root else q
 reversed_value=value.reshape((6,)*n).transpose(tuple(range(n-1,-1,-1))).reshape(-1)
 reverse_cores,spectra=decompose(reversed_value,n,4)
 cores=[c.transpose(2,1,0).copy() for c in reverse_cores[::-1]]
 p,diag=decode(cores,root)
 assert sum(c.size for c in cores)<=48+96*(n-2)
 return p,cores,spectra,diag
