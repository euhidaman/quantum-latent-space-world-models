from pathlib import Path
import datetime,hashlib,json,os,shutil,sys,uuid
root=Path('/home/euhid/qiwm_nibi/research_revision');source=root/'adaptive_round1_v1';task=sys.argv[1];assert task in ('recorded','blind','recorded_retry1','blind_retry1','audit','audit_gpu')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ledger=json.loads((root/'pilot_budget.json').read_text());stage=ledger['adaptive_programme']['rounds'][0];assert stage['milestone']=='adaptive_round1_v1' and stage['state']=='frozen'
name='adaptive_r1_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=root/'runs'/name;output=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,output):assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for d in ('tmp','cache','cuda','triton','mpl'):(run/d).mkdir()
for n in ('train.py','audit.py','common.py','build.py','check_resume.py','PROTOCOL.md','config.json','RETRY1.md','AUDIT_DIAGNOSIS.md'):shutil.copyfile(source/n,run/n)
previous=root/'runs/maintrack_gpu_20261020T060751Z_3ce7131d'
for n in ('models.py','verify_allocation.py','installed_client_evidence.json'):shutil.copyfile(previous/n,run/n)
for n in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py'):shutil.copyfile(root/'scripts'/n,run/n)
old=json.loads((previous/'report.json').read_text());data=next(a for a in old['created_files'] if Path(a['path']).name=='data.pt');assets=[data];extra={};gates=list(stage['prerequisite_reports']);training=task not in ('audit','audit_gpu');gpu=training or task=='audit_gpu'
check=root/'adaptive_feasibility_v1/round1_resume_check.json';assert json.loads(check.read_text())['status']=='passed';gates.append({'path':str(check),'sha256':sha(check)})
if training:
 arm='residual' if task.startswith('recorded') else 'residual_blind'
 for phase in ('tiny','development'):
  for seed in (17,29):assets.append(next(a for a in old['created_files'] if Path(a['path']).name==f'{phase}_{arm}_{seed}.pt'))
 extra={'arm':arm,'source_report':{'path':str(previous/'report.json'),'sha256':sha(previous/'report.json')}}
else:
 targets=[]
 for target_arg in sys.argv[2:]:
  target=Path(target_arg);assert target.resolve()==target and target.is_relative_to(root/'runs');tm=json.loads((target/'manifest.json').read_text());gate=target/'report.json';report=json.loads(gate.read_text());assert report['status']=='passed'
  job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
  gates.append({'path':str(gate),'sha256':sha(gate)});targets.append({'run':str(target),'manifest_sha256':sha(target/'manifest.json'),'report_sha256':sha(gate),'allocation_sha256':sha(target/'allocation_check.json')})
 assert len(targets)==2;extra={'targets':targets,'data':data}
runner='train.py' if training else 'audit.py'
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {root}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS={2 if gpu else 1} OPENBLAS_NUM_THREADS={2 if gpu else 1} MKL_NUM_THREADS={2 if gpu else 1} TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg CUDA_CACHE_PATH={run}/cuda TRITON_CACHE_DIR={run}/triton
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled CUBLAS_WORKSPACE_CONFIG=:4096:8
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {output}/dependencies.json
python -u {run}/{runner} {output}
''')
kind='gpu' if gpu else 'cpu'
m={'milestone':'adaptive_round1_v1','round_number':1,'task':task,'kind':kind,'protocol_sha256':sha(source/'PROTOCOL.md'),'output_directory':str(output),'request':{'account':'rrg-lajoiepy_'+kind,'partition':'gpubase_bygpu_b1' if gpu else 'cpubase_bycore_b1','cpus':2 if gpu else 1,'gpus':int(gpu),'wall_seconds':120 if task=='audit_gpu' else 180,'memory_gib':16 if training else 8},'runtime_rationale':('GPUaudit120s:12checkpointsets, CPUdrift plus identical-backendGPUreplay andmetricverification; priorfirst-replayfailure51allocatedseconds includingimports, remaining GPUforwards small; bounded nofit.' if task=='audit_gpu' else '18000newupdates/arm at measured3.9ms≈70s plus source verification/imports/serialization;180srequest realistic. Dependent audit12fits and savedmetrics/CPUreplay:180s versus prior14fit1.4GiBaudit66allocatedseconds.'),'assets':assets,'gate_reports':gates,**extra,'sha256':{p.name:sha(p) for p in run.iterdir() if p.is_file()},'created_files':(['6scratch checkpoints'] if training else [])+['scratch:replay_diagnostics.jsonl (audit only)','scratch:report.json','scratch:dependencies.json','allocation_check.json','slurm.out','scheduler_preflight.json','submission.json','accounting_*.json']}
assert m['protocol_sha256']==stage['protocol_sha256'];(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
