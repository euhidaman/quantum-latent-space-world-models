"""Fixed TRAIN-only coefficient diagnostic, no world-model inference claim."""
import json
import os
import time
from pathlib import Path
import numpy as np
import torch
import process as p
from runtime import M, OUT, target, sha, deadline, storage

KINDS=('amplitude','exponential')
DEGREES=(3,6)
ORIGINS=(4,12,20,24)
SEEDS=(101,211,307)
DATA_SHA='a096bcac3082f839cbe131791546b552bcc62cb669c0a99be30cb7ca1a17c8fa'
ATOL=1e-10
RTOL=1e-8


def load():
    torch.set_num_threads(1); torch.use_deterministic_algorithms(True)
    am,ar=target(M['anchor'])
    closure=json.loads(Path(M['references']['qualified_closure']['path']).read_text())
    assert closure['scientific_validation_passed'] is False
    bound=am['target']['manifest'];manifest_path=Path(bound['path'])
    assert manifest_path.resolve()==manifest_path and manifest_path.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
    assert sha(manifest_path)==bound['sha256']
    cm=json.loads(manifest_path.read_text())
    path=Path(cm['output_directory'])/'data.npz'
    assert path.resolve()==path and path.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and sha(path)==DATA_SHA==ar['data_sha256']
    with np.load(path,allow_pickle=False) as z:
        ci=z['train_condition']; unit=z['train_unit']; ref=z['train_reference']
        indices=np.concatenate([np.flatnonzero(ci==c)[:4] for c in range(4)])
        assert len(indices)==16 and np.array_equal(unit[indices],np.tile(np.arange(4),4))
        trajectory=np.repeat(indices,4); origin=np.tile(ORIGINS,16)
        q=ref[trajectory,origin].copy(); condition=ci[trajectory]
        train=z['train_queries'][condition].copy(); evaluation=z['eval_queries'][condition].copy()
    for value,shape in [(q,(64,256)),(train,(64,4,17,256)),(evaluation,(64,6,17,256))]:
        assert value.shape==shape and value.dtype==np.float64 and np.isfinite(value).all() and value.min()>=0
    assert np.max(abs(q.sum(-1)-1))<1e-12
    for value in [train,evaluation]:assert np.max(abs(value.sum(-2)-1))<1e-12
    return dict(q=q,train=train,evaluation=evaluation,condition=condition,trajectory=trajectory,
                origin=origin),Path(am['output_directory'])


def starts(q,kind,k):
    projection=p.project(q,kind,k)
    # Generate all12columns before slicing, so common coordinates are paired.
    noise=np.random.default_rng(55021).normal(0,.05,(len(q),12))[:,:2*k]
    return np.stack([projection,np.zeros_like(projection),projection+noise])


def decode(c,b,kind):
    u=c@b.T
    v=(1+u).square() if kind=='amplitude' else torch.exp(u-u.max(-1,keepdim=True).values)
    return (1-1e-8)*v/v.sum(-1,keepdim=True)+1e-8/256


def tnorm(q):
    q=q.clamp_min(1e-12);return q/q.sum(-1,keepdim=True)


def metrics(c,b,kind,q,queries,evaluation):
    density=decode(c,b,kind)
    truth=tnorm(torch.einsum('bn,bkon->bko',q,queries))
    forecast=tnorm(torch.einsum('bn,bkon->bko',density,queries))
    kl=(truth*(truth.log()-forecast.log())).sum(-1).mean(-1)
    h=.5*(q.sqrt()-density.sqrt()).square().sum(-1)
    et=tnorm(torch.einsum('bn,bkon->bko',q,evaluation))
    ep=tnorm(torch.einsum('bn,bkon->bko',density,evaluation))
    ekl=(et*(et.log()-ep.log())).sum(-1).mean(-1)
    return dict(density=density,forecast=forecast,eval_forecast=ep,kl=kl,hellinger2=h,
                objective=kl+.01*h,eval_kl=ekl)


def np_metrics(c,kind,k,q,queries,evaluation):
    # Separate NumPy contractions/scoring; no Torch decode/autograd involved.
    theta=(np.arange(256)+.5)*2*np.pi/256
    basis=np.array([fun(j*theta)*np.sqrt(2) for j in range(1,k+1) for fun in (np.cos,np.sin)]).T
    u=np.matmul(c,basis.T)
    weights=np.square(1+u) if kind=='amplitude' else np.exp(u-np.max(u,axis=-1,keepdims=True))
    density=(1-1e-8)*weights/np.sum(weights,axis=-1,keepdims=True)+1e-8/256
    return np_density_metrics(density,q,queries,evaluation)


