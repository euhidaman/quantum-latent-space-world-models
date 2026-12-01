"""Independent probability, selected-subspace and classical-branch audit primitives.
No producer inference, reduction, rounding or mixture imports.
"""
import itertools,math,time
import numpy as np
from diagnostics import context,require
TOL=1e-10
MAX=0.
def close(a,b):
 global MAX
 a=np.asarray(a);b=np.asarray(b);require(a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all(),'shape/finite',a_shape=list(a.shape),b_shape=list(b.shape),a_finite=bool(np.isfinite(a).all()),b_finite=bool(np.isfinite(b).all()))
 err=float(np.max(abs(a-b))) if a.size else 0.;scale=max(1.,float(np.max(abs(b))) if b.size else 0.)
 require(err<=TOL*scale,'independent discrepancy',error=err,scale=scale,tolerance=TOL);MAX=max(MAX,err/scale)

def dense(cs):
 e=np.ones((1,1,1))
 for c in cs:
  values=[]
  for x in range(6):
   tmp=np.tensordot(e,c[:,x],axes=(2,0));v=np.einsum('nakr,aks->nrs',tmp,c[:,x]);values.append(v)
  e=np.stack(values,1).reshape(-1,c.shape[-1],c.shape[-1])
 return e[:,0,0]

def mixture_dense(state):
 w,f=state;n=f.shape[1];grid=np.array(list(itertools.product(range(6),repeat=n)));q=np.zeros(len(grid))
 for mass,sites in zip(w,f):
  v=np.full(len(grid),mass)
  for i in range(n):v*=sites[i,grid[:,i]]
  q+=v
 return q

def transition(q,u):
 a=q.reshape((6,)*len(u))
 for i,v in enumerate(u):a=sum(w*np.roll(a,int(v)+noise,axis=i) for noise,w in [(-1,.1),(0,.8),(1,.1)])
 return a.reshape(-1)

def like(n,y,p):
 grid=np.array(list(itertools.product(range(6),repeat=n)));out=np.ones(len(grid))
 for x in range(6):
  count=(grid==x).sum(1);table=np.array([math.comb(k,int(y[x]))*p[x]**y[x]*(1-p[x])**(k-y[x]) if k>=y[x] else 0 for k in range(n+1)])
  out*=table[count]
 return out

def tensor_update(cs,operation,arg,p):
 if operation=='action':
  out=[]
  for i,c in enumerate(cs):
   l,_,k,r=c.shape;v=np.zeros((l,6,3*k,r))
   for x in range(6):
    for j,(e,w) in enumerate([(-1,.1),(0,.8),(1,.1)]):v[:,(x+int(arg[i])+e)%6,j::3]=c[:,x]*math.sqrt(w)
   out.append(v)
  return out,None
 assert operation=='sensor';y=tuple(arg);n=len(cs)
 if sum(y)>n:return None,0.
 allv=list(itertools.product(*(range(t+1) for t in y)));states=[[v for v in allv if max(0,sum(y)-(n-i))<=sum(v)<=min(i,sum(y))] for i in range(n+1)];out=[]
 for i,c in enumerate(cs):
  left,right=states[i:i+2];l,_,k,r=c.shape;v=np.zeros((l*len(left),6,2*k,r*len(right)))
  for il,a in enumerate(left):
   for ir,b in enumerate(right):
    delta=tuple(b[j]-a[j] for j in range(6))
    for x in range(6):
     for d in [0,1]:
      if delta!=tuple(d if j==x else 0 for j in range(6)):continue
      for li in range(l):
       for ri in range(r):v[li*len(left)+il,x,d::2,ri*len(right)+ir]=c[li,x,:,ri]*math.sqrt(p[x] if d else 1-p[x])
  out.append(v)
 mass=float(dense(out).sum())
 if mass<=0:return None,mass
 out[0]/=math.sqrt(mass);return out,mass

