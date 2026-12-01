"""Fixed, offline two-arm paired comparison. No host inference or validation fitting."""
import json,os,platform,sys,time,traceback
from pathlib import Path
import torch
from latent_core import sanitize,loss
from blind_core import LatentCore,ACTION_MEAN,ACTION_STD
from check_core import sha,digest,save_tensor

def sub(d,idx): return {k:v[idx] for k,v in d.items()}
def cpu(d): return {k:v.detach().cpu() for k,v in d.items()}
def errors(pred,targets,rows):
    f=(pred['features']-targets['features']).square().mean((-1,-2)).cpu()
    p=(pred['proprio']-targets['proprio']).square().mean(-1).cpu()
    assert torch.isfinite(f).all() and torch.isfinite(p).all()
    per=[{**row,'feature_mse':f[i].tolist(),'proprio_mse':p[i].tolist()} for i,row in enumerate(rows)]
    agg=[]
    for ep in dict.fromkeys(r['episode'] for r in rows):
        ix=[i for i,r in enumerate(rows) if r['episode']==ep]
        agg.append({'episode':ep,'split':rows[ix[0]]['split'],'windows':len(ix),'feature_mse_by_horizon':f[ix].mean(0).tolist(),'proprio_mse_by_horizon':p[ix].mean(0).tolist(),'feature_mse':float(f[ix].mean()),'proprio_mse':float(p[ix].mean())})
    return {'per_window':per,'per_trajectory':agg}

@torch.no_grad()
def evaluate(model,inputs,mode,stats,batch=4):
    outputs=[]
    for start in range(0,len(inputs['actions']),batch):
        x=sub(inputs,slice(start,start+batch));b=x['actions'].shape[0]
        if mode=='static':
            z=model.decode(model.initial_state(x['initial_features'],x['initial_proprio']))
            pred={k:v[:,None].expand(-1,3,*v.shape[1:]) for k,v in z.items()}
        else:
            if mode=='physical_zero':
                a=-torch.tensor(stats['action_mean'],device='cuda')/torch.tensor(stats['action_std'],device='cuda')
                x={**x,'actions':a.repeat(b,15,1).reshape(b,3,10)}
            elif mode=='time_reversed':x={**x,'actions':x['actions'].reshape(b,15,2).flip(1).reshape(b,3,10)}
            else:assert mode=='recorded'
            pred=model.rollout(**x)
        assert all(torch.isfinite(v).all() for v in pred.values())
        assert float((pred['probabilities'].sum((-1,-2))-1).abs().max())<1e-5
        outputs.append(cpu(pred))
    return {k:torch.cat([p[k] for p in outputs]) for k in outputs[0]}

def gradients(model,inputs,targets):
    model.zero_grad(set_to_none=True);v=loss(model,inputs,targets);v.backward()
    out={n:p.grad.detach().cpu().clone() for n,p in model.named_parameters()}
    assert all(torch.isfinite(v).all() for v in out.values())
    model.zero_grad(set_to_none=True);return out

