"""No-fit diagnosis of a preserved failed audit; no scientific acceptance flag."""
import json
import hashlib
import os
from pathlib import Path
import numpy as np
import torch
import process as p
from models import Compressor, recurrence, numpy_model
from fit import ARMS, SEEDS, unpack, decisions
from audit import independent_filter, independent_evaluation
from runtime import OUT, M, target, deadline, main, sha, storage


def rounded_forward(state, kind):
    w = {k: v.detach().cpu().numpy().astype(np.float64) for k,v in state.items()}
    b = w['basis']
    def forward(q):
        root = np.sqrt(q)
        base = ((root@b/256)/root.mean(-1,keepdims=True) if kind=='amplitude'
                else np.log(np.maximum(q,1e-12))@b/256)
        hidden = np.tanh((np.sqrt(256*q)-1)@w['hidden.weight'].T+w['hidden.bias'])
        u = (base+hidden@w['head.weight'].T+w['head.bias'])@b.T
        if kind=='amplitude':
            v=(1+u)**2
        else:
            v=np.exp(u-u.max(-1,keepdims=True))
        v/=v.sum(-1,keepdims=True)
        return (1-1e-8)*v+1e-8/256
    return forward


def difference(a,b):
    assert a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all()
    delta=np.abs(a-b);index=np.unravel_index(np.argmax(delta),delta.shape)
    return dict(maximum=float(delta[index]),mean=float(delta.mean()),index=list(map(int,index)),
                replay_value=float(a[index]),saved_value=float(b[index]))


