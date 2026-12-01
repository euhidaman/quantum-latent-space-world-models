"""Finite action-conditioned tracking reference. No file/network/scheduler operations."""
import itertools, math
import numpy as np

KS=(8,32,128)
ORIGINS=(4,8,12,16)
SEEDS=range(75001,75017)
TOL=1e-10

def commands(n,t):
    return np.array([0,1,0,-1],dtype=np.int64)[(np.arange(n)+t-1)%4]

def local_next(u):
    state=np.arange(36);cell=state//4;heading=state%4
    v=(heading[:,None]+int(u)+np.array([-1,0,1]))%4
    dx=np.array([1,0,-1,0])[v];dy=np.array([0,1,0,-1])[v]
    return (((cell[:,None]%3+dx)%3+3*((cell[:,None]//3+dy)%3))*4+v).astype(np.int64)

def transitions():
    out={}
    for u in [-1,0,1]:
        t=np.zeros((36,36));nxt=local_next(u)
        for j,p in enumerate([.1,.8,.1]):t[np.arange(36),nxt[:,j]]+=p
        out[u]=t
    return out

def geometry(n):
    ids=np.indices((36,)*n,dtype=np.int64).reshape(n,-1).T
    cells=ids//4;counts=np.stack([(cells==j).sum(1) for j in range(9)],1)
    outcomes,mapping=np.unique(counts,axis=0,return_inverse=True)
    pos=np.indices((9,)*n,dtype=np.int64).reshape(n,-1).T
    pc=np.stack([(pos==j).sum(1) for j in range(9)],1)
    lookup={tuple(v):i for i,v in enumerate(outcomes)}
    pm=np.array([lookup[tuple(v)] for v in pc],dtype=np.int64)
    return dict(n=n,ids=ids,cells=cells,counts=counts,outcomes=outcomes,mapping=mapping,position_mapping=pm,T=transitions())

def initial(n):
    f=np.zeros((1,n,36))
    for i,c in enumerate([0,2,7][:n]):f[0,i,c*4:c*4+4]=.25
    return np.ones(1),f

def expand(w,f):
    n=f.shape[1];out=np.zeros((36,)*n)
    for weight,row in zip(w,f):
        v=np.array(weight)
        for site in row:v=np.multiply.outer(v,site)
        out+=v
    return out.reshape(-1)

def dense_step(q,u,g):
    v=q.reshape((36,)*g['n'])
    for i,a in enumerate(u):v=np.moveaxis(np.tensordot(v,g['T'][int(a)],axes=([i],[0])),-1,i)
    return v.reshape(-1)

def factor_step(f,u,g):
    return np.stack([f[:,i]@g['T'][int(a)] for i,a in enumerate(u)],1)

def detector(ci):
    p=np.full(9,.95)
    if ci==1:p[3:6]=.10
    return p

def likelihood(y,p,g):
    c=g['counts'];out=np.ones(len(c))
    for j in range(9):
        b=np.array([math.comb(k,int(y[j])) if k>=y[j] else 0 for k in range(g['n']+1)])
        out*=b[c[:,j]]*p[j]**int(y[j])*(1-p[j])**np.maximum(c[:,j]-y[j],0)
    return out

def assignment_paths(n,y):
    cats=[-1]+np.flatnonzero(y).tolist()
    return np.array([a for a in itertools.product(cats,repeat=n) if all(a.count(j)==int(y[j]) for j in range(9))],dtype=np.int64).reshape(-1,n)

def branches(w,f,y,p):
    paths=assignment_paths(f.shape[1],y);m,n,_=f.shape;d=len(paths)
    weights=np.broadcast_to(w[:,None],(m,d)).copy();b=np.zeros((m,d,n,36));cells=np.arange(36)//4
    for j,path in enumerate(paths):
        for i,c in enumerate(path):
            ll=1-p[cells] if c<0 else (cells==c)*p[c]
            a=f[:,i]*ll;mass=a.sum(1);positive=mass>0
            b[positive,j,i]=a[positive]/mass[positive,None];weights[:,j]*=mass
    return weights.reshape(-1),b.reshape(-1,n,36),paths

def select(raw,b,k):
    groups=np.full(len(raw),-1,dtype=np.int64);first=[];weights=[];lookup={}
    for j,(weight,f) in enumerate(zip(raw,b)):
        if weight<=0:continue
        key=f.tobytes()
        if key not in lookup:lookup[key]=len(first);first.append(j);weights.append(0.)
        i=lookup[key];groups[j]=i;weights[i]+=float(weight)
    first=np.array(first,dtype=np.int64);weights=np.array(weights);evidence=float(weights.sum())
    if not np.isfinite(evidence):raise AssertionError('nonfinite mixture evidence')
    order=np.argsort(-weights,kind='stable')[:k].astype(np.int64)
    kept=float(weights[order].sum())
    record=dict(evidence=evidence,omitted=1-kept/evidence if evidence>0 else None,support_failure=evidence<=0)
    state=(weights[order]/kept,b[first[order]]) if kept>0 else (np.empty(0),np.empty((0,b.shape[1],36)))
    return state,(groups,first,order),record

def sensor(w,f,y,p,k):
    raw,b,paths=branches(w,f,y,p);state,index,record=select(raw,b,k)
    return state,dict(raw=raw,groups=index[0],first=index[1],selected=index[2]),record

def read_dense(q,g):
    occ=np.bincount(g['mapping'],weights=q,minlength=len(g['outcomes']))
    ids=np.stack([np.bincount(g['cells'][:,i],weights=q,minlength=9) for i in range(g['n'])])
    return occ,ids

def read_mixture(w,f,g):
    c=f.reshape(len(w),g['n'],9,4).sum(-1)
    if g['n']==2:joint=np.einsum('k,ki,kj->ij',w,c[:,0],c[:,1])
    else:joint=np.einsum('k,ki,kj,kl->ijl',w,c[:,0],c[:,1],c[:,2])
    occ=np.bincount(g['position_mapping'],weights=joint.reshape(-1),minlength=len(g['outcomes']))
    ids=np.einsum('k,kic->ic',w,c)
    return occ,ids

def project(q,n):
    a=q.reshape((36,)*n)
    return np.ones(1),np.stack([a.sum(tuple(j for j in range(n) if j!=i)) for i in range(n)])[None]

def path(n,seed):
    rng=np.random.Generator(np.random.PCG64(seed));hu=rng.random(n);noise=rng.random((16,n));du=rng.random((16,n))
    states=np.zeros((17,n),dtype=np.int64);states[0]=4*np.array([0,2,7][:n])+np.floor(hu*4).astype(np.int64)
    for t in range(1,17):
        eps=np.searchsorted([.1,.9],noise[t-1],side='right')
        for i,u in enumerate(commands(n,t)):states[t,i]=local_next(u)[states[t-1,i],eps[i]]
    return states,hu,noise,du

def observe(states,du,p):
    return np.stack([np.bincount((row//4)[u<p[row//4]],minlength=9) for row,u in zip(states[1:],du)])

def probability(q):
    assert np.isfinite(q).all() and q.min()>=0 and abs(q.sum()-1)<=TOL,(q.shape,float(q.min()),float(q.sum()))
