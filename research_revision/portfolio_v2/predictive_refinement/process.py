"""Pure process helpers extracted from accepted J2c, source SHA 257aea923592f9bc7b552b3244cbf0bbab28e2aaefe3631e5e8840d848ff1b37; no downloads or output on import."""
import numpy as np
def normalize(x):
    assert np.isfinite(x).all() and x.min()>=-1e-13 and x.sum()>0
    return np.maximum(x,0)/np.maximum(x,0).sum()

def basis(n):
    idx=np.arange(2**n);bits=(idx[:,None]>>np.arange(n-1,-1,-1))&1
    return idx,bits

def advance(p,n,pair,c):
    i,j=map(int,pair)
    idx=np.arange(len(p));control=(idx>>(n-1-i))&1;perm=idx^(control<<(n-1-j))
    q=(1-c)*p+c*p[perm]
    for bit in range(n):q=.97*q+.03*q[idx^(1<<bit)]
    return q

def sensor_likelihood(bits,pair,t,y,available):
    i,j=map(int,pair)
    sensor=bits[:,i] if t%2==0 else bits[:,i]^bits[:,j]
    return np.where(sensor==y,.9,.1) if available else np.ones(len(bits))

def tensor_svd(x,n,r):
    cores=[];left=1;v=x.reshape([2]*n)
    for k in range(n-1):
        u,s,vh=np.linalg.svd(v.reshape(left*2,-1),full_matrices=False)
        keep=min(r,len(s));cores.append(u[:,:keep].reshape(left,2,keep));v=s[:keep,None]*vh[:keep];left=keep
    cores.append(v.reshape(left,2,1));return cores

def reconstruct(cores):
    a=cores[0][0]
    for b in cores[1:]:a=np.tensordot(a,b,axes=(-1,0))
    return a.reshape(-1)

def project(p,n,arm,bits):
    info={}
    if arm=='product':
        mu=p@bits;q=np.prod(np.where(bits,mu,1-mu),axis=1)
        return normalize(q),[],dict(coefficients=n,negative_mass=0.)
    root=arm.startswith('root');r=int(arm[-1]);x=np.sqrt(p) if root else p
    cores=tensor_svd(x,n,r);a=reconstruct(cores)
    info['negative_mass']=float(-a[a<0].sum()) if not root else 0.
    q=normalize(a*a if root else np.maximum(a,0))
    info['coefficients']=sum(v.size for v in cores)
    info['residual_l2']=float(np.linalg.norm(x-a))
    if root:
        u=a/np.linalg.norm(a);info['amplitude_tv_bound']=float(np.linalg.norm(np.sqrt(p)-u))
        assert .5*np.abs(p-q).sum()<=info['amplitude_tv_bound']+1e-10
    return q,cores,info

def tree_project(p,n,bits):
    assert p.min()>0
    marg=np.array([np.bincount(bits[:,i],weights=p,minlength=2) for i in range(n)])
    tables={};weights=[]
    for i in range(n):
        for j in range(i+1,n):
            tab=np.bincount(2*bits[:,i]+bits[:,j],weights=p,minlength=4).reshape(2,2)
            tables[i,j]=tab;mi=float(np.sum(tab*np.log(tab/(marg[i,:,None]*marg[j,None,:]))));weights.append((mi,i,j))
    assert np.isfinite([w for w,i,j in weights]).all()
    reps=list(range(n));edges=[]
    def find(i):
        while reps[i]!=i:i=reps[i]
        return i
    for w,i,j in sorted(weights,key=lambda v:(-v[0],v[1],v[2])):
        a,b=find(i),find(j)
        if a!=b:reps[a]=b;edges.append((i,j,w))
        if len(edges)==n-1:break
    neighbors=[[] for _ in range(n)]
    for i,j,w in edges:neighbors[i].append(j);neighbors[j].append(i)
    parents=np.full(n,-2,dtype=np.int16);parents[0]=-1;queue=[0]
    for i in queue:
        for j in sorted(neighbors[i]):
            if parents[j]==-2:parents[j]=i;queue.append(j)
    assert len(queue)==n
    cond=np.empty((n-1,2,2));q=marg[0,bits[:,0]].copy()
    for j in range(1,n):
        i=int(parents[j]);tab=tables[min(i,j),max(i,j)];tab=tab if i<j else tab.T
        cond[j-1]=tab/marg[i,:,None];q*=cond[j-1,bits[:,i],bits[:,j]]
    assert q.min()>0 and abs(q.sum()-1)<1e-10;q/=q.sum()
    identity=float(-np.sum(marg*np.log(marg))+np.sum(p*np.log(p))-sum(w for i,j,w in edges))
    objective=float(np.sum(p*np.log(p/q)));edge_error=0.
    for i,j,w in edges:
        after=np.bincount(2*bits[:,i]+bits[:,j],weights=q,minlength=4).reshape(2,2)
        edge_error=max(edge_error,float(np.max(abs(after-tables[i,j]))))
    assert abs(identity-objective)<1e-10 and edge_error<1e-10
    return q,(parents,marg[0],cond),dict(coefficients=4*n-2,independent_continuous_parameters=2*n-1,topology_bytes=parents.nbytes,negative_mass=0.,projection_kl=objective,mi_weight=sum(w for i,j,w in edges),mi_min=min(w for w,i,j in weights),mi_max=max(w for w,i,j in weights),tree_identity_error=abs(identity-objective),selected_edge_error=edge_error)

