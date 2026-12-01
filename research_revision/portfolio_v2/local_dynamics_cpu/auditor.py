"""Independent saved-output audit; NumPy replay and separate metric reduction."""
import json,time
from pathlib import Path
import numpy as np
import torch
from independent import predict,reference
from data import dataset
from evidence import validate,finite
SEEDS=(81901,81902,81903);ARMS=('Q-edge','Q-local','O-full','GRU')

def measure(pred,truth):
    assert pred.shape==truth.shape and np.isfinite(pred).all() and np.isfinite(truth).all();sq=np.square(pred-truth)
    return dict(primary=float(np.sum(sq[:,1:])/sq[:,1:].size),h0=float(np.sum(sq[:,0])/sq[:,0].size),per_trajectory=[float(v.mean()) for v in sq[:,1:]],per_horizon=np.mean(sq,axis=(0,2)).tolist(),per_component=np.mean(sq,axis=(0,1)).tolist())
def checkpoint_load(path):
    c=torch.load(path,map_location='cpu',weights_only=False)
    assert set(c)=={'arm','step','state','optimizer','numpy_rng','torch_rng','cuda_rng'}
    def finite(obj):
        if isinstance(obj,torch.Tensor):assert torch.isfinite(obj).all()
        elif isinstance(obj,dict):
            for v in obj.values():finite(v)
        elif isinstance(obj,(tuple,list)):
            for v in obj:finite(v)
    finite(c);return c

