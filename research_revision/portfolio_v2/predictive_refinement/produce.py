"""J2d causal local compression; all research numerics under Slurm."""
import time
import numpy as np
import torch
import refine
from process import basis,normalize,advance,sensor_likelihood,tensor_svd,project,tree_project,forecasts,score
from io_guard import main,deadline,validate_target,OUT,sha
ARMS=['oracle','root2','root4','tree','generic','predictive']
CASES=[(s,e,g) for s in (3109,5209,7307) for e in range(4) for g in (0,8)]

def data():
    n=8;idx,bits=basis(n);mu=.2+.6*np.arange(n)/(n-1);prior=np.prod(np.where(bits,mu,1-mu),axis=1)
    edges=np.array([(i,j) for i in range(n) for j in range(i+1,n)])
    actions=[];latent=[];observed=[];masks=[]
    for seed,episode,gap in CASES:
        rng=np.random.default_rng(seed+100000*n+episode)
        acts=edges[np.floor(rng.random(28)*len(edges)).astype(int)];x=int(rng.choice(idx,p=prior));xs=[];ys=[]
        for t in range(24):
            i,j=map(int,acts[t])
            if rng.random()<.8:x^=((x>>(n-1-i))&1)<<(n-1-j)
            for b in range(n):
                if rng.random()<.03:x^=1<<b
            y=(x>>(n-1-i))&1
            if t%2:y^=(x>>(n-1-j))&1
            y^=int(rng.random()<.1);xs.append(x);ys.append(y)
        actions.append(acts);latent.append(xs);observed.append(ys);masks.append([not(gap and 8<=t<16) for t in range(24)])
    return dict(case_ids=np.array(CASES),prior=prior,actions=np.array(actions),latent=np.array(latent),observed=np.array(observed),mask=np.array(masks,dtype=bool))

