"""Prospective correctness and cost admission; no research-seed evaluation."""
import time,io,json,os
_LOG=None
def emit(record):
    _LOG.write(json.dumps(record,allow_nan=False)+"\n");_LOG.flush();os.fsync(_LOG.fileno())
import numpy as np
import torch
import refine,replay
from process import normalize,basis,tensor_svd,reconstruct,advance,sensor_likelihood,tree_project,forecasts,checks
from io_guard import main,OUT,deadline

def initial(p,n):
    rows=[tensor_svd(np.sqrt(x),n,2) for x in p]
    return [np.stack([row[k] for row in rows]) for k in range(n)]
def run():
    global _LOG
    _LOG=(OUT/'check_events.jsonl').open('x')
    emit(dict(event='begin_revision2'))
    torch.set_num_threads(1);rng=np.random.default_rng(180731)
    n=4;p=np.stack([normalize(rng.random(16)) for _ in range(2)])
    plans=refine.probe_plans(n,19,0,0);op=refine.query_operators(n,plans);other=replay.operators_from_forward(n,plans)
    err=float(np.max(abs(op-other)));emit(dict(event="operator",error=err));assert err<1e-12
    base=checks();cores=initial(p,n);ops=np.stack([op,op])
    gradient_error=0.;replay_error=0.;batch_error=0.;premises={}
    for mode in ('generic','predictive'):
        cs=[torch.tensor(x,dtype=torch.float64,requires_grad=True) for x in cores]
        def obj():
            h,q,_=refine.terms(cs,torch.tensor(p),torch.tensor(ops))
            return (h+0*q if mode=='generic' else q+.05*h).sum()
        loss=obj();grad=torch.autograd.grad(loss,cs)
        full=torch.sqrt(sum(g.reshape(2,-1).square().sum(1) for g in grad))
        minima=refine.amplitude(cs).detach().min(1).values
        premises[mode]=dict(full_initial_gradient_norm=full.numpy().tolist(),initial_signed_amplitude_min=minima.numpy().tolist())
        emit(dict(event='initializer_premises',mode=mode,**premises[mode]))
        for k in range(n):
            index=(0,)+(0,)*(cs[k].ndim-1);original=float(cs[k][index]);delta=1e-6
            with torch.no_grad():cs[k][index]=original+delta
            hi=float(obj())
            with torch.no_grad():cs[k][index]=original-delta
            lo=float(obj())
            with torch.no_grad():cs[k][index]=original
            error=abs((hi-lo)/(2*delta)-float(grad[k][index]));gradient_error=max(gradient_error,error)
            emit(dict(event='gradient',mode=mode,core=k,finite_difference=(hi-lo)/(2*delta),analytic=float(grad[k][index]),error=error))
        a=refine.run(cores,p,ops,mode);b=replay.run(cores,p,ops,mode)
        replay_error=max(replay_error,float(np.max(abs(a['q']-b['q']))),float(np.max(abs(a['curves']-b['curves']))))
        emit(dict(event='replay',mode=mode,q_error=float(np.max(abs(a['q']-b['q']))),curve_error=float(np.max(abs(a['curves']-b['curves']))),frozen_at=a['frozen_at'].tolist()))
        assert np.array_equal(a['frozen_at'],b['frozen_at'])
        replay_error=max(replay_error,float(np.max(abs(a['gradient_norms']-b['gradient_norms']))))
        repeat=refine.run(cores,p,ops,mode);assert np.array_equal(a['q'],repeat['q'])
        for i in range(2):
            solo=refine.run([x[i:i+1] for x in cores],p[i:i+1],ops[i:i+1],mode)
            error=float(np.max(abs(solo['q'][0]-a['q'][i])));batch_error=max(batch_error,error)
            emit(dict(event='batch_solo',mode=mode,case=i,error=error))
    # A fixed perturbed fixture exercises actual nonstationary updates for both losses.
    perturbed=[c+.01*rng.normal(size=c.shape) for c in cores]
    for mode in ('generic','predictive'):
        cs=[torch.tensor(x,dtype=torch.float64,requires_grad=True) for x in perturbed]
        def objective():
            h,q,_=refine.terms(cs,torch.tensor(p),torch.tensor(ops))
            return (h+0*q if mode=='generic' else q+.05*h).sum()
        grads=torch.autograd.grad(objective(),cs)
        norm=torch.sqrt(sum(g.reshape(2,-1).square().sum(1) for g in grads))
        emit(dict(event='perturbed_full_norm',mode=mode,norms=norm.numpy().tolist()))
        assert (norm>1e-6).all()
        for k in range(n):
            index=(0,)+(0,)*(cs[k].ndim-1);old=float(cs[k][index]);delta=1e-6
            with torch.no_grad():cs[k][index]=old+delta
            hi=float(objective())
            with torch.no_grad():cs[k][index]=old-delta
            lo=float(objective())
            with torch.no_grad():cs[k][index]=old
            error=abs((hi-lo)/(2*delta)-float(grads[k][index]));gradient_error=max(gradient_error,error)
            emit(dict(event='perturbed_gradient',mode=mode,core=k,error=error,analytic=float(grads[k][index]),finite_difference=(hi-lo)/(2*delta)))
        a=refine.run(perturbed,p,ops,mode);b=replay.run(perturbed,p,ops,mode)
        qe=float(np.max(abs(a['q']-b['q'])));ce=float(np.max(abs(a['curves']-b['curves'])))
        emit(dict(event='perturbed_replay',mode=mode,q_error=qe,curve_error=ce,frozen_at=a['frozen_at'].tolist()))
        assert (a['frozen_at']!=0).all() and np.array_equal(a['frozen_at'],b['frozen_at'])
        replay_error=max(replay_error,qe,ce,float(np.max(abs(a['gradient_norms']-b['gradient_norms']))))
    assert gradient_error<2e-6 and replay_error<1e-8 and batch_error<1e-10
    # Exercise refined filtering causal prefix and unavailable observations, both modes.
    acts=np.array([[0,1],[1,3],[0,2],[2,3]]);ys=[0,1,1,0];mask=[True,False,True,True]
    def path(ys,actions,mode):
        q=p[0].copy();rows=[];_,bits=basis(4)
        for t,action in enumerate(actions):
            q=normalize(advance(q,4,action,.8)*sensor_likelihood(bits,action,t,ys[t],mask[t]))
            probes=refine.query_operators(4,refine.probe_plans(4,23,0,t))[None]
            q=refine.run(initial(q[None],4),q[None],probes,mode)['q'][0];rows.append(q)
        return np.array(rows)
    for mode in ('generic','predictive'):
        a=path(ys,acts,mode);changed=ys.copy();changed[1]^=1
        assert np.array_equal(a,path(changed,acts,mode))
        ca=acts.copy();ca[3]=[0,3];assert np.array_equal(a[:3],path(ys,ca,mode)[:3])
    emit(dict(event='causal_checks_passed'));deadline()
    # Full representative batch; excluded from all research data and selection.
    n=8;batch=24;p=np.stack([normalize(rng.random(256)) for _ in range(batch)])
    start=time.monotonic();cores=initial(p,n);svd_seconds=time.monotonic()-start
    plans=[refine.probe_plans(n,19001,i,0) for i in range(batch)]
    start=time.monotonic();ops=np.stack([refine.query_operators(n,x) for x in plans]);query_seconds=time.monotonic()-start
    start=time.monotonic();aops=np.stack([replay.operators_from_forward(n,x) for x in plans]);audit_query_seconds=time.monotonic()-start
    operator_error=float(np.max(abs(ops-aops)));emit(dict(event="profile_operators",error=operator_error,producer_seconds=query_seconds,audit_seconds=audit_query_seconds));assert operator_error<1e-12
    timings={};replay_timings={};retained={}
    for mode in ('generic','predictive'):
        a=refine.run(cores,p,ops,mode);b=replay.run(cores,p,aops,mode)
        timings[mode]=a['elapsed_seconds'];replay_timings[mode]=b['elapsed_seconds']
        replay_error=max(replay_error,float(np.max(abs(a['q']-b['q']))),float(np.max(abs(a['curves']-b['curves']))))
        retained[mode]=a
        emit(dict(event='profile_refinement',mode=mode,producer_seconds=a['elapsed_seconds'],audit_seconds=b['elapsed_seconds'],replay_max=replay_error))
        assert np.array_equal(a['frozen_at'],b['frozen_at'])
    assert replay_error<1e-8
    start=time.monotonic();_,bits=basis(n)
    for q in p:
        for rank in (2,4):tensor_svd(np.sqrt(q),n,rank)
        tree_project(q,n,bits)
        for _ in range(6):forecasts(q,n,np.array([(0,7)]*28),8,.8,bits)
    reference_seconds=time.monotonic()-start
    # Representative full-study-sized uncompressed save/reload (same producer format).
    arrays={'targets':np.tile(p[None],(24,1,1)), 'operators_dummy':np.zeros((24,24,256))}
    for mode,a in retained.items():
        arrays[mode+'_q']=np.tile(a['q'][None],(24,1,1));arrays[mode+'_curves']=np.tile(a['curves'][None],(24,1,1,1))
        for k,c in enumerate(a['cores']):arrays[mode+'_core_'+str(k)]=np.tile(c[None],(48,1,1,1,1))
    start=time.monotonic();path=OUT/'profile_serialization.npz'
    with path.open('xb') as f:np.savez(f,**arrays)
    with np.load(path,allow_pickle=False) as f:
        for k,v in arrays.items():assert np.array_equal(f[k],v)
    serialization_seconds=time.monotonic()-start
    # 24steps, two arm SVDs, both query builders, full representative references.
    producer_estimate=2*24*(sum(timings.values())+query_seconds+2*svd_seconds+reference_seconds)+2*serialization_seconds+15
    audit_estimate=2*24*(sum(replay_timings.values())+audit_query_seconds+2*svd_seconds+reference_seconds)+2*serialization_seconds+15
    profile=dict(batch=batch,n=n,steps=32,svd_seconds=svd_seconds,query_seconds=query_seconds,audit_query_seconds=audit_query_seconds,producer_refinement_seconds=timings,audit_refinement_seconds=replay_timings,reference_seconds=reference_seconds,serialization_seconds=serialization_seconds,serialization_bytes=path.stat().st_size,producer_projected_seconds=producer_estimate,audit_projected_seconds=audit_estimate,admission=producer_estimate<240 and audit_estimate<240)
    emit(dict(event='profile_complete',profile=profile));_LOG.close()
    return dict(initializer_premises=premises,checks=base,gradient_max=gradient_error,replay_max=replay_error,batch_max=batch_error,operator_max=max(err,operator_error),refined_causal_prefix=True,refined_mask_invariance=True,repeatability=True,profile=profile)
if __name__=='__main__':main(run)
