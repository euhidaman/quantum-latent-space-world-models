"""Conditional analytic head fit; CPU allocation only, local pinned inputs."""
import hashlib,json,os,sys,time,traceback,resource
from pathlib import Path
import torch
from models import PatchGRU

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()

def metrics(f,p,yf,yp):
 return {'feature_per_window':(f.double()-yf.double()).square().mean((-1,-2)).tolist(),
 'proprio_per_window':(p.double()-yp.double()).square().mean(-1).tolist(),
 'feature_per_horizon':(f.double()-yf.double()).square().mean((0,2,3)).tolist(),
 'feature_mean':float((f.double()-yf.double()).square().mean())}

def main():
 assert os.environ.get('SLURM_JOB_ID')
 torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
 run=Path(__file__).resolve().parent;m=json.loads((run/'manifest.json').read_text());out=Path(sys.argv[1])
 assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
 allowed={x['path'] for x in m['assets']}
 def guard(event,args):
  if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
  if event=='open' and isinstance(args[0],(str,bytes)):
   p=Path(os.fsdecode(args[0])).resolve()
   if p.suffix in ('.pt','.pth','.ckpt','.safetensors','.zip'):assert str(p) in allowed or p.is_relative_to(out),str(p)
 sys.addaudithook(guard)
 report={'status':'started','job_id':os.environ['SLURM_JOB_ID'],'manifest_sha256':sha(run/'manifest.json'),'seeds':[],'created_files':[]}
 begin=time.monotonic()
 try:
  assert len(m['assets'])==3
  assert [Path(a['path']).name for a in m['assets']]==['data.pt','tiny_residual_17.pt','tiny_residual_29.pt']
  for a in m['assets']:
   p=Path(a['path']);assert p.resolve()==p and p.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
  for a in m['assets']:assert sha(a['path'])==a['sha256']
  data=torch.load(m['assets'][0]['path'],weights_only=True,map_location='cpu')
  assert data['rows'][:3]==[{'episode':0,'start':i,'split':'train'} for i in (0,15,30)]
  x={k:v[:3].clone() for k,v in data['inputs'].items()};y={k:v[:3].clone() for k,v in data['targets'].items()};del data
  assert set(x)=={'initial_features','initial_proprio','actions'}
  for seed,asset in zip((17,29),m['assets'][1:]):
   ck=torch.load(asset['path'],weights_only=True,map_location='cpu');model=PatchGRU('residual');model.load_state_dict(ck['model'],strict=True);model.eval()
   assert ck['rows']==[{'episode':0,'start':i,'split':'train'} for i in (0,15,30)]
   for p in model.parameters():p.requires_grad_(False)
   before={k:v.clone() for k,v in model.state_dict().items()}
   with torch.no_grad():
    baseline=model.rollout(**x)
    original_tolerance_mismatch={};revised_tolerance_mismatch={}
    for k in baseline:
     delta=(baseline[k]-ck['predictions'][k]).abs()
     original_tolerance_mismatch[k]=int((delta>(3e-6+1e-5*ck['predictions'][k].abs())).sum())
     revised_tolerance_mismatch[k]=int((delta>(1e-5+1e-5*ck['predictions'][k].abs())).sum())
     torch.testing.assert_close(baseline[k],ck['predictions'][k],atol=1e-5,rtol=1e-5)
    saved_mse=float((ck['predictions']['features'].double()-y['features'].double()).square().mean())
    cpu_mse=float((baseline['features'].double()-y['features'].double()).square().mean())
    assert abs(saved_mse-cpu_mse)<=1e-7
    saved_horizon=(ck['predictions']['features'].double()-y['features'].double()).square().mean((0,2,3))
    cpu_horizon=(baseline['features'].double()-y['features'].double()).square().mean((0,2,3))
    assert float((saved_horizon-cpu_horizon).abs().max())<=1e-7
    hs=[];handle=model.visual.register_forward_pre_hook(lambda mod,args:hs.append(args[0].clone()))
    captured=model.rollout(**x);handle.remove()
    assert all(torch.equal(baseline[k],captured[k]) for k in baseline)
    hidden=torch.stack(hs,1);assert hidden.shape==(3,3,256,32)
    torch.testing.assert_close(model.visual(hidden)+x['initial_features'][:,None],baseline['features'],atol=2e-6,rtol=1e-5)
    design=torch.cat((hidden.double().reshape(-1,32),torch.ones(2304,1,dtype=torch.float64)),1)
    target=(y['features'].double()-x['initial_features'][:,None].double()).reshape(2304,384)
    u,s,vh=torch.linalg.svd(design,full_matrices=False);keep=s>1e-12*s[0]
    coef=(vh[keep].T/s[keep])@(u[:,keep].T@target)
    fitted=design@coef;projection=u[:,keep]@(u[:,keep].T@target)
    torch.testing.assert_close(fitted,projection,atol=1e-9,rtol=1e-9)
    normal=float(torch.linalg.vector_norm(design.T@(fitted-target))/(torch.linalg.vector_norm(design)*torch.linalg.vector_norm(target)))
    assert normal<1e-9
    model.visual.weight.copy_(coef[:-1].T.float());model.visual.bias.copy_(coef[-1].float())
    refit=model.rollout(**x)
    assert all(torch.equal(v,model.state_dict()[k]) for k,v in before.items() if not k.startswith('visual.'))
    assert torch.equal(baseline['proprio'],refit['proprio'])
    oracle=fitted.reshape(3,3,256,384)+x['initial_features'][:,None].double()
    torch.testing.assert_close(refit['features'].double(),oracle,atol=1e-4,rtol=1e-4)
    assert float((fitted-target).square().mean())<=float((baseline['features'].double()-y['features'].double()).square().mean())+1e-9
    record={'seed':seed,'rank':int(keep.sum()),'singular_values':s.tolist(),'cutoff':float(1e-12*s[0]),'condition_retained':float(s[0]/s[keep][-1]),'normal_residual':normal,'projection_max_error':float((fitted-projection).abs().max()),'fp32_oracle_max_error':float((refit['features'].double()-oracle).abs().max()),'saved_cpu_gpu_max_error':{k:float((baseline[k]-ck['predictions'][k]).abs().max()) for k in baseline},'original_tolerance_mismatches':original_tolerance_mismatch,'cross_device_mse_difference':abs(saved_mse-cpu_mse),'frozen_parameters_bit_identical':True,'proprio_bit_identical':True}
    for name,f in [('saved_head',baseline['features']),('refitted_fp32',refit['features']),('oracle_fp64',oracle),('persistence',x['initial_features'][:,None].expand_as(y['features']))]:
     p=x['initial_proprio'][:,None].expand_as(y['proprio']) if name=='persistence' else baseline['proprio']
     record[name]=metrics(f,p,y['features'],y['proprio'])
    record['fractional_improvement']=1-record['refitted_fp32']['feature_mean']/record['saved_head']['feature_mean']
    record['revised_tolerance_mismatches']=revised_tolerance_mismatch
    record['cross_device_per_horizon_mse_difference']=(saved_horizon-cpu_horizon).abs().tolist()
    path=out/f'head_{seed}.pt'
    with path.open('xb') as f:torch.save({'seed':seed,'rows':[{'episode':0,'start':i,'split':'train'} for i in (0,15,30)],'inputs':x,'targets':y,'hidden':hidden,'design':design,'coefficients_fp64':coef,'singular_values':s,'keep':keep,'original_model':before,'refitted_model':model.state_dict(),'baseline':baseline,'refitted':refit,'oracle_fp64':oracle},f)
    report['created_files'].append({'path':str(path),'sha256':sha(path),'bytes':path.stat().st_size});report['seeds'].append(record)
  for a in m['assets']:assert sha(a['path'])==a['sha256']
  assert [s['seed'] for s in report['seeds']]==[17,29] and len(report['created_files'])==2
  report['status']='passed'
 except Exception as e:
  report.update(status='failed',error=repr(e),traceback=traceback.format_exc());raise
 finally:
  report.update(elapsed_seconds=time.monotonic()-begin,max_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,torch_version=str(torch.__version__),threads=1)
  with (out/'report.json').open('x') as f:json.dump(report,f,indent=2)
  print(json.dumps(report),flush=True)
if __name__=='__main__':main()