def main():
    assert os.environ.get('SLURM_JOB_ID')
    run=Path(__file__).resolve().parent;m=json.loads((run/'manifest.json').read_text());cfg=json.loads((run/'config.json').read_text());out=Path(sys.argv[1]);assert out.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and not out.is_symlink()
    reference=json.loads((run/'reference_report.json').read_text());assert sha(run/'reference_report.json')==cfg['reference_report_sha256'] and reference['status']=='passed'
    references=[x for x in reference['created_files'] if Path(x['path']).name!='sanitized_data.pt'];assert len(references)==12
    allowed={str(Path(m['feature_cache']['path']).resolve()),*[str(Path(x['path']).resolve()) for x in references]};opened=[]
    def guard(event,args):
        if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(os.fsdecode(args[0]))
            if p.suffix in ('.pt','.pth','.safetensors','.ckpt'):
                rp=p.resolve();assert str(rp) in allowed or rp.is_relative_to(out),str(rp);opened.append(str(rp))
    sys.addaudithook(guard)
    torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'created_files':[],'runs':[], 'runtime':{'python':platform.python_version(),'torch':str(torch.__version__),'cuda':torch.version.cuda,'modules':os.environ.get('LOADEDMODULES',''),'threads':2,'deterministic':True,'tf32':False},'config_sha256':sha(run/'config.json')};started=time.monotonic()
    try:
        for n,h in m['sha256'].items():assert sha(run/n)==h,n
        assert sha(m['feature_cache']['path'])==m['feature_cache']['sha256']
        data=json.loads((run/'data_manifest.json').read_text());saved=torch.load(m['feature_cache']['path'],map_location='cpu',weights_only=True)
        assert saved['data_manifest_sha256']==sha(run/'data_manifest.json')
        rows=saved['rows'];expected=[{'episode':ep,'start':s,'split':split} for split in ('train','validation') for ep in data[split] for s in data['window_starts']]
        meta=[{k:r[k] for k in ('episode','start','split')} for r in rows];assert meta==expected and len(rows)==48
        assert set(data['train']).isdisjoint(data['validation'])
        stats=json.loads((run/'encoder_cache_report.json').read_text())['loading']['statistics']
        assert tuple(stats['action_mean'])==ACTION_MEAN and tuple(stats['action_std'])==ACTION_STD
        inputs=sanitize(rows);targets={'features':torch.stack([r['target_features'].clone() for r in rows]),'proprio':(torch.stack([r['target_states'].clone() for r in rows])-torch.tensor(stats['proprio_mean']))/torch.tensor(stats['proprio_std'])}
        assert {k:tuple(v.shape) for k,v in inputs.items()}=={'initial_features':(48,256,384),'initial_proprio':(48,2),'actions':(48,3,10)}
        assert targets['features'].shape==(48,3,256,384) and targets['proprio'].shape==(48,3,2)
        assert all(torch.isfinite(v).all() for v in (*inputs.values(),*targets.values()))
        poisoned=[{**r,'host_predictions':torch.full_like(r['host_predictions'],float('nan')),'target_features':torch.full_like(r['target_features'],float('nan')),'target_states':torch.full_like(r['target_states'],float('nan'))} for r in rows]
        assert all(torch.equal(inputs[k],sanitize(poisoned)[k]) for k in inputs)
        # Context only, same48rows/H3 patch-element average; never attached to inputs.
        host=torch.stack([r['host_predictions'] for r in rows]);host_f=(host-targets['features']).square().mean((-1,-2))
        report['host_context']=[{**r,'feature_mse_by_horizon':host_f[i].tolist()} for i,r in enumerate(meta)]
        save_tensor(out/'sanitized_data.pt',{'inputs':inputs,'targets':targets,'rows':meta,'statistics':stats,'source_sha256':m['feature_cache']['sha256']},report)
        with (out/'data_audit.json').open('x') as f:json.dump({'status':'passed','rows':meta,'input_keys':list(inputs),'target_boundary':'separate loss/evaluation only','host_boundary':'context metrics only','poison_invariance':True,'statistics':stats,'data_manifest_sha256':sha(run/'data_manifest.json')},f,indent=2)
        del rows,saved,poisoned,host,host_f
        train=[i for i,r in enumerate(meta) if r['split']=='train'];val=[i for i,r in enumerate(meta) if r['split']=='validation'];assert len(train)==36 and len(val)==12
        streams={}
        for seed in cfg['seeds']:
            g=torch.Generator().manual_seed(cfg['stream_seed_offset']+seed);batches=[]
            while len(batches)<cfg['steps']:
                perm=torch.randperm(36,generator=g).tolist();batches.extend([[train[i] for i in perm[j:j+4]] for j in range(0,36,4)])
            streams[str(seed)]=batches[:cfg['steps']];assert all(len(b)==4 and all(i in train for i in b) for b in streams[str(seed)])
        with (out/'batch_streams.json').open('x') as f:json.dump(streams,f)
        assert streams==json.loads((run/'reference_streams.json').read_text())
        reference_by_pair={(x['arm'],x['seed']):x for x in reference['runs']}
        # Prospective, no-fit persistence context, no future inputs.
        persistence={'features':inputs['initial_features'][:,None].expand(-1,3,-1,-1),'proprio':inputs['initial_proprio'][:,None].expand(-1,3,-1)}
        report['input_persistence_context']=errors(persistence,targets,meta)
        save_tensor(out/'persistence_predictions.pt',{'predictions':persistence,'rows':meta},report)
        del persistence
        target_cpu=targets;inputs={k:v.cuda() for k,v in inputs.items()};targets={k:v.cuda() for k,v in targets.items()};assert 'H100' in torch.cuda.get_device_name();report['device']=torch.cuda.get_device_name();report['data_preparation_seconds']=time.monotonic()-started
        for seed_index,seed in enumerate(cfg['seeds']):
            order=cfg['arms'] if seed_index%2==0 else list(reversed(cfg['arms']));paired_initial=[]
            for arm in order:
                torch.manual_seed(seed);torch.cuda.manual_seed_all(seed);model=LatentCore(arm).cuda();opt=torch.optim.Adam(model.parameters(),lr=cfg['learning_rate'],weight_decay=0)
                rec={'arm':arm,'seed':seed,'arm_order':order,'initial_sha256':digest(model),'parameters':sum(p.numel() for p in model.parameters()),'steps':[],'metrics':{}};report['runs'].append(rec);paired_initial.append(rec['initial_sha256']);assert rec['parameters']==72482
                assert rec['initial_sha256']==reference_by_pair[(arm,seed)]['initial_sha256']
                sample=sub(inputs,streams[str(seed)][0]);labels=sub(targets,streams[str(seed)][0]);g0=gradients(model,sample,labels)
                pred0=evaluate(model,inputs,'recorded',stats);rec['metrics']['initial_recorded']=errors(pred0,target_cpu,meta)
                save_tensor(out/f'{arm}_{seed}_initial.pt',{'model':cpu(model.state_dict()),'optimizer':opt.state_dict(),'step':0,'config':cfg,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'gradients':g0,'predictions':pred0},report)
                save_tensor(out/f'own_{arm}_{seed}_initial_recovery.pt',{'model':cpu(model.state_dict()),'optimizer':opt.state_dict(),'step':0,'config':cfg,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'gradients':g0},report)
                del pred0,g0
                torch.cuda.reset_peak_memory_stats();train_started=time.monotonic()
                for step,ix in enumerate(streams[str(seed)]):
                    batch=sub(inputs,ix);y=sub(targets,ix);opt.zero_grad(set_to_none=True);v=loss(model,batch,y);assert torch.isfinite(v);v.backward()
                    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
                    gn=torch.nn.utils.clip_grad_norm_(model.parameters(),cfg['gradient_clip_norm'],error_if_nonfinite=True);opt.step()
                    rec['steps'].append({'update':step+1,'loss':float(v.detach()),'gradient_norm_before_clip':float(gn)})
                    if (step+1)%100==0:print(json.dumps({'arm':arm,'seed':seed,'update':step+1,'loss':rec['steps'][-1]['loss']}),flush=True)
                torch.cuda.synchronize();rec['training_seconds']=time.monotonic()-train_started;rec['training_peak_allocated_bytes']=torch.cuda.max_memory_allocated();rec['training_peak_reserved_bytes']=torch.cuda.max_memory_reserved()
                assert len(rec['steps'])==500 and all(float(s['step'])==500 for s in opt.state.values())
                gf=gradients(model,sample,labels);preds={};preds['recorded']=evaluate(model,inputs,'recorded',stats);rec['metrics']['final_recorded']=errors(preds['recorded'],target_cpu,meta)
                for mode in cfg['evaluation_modes'][1:]:
                    preds[mode]=evaluate(model,sub(inputs,val),mode,stats);rec['metrics']['final_'+mode]=errors(preds[mode],sub(target_cpu,val),[meta[i] for i in val])
                assert all(torch.equal(preds[mode][k],preds['recorded'][k][val]) for mode in ('physical_zero','time_reversed') for k in preds[mode])
                rec['blinded_interventions_bit_exact']=True
                tiny=sub(inputs,[0,1])
                with torch.no_grad():
                    a=model.rollout(**tiny);b=model.rollout(**tiny);changed={**tiny,'actions':tiny['actions'].clone()};changed['actions'][:,-1]+=.3;c=model.rollout(**changed)
                    assert all(torch.equal(a[k],b[k]) and torch.equal(a[k][:,:-1],c[k][:,:-1]) for k in a)
                    rec['action_deltas']={k:float((a[k][:,-1]-c[k][:,-1]).abs().max()) for k in a}
                assert all(v==0 for v in rec['action_deltas'].values())
                rec['final_sha256']=digest(model);assert rec['final_sha256']!=rec['initial_sha256'];rec['repeat_prefix_passed']=True
                path=out/f'{arm}_{seed}_final.pt';save_tensor(path,{'model':cpu(model.state_dict()),'optimizer':opt.state_dict(),'step':500,'config':cfg,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'gradients':gf,'predictions':preds,'prediction_rows':{'recorded':meta,'other_modes':[meta[i] for i in val]}},report)
                save_tensor(out/f'own_{arm}_{seed}_final_recovery.pt',{'model':cpu(model.state_dict()),'optimizer':opt.state_dict(),'step':500,'config':cfg,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'gradients':gf},report)
                restored=LatentCore(arm).cuda();restored.load_state_dict(torch.load(path,map_location='cuda',weights_only=True)['model'],strict=True)
                with torch.no_grad():assert all(torch.equal(a[k],restored.rollout(**tiny)[k]) for k in a)
                rec['strict_restore_bit_exact']=True;del model,opt,restored,preds,gf,a,b,c,batch,y,v
                with (out/f'{arm}_{seed}_metrics.json').open('x') as f:json.dump(rec,f,indent=2)
            assert len(set(paired_initial))==1
        recovery=[]
        for item in references:
            source=Path(item['path']);assert sha(source)==item['sha256'];saved_ref=torch.load(source,map_location='cpu',weights_only=True)
            compact={k:v for k,v in saved_ref.items() if k not in ('predictions','prediction_rows')}
            target=out/('reference_'+source.stem+'_recovery.pt');save_tensor(target,compact,report)
            recovery.append({'source':str(source),'source_sha256':item['sha256'],'recovery':str(target),'recovery_sha256':sha(target),'excluded_fields':['predictions','prediction_rows'],'original_preserved':True});del saved_ref,compact
        with (out/'reference_recovery_manifest.json').open('x') as f:json.dump(recovery,f,indent=2)
        report['action_policy']='normalized physical-zero at every rollout transition, both training and evaluation; recorded/zero/reversed supplied-input predictions exactly invariant'
        assert len(report['runs'])==6;assert sha(m['feature_cache']['path'])==m['feature_cache']['sha256'];report['opened_tensor_paths']=sorted(set(opened));report['total_optimizer_updates']=3000;report['status']='passed'
    except Exception as e:report.update(status='failed',error=repr(e),traceback=traceback.format_exc());raise
    finally:
        report['elapsed_seconds']=time.monotonic()-started
        with (out/'report.json').open('x') as f:json.dump(report,f,indent=2)
        print(json.dumps({'status':report['status'],'elapsed_seconds':report['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
