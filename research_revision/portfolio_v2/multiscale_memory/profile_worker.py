"""One sequential isolated arm within the allocated profile job."""
import json,resource,sys,time
from pathlib import Path
import numpy as np
import torch
import data,learning,model,checkpoint_validation,independent,workload_profile,audit_schema
from runtime import ROOT,M,OUT,write,save_torch,save_npz,deadline

def work(arm):
    learning.configure();assert torch.cuda.is_available();device='cuda'
    parent=json.loads(Path(M['target']['manifest']['path']).read_text());source=Path(parent['output_directory'])
    cal=dict(np.load(source/'cal.npz'));train=dict(np.load(source/'train.npz'))
    torch.cuda.reset_peak_memory_stats();start=time.monotonic();m=model.create(arm,92101,device=device);initial_state={k:v.detach().cpu().clone() for k,v in m.state_dict().items()};m.load_state_dict(initial_state);opt=torch.optim.Adam(m.parameters(),lr=.001);learning.sync(device);construction=time.monotonic()-start
    expected,_=audit_schema.initial('q_tree' if arm.startswith('q') else 'c_multiscale',92101)
    assert all(torch.equal(v,expected[k]) for k,v in initial_state.items())
    saved_storage_runs=[]
    rng=np.random.default_rng(92101);log=(OUT/(arm+'_profile_updates.jsonl')).open('x');step=0
    def timed_update():
        nonlocal step
        idx=rng.integers(0,len(train['y']),size=32);batch=model.tensor_data({k:v[idx] for k,v in train.items()},device)
        storages={}
        def pack(t):
            storage=t.untyped_storage();storages[(str(t.device),storage.data_ptr())]=storage.nbytes();return t
        with torch.autograd.graph.saved_tensors_hooks(pack,lambda t:t):loss,grad=learning.update(m,opt,batch)
        saved_storage_runs.append(sum(storages.values()));step+=1;log.write(json.dumps(dict(step=step,loss=loss,gradient_norm_before_clip=grad))+'\n')
    for _ in range(2):timed_update()
    times=[]
    for _ in range(5):
        start=time.monotonic();timed_update();learning.sync(device);times.append(time.monotonic()-start)
    log.flush();log.close()
    evaltimes={}
    for horizon in [32,64]:
        start=time.monotonic();pred=learning.predict(m,cal,horizon,device=device);learning.sync(device);evaltimes[str(horizon)]=time.monotonic()-start
        if horizon==32:cal_pred=pred.copy()
        else:id_pred=pred.copy()
    gap={k:v.copy() for k,v in cal.items()};gap['dt'][:]=2
    start=time.monotonic();gap_pred=learning.predict(m,gap,64,device=device);learning.sync(device);gap_seconds=time.monotonic()-start
    start=time.monotonic();fixture=learning.predict(m,data.fixture(),64,device=device);learning.sync(device);fixturetime=time.monotonic()-start
    start=time.monotonic();ck=learning.checkpoint(m,opt,arm,92101,.001,7,rng)
    save_torch(arm+'_profile_checkpoint.pt',ck);save_npz(arm+'_profile_cal.npz',pred=cal_pred);write_time=time.monotonic()-start
    start=time.monotonic();loaded=torch.load(OUT/(arm+'_profile_checkpoint.pt'),map_location='cpu',weights_only=False);checkpoint_validation.validate(loaded,arm,92101,.001,7);saved_cal=np.load(OUT/(arm+'_profile_cal.npz'))['pred'];learning.bce(saved_cal,cal['y'][:,64:96]);read_time=time.monotonic()-start
    start=time.monotonic();np.random.default_rng(92101).integers(0,4096,size=(8000,32));rng_validation_time=time.monotonic()-start
    start=time.monotonic();independent.predict(loaded['state'],arm,data.fixture(),64);independent_fixture_time=time.monotonic()-start
    sample={k:v[:1] for k,v in cal.items()};latency=[]
    for i in range(13):
        start=time.monotonic();learning.predict(m,sample,64,device=device);learning.sync(device)
        if i>=3:latency.append(time.monotonic()-start)
    gamma_seconds=0
    if arm.startswith('q'):
        start=time.monotonic()
        with torch.no_grad():m.ingredients()
        learning.sync(device);gamma_seconds=time.monotonic()-start
    result=dict(arm=arm,update_seconds=times,update_median_seconds=float(np.median(times)),cal512_seconds=evaltimes['32'],dev512_seconds=evaltimes['64'],gap512_seconds=gap_seconds,fixture_seconds=fixturetime,construction_seconds=construction,checkpoint_write_seconds=write_time,checkpoint_read_seconds=read_time,rng_validation_max_seconds=rng_validation_time,independent_fixture_seconds=independent_fixture_time,latency_repetitions_seconds=latency,latency_seconds=float(np.median(latency)),gamma_construction_seconds=gamma_seconds,gamma_bytes=4096*8 if arm.startswith('q') else 0,parameters=sum(p.numel() for p in m.parameters()),parameter_bytes=learning.parameters_bytes(m),optimizer_tensor_bytes=sum(x.numel()*x.element_size() for v in opt.state.values() for x in v.values() if torch.is_tensor(x)),history_leaf_cache_bytes_batch1=128*16*8 if arm.startswith('q') else 32*4,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,peak_cuda_allocated_bytes=torch.cuda.max_memory_allocated(),peak_cuda_reserved_bytes=torch.cuda.max_memory_reserved(),fixture_predictions=fixture.tolist(),device_name=torch.cuda.get_device_name(),cache_scope_batch32=workload_profile.cache_scope(arm,32),cache_scope_batch1=workload_profile.cache_scope(arm,1),autograd_saved_unique_storage_bytes_per_update=saved_storage_runs,profile_proxy=True,note='Architecture-profile proxies after7debug updates, not final trained-checkpoint measurements or a comparative accuracy result. Cache entry is partial explicit storage; peak allocation includes all live tensors/autograd.')
    # Hardware peak above is captured before independent CPU audit-work profiling.
    result['workload_components']=workload_profile.components(arm,loaded,train,cal,cal_pred,id_pred,gap_pred,fixture)
    result['post_audit_component_peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    write(arm+'_profile.json',result);deadline()

if __name__=='__main__':work(sys.argv[1])
