"""J7 locally purified causal state and fixed canonical bond rounding."""
import math,time
import numpy as np
from diagnostics import context,require
import tensor_inference as inf
from exact_reduction import reduce as auxreduce
TOL=1e-10
class SupportFailure(Exception):pass

def payload(n,r):return 12*r*r+6*(n-2)*r**4

def initial(n):
 a=[]
 for i in range(n):
  c=np.zeros((1,6,1,1));c[0,6*i//n,0,0]=1.;a.append(c)
 return a

def copy(a):return [c.copy() for c in a]
def dense(a):
 # Diagnostic only, not used in state updates or compact forecast readout.
 e=np.ones((1,1,1))
 for c in a:
  l,_,k,r=c.shape;assert e.shape[1:]==(l,l)
  assert e.shape[0]*6*r*r*8<=64*1024**2
  v=np.einsum('nab,axkr,bxks->nxrs',e,c,c,optimize=True)
  e=v.reshape(-1,r,r)
 return e[:,0,0]

def query(a,g):
 # Joint occupancy DP, no dense physical probability table in inference.
 env={(0,)*6:np.ones((1,1))}
 for c in a:
  old=sorted(env);es=np.stack([env[t] for t in old]);r=c.shape[-1]
  assert len(old)*6*r*r*8<=64*1024**2
  vals=np.einsum('nab,axkr,bxks->nxrs',es,c,c,optimize=True);new={}
  for j,t in enumerate(old):
   for x in range(6):
    v=list(t);v[x]+=1;v=tuple(v)
    if v in new:new[v]+=vals[j,x]
    else:new[v]=vals[j,x].copy()
  env=new
 return np.array([env[tuple(row)].item() for row in g['outcomes']])

def rounding(a,r,trace):
 a=copy(a);inputnorm=inf.norm(a,True);assert abs(inputnorm-1)<=TOL
 qr=[];svd=[];tails=[]
 for i in range(len(a)-1):
  context(component="producer_QR",site=i)
  l,x,k,b=a[i].shape;m=a[i].reshape(l*x*k,b);assert max(m.size,min(m.shape)**2)*8<=64*1024**2;q,v=np.linalg.qr(m,mode='reduced')
  qr_orth=float(np.max(abs(q.T@q-np.eye(q.shape[1]))));qr_res=float(np.max(abs(q@v-m)))/max(1.,float(np.max(abs(m))));require(max(qr_orth,qr_res)<=TOL,"QR residual",orthogonality=qr_orth,reconstruction=qr_res,tolerance=TOL)
  qr.append(dict(site=i,q=trace.array(q),r=trace.array(v),shape=list(a[i].shape),orthogonality_error=qr_orth,reconstruction_error=qr_res))
  a[i]=q.reshape(l,x,k,q.shape[1]);a[i+1]=np.tensordot(v,a[i+1],axes=(1,0))
 for i in range(len(a)-1,0,-1):
  context(component="producer_SVD",site=i)
  l,x,k,b=a[i].shape;m=a[i].reshape(l,x*k*b);assert max(m.size,min(m.shape)**2)*8<=64*1024**2;u,s,v=np.linalg.svd(m,full_matrices=False);keep=min(r,len(s));tail=float(np.linalg.norm(s[keep:]));tails.append(tail)
  svd_res=float(np.max(abs((u*s)@v-m)))/max(1.,float(np.max(abs(m))));require(svd_res<=TOL,"SVD reconstruction",error=svd_res,tolerance=TOL)
  svd.append(dict(site=i,u=trace.array(u[:,:keep]),s=trace.array(s),vh=trace.array(v[:keep]),shape=list(a[i].shape),keep=keep,tail=tail,reconstruction_error=svd_res,tie=bool(keep<len(s) and s[keep-1]-s[keep]<=1e-12*max(1.,float(s[0])))))
  a[i]=v[:keep].reshape(keep,x,k,b);a[i-1]=np.tensordot(a[i-1],u[:,:keep]*s[:keep],axes=(-1,0))
 retained=inf.norm(a,True)
 if not np.isfinite(retained) or retained<=0:raise SupportFailure('zero/nonfinite retained factor norm')
 a[0]/=math.sqrt(retained)
 return a,dict(qr=qr,svd=svd,input_norm=inputnorm,retained_norm=retained,bound=min(1.,2*sum(tails)))

def advance(a,operation,arg,p,r,trace):
 begin=time.perf_counter();evidence=None
 if operation=='action':pre=inf.predict(a,arg,True)
 elif operation=='sensor':
  pre,evidence,_=inf.condition(a,arg,p,True)
  if pre is None or not np.isfinite(evidence) or evidence<=0:raise SupportFailure('zero/nonfinite approximate evidence')
 else:raise ValueError(operation)
 assert abs(inf.norm(pre,True)-1)<=TOL
 pre_id=trace.state('tensor',pre);red,aux1=auxreduce(pre);assert max(d['gram_error'] for d in aux1)<=TOL;red_id=trace.state('tensor',red)
 rounded,roundlog=rounding(red,r,trace);round_id=trace.state('tensor',rounded);post,aux2=auxreduce(rounded);assert max(d['gram_error'] for d in aux2)<=TOL
 assert max(max(c.shape[0],c.shape[-1]) for c in post)<=r
 assert sum(c.size for c in post)<=payload(len(a),r)
 post_id=trace.state('tensor',post);elapsed=time.perf_counter()-begin
 return post,post_id,dict(kind='tensor',operation=operation,arg=list(map(int,arg)),evidence=evidence,pre=pre_id,reduced=red_id,rounded=round_id,post=post_id,auxiliary_before=aux1,auxiliary_after=aux2,rounding=roundlog,seconds=elapsed)
