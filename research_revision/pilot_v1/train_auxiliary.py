"""Fixed paired auxiliary engineering run. No host model or asset fetch is used."""
from pathlib import Path
import os,sys,json,hashlib,time,traceback,platform
import torch
from qiwm_nibi.auxiliary import AuxiliaryBelief,bin_position,pilot_loss

def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb')as f:
        for b in iter(lambda:f.read(1024**2),b''):h.update(b)
    return h.hexdigest()

def digest(model):
    h=hashlib.sha256()
    for k,v in sorted(model.state_dict().items()):h.update(k.encode());h.update(v.detach().cpu().numpy().tobytes())
    return h.hexdigest()

def subset(batch,index):return {k:v[index] for k,v in batch.items()}

@torch.no_grad()
def evaluate(model,batch):
    model.eval()
    p,res=model.rollout(batch['initial_features'],batch['initial_proprio'],batch['actions'])
    labels=batch['labels'];ix=labels[...,0]*4+labels[...,1]
    prob=p.flatten(-2).gather(-1,ix.unsqueeze(-1)).squeeze(-1)
    _,q=model.filter_sequence(batch['initial_features'],batch['initial_proprio'],batch['actions'],labels)
    metrics={'nll':-prob.clamp_min(1e-8).log().mean(1),
             'feature_mse':(batch['host_predictions']+res-batch['target_features']).square().mean((1,2,3)),
             'observation_nll':-q.log().mean(1),
             'raw_zero_count':(prob==0).sum(1)}
    assert torch.isfinite(p).all() and (p>=0).all()
    err=float((p.sum((-1,-2))-1).abs().max());assert err<=1e-5
    for v in metrics.values():assert torch.isfinite(v).all()
    return {k:v.cpu().tolist() for k,v in metrics.items()},p.cpu(),res.cpu(),err

