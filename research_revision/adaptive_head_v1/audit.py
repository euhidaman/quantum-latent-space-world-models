"""Independent saved-output arithmetic and original-model replay audit."""
import json,os,sys,time,traceback
from pathlib import Path
import torch
from models import PatchGRU
from run import sha

def main():
 assert os.environ.get('SLURM_JOB_ID');torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
 root=Path(__file__).resolve().parent;m=json.loads((root/'manifest.json').read_text());out=Path(sys.argv[1]);begin=time.monotonic()
 assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
 target=Path(m['audit_target']);assert target.resolve()==target and target.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
 assert sha(target/'manifest.json')==m['audit_manifest_sha256']
 target=Path(m['audit_target']);source=json.loads((target/'manifest.json').read_text());output=Path(source['output_directory']);report=json.loads((output/'report.json').read_text());assert report['status']=='passed'
 assert output.resolve()==output and output.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
 assert sha(output/'report.json')==m['gate_reports'][0]['sha256']
 assert report['manifest_sha256']==m['audit_manifest_sha256']
 for name,expected in source['sha256'].items():
  p=target/name;assert p.resolve()==p and p.is_relative_to(target) and sha(p)==expected
 assert sha(target/'allocation_check.json')==m['audit_allocation_sha256']
 allocation=json.loads((target/'allocation_check.json').read_text())
 assert allocation['status']=='passed' and allocation['job_id']==report['job_id'] and allocation['manifest_sha256']==m['audit_manifest_sha256']
 ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
 job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id'])
 assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0' and job['run_directory']==str(target)
 assert [s['seed'] for s in report['seeds']]==[17,29] and len(report['created_files'])==2
 assert [Path(v['path']).name for v in report['created_files']]==['head_17.pt','head_29.pt']
 assert len(source['assets'])==3
 allowed={a['path'] for a in source['assets']}|{a['path'] for a in report['created_files']}
 def guard(event,args):
  if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('network forbidden')
  if event=='open' and isinstance(args[0],(str,bytes)):
   p=Path(os.fsdecode(args[0])).resolve()
   if p.suffix in ('.pt','.pth','.ckpt','.safetensors','.zip'):assert str(p) in allowed,str(p)
 sys.addaudithook(guard)
 for a in source['assets']:
  p=Path(a['path']);assert p.resolve()==p and p.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and sha(p)==a['sha256']
 results=[]
 for item,rec in zip(report['created_files'],report['seeds']):
  p=Path(item['path']);assert p.resolve()==p and p.parent==output
  assert sha(item['path'])==item['sha256'];ck=torch.load(item['path'],map_location='cpu',weights_only=True)
  assert ck['seed']==rec['seed']
  original_asset=next(a for a in source['assets'] if Path(a['path']).name==f"tiny_residual_{ck['seed']}.pt")
  original_ck=torch.load(original_asset['path'],map_location='cpu',weights_only=True)
  assert ck['rows']==original_ck['rows']
  assert all(torch.equal(v,original_ck['model'][k]) for k,v in ck['original_model'].items())
  raw=torch.load(source['assets'][0]['path'],map_location='cpu',weights_only=True)
  assert all(torch.equal(v,raw['inputs'][k][:3]) for k,v in ck['inputs'].items())
  assert all(torch.equal(v,raw['targets'][k][:3]) for k,v in ck['targets'].items());del raw,original_ck
  model=PatchGRU('residual');model.load_state_dict(ck['original_model'],strict=True)
  with torch.no_grad():
   original=model.rollout(**ck['inputs'])
   replay_errors={}
   for k in original:
    torch.testing.assert_close(original[k],ck['baseline'][k],atol=1e-5,rtol=1e-5)
    replay_errors['original_'+k]=float((original[k]-ck['baseline'][k]).abs().max())
   captured=[];hook=model.visual.register_forward_pre_hook(lambda mod,args:captured.append(args[0].clone()))
   model.rollout(**ck['inputs']);hook.remove()
   torch.testing.assert_close(torch.stack(captured,1),ck['hidden'],atol=1e-5,rtol=1e-5)
   design=torch.cat((ck['hidden'].double().reshape(-1,32),torch.ones(2304,1,dtype=torch.float64)),1);assert torch.equal(design,ck['design'])
   y=(ck['targets']['features'].double()-ck['inputs']['initial_features'][:,None].double()).reshape(2304,384)
   # QR projection independently checks the full-column-rank SVD solution.
   u,s,vh=torch.linalg.svd(design,full_matrices=False);keep=s>1e-12*s[0];assert torch.equal(keep,ck['keep'])
   torch.testing.assert_close(s,torch.tensor(rec['singular_values'],dtype=torch.float64),atol=1e-10,rtol=1e-10)
   assert int(keep.sum())==rec['rank'] and abs(float(s[0]*1e-12)-rec['cutoff'])<1e-12
   assert abs(float(s[0]/s[keep][-1])-rec['condition_retained'])<1e-8
   if int(keep.sum())==33:
    q,r=torch.linalg.qr(design,mode='reduced');expected=q@(q.T@y)
   else:expected=u[:,keep]@(u[:,keep].T@y)
   torch.testing.assert_close(design@ck['coefficients_fp64'],expected,atol=1e-9,rtol=1e-9)
   fitted=design@ck['coefficients_fp64']
   normal=float(torch.linalg.vector_norm(design.T@(fitted-y))/(torch.linalg.vector_norm(design)*torch.linalg.vector_norm(y)))
   assert normal<1e-9 and abs(normal-rec['normal_residual'])<1e-12
   torch.testing.assert_close(ck['oracle_fp64'],(design@ck['coefficients_fp64']).reshape(3,3,256,384)+ck['inputs']['initial_features'][:,None].double(),atol=1e-12,rtol=1e-12)
   assert torch.equal(ck['refitted_model']['visual.weight'],ck['coefficients_fp64'][:-1].T.float())
   assert torch.equal(ck['refitted_model']['visual.bias'],ck['coefficients_fp64'][-1].float())
   model.load_state_dict(ck['refitted_model'],strict=True);refit=model.rollout(**ck['inputs'])
   for k in refit:
    torch.testing.assert_close(refit[k],ck['refitted'][k],atol=1e-5,rtol=1e-5)
    replay_errors['refitted_'+k]=float((refit[k]-ck['refitted'][k]).abs().max())
   gap=float((ck['refitted']['features'].double()-ck['oracle_fp64']).abs().max())
   assert abs(gap-rec['fp32_oracle_max_error'])<1e-12
   assert torch.equal(refit['proprio'],original['proprio'])
   assert all(torch.equal(v,ck['refitted_model'][k]) for k,v in ck['original_model'].items() if not k.startswith('visual.'))
   for name,pred in [('saved_head',ck['baseline']['features']),('refitted_fp32',ck['refitted']['features']),('oracle_fp64',ck['oracle_fp64']),('persistence',ck['inputs']['initial_features'][:,None].expand_as(ck['targets']['features']))]:
    err=(pred.double()-ck['targets']['features'].double()).square().mean((-1,-2))
    torch.testing.assert_close(err,torch.tensor(rec[name]['feature_per_window'],dtype=torch.float64),atol=1e-12,rtol=1e-12)
    assert abs(float(err.mean())-rec[name]['feature_mean'])<1e-12
    torch.testing.assert_close(err.mean(0),torch.tensor(rec[name]['feature_per_horizon'],dtype=torch.float64),atol=1e-12,rtol=1e-12)
    predicted_prop=ck['inputs']['initial_proprio'][:,None].expand_as(ck['targets']['proprio']) if name=='persistence' else ck['baseline']['proprio']
    prop=(predicted_prop.double()-ck['targets']['proprio'].double()).square().mean(-1)
    torch.testing.assert_close(prop,torch.tensor(rec[name]['proprio_per_window'],dtype=torch.float64),atol=1e-12,rtol=1e-12)
   improvement=1-float((ck['refitted']['features'].double()-ck['targets']['features'].double()).square().mean())/float((ck['baseline']['features'].double()-ck['targets']['features'].double()).square().mean())
   assert abs(improvement-rec['fractional_improvement'])<1e-12
   results.append({'seed':ck['seed'],'rank':int(keep.sum()),'cross_node_replay_tolerance':{'atol':1e-5,'rtol':1e-5},'replay_max_errors':replay_errors,'same_execution_proprio_bit_exact':True,'independent_projection_check':True,'all_metrics_recomputed':True})
 for a in source['assets']:assert sha(a['path'])==a['sha256']
 result={'status':'passed','job_id':os.environ['SLURM_JOB_ID'],'target_run':str(target),'target_report_sha256':sha(output/'report.json'),'seeds':results,'elapsed_seconds':time.monotonic()-begin}
 with (out/'report.json').open('x') as f:json.dump(result,f,indent=2)
 print(json.dumps(result))
if __name__=='__main__':
 try:main()
 except Exception as e:
  out=Path(sys.argv[1])
  if out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and not (out/'report.json').exists():
   with (out/'report.json').open('x') as f:json.dump({'status':'failed','job_id':os.environ.get('SLURM_JOB_ID'),'error':repr(e),'traceback':traceback.format_exc()},f,indent=2)
  raise
