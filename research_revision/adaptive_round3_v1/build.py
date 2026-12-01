"""Freeze final CPU diagnostic package; never submits."""
import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
ROOT=Path('/home/euhid/qiwm_nibi/research_revision');SOURCE=ROOT/'adaptive_round3_v1'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ('extract','audit')
ledger=json.loads((ROOT/'pilot_budget.json').read_text());stage=ledger['adaptive_programme']['rounds'][2]
assert stage['state']=='frozen' and stage['milestone']=='adaptive_round3_v1'
name='adaptive_r3_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=ROOT/'runs'/name;output=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,output):
 assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for directory in ('tmp','cache','mpl'):(run/directory).mkdir()
for f in ('PROTOCOL.md','config.json','diagnostic.py','build.py'):shutil.copyfile(SOURCE/f,run/f)
base=ROOT/'runs/maintrack_gpu_20261020T060751Z_3ce7131d'
for f in ('verify_allocation.py','installed_client_evidence.json','data_manifest.json'):shutil.copyfile(base/f,run/f)
shutil.copyfile(ROOT/'runs/aux_features_20261019T164918Z_47d4347f/report.json',run/'encoder_cache_report.json')
for f in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py'):shutil.copyfile(ROOT/'scripts'/f,run/f)
data=next(a for a in json.loads((base/'report.json').read_text())['created_files'] if Path(a['path']).name=='data.pt')
receipt=json.loads((ROOT/'runs/assets_20261019T100016Z_865c8837/D1.json').read_text())
raw={'path':receipt['destination'],'bytes':receipt['actual_bytes'],'sha256':receipt['actual_sha256']}
assert Path(raw['path']).stat().st_size==raw['bytes']
gates=list(stage['prerequisite_reports']);extra={}
if task=='audit':
 target=Path(sys.argv[2]);assert target.resolve()==target and target.is_relative_to(ROOT/'runs')
 report=json.loads((target/'report.json').read_text());assert report['status']=='passed'
 job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 gates.append({'path':str(target/'report.json'),'sha256':sha(target/'report.json')})
 extra['target']={'run':str(target),'job_id':job['job_id'],'scheduler_state':job['scheduler_state'],'exit_code':job['exit_code']}
 for key,p in [('report',target/'report.json'),('manifest',target/'manifest.json'),('allocation',target/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]:
  extra['target'][key+'_path']=str(p);extra['target'][key+'_sha256']=sha(p)
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {ROOT}/envs/wall_py311_20261019_v1/bin/activate
export PYTHONPATH={run} PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR={run}/tmp
export MPLCONFIGDIR={run}/mpl XDG_CACHE_HOME={run}/cache MPLBACKEND=Agg
export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1 WANDB_MODE=disabled
python {run}/verify_allocation.py
python -c 'import importlib.metadata,json; print(json.dumps({{d.metadata["Name"]:d.version for d in importlib.metadata.distributions()}}))' > {output}/dependencies.json
python -u {run}/diagnostic.py {output}
''')
m={'milestone':'adaptive_round3_v1','round_number':3,'task':task,'kind':'cpu','protocol_sha256':sha(SOURCE/'PROTOCOL.md'),'output_directory':str(output),
 'request':{'account':'rrg-lajoiepy_cpu','partition':'cpubase_bycore_b1','cpus':1,'gpus':0,'wall_seconds':60 if task=='audit' else 180,'memory_gib':8},
 'runtime_rationale':('Producer24649938 completed22allocatedseconds,7.05runnerseconds; same extraction plus tiny independent calibration/reduction and JSON verification.60s allows2.7x observed allocation, within frozen180s ceiling; no training.' if task=='audit' else '16 approved ZIP episodes each30.7MB; bounded CPU hashes/centroids/repeated-frame pixel comparisons and tiny affine solves.180s includes environment/IO; prior similarly sized CPU audits41-67s. No model execution.'),
 'data':data,'raw_archive':raw,'assets':[data,raw],'gate_reports':gates,**extra,
 'sha256':{p.name:sha(p) for p in run.iterdir() if p.is_file()},
 'created_files':['scratch:observations.json(extract only),report.json,dependencies.json total<=8MiB','allocation_check.json','slurm.out','scheduler_preflight.json','submission.json','accounting receipts']}
assert m['protocol_sha256']==stage['protocol_sha256']
(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
