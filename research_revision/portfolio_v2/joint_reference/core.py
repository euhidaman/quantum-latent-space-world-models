"""J3 exact finite sensor/motion reference. No training, assets or scheduler calls."""
import itertools,math,time
import numpy as np

SEEDS=range(63001,63017)
ORIGINS=(4,8,12,16)
ARMS=('exact','product','top8','top32','uniform')
CONDITIONS=((.95,.05,0),(.95,.05,4),(.75,.25,0),(.75,.25,4))
ATOL=1e-10

def commands(n,t):return np.array([-1,0,1,0],dtype=np.int64)[(np.arange(n)+t)%4]

def geometry(n):
    states=np.array(list(itertools.product(range(6),repeat=n)),dtype=np.int64)
    counts=np.stack([(states==j).sum(1) for j in range(6)],1)
    outcomes,mapping=np.unique(counts,axis=0,return_inverse=True)
    t=np.zeros((3,6,6))
    for ai,a in enumerate([-1,0,1]):
        for z in range(6):
            for e,p in zip([-1,0,1],[.1,.8,.1]):t[ai,z,(z+a+e)%6]+=p
    return dict(n=n,states=states,counts=counts,outcomes=outcomes,mapping=mapping,transitions=t)

def step(q,u,g):
    shape=q.shape;v=q.reshape((-1,)+(6,)*g['n'])
    for i,a in enumerate(u):
        v=np.moveaxis(np.tensordot(v,g['transitions'][a+1],axes=([i+1],[0])),-1,i+1)
    return v.reshape(shape)

def likelihood(y,p,g):
    c=g['counts'];l=np.ones(len(c))
    for j in range(6):
        b=np.array([math.comb(k,int(y[j])) if k>=y[j] else 0 for k in range(g['n']+1)])[c[:,j]]
        l*=b*p[j]**y[j]*(1-p[j])**np.maximum(c[:,j]-y[j],0)
    return l

def physical_path(n,seed):
    rng=np.random.default_rng(seed);noise=rng.random((16,n));detect=rng.random((16,n))
    x=np.zeros((17,n),dtype=np.int64);x[0]=np.arange(n)*6//n
    for t in range(16):
        eps=np.searchsorted([.1,.9],noise[t],side='right')-1
        x[t+1]=(x[t]+commands(n,t)+eps)%6
    return x,noise,detect

def observations(x,detect,p):
    return np.array([np.bincount(row[uni<p[row]],minlength=6) for row,uni in zip(x[1:],detect)],dtype=np.int64)

def approximations(q,g):
    n=g['n'];v=q.reshape((6,)*n);marg=[]
    for i in range(n):marg.append(v.sum(tuple(j for j in range(n) if j!=i)))
    prod=np.prod(np.stack([m[g['states'][:,i]] for i,m in enumerate(marg)]),axis=0)
    top=[];omitted=[]
    order=np.lexsort((np.arange(len(q)),-q))
    for k in [8,32]:
        a=np.zeros_like(q);idx=order[:k];mass=q[idx].sum();a[idx]=q[idx]/mass;top.append(a);omitted.append(1-mass)
    return np.stack([q,prod,*top,np.ones_like(q)/len(q)]),np.array(omitted)

def readout(q,g):
    return np.stack([np.bincount(g['mapping'],weights=v,minlength=len(g['outcomes'])) for v in q])

def forecasts(q,g):
    result=[]
    for plan in range(2):
        v=q.copy();values=[]
        for t in range(4):
            v=step(v,np.zeros(g['n'],dtype=np.int64) if plan==0 else commands(g['n'],t),g)
            if t in [0,1,3]:values.append(readout(v,g))
        result.append(np.stack(values,axis=1))
    return np.stack(result,axis=1) # arm,plan,horizon,outcome

