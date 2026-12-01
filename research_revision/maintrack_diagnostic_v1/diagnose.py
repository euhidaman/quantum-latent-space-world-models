"""Frozen failure diagnostic. Execute only in approved GPU allocation."""
import ast, hashlib, io, json, os, platform, sys, time, traceback, zipfile
from pathlib import Path
import torch
from models import PatchGRU
from latent_core import LatentCore, sanitize
from check_core import sha, digest


def cpu(x):
    if isinstance(x, torch.Tensor): return x.detach().cpu()
    if isinstance(x, dict): return {k:cpu(v) for k,v in x.items()}
    if isinstance(x, list): return [cpu(v) for v in x]
    return x


def subset(x, ix): return {k:v[ix] for k,v in x.items()}


def metrics(pred, target, rows):
    f=(pred['features'].double()-target['features'].double()).square().mean((-1,-2)).cpu()
    p=(pred['proprio'].double()-target['proprio'].double()).square().mean(-1).cpu()
    assert torch.isfinite(f).all() and torch.isfinite(p).all()
    if f.ndim==1:f=f[:,None];p=p[:,None]
    windows=[{**row,'feature_mse':f[i].tolist(),'proprio_mse':p[i].tolist()} for i,row in enumerate(rows)]
    trajectories=[]
    for ep in dict.fromkeys(r['episode'] for r in rows):
        ids=[i for i,r in enumerate(rows) if r['episode']==ep]
        trajectories.append({'episode':ep,'split':rows[ids[0]]['split'],
                             'feature_mse':f[ids].mean(0).tolist(),'proprio_mse':p[ids].mean(0).tolist()})
    return {'per_window':windows,'per_trajectory':trajectories,
            'feature_mse':f.mean(0).tolist(),'proprio_mse':p.mean(0).tolist()}


@torch.no_grad()
def predict(model, inputs, h0=False, batch=3):
    pieces=[]
    for start in range(0,len(inputs['actions']),batch):
        x=subset(inputs,slice(start,start+batch))
        if h0:
            z=model.decode(model.initial_state(x['initial_features'],x['initial_proprio']))
            z={k:z[k] for k in ('features','proprio')}
        else:z=model.rollout(**x)
        assert all(torch.isfinite(v).all() for v in z.values())
        pieces.append(cpu(z))
    return {k:torch.cat([p[k] for p in pieces]) for k in pieces[0]}


