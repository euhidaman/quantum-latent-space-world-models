"""Compact exact classical and locally purified count-sensor inference only."""
import itertools, math
import numpy as np
PEAK=0

def track(x):
 global PEAK
 assert x.nbytes<=64*1024**2 and np.isfinite(x).all()
 PEAK=max(PEAK,x.nbytes);return x

def zeros(shape,core=False):
 size=math.prod(shape)*8
 assert size<=64*1024**2
 if core:assert math.prod(shape)<=2000000,(shape,'core size bound')
 return track(np.zeros(shape))

def validate(a,purified):
 assert sum(x.nbytes for x in a)<64*1024**2
 assert a[0].shape[0]==a[-1].shape[-1]==1
 for i,x in enumerate(a):
  assert x.ndim==(4 if purified else 3) and x.shape[1]==6
  if i:assert x.shape[0]==a[i-1].shape[-1]
  track(x)
  if not purified:assert x.min()>=0
 return a

def initial(n,seed):
 rng=np.random.default_rng(seed);p=rng.uniform(.1,1,(2,n,6));p/=p.sum(-1,keepdims=True)
 aa=[];gg=[]
 for i in range(n):
  l=1 if i==0 else 2;r=1 if i==n-1 else 2;k=2 if i==0 else 1
  a=zeros((l,6,k,r),True);g=zeros((l,6,r),True)
  for z in range(2):
   li=0 if i==0 else z;ri=0 if i==n-1 else z
   a[li,:,z if i==0 else 0,ri]=np.sqrt(p[z,i]*(.5 if i==0 else 1))
   g[li,:,ri]=p[z,i]*(.5 if i==0 else 1)
  aa.append(a);gg.append(g)
 return p,validate(aa,True),validate(gg,False)

def action(n,t):return np.array([-1,0,1,0],dtype=int)[(np.arange(n)+t)%4]

def predict(a,u,purified):
 out=[]
 for i,c in enumerate(a):
  if purified:
   l,_,k,r=c.shape;v=zeros((l,6,3*k,r),True)
   for j,(e,w) in enumerate(zip((-1,0,1),(.1,.8,.1))):v[:,:,j::3,:]=np.roll(c,int(u[i])+e,axis=1)*np.sqrt(w)
  else:
   v=zeros(c.shape,True)
   for e,w in zip((-1,0,1),(.1,.8,.1)):v+=np.roll(c,int(u[i])+e,axis=1)*w
  out.append(v)
 return validate(out,purified)

def count_states(n,y):
 y=tuple(map(int,y));assert len(y)==6 and min(y)>=0
 if sum(y)>n:return None
 allv=list(itertools.product(*(range(v+1) for v in y)))
 return [[v for v in allv if max(0,sum(y)-(n-i))<=sum(v)<=min(i,sum(y))] for i in range(n+1)]

def env_step(e,c,purified):
 # Fixed physical value c[L,K,R] or c[L,R]; no explicit R^4 transfer.
 if not purified:return track(e@c)
 t=track(np.einsum('ab,akr->bkr',e,c,optimize=True))
 return track(np.einsum('bkr,bks->rs',t,c,optimize=True))

def norm(a,purified):
 e=np.ones((1,1) if purified else (1,))
 for c in a:
  v=zeros((c.shape[-1],c.shape[-1]) if purified else (c.shape[-1],))
  for x in range(6):v+=env_step(e,c[:,x],purified)
  e=v
 return float(e.reshape(-1)[0])

def condition(a,y,p,purified):
 if y is None:return [c.copy() for c in a],1.,[1]*(len(a)+1)
 states=count_states(len(a),y)
 if states is None:return None,0.,[]
 out=[]
 for i,c in enumerate(a):
  left,right=states[i:i+2];index={v:j for j,v in enumerate(right)}
  l=c.shape[0];r=c.shape[-1];k=c.shape[2] if purified else None
  shape=(l*len(left),6,2*k,r*len(right)) if purified else (l*len(left),6,r*len(right))
  v=zeros(shape,True);view=v.reshape((l,len(left),6,2*k,r,len(right)) if purified else (l,len(left),6,r,len(right)))
  for j,old in enumerate(left):
   for x in range(6):
    for d in (0,1):
     new=list(old);new[x]+=d;key=tuple(new)
     if key not in index:continue
     j2=index[key];w=p[x] if d else 1-p[x]
     if purified:view[:,j,x,d::2,:,j2]=c[:,x]*np.sqrt(w)
     else:view[:,j,x,:,j2]+=c[:,x]*w
  out.append(v)
 validate(out,purified);z=norm(out,purified)
 if z<=0:return None,0.,list(map(len,states))
 out[0]/=np.sqrt(z) if purified else z
 return out,z,list(map(len,states))

def readout(a,cell,purified):
 message=[np.ones((1,1) if purified else (1,))]
 for c in a:
  new=[zeros((c.shape[-1],c.shape[-1]) if purified else (c.shape[-1],)) for _ in range(len(message)+1)]
  for j,e in enumerate(message):
   for x in range(6):new[j+int(x==cell)]+=env_step(e,c[:,x],purified)
  message=new
 return np.array([float(e.reshape(-1)[0]) for e in message])

def diagonal(a,purified):
 assert len(a)<=3,'diagnostic only; no n4 dense inference'
 q=[]
 for xs in itertools.product(range(6),repeat=len(a)):
  e=np.ones((1,1) if purified else (1,))
  for c,x in zip(a,xs):e=env_step(e,c[:,x],purified)
  q.append(float(e.reshape(-1)[0]))
 return np.array(q)

def stats(a):return dict(core_shapes=[list(c.shape) for c in a],core_bytes=sum(c.nbytes for c in a),max_core_entries=max(c.size for c in a),largest_explicit_array_bytes=PEAK)
