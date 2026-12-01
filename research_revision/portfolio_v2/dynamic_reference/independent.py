"""Separate probability operations for J9 replay, no producer inference calls."""
import itertools
import numpy as np

MAX=0.
def validate_geometry(g):
    n=g['n'];flat=np.arange(36**n);ids=np.stack([(flat//(36**(n-i-1)))%36 for i in range(n)],1)
    assert np.array_equal(g['ids'],ids) and np.array_equal(g['cells'],ids//4)
    counts=np.zeros((len(ids),9),dtype=np.int64)
    for i in range(n):counts[np.arange(len(ids)),ids[:,i]//4]+=1
    outcomes=[]
    for cells in itertools.combinations_with_replacement(range(9),n):outcomes.append(tuple(cells.count(j) for j in range(9)))
    ordered=sorted(set(outcomes));assert np.array_equal(g['outcomes'],ordered)
    lookup={x:i for i,x in enumerate(ordered)}
    assert np.array_equal(g['counts'],counts) and np.array_equal(g['mapping'],[lookup[tuple(row)] for row in counts])
    expected=[lookup[tuple(cells.count(j) for j in range(9))] for cells in itertools.product(range(9),repeat=n)]
    assert np.array_equal(g['position_mapping'],expected)

def close(a,b):
    global MAX
    a=np.asarray(a);b=np.asarray(b);assert a.shape==b.shape,(a.shape,b.shape)
    e=float(np.max(abs(a-b))) if a.size else 0.;scale=max(1.,float(np.max(abs(b)))) if b.size else 1.;MAX=max(MAX,e/scale)
    assert np.isfinite(a).all() and np.isfinite(b).all() and e<=1e-10*scale,e

def destination(s,turn,error):
    cell=s//4;v=(s%4+turn+error)%4
    x=cell%3;y=cell//3
    if v==0:x=(x+1)%3
    elif v==1:y=(y+1)%3
    elif v==2:x=(x-1)%3
    else:y=(y-1)%3
    return (x+3*y)*4+v

def commands(n,t):return np.array([[0,1,0,-1][(i+t-1)%4] for i in range(n)])

def step(q,u,n):
    v=np.asarray(q).reshape((36,)*n)
    for i,turn in enumerate(u):
        a=np.moveaxis(v,i,0).reshape(36,-1);out=np.zeros_like(a)
        for e,p in [(-1,.1),(0,.8),(1,.1)]:
            ix=np.array([destination(s,int(turn),e) for s in range(36)]);np.add.at(out,ix,p*a)
        v=np.moveaxis(out.reshape((36,)+(36,)*(n-1)),0,i)
    return v.reshape(-1)

def factors(f,u):
    out=np.zeros_like(f)
    for i,turn in enumerate(u):
        for s in range(36):
            for e,p in [(-1,.1),(0,.8),(1,.1)]:out[:,i,destination(s,int(turn),e)]+=p*f[:,i,s]
    return out

def likelihood(y,p,g):
    cells=g['ids']//4;n=g['n'];out=np.zeros(len(cells))
    for bits in itertools.product([0,1],repeat=n):
        cc=np.zeros((len(cells),9),dtype=np.int64);weight=np.ones(len(cells))
        for i,seen in enumerate(bits):
            weight*=p[cells[:,i]] if seen else 1-p[cells[:,i]]
            if seen:cc[np.arange(len(cells)),cells[:,i]]+=1
        out+=weight*np.all(cc==y,axis=1)
    return out

def read(q,g):
    out=np.zeros(len(g['outcomes']));np.add.at(out,g['mapping'],q);ids=np.zeros((g['n'],9))
    for i in range(g['n']):np.add.at(ids[i],g['ids'][:,i]//4,q)
    return out,ids

def initial(n):
    f=np.zeros((1,n,36))
    for i,c in enumerate([0,2,7][:n]):
        for h in range(4):f[0,i,4*c+h]=.25
    q=np.ones((36,)*n)
    for i in range(n):q*=f[0,i].reshape((1,)*i+(36,)+(1,)*(n-i-1))
    return q.ravel(),(np.ones(1),f)

def branch_values(w,f,y,p):
    n=f.shape[1];paths=[]
    for a in itertools.product([-1,*np.flatnonzero(y).tolist()],repeat=n):
        if np.array_equal(np.bincount([x for x in a if x>=0],minlength=9),y):paths.append(a)
    raw=[];components=[]
    for mass,component in zip(w,f):
        for path in paths:
            ff=[];weight=float(mass)
            for i,c in enumerate(path):
                v=np.array([component[i,s]*((1-p[s//4]) if c<0 else (p[c] if s//4==c else 0.)) for s in range(36)])
                normal=float(np.sum(v));weight*=normal;ff.append(v/normal if normal>0 else np.zeros(36))
            raw.append(weight);components.append(ff)
    return np.array(raw),np.array(components).reshape(-1,n,36)

def mixture_read(w,f,g):
    n=g['n'];cells=f.reshape(len(w),n,9,4).sum(3);joint=np.zeros((9,)*n)
    for mass,row in zip(w,cells):
        v=np.array(mass)
        for site in row:v=np.multiply.outer(v,site)
        joint+=v
    occ=np.zeros(len(g['outcomes']));np.add.at(occ,g['position_mapping'],joint.ravel())
    return occ,np.stack([sum((mass*cells[k,i] for k,mass in enumerate(w)),np.zeros(9)) for i in range(n)])

def query(q,states,g):
    n=g['n'];out=np.zeros((5,2,2,len(g['outcomes'])));ids=np.zeros((5,2,2,n,9));tensor=q.reshape((36,)*n)
    marg=np.stack([tensor.sum(tuple(j for j in range(n) if i!=j)) for i in range(n)])[None]
    for plan in [0,1]:
        v=q.copy();ms=[(np.ones(1),marg.copy())]+[(w.copy(),f.copy()) for w,f in states]
        for h in range(1,5):
            u=np.zeros(n,dtype=int) if plan==0 else commands(n,h);v=step(v,u,n)
            ms=[(w,factors(f,u)) if len(w) else (w,f) for w,f in ms]
            if h in [1,4]:
                j=int(h==4);out[0,plan,j],ids[0,plan,j]=read(v,g)
                for a,(w,f) in enumerate(ms,1):
                    if len(w):out[a,plan,j],ids[a,plan,j]=mixture_read(w,f,g)
    return out,ids
