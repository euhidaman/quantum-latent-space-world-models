"""Complete independent J8 saved-output replay and frozen decision checks."""
import json
from pathlib import Path
import auditor
from runtime import M,OUT,main,target,storage,deadline,progress
from source_io import bindings,reference,IDENTITIES,load_case

def work():
 m,report=target();_,profile=target(M['profile_target']);assert profile['resource_admission']['accepted'] and M['request']['wall_seconds']==profile['resource_admission']['requests_seconds'][1]
 bindings();ref=reference();src=Path(m['output_directory']);files=json.loads((src/'case_files.json').read_text());summary=json.loads((src/'summary.json').read_text());assert len(files)==len(summary['cases'])==192;rows=[]
 for item,identity,expected in zip(files,IDENTITIES,summary['cases']):
  deadline();n,seed,ci=identity;name=f'n{n}_s{seed}_c{ci}';assert (item['name'],item['n'],item['seed'],item['condition'])==(name,n,seed,ci)
  assert item['bytes']==sum((src/(name+s)).stat().st_size for s in ['.npz','.json'])
  z,meta=load_case(src,name);assert (meta['n'],meta['seed'],meta['condition'])==identity and meta==expected;auditor.audit_case(z,meta,ref);rows.append(meta);del z;progress('case_audited',name=name)
 recomputed=auditor.aggregate(rows);auditor.compare_summary(summary['summary'],recomputed);auditor.compare_summary({k:report[k] for k in recomputed},recomputed)
 assert report['case_count']==192 and report['state_count']==768 and report['independent_seed_blocks']==16
 target();bindings();return dict(cases=192,states=768,maximum_normalized_replay_error=auditor.v.MAX,primary_passed=recomputed['primary_passed'],specificity_passed=recomputed['specificity_passed'],scope='Independent same-input probability/subspace/forecast/metric replay; not a recurrent filter')
main(work)
