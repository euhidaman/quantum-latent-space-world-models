"""Read-only saved-output audit failure isolation; no producer fitting."""
"""Independent saved-output replay; does not import producer/process/refine."""
import hashlib,time
import numpy as np
import scipy.linalg
import torch
import replay
from audit_process import transition,density,forecast,kl,tree_audit
from io_guard import main,deadline,validate_target,sha,OUT
import json,os
_LOG=None
def emit(x):
    _LOG.write(json.dumps(x,allow_nan=False)+"\n");_LOG.flush();os.fsync(_LOG.fileno())
def measure(label,difference,**where):
    difference=np.asarray(difference);index=np.unravel_index(np.argmax(abs(difference)),difference.shape)
    error=float(np.max(abs(difference)))
    emit(dict(event="comparison",label=label,maximum=error,index=[int(x) for x in index],signed=float(difference[index]),**where));return error
ARMS=['oracle','root2','root4','tree','generic','predictive']
CASES=[(s,e,g) for s in (3109,5209,7307) for e in range(4) for g in (0,8)]

def verify_svd(native,cores):
    rest=np.sqrt(native);left=1;worst=0.
    for core in cores[:-1]:
        mat=rest.reshape(left*2,-1);u=core.reshape(left*2,-1);rank=u.shape[1]
        assert np.max(abs(u.T@u-np.eye(rank)))<1e-9
        singular=scipy.linalg.svdvals(mat);nextrest=u.T@mat
        worst=max(worst,abs(float(np.sum(nextrest**2)-np.sum(singular[:rank]**2))))
        rest=nextrest;left=rank
    worst=max(worst,float(np.max(abs(rest.reshape(cores[-1].shape)-cores[-1]))))
    assert worst<1e-9
    return worst