def summarize(z):
    f=z['forecasts'];tv=.5*abs(f-f[:,:,:1]).sum(-1) # case,origin,arm,plan,horizon
    state=.5*abs(z['approximations']-z['q'][:,:,None]).sum(-1)
    assert tv.min()>=0 and tv.max()<=1+ATOL
    assert np.max(tv-state[:,:,:,None,None])<=ATOL
    assert np.max(abs(state[:,:,2:4]-z['omitted']))<=ATOL
    # Order: seed then condition; seed blocks are independent, cases/queries are not.
    percase=tv.mean((1,3,4));percond=percase.reshape(16,4,5).mean(0)
    seedmeans=percase.reshape(16,4,5).mean(1)
    return dict(mean_tv=percase.mean(0).tolist(),per_condition_tv=percond.tolist(),
        per_seed_tv=seedmeans.tolist(),seed_standard_error=(seedmeans.std(0,ddof=1)/4).tolist(),
        per_plan_horizon_tv=tv.mean((0,1)).tolist(),mean_state_tv=state.mean((0,1)).tolist(),
        mean_omitted=z['omitted'].mean((0,1)).tolist(),max_omitted=z['omitted'].max((0,1)).tolist(),
        useful_conditions=[bool(x[1]>=.02 and x[3]>=.01) for x in percond],
        max_contraction_excess=float((tv-state[:,:,:,None,None]).max()))

def filter_history(y,p,g,gap,deadline,actions=None):
    n=g['n'];actions=np.array([commands(n,t) for t in range(16)]) if actions is None else actions
    q=np.zeros(6**n);q[np.ravel_multi_index(np.arange(n)*6//n,(6,)*n)]=1;history=[]
    for t in range(1,17):
        deadline();q=step(q,actions[t-1],g)
        if not(gap and 5<=t<=8):
            q*=likelihood(y[t-1],p,g);mass=q.sum();assert mass>0 and np.isfinite(mass);q/=mass
        history.append(q.copy())
    return np.array(history)


def evaluate_n(n,deadline,progress):
    g=geometry(n);records={k:[] for k in ['q','approximations','omitted','forecasts','observations','path','process_uniform','detection_uniform','case']}
    filter_seconds=0;query_seconds=0;compress_seconds=0
    for seed in SEEDS:
        path,noise,detect=physical_path(n,seed)
        for ci,(outside,inside,gap) in enumerate(CONDITIONS):
            p=np.full(6,outside);p[[2,3]]=inside;y=observations(path,detect,p)
            progress('filter_case',n=n,seed=seed,condition=ci)
            start=time.monotonic();history=filter_history(y,p,g,gap,deadline);filter_seconds+=time.monotonic()-start
            qs=[];aa=[];oo=[];ff=[]
            for t in ORIGINS:
                q=history[t-1];qs.append(q.copy());start=time.monotonic();a,o=approximations(q,g);compress_seconds+=time.monotonic()-start
                aa.append(a);oo.append(o);start=time.monotonic();ff.append(forecasts(a,g));query_seconds+=time.monotonic()-start
            for key,value in [('q',qs),('approximations',aa),('omitted',oo),('forecasts',ff),('observations',y),('path',path),('process_uniform',noise),('detection_uniform',detect),('case',[seed,ci])]:records[key].append(value)
    z={k:np.array(v) for k,v in records.items()};z['outcomes']=g['outcomes'];z['states']=g['states']
    for k,v in z.items():assert np.isfinite(v).all(),k
    for k in ['q','approximations','forecasts']:
        assert z[k].min()>=0 and z[k].max()<=1+ATOL and np.max(abs(z[k].sum(-1)-1))<=ATOL,k
    assert z['omitted'].min()>=-ATOL and z['omitted'].max()<=1+ATOL
    summary=summarize(z)
    summary.update(n=n,filter_seconds=filter_seconds,query_seconds=query_seconds,compression_seconds=compress_seconds,
        array_bytes=sum(v.nbytes for v in z.values()),logical_fp64_belief_bytes=6**n*8,
        geometry_bytes=sum(v.nbytes for v in g.values() if isinstance(v,np.ndarray)),
        product_probability_bytes=6*n*8,topK_weight_and_flat_index_bytes=[8*16,32*16])
    return z,summary