def run():
    torch.set_num_threads(1);_,pr=validate_target();assert pr['task']=='checks_repaired' and pr['profile']['admission']
    arrays=data();n=8;b=len(CASES);_,bits=basis(n);native={a:np.tile(arrays['prior'],(b,1)) for a in ARMS}
    saved={a:[] for a in ARMS};timing={a:dict(propagation_seconds=0.,compression_seconds=0.,forecast_seconds=0.) for a in ARMS};query_seconds=0.;operator_seconds=[]
    temporary={};plans_saved=[]
    def push(key,v):temporary.setdefault(key,[]).append(np.array(v,copy=True))
    for t in range(24):
        deadline();plans=np.stack([refine.probe_plans(n,s,e,t) for s,e,g in CASES]);plans_saved.append(plans)
        start=time.monotonic();ops=np.stack([refine.query_operators(n,p) for p in plans]);dt=time.monotonic()-start;query_seconds+=dt;operator_seconds.append(dt)
        for a in ARMS:
            start=time.monotonic();pre=np.stack([normalize(advance(native[a][i],n,arrays['actions'][i,t],.8)*sensor_likelihood(bits,arrays['actions'][i,t],t,arrays['observed'][i,t],arrays['mask'][i,t])) for i in range(b)])
            timing[a]['propagation_seconds']+=time.monotonic()-start;start=time.monotonic()
            if a=='oracle':q=pre
            elif a in ('root2','root4'):
                vals=[project(p,n,a,bits) for p in pre];q=np.stack([x[0] for x in vals])
                for k in range(n):push(a+'_core_'+str(k),np.stack([x[1][k] for x in vals]))
            elif a=='tree':
                vals=[tree_project(p,n,bits) for p in pre];q=np.stack([x[0] for x in vals])
                for j,key in enumerate(('parents','root','conditionals')):push('tree_'+key,np.stack([x[1][j] for x in vals]))
            else:
                initial=[tensor_svd(np.sqrt(p),n,2) for p in pre];initial=[np.stack([row[k] for row in initial]) for k in range(n)]
                fitted=refine.run(initial,pre,ops,a);q=fitted['q'];push(a+'_pre',pre);push(a+'_curves',fitted['curves']);push(a+'_best_step',fitted['best_step']);push(a+'_gradient_norms',fitted['gradient_norms']);push(a+'_frozen_at',fitted['frozen_at'])
                for k in range(n):push(a+'_initial_'+str(k),initial[k]);push(a+'_best_'+str(k),fitted['cores'][k])
            timing[a]['compression_seconds']+=time.monotonic()-start
            assert np.isfinite(q).all() and q.min()>=0 and np.max(abs(q.sum(1)-1))<1e-10
            native[a]=q;saved[a].append(q.copy())
        print(f'step={t} complete',flush=True)
    arrays.update({k:np.stack(v) for k,v in temporary.items()});arrays['probe_plans']=np.stack(plans_saved)
    for a in ARMS:
        deadline();arrays[a+'_posterior']=np.stack(saved[a],axis=1);start=time.monotonic()
        arrays[a+'_forecast']=np.array([[forecasts(arrays[a+'_posterior'][i,t],n,arrays['actions'][i],t,.8,bits) for t in range(8,20)] for i in range(b)])
        timing[a]['forecast_seconds']=time.monotonic()-start
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)];held=[k for k,(i,j) in enumerate(pairs) if j!=i+1];adj=[k for k,(i,j) in enumerate(pairs) if j==i+1]
    rows=[]
    for i,(s,e,g) in enumerate(CASES):
        metrics={}
        for a in ARMS[1:]:
            losses=score(arrays['oracle_forecast'][i],arrays[a+'_forecast'][i]);p=arrays['oracle_posterior'][i];q=arrays[a+'_posterior'][i]
            metrics[a]=dict(primary_kl=float(losses[:,:,held].mean()),primary_horizon_kl=losses[:,:,held].mean(axis=(0,2)).tolist(),primary_per_origin=losses[:,:,held].mean(axis=(1,2)).tolist(),adjacent_kl=float(losses[:,:,adj].mean()),all_pair_kl=float(losses.mean()),posterior_tv=float((.5*abs(p-q).sum(-1)).mean()),posterior_hellinger=float(np.sqrt(.5*((np.sqrt(p)-np.sqrt(q))**2).sum(-1)).mean()),joint_kl=float(score(p,q).mean()))
        import hashlib
        th=hashlib.sha256(arrays['actions'][i].tobytes()+arrays['latent'][i].tobytes()+arrays['observed'][i].tobytes()).hexdigest()
        rows.append(dict(seed=s,episode=e,gap=g,trajectory_sha256=th,metrics=metrics))
    assert all(np.isfinite(x).all() for x in arrays.values());raw=sum(x.nbytes for x in arrays.values());assert raw<190*1024**2
    deadline();start=time.monotonic();path=OUT/'predictions.npz'
    with path.open('xb') as f:np.savez(f,**arrays)
    assert path.stat().st_size<200*1024**2
    storage={}
    for arm in ARMS:
        if arm=='oracle':storage[arm]=dict(coefficients=256,factor_bytes=2048,topology_bytes=0)
        elif arm=='tree':storage[arm]=dict(coefficients=30,factor_bytes=240,topology_bytes=16,independent_continuous_parameters=15)
        else:
            rank=4 if arm=='root4' else 2
            bonds=[1]+[min(rank,2**k,2**(8-k)) for k in range(1,8)]+[1]
            count=sum(bonds[k]*2*bonds[k+1] for k in range(8))
            storage[arm]=dict(coefficients=count,factor_bytes=8*count,topology_bytes=0)
        storage[arm]['dense_posterior_bytes']=2048
    return dict(cases=rows,independent_units=12,paired_mask_cases=24,timing=timing,shared_query_seconds=query_seconds,operator_step_seconds=operator_seconds,serialization_seconds=time.monotonic()-start,raw_array_bytes=raw,artifact=dict(path=str(path),sha256=sha(path)),array_shapes={k:list(v.shape) for k,v in arrays.items()},storage=storage,workspace=dict(shared_query_operator_batch_bytes=24*256*28*4*8,retained_visual_context_bytes=0,optimizer_minimum_parameter_gradient_two_moment_bytes_per_case=4*56*8,additional_initial_best_and_autograd_buffers_not_in_minimum=True),limitations=['known dynamics and sensors; dense256state workspace','development synthetic process; no natural visual or planning evidence','generic uses zero-weight query graph; runtime is controlled work, not optimized H-only baseline'])
if __name__=='__main__':main(run)
