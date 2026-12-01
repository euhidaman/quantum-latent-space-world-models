"""Independent contractions, subspace residuals and numeric comparisons."""
import numpy as np
from diagnostics import require
TOL=1e-10
MAX=0.
def dense(cs):
 e=np.ones((1,1,1))
 for c in cs:
  values=[]
  for x in range(6):
   tmp=np.tensordot(e,c[:,x],axes=(2,0));v=np.einsum('nakr,aks->nrs',tmp,c[:,x]);values.append(v)
  e=np.stack(values,1).reshape(-1,c.shape[-1],c.shape[-1])
 return e[:,0,0]

def close(a,b,spectral=False):
 global MAX
 a=np.asarray(a);b=np.asarray(b);assert a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all()
 scale=max(1.,float(np.max(abs(b))) if b.size else 0.);error=float(np.max(abs(a-b))) if a.size else 0.
 require(error<=TOL*scale,'J8 replay',error=error,scale=scale,tolerance=TOL);MAX=max(MAX,error/scale);return error

def contraction(cores):
    n=len(cores);args=[]
    for i,c in enumerate(cores):args.extend([c,[i,n+1+i,i+1]])
    args.append(list(range(n+1,2*n+1)));return np.einsum(*args,optimize=True).reshape(-1)

def spectra_check(cores,spectra,value,n,rank):
    carry=value.reshape(1,-1);errors=[]
    for j,g in enumerate(cores[:-1]):
        matrix=carry.reshape(g.shape[0]*6,-1);k=min(rank,*matrix.shape)
        assert g.shape==(matrix.shape[0]//6,6,k)
        u=g.reshape(-1,k);close(u.T@u,np.eye(k),True)
        eigen=np.linalg.eigvalsh(matrix@matrix.T)[::-1];eigen=np.maximum(eigen,0)[:min(matrix.shape)]
        close(spectra[j]**2,eigen,True);assert np.all(spectra[j]>=0) and np.all(np.diff(spectra[j])<=0)
        projected=u.T@matrix;residual=matrix-u@projected
        errors.append(close(np.array((residual**2).sum()),np.array((spectra[j][k:]**2).sum()),True))
        close(u.T@residual,np.zeros_like(projected),True);carry=projected
    close(cores[-1],carry.reshape(cores[-1].shape),True)
    return max(errors,default=0.)