def main():
    assert os.environ.get('SLURM_JOB_ID')
    def offline(event,args):
        if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden in pilot')
    sys.addaudithook(offline)
    torch.set_num_threads(2);torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    run=Path(__file__).resolve().parent;cfg=json.loads((run/'config.json').read_text());manifest=json.loads((run/'manifest.json').read_text())
    output=Path(sys.argv[1]);assert output.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and not output.is_symlink() and output.stat().st_uid==os.getuid()
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'config_sha256':sha(run/'config.json'),'arms':[],'created_files':[],
            'runtime':{'python':platform.python_version(),'torch':str(torch.__version__),'cuda_build':torch.version.cuda,'modules':os.environ.get('LOADEDMODULES','').split(':'),'deterministic_algorithms':True,'tf32':False,'threads':torch.get_num_threads()}};start=time.monotonic()
    try:
        cache=Path(manifest['feature_cache']['path']);assert cache.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and cache.stat().st_uid==os.getuid()
        assert sha(cache)==manifest['feature_cache']['sha256'];report['cache_sha256_before']=sha(cache)
        saved=torch.load(cache,map_location='cpu',weights_only=True)
        assert saved['data_manifest_sha256']==sha(run/'data_manifest.json')
        rows=saved['rows'];report['windows']=[{k:r[k] for k in ('episode','start','split')} for r in rows]
        batch={k:torch.stack([r[k]for r in rows]).cuda() for k in ('initial_features','initial_proprio','actions','host_predictions','target_features')}
        batch['labels']=bin_position(torch.stack([r['target_states']for r in rows])).cuda()
        train=torch.tensor([i for i,r in enumerate(rows)if r['split']=='train'],device='cuda');assert len(train)==36 and len(rows)==48
        report['untouched_host_feature_mse']=(batch['host_predictions']-batch['target_features']).square().mean((1,2,3)).cpu().tolist()
        host_before=hashlib.sha256(batch['host_predictions'].cpu().numpy().tobytes()).hexdigest()
        counts=[]
        for seed in cfg['seeds']:
            generator=torch.Generator().manual_seed(10000+seed);indices=[]
            while len(indices)<cfg['steps']*cfg['batch_size']:indices.extend(torch.randperm(len(train),generator=generator).tolist())
            indices=indices[:cfg['steps']*cfg['batch_size']]
            stream_sha=hashlib.sha256(json.dumps(indices).encode()).hexdigest()
            for arm in cfg['arms']:
                torch.manual_seed(seed);torch.cuda.manual_seed_all(seed)
                model=AuxiliaryBelief(arm,cfg['feature_dim'],cfg['hidden']).cuda()
                optimizer=torch.optim.Adam(model.parameters(),lr=cfg['learning_rate'],weight_decay=cfg['weight_decay'])
                count=sum(p.numel()for p in model.parameters());counts.append(count)
                record={'arm':arm,'seed':seed,'parameter_count':count,'batch_stream_sha256':stream_sha,'initial_state_sha256':digest(model),'loss_trace':[]}
                report['arms'].append(record)
                initial,initial_p,initial_res,_=evaluate(model,batch);record['initial_metrics']=initial
                torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();started=time.monotonic()
                for step in range(cfg['steps']):
                    model.train();idx=train[torch.tensor(indices[step*4:(step+1)*4],device='cuda')]
                    optimizer.zero_grad(set_to_none=True);loss,parts=pilot_loss(model,subset(batch,idx))
                    assert torch.isfinite(loss);loss.backward()
                    grad={}
                    for name,p in model.named_parameters():
                        assert p.grad is not None and torch.isfinite(p.grad).all(),name
                        if step in (0,cfg['steps']-1):grad[name]=float(p.grad.norm())
                    total_norm=torch.nn.utils.clip_grad_norm_(model.parameters(),cfg['gradient_clip_norm'],error_if_nonfinite=True)
                    optimizer.step()
                    if step==0:record['initial_gradient_norms']=grad
                    if step==cfg['steps']-1:record['last_gradient_norms']=grad
                    if step%20==0 or step==cfg['steps']-1:
                        item={'step':step+1,'loss':float(loss.detach()),'gradient_norm_before_clip':float(total_norm),**{k:float(v.detach())for k,v in parts.items()}}
                        record['loss_trace'].append(item);print(json.dumps({'arm':arm,'seed':seed,**item}),flush=True)
                torch.cuda.synchronize();record['train_seconds']=time.monotonic()-started
                torch.cuda.synchronize();eval_started=time.monotonic()
                final,p,res,err=evaluate(model,batch)
                torch.cuda.synchronize();record['final_48window_evaluation_seconds']=time.monotonic()-eval_started
                record['final_metrics']=final;record['max_normalization_error']=err
                # Final-model diagnostic on the first fixed training batch; no optimizer step.
                optimizer.zero_grad(set_to_none=True)
                first=train[torch.tensor(indices[:cfg['batch_size']],device='cuda')]
                diagnostic,_=pilot_loss(model,subset(batch,first));diagnostic.backward()
                record['final_first_batch_gradient_diagnostics']={}
                for name,param in model.named_parameters():
                    assert param.grad is not None and torch.isfinite(param.grad).all()
                    record['final_first_batch_gradient_diagnostics'][name]={'norm':float(param.grad.norm()),'exact_zero_entries':int((param.grad==0).sum()),'entries':param.numel()}
                tiny=subset(batch,slice(0,2))
                with torch.no_grad():
                    p1,r1=model.rollout(tiny['initial_features'],tiny['initial_proprio'],tiny['actions'])
                    p2,r2=model.rollout(tiny['initial_features'],tiny['initial_proprio'],tiny['actions'])
                    torch.testing.assert_close(p1,p2,atol=1e-6,rtol=0);torch.testing.assert_close(r1,r2,atol=1e-6,rtol=0)
                    changed=tiny['actions'].clone();changed[:,-1]=changed[:,-1].roll(1,-1)
                    pc,rc=model.rollout(tiny['initial_features'],tiny['initial_proprio'],changed)
                    torch.testing.assert_close(p1[:,:-1],pc[:,:-1],atol=1e-6,rtol=0);torch.testing.assert_close(r1[:,:-1],rc[:,:-1],atol=1e-6,rtol=0)
                    record['repeat_and_prefix_passed']=True
                    record['last_action_response_maxabs']=float((p1[:,-1]-pc[:,-1]).abs().max())
                    c=saved['candidate'];ca=c['actions'].cuda()
                    torch.cuda.synchronize();candidate_started=time.monotonic()
                    cost=model.candidate_cost(c['initial_features'].cuda().expand(4,-1,-1),c['initial_proprio'].cuda().expand(4,-1),ca,c['host_predictions'].cuda(),c['goal_features'].cuda(),bin_position(c['goal_state']).cuda(),cfg['candidate_beta'])
                    torch.cuda.synchronize();record['four_candidate_interface_seconds']=time.monotonic()-candidate_started
                    assert torch.isfinite(cost).all();record['candidate_costs']={n:float(v)for n,v in zip(c['names'],cost)}
                    record['candidate_rank']=cost.argsort().cpu().tolist()
                    cp,_=model.rollout(c['initial_features'].cuda().expand(4,-1,-1),c['initial_proprio'].cuda().expand(4,-1),ca)
                    record['candidate_terminal_probabilities']=cp[:,-1].cpu().tolist()
                    record['candidate_action_response_maxabs']=float((cp[0]-cp[2]).abs().max())
                record['peak_cuda_allocated_bytes']=torch.cuda.max_memory_allocated()
                checkpoint=output/f'{arm}_{seed}_final.pt'
                with checkpoint.open('xb')as f:torch.save({'model':model.state_dict(),'optimizer':optimizer.state_dict(),'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state(),'step':cfg['steps'],'config':cfg,'initial_probabilities':initial_p,'initial_residuals':initial_res,'probabilities':p,'residuals':res},f)
                restored=AuxiliaryBelief(arm,cfg['feature_dim'],cfg['hidden']).cuda()
                restored.load_state_dict(torch.load(checkpoint,map_location='cuda',weights_only=True)['model'],strict=True)
                assert digest(restored)==digest(model);record['checkpoint_state_equal']=True;record['final_state_sha256']=digest(model)
                report['created_files'].append({'path':str(checkpoint),'sha256':sha(checkpoint),'bytes':checkpoint.stat().st_size})
                del model,optimizer,restored,p,res
        assert len(set(counts))==1
        assert {(a['arm'],a['seed']) for a in report['arms']}=={('psc',17),('tt',17),('psc',29),('tt',29)}
        for seed in cfg['seeds']:
            pair=[a for a in report['arms'] if a['seed']==seed]
            assert pair[0]['batch_stream_sha256']==pair[1]['batch_stream_sha256']
            assert pair[0]['initial_state_sha256']==pair[1]['initial_state_sha256']
        report['matched_initial_weights_and_batch_streams']=True
        assert hashlib.sha256(batch['host_predictions'].cpu().numpy().tobytes()).hexdigest()==host_before
        report['cache_sha256_after']=sha(cache);assert report['cache_sha256_after']==report['cache_sha256_before']
        report.update(status='passed',torch_version=torch.__version__,gpu=torch.cuda.get_device_name(),elapsed_seconds=time.monotonic()-start,host_inputs_unchanged=True)
    except Exception as e:
        report.update(status='failed',error=repr(e),traceback=traceback.format_exc(),elapsed_seconds=time.monotonic()-start)
        raise
    finally:
        with(output/'report.json').open('x')as f:json.dump(report,f,indent=2)
if __name__=='__main__':main()
