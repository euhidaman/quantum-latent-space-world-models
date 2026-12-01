"""Run fixed correctness gates then exact reference/compression evaluation."""
import time
import numpy as np
import core
from audit import checks
from runtime import main,deadline,storage,OUT,progress

def work():
    check=checks();result={};times={}
    for n in [2,3,4]:
        start=time.monotonic();z,summary=core.evaluate_n(n,deadline,progress);times[str(n)]=time.monotonic()-start
        storage(sum(v.nbytes for v in z.values())+1024**2)
        with (OUT/f'n{n}.npz').open('xb') as f:np.savez(f,**z)
        result[str(n)]=summary;print('J3 completed n',n,'seconds',times[str(n)],flush=True)
    return dict(scope='Reference/oracle compression only, no deployed approximate filter or learned model',
        checks=check,by_n=result,n_elapsed_seconds=times,useful_target=any(any(result[str(n)]['useful_conditions']) for n in [3,4]),
        case_count=192,independent_seed_blocks=16,distinct_physical_paths=48,
        arms=list(core.ARMS),horizons=[1,2,4],origins=list(core.ORIGINS),training=False)

if __name__=='__main__':main(work)