def aux_check(before,after,diagnostics):
 assert len(before)==len(after)==len(diagnostics)
 for site,(c,v,record) in enumerate(zip(before,after,diagnostics)):
  context(component='auxiliary_Gram',site=site)
  l,x,k,r=c.shape;kp=min(k,l*r);assert x==6 and v.shape==(l,6,kp,r)
  assert set(record)=={'pre_shape','post_shape','skipped','gram_error','reduction_seconds','explicit_bytes'}
  assert record['pre_shape']==list(c.shape) and record['post_shape']==list(v.shape) and record['skipped']==(k<=l*r)
  assert np.isfinite(record['reduction_seconds']) and record['reduction_seconds']>=0
  if k<=l*r:assert np.array_equal(c,v)
  err=0.
  for j in range(6):
   a=np.tensordot(c[:,j],c[:,j],axes=(1,1));b=np.tensordot(v[:,j],v[:,j],axes=(1,1));error=float(np.max(abs(a-b)));require(error<=1e-10,'auxiliary Gram',error=error,tolerance=1e-10);close(a,b);err=max(err,error)
  close(record['gram_error'],err)
  expected=dict(svd_input_bytes=8*k*l*r if k>l*r else 0,svd_u_bytes=8*k*kp if k>l*r else 0,svd_s_bytes=8*kp if k>l*r else 0,svd_vh_bytes=8*kp*l*r if k>l*r else 0,svd_scaled_factor_bytes=8*kp*l*r if k>l*r else 0,gram_matrix_bytes=8*(l*r)**2,pre_core_bytes=c.nbytes,post_core_bytes=v.nbytes)
  expected['working_bound_bytes']=sum(expected.values())+3*expected['gram_matrix_bytes']+8*(k+kp)*l*r+expected['svd_u_bytes']+expected['svd_s_bytes']+expected['svd_vh_bytes']
  assert record['explicit_bytes']==expected

def verify_round(before,after,record,arrays,rank):
 a=[c.copy() for c in before];close(dense(a).sum(),1.);close(record['input_norm'],1.)
 assert len(record['qr'])==len(a)-1 and len(record['svd'])==len(a)-1
 for i,qr in enumerate(record['qr']):
  context(component="QR",site=i)
  assert qr['site']==i and qr['shape']==list(a[i].shape);q=arrays[qr['q']];r=arrays[qr['r']];l,x,k,b=a[i].shape;m=a[i].reshape(l*x*k,b)
  close(q.T@q,np.eye(q.shape[1]));close(q@r,m);close(qr['orthogonality_error'],np.max(abs(q.T@q-np.eye(q.shape[1]))));close(qr['reconstruction_error'],np.max(abs(q@r-m))/max(1.,float(np.max(abs(m)))));a[i]=q.reshape(l,x,k,q.shape[1]);a[i+1]=np.einsum('ab,bxkr->axkr',r,a[i+1])
 tails=[]
 for i,sv in zip(range(len(a)-1,0,-1),record['svd']):
  context(component='SVD',site=i)
  assert sv['site']==i and sv['shape']==list(a[i].shape);l,x,k,b=a[i].shape;m=a[i].reshape(l,x*k*b);u=arrays[sv['u']];s=arrays[sv['s']];v=arrays[sv['vh']];keep=min(rank,len(s));assert sv['keep']==keep
  assert np.isfinite(sv['reconstruction_error']) and 0<=sv['reconstruction_error']<=1e-10
  close(np.linalg.svd(m,compute_uv=False),s);close(u.T@u,np.eye(keep));close(v@v.T,np.eye(keep));close(m@v.T,u*s[:keep]);close(u.T@m,s[:keep,None]*v)
  tail=float(np.sqrt(np.sum(s[keep:]**2)));close(sv['tail'],tail);close(np.linalg.norm(m-(u*s[:keep])@v),tail)
  assert sv['tie']==bool(keep<len(s) and s[keep-1]-s[keep]<=1e-12*max(1.,float(s[0])))
  tails.append(tail);a[i]=v.reshape(keep,x,k,b);a[i-1]=np.einsum('lxka,ab->lxkb',a[i-1],u*s[:keep])
 mass=float(dense(a).sum());close(record['retained_norm'],mass);assert mass>0;a[0]/=math.sqrt(mass)
 for c,v in zip(a,after):close(c,v)
 bound=min(1.,2*sum(tails));close(record['bound'],bound);tv=float(.5*abs(dense(before)-dense(after)).sum());assert tv<=bound+1e-10
 return tv

