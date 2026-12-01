"""Fixed four-case numerical/resource gate, no scientific selection from profile."""
import json,math,time
import experiment,auditor
from files import write_case,load_case
from runtime import OUT,M,main,deadline,sha,storage,verify,write_json,context

def work():
    start=time.perf_counter();verify();H=time.perf_counter()-start;context(stage='fixtures');checks=auditor.fixtures(deadline);rows=[];measures=[];hashes=[]
    for n in [2,3]:
        for ci in [0,1]:
            deadline();context(stage='profile_case',n=n,condition=ci);name=f'profile_n{n}_c{ci}';start=time.perf_counter();z,meta=experiment.run_case(n,75001,ci,deadline);size=write_case(OUT,name,z,meta,storage)
            for ext in ['.npz','.json']:
                p=OUT/(name+ext);s=time.perf_counter();sha(p);hashes.append(dict(bytes=p.stat().st_size,seconds=time.perf_counter()-s))
            P=time.perf_counter()-start;del z;start=time.perf_counter();z,loaded=load_case(OUT,name);auditor.audit_case(z,loaded,deadline)
            for _ in range(2):
                for ext in ['.npz','.json']:sha(OUT/(name+ext))
            A=time.perf_counter()-start;del z;rows.append(meta);measures.append(dict(n=n,condition=ci,producer=P,auditor=A,bytes=size))
    context(stage='aggregate_timing');dummy=[dict(next(r for r in rows if r['n']==n and r['condition']==ci),seed=seed) for n in [2,3] for seed in range(75001,75017) for ci in [0,1]]
    start=time.perf_counter();summary=experiment.aggregate(dummy,True);probe=dict(timing_only=True,summary=summary);size=len(json.dumps(probe).encode());probe['padding']='0'*(4*1024**2-size-128);write_json('metadata_probe.json',probe);Gp=time.perf_counter()-start
    start=time.perf_counter();json.loads((OUT/'metadata_probe.json').read_text());from audit import aggregate
    aggregate(dummy,True);Ga=time.perf_counter()-start
    p=OUT/'metadata_probe.json';start=time.perf_counter();sha(p);hashes.append(dict(bytes=p.stat().st_size,seconds=time.perf_counter()-start));rate=max(h['seconds']/h['bytes'] for h in hashes);fixed=max(h['seconds'] for h in hashes)
    B=16*sum(row['bytes'] for row in measures)+4*1024**2
    hp=rate*(sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())+2*1024**2)+fixed*(len(list(OUT.iterdir()))+len(M['sha256'])+8)
    predicted=[]
    for side,G in [('producer',Gp),('auditor',Ga)]:
        # Whole-case timings already include I/O; structural work cannot replace it.
        whole=sum(row[side]+checks['structural_case_seconds'][str(row['n'])][side] for row in measures)
        predicted.append(2*(16*whole+2*H+G+(2*hp if side=='producer' else hp)+5)+30)
    requests=[max(60,60*math.ceil(t/60)) for t in predicted];deadline();verify()
    return dict(checks=checks,measurements=measures,hash_measurements=hashes,package_integrity_seconds=H,profile_target_integrity_allowance_seconds=hp,aggregate_seconds=[Gp,Ga],projected_output_bytes=B,resource_admission=dict(accepted=bool(max(requests)<=480 and sum(requests)+60<=1080 and B<=256*1024**2),predicted_seconds=predicted,requests_seconds=requests),scope='Correctness/profile only; replicated metadata is timing-only, not scientific evidence')
main(work)
