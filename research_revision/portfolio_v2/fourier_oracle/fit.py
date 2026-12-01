"""Fixed independent coefficient problems, all starts retained; no recurrent fit."""
import time
import numpy as np
import torch
import core as c
from models import numpy_model,Compressor
from runtime import M,OUT,main,target,storage


def assemble(data,producer,results,steps):
    arrays={k:v for k,v in data.items() if k not in ('train','evaluation')}
    curves={};times={}
    for kind in c.KINDS:
        for degree in c.DEGREES:
            name=f'{kind}_K{degree}';r=results[name]
            arrays[name+'_coefficients']=r['coefficients']
            for key,v in r['final'].items():arrays[name+'_'+key]=v
            for metric in ['kl','objective','eval_kl','hellinger2','gradient_norm']:
                arrays[name+'_curve_'+metric]=np.array([x[metric] for x in r['history']])
            curves[name]=[{k:v for k,v in x.items() if not isinstance(v,np.ndarray)} for x in r['history']]
            times[name]=r['elapsed_seconds']
            # Projection has no offline optimization; same input and query information.
            p=c.np_metrics(c.starts(data['q'],kind,degree)[0],kind,degree,data['q'],data['train'],data['evaluation'])
            for key,v in p.items():arrays[name+'_projection_'+key]=v
        for key in ['density','forecast','eval_forecast','kl','objective','eval_kl','hellinger2']:
            arrays[kind+'_anchors_'+key]=[]
        basis_difference=[]
        for seed in c.SEEDS:
            arm='A_P' if kind=='amplitude' else 'E_P'
            state=torch.load(producer/f'{arm}_{seed}_step1000.pt',map_location='cpu',weights_only=True)
            density=numpy_model(state,kind)(data['q'])
            a=c.np_density_metrics(density,data['q'],data['train'],data['evaluation'])
            for key,v in a.items():arrays[kind+'_anchors_'+key].append(v)
            m=Compressor(kind,seed);m.load_state_dict(state);m=m.double()
            with torch.no_grad():rounded=m(torch.tensor(data['q'],dtype=torch.float64)).numpy()
            basis_difference.append(float(abs(density-rounded).max()))
        arrays[kind+'_anchor_basis_maxdiff']=np.array(basis_difference)
        for key in ['density','forecast','eval_forecast','kl','objective','eval_kl','hellinger2']:
            arrays[kind+'_anchors_'+key]=np.array(arrays[kind+'_anchors_'+key])
        # Feasible K6 embedding of every K3 saved coefficient, not another optimized start.
        k3=arrays[kind+'_K3_coefficients']
        padded=np.pad(k3,((0,0),(0,0),(0,0),(0,6)))
        arrays[kind+'_K3_embedded_K6']=padded
        for i in range(steps//100+1):
            for start in range(3):
                a=c.np_metrics(k3[i,start],kind,3,data['q'],data['train'],data['evaluation'])
                b=c.np_metrics(padded[i,start],kind,6,data['q'],data['train'],data['evaluation'])
                for key in a:np.testing.assert_allclose(a[key],b[key],atol=c.ATOL,rtol=c.RTOL)
    storage(sum(v.nbytes for v in arrays.values())+1024**2)
    c.save_npz(OUT/'outputs.npz',**arrays)
    result=c.summary(arrays)
    c.load()
    return dict(scope='TRAIN-only direct coefficient optimization; no deployed recurrence or global optimum',
                summary=result,curves=curves,arm_elapsed_seconds=times,data_sha256=c.DATA_SHA,
                trajectory_count=16,input_count=64,coefficient_counts=[6,12],steps=steps,starts=3,
                optimization_dtype='float64',f3_numerical_gate='failed and unchanged')

def work():
    _,pr=target();assert pr['admission'] and pr['audit_admission']
    data,producer=c.load()
    results={f'{kind}_K{k}':c.optimize(data,kind,k,1000,save=True) for kind in c.KINDS for k in c.DEGREES}
    result=assemble(data,producer,results,1000)
    target()
    return result

if __name__=='__main__':main(work)
