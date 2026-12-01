"""Lightweight synthetic Adam-resume identity check; no research data/assets."""
import copy,json,time
import torch
from models import PatchGRU
start=time.monotonic();torch.set_num_threads(1);torch.use_deterministic_algorithms(True);torch.manual_seed(17043)
x={'initial_features':torch.randn(1,256,384),'initial_proprio':torch.randn(1,2),'actions':torch.randn(1,3,10)}
y=torch.randn(1,3,256,384)
a=PatchGRU('residual');opt=torch.optim.Adam(a.parameters(),lr=.001)
def step(m,o):
 pred=m.rollout(**x);loss=(pred['features']-y).square().mean()+.1*pred['proprio'].square().mean();o.zero_grad(set_to_none=True);loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True);o.step()
step(a,opt);checkpoint=copy.deepcopy({'model':a.state_dict(),'optimizer':opt.state_dict()})
b=PatchGRU('residual');b.load_state_dict(checkpoint['model'],strict=True);optb=torch.optim.Adam(b.parameters(),lr=.001);optb.load_state_dict(checkpoint['optimizer'])
step(a,opt);step(b,optb)
assert all(torch.equal(v,b.state_dict()[k]) for k,v in a.state_dict().items())
assert all(float(v['step'])==2 for v in optb.state.values())
print(json.dumps({'status':'passed','uninterrupted_vs_restored_Adam_bit_exact':True,'steps':2,'research_data_used':False,'seconds':time.monotonic()-start}))
