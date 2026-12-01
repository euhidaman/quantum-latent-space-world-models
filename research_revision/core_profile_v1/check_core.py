"""Slurm CPU correctness and sanitized data preparation; no optimizer updates."""
import ast
import hashlib
import inspect
import json
import os
from pathlib import Path
import sys
import time
import traceback
import torch
from latent_core import LatentCore, sanitize, loss, unit


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024**2),b''): h.update(b)
    return h.hexdigest()


def digest(model):
    h=hashlib.sha256()
    for name,p in model.named_parameters():h.update(name.encode());h.update(p.detach().cpu().numpy().tobytes())
    return h.hexdigest()


def fixture(model):
    generator=torch.Generator(device=model.transition[2].weight.device).manual_seed(117)
    with torch.no_grad():
        model.transition[2].weight.copy_(torch.randn(model.transition[2].weight.shape,generator=generator,device=model.transition[2].weight.device,dtype=model.transition[2].weight.dtype)*.2)
        model.transition[2].bias.copy_(torch.randn(model.transition[2].bias.shape,generator=generator,device=model.transition[2].bias.device,dtype=model.transition[2].bias.dtype)*.1)


@torch.no_grad()
def behavior(model, inputs):
    out=model.rollout(**inputs);repeat=model.rollout(**inputs)
    changed={**inputs,'actions':inputs['actions'].clone()};changed['actions'][:,-1]=-changed['actions'][:,-1]+.3
    altered=model.rollout(**changed)
    result={}
    for k in out:
        assert torch.isfinite(out[k]).all()
        torch.testing.assert_close(out[k],repeat[k],atol=1e-6,rtol=0)
        torch.testing.assert_close(out[k][:,:-1],altered[k][:,:-1],atol=1e-6,rtol=0)
        delta=float((out[k][:,-1]-altered[k][:,-1]).abs().max());assert delta>1e-8,(k,delta)
        result[k+'_action_delta']=delta
    b,h=inputs['actions'].shape[:2]
    assert out['features'].shape==(b,h,256,384) and out['proprio'].shape==(b,h,2) and out['probabilities'].shape==(b,h,4,4)
    err=float((out['probabilities'].sum((-1,-2))-1).abs().max());assert err<=1e-5
    result['normalization_error']=err
    return result,out


def check_grad(model, inputs, targets):
    model.zero_grad(set_to_none=True);value=loss(model,inputs,targets);value.backward()
    norms={n:float(p.grad.norm()) for n,p in model.named_parameters()}
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    for prefix in ('bridge','transition.2','readout','visual','proprio'):
        assert sum(v for n,v in norms.items() if n.startswith(prefix))>0,prefix
    return norms


def save_tensor(path, data, report):
    with path.open('xb') as f:torch.save(data,f)
    report['created_files'].append({'path':str(path),'sha256':sha(path),'bytes':path.stat().st_size})


