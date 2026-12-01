"""Lightweight postrun hash/receipt audit. No model execution or scheduler mutation."""
import datetime,hashlib,json,os,shutil,sys
from pathlib import Path

def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for block in iter(lambda:f.read(1024**2),b''):h.update(block)
    return h.hexdigest()
run=Path(sys.argv[1]);root=Path('/home/euhid/qiwm_nibi/research_revision');assert run.resolve().is_relative_to(root/'runs') and not run.is_symlink()
m=json.loads((run/'manifest.json').read_text());output=Path(m['output_directory']);assert output.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and not output.is_symlink()
report=json.loads((output/'report.json').read_text());assert report['status']=='passed'
ledger=json.loads((root/'pilot_budget.json').read_text());jobs=[j for j in ledger['jobs'] if j['job_id']==report['job_id']];assert len(jobs)==1
job=jobs[0];assert job['status']=='accounted' and job['scheduler_state']=='COMPLETED' and job['exit_code']=='0:0' and job['request']==m['request'] and job['milestone']=='core_profile_v1'
for name,h in m['sha256'].items():assert sha(run/name)==h,name
assert json.loads((run/'allocation_check.json').read_text())['status']=='passed'
files=[]
for item in report['created_files']:
    p=Path(item['path']);assert p.parent==output and not p.is_symlink() and p.stat().st_uid==os.getuid()
    assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
    files.append(item)
assert set(report['arms'])=={'purified','orthogonal'}
for arm,record in report['arms'].items():
    assert record['parameters']==72482
    if m['kind']=='cpu':
        assert record['initial_memory_maxabs']<=1e-6 and record['perturbation_distance_error']<=1e-6
        assert record['unitary_error']<1e-9 and record['dense_density_error']<1e-9
        assert len(record['finite_difference'])==3
        assert record['nonzero_behavior']['features_action_delta']>1e-8
    else:
        assert len(record['steps'])==13 and len(record['forward_seconds'])==5 and record['timed_step_summary']['count']==10
        assert record['strict_restore_bit_exact'] and record['post_update_behavior']['features_action_delta']>1e-8
        assert [s['update'] for s in record['steps']]==list(range(1,14))
        assert all(s['indices']==([0,1] if i%2==0 else [2,3]) for i,s in enumerate(record['steps']))
        assert record['initial_parameters_sha256']!=record['final_parameters_sha256']
if m['kind']=='cpu':assert report['matched_initial_parameters_and_predictions'] and report['source_unchanged'] and report['leakage']['sanitization_poison_unchanged']
else:assert report['total_optimizer_updates']==26
assert not (run/'report.json').exists();shutil.copyfile(output/'report.json',run/'report.json')
verification={'status':'passed','verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'job_id':job['job_id'],'manifest_sha256':sha(run/'manifest.json'),'report_sha256':sha(run/'report.json'),'created_files':files,'accounting_receipt':job['accounting_receipt'],'source_snapshot_unchanged':True,'output_directory':str(output)}
with (run/'postrun_verification.json').open('x') as f:json.dump(verification,f,indent=2)
print(json.dumps(verification))
