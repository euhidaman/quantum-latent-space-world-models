"""Exact per-label Gram refactorization, no singular-value threshold."""
import time
import numpy as np

def reduce(cores):
 out=[];records=[]
 for c in cores:
  l,x,k,r=c.shape;assert x==6 and c.dtype==np.float64
  kp=min(k,l*r)
  explicit={'svd_input_bytes':8*k*l*r if k>l*r else 0,
            'svd_u_bytes':8*k*kp if k>l*r else 0,
            'svd_s_bytes':8*kp if k>l*r else 0,
            'svd_vh_bytes':8*kp*l*r if k>l*r else 0,
            'svd_scaled_factor_bytes':8*kp*l*r if k>l*r else 0,
            'gram_matrix_bytes':8*(l*r)**2,
            'pre_core_bytes':c.nbytes,'post_core_bytes':8*l*6*kp*r}
  assert max(explicit.values())<=64*1024**2
  # Conservative explicit storage bound; opaque LAPACK workspace excluded, process RSS recorded separately.
  explicit['working_bound_bytes']=sum(explicit.values())+3*explicit['gram_matrix_bytes']+8*(k+kp)*l*r+explicit['svd_u_bytes']+explicit['svd_s_bytes']+explicit['svd_vh_bytes']
  assert explicit['working_bound_bytes']<=64*1024**2
  begin=time.perf_counter()
  if k<=l*r:v=c.copy()
  else:
   v=np.empty((l,6,l*r,r))
   for j in range(6):
    m=c[:,j].transpose(1,0,2).reshape(k,l*r)
    assert m.nbytes<=64*1024**2
    u,s,h=np.linalg.svd(m,full_matrices=False)
    assert (m.nbytes,u.nbytes,s.nbytes,h.nbytes)==tuple(explicit[t] for t in ['svd_input_bytes','svd_u_bytes','svd_s_bytes','svd_vh_bytes'])
    v[:,j]=(s[:,None]*h).reshape(l*r,l,r).transpose(1,0,2)
  elapsed=time.perf_counter()-begin
  assert v.nbytes<=c.nbytes and np.isfinite(v).all()
  err=0.
  for j in range(6):
   m=c[:,j].transpose(1,0,2).reshape(k,l*r)
   n=v[:,j].transpose(1,0,2).reshape(v.shape[2],l*r)
   assert (l*r)**2*8<=64*1024**2
   err=max(err,float(np.max(abs(m.T@m-n.T@n))))
  records.append(dict(pre_shape=list(c.shape),post_shape=list(v.shape),skipped=k<=l*r,gram_error=err,reduction_seconds=elapsed,explicit_bytes=explicit))
  out.append(v)
 return out,records
