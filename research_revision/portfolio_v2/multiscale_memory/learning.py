"""Frozen recipe utilities; all model selection uses CAL, never DEV."""
import io,time
import numpy as np
import torch
import model

LRS=[.001,.003];PILOT_SEED=92101;SEEDS=[92901,92902,92903]
def configure():
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
def sync(device):
    if str(device).startswith('cuda'):torch.cuda.synchronize()
def predict(m,arrays,horizon=32,batch=32,device='cpu'):
    outputs=[];m.eval()
    with torch.no_grad():
        for start in range(0,len(arrays['y']),batch):
            d=model.tensor_data({k:v[start:start+batch] for k,v in arrays.items()},device)
            p=m(**d,horizon=horizon);model.check_prob(p);outputs.append(p.cpu().numpy())
    m.train();return np.concatenate(outputs)
def bce(pred,y):
    target=(np.asarray(y,dtype=float)+1)/2
    return float(-(target*np.log(pred)+(1-target)*np.log1p(-pred)).mean())
def update(m,opt,batch):
    opt.zero_grad(set_to_none=True);p=m(**batch,horizon=32);model.check_prob(p)
    target=(batch['y'][:,64:96].to(p.dtype)+1)/2
    loss=torch.nn.functional.binary_cross_entropy(p,target)
    if not torch.isfinite(loss):raise ValueError('nonfinite loss')
    loss.backward();grad=torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
    opt.step();return float(loss.detach()),float(grad)
def checkpoint(m,opt,arm,seed,lr,step,rng):
    return dict(arm=arm,seed=seed,lr=lr,step=step,state={k:v.detach().cpu().clone() for k,v in m.state_dict().items()},optimizer=opt.state_dict(),numpy_rng=rng.bit_generator.state,torch_rng=torch.get_rng_state(),cuda_rng=torch.cuda.get_rng_state_all() if torch.cuda.is_available() else [],protocol='D2 frozen128slot multiscale memory')
def serialize(obj):
    b=io.BytesIO();torch.save(obj,b);return b.getvalue()
def parameters_bytes(m):return sum(x.numel()*x.element_size() for x in m.parameters())
