"""D1 learned state world models; no I/O or implicit assets."""
import numpy as np
import torch
from torch import nn
ARMS=('Q-edge','Q-local','O-full','GRU')

def paulis():
    one=np.eye(2,dtype=complex);p=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
    def op(items):
        v=np.ones((1,1),complex)
        for i in range(4):v=np.kron(v,items.get(i,one))
        return v
    local=[op({i:x}) for i in range(4) for x in p]
    edge=[op({i:p[2],i+1:p[2]}) for i in range(3)]
    obs=local+[op({i:x,i+1:y}) for i in range(3) for x in p for y in p]
    return np.array(local+edge),np.array(obs)

def realify(x):
    return np.concatenate([np.concatenate([x.real,-x.imag],-1),np.concatenate([x.imag,x.real],-1)],-2)

class World(nn.Module):
    def __init__(self,arm,seed,dtype=torch.float32,device='cpu'):
        super().__init__();self.arm=arm
        # Explicit reseeding gives identical shared components independent of arm construction.
        torch.manual_seed(seed)
        self.encoder=nn.Sequential(nn.Linear(8,64),nn.SiLU(),nn.Linear(64,32))
        self.decoder=nn.Sequential(nn.Linear(39,64),nn.SiLU(),nn.Linear(64,8))
        torch.manual_seed(seed+100)
        if arm.startswith('Q'):
            raw=torch.randn(15,5)*.01
            self.coeff=nn.Parameter(raw[:15 if arm=='Q-edge' else 12].clone())
        elif arm=='O-full':
            self.coeff=nn.Parameter(torch.randn(496,5)*.01)
        else:self.gru=nn.GRUCell(4,32)
        gates,obs=paulis()
        # Pauli multiplication is a signed permutation in the realified coordinates.
        g=realify(-1j*gates);idx=np.argmax(abs(g),axis=-1);sgn=np.take_along_axis(g,idx[...,None],-1)[...,0]
        self.register_buffer('gindex',torch.tensor(idx,dtype=torch.long))
        self.register_buffer('gsign',torch.tensor(sgn))
        self.register_buffer('observable',torch.tensor(realify(obs)))
        self.register_buffer('upper',torch.triu_indices(32,32,1))
        self.to(device=device,dtype=dtype)
    def encode(self,x):
        z=self.encoder(x);norm=z.square().sum(-1,keepdim=True)
        if torch.any(norm<=1e-12):raise ValueError('zero initial latent')
        return z/torch.sqrt(norm)
    def features(self,z):
        norm=z.square().sum(-1,keepdim=True)
        if torch.any(norm<=1e-12):raise ValueError('zero readout latent')
        return torch.einsum('bi,oij,bj->bo',z,self.observable,z)/norm
    def decode(self,z):return self.decoder(self.features(z))
    def step(self,z,a):
        if self.arm.startswith('Q'):
            theta=.2*torch.tanh(a@self.coeff[:,:4].T+self.coeff[:,4])
            for i in range(len(self.coeff)):
                z=torch.cos(theta[:,i:i+1])*z+torch.sin(theta[:,i:i+1])*z[:,self.gindex[i]]*self.gsign[i]
            return z
        if self.arm=='O-full':
            v=.2*torch.tanh(a@self.coeff[:,:4].T+self.coeff[:,4]);s=z.new_zeros((len(z),32,32))
            s[:,self.upper[0],self.upper[1]]=v;s=s-s.transpose(-1,-2);eye=torch.eye(32,device=z.device,dtype=z.dtype)
            return torch.linalg.solve(eye-s/2,((eye+s/2)@z.unsqueeze(-1))).squeeze(-1)
        return self.gru(a,z)
    def forward(self,x,a):
        z=self.encode(x);ys=[self.decode(z)]
        for t in range(a.shape[1]):z=self.step(z,a[:,t]);ys.append(self.decode(z))
        return torch.stack(ys,1)

def state_numpy(model):return {k:v.detach().cpu().numpy() for k,v in model.state_dict().items()}
