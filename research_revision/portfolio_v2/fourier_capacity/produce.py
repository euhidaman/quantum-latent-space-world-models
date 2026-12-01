"""TRAIN-only capacity relaxation. No fitting and no F3 learned results."""
import json
import time
import numpy as np
import process as p
from runtime import OUT, main, target, sha, deadline, storage, progress

EPS = 1e-8
INTERVALS = [(i,j) for i in range(17) for j in range(i+1,18) if (i,j)!=(0,17)]


def source():
    m, r = target()
    assert r['task']=='checks' and r['admission']
    path = m['output_directory']+'/data.npz'
    with np.load(path, allow_pickle=False) as z:
        # No calibration/development entries materialized.
        x = {k:z[k] for k in ('train_reference','train_condition','transition','emission','train_queries')}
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
    return x,path


def extrema(w, low, high):
    """Batched fractional knapsack primal, maximum only."""
    order=np.argsort(-w,axis=-1,kind='stable')
    descending=np.take_along_axis(w,order,axis=-1)
    cap=high-low; residual=1-w.shape[-1]*low
    fill=np.clip(residual-cap*np.arange(w.shape[-1]),0,cap)
    mass=np.full(w.shape,low)
    np.put_along_axis(mass,order,np.broadcast_to(low+fill,w.shape),axis=-1)
    progress("primal_mass", residual=float(abs(mass.sum(-1)-1).max()), minimum=float(mass.min()), maximum=float(mass.max()))
    assert abs(mass.sum(-1)-1).max()<1e-12
    assert mass.min()>=low-1e-14 and mass.max()<=high+1e-14
    value=(mass*w).sum(-1)
    count=int(np.floor(residual/cap))
    threshold=descending[...,count]
    dual=low*w.sum(-1)+threshold*residual+cap*np.maximum(w-threshold[...,None],0).sum(-1)
    progress("primal_dual", max_gap=float(abs(value-dual).max()))
    assert abs(value-dual).max()<1e-12
    return value,threshold


def work():
    progress("source_verify")
    x,path=source();ref=x['train_reference'];ci=x['train_condition'];ops=x['train_queries']
    w=np.stack([ops[:,:,i:j,:].sum(-2) for i,j in INTERVALS],axis=-2)
    target_forecast=np.einsum('ntj,nkoj->ntko',ref,ops[ci])
    event=np.stack([target_forecast[...,i:j].sum(-1) for i,j in INTERVALS],axis=-1)
    out=dict(intervals=np.array(INTERVALS),reference_forecasts=target_forecast,condition=ci)
    summary=[]
    for degree in (3,6):
        progress("bandwidth", degree=degree)
        low=EPS/256;high=(1-EPS)*(2*degree+1)/256+low
        upper,upper_lambda=extrema(w,low,high)
        negative,negative_lambda=extrema(-w,low,high);lower=-negative
        violation=np.maximum(event-upper[ci,None],lower[ci,None]-event)
        selected_event=np.argmax(violation,axis=-1)
        bound=np.maximum(0,violation.max(-1)-1e-10)
        state=np.maximum(np.maximum(ref-high,0).sum(-1),np.maximum(low-ref,0).sum(-1))
        state=np.maximum(0,state-1e-10)
        c=p.project(ref,'amplitude',degree);q=p.decode(c,'amplitude',p.basis(256,degree))
        progress("projection_mass", minimum=float(q.min()),maximum=float(q.max()),mass_error=float(abs(q.sum(-1)-1).max()))
        assert abs(q.sum(-1)-1).max()<1e-12
        assert q.min()>=low-1e-12 and q.max()<=high+1e-12
        forecast=np.einsum('ntj,nkoj->ntko',q,ops[ci])
        assert target_forecast.min()>0 and forecast.min()>0
        state_tv=.5*abs(ref-q).sum(-1);tv=.5*abs(target_forecast-forecast).sum(-1)
        kl=(target_forecast*(np.log(target_forecast)-np.log(forecast))).sum(-1)
        progress("bound_witness", state_slack=float(np.min(state_tv-state)), tv_slack=float(np.min(tv-bound)), kl_slack=float(np.min(kl-2*bound**2)))
        assert np.min(state_tv-state)>-1e-9 and np.min(tv-bound)>-1e-9
        assert np.min(kl-2*bound**2)>-1e-9
        values=dict(selected_event=selected_event,state_tv_lower=state,forecast_tv_lower=bound,forecast_kl_lower=2*bound**2,
                    coefficients=c,projected_forecasts=forecast,projected_state_tv=state_tv,
                    projected_tv=tv,projected_kl=kl,event_upper=upper,event_lower=lower,
                    upper_lambda=upper_lambda,negative_lambda=negative_lambda)
        out.update({f'K{degree}_{key}':v for key,v in values.items()})
        for condition in range(4):
            ix=ci==condition
            summary.append(dict(degree=degree,condition=condition,trajectories=int(ix.sum()),
                state_tv_floor=float(state[ix,4:].mean()),forecast_tv_floor=float(bound[ix,4:].mean()),
                forecast_kl_floor=float((2*bound[ix,4:]**2).mean()),
                projection_kl=float(kl[ix,4:].mean()),reference_peak_over_cap=float((ref[ix].max(-1)/high).mean()),
                fraction_origins_any_positive_query_bound=float((bound[ix,4:].max(-1)>0).mean())))
        deadline()
    storage(sum(a.nbytes for a in out.values())+2*1024**2)
    progress("write_outputs", array_bytes=sum(a.nbytes for a in out.values()))
    np.savez(OUT/'bounds.npz',**out)
    report=dict(groups=summary,data_sha256=sha(path),event_count=len(INTERVALS),
                scope='TRAIN-only ideal-family capacity relaxation; not an FP32 certificate or new F3 gate')
    (OUT/'summary.json').write_text(json.dumps(report,indent=2))
    return report

if __name__=='__main__':main(work)
