"""D2 independently defined controlled classical switching process. No downloads."""
import itertools
import numpy as np

TAU=np.array([2.,8.,32.,128.]); WEIGHTS=np.array([.4,.6,.8,1.])
H=np.array(list(itertools.product([-1.,1.],repeat=4)))
SPLITS={'train':(4096,92001,1),'cal':(512,92002,1),'dev_id':(512,92003,1),'dev_gap':(512,92004,2)}
def sigmoid(x): return 1/(1+np.exp(-x))
def generate(n,seed,dt):
    rng=np.random.default_rng(seed); hidden=rng.choice([-1.,1.],(n,4))
    y=np.empty((n,128),np.int8); a=rng.choice([-1,1],(n,128)).astype(np.int8);a[:,-1]=0
    y[:,0]=np.where(rng.random(n)<sigmoid(hidden@WEIGHTS),1,-1)
    flip=(1-np.exp(-1/TAU))/2
    for t in range(127):
        current=y[:,t].copy()
        for _ in range(dt):
            hidden*=np.where(rng.random((n,4))<flip,-1,1)
            prob=sigmoid(.3*current+.8*a[:,t]+hidden@WEIGHTS+.3*a[:,t]*hidden[:,3])
            current=np.where(rng.random(n)<prob,1,-1)
        y[:,t+1]=current
    return dict(y=y,a=a,dt=np.full(n,dt,np.int8))

def transitions():
    flip=(1-np.exp(-1/TAU))/2
    hh=np.prod(np.where(H[:,None,:]==H[None,:,:],1-flip,flip),axis=-1)
    # State order hidden-index*2 + binary-y.
    matrices=[]
    for action in [-1,1]:
        T=np.empty((32,32))
        for k in range(16):
            for yi,y in enumerate([-1,1]):
                p=sigmoid(.3*y+.8*action+H@WEIGHTS+.3*action*H[:,3])
                T[2*k+yi,0::2]=hh[k]*(1-p);T[2*k+yi,1::2]=hh[k]*p
        matrices.append(T)
    return np.stack(matrices)

def initial():
    p=sigmoid(H@WEIGHTS);r=np.empty(32);r[0::2]=(1-p)/16;r[1::2]=p/16;return r

def oracle(data,keep=64,horizon=64,context=64):
    y,a,dt=(data[k] for k in ('y','a','dt'));n=len(y)
    r=np.broadcast_to(initial(),(n,32)).copy();T=transitions()
    maps={d:np.linalg.matrix_power(T,d) for d in np.unique(dt)}
    out=[]
    for t in range(context+horizon):
        if t>=context:out.append(r[:,1::2].sum(-1))
        elif t>=context-keep:
            r*=((np.arange(32)[None,:]%2)==((y[:,t]+1)//2)[:,None]);r/=r.sum(-1,keepdims=True)
        if t<context-1+horizon:
            nxt=np.empty_like(r)
            for d,M in maps.items():
                for ai in range(2):
                    mask=(dt==d)&(a[:,t]==2*ai-1)
                    nxt[mask]=r[mask]@M[ai]
            r=nxt
        if not np.isfinite(r).all() or np.min(r)<-1e-14 or np.max(abs(r.sum(-1)-1))>1e-10:raise ValueError('invalid exact-reference state mass')
    answer=np.stack(out,axis=1)
    if not np.isfinite(answer).all() or np.min(answer)<0 or np.max(answer)>1:raise ValueError('invalid exact-reference forecast')
    return answer

def fixture():
    y=np.ones((2,128),np.int8);y[1,:63]=-1
    a=np.tile(np.where(np.arange(128)%2==0,1,-1).astype(np.int8),(2,1));a[:,-1]=0
    return dict(y=y,a=a,dt=np.ones(2,np.int8))

def kl(p,q):
    p=np.clip(p,1e-12,1-1e-12);q=np.clip(q,1e-12,1-1e-12)
    return p*np.log(p/q)+(1-p)*np.log((1-p)/(1-q))

def markov_fit(train):
    count=np.ones((2,2,2))
    for yy,aa,zz in zip(((train['y'][:,:-1]+1)//2).flat,((train['a'][:,:-1]+1)//2).flat,((train['y'][:,1:]+1)//2).flat):count[aa,yy,zz]+=1
    return count/count.sum(-1,keepdims=True)

def markov_predict(T,data,horizon=64):
    r=np.stack([data['y'][:,63]==-1,data['y'][:,63]==1],-1).astype(float);out=[]
    for t in range(63,63+horizon):
        for d in np.unique(data['dt']):
            for ai in range(2):
                mask=(data['dt']==d)&(data['a'][:,t]==2*ai-1)
                r[mask]=r[mask]@np.linalg.matrix_power(T[ai],int(d))
        out.append(r[:,1].copy())
    return np.stack(out,1)
