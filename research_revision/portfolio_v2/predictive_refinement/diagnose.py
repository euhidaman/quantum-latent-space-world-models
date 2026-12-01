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
    _LOG=(OUT/'diagnostic_events.jsonl').open('x')
    emit(dict(event='begin'))
    torch.set_num_threads(1);rng=np.random.default_rng(180731)
    n=4;p=np.stack([normalize(rng.random(16)) for _ in range(2)])
    plans=refine.probe_plans(n,19,0,0);op=refine.query_operators(n,plans);other=replay.operators_from_forward(n,plans)
    err=float(np.max(abs(op-other)));emit(dict(event="operator",error=err));assert err<1e-12
    emit(dict(event="base_checks_begin"));base=checks();emit(dict(event="base_checks_complete",checks=base));cores=initial(p,n);ops=np.stack([op,op])
    gradient_error=0.;replay_error=0.;batch_error=0.;details=[]
    for mode in ('generic','predictive'):
        cs=[torch.tensor(x,dtype=torch.float64,requires_grad=True) for x in cores]
        def obj():
            h,q,_=refine.terms(cs,torch.tensor(p),torch.tensor(ops))
            return (h+0*q if mode=='generic' else q+.05*h).sum()
        loss=obj();grad=torch.autograd.grad(loss,cs)
        for k in range(n):
            index=(0,)+(0,)*(cs[k].ndim-1);original=float(cs[k][index]);delta=1e-6
            with torch.no_grad():cs[k][index]=original+delta
            hi=float(obj())
            with torch.no_grad():cs[k][index]=original-delta
            lo=float(obj())
            with torch.no_grad():cs[k][index]=original
            finite_difference=(hi-lo)/(2*delta);analytic=float(grad[k][index]);error=abs(finite_difference-analytic)
            emit(dict(event='gradient',mode=mode,core=k,index=index,high=hi,low=lo,delta=delta,finite_difference=finite_difference,analytic=analytic,error=error))
            gradient_error=max(gradient_error,error)
        a=refine.run(cores,p,ops,mode);b=replay.run(cores,p,ops,mode)
        replay_error=max(replay_error,float(np.max(abs(a['q']-b['q']))),float(np.max(abs(a['curves']-b['curves']))))
        emit(dict(event='replay',mode=mode,q_error=float(np.max(abs(a['q']-b['q']))),curve_error=float(np.max(abs(a['curves']-b['curves'])))))
        repeat=refine.run(cores,p,ops,mode);emit(dict(event='repeat',mode=mode,error=float(np.max(abs(a['q']-repeat['q'])))));assert np.array_equal(a['q'],repeat['q'])
        for i in range(2):
            solo=refine.run([x[i:i+1] for x in cores],p[i:i+1],ops[i:i+1],mode)
            error=float(np.max(abs(solo['q'][0]-a['q'][i])));batch_error=max(batch_error,error)
            details.append(dict(mode=mode,case=i,batch_error=error,batch_best_step=int(a['best_step'][i]),solo_best_step=int(solo['best_step'][0]),batch_q=a['q'][i].tolist(),solo_q=solo['q'][0].tolist(),batch_curve=a['curves'][i].tolist(),solo_curve=solo['curves'][0].tolist(),replay_q_error=float(np.max(abs(a['q'][i]-b['q'][i]))),replay_curve_error=float(np.max(abs(a['curves'][i]-b['curves'][i])))))
            emit(dict(event='case',**details[-1]))
    _LOG.close()
    return dict(gradient_max=gradient_error,replay_max=replay_error,batch_max=batch_error,operator_max=err,details=details,correctness_gate_passed=gradient_error<2e-6 and replay_error<1e-8 and batch_error<1e-10,scope='failure diagnosis only; no profile/research admission')
if __name__=='__main__':main(run)
