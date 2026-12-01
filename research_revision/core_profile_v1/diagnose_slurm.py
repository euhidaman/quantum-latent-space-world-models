"""One standard own-allocation scheduler query; archive error without fallback."""
import datetime,hashlib,json,os,shutil,subprocess,sys,time
from pathlib import Path
run=Path(__file__).resolve().parent;m=json.loads((run/'manifest.json').read_text())
out=Path(sys.argv[1]);phase=sys.argv[2];assert phase in ('before_modules','after_modules')
assert out.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi')) and not out.is_symlink()
job=os.environ['SLURM_JOB_ID'];assert job.isdigit()
# Submission receipt/ledger bind this batch ID to exactly this task package.
ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
items=[j for j in ledger['jobs'] if j['run_directory']==str(run) and j['job_id']==job]
assert len(items)==1 and items[0]['milestone']=='core_profile_v1' and items[0]['request']==m['request']
for n,h in m['sha256'].items():assert hashlib.sha256((run/n).read_bytes()).hexdigest()==h
keys=('SLURM_JOB_ID','SLURM_JOB_ACCOUNT','SLURM_JOB_PARTITION','SLURM_JOB_NUM_NODES','SLURM_CPUS_PER_TASK','SLURM_JOB_CPUS_PER_NODE','SLURM_MEM_PER_NODE','SLURM_GPUS_ON_NODE','SLURM_JOB_GPUS','SLURM_CONF','SLURM_PLUGIN_DIR','LOADEDMODULES')
client=shutil.which('scontrol');assert client
record={'phase':phase,'job_id':job,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'environment':{k:os.environ.get(k) for k in keys},'client':client,'resolved_client':str(Path(client).resolve()),'queries':[]}
for arguments in (['--version'],['show','job','-o',job]):
    command=[client,*arguments];start=time.monotonic()
    try:
        p=subprocess.run(command,capture_output=True,text=True,timeout=15)
        item={'command':command,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    except subprocess.TimeoutExpired as e:
        item={'command':command,'returncode':None,'stdout':(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else e.stdout,'stderr':(e.stderr or b'').decode() if isinstance(e.stderr,bytes) else e.stderr,'timeout_seconds':15}
    item['seconds']=time.monotonic()-start;record['queries'].append(item)
    if item['returncode']!=0:break
record['status']='passed' if len(record['queries'])==2 and all(x['returncode']==0 for x in record['queries']) else 'failed'
with (out/(phase+'.json')).open('x') as f:json.dump(record,f,indent=2)
print(json.dumps(record),flush=True)
if record['status']!='passed':sys.exit(1)
