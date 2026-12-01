"""Fixed J4 constructive comparison on accepted J3 development posteriors."""
from pathlib import Path
import time
import numpy as np
import core
from audit import checks
from runtime import M,OUT,main,target,deadline,storage,progress

def work():
    rm,rr=target(M['reference']);assert rr['useful_target'];fixture=checks();results={};times={}
    for n in [2,3,4]:
        with np.load(Path(rm['output_directory'])/f'n{n}.npz',allow_pickle=False) as archive:ref={k:archive[k] for k in archive.files}
        start=time.monotonic()
        z,record=core.evaluate_n(ref,n,deadline,progress);times[str(n)]=time.monotonic()-start
        storage(sum(v.nbytes for v in z.values())+1024**2)
        with (OUT/f'n{n}.npz').open('xb') as f:np.savez(f,**z)
        results[str(n)]=record;progress('complete_n',n=n,seconds=times[str(n)])
    target(M['reference'])
    return dict(scope='Constructive compression on reused development reference inputs; no learned or recurrent compact filtering',checks=fixture,
        by_n=results,n_elapsed_seconds=times,decisions=core.decisions(results['4']),arms=list(core.ARMS),horizons=[1,2,4],origins=[4,8,12,16],
        case_count=192,posterior_count=768,independent_seed_blocks=16,training=False)

if __name__=='__main__':main(work)
