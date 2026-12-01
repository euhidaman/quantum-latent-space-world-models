import unittest,time,json,os
from pathlib import Path
import torch
from qiwm_nibi.auxiliary import AuxiliaryBelief,bin_position,pilot_loss

class AuxiliaryCorrectness(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1);torch.manual_seed(171)
        self.f=torch.randn(2,3,6,dtype=torch.float64)
        self.u=torch.randn(2,2,dtype=torch.float64)
        self.actions=torch.randn(2,3,10,dtype=torch.float64)
    def model(self,arm):return AuxiliaryBelief(arm,feature_dim=6,hidden=5).double()
    def test_fixed_bins_and_invalid_support(self):
        self.assertEqual(bin_position(torch.tensor([[0.,16.],[32.,64.999]])).tolist(),[[0,1],[2,3]])
        with self.assertRaises(ValueError):bin_position(torch.tensor([[65.,0.]]))
    def test_equal_real_parameters_and_used_gradients(self):
        counts=[]
        for arm in ('psc','tt'):
            torch.manual_seed(17);m=self.model(arm);counts.append(sum(p.numel() for p in m.parameters()))
            b={'initial_features':self.f,'initial_proprio':self.u,'actions':self.actions,
               'labels':torch.tensor([[[0,1],[2,3],[1,2]],[[2,1],[1,0],[3,0]]]),
               'host_predictions':torch.randn(2,3,3,6,dtype=torch.float64),
               'target_features':torch.randn(2,3,3,6,dtype=torch.float64)}
            loss,_=pilot_loss(m,b);loss.backward()
            for n,p in m.named_parameters():
                self.assertIsNotNone(p.grad,n);self.assertTrue(torch.isfinite(p.grad).all(),n)
                self.assertGreater(float(p.grad.abs().sum()),0,n)
            before=loss.item();torch.optim.SGD(m.parameters(),lr=1e-4).step()
            self.assertLess(pilot_loss(m,b)[0].item(),before)
        self.assertEqual(*counts)
    def test_psc_dense_unitary_and_bayes(self):
        m=self.model('psc');state,c=m.initialize(self.f,self.u);x,y=state
        amp=torch.einsum('bxkr,bryl->bxykl',x,y).reshape(2,16,4)
        rho=amp@amp.mH;p=m.joint(state)
        torch.testing.assert_close(rho.diagonal(dim1=-2,dim2=-1).real.reshape(2,4,4),p)
        op=m.operators(c,self.actions[:,0]);eye=torch.eye(4,dtype=op.dtype).expand_as(op)
        torch.testing.assert_close(op.mH@op,eye,atol=1e-12,rtol=1e-12)
        updated=m.predict(state,c,self.actions[:,0]);q=m.joint(updated)
        for b in range(2):
            u=torch.kron(op[b,0].contiguous(),op[b,1].contiguous());dense=u@rho[b]@u.mH
            torch.testing.assert_close(q[b],dense.diagonal().real.reshape(4,4))
        self.bayes(m,updated)
    def test_tt_dense_stochastic_and_bayes(self):
        m=self.model('tt');state,c=m.initialize(self.f,self.u);p=m.joint(state);op=m.operators(c,self.actions[:,0])
        torch.testing.assert_close(op.sum(-2),torch.ones_like(op.sum(-2)))
        updated=m.predict(state,c,self.actions[:,0]);expected=op[:,0]@p@op[:,1].transpose(-1,-2)
        torch.testing.assert_close(m.joint(updated),expected)
        self.bayes(m,updated)
    def bayes(self,m,state):
        p=m.joint(state);e=torch.tensor([[1,2],[0,3]]);ell=m.likelihood()
        torch.testing.assert_close(ell.sum(1),torch.ones_like(ell.sum(1)))
        weight=ell[0,e[:,0],:,None]*ell[1,e[:,1],None,:]
        expected=p*weight;den=expected.sum((1,2));post,q=m.condition(state,e)
        torch.testing.assert_close(q,den);torch.testing.assert_close(m.joint(post),expected/den[:,None,None])
    def test_psc_gauge_and_complex_gradient(self):
        m=self.model('psc');state,c=m.initialize(self.f,self.u)
        phase=torch.exp(torch.tensor(.7j,dtype=torch.complex128))
        torch.testing.assert_close(m.joint((state[0]*phase,state[1])),m.joint(state))
        value=m.rollout(self.f,self.u,self.actions)[0][:,:,0,1].sum()
        param=m.transition[-1].weight;g=torch.autograd.grad(value,param)[0][0,0]
        old=param[0,0].item();eps=1e-6
        with torch.no_grad():
            param[0,0]=old+eps;plus=m.rollout(self.f,self.u,self.actions)[0][:,:,0,1].sum()
            param[0,0]=old-eps;minus=m.rollout(self.f,self.u,self.actions)[0][:,:,0,1].sum();param[0,0]=old
        torch.testing.assert_close(g,(plus-minus)/(2*eps),atol=1e-8,rtol=1e-4)
    def test_action_causality_normalization_and_checkpoint(self):
        for arm in ('psc','tt'):
            m=self.model(arm);p,r=m.rollout(self.f,self.u,self.actions)
            other=self.actions.clone();other[:,-1]*=-1
            q,s=m.rollout(self.f,self.u,other)
            torch.testing.assert_close(p.sum((-1,-2)),torch.ones(2,3,dtype=p.dtype))
            self.assertTrue(torch.equal(p[:,:2],q[:,:2]));self.assertGreater(float((p[:,-1]-q[:,-1]).abs().max()),1e-9)
            # In-memory checkpoint round trip; no restart/training-resume claim.
            clone=self.model(arm);clone.load_state_dict(m.state_dict(),strict=True)
            self.assertTrue(torch.equal(p,clone.rollout(self.f,self.u,self.actions)[0]))
    def test_candidate_cost_matches_declared_expression(self):
        for arm in ('psc','tt'):
            m=self.model(arm);host=torch.randn(2,3,3,6,dtype=torch.float64);goal=torch.zeros(2,3,6,dtype=torch.float64)
            p,r=m.rollout(self.f,self.u,self.actions);cost=m.candidate_cost(self.f,self.u,self.actions,host,goal,(0,3))
            grid=torch.arange(4,dtype=p.dtype);event=grid[:,None]**2+(grid[None,:]-3)**2
            expected=(host[:,-1]+r[:,-1]).square().mean((1,2))+.1*(p[:,-1]*event).sum((1,2))/18
            torch.testing.assert_close(cost,expected)

if __name__=='__main__':
    assert os.environ.get('SLURM_JOB_ID'),'substantial checks require Slurm'
    start=time.monotonic();suite=unittest.defaultTestLoader.loadTestsFromTestCase(AuxiliaryCorrectness)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    record={'status':'passed' if result.wasSuccessful() else 'failed','job_id':os.environ['SLURM_JOB_ID'],
            'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'elapsed_seconds':time.monotonic()-start}
    with Path('correctness.json').open('x') as f:json.dump(record,f,indent=2)
    raise SystemExit(not result.wasSuccessful())
