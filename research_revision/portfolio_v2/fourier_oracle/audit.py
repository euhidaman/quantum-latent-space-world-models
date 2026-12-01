"""Independent final-coefficient/readout/selection audit; no optimizer replay."""
import json
from pathlib import Path
import numpy as np
import torch
import core as c
from models import Compressor
from runtime import main,target,M,OUT


def replay(coeff,kind,k,data):
    x=(np.arange(256)+.5)*2*np.pi/256
    b=np.stack([f(j*x)*np.sqrt(2) for j in range(1,k+1) for f in [np.cos,np.sin]],axis=1)
    u=np.einsum('bi,ji->bj',coeff,b)
    density=(1+u)**2 if kind=='amplitude' else np.exp(u-u.max(1,keepdims=True))
    density=(1-1e-8)*density/density.sum(1,keepdims=True)+1e-8/256
    return from_density(density,data)


def from_density(density,data):
    results={'density':density};q=data['q']
    for key,name in [('train',''),('evaluation','eval_')]:
        pred=np.einsum('bi,bkoi->bko',density,data[key]);truth=np.einsum('bi,bkoi->bko',q,data[key])
        pred=np.maximum(pred,1e-12);pred/=pred.sum(-1,keepdims=True)
        truth=np.maximum(truth,1e-12);truth/=truth.sum(-1,keepdims=True)
        results[name+'forecast']=pred
        results[name+'kl']=np.mean(np.sum(truth*np.log(truth/pred),axis=2),axis=1)
    h=.5*np.sum((np.sqrt(q)-np.sqrt(density))**2,axis=1)
    results.update(hellinger2=h,objective=results['kl']+.01*h)
    return results


def compare(a,b):
    assert np.shape(a)==np.shape(b) and np.isfinite(a).all() and np.isfinite(b).all()
    np.testing.assert_allclose(a,b,atol=1e-10,rtol=1e-8)
    return float(np.max(np.abs(np.asarray(a)-b)))


def schema(z,tm,tr,count,steps):
    expected={'q':((64,256),np.float64),'condition':((64,),np.int64),'trajectory':((64,),np.int64),'origin':((64,),np.int64)}
    base={'density':(64,256),'forecast':(64,4,17),'eval_forecast':(64,6,17),'kl':(64,),'eval_kl':(64,),'objective':(64,),'hellinger2':(64,)}
    names={f'{a}_K{k}' for a in ['amplitude','exponential'] for k in [3,6]}
    assert set(tr['curves'])==set(tr['arm_elapsed_seconds'])==names
    assert tr['steps']==steps and tr['starts']==3 and tr['trajectory_count']==16 and tr['input_count']==64
    assert tr['coefficient_counts']==[6,12] and tr['optimization_dtype']=='float64'
    assert tr['data_sha256']==c.DATA_SHA and tr['f3_numerical_gate']=='failed and unchanged'
    assert set(tr['summary'])==names|{'decisions'}
    for a in ['amplitude','exponential']:
        expected[a+'_anchor_basis_maxdiff']=((3,),np.float64)
        expected[a+'_K3_embedded_K6']=((count,3,64,12),np.float64)
        for key,shape in base.items():expected[a+'_anchors_'+key]=((3,)+shape,np.float64)
        for k in [3,6]:
            name=f'{a}_K{k}';expected[name+'_coefficients']=((count,3,64,2*k),np.float64)
            for metric in ['kl','eval_kl','objective','hellinger2','gradient_norm']:expected[name+'_curve_'+metric]=((count,3,64),np.float64)
            for key,shape in base.items():
                expected[name+'_'+key]=((3,)+shape,np.float64);expected[name+'_projection_'+key]=(shape,np.float64)
    assert set(z.files)==set(expected)
    for key,(shape,dtype) in expected.items():
        a=z[key];assert a.shape==shape and a.dtype==dtype and np.isfinite(a).all(),key
        if key=='q' or key.endswith(('density','forecast')):
            assert a.min()>=0 and np.max(abs(a.sum(-1)-1))<=1e-12,key
    expected_files={f'{a}_K{k}_step{s}.npz' for a in ['amplitude','exponential'] for k in [3,6] for s in range(0,steps+1,100)}|{'outputs.npz'}
    assert {x.name for x in Path(tm['output_directory']).glob('*.npz')}==expected_files


