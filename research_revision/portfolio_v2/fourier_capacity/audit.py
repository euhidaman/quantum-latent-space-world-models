"""Independent dual certificate and source regeneration; no producer imports."""
import json
from pathlib import Path
import os
import numpy as np
import process as p
from runtime import OUT, main, target, sha, deadline, progress


def work():
    m,r=target();assert r['task']=='produce'
    with np.load(m['output_directory']+'/bounds.npz',allow_pickle=False) as z:
        saved={k:z[k] for k in z.files}
    summary=json.loads(open(m['output_directory']+'/summary.json').read())
    # Producer target is accepted F3 checks, bound in its immutable manifest.
    refs=m['target']
    cm_path=refs['manifest']['path'];cp=Path(cm_path)
    assert cp.resolve()==cp and cp.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
    assert sha(cm_path)==refs['manifest']['sha256']
    cm=json.loads(open(cm_path).read());data_path=cm['output_directory']+'/data.npz'
    dp=Path(data_path)
    assert dp.resolve()==dp and dp.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and dp.stat().st_uid==os.getuid()
    assert cm['task']=='checks'
    assert sha(data_path)==r['data_sha256']==summary['data_sha256']
    with np.load(data_path,allow_pickle=False) as z:
        original={k:z[k] for k in ('train_reference','train_condition','transition','emission','train_queries')}
    x=original
    shapes={'train_reference':(256,25,256),'train_condition':(256,),
            'transition':(3,256,256),'emission':(4,17,256),'train_queries':(4,4,17,256)}
    for key,shape in shapes.items():
        a=x[key]
        assert a.shape==shape and a.dtype==(np.int64 if key=='train_condition' else np.float64),(key,a.shape,str(a.dtype))
        assert np.isfinite(a).all(),key
        if key=='train_condition':
            assert a.min()==0 and a.max()==3 and np.array_equal(np.bincount(a),[64]*4)
        else:
            assert a.min()>=0,key
            axis=-1 if key=='train_reference' else -2
            assert abs(a.sum(axis)-1).max()<1e-12,key
    progress("source_regeneration")
    t,e=p.operators();data=p.generate('train');ref=p.filter_grid(data,t,e);ops=p.query_operators(t,e,True);ci=data['condition']
    regenerated={'train_reference':ref,'train_condition':ci,'transition':t,'emission':e,'train_queries':ops}
    for key,value in regenerated.items():
        assert value.shape==original[key].shape and value.dtype==original[key].dtype and np.isfinite(value).all(),key
    maxregen=max(float(np.max(abs(a-original[k]))) for k,a in
                 [('train_reference',ref),('train_condition',ci),('transition',t),('emission',e),('train_queries',ops)])
    progress("regeneration_max", error=maxregen)
    assert maxregen<=1e-12
    intervals=[(start,stop) for start in range(17) for stop in range(start+1,18) if stop-start<17]
    assert saved['intervals'].shape==(152,2) and saved['intervals'].dtype==np.int64
    assert saved['condition'].shape==(256,) and saved['condition'].dtype==np.int64
    assert np.array_equal(saved['intervals'],intervals) and len(intervals)==152
    assert np.array_equal(saved['condition'],ci)
    target_f=np.empty((256,25,4,17))
    for n in range(256):
        for k in range(4):target_f[n,:,k]=ref[n]@ops[ci[n],k].T
    errors={}
    def compare(key,value,tolerance=1e-10):
        s=saved[key];assert s.shape==value.shape and s.dtype==value.dtype
        assert np.isfinite(s).all() and np.isfinite(value).all();err=float(np.max(abs(s-value)));progress('saved_replay',key=key,max_error=err)
        assert err<=tolerance,(key,err);errors[key]=err
    compare('reference_forecasts',target_f)
    groups=[]
    expected={'intervals','condition','reference_forecasts'}
    for degree in (3,6):
        progress("bandwidth", degree=degree)
        low=1e-8/256;upper=(1-1e-8)*(2*degree+1)/256+low;cap=upper-low;rem=1-256*low
        hi=np.empty((4,4,152));lo=hi.copy();lamhi=hi.copy();lamneg=hi.copy()
        for cnd in range(4):
            for k in range(4):
                for j,(a,b) in enumerate(intervals):
                    w=ops[cnd,k,a:b].sum(0)
                    for sign,values,lambdas in [(1,hi,lamhi),(-1,lo,lamneg)]:
                        v=sign*w
                        # Dual upper bound, no primal greedy routine imported.
                        pivot=np.partition(v,256-1-int(rem/cap))[256-1-int(rem/cap)]
                        opt=low*v.sum()+pivot*rem+cap*np.maximum(v-pivot,0).sum()
                        values[cnd,k,j]=sign*opt;lambdas[cnd,k,j]=pivot
        raw=np.full((256,25,4),-np.inf);selected_event=np.zeros((256,25,4),dtype=np.int64)
        for n in range(256):
            for j,(a,b) in enumerate(intervals):
                ev=target_f[n,:,:,a:b].sum(-1)
                v=np.maximum(ev-hi[ci[n],:,j],lo[ci[n],:,j]-ev)
                changed=v>raw[n]
                selected_event[n][changed]=j
                raw[n]=np.maximum(raw[n],v)
        bound=np.maximum(0,raw-1e-10)
        # Independent constructive closest box distribution.
        box=np.clip(ref,low,upper);delta=1-box.sum(-1,keepdims=True)
        slack=np.where(delta>=0,upper-box,box-low)
        qbox=box+delta*slack/slack.sum(-1,keepdims=True)
        progress("closest_box", mass_error=float(abs(qbox.sum(-1)-1).max()),minimum=float(qbox.min()),maximum=float(qbox.max()))
        assert abs(qbox.sum(-1)-1).max()<1e-12 and qbox.min()>=low-1e-12 and qbox.max()<=upper+1e-12
        state=np.maximum(0,.5*abs(ref-qbox).sum(-1)-1e-10)
        # Direct cosine/sine coefficient calculation rather than producer project/decode.
        angle=(np.arange(256)+.5)*2*np.pi/256
        basis=np.stack([np.sqrt(2)*fun(k*angle) for k in range(1,degree+1) for fun in (np.cos,np.sin)],axis=1)
        root=np.sqrt(ref);coeff=np.einsum('ntj,jk->ntk',root,basis)/root.sum(-1,keepdims=True)
        amplitude=1+np.einsum('ntk,jk->ntj',coeff,basis);q=amplitude**2;q=q/q.sum(-1,keepdims=True)*(1-1e-8)+1e-8/256
        assert np.isfinite(q).all()
        progress("projection_box", minimum=float(q.min()),maximum=float(q.max()),mass_error=float(abs(q.sum(-1)-1).max()))
        assert abs(q.sum(-1)-1).max()<1e-12 and q.min()>=low-1e-12 and q.max()<=upper+1e-12
        forecasts=np.empty_like(target_f)
        for n in range(256):
            for k in range(4):forecasts[n,:,k]=q[n]@ops[ci[n],k].T
        state_tv=.5*abs(ref-q).sum(-1);tv=.5*abs(target_f-forecasts).sum(-1)
        assert np.isfinite(forecasts).all() and forecasts.min()>0 and target_f.min()>0
        assert abs(forecasts.sum(-1)-1).max()<1e-12
        kl=(target_f*(np.log(target_f)-np.log(forecasts))).sum(-1)
        progress("bound_witness",state_slack=float(np.min(state_tv-state)),tv_slack=float(np.min(tv-bound)),kl_slack=float(np.min(kl-2*bound**2)))
        assert np.min(state_tv-state)>=-1e-9 and np.min(tv-bound)>=-1e-9 and np.min(kl-2*bound**2)>=-1e-9
        for key,value in dict(selected_event=selected_event,state_tv_lower=state,forecast_tv_lower=bound,forecast_kl_lower=2*bound**2,
                coefficients=coeff,projected_forecasts=forecasts,projected_state_tv=state_tv,
                projected_tv=tv,projected_kl=kl,event_upper=hi,event_lower=lo,
                upper_lambda=lamhi,negative_lambda=lamneg).items():
            full=f'K{degree}_{key}';expected.add(full)
            if key=='selected_event':
                ids=saved[full];assert ids.shape==value.shape and ids.dtype==np.int64 and ids.min()>=0 and ids.max()<152
                for n in range(256):
                    for t0 in range(25):
                        for k0 in range(4):
                            j=int(ids[n,t0,k0]);a,b=intervals[j];ev=target_f[n,t0,k0,a:b].sum()
                            v=max(ev-hi[ci[n],k0,j],lo[ci[n],k0,j]-ev)
                            assert abs(v-raw[n,t0,k0])<1e-10
                errors[full]=0.0
            else:compare(full,value)
        for cnd in range(4):
            ix=ci==cnd
            groups.append(dict(degree=degree,condition=cnd,trajectories=int(ix.sum()),
                state_tv_floor=float(state[ix,4:].mean()),forecast_tv_floor=float(bound[ix,4:].mean()),
                forecast_kl_floor=float((2*bound[ix,4:]**2).mean()),projection_kl=float(kl[ix,4:].mean()),
                reference_peak_over_cap=float((ref[ix].max(-1)/upper).mean()),
                fraction_origins_any_positive_query_bound=float((bound[ix,4:].max(-1)>0).mean())))
        deadline()
    assert set(saved)==expected
    assert len(groups)==len(summary['groups'])==len(r['groups'])==8
    for actual,recorded,reported in zip(groups,summary['groups'],r['groups']):
        assert set(actual)==set(recorded)==set(reported)
        for k,v in actual.items():assert abs(v-recorded[k])<=1e-10 and abs(v-reported[k])<=1e-10,(k,v,recorded[k])
    assert sha(data_path)==r['data_sha256']
    return dict(source_regeneration_max_error=maxregen,saved_max_errors=errors,groups=groups,
                scope='independent algebraic dual and saved-output audit; shared pinned generative process')

if __name__=='__main__':main(work)