def mixture_update(state,operation,arg,p,capacity):
 w,f=state;n=f.shape[1]
 if operation=='action':
  out=np.zeros_like(f)
  for i,v in enumerate(arg):
   for x in range(6):
    for e,mass in [(-1,.1),(0,.8),(1,.1)]:out[:,i,(x+int(v)+e)%6]+=mass*f[:,i,x]
  return (w.copy(),out),dict(evidence=None,omitted_mass=0.,positive_branches=len(w),coalesced_components=len(w),retained_components=len(w))
 # Independently enumerate detector bitsets and assignments of detected sites to cells.
 y=tuple(arg);d=sum(y);paths=[]
 if d<=n:
  cells=tuple(x for x in range(6) for _ in range(y[x]))
  for detected in itertools.combinations(range(n),d):
   for permutation in sorted(set(itertools.permutations(cells))):
    path=[-1]*n
    for i,x in zip(detected,permutation):path[i]=x
    paths.append(tuple(path))
 paths.sort();store={};before=0
 for mass,sites in zip(w,f):
  for path in paths:
   weight=float(mass);component=np.zeros((n,6))
   for i,x in enumerate(path):
    if x==-1:
     values=sites[i]*(1-p);weight_i=values.sum()
     if weight_i>0:component[i]=values/weight_i
    else:weight_i=sites[i,x]*p[x];component[i,x]=1.
    weight*=weight_i
   if weight>0:
    before+=1;key=component.tobytes()
    if key in store:store[key][0]+=weight
    else:store[key]=[weight,component]
 evidence=sum(v[0] for v in store.values())
 if evidence<=0:return None,dict(evidence=evidence)
 order=sorted(store,key=lambda k:(-store[k][0],k));selected=order[:capacity];kept=sum(store[k][0] for k in selected)
 out=(np.array([store[k][0]/kept for k in selected]),np.stack([store[k][1] for k in selected]))
 return out,dict(evidence=evidence,omitted_mass=1-kept/evidence,positive_branches=before,coalesced_components=len(store),retained_components=len(selected))

def audit_operation(trace,op,p,rank):
 values=trace.values;inp=values(op['input']);out=values(op['post']);n=len(inp) if op['kind']=='tensor' else inp[1].shape[1]
 if op['kind']=='tensor':
  pre,mass=tensor_update(inp,op['operation'],op['arg'],p);assert pre is not None
  for c,v in zip(pre,values(op['pre'])):close(c,v)
  if mass is not None:close(op['evidence'],mass)
  else:assert op['evidence'] is None
  aux_check(values(op['pre']),values(op['reduced']),op['auxiliary_before']);verify_round(values(op['reduced']),values(op['rounded']),op['rounding'],trace.arrays,rank);aux_check(values(op['rounded']),out,op['auxiliary_after'])
  assert sum(c.size for c in out)<=12*rank**2+6*(n-2)*rank**4
  q=dense(out)
 else:
  capacity=(12*rank**2+6*(n-2)*rank**4)//(1+6*n);expected,meta=mixture_update(inp,op['operation'],op['arg'],p,capacity);assert expected is not None
  # Fixed deterministic branch order, not an alternate optimizer's subspace.
  for c,v in zip(expected,out):close(c,v)
  for key,v in meta.items():
   if v is None:assert op[key] is None
   elif key in ['evidence','omitted_mass']:close(op[key],v)
   else:assert op[key]==v
  q=mixture_dense(out);qpre=mixture_dense(inp);qfull=transition(qpre,op['arg']) if op['operation']=='action' else qpre*like(n,op['arg'],p)
  qfull/=qfull.sum();assert .5*abs(qfull-q).sum()<=op['omitted_mass']+1e-10
 assert np.isfinite(q).all() and q.min()>=-1e-10;close(q.sum(),1.)
 assert np.isfinite(op['seconds']) and op['seconds']>=0
 return q
