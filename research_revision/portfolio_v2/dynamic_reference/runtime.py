"""Owned immutable package and output guard; all callers execute through Slurm."""
import hashlib
import json
import os
import resource
import time
import traceback
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
M = json.loads((ROOT/"manifest.json").read_text())
OUT = Path(M["output_directory"])
TASK = "profile" if M["task"]=="profile_retry1" else M["task"]
START = time.monotonic()
CONTEXT={}
def context(**values):
    CONTEXT.clear();CONTEXT.update(values)
# Process address-space guard includes opaque LAPACK/Python/loaded trace coexistence.
resource.setrlimit(resource.RLIMIT_AS,(3*1024**3,3*1024**3))

def storage(additional=0):
    """Fixed task-specific limit per immutable run, including file-container allowance before writes."""
    actual = sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())
    assert actual+additional <= 256*1024**2-512*1024, ("storage cap reserving final report", actual, additional)
    return actual


def write_json(name,value):
    document=json.dumps(value,allow_nan=False)
    assert len(document.encode())<=4*1024**2
    storage(len(document.encode()))
    if TASK!='profile':
        extras=sum(p.stat().st_size for p in OUT.iterdir() if p.is_file() and not p.name.startswith(('n2_s','n3_s')))
        assert extras+len(document.encode())+512*1024<=4*1024**2
    with (OUT/name).open('x') as f:f.write(document)

def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(1024**2), b""):
            h.update(b)
    return h.hexdigest()


def deadline():
    limit = 40 if TASK=='profile' else M['request']['wall_seconds']-30
    if time.monotonic()-START > limit:
        raise TimeoutError(f"J9 {limit}s runner boundary")


def verify():
    assert ROOT.resolve() == ROOT and ROOT.is_relative_to(
        Path("/home/euhid/qiwm_nibi/research_revision/runs"))
    assert OUT.resolve() == OUT and OUT.is_relative_to(
        Path("/scratch/euhid/qiwm_nibi/runs"))
    assert OUT.stat().st_uid == os.getuid()
    for name, value in M["sha256"].items():
        p = ROOT/name
        assert p.resolve() == p and sha(p) == value
    for ref in M["references"].values():
        p = Path(ref["path"])
        assert p.resolve() == p and sha(p) == ref["sha256"]


def target(item=None):
    item = M["target"] if item is None else item
    for ref in item.values():
        p = Path(ref["path"])
        assert p.resolve() == p and sha(p) == ref["sha256"]
    manifest = json.loads(Path(item["manifest"]["path"]).read_text())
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


def progress(event, **values):
    record=dict(event=event,elapsed=time.monotonic()-START,**values)
    line=json.dumps(record,allow_nan=False)
    storage(len(line)+1)
    with (OUT/'progress.jsonl').open('a') as f:
        f.write(line+'\n');f.flush();os.fsync(f.fileno())
    print(line,flush=True)


def main(work):
    result = dict(status="running", job_id=os.environ["SLURM_JOB_ID"],
                  task=M["task"])
    try:
        print("J9 stage: package prehash", time.monotonic(), flush=True)
        verify()
        assert {p.name for p in OUT.iterdir()} == {"dependencies.json"}
        result.update(work())
        print("J9 stage: external posthash", time.monotonic(), flush=True)
        deadline()
        result["actual_output_bytes_before_report"] = storage()
        verify()
        result["status"] = "passed"
    except Exception as exc:
        result.update(status="failed", failure=traceback.format_exc())
        try:
            frames=[];tb=exc.__traceback__
            while tb:
                values={k:(val if type(val)!=float or math.isfinite(val) else repr(val)) for k,val in tb.tb_frame.f_locals.items() if k in ['n','seed','ci','t','oi','k','ev','mass','e','scale'] and type(val) in [int,float,bool]}
                frames.append(dict(file=Path(tb.tb_frame.f_code.co_filename).name,line=tb.tb_lineno,function=tb.tb_frame.f_code.co_name,values=values));tb=tb.tb_next
            (OUT/'failure_context.json').write_text(json.dumps(dict(type=type(exc).__name__,message=str(exc),context=CONTEXT,frames=frames),allow_nan=False))
        except Exception as diagnostic_error:
            result['diagnostic_write_error']=repr(diagnostic_error)
        raise
    finally:
        result.update(elapsed_seconds=time.monotonic()-START,
                      peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        result["created_files"] = [
            dict(path=str(p), sha256=sha(p))
            for p in OUT.iterdir() if p.is_file() and p.name != "report.json"]
        document=json.dumps(result,indent=2,allow_nan=False)
        assert len(document.encode())<=(256 if TASK=='profile' else 512)*1024
        assert sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())+len(document.encode())<=256*1024**2
        if TASK!='profile':
            extras=sum(p.stat().st_size for p in OUT.iterdir() if p.is_file() and not p.name.startswith(('n2_s','n3_s')))
            assert extras+len(document.encode())<=4*1024**2
        (OUT/"report.json").write_text(document)
