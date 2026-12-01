"""Read-only numerical reinspection of saved baseline outputs; no inference."""
from pathlib import Path
import hashlib,json,os,shutil,datetime
import torch
torch.set_num_threads(1)
root=Path('/home/euhid/qiwm_nibi/research_revision')
run=root/'runs/wall_gpu_baseline_20261019T110055Z_769bc8b8'
scratch=Path('/scratch/euhid/qiwm_nibi/runs')/run.name
assert run.resolve()==run and scratch.resolve()==scratch
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((run/'manifest.json').read_text());r=json.loads((scratch/'report.json').read_text())
for name,digest in m['sha256'].items(): assert h(run/name)==digest
assert r['status']=='passed' and r['job_id']=='24567810'
for name,s in r['sources'].items():
 source=root/'sources'/name
 assert h(source/'SOURCE_MANIFEST.json')==s['manifest_sha256']
 for entry in json.loads((source/'SOURCE_MANIFEST.json').read_text())['files']: assert h(source/entry['path'])==entry['sha256']
assert h(Path(m['cpu_gate_report']))==m['cpu_gate_report_sha256']
oracle=Path(m['cpu_gate_report']).parent/'outputs.pt'
assert h(oracle)==m['cpu_oracle_sha256']==r['cpu_oracle_sha256']
assert h(scratch/'outputs.pt')==r['created_files'][0]['sha256']
assert (scratch/'outputs.pt').stat().st_size==r['created_files'][0]['bytes']
x=torch.load(scratch/'outputs.pt',map_location='cpu',weights_only=True)
y=torch.load(oracle,map_location='cpu',weights_only=True)
for k in x:assert torch.isfinite(x[k]).all()
for k in y:torch.testing.assert_close(x[k],y[k],atol=5e-4,rtol=5e-4)
for k in ('visual','proprio'):
 assert torch.equal(x['rollout_'+k][:3],x['last_action_changed_'+k][:3])
 assert torch.equal(x['rollout_'+k][0],x['counterfactual_'+k][0])
 assert torch.equal(x['rollout_'+k][:2],x['one_'+k])
assert list(x['rollout_visual'].shape)==[4,1,1,16,16,384]
for key,a,b in [('action_change_maxabs','rollout_visual','counterfactual_visual'),('last_action_change_maxabs','rollout_visual','last_action_changed_visual')]:
 measured=float((x[a]-x[b]).abs().max());assert measured==r[key] and measured>1e-6
assert r['repeat_bit_exact'] and r['causal_prefix_bit_exact'] and r['direct_reference_one_step_equal']
assert r['trainable_parameters']==0 and r['preprocessing_maxabs']==0
assert r['model_state_sha256_before']==r['model_state_sha256_after']
assert r['loading']['encoder_conversion']['roundtrip_bit_exact']
assert not r['loading']['encoder_missing'] and not r['loading']['encoder_unexpected']
for c in r['loading']['strict_load'].values():assert not c['missing'] and not c['unexpected']
log=(run/'slurm.out').read_text();assert '"status": "passed"' in log and 'Traceback' not in log
copies=[]
for filename in ('report.json','outputs.pt'):
 target=run/filename;original=scratch/filename
 if target.exists():assert h(target)==h(original)
 else:
  with target.open('xb') as out,original.open('rb') as inp:shutil.copyfileobj(inp,out)
 assert h(target)==h(original)
 copies.append({'source':str(original),'destination':str(target),'sha256':h(target),'bytes':target.stat().st_size})
result={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'passed','audit_kind':'builder reinspection, not independent review','manifest_integrity':True,'sources_unchanged':True,'saved_output_checks':'finite, dimensions, CPU tolerance, action response, causal prefix and initial equality recomputed','execution_checks':'repeat/direct-reference, strict loading and model hash verified from hashed harness and matching completed log; repeats were not saved separately','artifact_copies':copies}
with (run/'postrun_verification.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
