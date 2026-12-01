import numpy as np
import torch
from torch import nn

class PhysicsFilter(nn.Module):
 def __init__(self):
  super().__init__();self.logits=nn.Parameter(torch.logit(torch.tensor([.30,.20],dtype=torch.float64)))
  maps=torch.zeros(2,3,8,8,dtype=torch.float64)
  for flip in (0,1):
   for a in range(3):
    for previous in range(8):
     phase,velocity=divmod(previous,2);v=velocity^flip;phase=(phase+2*v-1+a-1)%4;maps[flip,a,2*phase+v,previous]=1
  self.register_buffer('maps',maps);self.register_buffer('identity_emission',torch.nn.functional.one_hot(torch.arange(8)//2,4).T.to(torch.float64))
 def forward(self,actions,outcomes,visible):
  f,q=self.logits.sigmoid();transition=(1-f)*self.maps[0]+f*self.maps[1];emission=(1-q)*self.identity_emission+q/4
  operators=transition[:,None]*emission[None,:,:,None];belief=torch.full((len(actions),8),.125,dtype=torch.float64,device=actions.device);probs=[]
  for t in range(actions.shape[1]):
   post=(operators[actions[:,t]]*belief[:,None,None,:]).sum(-1);p=post.sum(-1);probs.append(p);ix=torch.arange(len(actions),device=actions.device);conditioned=post[ix,outcomes[:,t]]/p[ix,outcomes[:,t],None];belief=torch.where(visible[:,t,None],conditioned,post.sum(1))
  return torch.stack(probs,1)

def parity_predict(actions,outcomes,visible,q=.05):
 a,y,v=[x.numpy() if torch.is_tensor(x) else x for x in (actions,outcomes,visible)];emission=np.array([[(1-q)/2*(o%2==z)+q/4 for z in range(2)] for o in range(4)])
 b=np.full((len(a),2),.5);ps=[]
 for t in range(a.shape[1]):
  b=np.where((a[:,t]==1)[:,None],b[:,::-1],b);p=b@emission.T;ps.append(p);chosen=b*emission[y[:,t]];chosen/=chosen.sum(-1,keepdims=True);b=np.where(v[:,t,None],chosen,b)
 return np.stack(ps,1)

def physics_numpy(actions,outcomes,visible,f,q):
 a,y,v=[x.numpy() if torch.is_tensor(x) else x for x in (actions,outcomes,visible)];b=np.full((len(a),8),.125);ps=[]
 # Separate transition then emission rather than combined operator in Torch.
 matrices=np.zeros((3,8,8))
 for previous in range(8):
  x,velocity=divmod(previous,2)
  for action in range(3):
   for flip in (0,1):
    vv=velocity^flip;xx=(x+2*vv-1+action-1)%4;matrices[action,2*xx+vv,previous]+=f if flip else 1-f
 emit=np.array([[(1-q)*(j//2==o)+q/4 for j in range(8)] for o in range(4)])
 for t in range(a.shape[1]):
  b=np.sum(matrices[a[:,t]]*b[:,None,:],axis=-1);p=b@emit.T;ps.append(p);post=b*emit[y[:,t]];post/=post.sum(-1,keepdims=True);b=np.where(v[:,t,None],post,b)
 return np.stack(ps,1)
