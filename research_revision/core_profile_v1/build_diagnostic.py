from pathlib import Path
import datetime,hashlib,json,os,shutil,uuid
r=Path('/home/euhid/qiwm_nibi/research_revision');src=r/'core_profile_v1'
name='core_gpu_diagnostic_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+uuid.uuid4().hex[:8]
run=r/'runs'/name;out=Path('/scratch/euhid/qiwm_nibi/runs')/name
for p in (run,out):assert p.parent.resolve()==p.parent and p.parent.stat().st_uid==os.getuid();p.mkdir()
for n in ('tmp','cache'):(run/n).mkdir()
for n in ('diagnose_slurm.py','build_diagnostic.py'):shutil.copyfile(src/n,run/n)
for n in ('submit_core_profile.py','scheduler_preflight.py','approved_routing.py','budget_scopes.py','reconcile_pilot.py'):shutil.copyfile(r/'scripts'/n,run/n)
(run/'job.sh').write_text(f'''#!/bin/bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH={run} TMPDIR={run}/tmp XDG_CACHE_HOME={run}/cache
python {run}/diagnose_slurm.py {out} before_modules
source /home/euhid/my_prompts/qiwm_research_env.sh
module load StdEnv/2023 python/3.11 cuda/12.6
source {r}/envs/wall_py311_20261019_v1/bin/activate
python {run}/diagnose_slurm.py {out} after_modules
''')
report=r/'runs/core_cpu_20261020T030138Z_eb33e980/report.json'
m={'milestone':'core_profile_v1','kind':'gpu_diagnostic','request':{'account':'rrg-lajoiepy_gpu','partition':'gpubase_bygpu_b1','cpus':2,'gpus':1,'wall_seconds':60,'memory_gib':16},'output_directory':str(out),'runtime_rationale':'One bounded own-job standard scheduler query before/after existing module setup,15s timeout each; no model/torch/assets. Capture missing failure stderr; stop on first failure, no fallback.','gate_reports':[{'path':str(report),'sha256':hashlib.sha256(report.read_bytes()).hexdigest()}],'failed_predecessor':'24632997','review_requirement':'diagnostic-only; profile retry BLOCKED pending cause/remedy and new review'}
m['sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in run.iterdir() if p.is_file()}
(run/'manifest.json').write_text(json.dumps(m,indent=2));print(run)
