"""Bounded two-coordinate auxiliary-belief prototype, never a latent-core replacement.

N=2,d=4 is intentional: joint() is a bounded adjacent-pair readout. No claim
that enumerating the joint extends to many slots. Host features remain frozen.
"""
from __future__ import annotations
import torch
from torch import nn
from torch.nn import functional as F


def bin_position(state):
    if not torch.isfinite(state).all() or (state < 0).any() or (state >= 65).any():
        raise ValueError('position outside fixed engineering coordinate support [0,65)')
    return torch.bucketize(state.contiguous(), state.new_tensor([16.,32.,48.]), right=True)


class AuxiliaryBelief(nn.Module):
    """Equal real trainable parameter counts, not equal model classes/compute.

    PSC: two mixed LPS cores, chi2/kappa2. TT: two nonnegative cores, chi8.
    Both initial-core heads emit64 real scalars. Transition head emits64:
    PSC two complex4x4 generators; TT two stochastic factors/site (composition).
    """
    def __init__(self, arm, feature_dim=384, hidden=32):
        super().__init__()
        if arm not in ('psc','tt'): raise ValueError('unknown arm')
        self.arm=arm
        self.bridge=nn.Sequential(nn.Linear(feature_dim+2,hidden),nn.Tanh())
        self.initial=nn.Linear(hidden,64)
        self.transition=nn.Sequential(nn.Linear(hidden+10,hidden),nn.Tanh(),nn.Linear(hidden,64))
        self.readout=nn.Sequential(nn.Linear(24,hidden),nn.Tanh(),nn.Linear(hidden,feature_dim))
        self.likelihood_logits=nn.Parameter(torch.eye(4).repeat(2,1,1)*2)

    def initialize(self, features, proprio):
        """features[B,P,D], proprio normalized[B,2]; no future observation."""
        context=self.bridge(torch.cat((features.mean(1),proprio),-1))
        values=self.initial(context)
        if self.arm=='psc':
            v=values.reshape(-1,2,4,2,2,2)
            z=torch.complex(v[...,0],v[...,1])
            state=(z[:,0],z[:,1].permute(0,3,1,2)) # [B,x,k,r], [B,r,y,l]
        else:
            v=F.softplus(values.reshape(-1,2,4,8))+1e-5
            state=(v[:,0],v[:,1].transpose(1,2))
        return self.normalize(state),context

    def joint(self,state):
        x,y=state
        if self.arm=='psc':
            # Pair contraction, no global density matrix or state enumeration.
            px=torch.einsum('bxkr,bxks->bxrs',x,x.conj())
            py=torch.einsum('bryl,bsyl->byrs',y,y.conj())
            p=torch.einsum('bxrs,byrs->bxy',px,py).real
        else:
            p=torch.einsum('bxr,bry->bxy',x,y)
        # The mathematical contractions are nonnegative; reject real violations.
        if (p.detach() < -1e-6).any() or not torch.isfinite(p).all():
            raise ValueError('invalid pair contraction')
        p=p.clamp_min(0)
        z=p.sum((1,2),keepdim=True)
        if (z.detach()<=1e-20).any(): raise ValueError('zero/underflow belief normalization')
        return p/z

    def normalize(self,state):
        x,y=state
        if self.arm=='psc':
            px=torch.einsum('bxkr,bxks->brs',x,x.conj())
            py=torch.einsum('bryl,bsyl->brs',y,y.conj())
            z=torch.einsum('brs,brs->b',px,py).real
            scale=z.sqrt()[:,None,None,None]
        else:
            z=torch.einsum('bxr,bry->b',x,y)
            scale=z[:,None,None]
        if not torch.isfinite(z).all() or (z.detach()<=1e-20).any(): raise ValueError('invalid normalizer')
        return x/scale,y

    def operators(self,context,action):
        v=self.transition(torch.cat((context,action),-1)).reshape(-1,2,2,4,4)
        if self.arm=='psc':
            g=torch.complex(v[:,:,0],v[:,:,1])*.05
            return torch.matrix_exp(g-g.mH)
        # Every output used: two column-stochastic maps compose at each site.
        a=v[:,:,0].softmax(-2); b=v[:,:,1].softmax(-2)
        return a@b

    def predict(self,state,context,action):
        op=self.operators(context,action);x,y=state
        if self.arm=='psc':
            result=(torch.einsum('bux,bxkr->bukr',op[:,0],x),
                    torch.einsum('bvy,bryl->brvl',op[:,1],y))
        else:
            result=(torch.einsum('bux,bxr->bur',op[:,0],x),
                    torch.einsum('bvy,bry->brv',op[:,1],y))
        return self.normalize(result)

    def likelihood(self):
        # Normalized over observed symbols, same fixed smoothing in both arms.
        return (1-4e-4)*self.likelihood_logits.softmax(1)+1e-4

    def condition(self,state,evidence):
        ell=self.likelihood()
        wx=ell[0,evidence[:,0]];wy=ell[1,evidence[:,1]]
        q=(self.joint(state)*wx[:,:,None]*wy[:,None,:]).sum((1,2))
        if (q.detach()<=0).any():raise ValueError('impossible evidence')
        x,y=state
        if self.arm=='psc':result=x*wx.sqrt()[:,:,None,None], y*wy.sqrt()[:,None,:,None]
        else:result=x*wx[:,:,None], y*wy[:,None,:]
        return self.normalize(result),q

    def residual(self,state):
        p=self.joint(state)
        v=torch.cat((p.sum(2),p.sum(1),p.flatten(1)),-1)
        return self.readout(v)[:,None,:] # same residual at each patch, declared restriction

    def rollout(self,features,proprio,actions):
        state,context=self.initialize(features,proprio)
        probabilities=[];residuals=[]
        for t in range(actions.shape[1]):
            state=self.predict(state,context,actions[:,t])
            probabilities.append(self.joint(state));residuals.append(self.residual(state))
        return torch.stack(probabilities,1),torch.stack(residuals,1)

    def filter_sequence(self,features,proprio,actions,evidence):
        state,context=self.initialize(features,proprio); likelihoods=[]
        for t in range(actions.shape[1]):
            state=self.predict(state,context,actions[:,t])
            state,q=self.condition(state,evidence[:,t]);likelihoods.append(q)
        return state,torch.stack(likelihoods,1)

    def candidate_cost(self,features,proprio,candidates,host_predictions,goal_features,goal_mode,beta=.1):
        """Shared finite-candidate planner interface; no claimed closed-loop success.

        Each candidate is a batch row, actions [C,H,10], host [C,H,P,D].
        Goal feature/label are legitimate goal inputs, never filtering evidence.
        """
        p,residual=self.rollout(features,proprio,candidates)
        feature_cost=(host_predictions[:,-1]+residual[:,-1]-goal_features).square().mean((1,2))
        grid=torch.arange(4,device=p.device,dtype=p.dtype)
        event_cost=(grid[:,None]-goal_mode[0]).square()+(grid[None,:]-goal_mode[1]).square()
        return feature_cost+beta*(p[:,-1]*event_cost).sum((1,2))/18


def pilot_loss(model,batch):
    p,residual=model.rollout(batch['initial_features'],batch['initial_proprio'],batch['actions'])
    labels=batch['labels'];index=labels[...,0]*4+labels[...,1]
    prob=p.flatten(-2).gather(-1,index.unsqueeze(-1)).squeeze(-1)
    nll=-prob.clamp_min(1e-8).log().mean()
    feature=(batch['host_predictions']+residual-batch['target_features']).square().mean()
    _,q=model.filter_sequence(batch['initial_features'],batch['initial_proprio'],batch['actions'],labels)
    observation=-q.log().mean()
    return nll+feature+.1*observation,{'nll':nll,'feature_mse':feature,'observation_nll':observation,'raw_zero_count':(prob==0).sum()}
