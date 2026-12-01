"""Record an inspected independent passed-result acceptance, never a failed gate.
No reservation or submission; accounting is not overwritten. Use after terminal
accounting/collection and main-agent review, then freeze the dependent package.
"""
import datetime,fcntl,hashlib,json,os,shutil,sys
from pathlib import Path
from adaptive_coordinator import save
from approved_routing import validate_actual_route, validate_gpu_type
ROOT=Path('/home/euhid/qiwm_nibi/research_revision')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
name,raw=sys.argv[1:]
p=Path(raw)
assert p.resolve()==p and p.is_relative_to(ROOT/'reviews') and p.stat().st_uid==os.getuid()
a=json.loads(p.read_text());assert a['verdict']=='ACCEPT' and a['reports']
md=Path(a['review_file']);assert md.resolve()==md and md.is_relative_to(ROOT/'reviews')
assert sha(md)==a['review_sha256']
with (ROOT/'pilot_budget.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 ledger=json.loads((ROOT/'pilot_budget.json').read_text())
 e=next(e for e in ledger['portfolio_programme']['experiments'] if e['milestone']==name)
 assert e['state']=='frozen'
 for ref in a['reports']:
  q=Path(ref['path']);assert q.resolve()==q and q.is_relative_to(ROOT/'runs') and sha(q)==ref['sha256']
  report=json.loads(q.read_text());assert report['status']=='passed'
  job=next(j for j in ledger['jobs'] if j['job_id']==report['job_id'])
  assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
  assert job['run_directory']==str(q.parent) and job.get('milestone')==name
  assert q.stat().st_uid==q.parent.stat().st_uid==os.getuid()
  manifest_path=q.parent/'manifest.json';assert manifest_path.resolve()==manifest_path
  assert sha(manifest_path)==job['manifest_sha256']
  manifest=json.loads(manifest_path.read_text());assert manifest['milestone']==name and manifest['request']==job['request']
  allocation=json.loads((q.parent/'allocation_check.json').read_text())
  assert allocation['status']=='passed' and allocation['job_id']==job['job_id'] and allocation['manifest_sha256']==job['manifest_sha256']
  receipt_path=Path(job['accounting_receipt']);assert receipt_path.resolve()==receipt_path and receipt_path.parent==q.parent
  receipt=json.loads(receipt_path.read_text());rows=[x.split('|') for x in receipt['sacct_stdout'].splitlines() if x.split('|')[0]==job['job_id']]
  assert len(rows)==1
  row=rows[0];request=job['request']
  assert row[1]=='euhid' and row[2]==request['account'] and row[4]=='COMPLETED' and row[8]=='0:0'
  assert int(row[5])==job['elapsed_allocation_seconds'] and int(row[6])==request['cpus']
  validate_actual_route(row[2],request['partition'],row[3])
  tres=dict(v.split('=',1) for v in row[7].split(','));validate_gpu_type(request['gpus'],tres)
  assert int(tres.get('gres/gpu',0))==request['gpus'] and int(tres['cpu'])==request['cpus']
  assert tres['mem']==str(request['memory_gib'])+'G' and tres['node']=='1' 
 if any(x.get('review_path')==str(p) for x in e['result_acceptances']):
  raise RuntimeError('review already recorded; do not duplicate')
 stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
 archive=ROOT/'archive'/('result_gate_'+stamp);archive.mkdir()
 for file in ['pilot_budget.json','portfolio_v1/experiment_registry.json']:
  shutil.copyfile(ROOT/file,archive/Path(file).name)
 e['result_acceptances'].append(dict(verdict='ACCEPT',review_path=str(p),review_sha256=sha(p),reports=a['reports']))
 for ref in a['reports']:
  if ref not in e['prerequisite_reports']:e['prerequisite_reports'].append(ref)
 save(ledger)
 registry=json.loads((ROOT/'portfolio_v1/experiment_registry.json').read_text())
 registry['experiments']=ledger['portfolio_programme']['experiments']
 pending=ROOT/'portfolio_v1/experiment_registry.pending.json'
 with pending.open('x') as f:json.dump(registry,f,indent=2)
 pending.replace(ROOT/'portfolio_v1/experiment_registry.json')
print(json.dumps({'milestone':name,'recorded_review':str(p),'reports':a['reports']}))
