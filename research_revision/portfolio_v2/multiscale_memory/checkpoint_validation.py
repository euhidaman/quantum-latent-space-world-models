"""Canonical D2 checkpoint contract; used by audit and measured audit profiling."""
import numpy as np
import torch

def validate_cuda_rng(states,seed):
    # Pinned PyTorch2.7 CUDA Philox state: uint64 seed and uint64 offset.
    # This recipe initializes/samples on CPU and consumes no CUDA random values.
    assert isinstance(states,list) and len(states)==1
    state=states[0]
    assert torch.is_tensor(state) and state.device.type=='cpu'
    assert state.dtype==torch.uint8 and tuple(state.shape)==(16,)
    expected=torch.tensor(list(int(seed).to_bytes(8,'little')+bytes(8)),dtype=torch.uint8)
    assert torch.equal(state,expected)
    if torch.cuda.is_available():
        # Confirm the pinned representation against a fresh allocated-device generator.
        assert torch.equal(torch.Generator(device='cuda').manual_seed(seed).get_state().cpu(),expected)

def shapes(arm):
    if arm.startswith('q'):return {'v':(15,),'w':(15,),'instrument':(15,),'action':(2,3),'root':(2,2)}
    core={'cell.weight_ih':(96,3),'cell.weight_hh':(96,32),'cell.bias_ih':(96,),'cell.bias_hh':(96,),'head.weight':(1,32),'head.bias':(1,)}
    return {'raw_tau':(4,),**core} if arm=='c_multiscale' else core

def validate(ck,arm,seed,lr,step,initial_rng=None):
    assert set(ck)=={'arm','seed','lr','step','state','optimizer','numpy_rng','torch_rng','cuda_rng','protocol'}
    assert (ck['arm'],ck['seed'],ck['lr'],ck['step'])==(arm,seed,lr,step)
    assert ck['protocol']=='D2 frozen128slot multiscale memory'
    expected=shapes(arm);assert set(ck['state'])==set(expected)
    for key,shape in expected.items():
        t=ck['state'][key];assert torch.is_tensor(t) and t.dtype==torch.float32 and tuple(t.shape)==shape and torch.isfinite(t).all()
    optimizer=ck['optimizer'];assert set(optimizer)=={'state','param_groups'} and len(optimizer['param_groups'])==1
    group=optimizer['param_groups'][0];assert group['params']==list(range(len(expected)))
    assert group['lr']==lr and tuple(group['betas'])==(.9,.999) and group['eps']==1e-8 and group['weight_decay']==0 and not group['amsgrad'] and not group['maximize']
    assert group['foreach'] is None and group['capturable'] is False and group['differentiable'] is False and group['fused'] is None
    assert set(optimizer['state'])==(set(range(len(expected))) if step else set())
    for index,shape in enumerate(expected.values()):
        if not step:break
        slot=optimizer['state'][index];assert set(slot)=={'step','exp_avg','exp_avg_sq'} and slot['step'].numel()==1 and slot['step'].dtype==torch.float32 and torch.isfinite(slot['step']).all() and slot['step'].item()==step
        for key in ['exp_avg','exp_avg_sq']:
            t=slot[key];assert tuple(t.shape)==shape and t.dtype==torch.float32 and torch.isfinite(t).all()
        assert (slot['exp_avg_sq']>=0).all()
    rng=np.random.default_rng(seed);rng.integers(0,4096,size=(step,32))
    assert ck['numpy_rng']==rng.bit_generator.state
    assert ck['torch_rng'].dtype==torch.uint8 and ck['torch_rng'].ndim==1 and ck['torch_rng'].numel()>100
    validate_cuda_rng(ck['cuda_rng'],seed)
    if initial_rng is not None:
        assert torch.equal(ck['torch_rng'],initial_rng['torch_rng']) and torch.equal(ck['cuda_rng'][0],initial_rng['cuda_rng'][0])
    return True
