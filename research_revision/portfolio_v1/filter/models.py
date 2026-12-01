"""Small controlled action/outcome filters; all inference inputs are explicit."""
import torch
from torch import nn
F=torch.nn.functional
DT=torch.float64;CD=torch.complex128

def complete(w):
 # Stable unique Gram Cholesky normalization, equivalent to thin QR with positive R diagonal.
 l=torch.linalg.cholesky(w.mH@w)
 return torch.linalg.solve_triangular(l,w.mH,upper=False).mH

class Instrument(nn.Module):
 def __init__(self,kind):
  super().__init__();self.kind=kind;self.d=3 if kind=='hqmm3' else int(kind.removeprefix('classical'))
  d=self.d
  if kind=='hqmm3':
   self.raw=nn.Parameter(torch.randn(3,24,3,dtype=CD)*.2)
   self.initial=nn.Parameter(torch.eye(d,dtype=CD)+torch.randn(d,d,dtype=CD)*.05)
  else:
   self.raw=nn.Parameter(torch.randn(3,4,d,d,dtype=DT)*.1)
   self.initial=nn.Parameter(torch.zeros(d,dtype=DT))
 def operators(self):
  if self.kind=='hqmm3':return complete(self.raw).reshape(3,4,2,3,3)
  return self.raw.reshape(3,4*self.d,self.d).softmax(1).reshape(3,4,self.d,self.d)
 def initial_state(self,batch):
  if self.kind=='hqmm3':
   rho=self.initial@self.initial.mH;rho=rho/rho.trace().real
   return rho.expand(batch,-1,-1)
  return self.initial.softmax(0).expand(batch,-1)
 def step(self,state,action,operators):
  k=operators[action]
  if self.kind=='hqmm3':
   post=(k@state[:,None,None]@k.mH).sum(2);p=post.diagonal(dim1=-2,dim2=-1).sum(-1).real
  else:post=torch.einsum('byji,bi->byj',k,state);p=post.sum(-1)
  return p,post
 def forward(self,actions,outcomes,visible,return_states=False):
  state=self.initial_state(len(actions));ops=self.operators();probs=[];states=[]
  for t in range(actions.shape[1]):
   p,post=self.step(state,actions[:,t],ops);probs.append(p)
   ix=torch.arange(len(actions),device=actions.device);chosen=post[ix,outcomes[:,t]];den=p[ix,outcomes[:,t]]
   chosen=chosen/den.reshape(-1,*([1]*(chosen.ndim-1)))
   state=torch.where(visible[:,t].reshape(-1,*([1]*(chosen.ndim-1))),chosen,post.sum(1));states.append(state)
  p=torch.stack(probs,1)
  return (p,torch.stack(states,1)) if return_states else p

class GRU(nn.Module):
 def __init__(self):
  super().__init__();self.cell=nn.GRUCell(8,8,dtype=DT);self.head=nn.Linear(8,4,dtype=DT);self.initial=nn.Parameter(torch.zeros(8,dtype=DT))
 def forward(self,actions,outcomes,visible,return_states=False):
  h=self.initial.expand(len(actions),-1);prev=torch.zeros(len(actions),4,device=h.device,dtype=DT);seen=torch.zeros(len(actions),1,device=h.device,dtype=DT);p=[];states=[]
  for t in range(actions.shape[1]):
   inp=torch.cat((F.one_hot(actions[:,t],3).to(DT),prev,seen),-1);h=self.cell(inp,h);p.append(self.head(h).softmax(-1));states.append(h)
   seen=visible[:,t,None].to(DT);prev=F.one_hot(outcomes[:,t],4).to(DT)*seen
  z=torch.stack(p,1);return (z,torch.stack(states,1)) if return_states else z

def create(kind):return GRU() if kind=='gru8' else Instrument(kind)
def nll(p,y):
 q=p.gather(-1,y[...,None]).squeeze(-1)
 if not torch.isfinite(p).all() or (p < -1e-9).any() or (q<=0).any() or (p.sum(-1)-1).abs().max()>1e-9:raise RuntimeError('invalid likelihood')
 return -q.log().mean()
def realblock(z):return torch.cat((torch.cat((z.real,-z.imag),-1),torch.cat((z.imag,z.real),-1)),-2)
