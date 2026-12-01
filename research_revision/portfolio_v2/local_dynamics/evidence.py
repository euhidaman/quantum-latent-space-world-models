"""Strict checkpoint metadata audit, without replaying optimizer updates."""
import json,math
import numpy as np
import torch
from model import World
_RNG={};_LATEST={}
def finite(obj):
    if isinstance(obj,torch.Tensor):assert torch.isfinite(obj).all()
    elif isinstance(obj,np.ndarray):assert np.isfinite(obj).all()
    elif isinstance(obj,dict):
        for v in obj.values():finite(v)
    elif isinstance(obj,(tuple,list)):
        for v in obj:finite(v)
    elif isinstance(obj,(float,np.floating)):assert math.isfinite(float(obj))
def expected_rng(seed,step):
    key=(seed,step)
    if key not in _RNG:
        rng=np.random.default_rng(seed+200)
        if seed in _LATEST:
            last=_LATEST[seed];rng.bit_generator.state=_RNG[(seed,last)]
        else:last=0;_RNG[(seed,0)]=rng.bit_generator.state
        assert step>=last
        for t in range(last+1,step+1):rng.integers(0,512,32);rng.integers(0,57,32);_RNG[(seed,t)]=rng.bit_generator.state
        _LATEST[seed]=step
    return _RNG[key]
def validate(c,arm,seed,lr,step):
    assert set(c)=={'arm','step','state','optimizer','numpy_rng','torch_rng','cuda_rng'} and c['arm']==arm and type(c['step']) is int and c['step']==step
    finite(c);model=World(arm,seed);initial=model.state_dict();state=c['state'];assert set(state)==set(initial)
    for key,val in state.items():
        assert val.shape==initial[key].shape and val.dtype==initial[key].dtype
        if step==0 or key in dict(model.named_buffers()):assert torch.equal(val,initial[key])
    opt=c['optimizer'];assert set(opt)=={'state','param_groups'} and len(opt['param_groups'])==1;group=opt['param_groups'][0]
    assert group['lr']==lr and group['betas']==(.9,.999) and group['eps']==1e-8 and group['weight_decay']==0 and group['amsgrad'] is False and group['maximize'] is False
    params=list(model.parameters());assert group['params']==list(range(len(params)))
    assert set(opt['state'])==(set(range(len(params))) if step else set())
    for i,v in opt['state'].items():
        assert set(v)=={'step','exp_avg','exp_avg_sq'} and float(v['step'])==step
        for name in ['exp_avg','exp_avg_sq']:assert v[name].shape==params[i].shape and v[name].dtype==params[i].dtype
    assert c['numpy_rng']==expected_rng(seed,step)
    assert c['torch_rng'].dtype==torch.uint8 and c['torch_rng'].ndim==1
    assert isinstance(c['cuda_rng'],list) and all(v.dtype==torch.uint8 and v.ndim==1 for v in c['cuda_rng'])
    return True
