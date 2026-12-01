"""Complete-history causal process trees and matched classical memories."""
import torch
from torch import nn

ARMS=['q_tree','q_chain','c_multiscale','c_gru']
EPS=.001
def pauli(dtype=torch.complex64,device=None):
    return torch.tensor([[[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],dtype=dtype,device=device)
def cayley(h):
    eye=torch.eye(h.shape[-1],dtype=h.dtype,device=h.device)
    return torch.linalg.solve(eye-.5j*h,eye+.5j*h)
def superop(u):return torch.einsum('...ik,...jl->...ijkl',u,u.conj()).reshape(*u.shape[:-2],u.shape[-1]**2,u.shape[-1]**2)
def jointsuper(u):
    u=u.reshape(2,2,2,2)
    return torch.einsum('aebf,cgdh->acegbdfh',u,u.conj()).reshape(16,16)
def normalize(x):return x/torch.linalg.vector_norm(x,dim=-1,keepdim=True).clamp_min(1e-30)
def fuse(g,a,b):
    tmp=a@g.permute(1,0,2).reshape(16,256)
    return (tmp.reshape(*a.shape[:-1],16,16)*b.unsqueeze(-2)).sum(-1)
def left_environment(g,e,b):
    return ((e@g.reshape(16,256)).reshape(*e.shape[:-1],16,16)*b.unsqueeze(-2)).sum(-1)
def right_environment(g,e,a):
    return ((e@g.reshape(16,256)).reshape(*e.shape[:-1],16,16)*a.unsqueeze(-1)).sum(-2)

class Quantum(nn.Module):
    def __init__(self,arm,seed,dtype=torch.float32):
        super().__init__();self.arm=arm;torch.manual_seed(seed)
        for name in ['v','w','instrument']:self.register_parameter(name,nn.Parameter(torch.randn(15,dtype=dtype)*.25))
        self.action=nn.Parameter(torch.randn(2,3,dtype=dtype)*.25)
        root=torch.randn(2,2,dtype=dtype)*.05;root[0,0]+=1;self.root=nn.Parameter(root)
    def ingredients(self):
        cd=torch.complex128 if self.v.dtype==torch.float64 else torch.complex64
        p=pauli(cd,self.v.device);basis=torch.stack([torch.kron(x,y) for i,x in enumerate(p) for j,y in enumerate(p) if i or j])
        v,w,m=[cayley(torch.einsum('k,kij->ij',getattr(self,n).to(cd),basis)) for n in ['v','w','instrument']]
        eye=torch.eye(4,dtype=cd,device=p.device);tau=torch.tensor([1.,0,0,0],dtype=cd,device=p.device)
        attach=torch.kron(eye,tau[:,None]);trace=torch.kron(eye,torch.eye(2,dtype=cd,device=p.device).reshape(1,4))
        l=(trace@jointsuper(w.mH)).reshape(4,4,4)
        middle=jointsuper(w@v.mH).reshape(4,4,4,4)
        r=(jointsuper(v)@attach).reshape(4,4,4)
        gamma=torch.einsum('rje,keif,lfu->ruiljk',l,middle,r).reshape(16,16,16)
        ks=m.reshape(2,2,2,2)[:,:,:,0].permute(1,0,2)
        raw=superop(ks);total=raw.sum(0)
        instrument=(1-EPS)*raw+EPS/2*total[None]
        action=cayley(torch.einsum('ak,kij->aij',(self.action[0,None]+torch.tensor([-1.,1.],device=p.device)[:,None]*self.action[1,None]).to(cd),p[1:]))
        root=torch.complex(self.root[:,0],self.root[:,1]);norm=torch.linalg.vector_norm(root)
        if not torch.isfinite(norm) or norm.detach()<1e-12:raise ValueError('invalid root')
        root=root/norm;rho=torch.outer(root,root.conj()).reshape(4)
        env=torch.outer(torch.eye(2,dtype=cd,device=p.device).reshape(4),rho).reshape(16)
        return gamma,instrument,action,env,(v,w,ks)
    def leaves(self,y,a,dt,ingredients):
        g,inst,u,e,_=ingredients;B,L=y.shape
        # Last dummy action is identity. Observation at a leaf precedes its action.
        actions=torch.stack([torch.eye(2,dtype=u.dtype,device=u.device),u[0],u[1]])
        index=torch.where(a==0,0,(a+3)//2).long()
        action=actions[index]
        # Supported fixed data spacing is 1 or2; no data-dependent branch on outcomes.
        action=torch.where((dt[:,None,None,None]==2),action@action,action)
        su=superop(action)
        selected=inst[((y+1)//2).long()]
        selected=su@selected;channel=su@inst.sum(0);positive=su@inst[1]
        known=torch.arange(L,device=y.device)<64
        leaf=torch.where(known[None,:,None,None],selected,channel).reshape(B,L,16)
        return leaf,channel.reshape(B,L,16),positive.reshape(B,L,16)
    def environments(self,leaf,g,root):
        B,L,_=leaf.shape
        if self.arm=='q_tree':
            levels=[normalize(leaf)]
            while levels[-1].shape[1]>1:
                z=levels[-1];levels.append(normalize(fuse(g,z[:,::2],z[:,1::2])))
            env=normalize(root.expand(B,1,16))
            for z in reversed(levels[:-1]):
                left=normalize(left_environment(g,env,z[:,1::2]));right=normalize(right_environment(g,env,z[:,::2]))
                env=torch.stack([left,right],2).reshape(B,-1,16)
            return env
        prefixes=[normalize(leaf[:,0])]
        for t in range(1,L):prefixes.append(normalize(fuse(g,prefixes[-1],normalize(leaf[:,t]))))
        env=normalize(root.expand(B,16));out=[None]*L
        for t in range(L-1,0,-1):
            out[t]=normalize(right_environment(g,env,prefixes[t-1]));env=normalize(left_environment(g,env,normalize(leaf[:,t])))
        out[0]=env;return torch.stack(out,1)
    def forward(self,y,a,dt,horizon=32):
        ingredients=self.ingredients();leaf,channel,positive=self.leaves(y,a,dt,ingredients)
        e=self.environments(leaf,ingredients[0],ingredients[3])[:,64:64+horizon]
        num=(e*positive[:,64:64+horizon]).sum(-1);den=(e*channel[:,64:64+horizon]).sum(-1)
        ratio=num/den
        tol=1e-9 if ratio.dtype==torch.complex128 else 2e-4
        if not torch.isfinite(ratio).all() or (den.real<=0).any() or (den.imag.abs()>tol*den.real.abs()).any() or (ratio.imag.abs()>tol).any():
            raise ValueError('nonfinite/negative evidence or imaginary conditional probability')
        # The differentiable path is unclipped; real probabilities also checked at caller boundaries.
        return ratio.real

class Classical(nn.Module):
    def __init__(self,arm,seed,dtype=torch.float32):
        super().__init__();self.arm=arm;torch.manual_seed(seed)
        self.cell=nn.GRUCell(3,32,dtype=dtype);self.head=nn.Linear(32,1,dtype=dtype)
        if arm=='c_multiscale':
            tau=torch.tensor([2.,8.,32.,128.],dtype=dtype)-.1
            self.raw_tau=nn.Parameter(tau+torch.log(-torch.expm1(-tau)))
    def step(self,x,h):
        z=self.cell(x,h)
        if self.arm=='c_multiscale':
            tau=torch.nn.functional.softplus(self.raw_tau)+.1;alpha=torch.exp(-1/tau).repeat_interleave(8)
            z=alpha*h+(1-alpha)*z
        return z
    def forward(self,y,a,dt,horizon=32):
        dtype=self.head.weight.dtype;y=y.to(dtype);a=a.to(dtype);h=torch.zeros(len(y),32,device=y.device,dtype=dtype);out=[];extra_step=bool((dt==2).any())
        for t in range(63+horizon):
            yy=y[:,t] if t<64 else torch.zeros_like(y[:,t]);mask=torch.full_like(yy,float(t<64))
            h=self.step(torch.stack([yy,a[:,t],mask],-1),h)
            if extra_step:
                h2=self.step(torch.stack([torch.zeros_like(yy),a[:,t],torch.zeros_like(yy)],-1),h)
                h=torch.where((dt==2)[:,None],h2,h)
            if t>=63:out.append((1-EPS)*torch.sigmoid(self.head(h)[:,0])+EPS/2)
        return torch.stack(out,1)

def create(arm,seed,dtype=torch.float32,device='cpu'):
    return (Quantum(arm,seed,dtype) if arm.startswith('q') else Classical(arm,seed,dtype)).to(device)

def tensor_data(data,device='cpu'):
    return {k:torch.as_tensor(data[k],device=device) for k in ('y','a','dt')}

def check_prob(p):
    if not torch.isfinite(p).all() or p.min()<EPS/2-2e-4 or p.max()>1-EPS/2+2e-4:raise ValueError('invalid conditional probability')
