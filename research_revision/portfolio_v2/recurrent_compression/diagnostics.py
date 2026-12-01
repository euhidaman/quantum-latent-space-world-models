"""Bounded failure-only durable diagnostics; no added per-operation disk traffic."""
import json,os
from pathlib import Path
CONTEXT={}
def context(**kw):
 CONTEXT.update(kw)
def fail(reason,**kw):
 from runtime import OUT
 record=dict(context=CONTEXT,reason=reason,**kw)
 path=OUT/'failure_context.json'
 with path.open('w') as f:
  json.dump(record,f,indent=2,allow_nan=False);f.flush();os.fsync(f.fileno())
def require(ok,reason,**kw):
 if not ok:fail(reason,**kw);raise AssertionError((reason,kw))
def exception_context(exc):
 frames=[];tb=exc.__traceback__
 while tb:
  frame=tb.tb_frame;vals={}
  for k in ['i','j','n','seed','ci','arm','operation','context','mass','evidence','err','scale','qr_orth','qr_res','svd_res','inputnorm']:
   if k in frame.f_locals:
    v=frame.f_locals[k]
    if isinstance(v,(int,str,bool,type(None))):vals[k]=v
    elif isinstance(v,float):vals[k]=repr(v)
    elif isinstance(v,dict):vals[k]=str(v)[:1024]
  frames.append(dict(file=Path(frame.f_code.co_filename).name,line=tb.tb_lineno,function=frame.f_code.co_name,values=vals));tb=tb.tb_next
 fail(type(exc).__name__,message=str(exc)[:2048],frames=frames[-24:])