def audit_package(tm,tr,steps=1000):
    assert steps in (100,1000)
    count=steps//100+1
    data,anchor=c.load();z=np.load(tm['output_directory']+'/outputs.npz',allow_pickle=False)
    schema(z,tm,tr,count,steps)
    assert np.array_equal(z['trajectory'],np.repeat(np.array([64*c+i for c in range(4) for i in range(4)]),4))
    assert np.array_equal(z['origin'],np.tile([4,12,20,24],16))
    assert np.array_equal(z['condition'],np.repeat(np.arange(4),16))
    for key in ['q','condition','trajectory','origin']:assert np.array_equal(z[key],data[key])
    assert len(np.unique(data['trajectory']))==16
    errors={};selected={};checkpoint_count=0
    for kind in ['amplitude','exponential']:
        for degree in [3,6]:
            name=f'{kind}_K{degree}';coeff=z[name+'_coefficients'];assert coeff.shape==(count,3,64,2*degree)
            theta=(np.arange(256)+.5)*2*np.pi/256
            basis=np.array([f(j*theta)*np.sqrt(2) for j in range(1,degree+1) for f in [np.cos,np.sin]]).T
            q=data['q'];base=((np.sqrt(q)@basis/256)/np.sqrt(q).mean(1,keepdims=True) if kind=='amplitude' else np.log(np.maximum(q,1e-12))@basis/256)
            noise=np.random.default_rng(55021).normal(0,.05,(64,12))[:,:2*degree]
            compare(coeff[0],np.stack([base,np.zeros_like(base),base+noise]))
            assert [v['step'] for v in tr['curves'][name]]==list(range(0,steps+1,100))
            ts=[v['elapsed_seconds'] for v in tr['curves'][name]];assert all(a<b for a,b in zip(ts,ts[1:]))
            for step in range(count):
                file=tm['output_directory']+f'/{name}_step{100*step}.npz'
                cp=np.load(file,allow_pickle=False);assert set(cp.files)=={'coefficients','kl','eval_kl','objective','hellinger2','gradient_norm'}
                assert cp['coefficients'].dtype==np.float64 and cp['coefficients'].shape==(3,64,2*degree)
                assert np.array_equal(cp['coefficients'],coeff[step]);checkpoint_count+=1
                for key in ['kl','eval_kl','objective','hellinger2','gradient_norm']:
                    assert cp[key].shape==(3,64) and cp[key].dtype==np.float64
                    assert np.array_equal(cp[key],z[name+'_curve_'+key][step]) and np.isfinite(cp[key]).all()
                assert np.min(cp['gradient_norm'])>=0
                for start in range(3):
                    v=replay(coeff[step,start],kind,degree,data)
                    for key in ['kl','objective','eval_kl','hellinger2']:compare(v[key],z[name+'_curve_'+key][step,start])
                    if step==count-1:
                        for key,value in v.items():errors[name+f'_{start}_'+key]=compare(value,z[name+'_'+key][start])
            # Verify projection separately.
            for key,v in replay(base,kind,degree,data).items():compare(v,z[name+'_projection_'+key])
            choices=np.argmin(z[name+'_objective'],axis=0)
            record=tr['summary'][name];assert choices.tolist()==record['selected_start']
            chosen={key:z[name+'_'+key][choices,np.arange(64)] for key in ['kl','objective','eval_kl','hellinger2']}
            selected[name]=chosen
            for key,v in chosen.items():
                compare(np.array(v.mean()),np.array(record['means'][key]))
                compare(v.reshape(16,4).mean(1),np.array(record['per_trajectory'][key]))
                compare(v.reshape(4,16).mean(1),np.array(record['per_condition'][key]))
                compare(z[name+'_'+key].mean(1),np.array(record['all_start_means'][key]))
        padded=z[kind+'_K3_embedded_K6'];assert np.array_equal(padded[...,:6],z[kind+'_K3_coefficients']) and np.all(padded[...,6:]==0)
        for step in range(count):
            for start in range(3):
                a=replay(padded[step,start],kind,6,data);b=replay(padded[step,start,:,:6],kind,3,data)
                for key in a:compare(a[key],b[key])
        for i,seed in enumerate([101,211,307]):
            arm='A_P' if kind=='amplitude' else 'E_P';state=torch.load(anchor/f'{arm}_{seed}_step1000.pt',map_location='cpu',weights_only=True)
            model=Compressor(kind,seed);model.load_state_dict(state);model=model.double()
            with torch.no_grad():
                inputs=torch.tensor(data['q'],dtype=torch.float64);rounded=model(inputs).numpy()
                model.basis.copy_(torch.tensor(c.p.basis(),dtype=torch.float64));density=model(inputs).numpy()
            compare(np.array(abs(density-rounded).max()),z[kind+'_anchor_basis_maxdiff'][i])
            for key,v in from_density(density,data).items():compare(v,z[kind+'_anchors_'+key][i])
        def decision(a,b):
            ak,bk=a['kl'].mean(),b['kl'].mean();threshold=max(.001,.2*bk);guard=a['objective'].mean()<=b['objective'].mean()
            return dict(candidate_kl=float(ak),comparator_kl=float(bk),decrease=float(bk-ak),threshold=float(threshold),composite_not_worse=bool(guard),material=bool(bk-ak>=threshold and guard))
        anchors={key:z[kind+'_anchors_'+key].mean(0) for key in ['kl','objective']}
        expected={'optimization_gap':decision(selected[kind+'_K3'],anchors),'capacity_opportunity':decision(selected[kind+'_K6'],selected[kind+'_K3'])}
        assert expected==tr['summary']['decisions'][kind]
    c.load()
    return dict(scope=f'Independent final outputs, all{4*count}coefficient checkpoints, curves, starts, anchors, zero-padding and selection; no optimizer replay',
                checkpoint_count=checkpoint_count,maximum_replay_error=max(errors.values()),errors=errors,
                summary=tr['summary'],data_sha256=c.DATA_SHA)

def work():
    tm,tr=target();result=audit_package(tm,tr,1000);target();return result

if __name__=='__main__':main(work)
