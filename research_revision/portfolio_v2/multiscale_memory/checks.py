"""Frozen CPU construction, task adequacy and independent replay profile."""
import itertools,time
import numpy as np
import torch
import data,model,independent
from check_evidence import require,close
from runtime import main,write,save_npz,save_torch,progress,deadline,diagnostics

def work():
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
    result={};begin=time.monotonic();splits={}
    for name,(n,seed,dt) in data.SPLITS.items():
        splits[name]=data.generate(n,seed,dt)
        d=splits[name];require('split_schema',d['y'].shape==(n,128) and d['a'].shape==(n,128) and d['dt'].shape==(n,) and all(v.dtype==np.int8 for v in d.values()) and np.all(np.isin(d['y'],[-1,1])) and np.all(np.isin(d['a'][:,:-1],[-1,1])) and np.all(d['a'][:,-1]==0) and np.all(d['dt']==dt),split=name,count=n,seed=seed,dt=dt)
        save_npz(name+'.npz',**splits[name]);deadline()
    result['data_generation_seconds']=time.monotonic()-begin
    transition=data.transitions();initial=data.initial()
    require('reference_finite_positive',np.isfinite(transition).all() and np.min(transition)>=0 and np.isfinite(initial).all() and np.min(initial)>=0)
    close('transition_row_mass',np.max(abs(transition.sum(-1)-1)),1e-12)
    close('initial_mass',abs(initial.sum()-1),1e-12)
    cal=splits['cal'];begin=time.monotonic();refs={k:data.oracle(cal,keep=k) for k in [1,16,64]}
    witness=data.oracle(data.fixture());gate=dict(same_current_history_delta=float(abs(witness[0,:16]-witness[1,:16]).max()),full_vs_last1_kl=float(data.kl(refs[64][:,:32],refs[1][:,:32]).mean()),full_vs_last16_kl=float(data.kl(refs[64][:,:32],refs[16][:,:32]).mean()))
    gate['passed']=bool(gate['same_current_history_delta']>=.05 and gate['full_vs_last1_kl']>=.002 and gate['full_vs_last16_kl']>=.0005)
    save_npz('cal_reference.npz',**{'keep'+str(k):v for k,v in refs.items()},fixture=witness)
    result['memory_gate']=gate;progress(memory_gate=gate)
    refdiff=0
    for sample in [{k:v[:4] for k,v in cal.items()},data.generate(4,94003,2)]:
        for keep in [1,16,64]:
            a,b=data.oracle(sample,keep),independent.reference(sample,keep);require('reference_arrays_finite',np.isfinite(a).all() and np.isfinite(b).all(),keep=keep,dt=sample['dt'].tolist());refdiff=max(refdiff,float(abs(a-b).max()))
    close('reference_replay',refdiff,1e-12);result['reference_independent_max_difference']=refdiff
    # Enumerate all initial/next hidden states and final y for a short conditioned path.
    short={k:v[:1].copy() for k,v in cal.items()};short['y'][0,:2]=[-1,1];short['a'][0,:2]=[1,-1]
    numerator=denominator=0.;flip=(1-np.exp(-1/data.TAU))/2
    for h0,h1,h2 in itertools.product(data.H,repeat=3):
        pp0=1-data.sigmoid(h0@data.WEIGHTS)
        hh1=np.prod(np.where(h0==h1,1-flip,flip));pp1=data.sigmoid(-.3+.8+h1@data.WEIGHTS+.3*h1[3])
        hh2=np.prod(np.where(h1==h2,1-flip,flip));pp2=data.sigmoid(.3-.8+h2@data.WEIGHTS-.3*h2[3])
        weight=pp0*hh1*pp1*hh2/16;denominator+=weight;numerator+=weight*pp2
    short_pred=data.oracle(short,keep=2,horizon=1,context=2)[0,0];close('short_path_enumeration_dt1',abs(short_pred-numerator/denominator),1e-12)
    result['short_hidden_path_enumeration_difference']=float(abs(short_pred-numerator/denominator))
    numerator=denominator=0.
    for h0,h1,h2 in itertools.product(data.H,repeat=3):
        initial_weight=(1-data.sigmoid(h0@data.WEIGHTS))/16
        hh1=np.prod(np.where(h0==h1,1-flip,flip));hh2=np.prod(np.where(h1==h2,1-flip,flip))
        pp1=data.sigmoid(-.3+.8+h1@data.WEIGHTS+.3*h1[3])
        for y1 in [-1,1]:
            weight=initial_weight*hh1*hh2*(pp1 if y1==1 else 1-pp1)
            pp2=data.sigmoid(.3*y1+.8+h2@data.WEIGHTS+.3*h2[3]);denominator+=weight;numerator+=weight*pp2
    short['dt'][:]=2;short_pred=data.oracle(short,keep=1,horizon=1,context=1)[0,0]
    close('short_path_enumeration_dt2_hidden_y',abs(short_pred-numerator/denominator),1e-12)
    result['reference_seconds']=time.monotonic()-begin
    # Full numerical construction checks are retained even if the task regime gate fails.
    q=model.create('q_tree',94001,torch.float64);q2=model.create('q_chain',94001,torch.float64)
    require('paired_quantum_initialization',all(torch.equal(v,q2.state_dict()[k]) for k,v in q.state_dict().items()))
    g,inst,u,root,(v,w,ks)=q.ingredients();ng,ni,nu,nroot=independent.ingredients(q.state_dict())
    close('gamma_direct_circuit',np.max(abs(g.detach().numpy()-ng)),1e-9)
    trace=torch.eye(2,dtype=torch.complex128).reshape(4)
    ident=torch.eye(4,dtype=torch.complex128).reshape(1,16)
    fused=model.fuse(g,ident,ident).reshape(4,4)
    close('scale_consistency_identity',torch.max(abs(fused-torch.eye(4))).detach(),1e-9)
    close('kraus_completeness',torch.max(abs(sum(k.mH@k for k in ks)-torch.eye(2))).detach(),1e-9)
    channel=inst.sum(0)
    close('channel_trace_preservation',torch.max(abs(trace@channel-trace)).detach(),1e-9)
    choi=channel.reshape(2,2,2,2).permute(0,2,1,3).reshape(4,4)
    minimum=float(torch.linalg.eigvalsh(choi).min().detach());require('channel_choi_positive',minimum>=-1e-9,minimum=minimum,tolerance=1e-9)
    result['gamma_direct_circuit_max_difference']=float(np.max(abs(g.detach().numpy()-ng)))
    # Complex-to-real block equivalence uses a general complex map and vector.
    rng=np.random.default_rng(94002);vec=rng.normal(size=16)+1j*rng.normal(size=16);mat=ng[:,0,:]
    real=np.block([[mat.real,-mat.imag],[mat.imag,mat.real]])@np.r_[vec.real,vec.imag]
    close('exact_realification',np.max(abs(real-np.r_[(mat@vec).real,(mat@vec).imag])),1e-9)
    enumeration={}
    for L in [2,4,8]:
        prob=[]
        for bits in itertools.product([0,1],repeat=L):
            leaves=ni[list(bits)].reshape(1,L,16)
            for topology in ['q_tree','q_chain']:
                z=leaves.copy()
                if topology=='q_tree':
                    while z.shape[1]>1:z=independent.fusion(ng,z[:,::2],z[:,1::2])
                    r=z[:,0]
                else:
                    r=z[:,0]
                    for t in range(1,L):r=independent.fusion(ng,r,z[:,t])
                val=np.sum(nroot*r).real.item();require('enumerated_outcome_positive',np.isfinite(val) and val>=-1e-9,value=val,L=L,topology=topology,bits=bits);prob.append((topology,val))
        enumeration[str(L)]={arm:sum(p for a,p in prob if a==arm) for arm in ['q_tree','q_chain']}
        close('enumerated_total_mass',max(abs(x-1) for x in enumeration[str(L)].values()),1e-9,L=L)
    result['outcome_normalizations']=enumeration
    # Missing intermediate outcomes use sums, checked against explicit outcome enumeration.
    small_y=np.array([1,-1,1,-1]);small_a=np.array([1,-1,1,0]);conditional={}
    for arm in ['q_tree','q_chain']:
        total=positive=0.
        for b1,b2,b3 in itertools.product([0,1],repeat=3):
            bits=[1,b1,b2,b3];leaves=[]
            for t,bit in enumerate(bits):
                act=np.eye(2) if small_a[t]==0 else nu[(small_a[t]+1)//2]
                leaves.append(independent.sup(act)@ni[bit])
            z=np.array(leaves).reshape(1,4,16)
            if arm=='q_tree':r=independent.fusion(ng,independent.fusion(ng,z[:,0],z[:,1]),independent.fusion(ng,z[:,2],z[:,3]))
            else:
                r=z[:,0]
                for t in range(1,4):r=independent.fusion(ng,r,z[:,t])
            prob=float(np.sum(nroot*r).real);total+=prob;positive+=prob*b2
        recon=independent.selected_recontraction(q.state_dict(),arm,small_y,small_a,1,query=2,context=1)
        close('missing_outcomes_conditional',abs(recon-positive/total),1e-9,arm=arm);conditional[arm]=abs(recon-positive/total)
    result['missing_outcome_enumeration_difference']=conditional;diagnostics('checks_progress.json',result)
    other=data.generate(2,94003,2);sample={k:np.concatenate([v[:2],other[k]]) for k,v in cal.items()};tdata=model.tensor_data(sample)
    comparisons={};costs={}
    for arm in model.ARMS:
        m=model.create(arm,94001,torch.float64);p=m(**tdata,horizon=64);model.check_prob(p)
        ref=independent.predict(m.state_dict(),arm,sample)
        require('independent_prediction_finite',np.isfinite(ref).all(),arm=arm)
        diff=float(abs(p.detach().numpy()-ref).max());close('fp64_prediction_replay',diff,1e-9,arm=arm)
        loss=p.sum();loss.backward();require('all_parameter_gradients_finite',all(x.grad is not None and torch.isfinite(x.grad).all() for x in m.parameters()),arm=arm)
        # Prefix causality: changing later actions cannot affect earlier marginal predictions.
        changed={k:v.clone() for k,v in tdata.items()};changed['a'][:,80:]*=-1
        changed['a'][:,-1]=1
        pp=m(**changed,horizon=64).detach();close('full_query_future_action_causality',torch.max(abs(pp[:,:17]-p[:,:17].detach())),1e-9,arm=arm)
        dummy={k:v.clone() for k,v in tdata.items()};dummy['a'][:,-1]=1
        close('dummy_action_invariance',torch.max(abs(m(**dummy,horizon=64)-p.detach())).detach(),1e-9,arm=arm)
        future={k:v.clone() for k,v in tdata.items()};future['y'][:,64:]*=-1
        close('no_future_observation_leakage',torch.max(abs(m(**future,horizon=64)-p.detach())).detach(),1e-9,arm=arm)
        comparisons[arm]=dict(independent_max_difference=diff,parameters=sum(x.numel() for x in m.parameters()),initial_fixture=m(**model.tensor_data(data.fixture()),horizon=64).detach().numpy().tolist())
        if arm.startswith('q'):
            diffs=[abs(independent.selected_recontraction(m.state_dict(),arm,sample['y'][i],sample['a'][i],sample['dt'][i],t)-ref[i,t-64]) for i in [0,2] for t in [64,80,127]]
            close('whole_network_recontraction',max(diffs),1e-9,arm=arm);comparisons[arm]['whole_network_recontraction_max_difference']=max(diffs)
        single=model.create(arm,94001);single.load_state_dict(m.state_dict());pp32=single(**tdata,horizon=64).detach().numpy()
        require('fp32_fp64_prediction',np.all(np.isfinite(pp32)) and np.all(abs(pp32-ref)<=2e-4+2e-4*abs(ref)),arm=arm,max_error=float(abs(pp32-ref).max()),absolute_tolerance=2e-4,relative_tolerance=2e-4);comparisons[arm]['fp32_fp64_max_difference']=float(abs(pp32-ref).max())
        state={k:v.detach().clone() for k,v in m.state_dict().items()};save_torch(arm+'_initial.pt',state)
        start=time.monotonic();independent.predict(state,arm,cal,32);caltime=time.monotonic()-start
        start=time.monotonic();independent.predict(state,arm,cal,64);devtime=time.monotonic()-start
        costs[arm]=dict(cal512_seconds=caltime,dev512_seconds=devtime)
        deadline();progress(completed_arm_checks=arm,independent_replay_seconds=costs[arm]);diagnostics('checks_progress.json',dict(result,arms=comparisons,audit_replay_costs=costs))
    # Three independent finite differences across full-history conditioning.
    q.zero_grad();value=q(**tdata,horizon=32).sum();value.backward();gd={}
    for name,index in [('v',(0,)),('instrument',(1,)),('root',(1,0))]:
        param=getattr(q,name);analytic=float(param.grad[index]);original=float(param[index].detach());h=1e-5
        with torch.no_grad():param[index]=original+h
        plus=float(q(**tdata,horizon=32).sum().detach())
        with torch.no_grad():param[index]=original-h
        minus=float(q(**tdata,horizon=32).sum().detach())
        with torch.no_grad():param[index]=original
        diff=abs((plus-minus)/(2*h)-analytic);close('full_history_gradient_finite_difference',diff,1e-7,parameter=name);gd[name]=diff
    result.update(gradient_finite_difference=gd,arms=comparisons,audit_replay_costs=costs,admission=gate['passed'])
    write('checks_detail.json',result);return result
if __name__=='__main__':main(work)
