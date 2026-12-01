"""Pinned supported client, complete error capture, fail-closed allocation check."""
import hashlib,json,os,re,shutil,subprocess,time
from pathlib import Path
from approved_routing import validate_actual_route, validate_gpu_type
run=Path(__file__).resolve().parent
m=json.loads((run/'manifest.json').read_text());r=m['request']
job=os.environ['SLURM_JOB_ID'];assert job.isdigit()
record={'status':'started','job_id':job,'queries':[],'manifest_sha256':hashlib.sha256((run/'manifest.json').read_bytes()).hexdigest(),
        'unchanged_config':{k:os.environ.get(k) for k in ('SLURM_CONF','SLURM_PLUGIN_DIR')}}
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024**2),b''):h.update(block)
    return h.hexdigest()
try:
    for name,expected in m['sha256'].items():
        path=run/name;assert not path.is_symlink() and path.resolve().is_relative_to(run)
        assert sha(path)==expected,name
    ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
    matches=[j for j in ledger['jobs'] if j['job_id']==job and j['run_directory']==str(run)]
    assert len(matches)==1 and matches[0]['request']==r and matches[0]['milestone']==m['milestone']
    if r['gpus']:
        installed=json.loads((run/'installed_client_evidence.json').read_text())
        for path,expected in installed['sha256'].items():assert sha(path)==expected,path
        client='/opt/software/slurm/25.11.8/bin/scontrol'
        assert client in installed['sha256']
        record['installed_software_sha256']=installed['sha256']
    else:client=shutil.which('scontrol');assert client
    record.update(client=client,resolved_client=str(Path(client).resolve()))
    for arguments in (['--version'],['show','job','-o',job]):
        command=[client,*arguments];start=time.monotonic()
        try:
            p=subprocess.run(command,capture_output=True,text=True,timeout=30)
            query={'command':command,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'seconds':time.monotonic()-start}
        except subprocess.TimeoutExpired as e:
            query={'command':command,'returncode':None,'stdout':e.stdout.decode() if isinstance(e.stdout,bytes) else e.stdout,'stderr':e.stderr.decode() if isinstance(e.stderr,bytes) else e.stderr,'timeout_seconds':30}
        record['queries'].append(query)
        if query['returncode']!=0:raise RuntimeError('standard client failed; captured evidence retained, no fallback')
    record['scontrol']=p.stdout
    fields=dict(re.findall(r'(\w+)=([^\s]+)',p.stdout))
    assert fields['UserId'].split('(')[0]=='euhid' and fields['Account']==r['account']
    validate_actual_route(r['account'],r['partition'],fields['Partition'])
    assert int(fields['NumCPUs'])==r['cpus'] and int(fields['NumNodes'])==1
    assert fields['TimeLimit']==f"{r['wall_seconds']//3600:02d}:{r['wall_seconds']%3600//60:02d}:{r['wall_seconds']%60:02d}"
    assert fields['Command']==str(run/'job.sh') and fields['WorkDir']==str(run)
    assert fields['MinMemoryNode']==str(r['memory_gib'])+'G'
    tres=dict(item.split('=',1) for item in fields['AllocTRES'].split(','))
    assert int(tres.get('gres/gpu','0'))==r['gpus'];validate_gpu_type(r['gpus'],tres)
    record['status']='passed'
except Exception as e:
    record.update(status='failed',error=repr(e));raise
finally:
    with (run/'allocation_check.json').open('x') as f:json.dump(record,f,indent=2)
    print(json.dumps(record),flush=True)
