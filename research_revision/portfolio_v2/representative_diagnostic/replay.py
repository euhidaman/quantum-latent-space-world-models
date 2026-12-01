"""Independent roll/scatter primitives copied from accepted J3 audit."""
import numpy as np

def action(n,t):return np.array([(-1,0,1,0)[(i+t)%4] for i in range(n)])


def propagate(q,u,n):
    dims=q.shape;v=q.reshape((-1,)+(6,)*n)
    for i,a in enumerate(u):
        v=.1*np.roll(v,int(a-1),axis=i+1)+.8*np.roll(v,int(a),axis=i+1)+.1*np.roll(v,int(a+1),axis=i+1)
    return v.reshape(dims)


def space(n):
    s=np.indices((6,)*n).reshape(n,-1).T
    c=np.stack([np.count_nonzero(s==j,axis=1) for j in range(6)],1)
    outcomes=sorted(set(map(tuple,c)));lookup={v:i for i,v in enumerate(outcomes)}
    return s,c,np.array(outcomes),np.array([lookup[tuple(x)] for x in c])


def query(a,n,idx,outcomes):
    f=np.empty((len(a),2,3,len(outcomes)))
    for plan in range(2):
        v=a.copy()
        for t in range(4):
            v=propagate(v,np.zeros(n,dtype=int) if plan==0 else action(n,t),n)
            if t in [0,1,3]:
                out=np.zeros((len(a),len(outcomes)))
                for arm in range(len(a)):np.add.at(out[arm],idx,v[arm])
                f[:,plan,[0,1,3].index(t)]=out
    return f

