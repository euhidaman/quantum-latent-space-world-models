"""Independently defined forced classical oscillator; deterministic generated splits."""
import numpy as np
OMEGA=np.array([.8,1.,1.2,1.4]);L=np.diag([1.,2.,2.,1.])-np.eye(4,k=1)-np.eye(4,k=-1)
def force(x,a):
    q,p=x[...,:4],x[...,4:]
    return np.concatenate([p,-OMEGA**2*q-.1*q**3-.6*(q@L.T)+a],-1)
def simulate(x,a):
    states=[x.copy()];dt=.025
    for t in range(a.shape[1]):
        u=a[:,t]
        for _ in range(4):
            k1=force(x,u);k2=force(x+dt*k1/2,u);k3=force(x+dt*k2/2,u);k4=force(x+dt*k3,u)
            x=x+dt*(k1+2*k2+2*k3+k4)/6
        states.append(x.copy())
    return np.stack(states,1)
def generate(n,seed):
    rng=np.random.default_rng(seed);x=rng.uniform(-.5,.5,(n,8));a=np.repeat(rng.uniform(-.5,.5,(n,16,4)),4,axis=1)
    return simulate(x,a),a
def dataset():
    splits={k:generate(n,s) for k,n,s in [('train',512,81001),('cal',64,81002),('dev',128,81003)]}
    x=splits['train'][0];mean=x.mean((0,1));scale=x.std((0,1));assert np.all(scale>1e-8)
    return splits,mean,scale
def ridge(x,a,mean,scale):
    z=(x-mean)/scale;design=np.concatenate([z[:,:-1],a,np.ones((*a.shape[:2],1))],-1).reshape(-1,13);target=z[:,1:].reshape(-1,8)
    gram=design.T@design/len(design)+np.diag([1e-4]*12+[0]);u,s,v=np.linalg.svd(gram)
    b=(v.T*np.where(s>1e-12*s[0],1/s,0))@u.T@(design.T@target/len(design))
    return b,s
def cheap(x,a,mean,scale,b,h):
    z=(x[:,0]-mean)/scale;linear=[z.copy()];cv=[]
    for t in range(h+1):
        native=x[:,0].copy();native[:,:4]+=.1*t*native[:,4:];cv.append((native-mean)/scale)
        if t<h:z=np.concatenate([z,a[:,t],np.ones((len(z),1))],-1)@b;linear.append(z.copy())
    return {'ridge':np.stack(linear,1),'persistence':np.repeat(((x[:,0]-mean)/scale)[:,None],h+1,1),'velocity':np.stack(cv,1)}
