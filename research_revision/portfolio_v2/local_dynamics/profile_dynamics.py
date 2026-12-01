"""Measure fixed complete programme, never reduce seeds/updates for admission."""
import math,time
import numpy as np
import torch
from data import dataset,ridge
from learning import setup,tensors,update,predict,checkpoint
from model import ARMS,World
from runtime import main,target,OUT,write,deadline,save_torch,save_npz

def work():
    _,checks=target();assert checks['admission'];setup();assert torch.cuda.is_available();torch.cuda.reset_peak_memory_stats();start=time.monotonic();splits,mean,scale=dataset();ridge(*splits['train'],mean,scale);ts=tensors(splits,mean,scale,'cuda');prep=time.monotonic()-start;measure={}
    for arm in ARMS:
        deadline();m=World(arm,84001,device='cuda');opt=torch.optim.Adam(m.parameters(),lr=.001);rng=np.random.default_rng(84002)
        for _ in range(2):update(m,opt,rng,*ts['train'])
        torch.cuda.synchronize();start=time.monotonic()
        for _ in range(32):update(m,opt,rng,*ts['train'])
        torch.cuda.synchronize();step=(time.monotonic()-start)/32;evals={}
        for split,h in [('cal',16),('dev',32)]:
            start=time.monotonic();v=predict(m,*ts[split],h);torch.cuda.synchronize();evals[split]=time.monotonic()-start
        start=time.monotonic();save_torch(f'{arm}_profile.pt',checkpoint(m,opt,rng,34));io=time.monotonic()-start
        measure[arm]=dict(update_seconds=step,evaluation_seconds=evals,checkpoint_seconds=io)
    raw=prep+sum(v['update_seconds']*14336+v['evaluation_seconds']['cal']*61+v['evaluation_seconds']['dev']*6+v['checkpoint_seconds']*61 for v in measure.values())
    # CPU measured parsing/hash/reductions conservatively included as additional fit overhead.
    ap=checks['audit_profile'];io=ap['extra_io'];raw+=ap['bootstrap_seconds']*2+ap['hash_seconds']*122+io['data_seconds']+20*io['prediction_seconds']+20*io['json_seconds']+244*io['error_seconds']+2*io['metric_seconds']
    fit=60*math.ceil((2*raw+120)/60);audit=60*math.ceil(ap['audit_upper_seconds']/60);accepted=fit<=3600 and audit<=600 and ap['storage_estimate_bytes']<=500*1024**2
    return dict(measurements=measure,fit_raw_seconds=raw,resource_admission=dict(accepted=accepted,requests_seconds=[fit,audit],storage_estimate_bytes=ap['storage_estimate_bytes']),peak_cuda_allocated_bytes=torch.cuda.max_memory_allocated(),peak_cuda_reserved_bytes=torch.cuda.max_memory_reserved())
if __name__=='__main__':main(work)
