"""The single frozen D2 training comparison; no extensions or DEV tuning."""
import json,time
from pathlib import Path
import numpy as np
import torch
import data,learning,metrics,model
from runtime import main,target,ROOT,M,OUT,write,save_npz,save_torch,progress,deadline,sha,verified_target

def work():
    learning.configure();device='cuda';assert torch.cuda.is_available()
    pm,profile=target();assert profile['resource_admission']['accepted']
    check_manifest,checks_report=verified_target(pm['target'],'checks');check_out=Path(check_manifest['output_directory'])
    train=dict(np.load(check_out/'train.npz'));cal=dict(np.load(check_out/'cal.npz'))
    split_hashes={n:sha(check_out/(n+'.npz')) for n in data.SPLITS}
    bound_hashes={Path(v['path']).name:v['sha256'] for v in checks_report['created_files']}
    assert all(h==bound_hashes[n+'.npz'] for n,h in split_hashes.items())
    write('data_manifest.json',dict(source=str(check_out),sha256=split_hashes,splits=data.SPLITS,development_role='fresh exploratory held-out trajectories, not historical protected tests'))
    initial={}
    for seed in [learning.PILOT_SEED,*learning.SEEDS]:
        for family in ['q_tree','c_multiscale']:
            base=model.create(family,seed);state={k:v.detach().clone() for k,v in base.state_dict().items()};initial[(family,seed)]=state
            save_torch(f'initial_{family}_{seed}.pt',state)
    records=[];cost={a:dict(profile['arm_profiles'][a],training_seconds=0.) for a in model.ARMS};curves={};selection={}
    def trainfit(arm,seed,lr,steps,tag):
        start=time.monotonic();m=model.create(arm,seed,device=device);family='q_tree' if arm.startswith('q') else 'c_multiscale'
        initial_state={k:v for k,v in initial[(family,seed)].items() if k in m.state_dict()};m.load_state_dict(initial_state,strict=True)
        opt=torch.optim.Adam(m.parameters(),lr=lr);rng=np.random.default_rng(seed);fitid=f'{arm}_{tag}_{seed}'
        curve=[];losses=[];fixed_initial=learning.predict(m,data.fixture(),64,device=device)
        logfile=OUT/(fitid+'_updates.jsonl');assert not logfile.exists()
        with logfile.open('x') as log:
            for step in range(steps+1):
                if step:
                    idx=rng.integers(0,len(train['y']),size=32);batch=model.tensor_data({k:v[idx] for k,v in train.items()},device)
                    loss,grad=learning.update(m,opt,batch);losses.append((loss,grad));log.write(json.dumps(dict(step=step,loss=loss,gradient_norm_before_clip=grad))+'\n')
                if step%500==0:
                    pred=learning.predict(m,cal,32,device=device);value=learning.bce(pred,cal['y'][:,64:96]);curve.append(dict(step=step,cal_bce=value))
                    save_torch(f'{fitid}_step{step}.pt',learning.checkpoint(m,opt,arm,seed,lr,step,rng));save_npz(f'{fitid}_step{step}_cal.npz',pred=pred);log.flush();deadline();progress(fit=fitid,step=step,cal_bce=value)
            final_fixture=learning.predict(m,data.fixture(),64,device=device)
            save_npz(fitid+'_cal.npz',pred=pred,fixture_initial=fixed_initial,fixture_final=final_fixture)
        learning.sync(device);elapsed=time.monotonic()-start;cost[arm]['training_seconds']+=elapsed
        rec=dict(fit_id=fitid,arm=arm,seed=seed,lr=lr,updates=steps,tag=tag,curve=curve,final_cal_bce=curve[-1]['cal_bce'],training_seconds=elapsed,final_checkpoint=f'{fitid}_step{steps}.pt',cal_predictions=fitid+'_cal.npz',ongoing_optimization_flag=bool(steps==8000 and curve[-1]['cal_bce']<.9*next(x['cal_bce'] for x in curve if x['step']==6000)))
        write(fitid+'_record.json',rec);records.append(rec);curves[fitid]=curve
        return rec
    for arm in model.ARMS:
        pilots=[trainfit(arm,learning.PILOT_SEED,lr,1000,'pilot'+str(i)) for i,lr in enumerate(learning.LRS)]
        chosen=min(pilots,key=lambda r:(r['final_cal_bce'],r['lr']));selection[arm]=chosen['lr']
        for seed in learning.SEEDS:trainfit(arm,seed,chosen['lr'],8000,'final')
    cal_scores={arm:[r['final_cal_bce'] for r in records if r['arm']==arm and r['tag']=='final'] for arm in model.ARMS}
    classical=min(['c_multiscale','c_gru'],key=lambda a:(np.mean(cal_scores[a]),a))
    write('selection_lock.json',dict(lr=selection,cal_scores=cal_scores,selected_classical=classical,no_development_predictions_examined=True,completed_fits=len(records)))
    # Only after the irrevocable selection record do we load DEV and form comparative predictions.
    references={};splits={}
    for name in ['dev_id','dev_gap']:
        splits[name]=dict(np.load(check_out/(name+'.npz')));references[name]=data.oracle(splits[name]);save_npz(name+'_reference.npz',prob=references[name])
    T=data.markov_fit(train);save_npz('markov_transition.npz',transition=T)
    results={};primary={a:[] for a in model.ARMS};secondary={a:dict(long=[],gap=[]) for a in model.ARMS};contrasts={}
    for rec in records:
        if rec['tag']!='final':continue
        arm=rec['arm'];m=model.create(arm,rec['seed'],device=device)
        checkpoint=torch.load(OUT/rec['final_checkpoint'],map_location=device,weights_only=False);m.load_state_dict(checkpoint['state'])
        key=rec['fit_id'];results[key]={}
        for name,arrays in splits.items():
            start=time.monotonic();p=learning.predict(m,arrays,64,device=device);learning.sync(device)
            save_npz(key+'_'+name+'.npz',pred=p);results[key][name]=dict(evaluation_seconds=time.monotonic()-start,full=metrics.summary(p,references[name],arrays['y'][:,64:]),primary=metrics.summary(p[:,:32],references[name][:,:32],arrays['y'][:,64:96]),long=metrics.summary(p[:,32:],references[name][:,32:],arrays['y'][:,96:128]))
        primary[arm].append(results[key]['dev_id']['primary']['kl']['mean']);secondary[arm]['long'].append(results[key]['dev_id']['long']['kl']['mean']);secondary[arm]['gap'].append(results[key]['dev_gap']['primary']['kl']['mean'])
        contrasts[(arm,rec['seed'])]=np.asarray(results[key]['dev_id']['primary']['kl']['per_trajectory']);deadline()
    simple={}
    for name,arrays in splits.items():
        p=data.markov_predict(T,arrays);persist=np.repeat(np.where(arrays['y'][:,63,None]>0,1-.001,.001),64,1)
        save_npz(name+'_simple.npz',markov=p,persistence=persist)
        simple[name]={k:metrics.summary(v[:,:32],references[name][:,:32],arrays['y'][:,64:96]) for k,v in [('markov',p),('persistence',persist)]}
    decision=metrics.decisions(primary,secondary,cal_scores,simple['dev_id']['markov']['kl']['mean'],cost)
    boots={other:metrics.bootstrap([contrasts[('q_tree',seed)]-contrasts[(other,seed)] for seed in learning.SEEDS]) for other in ['q_chain',classical]}
    result=dict(fits=records,learning_rates=selection,cal_scores=cal_scores,primary_kl=primary,secondary_kl=secondary,decision=decision,bootstrap=boots,simple=simple,per_fit_results=results,cost=cost,updates=sum(r['updates'] for r in records),checkpoints=sum(len(r['curve']) for r in records),split_manifest='data_manifest.json',interpretation='Producer outputs pending independent audit; no significance/planning/SOTA claim.')
    write('study_results.json',result);return result
if __name__=='__main__':main(work)
