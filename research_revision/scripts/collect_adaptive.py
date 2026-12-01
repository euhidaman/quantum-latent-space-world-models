"""Archive compact reports after accounted terminal run, without editing outputs."""
from pathlib import Path
import hashlib,json,os,sys
ROOT=Path('/home/euhid/qiwm_nibi/research_revision')
run=Path(sys.argv[1])
assert run.resolve()==run and run.is_relative_to(ROOT/'runs')
manifest=json.loads((run/'manifest.json').read_text())
out=Path(manifest['output_directory'])
assert out.resolve()==out and out.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
ledger=json.loads((ROOT/'pilot_budget.json').read_text())
job=next(j for j in ledger['jobs'] if j['run_directory']==str(run))
assert job['status']=='accounted'
receipt={'job_id':job['job_id'],'state':job['scheduler_state'],'exit_code':job['exit_code'],'files':{}}
for name in ('report.json','dependencies.json'):
 p=out/name
 if not p.exists():continue
 assert p.resolve()==p and p.stat().st_size<8*1024**2
 data=p.read_bytes();destination=run/name
 if destination.exists():assert destination.read_bytes()==data
 else:
  with destination.open('xb') as f:f.write(data)
 receipt['files'][name]=hashlib.sha256(data).hexdigest()
p=run/'compact_archive.json'
if not p.exists():
 with p.open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt))