def run():
    global _LOG
    _LOG=(OUT/"audit_diagnostic_events.jsonl").open("x")
    emit(dict(event="begin",purpose="unchanged tolerance failure isolation; no research rerun"))
    torch.set_num_threads(1);pm,pr=validate_target();assert pr['task']=='produce'
    ap=pr['artifact'];assert sha(ap['path'])==ap['sha256']
    from pathlib import Path
    assert Path(ap['path']).parent==Path(pm['output_directory'])
    assert {x['path'] for x in pr['created_files']}=={ap['path'],str(Path(pm['output_directory'])/'dependencies.json')}
    with np.load(ap['path'],allow_pickle=False) as f:d={k:f[k] for k in f.files}
    keys={'case_ids','prior','actions','latent','observed','mask','probe_plans'}
    keys|={a+s for a in ARMS for s in ('_posterior','_forecast')}
    keys|={a+'_core_'+str(k) for a in ('root2','root4') for k in range(8)}
    keys|={'tree_'+s for s in ('parents','root','conditionals')}
    keys|={a+s for a in ('generic','predictive') for s in ('_pre','_curves','_best_step','_gradient_norms','_frozen_at')}
    keys|={a+'_'+s+'_'+str(k) for a in ('generic','predictive') for s in ('initial','best') for k in range(8)}
    assert set(d)==keys and pr['array_shapes']=={k:list(v.shape) for k,v in d.items()}
    shapes={'case_ids':(24,3),'prior':(256,),'actions':(24,28,2),'latent':(24,24),'observed':(24,24),'mask':(24,24),'probe_plans':(24,24,2,4,2),'tree_parents':(24,24,8),'tree_root':(24,24,2),'tree_conditionals':(24,24,7,2,2)}
    integer_keys={'case_ids','actions','latent','observed','probe_plans','generic_best_step','predictive_best_step','generic_frozen_at','predictive_frozen_at'}
    for a in ARMS:
        shapes[a+'_posterior']=(24,24,256);shapes[a+'_forecast']=(24,12,2,28,4)
        if a in ('oracle','tree'):continue
        rank=4 if a=='root4' else 2
        bonds=[1]+[min(rank,2**k,2**(8-k)) for k in range(1,8)]+[1]
        labels=('core',) if a in ('root2','root4') else ('initial','best')
        for label in labels:
            for k in range(8):shapes[a+'_'+label+'_'+str(k)]=(24,24,bonds[k],2,bonds[k+1])
        if a in ('generic','predictive'):
            shapes[a+'_pre']=(24,24,256);shapes[a+'_curves']=(24,24,33,3);shapes[a+'_best_step']=(24,24);shapes[a+'_gradient_norms']=(24,24,32);shapes[a+'_frozen_at']=(24,24)
            assert ((d[a+'_frozen_at']>=-1)&(d[a+'_frozen_at']<32)).all()
            assert ((d[a+'_best_step']>=0)&(d[a+'_best_step']<=32)).all()
    assert set(shapes)==keys
    for key,value in d.items():
        assert value.shape==shapes[key]
        dtype=np.int64 if key in integer_keys else np.int16 if key=='tree_parents' else np.bool_ if key=='mask' else np.float64
        assert value.dtype==dtype,(key,str(value.dtype))
    expected_storage={}
    for a in ARMS:
        if a=='oracle':v=dict(coefficients=256,factor_bytes=2048,topology_bytes=0)
        elif a=='tree':v=dict(coefficients=30,factor_bytes=240,topology_bytes=16,independent_continuous_parameters=15)
        else:
            prefix='core' if a in ('root2','root4') else 'best'
            count=sum(d[a+'_'+prefix+'_'+str(k)][0,0].size for k in range(8))
            v=dict(coefficients=count,factor_bytes=count*8,topology_bytes=0)
        v['dense_posterior_bytes']=2048;expected_storage[a]=v
    assert pr['storage']==expected_storage
    assert pr['workspace']['shared_query_operator_batch_bytes']==24*256*28*4*8
    assert pr['workspace']['optimizer_minimum_parameter_gradient_two_moment_bytes_per_case']==4*56*8

    assert sum(v.nbytes for v in d.values())==pr['raw_array_bytes'] and all(np.isfinite(v).all() for v in d.values())
    assert np.array_equal(d['case_ids'],CASES) and len(pr['cases'])==24
    n=8;idx=np.arange(256);bits=np.array([[(x//2**(7-j))%2 for j in range(8)] for x in idx]);mu=.2+.6*np.arange(8)/7;prior=np.prod(np.where(bits,mu,1-mu),axis=1)
    assert np.max(abs(prior-d['prior']))<1e-14
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    paired={}
    for row,(s,e,g) in enumerate(CASES):
        rng=np.random.default_rng(s+800000+e);acts=np.array([edges[int(x*len(edges))] for x in rng.random(28)]);x=int(rng.choice(idx,p=prior));xs=[];ys=[]
        for t in range(24):
            i,j=acts[t]
            if rng.random()<.8:x=x^(((x//2**(7-i))%2)*2**(7-j))
            for bit in range(8):
                if rng.random()<.03:x=x^2**bit
            y=(x//2**(7-i))%2
            if t%2:y=y^((x//2**(7-j))%2)
            y=y^int(rng.random()<.1);xs.append(x);ys.append(y)
        assert np.array_equal(acts,d['actions'][row]) and np.array_equal(xs,d['latent'][row]) and np.array_equal(ys,d['observed'][row])
        assert np.array_equal(d['mask'][row],[not(g==8 and 8<=t<16) for t in range(24)])
        rh=hashlib.sha256(acts.tobytes()+np.array(xs).tobytes()+np.array(ys).tobytes()).hexdigest();rr=pr['cases'][row]
        assert (rr['seed'],rr['episode'],rr['gap'])==(s,e,g) and rh==rr['trajectory_sha256']
        if (s,e) in paired:assert paired[s,e]==rh
        paired[s,e]=rh
    assert len(paired)==12
    for a in ARMS:
        assert d[a+'_posterior'].shape==(24,24,256) and d[a+'_forecast'].shape==(24,12,2,28,4)
        assert d[a+'_posterior'].min()>=0 and np.max(abs(d[a+'_posterior'].sum(-1)-1))<1e-10
    previous={a:np.tile(prior,(24,1)) for a in ARMS};maxreplay=0.;maxsvd=0.;maxmetric=0.;best_step_disagreements=0;replay_times={a:0. for a in ('generic','predictive')};operator_seconds=0.
    for t in range(24):
        deadline();start=time.monotonic();operators=[]
        for row,(s,e,g) in enumerate(CASES):
            rng=np.random.default_rng(90000000+100000*s+1000*e+t);plans=np.array([[edges[int(x*len(edges))] for x in plan] for plan in rng.random((2,4))]);assert np.array_equal(plans,d['probe_plans'][t,row]);operators.append(replay.operators_from_forward(n,plans))
        operators=np.stack(operators);operator_seconds+=time.monotonic()-start
        for a in ARMS:
            target=[]
            for row in range(24):
                i,j=d['actions'][row,t];sensor=bits[:,i] if t%2==0 else bits[:,i]^bits[:,j];like=np.where(sensor==d['observed'][row,t],.9,.1) if d['mask'][row,t] else np.ones(256)
                p=transition(previous[a][row],8,(i,j),.8)*like;p/=p.sum();target.append(p)
            target=np.stack(target)
            if a=='oracle':expected=target
            elif a in ('root2','root4'):
                expected=[]
                for row in range(24):
                    cores=[d[a+'_core_'+str(k)][t,row] for k in range(8)];maxsvd=max(maxsvd,verify_svd(target[row],cores));amp=density(cores);q=amp**2;q/=q.sum();expected.append(q)
                expected=np.stack(expected)
            elif a=='tree':
                expected=np.stack([tree_audit(target[row],8,bits,d['tree_parents'][t,row],d['tree_root'][t,row],d['tree_conditionals'][t,row])[0] for row in range(24)])
            else:
                maxreplay=max(maxreplay,measure("preprojection",target-d[a+'_pre'][t],arm=a,t=t));initial=[d[a+'_initial_'+str(k)][t] for k in range(8)]
                for row in range(24):maxsvd=max(maxsvd,verify_svd(target[row],[c[row] for c in initial]))
                result=replay.run(initial,target,operators,a);replay_times[a]+=result['elapsed_seconds'];expected=result['q']
                assert np.array_equal(result['frozen_at'],d[a+'_frozen_at'][t])
                maxreplay=max(maxreplay,measure("gradient_norms",result['gradient_norms']-d[a+'_gradient_norms'][t],arm=a,t=t))
                for row,freeze in enumerate(result['frozen_at']):
                    if freeze>=0:
                        assert d[a+'_gradient_norms'][t,row,freeze]<=1e-12
                        assert np.max(abs(d[a+'_curves'][t,row,freeze:]-d[a+'_curves'][t,row,freeze]))<1e-12
                curves=d[a+'_curves'][t];assert curves.shape==(24,33,3)
                maxreplay=max(maxreplay,measure("candidate_curves",curves-result['curves'],arm=a,t=t))
                best=np.zeros(24,dtype=int);value=curves[:,0,0].copy()
                for step in range(1,33):
                    take=curves[:,step,0]<value-1e-14;value[take]=curves[take,step,0];best[take]=step
                assert np.array_equal(best,d[a+'_best_step'][t]);best_step_disagreements+=int(np.count_nonzero(best!=result['best_step']))
                bestcores=[d[a+'_best_'+str(k)][t] for k in range(8)]
                h,risk,q=replay.objectives([torch.tensor(c) for c in bestcores],torch.tensor(target),torch.tensor(operators))
                val=h if a=='generic' else risk+.05*h
                maxreplay=max(maxreplay,measure("selected_density_manual_vs_saved",q.numpy()-expected,arm=a,t=t),measure("saved_selected_objective",val.numpy()-value,arm=a,t=t))
                # Best saved state must attain its saved selected curve value.
                expected=q.numpy()
            maxreplay=max(maxreplay,measure("posterior",expected-d[a+'_posterior'][:,t],arm=a,t=t));previous[a]=d[a+'_posterior'][:,t].copy()
        print(f'audit_step={t} complete',flush=True)
    held=[k for k,(i,j) in enumerate(edges) if j!=i+1];adj=[k for k,(i,j) in enumerate(edges) if j==i+1]
    for row in range(24):
        deadline()
        for a in ARMS:
            post=d[a+'_posterior'][row];f=np.array([forecast(post[t],8,d['actions'][row],t,.8) for t in range(8,20)]);maxreplay=max(maxreplay,measure("forecast",f-d[a+'_forecast'][row],arm=a,row=row))
            if a=='oracle':continue
            k=kl(d['oracle_forecast'][row],f);p=d['oracle_posterior'][row]
            values=dict(primary_kl=float(k[:,:,held].mean()),primary_horizon_kl=k[:,:,held].mean(axis=(0,2)),primary_per_origin=k[:,:,held].mean(axis=(1,2)),adjacent_kl=float(k[:,:,adj].mean()),all_pair_kl=float(k.mean()),posterior_tv=float((.5*abs(p-post).sum(-1)).mean()),posterior_hellinger=float(np.sqrt(.5*((np.sqrt(p)-np.sqrt(post))**2).sum(-1)).mean()),joint_kl=float(kl(p,post).mean()))
            for key,value in values.items():maxmetric=max(maxmetric,measure("metric_"+key,np.asarray(value)-pr['cases'][row]['metrics'][a][key],arm=a,row=row))
    emit(dict(event="summary",maxreplay=maxreplay,maxmetric=maxmetric,maxsvd=maxsvd,best_step_disagreements=best_step_disagreements))
    _LOG.close()
    return dict(max_replay=maxreplay,max_metric=maxmetric,max_svd=maxsvd,best_step_disagreements=best_step_disagreements,correctness_gate_passed=maxreplay<1e-8 and maxmetric<1e-8,scope="diagnostic completed, not acceptance; numerical tolerances unchanged")
if __name__=='__main__':main(run)
