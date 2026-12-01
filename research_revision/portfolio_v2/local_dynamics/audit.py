from pathlib import Path
from auditor import audit
from runtime import main,target,write,deadline,diagnostics

def work():
    manifest,report=target();assert report['run_count']==20 and report['checkpoint_count']==244
    return audit(Path(manifest['output_directory']),lambda result:diagnostics('audit_diagnostics.json',result),deadline)
if __name__=='__main__':main(work)