def main():
    assert os.environ.get('SLURM_JOB_ID')
    def offline(event,args):
        if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
    sys.addaudithook(offline)
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
    run=Path(__file__).resolve().parent;outdir=Path(sys.argv[1]);manifest=json.loads((run/'manifest.json').read_text());cfg=json.loads((run/'config.json').read_text())
    assert outdir.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and not outdir.is_symlink()
    report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'created_files':[],'arms':{},'torch':str(torch.__version__),'config_sha256':sha(run/'config.json')};start=time.monotonic()
    try:
        for name,expected in manifest['sha256'].items():assert sha(run/name)==expected,name
        cache=Path(manifest['feature_cache']['path']);assert sha(cache)==manifest['feature_cache']['sha256']
        saved=torch.load(cache,map_location='cpu',weights_only=True)
        rows=[saved['rows'][i] for i in cfg['source_training_rows']]
        assert [(r['episode'],r['start'],r['split']) for r in rows]==[(0,0,'train'),(0,15,'train'),(0,30,'train'),(40,0,'train')]
        inputs=sanitize(rows)
        stats=json.loads((run/'encoder_cache_report.json').read_text())['loading']['statistics']
        targets={'features':torch.stack([r['target_features'].clone() for r in rows]),'proprio':(torch.stack([r['target_states'].clone() for r in rows])-torch.tensor(stats['proprio_mean']))/torch.tensor(stats['proprio_std'])}
        poisoned=[{**r,'host_predictions':torch.full_like(r['host_predictions'],float('nan')),'target_features':torch.full_like(r['target_features'],float('nan')),'target_states':torch.full_like(r['target_states'],float('nan'))} for r in rows]
        clean_poison=sanitize(poisoned)
        assert set(inputs)=={'initial_features','initial_proprio','actions'}
        assert all(torch.equal(inputs[k],clean_poison[k]) for k in inputs)
        source=inspect.getsource(sys.modules['latent_core']);tree=ast.parse(source)
        imports=[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):imports.extend(a.name for a in node.names)
            if isinstance(node,ast.ImportFrom):imports.append(node.module)
        assert set(imports)=={'math','torch'}
        assert list(inspect.signature(LatentCore.rollout).parameters)==['self','initial_features','initial_proprio','actions']
        report['leakage']={'imports':imports,'sanitization_poison_unchanged':True,'inference_keys':list(inputs),'target_boundary':'targets consumed only by loss, not rollout','row_metadata':[{k:r[k] for k in ('episode','start','split')} for r in rows]}
        save_tensor(outdir/'bundle.pt',{'inputs':inputs,'targets':targets,'source_sha256':manifest['feature_cache']['sha256'],'rows':report['leakage']['row_metadata']},report)
        small={k:v[:2] for k,v in inputs.items()};target_small={k:v[:2] for k,v in targets.items()}
        initial_outputs=[];initial_digests=[];refs={}
        for arm in cfg['arms']:
            torch.manual_seed(cfg['seed']);model=LatentCore(arm)
            record={};report['arms'][arm]=record
            assert sum(p.numel() for p in model.parameters())==cfg['expected_real_parameters_per_arm']
            record['parameters']=sum(p.numel() for p in model.parameters());initial_digests.append(digest(model))
            with torch.no_grad():
                initial_outputs.append(model.rollout(**small))
                assert all(torch.equal(initial_outputs[-1][k],model.rollout(**{k:v[:2] for k,v in clean_poison.items()})[k]) for k in initial_outputs[-1])
                try:model.rollout(**small,targets=target_small)
                except TypeError:pass
                else:raise AssertionError('extra target accepted')
                h=model.initial_state(small['initial_features'],small['initial_proprio']);perturbed=unit(h+torch.ones_like(h)*.001)
                original,original_perturbed=h.clone(),perturbed.clone();distance=(h-perturbed).abs().square().sum().sqrt()
                for t in range(50):h=model.advance(h,small['actions'][:,t%3]);perturbed=model.advance(perturbed,small['actions'][:,t%3])
                memory=float((h-original).abs().max());pd=float(((h-perturbed).abs().square().sum().sqrt()-distance).abs())
                assert memory<=1e-6 and pd<=1e-6
                record['initial_memory_maxabs']=memory;record['perturbation_distance_error']=pd
            record['initial_gradient_norms']=check_grad(model,small,target_small)
            assert record['initial_gradient_norms']['transition.0.weight']==0
            fixture(model)
            record['nonzero_behavior'],pred=behavior(model,small)
            refs[arm]={'model':{k:v.detach().clone() for k,v in model.state_dict().items()},'outputs':pred}
            restored=LatentCore(arm);restored.load_state_dict(refs[arm]['model'],strict=True)
            assert digest(restored)==digest(model)
            assert all(torch.equal(pred[k],restored.rollout(**small)[k]) for k in pred)
            double=model.double();di={k:v.double() for k,v in small.items()};dt={k:v.double() for k,v in target_small.items()}
            basis=torch.complex(double.basis_real,double.basis_imag) if arm=='purified' else double.basis_real
            # Independent Gram cardinality check in the real vector space.
            flat=torch.cat((basis.real.flatten(1),basis.imag.flatten(1)),1) if basis.is_complex() else basis.flatten(1)
            gram=flat@flat.T;expected_norm=1 if arm=='purified' else 2
            torch.testing.assert_close(gram,torch.eye(256,dtype=torch.double)*expected_norm,atol=1e-7,rtol=0)
            torch.testing.assert_close(basis+basis.mH,torch.zeros_like(basis),atol=1e-9,rtol=0)
            with torch.no_grad():
                h=double.initial_state(di['initial_features'],di['initial_proprio']);u=double.operator(di['actions'][:,0]);next_h=double.advance(h,di['actions'][:,0])
                identity=torch.eye(u.shape[-1],dtype=u.dtype).expand_as(u)
                unitary_error=float((u@u.mH-identity).abs().max());assert unitary_error<1e-9
                density=h@h.mH;oracle=u@density@u.mH;actual=next_h@next_h.mH
                dense_error=float((oracle-actual).abs().max());assert dense_error<1e-9
                assert float(torch.linalg.eigvalsh(actual).min())>=-1e-9
                assert float((actual.diagonal(dim1=-2,dim2=-1).sum(-1)-1).abs().max())<1e-9
                record.update(unitary_error=unitary_error,dense_density_error=dense_error)
                if arm=='purified':
                    phase=next_h*torch.exp(torch.tensor(.37j,dtype=torch.complex128))
                    phase_error=max(float((double.decode(next_h)[k]-double.decode(phase)[k]).abs().max()) for k in pred)
                    assert phase_error<1e-9;record['global_phase_decode_error']=phase_error
            record['nonzero_gradient_norms']=check_grad(double,di,dt)
            gradients=[]
            for pname,index in [('transition.2.bias',(16,)),('bridge.2.bias',(5,)),('visual.2.bias',(3,))]:
                p=dict(double.named_parameters())[pname];analytic=float(p.grad[index]);original=float(p.detach()[index]);eps=1e-5
                with torch.no_grad():
                    p[index]=original+eps;plus=float(loss(double,di,dt));p[index]=original-eps;minus=float(loss(double,di,dt));p[index]=original
                numeric=(plus-minus)/(2*eps);error=abs(numeric-analytic)
                assert error<=1e-5+1e-3*abs(numeric),(pname,analytic,numeric)
                gradients.append(dict(parameter=pname,index=index,analytic=analytic,numeric=numeric,absolute_error=error))
            record['finite_difference']=gradients
            print(json.dumps({'arm':arm,'status':'checks_passed'}),flush=True)
        assert len(set(initial_digests))==1
        for k in initial_outputs[0]:torch.testing.assert_close(initial_outputs[0][k],initial_outputs[1][k],atol=1e-6,rtol=0)
        report['matched_initial_parameters_and_predictions']=True
        report['source_unchanged']=sha(cache)==manifest['feature_cache']['sha256'];assert report['source_unchanged']
        save_tensor(outdir/'cpu_references.pt',refs,report)
        report['status']='passed'
    except Exception as e:
        report.update(status='failed',error=repr(e),traceback=traceback.format_exc());raise
    finally:
        report['elapsed_seconds']=time.monotonic()-start
        with (outdir/'report.json').open('x') as f:json.dump(report,f,indent=2)
        print(json.dumps({'status':report['status'],'elapsed_seconds':report['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
