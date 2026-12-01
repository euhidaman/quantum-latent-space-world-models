"""Fixed20run training programme; calibration-only choices, all predictions retained."""
import json,time
import numpy as np
import torch
from model import ARMS,World
from data import dataset,simulate,ridge,cheap
from learning import setup,tensors,update,predict,checkpoint
from metrics import errors,summarize,SEEDS,native_errors
from runtime import OUT,main,target,write,progress,deadline,storage,save_torch,save_npz

def work():
    _,profile=target();assert profile['resource_admission']['accepted'];setup();assert torch.cuda.is_available();torch.cuda.reset_peak_memory_stats()
    splits,mean,scale=dataset();ts=tensors(splits,mean,scale,'cuda');train,actions=ts['train'];cal,ca=ts['cal'];dev,da=ts['dev'];zero_native=simulate(splits['dev'][0][:,0],np.zeros_like(splits['dev'][1]));za=torch.zeros_like(da)
    b,s=ridge(*splits['train'],mean,scale);save_npz('data.npz',mean=mean,scale=scale,ridge=b,ridge_singular=s,zero_native=zero_native,**{k+'_'+v:arr for k,pair in splits.items() for v,arr in zip(('states','actions'),pair)})
    cheap_cal={k:errors(v,cal[:,:17].cpu().numpy()) for k,v in cheap(*splits['cal'],mean,scale,b,16).items()};cheap_dev={k:errors(v,dev[:,:33].cpu().numpy()) for k,v in cheap(*splits['dev'],mean,scale,b,32).items()}
    pilots={};records={};curves={};selected={};run_index=[]
    def run(arm,seed,lr,steps,tag,final):
        model=World(arm,seed,device='cuda');opt=torch.optim.Adam(model.parameters(),lr=lr);rng=np.random.default_rng(seed+200);curve=[];train_curve=[];begin=time.monotonic()
        for step in range(steps+1):
            if step%256==0:
                deadline();cp=predict(model,cal,ca,16);ce=errors(cp,cal[:,:17].cpu().numpy());entry=dict(step=step,calibration=ce['primary']);curve.append(entry)
                save_torch(f'{tag}_step{step}.pt',checkpoint(model,opt,rng,step))
                progress(run=tag,step=step,calibration=ce['primary'])
            if step<steps:
                loss,gn=update(model,opt,rng,train,actions);train_curve.append(dict(update=step+1,loss=loss,gradient_norm=gn))
        torch.cuda.synchronize();elapsed=time.monotonic()-begin
        save_npz(f'{tag}_predictions.npz',cal=cp,**({'dev':predict(model,dev,da,32),'zero':predict(model,dev,za,32)} if final else {}))
        write(f'{tag}_training.json',train_curve)
        curves[tag]=curve;run_index.append(dict(tag=tag,arm=arm,seed=seed,lr=lr,steps=steps,elapsed_seconds=elapsed,parameters=sum(p.numel() for p in model.parameters()),final=final))
        if final:
            with np.load(OUT/f'{tag}_predictions.npz') as saved:
                ztarget=(zero_native[:,:33]-mean)/scale
                records[f'{arm}_{seed}']=dict(native=native_errors(saved['dev'],dev[:,:33].cpu().numpy(),scale),cal=ce,dev=errors(saved['dev'],dev[:,:33].cpu().numpy()),zero=errors(saved['zero'],ztarget),intervention_displacement_mse=float(np.mean(((saved['dev']-saved['zero'])-(dev[:,:33].cpu().numpy()-ztarget))**2)),optimization_still_improving=curve[-1]['calibration']<.9*curve[12]['calibration'])
        return ce['primary']
    for arm in ARMS:
        vals=[]
        for lr in (.001,.003):
            tag=f'{arm}_pilot_{lr}';vals.append((run(arm,81101,lr,1024,tag,False),lr))
        selected[arm]=min(vals)[1];pilots[arm]=vals
    write('selection.json',dict(pilots=pilots,selected=selected,rule='final calibration only; lowerlr tie'))
    for seed in SEEDS:
        for arm in ARMS:run(arm,seed,selected[arm],4096,f'{arm}_{seed}',True)
    write('curves.json',curves);write('run_index.json',run_index);write('records.json',records)
    summary=summarize(records,cheap_cal,cheap_dev);write('summary.json',summary);write('cheap_controls.json',dict(cal=cheap_cal,dev=cheap_dev))
    return dict(summary=summary,selected_lr=selected,run_count=len(run_index),checkpoint_count=len(list(OUT.glob('*.pt'))),peak_cuda_allocated_bytes=torch.cuda.max_memory_allocated(),peak_cuda_reserved_bytes=torch.cuda.max_memory_reserved())
if __name__=='__main__':main(work)
