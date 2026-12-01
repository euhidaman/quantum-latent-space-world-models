"""Prediction/data schemas and independently regenerated seeded initialization."""
import math
import numpy as np
import torch
import checkpoint_validation

def dataset(d,name):
    n=4096 if name=='train' else 512;dt=2 if name=='dev_gap' else 1
    assert set(d)=={'y','a','dt'}
    assert all(v.dtype==np.int8 for v in d.values()) and d['y'].shape==(n,128) and d['a'].shape==(n,128) and d['dt'].shape==(n,)
    assert np.isin(d['y'],[-1,1]).all() and np.isin(d['a'][:,:127],[-1,1]).all() and (d['a'][:,127]==0).all() and (d['dt']==dt).all()
def probability(p,shape,dtype=np.float32):
    assert p.shape==shape and p.dtype==dtype and np.isfinite(p).all() and (p>=0).all() and (p<=1).all()
def initial(family,seed):
    g=torch.Generator().manual_seed(seed);d={}
    if family=='q_tree':
        for name in ['v','w','instrument']:d[name]=torch.randn(15,generator=g,dtype=torch.float32)*.25
        d['action']=torch.randn(2,3,generator=g,dtype=torch.float32)*.25
        d['root']=torch.randn(2,2,generator=g,dtype=torch.float32)*.05;d['root'][0,0]+=1
    else:
        for name,shape in checkpoint_validation.shapes('c_gru').items():
            t=torch.empty(shape,dtype=torch.float32)
            if name=='head.weight':torch.nn.init.kaiming_uniform_(t,a=math.sqrt(5),generator=g)
            else:t.uniform_(-1/math.sqrt(32),1/math.sqrt(32),generator=g)
            d[name]=t
        tau=torch.tensor([2.,8.,32.,128.])-.1;d['raw_tau']=tau+torch.log(-torch.expm1(-tau))
    return d,g.get_state()
def fit_record(r):
    assert set(r)=={'fit_id','arm','seed','lr','updates','tag','curve','final_cal_bce','training_seconds','final_checkpoint','cal_predictions','ongoing_optimization_flag'}
    assert r['arm'] in ['q_tree','q_chain','c_multiscale','c_gru'] and type(r['seed']) is int
    assert r['fit_id']==f"{r['arm']}_{r['tag']}_{r['seed']}"
    assert r['final_checkpoint']==f"{r['fit_id']}_step{r['updates']}.pt" and r['cal_predictions']==r['fit_id']+'_cal.npz'
    assert type(r['ongoing_optimization_flag']) is bool
    for x in r['curve']:
        assert set(x)=={'step','cal_bce'} and type(x['step']) is int and type(x['cal_bce']) is float and np.isfinite(x['cal_bce']) and x['cal_bce']>=0
def log(rows,steps):
    assert len(rows)==steps
    for i,row in enumerate(rows,1):
        assert set(row)=={'step','loss','gradient_norm_before_clip'} and type(row['step']) is int and row['step']==i
        for key in ['loss','gradient_norm_before_clip']:assert type(row[key]) is float and np.isfinite(row[key]) and row[key]>=0
