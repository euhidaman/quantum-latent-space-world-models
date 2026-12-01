"""Frozen reductions, calibration selection and paired-trajectory uncertainty."""
import numpy as np
ARMS=('Q-edge','Q-local','O-full','GRU');SEEDS=(81901,81902,81903)
def errors(pred,target):
    assert pred.shape==target.shape and np.isfinite(pred).all() and np.isfinite(target).all()
    squared=(pred-target)**2
    return dict(primary=float(squared[:,1:].mean()),h0=float(squared[:,0].mean()),per_trajectory=squared[:,1:].mean((1,2)).tolist(),per_horizon=squared.mean((0,2)).tolist(),per_component=squared.mean((0,1)).tolist())
def summarize(records,cheap_cal,cheap_dev):
    selected=min(('O-full','GRU'),key=lambda arm:(np.mean([records[f'{arm}_{s}']['cal']['primary'] for s in SEEDS]),ARMS.index(arm)))
    cheap_name=min(('ridge','persistence','velocity'),key=lambda k:(cheap_cal[k]['primary'],('ridge','persistence','velocity').index(k)))
    prim=lambda arm:np.array([records[f'{arm}_{s}']['dev']['primary'] for s in SEEDS])
    edge,local,classic=prim('Q-edge'),prim('Q-local'),prim(selected)
    gate=bool(np.all(edge<=.9*local) and edge.mean()<=1.1*classic.mean() and np.all(edge<=.75*cheap_dev['persistence']['primary']) and np.all(classic<=.75*cheap_dev['persistence']['primary']))
    practical=bool(np.all(edge<=.9*cheap_dev[cheap_name]['primary']) and edge.mean()<=1.1*classic.mean())
    contrasts={}
    rng=np.random.default_rng(82901);indices=rng.integers(0,128,(10000,128))
    for other in ('Q-local',selected):
        diff=np.mean([np.array(records[f'Q-edge_{s}']['dev']['per_trajectory'])-np.array(records[f'{other}_{s}']['dev']['per_trajectory']) for s in SEEDS],axis=0)
        samples=diff[indices].mean(1);contrasts[other]=dict(mean=float(diff.mean()),trajectory_bootstrap_95=np.quantile(samples,[.025,.975]).tolist(),seed_differences=(edge-prim(other)).tolist())
    return dict(ratios={a:[None if den<=1e-12 else float(num/den) for num,den in zip(edge,prim(a))] for a in ('Q-local',selected)},selected_classical=selected,selected_cheap=cheap_name,mechanism_gate=gate,practical_gate=practical,primary_by_arm={a:prim(a).tolist() for a in ARMS},h0_pass={k:v['dev']['h0']<=.02 for k,v in records.items()},contrasts=contrasts)

def native_errors(pred,target,scale):
    sq=((pred-target)*scale)**2
    return dict(q_mse=float(sq[:,1:,:4].mean()),p_mse=float(sq[:,1:,4:].mean()),q_per_horizon=sq[:,:,:4].mean((0,2)).tolist(),p_per_horizon=sq[:,:,4:].mean((0,2)).tolist())
