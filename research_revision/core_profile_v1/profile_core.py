"""Exactly 13 optimizer updates/arm: correctness and cost, not trained-model evaluation."""
import hashlib,json,os,platform,statistics,sys,time,traceback
from pathlib import Path
import torch
from latent_core import LatentCore,loss
from check_core import sha,digest,behavior,save_tensor


def subset(data,indices):return {k:v[indices] for k,v in data.items()}


def main():
    assert os.environ.get('SLURM_JOB_ID')
    run=Path(__file__).resolve().parent;cfg=json.loads((run/'config.json').read_text());manifest=json.loads((run/'manifest.json').read_text());outdir=Path(sys.argv[1])
    assert outdir.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and not outdir.is_symlink()
    allowed_pt={str(Path(x['path']).resolve()) for x in manifest['cpu_artifacts'].values()}
    opened_pt=[]
    def audit(event,args):
        if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(os.fsdecode(args[0]))
            if p.suffix in ('.pt','.pth','.safetensors','.ckpt'):
                resolved=str(p.resolve())
                if resolved not in allowed_pt and not p.resolve().is_relative_to(outdir.resolve()):raise RuntimeError('unapproved tensor file '+resolved)
                opened_pt.append(resolved)
    sys.addaudithook(audit)
    torch.set_num_threads(2);torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'arms':{},'created_files':[],
            'config_sha256':sha(run/'config.json'),'runtime':{'python':platform.python_version(),'torch':str(torch.__version__),'cuda':torch.version.cuda,'modules':os.environ.get('LOADEDMODULES','').split(':'),'tf32':False,'deterministic':True,'threads':2},
            'cost_scope':'cached frozen encoder; both cores resident; no encoder or host predictor execution; synchronized full-step checks/optimizer included'}
    start=time.monotonic()
    try:
        for name,expected in manifest['sha256'].items():assert sha(run/name)==expected,name
        for item in manifest['cpu_artifacts'].values():assert sha(item['path'])==item['sha256']
        bundle=torch.load(manifest['cpu_artifacts']['bundle.pt']['path'],weights_only=True,map_location='cpu')
        refs=torch.load(manifest['cpu_artifacts']['cpu_references.pt']['path'],weights_only=True,map_location='cpu')
        assert set(bundle['inputs'])=={'initial_features','initial_proprio','actions'} and set(bundle['targets'])=={'features','proprio'}
        inputs={k:v.cuda() for k,v in bundle['inputs'].items()};targets={k:v.cuda() for k,v in bundle['targets'].items()}
        report['common_tensor_bytes']=sum(v.numel()*v.element_size() for v in (*inputs.values(),*targets.values()))
        report['device']=torch.cuda.get_device_name();assert 'H100' in report['device']
        tiny=subset(inputs,slice(0,2));models={};optimizers={};initial=[]
        for arm in cfg['arms']:
            torch.manual_seed(cfg['seed']);torch.cuda.manual_seed_all(cfg['seed']);model=LatentCore(arm).cuda()
            # Compare nonzero operators, not identity-only initialization.
            model.load_state_dict(refs[arm]['model'],strict=True)
            with torch.no_grad():
                predictions=model.rollout(**tiny);differences={}
                for key,value in predictions.items():
                    reference=refs[arm]['outputs'][key].cuda();torch.testing.assert_close(value,reference,atol=cfg['gates']['cpu_gpu_atol'],rtol=cfg['gates']['cpu_gpu_rtol'])
                    differences[key]=float((value-reference).abs().max())
            del predictions
            torch.manual_seed(cfg['seed']);torch.cuda.manual_seed_all(cfg['seed']);model=LatentCore(arm).cuda();models[arm]=model
            optimizers[arm]=torch.optim.Adam(model.parameters(),lr=cfg['learning_rate'],weight_decay=cfg['weight_decay'])
            initial.append(digest(model));count=sum(p.numel() for p in model.parameters());assert count==72482
            report['arms'][arm]={'parameters':count,'parameter_bytes':sum(p.numel()*p.element_size() for p in model.parameters()),'buffer_bytes':sum(p.numel()*p.element_size() for p in model.buffers()),'cpu_gpu_maxabs':differences,'initial_parameters_sha256':initial[-1],'steps':[],'forward_seconds':[]}
            save_tensor(outdir/f'{arm}_initial.pt',{'model':model.state_dict(),'optimizer':optimizers[arm].state_dict(),'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'step':0,'config':cfg},report)
        assert len(set(initial))==1
        torch.cuda.synchronize();report['both_models_inputs_initial_allocated_bytes']=torch.cuda.memory_allocated()
        for step in range(cfg['warmup_updates_per_arm']+cfg['timed_updates_per_arm']):
            indices=[0,1] if step%2==0 else [2,3];batch=subset(inputs,indices);labels=subset(targets,indices)
            order=cfg['arms'] if step%2==0 else list(reversed(cfg['arms']))
            for arm in order:
                model=models[arm];optimizer=optimizers[arm];record=report['arms'][arm]
                torch.cuda.synchronize();before=torch.cuda.memory_allocated();torch.cuda.reset_peak_memory_stats();started=time.perf_counter()
                optimizer.zero_grad(set_to_none=True);value=loss(model,batch,labels);assert torch.isfinite(value);value.backward()
                norms={n:float(p.grad.norm()) for n,p in model.named_parameters()}
                assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
                for prefix in ('bridge','transition.2','readout','visual','proprio'):
                    assert sum(v for n,v in norms.items() if n.startswith(prefix))>0,prefix
                gradnorm=torch.nn.utils.clip_grad_norm_(model.parameters(),cfg['gradient_clip_norm'],error_if_nonfinite=True);optimizer.step()
                torch.cuda.synchronize();elapsed=time.perf_counter()-started
                item={'update':step+1,'warmup':step<cfg['warmup_updates_per_arm'],'indices':indices,'arm_order':order,'loss':float(value.detach()),'seconds':elapsed,'gradient_norm_before_clip':float(gradnorm),'baseline_allocated_bytes':before,'peak_allocated_bytes':torch.cuda.max_memory_allocated(),'incremental_peak_allocated_bytes':torch.cuda.max_memory_allocated()-before,'peak_reserved_bytes':torch.cuda.max_memory_reserved()}
                record['steps'].append(item)
                if step in (0,12):record['initial_gradients' if step==0 else 'last_gradients']={n:{'norm':norms[n],'zero_entries':int((p.grad==0).sum()),'entries':p.numel()} for n,p in model.named_parameters()}
                print(json.dumps({'arm':arm,**item}),flush=True)
            del batch,labels,value
        for arm in cfg['arms']:
            model=models[arm];record=report['arms'][arm];model.eval()
            with torch.no_grad():
                record['post_update_behavior'],predictions=behavior(model,tiny)
                for _ in range(cfg['inference_repeats_per_arm']):
                    torch.cuda.synchronize();started=time.perf_counter();inference=model.rollout(**tiny);torch.cuda.synchronize();record['forward_seconds'].append(time.perf_counter()-started)
                del inference
            times=[v['seconds'] for v in record['steps'] if not v['warmup']]
            record['timed_step_summary']={'median':statistics.median(times),'minimum':min(times),'maximum':max(times),'count':len(times)}
            record['forward_summary']={'median':statistics.median(record['forward_seconds']),'minimum':min(record['forward_seconds']),'maximum':max(record['forward_seconds'])}
            record['final_parameters_sha256']=digest(model);assert record['final_parameters_sha256']!=record['initial_parameters_sha256']
            path=outdir/f'{arm}_final.pt'
            save_tensor(path,{'model':model.state_dict(),'optimizer':optimizers[arm].state_dict(),'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'step':13,'config':cfg,'outputs':predictions},report)
            restored=LatentCore(arm).cuda();restored.load_state_dict(torch.load(path,map_location='cuda',weights_only=True)['model'],strict=True)
            assert digest(restored)==digest(model)
            with torch.no_grad():
                restored_outputs=restored.rollout(**tiny)
                assert all(torch.equal(v,restored_outputs[k]) for k,v in predictions.items())
            record['strict_restore_bit_exact']=True
            del restored,predictions,restored_outputs
        for item in manifest['cpu_artifacts'].values():assert sha(item['path'])==item['sha256']
        report['opened_tensor_paths']=sorted(set(opened_pt));report['total_optimizer_updates']=26;report['status']='passed'
    except Exception as e:
        report.update(status='failed',error=repr(e),traceback=traceback.format_exc());raise
    finally:
        report['elapsed_seconds']=time.monotonic()-start
        with (outdir/'report.json').open('x') as f:json.dump(report,f,indent=2)
        print(json.dumps({'status':report['status'],'elapsed_seconds':report['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