def np_density_metrics(density,q,queries,evaluation):
    pred=np.empty((len(q),queries.shape[1],17));truth=np.empty_like(pred)
    ep=np.empty((len(q),evaluation.shape[1],17));et=np.empty_like(ep)
    for i in range(len(q)):
        pred[i]=queries[i]@density[i];truth[i]=queries[i]@q[i]
        ep[i]=evaluation[i]@density[i];et[i]=evaluation[i]@q[i]
    for a in [pred,truth,ep,et]:
        np.maximum(a,1e-12,out=a);a/=a.sum(-1,keepdims=True)
    kl=np.sum(truth*np.log(truth/pred),axis=-1).mean(-1)
    h=.5*np.sum((np.sqrt(q)-np.sqrt(density))**2,axis=-1)
    return dict(density=density,forecast=pred,eval_forecast=ep,kl=kl,hellinger2=h,
                objective=kl+.01*h,eval_kl=np.sum(et*np.log(et/ep),axis=-1).mean(-1))


def tensors(data):
    return [torch.tensor(np.tile(data[key],(3,)+(1,)*(data[key].ndim-1)),dtype=torch.float64)
            for key in ('q','train','evaluation')]


def optimize(data,kind,k,steps,save=False):
    q,queries,evaluation=tensors(data);b=torch.tensor(p.basis(256,k),dtype=torch.float64)
    c=torch.nn.Parameter(torch.tensor(starts(data['q'],kind,k).reshape(-1,2*k),dtype=torch.float64))
    optimizer=torch.optim.Adam([c],lr=.01,betas=(.9,.999),eps=1e-8)
    history=[];snapshots=[];begin=time.monotonic()
    for step in range(steps+1):
        result=metrics(c,b,kind,q,queries,evaluation)
        assert all(torch.isfinite(v).all() for v in result.values())
        if step%100==0 or step==steps:
            grad=torch.autograd.grad(result['objective'].sum(),c,retain_graph=True)[0]
            row={name:value.detach().numpy().reshape(3,64).copy() for name,value in result.items() if value.ndim==1}
            row['gradient_norm']=grad.norm(dim=-1).detach().numpy().reshape(3,64).copy()
            row['elapsed_seconds']=time.monotonic()-begin;row['step']=step
            history.append(row);snapshots.append(c.detach().numpy().reshape(3,64,2*k).copy())
            if save:
                with (OUT/'progress.jsonl').open('a') as f:
                    f.write(json.dumps(dict(kind=kind,degree=k,step=step,elapsed_seconds=row['elapsed_seconds'],objective=float(row['objective'].mean())))+'\n');f.flush();os.fsync(f.fileno())
                # Durable coefficients/metrics every100steps; never overwrite.
                save_npz(OUT/f'{kind}_K{k}_step{step}.npz',coefficients=snapshots[-1],**{a:v for a,v in row.items() if isinstance(v,np.ndarray)})
            deadline()
        if step==steps:break
        optimizer.zero_grad(set_to_none=True);result['objective'].sum().backward();optimizer.step()
    final={name:value.detach().numpy().reshape((3,64)+tuple(value.shape[1:])) for name,value in result.items()}
    return dict(history=history,coefficients=np.array(snapshots),final=final,elapsed_seconds=time.monotonic()-begin)


def save_npz(path,**arrays):
    assert path.parent==OUT and path.resolve()==path and not path.exists()
    storage(sum(a.nbytes for a in arrays.values())+1024**2)
    with path.open('xb') as f:np.savez(f,**arrays)
    storage()


def select_start(objective):
    return objective.argmin(axis=0)


def summary(arrays):
    out={};selected={}
    for kind in KINDS:
        for k in DEGREES:
            prefix=f'{kind}_K{k}'
            # One TRAIN composite-objective selection for ALL metrics, first tie wins.
            choices=select_start(arrays[prefix+'_objective'])
            v={m:arrays[prefix+'_'+m][choices,np.arange(64)] for m in ['kl','objective','eval_kl','hellinger2']}
            selected[prefix]=v
            out[prefix]=dict(selected_start=choices.tolist(),means={m:float(x.mean()) for m,x in v.items()},
                per_trajectory={m:x.reshape(16,4).mean(1).tolist() for m,x in v.items()},
                per_condition={m:x.reshape(4,16).mean(1).tolist() for m,x in v.items()},
                all_start_means={m:arrays[prefix+'_'+m].mean(1).tolist() for m in v})
    def gap(a,b):
        ak,bk=float(a['kl'].mean()),float(b['kl'].mean())
        return dict(candidate_kl=ak,comparator_kl=bk,decrease=bk-ak,
                    threshold=max(.001,.2*bk),composite_not_worse=bool(a['objective'].mean()<=b['objective'].mean()),
                    material=bool(bk-ak>=max(.001,.2*bk) and a['objective'].mean()<=b['objective'].mean()))
    out['decisions']={}
    for kind in KINDS:
        anchors={m:arrays[kind+'_anchors_'+m].mean(0) for m in ['kl','objective','eval_kl']}
        out['decisions'][kind]=dict(optimization_gap=gap(selected[kind+'_K3'],anchors),
            capacity_opportunity=gap(selected[kind+'_K6'],selected[kind+'_K3']))
    return out
