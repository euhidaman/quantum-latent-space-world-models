import datetime,hashlib,json,os,shutil,sys,uuid
from pathlib import Path
ROOT=Path('/home/euhid/qiwm_nibi/research_revision');SOURCE=ROOT/'portfolio_v1/gain'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
task=sys.argv[1];assert task in ('produce','audit')
ledger=json.loads((ROOT/'pilot_budget.json').read_text());stage=next(e for e in ledger['portfolio_programme']['experiments'] if e['milestone']=='portfolio_gain_v1')
name='portfolio_gain_'+task+'_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=ROOT/'runs'/name;output=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,output):
 assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for d in ('tmp','cache','mpl'):(run/d).mkdir()
for f in ('PROTOCOL.md','diagnostic.py','build.py'):shutil.copyfile(SOURCE/f,run/f)
base=ROOT/'runs/maintrack_gpu_20261020T060751Z_3ce7131d'
for f in ('verify_allocation.py','installed_client_evidence.json'):shutil.copyfile(base/f,run/f)
for f in ('scheduler_preflight.py','approved_routing.py','budget_scopes.py','adaptive_coordinator.py','adaptive_round_contract.py','portfolio_contract.py'):shutil.copyfile(ROOT/'scripts'/f,run/f)
gates=list(stage['prerequisite_reports']);extra={}
if task=='audit':
 p=Path(sys.argv[2]);assert p.resolve()==p and p.is_relative_to(ROOT/'runs');report=json.loads((p/'report.json').read_text());assert report['status']=='passed'
 job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id']);assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
 extra['target']={'job_id':job['job_id'],'request':job['request'],'run_directory':str(p)}
 for label,path in [('manifest',p/'manifest.json'),('allocation',p/'allocation_check.json'),('accounting',Path(job['accounting_receipt']))]:extra['target'][label]={'path':str(path),'sha256':sha(path)}
 assert report['manifest_sha256']==extra['target']['manifest']['sha256']
 receipt=json.loads(Path(job['accounting_receipt']).read_text());fields=receipt['sacct_stdout'].strip().split('|');assert fields[0]==job['job_id'] and fields[1]=='euhid' and fields[2]=='rrg-lajoiepy_cpu' and fields[3] in ('cpubase_bycore_b1','cpubackfill') and fields[4]=='COMPLETED' and fields[6]=='1' and fields[8]=='0:0'
 extra['producer_report']={'path':str(p/'report.json'),'sha256':sha(p/'report.json')};gates.append(extra['producer_report'])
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
python -u {run}/diagnostic.py
''')
p=ROOT/'runs/adaptive_r3_extract_20261020T081747Z_2ff332c3/observations.json'
m={'milestone':'portfolio_gain_v1','task':task,'kind':'cpu','protocol_sha256':sha(SOURCE/'PROTOCOL.md'),'authorization_sha256':ledger['portfolio_programme']['authorization_sha256'],'output_directory':str(output),'request':{'account':'rrg-lajoiepy_cpu','partition':'cpubase_bycore_b1','cpus':1,'gpus':0,'wall_seconds':60 if task=='audit' else 120,'memory_gib':8},'runtime_rationale':'Only1.6MB audited JSON,16 tiny coordinate matrices and reductions; previous raw audit19allocatedseconds.120s producer/60s audit includes environment and IO; no training.','observations':{'path':str(p),'sha256':sha(p)},'gate_reports':gates,**extra,'sha256':{p.name:sha(p) for p in run.iterdir() if p.is_file()},'created_files':['scratch report.json/dependencies.json <2MiB','home scheduler/allocation/accounting receipts and logs']}
assert m['protocol_sha256']==stage['protocol_sha256'];assert m['observations']['sha256']=='bad68b92ff4e0a001c70e6ff379851269fbd7b14021d46a299f7ee45f7b7b97a'
(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
