"""Independent numerical helpers extracted from accepted J2c auditor; no producer imports."""
import numpy as np
def transition(q,n,pair,c):
    i,j=map(int,pair)
    # Independent tensor-axis flips and scatter of the classical controlled permutation.
    out=(1-c)*q.copy();old=np.arange(len(q));flip=((old//(2**(n-1-i)))%2)*(2**(n-1-j))
    np.add.at(out,old^flip,c*q)
    tensor=out.reshape([2]*n)
    for axis in range(n):tensor=.97*tensor+.03*np.flip(tensor,axis=axis)
    return tensor.ravel()

def density(cores):
    x=np.ones((1,1))
    for a in cores:x=np.einsum('ir,rjs->ijs',x,a).reshape(-1,a.shape[-1])
    return x[:,0]

def forecast(q,n,actions,t,c):
    idx=np.arange(len(q));p=q.copy();result=[]
    pairs=[(j,k) for j in range(n) for k in range(j+1,n)]
    for h in (1,2,3,4):
        p=transition(p,n,actions[t+h],c)
        if h in (1,4):
            rows=[]
            for i,j in pairs:
                labels=2*((idx//2**(n-1-i))%2)+((idx//2**(n-1-j))%2)
                rows.append([float(p[labels==v].sum()) for v in range(4)])
            result.append(rows)
    return np.array(result)

def kl(p,q):
    d=p.shape[-1];p=p*(1-1e-10)+1e-10/d;q=q*(1-1e-10)+1e-10/d
    return (p*(np.log(p)-np.log(q))).sum(axis=-1)

def tree_audit(p,n,bits,parents,root,cond):
    assert parents.dtype==np.int16 and parents.shape==(n,) and parents[0]==-1
    assert root.shape==(2,) and cond.shape==(n-1,2,2)
    assert root.min()>0 and cond.min()>0 and abs(root.sum()-1)<1e-12 and np.max(abs(cond.sum(-1)-1))<1e-12
    marg=np.array([[p[bits[:,i]==b].sum() for b in (0,1)] for i in range(n)])
    pair={};w=np.zeros((n,n))
    for i in range(n):
        for j in range(i+1,n):
            tab=np.array([[p[(bits[:,i]==a)&(bits[:,j]==b)].sum() for b in (0,1)] for a in (0,1)])
            pair[i,j]=tab;w[i,j]=w[j,i]=np.sum(tab*(np.log(tab)-np.log(marg[i,:,None])-np.log(marg[j,None,:])))
    # Prim's algorithm verifies optimal weight independently of producer Kruskal/tie topology.
    assert np.isfinite(w).all()
    reached={0};optimal=0.
    while len(reached)<n:
        choices=[(w[i,j],i,j) for i in sorted(reached) for j in range(n) if j not in reached]
        val,i,j=max(choices,key=lambda a:(a[0],-a[1],-a[2]));optimal+=val;reached.add(j)
    selected=0.;q=root[bits[:,0]].copy();table_error=float(np.max(abs(root-marg[0])))
    for j in range(1,n):
        i=int(parents[j]);assert 0<=i<n and i!=j;seen={j};node=j
        while node!=0:
            node=int(parents[node]);assert 0<=node<n and node not in seen;seen.add(node)
        selected+=w[i,j];tab=pair[min(i,j),max(i,j)];tab=tab if i<j else tab.T
        table_error=max(table_error,float(np.max(abs(cond[j-1]-tab/marg[i,:,None]))));q*=cond[j-1,bits[:,i],bits[:,j]]
    assert abs(optimal-selected)<1e-12 and table_error<1e-12 and abs(q.sum()-1)<1e-12
    q/=q.sum();edge_error=0.
    for j in range(1,n):
        i=int(parents[j]);tab=np.array([[q[(bits[:,i]==a)&(bits[:,j]==b)].sum() for b in (0,1)] for a in (0,1)])
        target=pair[min(i,j),max(i,j)];target=target if i<j else target.T;edge_error=max(edge_error,float(np.max(abs(tab-target))))
    objective=float(np.sum(p*(np.log(p)-np.log(q))));identity=float(-np.sum(marg*np.log(marg))+np.sum(p*np.log(p))-selected)
    assert abs(identity-objective)<1e-10 and edge_error<1e-10
    return q,dict(projection_kl=objective,mi_weight=selected,mi_min=min(w[i,j] for i in range(n) for j in range(i+1,n)),mi_max=max(w[i,j] for i in range(n) for j in range(i+1,n)),tree_identity_error=abs(identity-objective),selected_edge_error=edge_error)

def tree_fixture():
    # Independent Prufer enumeration on n4 verifies KL-optimality identity with full tree family.
    import itertools
    n=4;bits=np.array([[(i//2**(n-1-j))%2 for j in range(n)] for i in range(16)])
    p=np.arange(1,17,dtype=float);p/=p.sum();marg=np.array([[p[bits[:,i]==b].sum() for b in (0,1)] for i in range(n)])
    errors=[];objectives=[];weights=[]
    for seq in itertools.product(range(n),repeat=n-2):
        degree=[1+seq.count(i) for i in range(n)];edges=[]
        for v in seq:
            leaf=next(i for i in range(n) if degree[i]==1);edges.append((leaf,v));degree[leaf]-=1;degree[v]-=1
        remaining=[i for i in range(n) if degree[i]==1];edges.append(tuple(remaining));q=np.prod([marg[i,bits[:,i]] for i in range(n)],axis=0);total=0.
        for i,j in edges:
            tab=np.array([[p[(bits[:,i]==a)&(bits[:,j]==b)].sum() for b in (0,1)] for a in (0,1)])
            q*=tab[bits[:,i],bits[:,j]]/(marg[i,bits[:,i]]*marg[j,bits[:,j]])
            total+=float(np.sum(tab*np.log(tab/(marg[i,:,None]*marg[j,None,:]))))
        obj=float(np.sum(p*np.log(p/q)));identity=float(-np.sum(marg*np.log(marg))+np.sum(p*np.log(p))-total)
        assert abs(q.sum()-1)<1e-12;errors.append(abs(obj-identity));objectives.append(obj);weights.append(total)
    assert len(errors)==16 and max(errors)<1e-10 and abs(min(objectives)-objectives[int(np.argmax(weights))])<1e-10
    return dict(prufer_count=16,identity_error=max(errors))