def tree_checks():
    import itertools
    n=4;_,bits=basis(n);p=np.array([.35,.65])[bits[:,0]]
    parents=[-1,0,0,2];tabs=np.array([[[.8,.2],[.3,.7]],[[.6,.4],[.1,.9]],[[.7,.3],[.2,.8]]])
    for j in range(1,n):p*=tabs[j-1,bits[:,parents[j]],bits[:,j]]
    q,_,_=tree_project(p,n,bits);exact=float(np.max(abs(q-p)));assert exact<1e-10
    rng=np.random.default_rng(70731);worst=0.
    for source in [normalize(rng.random(16)),np.ones(16)/16]:
        q,_,_=tree_project(source,n,bits);best=float('inf');count=0
        for edges in itertools.combinations([(i,j) for i in range(n) for j in range(i+1,n)],3):
            reach={0}
            for _ in range(n):
                for i,j in edges:
                    if i in reach or j in reach:reach.update([i,j])
            if len(reach)!=n:continue
            count+=1;marg=[np.bincount(bits[:,i],weights=source,minlength=2) for i in range(n)]
            candidate=np.prod([marg[i][bits[:,i]] for i in range(n)],axis=0)
            for i,j in edges:
                tab=np.bincount(2*bits[:,i]+bits[:,j],weights=source,minlength=4).reshape(2,2)
                candidate*=tab[bits[:,i],bits[:,j]]/(marg[i][bits[:,i]]*marg[j][bits[:,j]])
            best=min(best,float(np.sum(source*np.log(source/candidate))))
        assert count==16;err=abs(float(np.sum(source*np.log(source/q)))-best);worst=max(worst,err);assert err<1e-10
    return dict(exact_tree_reconstruction=exact,exhaustive_optimum_error=worst)

def score(p,q):
    # Scoring-only support applied equally to both distributions.
    e=1e-10;p=(1-e)*p+e/p.shape[-1];q=(1-e)*q+e/q.shape[-1]
    return np.sum(p*np.log(p/q),axis=-1)

def forecasts(q,n,actions,t,c,bits):
    a=q.copy();rows=[];pairs=[(j,k) for j in range(n) for k in range(j+1,n)]
    for h in range(1,5):
        a=advance(a,n,actions[t+h],c)
        if h in (1,4):rows.append(np.array([np.bincount(2*bits[:,j]+bits[:,k],weights=a,minlength=4) for j,k in pairs]))
    return np.array(rows)

def checks():
    rng=np.random.default_rng(91023);n=4;idx,bits=basis(n);p=normalize(rng.random(16))
    maxerr=0.
    for i,j in [(i,j) for i in range(n) for j in range(i+1,n)]:
        transition=np.zeros((16,16))
        for old in idx:
            for applied,weight in [(False,.2),(True,.8)]:
                x=old^((((old>>(n-1-i))&1)<<(n-1-j)) if applied else 0)
                for new in idx:
                    d=int(x^new).bit_count();transition[new,old]+=weight*.03**d*.97**(n-d)
        maxerr=max(maxerr,float(np.max(np.abs(advance(p,n,(i,j),.8)-transition@p))))
    assert maxerr<1e-12
    for rtype in ('root','direct'):
        x=np.sqrt(p) if rtype=='root' else p;back=reconstruct(tensor_svd(x,n,16));assert np.max(np.abs(x-back))<1e-10
    def path(actions,ys,mask):
        q=p.copy();history=[]
        for time_index,i in enumerate(actions):
            q=normalize(advance(q,n,i,.8)*sensor_likelihood(bits,i,time_index,ys[time_index],mask[time_index]))
            q,_,_=project(q,n,'root2',bits);history.append(q)
        return np.array(history)
    actions=[(0,1),(0,3),(1,2),(2,3),(0,2),(1,3)];ys=[0,1,1,0,1,0];mask=[True,False,False,True,True,True]
    hidden_changed=ys.copy();hidden_changed[1]^=1;hidden_changed[2]^=1
    assert np.array_equal(path(actions,ys,mask),path(actions,hidden_changed,mask))
    changed=actions.copy();changed[4:]=[(1,2),(0,3)]
    assert np.array_equal(path(actions,ys,mask)[:4],path(changed,ys,mask)[:4])
    assert np.max(abs(path(actions,ys,mask)-path(changed,ys,mask)))>1e-8
    return dict(materialized_transition_max=maxerr,fullrank_reconstruction=True,masked_outcome_invariance=True,causal_prefix=True,action_sensitivity=True)
