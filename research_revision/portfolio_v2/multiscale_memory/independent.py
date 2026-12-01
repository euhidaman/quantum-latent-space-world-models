"""Independent complex128/NumPy replay: no producer imports."""
import numpy as np

def array(x):return x.detach().cpu().numpy() if hasattr(x,'detach') else np.asarray(x)
def paulis():return np.array([[[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def unitary(h):return np.linalg.solve(np.eye(len(h))-.5j*h,np.eye(len(h))+.5j*h)
def sup(u):return np.kron(u,u.conj())
def joint(u):
    # Reorder ordinary row-vectorization into (system row,col; environment row,col).
    order=[(2*a+e)*4+(2*b+f) for a in range(2) for b in range(2) for e in range(2) for f in range(2)]
    return sup(u)[np.ix_(order,order)]
def norm(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-300)
def ingredients(state):
    s={k:array(v).astype(float) for k,v in state.items()};p=paulis();basis=np.array([np.kron(p[i],p[j]) for i in range(4) for j in range(4) if i or j])
    v,w,m=[unitary(np.sum(s[k][:,None,None]*basis,axis=0)) for k in ('v','w','instrument')]
    attach=np.kron(np.eye(4),np.array([[1],[0],[0],[0]]));trace=np.kron(np.eye(4),np.array([[1,0,0,1]]))
    pre=joint(v)@attach;middle=joint(w@v.conj().T);post=trace@joint(w.conj().T)
    elementary=np.eye(16).reshape(16,4,4);gamma=np.empty((16,16,16),complex)
    for i,a in enumerate(elementary):
        x=middle@np.kron(a,np.eye(4))@pre
        for j,b in enumerate(elementary):gamma[:,i,j]=(post@np.kron(b,np.eye(4))@x).ravel()
    kraus=np.array([m[np.ix_([y,2+y],[0,2])] for y in range(2)])
    raw=np.array([sup(k) for k in kraus]);inst=.999*raw+.0005*raw.sum(0)
    u=np.array([unitary(np.sum((s['action'][0]+a*s['action'][1])[:,None,None]*p[1:],axis=0)) for a in [-1,1]])
    root=s['root'][:,0]+1j*s['root'][:,1];root/=np.linalg.norm(root)
    env=np.outer(np.eye(2).ravel(),np.outer(root,root.conj()).ravel()).ravel()
    return gamma,inst,u,env
def fusion(g,a,b):return np.einsum('oij,...i,...j->...o',g,a,b,optimize=True)
def left(g,e,b):return np.einsum('oij,...o,...j->...i',g,e,b,optimize=True)
def right(g,e,a):return np.einsum('oij,...o,...i->...j',g,e,a,optimize=True)
def quantum(state,arm,data,horizon=64):
    g,inst,u,root=ingredients(state);y,a,dt=(np.asarray(data[k]) for k in ('y','a','dt'));B,L=y.shape
    selected=np.empty((B,L,16),complex);positive=np.empty_like(selected);channels=np.empty_like(selected)
    for d in np.unique(dt):
        for aa in [-1,0,1]:
            act=np.eye(2) if aa==0 else np.linalg.matrix_power(u[(aa+1)//2],int(d))
            maps=np.array([sup(act)@z for z in inst]);mask=(dt[:,None]==d)&(a==aa)
            channels[mask]=maps.sum(0).ravel();positive[mask]=maps[1].ravel()
            for yy in [-1,1]:selected[mask&(y==yy)]=maps[(yy+1)//2].ravel()
    leaf=selected.copy();leaf[:,64:]=channels[:,64:];leaf=norm(leaf)
    if arm=='q_tree':
        levels=[leaf]
        while levels[-1].shape[1]>1:
            z=levels[-1];levels.append(norm(fusion(g,z[:,::2],z[:,1::2])))
        env=norm(np.broadcast_to(root,(B,1,16)))
        for z in reversed(levels[:-1]):
            env=np.stack([norm(left(g,env,z[:,1::2])),norm(right(g,env,z[:,::2]))],2).reshape(B,-1,16)
    else:
        prefix=[leaf[:,0]]
        for t in range(1,L):prefix.append(norm(fusion(g,prefix[-1],leaf[:,t])))
        e=norm(np.broadcast_to(root,(B,16)));es=[None]*L
        for t in range(L-1,0,-1):es[t]=norm(right(g,e,prefix[t-1]));e=norm(left(g,e,leaf[:,t]))
        es[0]=e;env=np.stack(es,1)
    ratio=np.sum(env[:,64:64+horizon]*positive[:,64:64+horizon],-1)/np.sum(env[:,64:64+horizon]*channels[:,64:64+horizon],-1)
    assert np.max(abs(ratio.imag))<1e-9 and np.all(np.isfinite(ratio))
    return ratio.real
def classical(state,arm,data,horizon=64):
    s={k:array(v).astype(float) for k,v in state.items()};y,a,dt=(np.asarray(data[k]) for k in ('y','a','dt'));h=np.zeros((len(y),32));out=[]
    def sig(z):return 1/(1+np.exp(-z))
    def step(x,h):
        i=x@s['cell.weight_ih'].T+s['cell.bias_ih'];j=h@s['cell.weight_hh'].T+s['cell.bias_hh']
        ir,iz,inn=np.split(i,3,axis=1);hr,hz,hn=np.split(j,3,axis=1)
        r=sig(ir+hr);z=sig(iz+hz);n=np.tanh(inn+r*hn);new=(1-z)*n+z*h
        if arm=='c_multiscale':
            tau=np.logaddexp(0,s['raw_tau'])+.1;alpha=np.exp(-1/tau).repeat(8);new=alpha*h+(1-alpha)*new
        return new
    for t in range(63+horizon):
        xx=np.column_stack([y[:,t] if t<64 else np.zeros(len(y)),a[:,t],np.full(len(y),float(t<64))]);h=step(xx,h)
        if np.any(dt==2):
            xx[:,0]=0;xx[:,2]=0;h2=step(xx,h);h=np.where((dt==2)[:,None],h2,h)
        if t>=63:out.append(.999*sig((h@s['head.weight'].T+s['head.bias'])[:,0])+.0005)
    return np.stack(out,1)
def predict(state,arm,data,horizon=64):return quantum(state,arm,data,horizon) if arm.startswith('q') else classical(state,arm,data,horizon)

def selected_recontraction(state,arm,y,a,dt,query,context=64):
    """Independent whole-network scalar contractions; no outside messages/scaling."""
    g,inst,u,root=ingredients(state);base=[]
    for t in range(len(y)):
        act=np.eye(2) if a[t]==0 else np.linalg.matrix_power(u[(a[t]+1)//2],int(dt))
        maps=np.array([sup(act)@z for z in inst])
        base.append(maps[(y[t]+1)//2] if t<context else maps.sum(0))
    act=np.eye(2) if a[query]==0 else np.linalg.matrix_power(u[(a[query]+1)//2],int(dt))
    num=base.copy();num[query]=sup(act)@inst[1]
    def scalar(maps):
        z=np.array(maps).reshape(1,-1,16)
        if arm=='q_tree':
            while z.shape[1]>1:z=fusion(g,z[:,::2],z[:,1::2])
            r=z[:,0]
        else:
            r=z[:,0]
            for t in range(1,z.shape[1]):r=fusion(g,r,z[:,t])
        return np.sum(root*r)
    ratio=scalar(num)/scalar(base);assert np.isfinite(ratio) and abs(ratio.imag)<1e-9
    return float(ratio.real)

def reference(data,keep=64,horizon=64):
    # Separate state/transition construction and filtering, no producer routines.
    states=[(bits,yy) for bits in np.ndindex(2,2,2,2) for yy in [-1,1]]
    hs=np.array([[2*b-1 for b in bits] for bits,_ in states]);ys=np.array([yy for _,yy in states])
    f=(1-np.exp(-1/np.array([2,8,32,128])))/2;w=np.array([.4,.6,.8,1.]);sig=lambda x:1/(1+np.exp(-x))
    T={}
    for action in [-1,1]:
        hidden=np.prod(np.where(hs[:,None,:]==hs[None,:,:],1-f,f),axis=-1)
        pp=sig(.3*ys[:,None]+.8*action+hs[None,:,:]@w+.3*action*hs[None,:,3])
        T[action]=hidden*np.where(ys[None,:]==1,pp,1-pp)
    init=np.where(ys==1,sig(hs@w),1-sig(hs@w))/16
    n=len(data['y']);r=np.tile(init,(n,1));out=[]
    for t in range(64+horizon):
        if t>=64:out.append(r[:,ys==1].sum(1))
        elif t>=64-keep:
            r*=ys[None,:]==data['y'][:,t,None];r/=r.sum(1,keepdims=True)
        if t<63+horizon:
            rnew=np.empty_like(r)
            for d in np.unique(data['dt']):
                for action in [-1,1]:
                    which=(data['dt']==d)&(data['a'][:,t]==action)
                    rnew[which]=r[which]@np.linalg.matrix_power(T[action],int(d))
            r=rnew
    return np.stack(out,1)
