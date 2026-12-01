"""Metadata-only run guard shared by producer and independent auditor."""
import hashlib,json,os,time,resource,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parent
M=json.loads((ROOT/'manifest.json').read_text())
OUT=Path(M['output_directory'])
START=time.monotonic()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def deadline():
    limit=45 if M['task'] in ('diagnose','checks_repaired','audit_diagnose','audit_isolate') else 100 if M['task']=='checks' else 100
    if time.monotonic()-START>limit:raise TimeoutError(f'{limit}s runner boundary')
def validate_target():
    target=M['target']
    for label in ('report','manifest','allocation','accounting'):
        ref=target[label];p=Path(ref['path'])
        assert p.resolve()==p and p.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs')) and sha(p)==ref['sha256']
    ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
    job=next(j for j in ledger['jobs'] if j['job_id']==target['job_id'])
    assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0'
    assert job['run_directory']==str(Path(target['manifest']['path']).parent)
    assert job['accounting_receipt']==target['accounting']['path']
    receipt=json.loads(Path(target['accounting']['path']).read_text())
    fields=next(z.split('|') for z in receipt['sacct_stdout'].splitlines() if z.split('|')[0]==job['job_id'])
    assert fields[1:3]==['euhid','rrg-lajoiepy_cpu'] and fields[4]=='COMPLETED' and fields[6]=='1' and fields[8]=='0:0' and 'gres/gpu' not in fields[7]
    from approved_routing import validate_actual_route
    validate_actual_route('rrg-lajoiepy_cpu','cpubase_bycore_b1',fields[3])
    alloc=json.loads(Path(target['allocation']['path']).read_text())
    assert alloc['status']=='passed' and alloc['job_id']==job['job_id'] and alloc['manifest_sha256']==job['manifest_sha256']==target['manifest']['sha256']
    pm=json.loads(Path(target['manifest']['path']).read_text());pr=json.loads(Path(target['report']['path']).read_text())
    assert pr['status']=='passed' and pr['job_id']==job['job_id'] and pm['request']==job['request']
    for name,value in pm['sha256'].items():assert sha(Path(target['manifest']['path']).parent/name)==value
    for item in pr['created_files']:
        p=Path(item['path']);assert p.resolve()==p and p.parent==Path(pm['output_directory']) and sha(p)==item['sha256']
    return pm,pr

def main(work):
    r=dict(status='running',job_id=os.environ['SLURM_JOB_ID'],task=M['task'])
    try:
        assert ROOT.resolve()==ROOT and ROOT.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
        assert OUT.resolve()==OUT and OUT.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and OUT.stat().st_uid==os.getuid()
        assert {p.name for p in OUT.iterdir()}=={'dependencies.json'}
        r.update(work());deadline()
        for name,value in M['sha256'].items():assert sha(ROOT/name)==value
        r['status']='passed'
    except Exception:
        r.update(status='failed',failure=traceback.format_exc());raise
    finally:
        r.update(elapsed_seconds=time.monotonic()-START,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        r['created_files']=[dict(path=str(p),sha256=sha(p)) for p in OUT.iterdir() if p.is_file() and p.name!='report.json']
        (OUT/'report.json').write_text(json.dumps(r,indent=2,allow_nan=False))
