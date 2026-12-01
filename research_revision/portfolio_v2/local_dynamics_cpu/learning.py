"""Shared fixed training operations; called only inside costed jobs."""
import numpy as np
import torch
from model import World,state_numpy

def setup():
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False

def tensors(splits,mean,scale,device):
    return {k:(torch.tensor((x-mean)/scale,dtype=torch.float32,device=device),torch.tensor(a,dtype=torch.float32,device=device)) for k,(x,a) in splits.items()}
def batch(rng,x,a):
    ids=rng.integers(0,len(x),32);starts=rng.integers(0,57,32);t=starts[:,None]+np.arange(9)
    return x[ids,starts],a[ids[:,None],t[:,:8]],x[ids[:,None],t]
def update(model,opt,rng,x,a):
    z,u,target=batch(rng,x,a);opt.zero_grad(set_to_none=True);pred=model(z,u)
    loss=((pred[:,0]-target[:,0])**2).mean()+((pred[:,1:]-target[:,1:])**2).mean()
    if not torch.isfinite(loss):raise ValueError('nonfinite loss')
    loss.backward();norm=torch.nn.utils.clip_grad_norm_(model.parameters(),1,error_if_nonfinite=True);opt.step()
    return float(loss.detach()),float(norm)
@torch.no_grad()
def predict(model,x,a,h):return model(x[:,0],a[:,:h]).cpu().numpy()
def checkpoint(model,opt,rng,step):
    return dict(arm=model.arm,step=step,state={k:v.detach().cpu() for k,v in model.state_dict().items()},optimizer=opt.state_dict(),numpy_rng=rng.bit_generator.state,torch_rng=torch.get_rng_state(),cuda_rng=torch.cuda.get_rng_state_all() if torch.cuda.is_available() else [])
