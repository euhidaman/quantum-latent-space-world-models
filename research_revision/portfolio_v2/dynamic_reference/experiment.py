"""J9 own-recurrence producer; full causal data and retained states are saved."""
import time
import numpy as np
import model as m

ARMS=('exact','product','K8','K32','K128')

def query(q,states,g):
    no=len(g['outcomes']);n=g['n'];occ=np.zeros((5,2,2,no));ids=np.zeros((5,2,2,n,9))
    for plan in range(2):
        v=q.copy();mf=[m.project(q,n)]+[(w.copy(),f.copy()) for w,f in states]
        for h in range(1,5):
            u=np.zeros(n,dtype=int) if plan==0 else m.commands(n,h);v=m.dense_step(v,u,g)
            mf=[(w,m.factor_step(f,u,g)) if len(w) else (w,f) for w,f in mf]
            if h in [1,4]:
                j=0 if h==1 else 1;occ[0,plan,j],ids[0,plan,j]=m.read_dense(v,g)
                for a,(w,f) in enumerate(mf,1):
                    if len(w):occ[a,plan,j],ids[a,plan,j]=m.read_mixture(w,f,g)
    assert np.max(abs(ids[0]-ids[1]))<=m.TOL
    return occ,ids

def run_case(n,seed,ci,deadline,observations_override=None,stop_at=16):
    start=time.perf_counter();g=m.geometry(n);p=m.detector(ci);states,hu,pu,du=m.path(n,seed);y=m.observe(states,du,p)
    assert stop_at in [4,16]
    if observations_override is not None:
        assert stop_at==4 and observations_override.shape==(16,9)
        y=observations_override.copy()
    z=dict(path=states,heading_uniform=hu,process_uniform=pu,detection_uniform=du,observations=y,outcomes=g['outcomes'])
    q=m.expand(*m.initial(n));arms=[m.initial(n) for k in m.KS];meta=dict(n=n,seed=seed,condition=ci,steps=[],timing=dict(dense=0.,mixture=0.,query=0.),failures=[],retained_bytes=[])
    qs=[];forecasts=[];idf=[];valid=[]
    for t in range(1,stop_at+1):
        deadline();u=m.commands(n,t);begin=time.perf_counter();q=m.dense_step(q,u,g);q*=m.likelihood(y[t-1],p,g);ev=float(q.sum());assert np.isfinite(ev) and ev>0;q/=ev;m.probability(q);meta['timing']['dense']+=time.perf_counter()-begin
        step=dict(t=t,reference_evidence=ev,arms={})
        for a,k in enumerate(m.KS):
            w,f=arms[a]
            if not len(w):step['arms'][str(k)]=dict(previous_support_failure=True);continue
            begin=time.perf_counter();f=m.factor_step(f,u,g);new,trace,record=m.sensor(w,f,y[t-1],p,k);meta['timing']['mixture']+=time.perf_counter()-begin
            arms[a]=new;prefix=f't{t}_k{k}_'
            for name,v in dict(w=new[0],f=new[1],**trace).items():z[prefix+name]=v
            step['arms'][str(k)]=record
            meta['retained_bytes'].append(dict(t=t,k=k,numeric=sum(v.nbytes for v in new),index_metadata=8*len(new[0])+48))
            if record['support_failure']:meta['failures'].append(dict(t=t,k=k))
        meta['steps'].append(step)
        if t in m.ORIGINS:
            qs.append(q.copy());begin=time.perf_counter();o,i=query(q,arms,g);meta['timing']['query']+=time.perf_counter()-begin;forecasts.append(o);idf.append(i);valid.append([True,True,*[bool(len(w)) for w,f in arms]])
    z.update(q=np.stack(qs),forecasts=np.stack(forecasts),identity_forecasts=np.stack(idf),valid=np.array(valid,dtype=np.bool_))
    tv=.5*abs(z['forecasts']-z['forecasts'][:,:1]).sum(-1);itv=.5*abs(z['identity_forecasts']-z['identity_forecasts'][:,:1]).sum(-1).mean(-1)
    tv[~z['valid']]=1;itv[~z['valid']]=1;z.update(tv=tv,identity_tv=itv)
    meta.update(seconds=time.perf_counter()-start,array_bytes=sum(v.nbytes for v in z.values()),geometry_bytes=sum(v.nbytes for v in g.values() if isinstance(v,np.ndarray))+sum(t.nbytes for t in g['T'].values()),reference_belief_bytes=36**n*8,primary_per_arm=tv[:,:,1].mean((0,2)).tolist(),zero_per_arm=tv[:,:,0].mean((0,2)).tolist(),identity_per_arm=itv.mean((0,2,3)).tolist())
    assert meta['array_bytes']<= (2387840 if n==2 else 4696064)-256*1024
    for v in z.values():assert np.isfinite(v).all()
    return z,meta

def aggregate(rows,timing_only=False):
    if not timing_only:assert [(r['n'],r['seed'],r['condition']) for r in rows]==[(n,s,c) for n in [2,3] for s in m.SEEDS for c in [0,1]]
    by={}
    for n in [2,3]:
        by[str(n)]={}
        for ci in [0,1]:
            rr=[r for r in rows if r['n']==n and r['condition']==ci];v=np.array([r['primary_per_arm'] for r in rr]);assert v.shape==(16,5)
            ix=np.random.default_rng(75021).integers(0,16,(10000,16));boot=v[ix].mean(1)
            by[str(n)][str(ci)]=dict(coded_mean=v.mean(0).tolist(),coded_seed=v.tolist(),coded_bootstrap95=np.percentile(boot,[2.5,97.5],axis=0).T.tolist(),zero_mean=np.mean([r['zero_per_arm'] for r in rr],0).tolist(),identity_mean=np.mean([r['identity_per_arm'] for r in rr],0).tolist(),failures=[dict(seed=r['seed'],failures=r['failures']) for r in rr if r['failures']])
    x=by['3']['1'];no_failure=not any(f['k']==32 for r in rows if r['n']==3 and r['condition']==1 for f in r['failures'])
    ambiguity=bool(x['coded_mean'][1]>.02 and x['coded_bootstrap95'][1][0]>.01)
    memory=bool(no_failure and x['coded_mean'][3]>.01 and x['coded_bootstrap95'][3][0]>.005)
    return dict(by_condition=by,ambiguity_gate=ambiguity,memory_need_gate=memory,regime_admitted=ambiguity and memory,primary_k32_complete=no_failure,timing_only=timing_only)
