"""CPU scientific correctness and complete independent-audit cost components."""
import time
import numpy as np
import torch
from model import World,ARMS,paulis,realify,state_numpy
from independent import predict,reference,GATES,OBS
from data import dataset,generate,simulate,ridge
from learning import setup,checkpoint
from auditor import checkpoint_load
from evidence import validate,expected_rng
from metrics import errors,summarize,SEEDS
import json
from runtime import main,OUT,write,deadline,sha,save_torch,save_npz,diagnostics

def work():
    setup();t=time.monotonic();splits,mean,scale=dataset();b,s=ridge(*splits['train'],mean,scale);data_seconds=time.monotonic()-t
    x,a=generate(8,83001);ref=np.stack([reference(v,u) for v,u in zip(x[:,0],a)]);physics_error=float(abs(ref-x).max());diagnostics('checks_progress.json',dict(stage='physics',error=physics_error,tolerance=5e-6));assert physics_error<=5e-6
    # Action prefix and held-block alignment; recomputing from true state at boundary.
    assert np.array_equal(a[:,:4],np.repeat(a[:,:1],4,axis=1));assert np.allclose(simulate(x[:,4],a[:,4:8]),x[:,4:9],atol=1e-12,rtol=0)
    gates,obs=paulis();unitary_error=max(float(abs(v.conj().T@v-np.eye(16)).max()) for v in gates);assert unitary_error<=1e-10
    native_normalized_error=float(abs(((x-mean)/scale)*scale+mean-x).max());assert native_normalized_error<=1e-12
    xx=torch.tensor((x[:,0]-mean)/scale,dtype=torch.float64);aa=torch.tensor(a[:,:4],dtype=torch.float64);out={};audit_times={};sizes={};io={};initial={}
    for arm in ARMS:
        deadline();m=World(arm,83101,dtype=torch.float64);y=m(xx,aa);yn=predict(state_numpy(m),arm,xx.numpy(),aa.numpy());err=float(abs(y.detach().numpy()-yn).max());diagnostics('checks_progress.json',dict(stage='parity',arm=arm,max_error=err,tolerance=1e-10));assert err<=1e-10
        assert torch.allclose(y[:,:3],m(xx,aa[:,:2]),atol=1e-12,rtol=0)
        z=m.encode(xx);z1=m.step(z,aa[:,0]);f=m.features(z);angle=.71;rot=torch.cat([np.cos(angle)*z[:,:16]-np.sin(angle)*z[:,16:],np.sin(angle)*z[:,:16]+np.cos(angle)*z[:,16:]],-1)
        phase=float((m.features(rot)-f).abs().max());diagnostics('checks_progress.json',dict(stage='phase',arm=arm,max_error=phase));assert phase<=1e-10
        if arm.startswith('Q'):
            norm=float(abs(z1.square().sum(-1)-z.square().sum(-1)).max());assert norm<=1e-10
            # Independent complex autograd uses dense complex Pauli matrices and the same parameter leaf.
            psi=torch.complex(z[:,:16],z[:,16:]);th=.2*torch.tanh(aa[:,0]@m.coeff[:,:4].T+m.coeff[:,4]);g=torch.tensor(GATES,dtype=torch.complex128)
            for i in range(len(m.coeff)):psi=torch.cos(th[:,i,None])*psi-1j*torch.sin(th[:,i,None])*(psi@g[i].T)
            rz=torch.cat([psi.real,psi.imag],-1);fw=float((z1-rz).abs().max());assert fw<=1e-10
            weights=torch.arange(32,dtype=torch.float64)[None]/32
            grad1=torch.autograd.grad((z1*weights).sum(),m.coeff,retain_graph=True)[0];grad2=torch.autograd.grad((rz*weights).sum(),m.coeff,retain_graph=True)[0];ge=float((grad1-grad2).abs().max());diagnostics('checks_progress.json',dict(stage='gradient',arm=arm,forward=fw,gradient=ge,norm_error=norm));assert ge<=1e-8
            if arm=='Q-edge':assert torch.linalg.vector_norm(grad1[12:])>1e-10
            comp=float((m.step(m.step(z,aa[:,0]),aa[:,0]+.2)-m.step(m.step(z,aa[:,0]+.2),aa[:,0])).abs().max());assert comp>1e-12
            out[arm]=dict(parity=err,phase=phase,norm=norm,realification=fw,gradient=ge,composition=comp)
        elif arm=='O-full':
            unit=m.step(torch.eye(32,dtype=torch.float64),aa[:1,0].repeat(32,1));orth=float((unit@unit.T-torch.eye(32)).abs().max());assert orth<=1e-10;out[arm]=dict(parity=err,phase=phase,orthogonality=orth)
        else:
            grads=torch.autograd.grad(y.square().sum(),tuple(m.parameters()));assert all(torch.isfinite(g).all() for g in grads);out[arm]=dict(parity=err,phase=phase)
        m=World(arm,83102);opt=torch.optim.Adam(m.parameters(),lr=.001);rng=np.random.default_rng(83102+200);rng.integers(0,512,32);rng.integers(0,57,32)
        # Materialize optimizer state before profile checkpoint sizing.
        loss=m(torch.tensor(xx.numpy(),dtype=torch.float32),torch.tensor(aa.numpy(),dtype=torch.float32)).square().mean();loss.backward();opt.step()
        cp=OUT/f'{arm}_profile.pt';start=time.monotonic();save_torch(cp.name,checkpoint(m,opt,rng,1));loaded=checkpoint_load(cp);validate(loaded,arm,83102,.001,1);io[arm]=dict(save_parse_seconds=time.monotonic()-start,bytes=cp.stat().st_size);sizes[arm]=cp.stat().st_size
        state={k:v.numpy() for k,v in loaded['state'].items()};measure={}
        for split,h in [('cal',16),('dev',32)]:
            dx,du=splits[split];start=time.monotonic();pred=predict(state,arm,(dx[:,0]-mean)/scale,du[:,:h]);errors(pred,(dx[:,:h+1]-mean)/scale);measure[split]=time.monotonic()-start
            assert pred.shape==(len(dx),h+1,8)
        audit_times[arm]=measure
        m=World(arm,83102)
        tx=torch.tensor((splits['train'][0][:32,0]-mean)/scale,dtype=torch.float32);ta=torch.tensor(splits['train'][1][:32,:16],dtype=torch.float32)
        with torch.no_grad():
            z=m.encode(tx);z0=z.clone();f0=m.features(z);first=m.step(z,ta[:,0]);f1=m.features(first)
            for tt in range(16):z=m.step(z,ta[:,tt])
            initial[arm]=dict(step_displacement=float((first-z0).square().sum(-1).mean()),readout_displacement=float((f1-f0).square().mean()),retention16=float((z-z0).square().sum(-1).mean()),norm16=float(z.norm(dim=-1).mean()),parameters=sum(p.numel() for p in m.parameters()),parameter_bytes=sum(p.numel()*p.element_size() for p in m.parameters()),cached_buffer_bytes=sum(p.numel()*p.element_size() for p in m.buffers()),state_bytes_per_example=128)
    start=time.monotonic();zero=np.stack([reference(v,np.zeros((32,4))) for v in splits['dev'][0][:,0]]);zero_seconds=time.monotonic()-start
    start=time.monotonic();idx=np.random.default_rng(82901).integers(0,128,(10000,128));np.quantile(np.arange(128)[idx].mean(1),[.025,.975]);bootstrap_seconds=time.monotonic()-start
    start=time.monotonic();hash_bytes=sum(p.stat().st_size for p in OUT.glob('*.pt'));[sha(p) for p in OUT.glob('*.pt')];hash_seconds=time.monotonic()-start
    total_io=sum(65*io[a]['save_parse_seconds'] for a in ARMS)
    total_prediction=sum(5*audit_times[a]['cal']+6*audit_times[a]['dev'] for a in ARMS)
    start=time.monotonic()
    for seed in [81101,*SEEDS]:expected_rng(seed,4096)
    rng_validation_seconds=time.monotonic()-start
    # Actual container/metric/JSON I/O paths at declared array sizes, explicitly profile artifacts.
    start=time.monotonic();data_bytes=save_npz('profile_data.npz',mean=mean,scale=scale,ridge=b,ridge_singular=s,zero_native=simulate(splits['dev'][0][:,0],np.zeros_like(splits['dev'][1])),**{k+'_'+v:arr for k,pair in splits.items() for v,arr in zip(('states','actions'),pair)})
    with np.load(OUT/'profile_data.npz') as fixture:assert all(np.isfinite(fixture[k]).all() for k in fixture.files)
    data_io=time.monotonic()-start
    start=time.monotonic();calp=np.zeros((64,17,8),np.float32);devp=np.zeros((128,33,8),np.float32)
    prediction_bytes=save_npz('profile_prediction.npz',cal=calp,dev=devp,zero=devp)
    with np.load(OUT/'profile_prediction.npz') as fixture:
        for key in fixture.files:errors(fixture[key],np.ones_like(fixture[key]))
    prediction_io=time.monotonic()-start
    # Full reporting-size metadata fixture, labeled synthetic profiling, never scientific results.
    start=time.monotonic();training_fixture=[dict(update=i+1,loss=1.234567890123456,gradient_norm=1.234567890123456) for i in range(4096)];write('profile_training.json',training_fixture);json.loads((OUT/'profile_training.json').read_text());json_bytes=(OUT/'profile_training.json').stat().st_size;json_io=time.monotonic()-start
    metric_start=time.monotonic();er=errors(devp,np.ones_like(devp));error_seconds=time.monotonic()-metric_start;recs={f'{arm}_{seed}':dict(cal=er,dev=er) for arm in ARMS for seed in SEEDS};summarize(recs,{k:er for k in ['ridge','persistence','velocity']},{k:er for k in ['ridge','persistence','velocity']});metric_seconds=time.monotonic()-metric_start
    # Bound audit diagnostic filesystem cost:1024 durable<=64KiB flushes, including244checkpoints.
    start=time.monotonic()
    for k in range(8):diagnostics('profile_durable.json',dict(profile_only=True,index=k,padding='x'*64000))
    durable_seconds=(time.monotonic()-start)/8
    audit_raw=1024*durable_seconds+data_seconds+zero_seconds+total_io+total_prediction+2*bootstrap_seconds+122*hash_seconds+rng_validation_seconds+data_io+20*prediction_io+20*json_io+2*metric_seconds
    # 244 actual checkpoint sizes; all20prediction containers bounded by final size;
    #20 full4096-row training records (pilots smaller), metadata capped by20 same-size JSONs,1MiB reports.
    storage_estimate=sum(61*sizes[a] for a in ARMS)+data_bytes+20*prediction_bytes+40*json_bytes+1024**2
    write('diagnostics.json',dict(numerical=out,initial=initial))
    return dict(unitary_error=unitary_error,native_normalized_error=native_normalized_error,physics_error=physics_error,numerical=out,initial=initial,audit_profile=dict(data_ridge_seconds=data_seconds,zero_reference_seconds=zero_seconds,checkpoint_io=io,prediction=audit_times,bootstrap_seconds=bootstrap_seconds,extra_io=dict(data_seconds=data_io,prediction_seconds=prediction_io,json_seconds=json_io,metric_seconds=metric_seconds,error_seconds=error_seconds,rng_validation_seconds=rng_validation_seconds,durable_flush_seconds=durable_seconds,durable_flush_count_bound=1024,data_bytes=data_bytes,prediction_bytes=prediction_bytes,json_bytes=json_bytes),hash_bytes=hash_bytes,hash_seconds=hash_seconds,audit_raw_seconds=audit_raw,audit_upper_seconds=2*audit_raw+60,storage_estimate_bytes=storage_estimate),admission=bool(2*audit_raw+60<=600 and storage_estimate<=500*1024**2))
if __name__=='__main__':main(work)