def audit(directory,diagnostic,deadline):
    begin=time.monotonic();directory=Path(directory);index=json.loads((directory/'run_index.json').read_text());curves=json.loads((directory/'curves.json').read_text());saved=json.loads((directory/'records.json').read_text());selection=json.loads((directory/'selection.json').read_text());summary=json.loads((directory/'summary.json').read_text());cheap_saved=json.loads((directory/'cheap_controls.json').read_text())
    finite([index,curves,saved,selection,summary,cheap_saved]);assert isinstance(index,list) and all(isinstance(v,dict) for v in index)
    expected={f'{a}_pilot_{lr}':dict(arm=a,seed=81101,lr=lr,steps=1024,final=False) for a in ARMS for lr in (.001,.003)}
    expected.update({f'{a}_{seed}':dict(arm=a,seed=seed,lr=selection['selected'][a],steps=4096,final=True) for a in ARMS for seed in SEEDS})
    assert len(index)==20 and {v['tag'] for v in index}==set(expected) and set(curves)==set(expected) and set(saved)=={f'{a}_{s}' for a in ARMS for s in SEEDS}
    assert set(selection)=={'pilots','selected','rule'} and set(selection['selected'])==set(ARMS) and set(selection['pilots'])==set(ARMS)
    for row in index:
        assert set(row)=={'tag','arm','seed','lr','steps','elapsed_seconds','parameters','final'}
        for k,v in expected[row['tag']].items():assert type(row[k]) is type(v) and row[k]==v
    assert set(summary)=={'ratios','selected_classical','selected_cheap','mechanism_gate','practical_gate','primary_by_arm','h0_pass','contrasts'}
    assert type(summary['mechanism_gate']) is bool and type(summary['practical_gate']) is bool and all(type(v) is bool for v in summary['h0_pass'].values())
    assert set(summary['h0_pass'])==set(saved) and set(summary['primary_by_arm'])==set(ARMS)
    assert set(cheap_saved)=={'cal','dev'} and all(set(v)=={'ridge','persistence','velocity'} for v in cheap_saved.values())
    splits,mean,scale=dataset();data=np.load(directory/'data.npz');assert set(data.files)=={'mean','scale','ridge','ridge_singular','zero_native',*[k+'_'+v for k in ('train','cal','dev') for v in ('states','actions')]};assert all(np.isfinite(data[k]).all() for k in data.files) and np.all(data['scale']>1e-8);assert np.array_equal(data['mean'],mean) and np.array_equal(data['scale'],scale)
    for key,(x,a) in splits.items():
        assert data[key+'_states'].shape==x.shape and data[key+'_actions'].shape==a.shape and data[key+'_states'].dtype==np.float64 and data[key+'_actions'].dtype==np.float64
        assert np.array_equal(data[key+'_states'],x) and np.array_equal(data[key+'_actions'],a)
    for key,shape in [('mean',(8,)),('scale',(8,)),('ridge',(13,8)),('ridge_singular',(13,)),('zero_native',(128,65,8))]:assert data[key].shape==shape and data[key].dtype==np.float64
    z=(splits['train'][0]-mean)/scale;xx=np.c_[z[:,:-1].reshape(-1,8),splits['train'][1].reshape(-1,4),np.ones(512*64)];yy=z[:,1:].reshape(-1,8);gram=xx.T@xx/len(xx)+np.diag([1e-4]*12+[0]);b=np.linalg.pinv(gram,rcond=1e-12)@(xx.T@yy/len(xx));assert data['ridge'].shape==(13,8) and data['ridge_singular'].shape==(13,) and np.max(abs(data['ridge']-b))<1e-10;assert np.max(abs(data['ridge_singular']-np.linalg.svd(gram,compute_uv=False)))<1e-10
    # Independent DOP853 zero-action continuations, not producer integrator reuse.
    zero=np.stack([reference(x,np.zeros((32,4))) for x in splits['dev'][0][:,0]]);ztarget=(zero-mean)/scale
    assert np.max(abs(data['zero_native'][:,:33]-zero))<5e-6
    maxima={};failures=[];records={};cal_scores={};checks=0
    def compare(name,got,want,atol=1e-4,rtol=1e-4):
        nonlocal checks
        g=np.asarray(got);w=np.asarray(want);assert g.shape==w.shape and np.isfinite(g).all() and np.isfinite(w).all();diff=abs(g-w);bad=diff>atol+rtol*abs(w);checks+=g.size
        maxima[name]=float(np.max(diff,initial=0))
        if np.any(bad):failures.append(dict(name=name,count=int(bad.sum()),first=np.argwhere(bad)[:8].tolist(),max=maxima[name]))
        diagnostic(dict(checks=checks,last=dict(name=name,shape=list(g.shape),atol=atol,rtol=rtol),maxima=maxima,failures=failures))
    def metrics_check(prefix,g,w):
        assert set(g)==set(w)
        for key in g:compare(prefix+'/'+key,g[key],w[key],3e-5,1e-4)
    for item in index:
        deadline();tag=item['tag'];arm=item['arm'];steps=item['steps'];seed=item['seed'];assert arm in ARMS and steps==(4096 if item['final'] else 1024)
        expected=list(range(0,steps+1,256));assert [r['step'] for r in curves[tag]]==expected and all(set(r)=={'step','calibration'} and type(r['step']) is int and type(r['calibration']) is float and r['calibration']>=0 for r in curves[tag])
        for step in expected:
            c=checkpoint_load(directory/f'{tag}_step{step}.pt');assert c['arm']==arm and c['step']==step
            validate(c,arm,seed,item['lr'],step)
            diagnostic(dict(stage='checkpoint',run=tag,step=step,maxima=maxima,failures=failures))
        train_curve=json.loads((directory/f'{tag}_training.json').read_text());finite(train_curve);assert len(train_curve)==steps
        assert all(set(row)=={'update','loss','gradient_norm'} and type(row['update']) is int and type(row['loss']) is float and type(row['gradient_norm']) is float and row['update']==i+1 and row['loss']>=0 and row['gradient_norm']>=0 for i,row in enumerate(train_curve))
        state={k:v.numpy() for k,v in c['state'].items()};p=np.load(directory/f'{tag}_predictions.npz');assert set(p.files)==({'cal','dev','zero'} if item['final'] else {'cal'})
        for key in p.files:assert p[key].dtype==np.float32 and p[key].shape==((64,17,8) if key=='cal' else (128,33,8)) and np.isfinite(p[key]).all()
        x,a=splits['cal'];cp=predict(state,arm,(x[:,0]-mean)/scale,a[:,:16]);compare(tag+'/cal',p['cal'],cp);ce=measure(cp,(x[:,:17]-mean)/scale);cal_scores[tag]=curves[tag][-1]['calibration'];compare(tag+'/curve_final',curves[tag][-1]['calibration'],ce['primary'],3e-5,1e-4)
        if item['final']:
            x,a=splits['dev'];dp=predict(state,arm,(x[:,0]-mean)/scale,a[:,:32]);zp=predict(state,arm,(x[:,0]-mean)/scale,np.zeros_like(a[:,:32]));compare(tag+'/dev',p['dev'],dp);compare(tag+'/zero',p['zero'],zp)
            native_sq=((dp-(x[:,:33]-mean)/scale)*scale)**2
            native=dict(q_mse=float(native_sq[:,1:,:4].mean()),p_mse=float(native_sq[:,1:,4:].mean()),q_per_horizon=native_sq[:,:,:4].mean((0,2)).tolist(),p_per_horizon=native_sq[:,:,4:].mean((0,2)).tolist())
            row=dict(native=native,cal=ce,dev=measure(dp,(x[:,:33]-mean)/scale),zero=measure(zp,ztarget),intervention_displacement_mse=float(np.mean(((dp-zp)-((x[:,:33]-mean)/scale-ztarget))**2)),optimization_still_improving=curves[tag][-1]['calibration']<.9*curves[tag][12]['calibration']);records[tag]=row
            assert set(saved[tag])==set(row)
            for name in ('cal','dev','zero','native'):metrics_check(tag+'/'+name,saved[tag][name],row[name])
            compare(tag+'/intervention',saved[tag]['intervention_displacement_mse'],row['intervention_displacement_mse'],3e-5,1e-4);assert saved[tag]['optimization_still_improving']==row['optimization_still_improving']
    assert len(list(directory.glob('*.pt')))==244
    for seed in [81101,*SEEDS]:
        suffix=f'pilot_0.001' if seed==81101 else str(seed)
        states=[checkpoint_load(directory/f'{arm}_{suffix}_step0.pt')['state'] for arm in ARMS]
        for key in states[0]:
            if key.startswith(('encoder.','decoder.')):assert all(torch.equal(states[0][key],other[key]) for other in states[1:])
        assert torch.equal(states[0]['coeff'][:12],states[1]['coeff'])
    for arm in ARMS:
        compare(arm+'/pilot_values',selection['pilots'][arm],[[cal_scores[f'{arm}_pilot_{lr}'],lr] for lr in (.001,.003)],3e-5,1e-4)
        chosen=min((.001,.003),key=lambda lr:(cal_scores[f'{arm}_pilot_{lr}'],lr));assert selection['selected'][arm]==chosen
    cheap_metrics={}
    for split,h in [('cal',16),('dev',32)]:
        x,a=splits[split];initial=(x[:,0]-mean)/scale;current=initial.copy();ls=[current.copy()];vs=[]
        for t in range(h+1):
            v=x[:,0].copy();v[:,:4]=x[:,0,:4]+(.1*t)*x[:,0,4:];vs.append((v-mean)/scale)
            if t<h:current=np.c_[current,a[:,t],np.ones(len(current))]@b;ls.append(current.copy())
        preds={'ridge':np.stack(ls,1),'persistence':np.tile(initial[:,None],(1,h+1,1)),'velocity':np.stack(vs,1)};cheap_metrics[split]={k:measure(v,(x[:,:h+1]-mean)/scale) for k,v in preds.items()}
        for k in preds:metrics_check(split+'/'+k,cheap_saved[split][k],cheap_metrics[split][k])
    records_reference=records;records=saved
    selected=min(('O-full','GRU'),key=lambda arm:np.mean([records[f'{arm}_{s}']['cal']['primary'] for s in SEEDS]));cheap_name=min(('ridge','persistence','velocity'),key=lambda k:cheap_saved['cal'][k]['primary']);assert summary['selected_classical']==selected and summary['selected_cheap']==cheap_name
    primary={arm:np.array([records[f'{arm}_{s}']['dev']['primary'] for s in SEEDS]) for arm in ARMS};edge=primary['Q-edge'];classic=primary[selected];persist=cheap_saved['dev']['persistence']['primary']
    gate=bool(np.all(edge<=.9*primary['Q-local']) and edge.mean()<=1.1*classic.mean() and np.all(edge<=.75*persist) and np.all(classic<=.75*persist));practical=bool(np.all(edge<=.9*cheap_saved['dev'][cheap_name]['primary']) and edge.mean()<=1.1*classic.mean());assert summary['mechanism_gate']==gate and summary['practical_gate']==practical
    for arm in ARMS:compare('primary/'+arm,summary['primary_by_arm'][arm],primary[arm],3e-5,1e-4)
    for k,v in records.items():assert summary['h0_pass'][k]==(v['dev']['h0']<=.02)
    rng=np.random.default_rng(82901);idx=rng.integers(0,128,(10000,128))
    assert set(summary['contrasts'])=={'Q-local',selected} and set(summary['ratios'])=={'Q-local',selected}
    for other in ('Q-local',selected):
        ratio=[None if den<=1e-12 else float(num/den) for num,den in zip(edge,primary[other])];assert summary['ratios'][other]==ratio
        delta=np.mean([np.array(records[f'Q-edge_{s}']['dev']['per_trajectory'])-np.array(records[f'{other}_{s}']['dev']['per_trajectory']) for s in SEEDS],axis=0)
        assert set(summary['contrasts'][other])=={'mean','trajectory_bootstrap_95','seed_differences'}
        compare('contrastmean/'+other,summary['contrasts'][other]['mean'],delta.mean(),3e-5,1e-4)
        compare('contrastseeds/'+other,summary['contrasts'][other]['seed_differences'],edge-primary[other],3e-5,1e-4)
        compare('bootstrap/'+other,summary['contrasts'][other]['trajectory_bootstrap_95'],np.quantile(delta[idx].mean(1),[.025,.975]),3e-5,1e-4)
    result=dict(checks=checks,maxima=maxima,failures=failures,mechanism_gate=gate,practical_gate=practical,elapsed_seconds=time.monotonic()-begin)
    diagnostic(result);assert not failures,'frozen prediction/metric parity failed';return result