def main():
    assert os.environ.get('SLURM_JOB_ID')
    run=Path(__file__).resolve().parent
    manifest=json.loads((run/'manifest.json').read_text())
    cfg=json.loads((run/'config.json').read_text())
    out=Path(sys.argv[1])
    assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
    allowed={manifest['feature_cache']['path'],manifest['raw_archive']['path'],
             *(x['path'] for x in manifest['old_checkpoints'])}
    def guard(event,args):
        if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
        if event=='open' and isinstance(args[0],(str,bytes)):
            p=Path(os.fsdecode(args[0])).resolve()
            if p.suffix in ('.pt','.pth','.ckpt','.safetensors','.zip'):
                assert str(p) in allowed or p.is_relative_to(out),str(p)
    sys.addaudithook(guard)
    torch.set_num_threads(2)
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'runs':[],'created_files':[],
            'runtime':{'python':platform.python_version(),'torch':str(torch.__version__),
                       'cuda':torch.version.cuda,'threads':2,'deterministic':True,'tf32':False},
            'manifest_sha256':sha(run/'manifest.json'),'config_sha256':sha(run/'config.json')}
    started=time.monotonic()
    def save(name,value):
        path=out/name
        with path.open('xb') as f:torch.save(cpu(value),f)
        report['created_files'].append({'path':str(path),'sha256':sha(path),'bytes':path.stat().st_size})
    try:
        for n,h in manifest['sha256'].items():assert sha(run/n)==h,n
        assert sha(manifest['feature_cache']['path'])==manifest['feature_cache']['sha256']
        data=json.loads((run/'data_manifest.json').read_text())
        cache=torch.load(manifest['feature_cache']['path'],weights_only=True,map_location='cpu')
        assert cache['data_manifest_sha256']==sha(run/'data_manifest.json')
        rows=cache['rows'];meta=[{k:r[k] for k in ('episode','start','split')} for r in rows]
        expected=[{'episode':ep,'start':t,'split':split} for split in ('train','validation')
                  for ep in data[split] for t in data['window_starts']]
        assert meta==expected and len(rows)==48 and set(data['train']).isdisjoint(data['validation'])
        stats=json.loads((run/'encoder_cache_report.json').read_text())['loading']['statistics']
        # Exact cached action/state alignment; small approved ZIP members only.
        raw={}
        with zipfile.ZipFile(manifest['raw_archive']['path']) as z:
            for key in ('states','actions'):
                member='wall_single/'+key+'.pth';assert z.getinfo(member).file_size<32*1024**2
                blob=z.read(member);assert hashlib.sha256(blob).hexdigest()==data['member_sha256'][member]
                raw[key]=torch.load(io.BytesIO(blob),weights_only=True,map_location='cpu')
        for r in rows:
            ep,t=r['episode'],r['start']
            assert torch.equal(r['actions'],((raw['actions'][ep,t:t+15]-torch.tensor(stats['action_mean']))
                                             /torch.tensor(stats['action_std'])).reshape(3,10))
            assert torch.equal(r['target_states'],raw['states'][ep,torch.tensor([t+5,t+10,t+15])])
            assert torch.equal(r['initial_proprio'],(raw['states'][ep,t]-torch.tensor(stats['proprio_mean']))
                               /torch.tensor(stats['proprio_std']))
        for i in range(0,48,3):
            for a,b in ((i,i+1),(i+1,i+2)):assert torch.equal(rows[a]['target_features'][-1],rows[b]['initial_features'])
        inputs=sanitize(rows)
        poisoned=[{**r,'target_features':torch.full_like(r['target_features'],float('nan')),
                   'host_predictions':torch.full_like(r['host_predictions'],float('nan'))} for r in rows]
        assert all(torch.equal(inputs[k],sanitize(poisoned)[k]) for k in inputs)
        targets={'features':torch.stack([r['target_features'] for r in rows]),
                 'proprio':(torch.stack([r['target_states'] for r in rows])-torch.tensor(stats['proprio_mean']))
                            /torch.tensor(stats['proprio_std'])}
        assert inputs['actions'].shape==(48,3,10) and inputs['initial_features'].shape==(48,256,384)
        assert targets['features'].shape==(48,3,256,384) and targets['proprio'].shape==(48,3,2)
        assert all(torch.isfinite(v).all() for v in (*inputs.values(),*targets.values()))
        # No host-derived features enter the inference whitelist.
        save('data.pt',{'inputs':inputs,'targets':targets,'rows':meta,'statistics':stats})
        train=[i for i,r in enumerate(meta) if r['split']=='train']
        dev=[i for i,r in enumerate(meta) if r['split']=='validation']
        tiny=[i for i,r in enumerate(meta) if r['episode']==0]
        assert tiny==[0,1,2] and len(train)==36 and len(dev)==12
        report['data_audit']={'status':'passed','rows':meta,'raw_member_hashes':data['member_sha256'],
                              'shared_boundary_features_exact':True,'target_poison_invariance':True,
                              'development_only':True,'untouched_test_accessed':False,
                              'statistics':stats}
        persistence={'features':inputs['initial_features'][:,None].expand_as(targets['features']),
                     'proprio':inputs['initial_proprio'][:,None].expand_as(targets['proprio'])}
        report['persistence']={name:metrics(subset(persistence,ix),subset(targets,ix),[meta[i] for i in ix])
                               for name,ix in (('tiny',tiny),('train',train),('development',dev))}
        initial_target={'features':inputs['initial_features'],'proprio':inputs['initial_proprio']}
        report['initial_patch_variance']=float((inputs['initial_features']-inputs['initial_features'].mean(1,keepdim=True)).square().mean())
        report['h0_target_energy']={k:float(v[tiny].double().square().mean()) for k,v in initial_target.items()}
        host={'features':torch.stack([r['host_predictions'] for r in rows]),'proprio':persistence['proprio']}
        report['host_feature_context']=metrics(subset(host,dev),subset(targets,dev),[meta[i] for i in dev])['feature_mse']
        del cache,rows,poisoned,raw,host
        device='cuda';assert 'H100' in torch.cuda.get_device_name()
        report['device']=torch.cuda.get_device_name()
        gx={k:v.to(device) for k,v in inputs.items()};gy={k:v.to(device) for k,v in targets.items()}
        # Existing checkpoints: six fresh no-fit forwards, with H0/dynamics error decomposition.
        report['old_core_audit']=[]
        for ref in manifest['old_checkpoints']:
            assert sha(ref['path'])==ref['sha256']
            ck=torch.load(ref['path'],weights_only=True,map_location='cpu')
            model=LatentCore(ref['arm']).to(device);model.load_state_dict(ck['model'],strict=True)
            before=digest(model);h0=predict(model,gx,True);pred=predict(model,gx)
            rec={**ref,'weight_digest_before':before,'h0':{},'future':{},'decomposition':{}}
            for split,ix in (('train',train),('development',dev)):
                rec['h0'][split]=metrics(subset(h0,ix),subset(initial_target,ix),[meta[i] for i in ix])
                rec['future'][split]=metrics(subset(pred,ix),subset(targets,ix),[meta[i] for i in ix])
                terms={}
                for key in ('features','proprio'):
                    e0=(h0[key][ix]-initial_target[key][ix]).double()[:,None]
                    ed=(pred[key][ix]-h0[key][ix,None]).double()-(targets[key][ix]-initial_target[key][ix,None]).double()
                    axes=tuple(i for i in range(e0.ndim) if i!=1)
                    a=e0.square().mean(axes);b=ed.square().mean(axes);c=2*(e0*ed).mean(axes)
                    total=(pred[key][ix].double()-targets[key][ix].double()).square().mean(axes)
                    torch.testing.assert_close(a+b+c,total,atol=3e-6,rtol=1e-5)
                    terms[key]={'initial_reconstruction':a.tolist(),'displacement':b.tolist(),'cross_term':c.tolist(),'total':total.tolist()}
                rec['decomposition'][split]=terms
            assert digest(model)==before
            rec['weights_unchanged']=True
            assert sha(ref['metrics_path'])==ref['metrics_sha256']
            previous=json.loads(Path(ref['metrics_path']).read_text())['metrics']['final_recorded']['per_trajectory']
            maxdiff=0.
            for split in ('train','development'):
                for current in rec['future'][split]['per_trajectory']:
                    old=next(v for v in previous if v['episode']==current['episode'])
                    for key in ('feature','proprio'):
                        v=torch.tensor(current[key+'_mse'],dtype=torch.float64)
                        w=torch.tensor(old[key+'_mse_by_horizon'],dtype=torch.float64)
                        torch.testing.assert_close(v,w,atol=3e-6,rtol=1e-5)
                        maxdiff=max(maxdiff,float((v-w).abs().max()))
            rec['previous_metric_parity']={'passed':True,'max_absolute_difference':maxdiff,'atol':3e-6,'rtol':1e-5}
            save(f"old_{ref['arm']}_{ref['seed']}_audit.pt",{'h0':h0,'future':pred,'rows':meta})
            report['old_core_audit'].append(rec);del model,ck,pred,h0
        report['streams']={}
        for seed in cfg['seeds']:
            g=torch.Generator().manual_seed(cfg['stream_seed_offset']+seed);batches=[]
            while len(batches)<cfg['development_steps']:
                p=torch.randperm(36,generator=g).tolist()
                batches.extend([[train[i] for i in p[j:j+3]] for j in range(0,36,3)])
            report['streams'][str(seed)]=batches[:cfg['development_steps']]
        for phase in ('h0','tiny','development'):
            arms=['orthogonal_h0'] if phase=='h0' else cfg['arms']
            steps=cfg[phase+'_steps']
            for seed in cfg['seeds']:
                initial_digests=[]
                for arm in arms:
                    torch.manual_seed(seed);torch.cuda.manual_seed_all(seed)
                    model=(LatentCore('orthogonal') if phase=='h0' else PatchGRU(arm)).to(device)
                    if phase=='h0':
                        for p in model.transition.parameters():p.requires_grad_(False)
                    opt=torch.optim.Adam([p for p in model.parameters() if p.requires_grad],lr=cfg['learning_rate'])
                    ix_eval=tiny if phase in ('h0','tiny') else list(range(48))
                    eval_x=subset(gx,ix_eval);eval_target=subset(initial_target if phase=='h0' else targets,ix_eval)
                    eval_rows=[meta[i] for i in ix_eval]
                    init_pred=predict(model,eval_x,phase=='h0')
                    initial=digest(model);initial_digests.append(initial)
                    initial_weights={k:v.detach().cpu().clone() for k,v in model.state_dict().items()}
                    rec={'phase':phase,'arm':arm,'seed':seed,'initial_sha256':initial,
                         'parameters':sum(p.numel() for p in model.parameters()),
                         'trainable_parameters':sum(p.numel() for p in model.parameters() if p.requires_grad),
                         'steps':[],'initial':metrics(init_pred,eval_target,eval_rows),
                         'state_scalars_per_example':128 if phase=='h0' else 256*32,
                         'output_skip_scalars_per_example':256*384+2 if arm.startswith('residual') else 0,
                         'fixed_proprio_recurrent_input_scalars':0 if phase=='h0' else 2,
                         'unique_immutable_input_scalars':0 if phase=='h0' else (256*384+2 if arm.startswith('residual') else 2),
                         'shared_fixed_position_scalars':1024}
                    report['runs'].append(rec)
                    torch.cuda.reset_peak_memory_stats();torch.cuda.synchronize();begin=time.monotonic()
                    for step in range(steps):
                        ix=report['streams'][str(seed)][step] if phase=='development' else tiny
                        x=subset(gx,ix);y=subset(gy,ix)
                        if phase=='h0':
                            decoded=model.decode(model.initial_state(x['initial_features'],x['initial_proprio']))
                            y={'features':x['initial_features'],'proprio':x['initial_proprio']}
                        else:decoded=model.rollout(**x)
                        f=(decoded['features']-y['features']).square().mean()
                        p=(decoded['proprio']-y['proprio']).square().mean()
                        loss=f+.1*p;assert torch.isfinite(loss)
                        opt.zero_grad(set_to_none=True);loss.backward()
                        assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters() if p.requires_grad)
                        gn=torch.nn.utils.clip_grad_norm_([p for p in model.parameters() if p.requires_grad],1.,error_if_nonfinite=True)
                        opt.step()
                        rec['steps'].append({'update':step+1,'feature_mse':float(f.detach()),'proprio_mse':float(p.detach()),'loss':float(loss.detach()),'gradient_norm':float(gn)})
                        if (step+1)%500==0:print(json.dumps({'phase':phase,'arm':arm,'seed':seed,**rec['steps'][-1]}),flush=True)
                    torch.cuda.synchronize()
                    rec.update(training_seconds=time.monotonic()-begin,training_peak_allocated_bytes=torch.cuda.max_memory_allocated(),
                               training_peak_reserved_bytes=torch.cuda.max_memory_reserved(),final_sha256=digest(model))
                    assert len(rec['steps'])==steps and all(float(v['step'])==steps for v in opt.state.values())
                    final=predict(model,eval_x,phase=='h0');rec['final']=metrics(final,eval_target,eval_rows)
                    variants={}
                    if phase=='development':
                        for mode in ('physical_zero','time_reversed'):
                            v=subset(gx,dev)
                            actions=model.zero_action.expand_as(v['actions']) if mode=='physical_zero' else v['actions'].reshape(12,15,2).flip(1).reshape(12,3,10)
                            variants[mode]=predict(model,{**v,'actions':actions})
                            rec[mode]=metrics(variants[mode],subset(targets,dev),[meta[i] for i in dev])
                        if arm=='residual_blind':
                            assert all(torch.equal(final[k][dev],variants[mode][k]) for k in final for mode in variants)
                    small=subset(gx,tiny[:2])
                    if phase!='h0':
                        with torch.no_grad():
                            a=model.rollout(**small);b=model.rollout(**small)
                            c={**small,'actions':small['actions'].clone()};c['actions'][:,-1]+=.3
                            changed=model.rollout(**c)
                            assert all(torch.equal(a[k],b[k]) and torch.equal(a[k][:,:-1],changed[k][:,:-1]) for k in a)
                            rec['last_action_max_delta']={k:float((a[k][:,-1]-changed[k][:,-1]).abs().max()) for k in a}
                    ckname=f'{phase}_{arm}_{seed}.pt'
                    save(ckname,{'model':model.state_dict(),'initial_model':initial_weights,'optimizer':opt.state_dict(),'rng_cpu':torch.get_rng_state(),
                                 'rng_cuda':torch.cuda.get_rng_state(),'steps':steps,'initial_predictions':init_pred,
                                 'predictions':final,'variants':variants,'rows':eval_rows,'config':cfg})
                    restored=(LatentCore('orthogonal') if phase=='h0' else PatchGRU(arm)).to(device)
                    restored.load_state_dict(torch.load(out/ckname,weights_only=True,map_location=device)['model'],strict=True)
                    restored_pred=predict(restored,eval_x,phase=='h0')
                    assert all(torch.equal(final[k],restored_pred[k]) for k in final)
                    rec['strict_reload_bit_exact']=True
                    with (out/f'{phase}_{arm}_{seed}.json').open('x') as f:json.dump(rec,f,indent=2)
                    del model,restored,opt,final,restored_pred,init_pred,variants,decoded,loss,f,p,y,x
                if phase!='h0':assert len(set(initial_digests))==1
        assert len(report['runs'])==14
        assert sum(len(x['steps']) for x in report['runs'])==13000
        report['status']='passed'
        assert sha(manifest['feature_cache']['path'])==manifest['feature_cache']['sha256']
        for ref in manifest['old_checkpoints']:assert sha(ref['path'])==ref['sha256']
    except Exception as e:
        report.update(status='failed',error=repr(e),traceback=traceback.format_exc())
        raise
    finally:
        report['elapsed_seconds']=time.monotonic()-started
        with (out/'report.json').open('x') as f:json.dump(report,f,indent=2)
        print(json.dumps({'status':report['status'],'elapsed_seconds':report['elapsed_seconds']}),flush=True)


if __name__=='__main__': main()
