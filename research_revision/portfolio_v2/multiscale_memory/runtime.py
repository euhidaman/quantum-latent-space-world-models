"""Own immutable sources/outputs; no global caches or implicit downloads."""
import hashlib,json,os,resource,time,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parent;M=json.loads((ROOT/'manifest.json').read_text());OUT=Path(M['output_directory']);START=time.monotonic()
TASK='profile' if M['task']=='profile_retry1' else M['task']
def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024**2),b''):h.update(b)
    return h.hexdigest()
def deadline():
    if time.monotonic()-START>M['request']['wall_seconds']-30:raise TimeoutError('D2 fixed time guard')
def storage(extra=0):
    size=sum(p.stat().st_size for p in OUT.iterdir() if p.is_file());assert size+extra<=1024*1024**2-1024**2;return size
def write(name,obj):
    s=json.dumps(obj,allow_nan=False);storage(len(s));p=OUT/name
    with p.open('x') as f:f.write(s)
def verify():
    assert ROOT.stat().st_uid==os.getuid() and ROOT.resolve()==ROOT and ROOT.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
    assert OUT.resolve()==OUT and OUT.is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs')) and OUT.stat().st_uid==os.getuid()
    for name,h in M['sha256'].items():assert (ROOT/name).resolve()==ROOT/name and sha(ROOT/name)==h
    for ref in M.get('target',{}).values():assert sha(ref['path'])==ref['sha256']
    for ref in M.get('retry_evidence',{}).values():
        p=Path(ref['path'])
        assert p.resolve()==p and p.stat().st_uid==os.getuid()
        assert any(p.is_relative_to(base) for base in [Path('/home/euhid/qiwm_nibi'),Path('/scratch/euhid/qiwm_nibi')])
        assert sha(p)==ref['sha256']
READ_TARGETS={}
def verified_target(item,expected_task):
    READ_TARGETS[item['manifest']['path']]=(item,expected_task)
    for ref in item.values():
        p = Path(ref["path"])
        assert p.resolve() == p and sha(p) == ref["sha256"]
    manifest_path=Path(item['manifest']['path']);assert manifest_path.resolve()==manifest_path and manifest_path.is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs')) and manifest_path.stat().st_uid==os.getuid()
    manifest = json.loads(manifest_path.read_text());assert manifest['milestone']==M['milestone']
    actual_task='profile' if manifest['task']=='profile_retry1' else manifest['task']
    assert actual_task==expected_task
    if manifest['task']=='profile_retry1':
        assert manifest['retry_of_job_id']=='24851617' and manifest['retry_evidence']
        for ref in manifest['retry_evidence'].values():assert sha(ref['path'])==ref['sha256']
    report = json.loads(Path(item["report"]["path"]).read_text())
    assert report["status"] == "passed"
    ledger = json.loads(Path(
        "/home/euhid/qiwm_nibi/research_revision/pilot_budget.json").read_text())
    job = next(j for j in ledger["jobs"] if j["job_id"] == report["job_id"])
    assert job["status"] == "accounted" and job["scheduler_state"] == "COMPLETED"
    assert job["exit_code"] == "0:0" and job["request"] == manifest["request"]
    assert job["accounting_receipt"] == item["accounting"]["path"]
    assert job["run_directory"] == str(Path(item["manifest"]["path"]).parent)
    assert job["manifest_sha256"] == item["manifest"]["sha256"]
    allocation = json.loads(Path(item["allocation"]["path"]).read_text())
    assert allocation["status"] == "passed"
    assert allocation["job_id"] == report["job_id"]
    from approved_routing import validate_actual_route, validate_gpu_type
    receipt = json.loads(Path(item["accounting"]["path"]).read_text())
    rows = [line.split("|") for line in receipt["sacct_stdout"].splitlines()
            if line.split("|")[0] == report["job_id"]]
    assert len(rows) == 1
    row = rows[0]
    request = manifest["request"]
    assert row[1:3] == ["euhid", request["account"]]
    validate_actual_route(row[2], request["partition"], row[3])
    assert row[4] == "COMPLETED" and row[8] == "0:0"
    assert int(row[6]) == request["cpus"]
    tres = dict(x.split("=", 1) for x in row[7].split(","))
    validate_gpu_type(request["gpus"], tres)
    assert int(tres.get("gres/gpu", 0)) == request["gpus"]
    assert int(tres["cpu"]) == request["cpus"] and int(tres["node"]) == 1
    assert tres["mem"] == str(request["memory_gib"])+"G"
    assert int(row[5]) == job["elapsed_allocation_seconds"]
    assert int(row[5]) <= request["wall_seconds"]

    assert allocation["manifest_sha256"] == job["manifest_sha256"]
    for name, value in manifest["sha256"].items():
        assert sha(Path(job["run_directory"])/name) == value
    for ref in report["created_files"]:
        p = Path(ref["path"])
        assert p.resolve() == p and p.parent == Path(manifest["output_directory"])
        assert sha(p) == ref["sha256"]
    return manifest, report


def target():
    return verified_target(M['target'],{'profile':'checks','fit':'profile','audit':'fit'}[TASK])

def progress(**obj):
    obj['elapsed']=time.monotonic()-START;line=json.dumps(obj,allow_nan=False)
    with (OUT/'progress.jsonl').open('a') as f:f.write(line+'\n');f.flush()
    print(line,flush=True)
def main(work):
    result=dict(status='running',job_id=os.environ['SLURM_JOB_ID'],task=M['task'])
    try:
        verify();assert {p.name for p in OUT.iterdir()}=={'dependencies.json'};result.update(work());deadline();verify();
        if 'target' in M:target()
        for item,expected in list(READ_TARGETS.values()):verified_target(item,expected)
        result['status']='passed'
    except Exception:
        result.update(status='failed',failure=traceback.format_exc());raise
    finally:
        result.update(elapsed_seconds=time.monotonic()-START,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,actual_output_bytes_before_report=sum(p.stat().st_size for p in OUT.iterdir() if p.is_file()))
        result['created_files']=[dict(path=str(p),sha256=sha(p)) for p in OUT.iterdir() if p.is_file() and p.name!='report.json']
        (OUT/'report.json').write_text(json.dumps(result,indent=2,allow_nan=False))

def save_torch(name,obj):
    import io,torch
    buf=io.BytesIO();torch.save(obj,buf);blob=buf.getvalue();storage(len(blob))
    with (OUT/name).open('xb') as f:f.write(blob)
    return len(blob)
def save_npz(name,**arrays):
    import io,numpy as np
    buf=io.BytesIO();np.savez(buf,**arrays);blob=buf.getvalue();storage(len(blob))
    with (OUT/name).open('xb') as f:f.write(blob)
    return len(blob)
def diagnostics(name,obj):
    # Replace only this task's own disposable in-progress diagnostic, never external artifacts.
    text=json.dumps(obj,allow_nan=False);storage(len(text));p=OUT/name
    assert p.parent.resolve()==OUT and not p.is_symlink()
    with p.open('w') as f:f.write(text);f.flush();os.fsync(f.fileno())
