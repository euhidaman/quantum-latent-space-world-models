"""Frozen all64-case evaluation, no hyperparameter selection."""
import time
import experiment
from files import write_case
from runtime import OUT,M,main,target,deadline,storage,write_json,progress,context

def work():
    target(M['profile_target']);rows=[];index=[]
    for n in [2,3]:
        for seed in range(75001,75017):
            for ci in [0,1]:
                context(stage='evaluate',n=n,seed=seed,condition=ci);deadline();z,meta=experiment.run_case(n,seed,ci,deadline);name=f'n{n}_s{seed}_c{ci}';size=write_case(OUT,name,z,meta,storage);index.append(dict(name=name,n=n,seed=seed,condition=ci,bytes=size));rows.append(meta);del z;progress('case_complete',name=name)
    write_json('case_files.json',index);summary=experiment.aggregate(rows);target(M['profile_target'])
    return dict(case_count=64,independent_seed_blocks=16,**summary,scope='Finite task-selection and classical frontier, not quantum or visual performance')
main(work)
