"""Bounded CPU correctness and fixed-work admission; no selection on scores."""
import math,time
import numpy as np
import torch
import core as c
from fit import assemble
from audit import audit_package
from runtime import OUT,main,target


def work():
    data,anchor=c.load();timings={};fd=[];results={}
    choices=c.select_start(np.array([[1.,2.],[1.,1.],[2.,1.]]));assert choices.tolist()==[0,1]
    auxiliary=np.array([[7.,3.],[2.,9.],[0.,0.]])
    assert auxiliary[choices,np.arange(2)].tolist()==[7.,9.]
    for kind in c.KINDS:
        for k in c.DEGREES:
            q,ops,evalops=c.tensors(data);b=torch.tensor(c.p.basis(256,k),dtype=torch.float64)
            a=c.starts(data['q'],kind,k).reshape(-1,2*k)
            coeff=torch.tensor(a,dtype=torch.float64,requires_grad=True)
            observed=c.metrics(coeff,b,kind,q,ops,evalops)
            independent=c.np_metrics(a,kind,k,q.numpy(),ops.numpy(),evalops.numpy())
            for key in observed:np.testing.assert_allclose(observed[key].detach().numpy(),independent[key],atol=c.ATOL,rtol=c.RTOL)
            assert torch.all(observed['density']>=0)
            np.testing.assert_allclose(observed['density'].detach().numpy().sum(-1),1,atol=1e-12,rtol=0)
            # Nonstationary jitter row; centered finite difference of identical objective.
            index=(128,1);gradient=torch.autograd.grad(observed['objective'].sum(),coeff)[0][index].item();eps=1e-6
            plus=a.copy();minus=a.copy();plus[index]+=eps;minus[index]-=eps
            high=c.np_metrics(plus,kind,k,q.numpy(),ops.numpy(),evalops.numpy())['objective'].sum()
            low=c.np_metrics(minus,kind,k,q.numpy(),ops.numpy(),evalops.numpy())['objective'].sum()
            numeric=(high-low)/(2*eps)
            assert abs(gradient-numeric)<=1e-6+1e-4*abs(numeric),(kind,k,gradient,numeric)
            fd.append(dict(kind=kind,degree=k,analytic=gradient,finite_difference=numeric))
            # Include per100-step serialization overhead in the conservative estimate.
            # Same independent parameter rows must give the same Adam update alone/batched.
            qq=q[128:130];oo=ops[128:130];ee=evalops[128:130];aa=a[128:130]
            def update(initial,qv,ov,ev):
                w=torch.nn.Parameter(torch.tensor(initial,dtype=torch.float64));opt=torch.optim.Adam([w],lr=.01,betas=(.9,.999),eps=1e-8)
                c.metrics(w,b,kind,qv,ov,ev)['objective'].sum().backward();opt.step();return w.detach().numpy()
            batched=update(aa,qq,oo,ee)
            solo=np.concatenate([update(aa[j:j+1],qq[j:j+1],oo[j:j+1],ee[j:j+1]) for j in range(2)])
            np.testing.assert_allclose(batched,solo,atol=1e-12,rtol=1e-10)
            r=c.optimize(data,kind,k,100,save=True);timings[f'{kind}_K{k}']=r['elapsed_seconds'];results[f'{kind}_K{k}']=r
    begin=time.monotonic()
    fixture=assemble(data,anchor,results,100)
    post_seconds=time.monotonic()-begin
    begin=time.monotonic()
    audit=audit_package({'output_directory':str(OUT)},fixture,100)
    audit_seconds=time.monotonic()-begin
    # Eleven saved stages versus two profiled stages: six times measured work,
    # including fixed overhead, is conservative. No fabricated training checkpoints.
    full_work=10*sum(timings.values())+6*post_seconds
    wall=60*math.ceil((40+2*full_work)/60)
    audit_upper=2*6*audit_seconds
    c.load()
    return dict(admission=wall<=300 and audit_upper<=80,audit_admission=audit_upper<=80,fit_wall_seconds=wall,profile100_seconds=timings,
                postprocess_seconds=post_seconds,independent_audit_seconds=audit_seconds,audit_upper_seconds=audit_upper,profile_checkpoint_count=audit['checkpoint_count'],
                formula='fit=ceil60(40+2*(10*sum100step_seconds+6*postprocess_seconds));audit_runner_upper=12*audit_seconds<=80',
                gradient_checks=fd,selected_trajectories=data['trajectory'].tolist(),origins=data['origin'].tolist(),
                data_sha256=c.DATA_SHA,scope='correctness/profile only; no score-based tuning')

if __name__=='__main__':main(work)