def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def work():
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True)
    tm,tr=target();producer=Path(tm['output_directory'])
    failed={k:json.loads(Path(M['references']['failed_'+k]['path']).read_text()) for k in ('manifest','report','allocation','accounting')}
    assert failed['report']['status']=='failed' and failed['report']['job_id']=='24718159'
    assert failed['allocation']['status']=='passed' and failed['allocation']['job_id']=='24718159'
    assert failed['allocation']['manifest_sha256']==M['references']['failed_manifest']['sha256']
    ledger=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text())
    fj=next(j for j in ledger['jobs'] if j['job_id']=='24718159')
    assert fj['status']=='accounted' and fj['scheduler_state']=='FAILED' and fj['exit_code']=='1:0'
    assert fj['manifest_sha256']==M['references']['failed_manifest']['sha256']
    assert fj['request']==failed['manifest']['request'] and fj['accounting_receipt']==M['references']['failed_accounting']['path']
    rows=[s.split('|') for s in failed['accounting']['sacct_stdout'].splitlines() if s.split('|')[0]=='24718159']
    assert len(rows)==1 and rows[0][1:3]==['euhid','rrg-lajoiepy_cpu']
    row=rows[0];assert row[4]=='FAILED' and row[8]=='1:0' and int(row[5])==fj['elapsed_allocation_seconds'] and int(row[6])==1
    from approved_routing import validate_actual_route,validate_gpu_type
    validate_actual_route(row[2],fj['request']['partition'],row[3]);tres=dict(v.split('=',1) for v in row[7].split(','));validate_gpu_type(0,tres)
    assert tres['cpu']=='1' and tres['mem']=='4G' and tres['node']=='1'
    assert failed['manifest']['request']['gpus']==0
    for name,value in failed['manifest']['sha256'].items():assert sha(Path(fj['run_directory'])/name)==value

    cm=json.loads(Path(tm['target']['manifest']['path']).read_text())
    data_path=Path(cm['output_directory'])/'data.npz'
    assert data_path.resolve()==data_path and sha(data_path)==tr['data_sha256']
    z=np.load(data_path,allow_pickle=False);saved=np.load(producer/'predictions.npz',allow_pickle=False)
    data=unpack(z,'development');ref=z['development_reference'];ci=data['condition'];queries=z['eval_queries']
    t,e=z['transition'],z['emission'];rt,re=t.astype(np.float32).astype(np.float64),e.astype(np.float32).astype(np.float64)
    modes=('numpy64_exact','numpy64_basis','torch64_basis','numpy64_tables','torch64_tables','torch32')
    records=[];output={};values={mode:{a:[] for a in ARMS} for mode in modes};paired=[]
    truth=[]
    for i,c in enumerate(ci):
        truth.append(np.stack([ref[i,4:]@queries[c,k].T for k in range(6)],axis=1))
    truth=np.maximum(np.array(truth),1e-12);truth/=truth.sum(-1,keepdims=True)
    for arm in ARMS:
        kind='exponential' if arm=='E_P' else 'amplitude'
        for seed in SEEDS:
            for stage,ending in [('initial','initial'),('final','step1000')]:
                prefix=f'{arm}_{seed}_{stage}'
                state=torch.load(producer/f'{arm}_{seed}_{ending}.pt',map_location='cpu',weights_only=True)
                fresh=Compressor(kind,seed).state_dict()
                assert set(state)==set(fresh)
                assert all(state[k].shape==fresh[k].shape and state[k].dtype==torch.float32 and torch.isfinite(state[k]).all() for k in state)
                assert torch.equal(state['basis'],fresh['basis'])
                if stage=='initial':assert all(torch.equal(state[k],fresh[k]) for k in state)
                previous={}
                for mode in modes:
                    tt,ee=(rt,re) if mode.endswith('tables') else (t,e)
                    if mode.startswith('numpy'):
                        forward=numpy_model(state,kind) if mode=='numpy64_exact' else rounded_forward(state,kind)
                        owned=independent_filter(data,tt,ee,forward)
                        flat=ref.reshape(-1,256)
                        immediate=np.concatenate([forward(flat[i:i+256]) for i in range(0,len(flat),256)]).reshape(ref.shape)
                    else:
                        model=Compressor(kind,seed);model.load_state_dict(state,strict=True)
                        dtype=torch.float32 if mode=='torch32' else torch.float64
                        model=model.to(dtype=dtype)
                        owned=recurrence(model,data,tt,ee)
                        with torch.no_grad():
                            flat=ref.reshape(-1,256)
                            immediate=np.concatenate([model(torch.tensor(flat[i:i+256],dtype=dtype)).numpy() for i in range(0,len(flat),256)]).reshape(ref.shape)
                    result=independent_evaluation(ref,owned,immediate,ci,queries)
                    row=dict(model=prefix,route=mode,errors={},array_hashes={},probability_mass_error={},tolerance_pass={})
                    for key,a in result.items():
                        b=saved[prefix+'_'+key];row['errors'][key]=difference(a,b);row['array_hashes'][key]=digest(a)
                        threshold=1e-5 if 'kl' in key else 1e-4
                        row['tolerance_pass'][key]=row['errors'][key]['maximum']<=threshold
                        row['errors'][key].update(compared_elements=int(a.size),exceeding_elements=int(np.sum(abs(a-b)>threshold)),frozen_threshold=threshold)
                        if key in ('owned','immediate','forecasts'):
                            assert np.min(a)>=0
                            row['probability_mass_error'][key]=float(abs(a.sum(-1)-1).max())
                        if 'kl' in key:output[prefix+'_'+mode+'_'+key]=a
                    time_errors=np.max(abs(result['owned']-saved[prefix+'_owned']),axis=(0,2))
                    times=np.flatnonzero(time_errors>1e-4)
                    row['first_state_threshold_exceedance']=int(times[0]) if len(times) else None
                    row['state_max_error_by_time']=time_errors.tolist()
                    i,j,k=row['errors']['kl']['index'];actual=result['forecasts'][i,j,k];orig=saved[prefix+'_forecasts'][i,j,k];targetp=truth[i,j,k]
                    row['worst_kl_tail']=dict(trajectory=i,origin=j+4,query=k,condition=int(ci[i]),truth=targetp.tolist(),replay=actual.tolist(),saved=orig.tolist(),difference_contribution=(targetp*np.log(orig/actual)).tolist())
                    row['means']={k:float(result[k].mean()) for k in ('kl','immediate_kl')}
                    if stage=='final':values[mode][arm].append(result['kl'].mean((1,2)))
                    if mode.startswith('numpy64_') and mode!='numpy64_exact':
                        previous[mode]=result
                    elif mode in ('torch64_basis','torch64_tables'):
                        other=previous.pop(mode.replace('torch','numpy'))
                        row['matched_numpy64_differences']={k:difference(result[k],other[k]) for k in result}
                    row['compared_array_count']=len(row['tolerance_pass']);row['passing_array_count']=sum(row['tolerance_pass'].values())
                    row['compared_element_count']=sum(x['compared_elements'] for x in row['errors'].values());row['exceeding_element_count']=sum(x['exceeding_elements'] for x in row['errors'].values())
                    records.append(row)
                    with (OUT/'progress.jsonl').open('a') as f:
                        f.write(json.dumps(row,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())
                    print(prefix,mode,'KLmax',row['errors']['kl']['maximum'],flush=True)
                    deadline()
    decision_stability={}
    for mode in modes:
        v={a:np.array(values[mode][a]) for a in ARMS};v['amplitude6']=saved['scores_amplitude6']
        decision_stability[mode]=decisions(v,ci)
    storage(sum(a.nbytes for a in output.values())+1024**2)
    np.savez(OUT/'kl_diagnostics.npz',**output)
    assert sha(data_path)==tr['data_sha256']
    target()
    return dict(scope='diagnostic completed only; original failed audit/tolerances unchanged',
                records=records,decision_stability_descriptive_only=decision_stability,
                complete_model_count=18,complete_route_count=len(modes),
                fixed_thresholds=dict(state_forecast=1e-4,kl=1e-5),data_sha256=tr['data_sha256'],
                table_rounding_maxabs=dict(transition=float(abs(t-rt).max()),emission=float(abs(e-re).max())))

if __name__=='__main__':main(work)
