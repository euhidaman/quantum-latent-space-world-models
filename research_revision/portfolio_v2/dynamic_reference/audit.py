"""Independent saved-output verification and result gates; import has no work."""
import json
from pathlib import Path
import numpy as np
import independent as v
from auditor import audit_case
from files import load_case

def aggregate(rows,timing_only=False):
    by={}
    for n in [2,3]:
        by[str(n)]={}
        for ci in [0,1]:
            rs=[r for r in rows if r['n']==n and r['condition']==ci];assert len(rs)==16
            values=np.array([r['primary_per_arm'] for r in rs]);draws=np.random.Generator(np.random.PCG64(75021)).integers(0,16,(10000,16));boot=np.sum(values[draws],1)/16
            by[str(n)][str(ci)]=dict(coded_mean=(values.sum(0)/16).tolist(),coded_seed=values.tolist(),coded_bootstrap95=np.quantile(boot,[.025,.975],axis=0).T.tolist(),zero_mean=(np.sum([r['zero_per_arm'] for r in rs],0)/16).tolist(),identity_mean=(np.sum([r['identity_per_arm'] for r in rs],0)/16).tolist(),failures=[dict(seed=r['seed'],failures=r['failures']) for r in rs if r['failures']])
    p=by['3']['1'];complete=not any(f['k']==32 for row in rows if row['n']==3 and row['condition']==1 for f in row['failures']);a=bool(p['coded_mean'][1]>.02 and p['coded_bootstrap95'][1][0]>.01);b=bool(complete and p['coded_mean'][3]>.01 and p['coded_bootstrap95'][3][0]>.005)
    return dict(by_condition=by,ambiguity_gate=a,memory_need_gate=b,regime_admitted=a and b,primary_k32_complete=complete,timing_only=timing_only)

def work():
    from runtime import M,OUT,target,deadline,progress,write_json,context
    m,report=target();assert m['profile_target']==M['profile_target'];src=Path(m['output_directory']);index=json.loads((src/'case_files.json').read_text());expected=[(n,s,c) for n in [2,3] for s in range(75001,75017) for c in [0,1]];assert len(index)==64;rows=[];updates=0
    assert report['case_count']==64 and report['independent_seed_blocks']==16
    for item,(n,s,c) in zip(index,expected):
        context(stage='independent_audit',n=n,seed=s,condition=c);deadline();name=f'n{n}_s{s}_c{c}';assert item['name']==name and [item[k] for k in ['n','seed','condition']]==[n,s,c];z,meta=load_case(src,name);assert (meta['n'],meta['seed'],meta['condition'])==(n,s,c)
        assert set(item)=={'name','n','seed','condition','bytes'} and item['bytes']==sum((src/(name+ext)).stat().st_size for ext in ['.npz','.json'])
        result=audit_case(z,meta,deadline);updates+=result['sensor_updates'];rows.append(meta);del z;progress('case_audited',name=name)
    summary=aggregate(rows)
    for n,cases in summary['by_condition'].items():
        for ci,values in cases.items():
            for k,x in values.items():
                if k=='failures':assert x==report['by_condition'][n][ci][k]
                else:v.close(x,report['by_condition'][n][ci][k])
    for k in ['ambiguity_gate','memory_need_gate','regime_admitted','primary_k32_complete','timing_only']:assert summary[k]==report[k]
    write_json('costs.json',dict(cases=[dict(n=r['n'],seed=r['seed'],condition=r['condition'],timing=r['timing'],retained_bytes=r['retained_bytes'],reference_belief_bytes=r['reference_belief_bytes'],geometry_bytes=r['geometry_bytes'],failures=r['failures']) for r in rows]))
    target();target(M['profile_target'])
    return dict(case_count=64,sensor_updates=updates,maximum_normalized_replay_error=v.MAX,**summary,scope='Independent probability replay with disclosed shared exact-byte policy verification')
if __name__=='__main__':
    from runtime import main
    main(work)
