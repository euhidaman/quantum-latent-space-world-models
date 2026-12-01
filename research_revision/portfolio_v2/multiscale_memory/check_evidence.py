"""Durable diagnostics precede assertions; diagnostic errors cannot hide violations."""
import json,os,math
from runtime import OUT

def clean(v):
    if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [clean(x) for x in v]
    if isinstance(v,float) and not math.isfinite(v):return repr(v)
    return v

def require(label,passed,**observed):
    passed=bool(passed);record=dict(check=label,passed=passed,**observed)
    try:
        with (OUT/'named_checks.jsonl').open('a') as f:
            f.write(json.dumps(clean(record),allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())
    except Exception as error:
        if not passed:raise AssertionError(label+' failed; diagnostic write also failed: '+repr(error)) from error
        raise
    if not passed:raise AssertionError(json.dumps(clean(record)))

def close(label,error,tolerance,**meta):
    error=float(error);require(label,math.isfinite(error) and error<=tolerance,error=error,tolerance=tolerance,**meta)
