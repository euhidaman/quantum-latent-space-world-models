"""Separate numerical replay and independent reductions of the completed D2 recipe."""
import json,time
from pathlib import Path
import numpy as np
import torch
import independent,checkpoint_validation,audit_schema
from check_evidence import require,close
from runtime import main,target,M,OUT,write,progress,deadline,sha,verified_target

ARMS=['q_tree','q_chain','c_multiscale','c_gru'];SEEDS=[92901,92902,92903]
def compare(label,a,b,atol=3e-5,rtol=1e-4):
    a,b=np.asarray(a),np.asarray(b)
    require(label+'_shape_dtype',a.shape==b.shape and np.issubdtype(a.dtype,np.number) and np.issubdtype(b.dtype,np.number),producer_shape=list(a.shape),reference_shape=list(b.shape),producer_dtype=str(a.dtype),reference_dtype=str(b.dtype))
    require(label+'_finite',np.isfinite(a).all() and np.isfinite(b).all())
    error=float(abs(a-b).max())
    require(label,a.shape==b.shape and np.isfinite(a).all() and np.isfinite(b).all() and np.all(abs(a-b)<=atol+rtol*abs(b)),max_error=error,atol=atol,rtol=rtol,shape=list(a.shape))
    return error
def reductions(p,r,y):
    y=(y.astype(float)+1)/2;r=np.clip(r,1e-12,1-1e-12)
    z={'kl':r*np.log(r/p)+(1-r)*np.log((1-r)/(1-p)),'bce':-y*np.log(p)-(1-y)*np.log1p(-p),'brier':np.square(p-y),'probability_mse':np.square(p-r)}
    return {k:dict(mean=float(v.mean()),per_horizon=v.mean(0).tolist(),per_trajectory=v.mean(1).tolist()) for k,v in z.items()}
def check_reduction(label,a,b):
    for metric in a:
        for axis in a[metric]:compare(label+'_'+metric+'_'+axis,a[metric][axis],b[metric][axis])
def work():
    torch.set_num_threads(1);pm,report=target();source=Path(pm['output_directory'])
    profile_manifest,profile_report=verified_target(pm['target'],'profile');checks_manifest,checks_report=verified_target(profile_manifest['target'],'checks')
    data_manifest=json.loads((source/'data_manifest.json').read_text());data_source=Path(data_manifest['source']);arrays={}
    require('original_data_path',str(data_source)==checks_manifest['output_directory'])
    bound={Path(v['path']).name:v['sha256'] for v in checks_report['created_files']}
    for name,h in data_manifest['sha256'].items():
        path=data_source/(name+'.npz');require('dataset_hash',sha(path)==h==bound[name+'.npz'],split=name);arrays[name]=dict(np.load(path));audit_schema.dataset(arrays[name],name)
    required={(a,s) for a in ARMS for s in SEEDS};fits=report['fits'];require('fit_count_and_updates',len(fits)==20 and report['updates']==104000 and report['checkpoints']==228)
    require('final_seed_coverage',{(r['arm'],r['seed']) for r in fits if r['tag']=='final'}==required)
    expected_ids={f'{a}_final_{seed}' for a in ARMS for seed in SEEDS}|{f'{a}_pilot{i}_92101' for a in ARMS for i in [0,1]}
    require('canonical_fit_ids',{r['fit_id'] for r in fits}==expected_ids)
    for r in fits:
        audit_schema.fit_record(r)
        require('fit_record_binding',json.loads((source/(r['fit_id']+'_record.json')).read_text())==r,fit=r['fit_id'])
        require('fit_seed_step_contract',(r['seed'] in SEEDS and r['updates']==8000 and r['tag']=='final') or (r['seed']==92101 and r['updates']==1000 and r['tag'] in ['pilot0','pilot1'] and r['lr']==[.001,.003][int(r['tag'][-1])]),fit=r['fit_id'])
    expected_ck={f"{r['fit_id']}_step{step}.pt" for r in fits for step in range(0,r['updates']+1,500)}
    expected_curves={name.replace('.pt','_cal.npz') for name in expected_ck}
    require('exact_checkpoint_files',{p.name for p in source.glob('*_step*.pt')}==expected_ck)
    require('exact_curve_prediction_files',{p.name for p in source.glob('*_step*_cal.npz')}==expected_curves)
    seeded={}
    for family in ['q_tree','c_multiscale']:
        for seed in [92101,*SEEDS]:
            expected_state,expected_rng=audit_schema.initial(family,seed);archive=torch.load(source/f'initial_{family}_{seed}.pt',map_location='cpu',weights_only=False)
            require('seeded_initial_archive',set(archive)==set(expected_state) and all(torch.equal(archive[k],v) for k,v in expected_state.items()),family=family,seed=seed)
            seeded[(family,seed)]=(expected_state,expected_rng)
    require('exact_initial_archives',{p.name for p in source.glob('initial_*.pt')}=={f'initial_{f}_{s}.pt' for f,s in seeded})
    state_checks=0;curve_checks=0;cal_scores={a:[] for a in ARMS};cal_by_fit={};replay={};max_prediction_difference=0.
    for rec in fits:
        fitid=rec['fit_id'];steps=1000 if rec['tag'].startswith('pilot') else 8000;expected=list(range(0,steps+1,500))
        require('curve_checkpoints',len(rec['curve'])==len(expected) and [x['step'] for x in rec['curve']]==expected,fit=fitid)
        log=[json.loads(line) for line in (source/(fitid+'_updates.jsonl')).read_text().splitlines()]
        audit_schema.log(log,steps)
        require('all_updates_finite',len(log)==steps and [x['step'] for x in log]==list(range(1,steps+1)) and all(np.isfinite(x['loss']) and np.isfinite(x['gradient_norm_before_clip']) for x in log),fit=fitid)
        initial_ck=None;reduced_curve=[]
        for step in expected:
            ck=torch.load(source/f'{fitid}_step{step}.pt',map_location='cpu',weights_only=False)
            try:checkpoint_validation.validate(ck,rec['arm'],rec['seed'],rec['lr'],step,initial_ck)
            except Exception as error:require('canonical_checkpoint',False,fit=fitid,step=step,error=repr(error))
            require('canonical_checkpoint',True,fit=fitid,step=step)
            if step==0:
                initial_ck=ck;family='q_tree' if rec['arm'].startswith('q') else 'c_multiscale'
                initial_archive=torch.load(source/f'initial_{family}_{rec["seed"]}.pt',map_location='cpu',weights_only=False)
                require('paired_initial_tensor_archive',all(torch.equal(v,initial_archive[k]) for k,v in ck['state'].items()),fit=fitid)
                expected_state,expected_rng=seeded[(family,rec['seed'])]
                require('seeded_step0',all(torch.equal(v,expected_state[k]) for k,v in ck['state'].items()) and torch.equal(ck['torch_rng'],expected_rng),fit=fitid)
            curve_file=np.load(source/f'{fitid}_step{step}_cal.npz');require('curve_keys',set(curve_file.files)=={'pred'});saved_curve=curve_file['pred'];audit_schema.probability(saved_curve,(512,32))
            require('intermediate_cal_schema',saved_curve.shape==(512,32) and np.isfinite(saved_curve).all() and saved_curve.min()>=.0005-2e-4 and saved_curve.max()<=.9995+2e-4,fit=fitid,step=step)
            yy=(arrays['cal']['y'][:,64:96].astype(float)+1)/2
            reduced=float((-yy*np.log(saved_curve)-(1-yy)*np.log1p(-saved_curve)).mean());reduced_curve.append(reduced)
            compare('all_cal_curve_reduction',rec['curve'][step//500]['cal_bce'],reduced)
            state_checks+=1
        if steps==8000:require('ongoing_optimization_flag',rec['ongoing_optimization_flag']==bool(reduced_curve[-1]<.9*reduced_curve[12]),fit=fitid)
        pred=independent.predict(ck['state'],rec['arm'],arrays['cal'],32);calfile=np.load(source/rec['cal_predictions']);require('cal_file_keys',set(calfile.files)=={'pred','fixture_initial','fixture_final'});saved=calfile['pred'];audit_schema.probability(saved,(512,32))
        max_prediction_difference=max(max_prediction_difference,compare('cal_prediction_replay',saved,pred,2e-4,2e-4))
        y=(arrays['cal']['y'][:,64:96]+1)/2;bce=float((-y*np.log(pred)-(1-y)*np.log1p(-pred)).mean());compare('final_cal_bce',rec['final_cal_bce'],bce);cal_by_fit[fitid]=bce
        if rec['tag']=='final':cal_scores[rec['arm']].append(bce)
        probe_y=np.ones((2,128),np.int8);probe_y[1,:63]=-1;probe_a=np.tile(np.where(np.arange(128)%2==0,1,-1).astype(np.int8),(2,1));probe_a[:,-1]=0
        probe=dict(y=probe_y,a=probe_a,dt=np.ones(2,np.int8));saved_probe=np.load(source/rec['cal_predictions'])
        for label,checkpoint in [('initial',initial_ck),('final',ck)]:
            audit_schema.probability(saved_probe['fixture_'+label],(2,64));compare('fixture_'+label,saved_probe['fixture_'+label],independent.predict(checkpoint['state'],rec['arm'],probe,64),2e-4,2e-4)
        replay[fitid]=ck;curve_checks+=len(rec['curve']);deadline();progress(audited_cal_fit=fitid)
    require('all_checkpoint_counts',state_checks==228 and curve_checks==228)
    chosen_lrs={}
    for arm in ARMS:
        pilots=[r for r in fits if r['arm']==arm and r['tag'].startswith('pilot')]
        require('pilot_lr_coverage',sorted(r['lr'] for r in pilots)==[.001,.003],arm=arm)
        chosen_lrs[arm]=min(pilots,key=lambda r:(cal_by_fit[r['fit_id']],r['lr']))['lr']
        require('selected_lr_reproduction',chosen_lrs[arm]==report['learning_rates'][arm] and all(r['lr']==chosen_lrs[arm] for r in fits if r['arm']==arm and r['tag']=='final'),arm=arm)
    selected=min(['c_multiscale','c_gru'],key=lambda a:(np.mean(cal_scores[a]),a));require('classical_selection',selected==report['decision']['selected_classical'],selected=selected)
    oracle={name:independent.reference(arrays[name]) for name in ['dev_id','dev_gap']}
    for name,p in oracle.items():
        blob=np.load(source/(name+'_reference.npz'));require('reference_keys',set(blob.files)=={'prob'});audit_schema.probability(blob['prob'],(512,64),np.float64);compare('oracle_'+name,blob['prob'],p,1e-10,1e-10)
    prim={a:[] for a in ARMS};sec={a:{'long':[],'gap':[]} for a in ARMS};trajectory={}
    for rec in fits:
        if rec['tag']!='final':continue
        arm,seed,fitid=rec['arm'],rec['seed'],rec['fit_id'];state=replay[fitid]['state']
        for name in ['dev_id','dev_gap']:
            p=independent.predict(state,arm,arrays[name],64);blob=np.load(source/(fitid+'_'+name+'.npz'));require('dev_prediction_keys',set(blob.files)=={'pred'});saved=blob['pred'];audit_schema.probability(saved,(512,64));max_prediction_difference=max(max_prediction_difference,compare('dev_prediction_replay',saved,p,2e-4,2e-4))
            result={key:reductions(p[:,sl],oracle[name][:,sl],arrays[name]['y'][:,64:][:,sl]) for key,sl in [('full',slice(None)),('primary',slice(0,32)),('long',slice(32,None))]}
            for key,v in result.items():check_reduction(fitid+name+key,report['per_fit_results'][fitid][name][key],v)
            if name=='dev_id':prim[arm].append(result['primary']['kl']['mean']);sec[arm]['long'].append(result['long']['kl']['mean']);trajectory[(arm,seed)]=np.asarray(result['primary']['kl']['per_trajectory'])
            else:sec[arm]['gap'].append(result['primary']['kl']['mean'])
        deadline();progress(audited_dev_fit=fitid)
    # Independent transition counts and simple reference replay.
    counts=np.ones((2,2,2));tr=arrays['train']
    for action in [-1,1]:
        for before in [-1,1]:
            for after in [-1,1]:counts[(action+1)//2,(before+1)//2,(after+1)//2]+=np.sum((tr['a'][:,:127]==action)&(tr['y'][:,:127]==before)&(tr['y'][:,1:]==after))
    T=counts/counts.sum(-1,keepdims=True);compare('train_markov_counts',np.load(source/'markov_transition.npz')['transition'],T,1e-12,1e-12)
    simple_primary=None
    for name in ['dev_id','dev_gap']:
        d=arrays[name];state=np.column_stack([d['y'][:,63]==-1,d['y'][:,63]==1]).astype(float);pred=[]
        for t in range(63,127):
            for step in range(int(d['dt'][0])):
                nxt=np.empty_like(state)
                for ai in [0,1]:
                    ix=d['a'][:,t]==2*ai-1;nxt[ix]=state[ix]@T[ai]
                state=nxt
            pred.append(state[:,1].copy())
        markov=np.stack(pred,1);saved=np.load(source/(name+'_simple.npz'));require('simple_prediction_keys',set(saved.files)=={'markov','persistence'});audit_schema.probability(saved['markov'],(512,64),np.float64);audit_schema.probability(saved['persistence'],(512,64),np.float64);compare('simple_prediction',saved['markov'],markov,1e-12,1e-12)
        persistence=np.tile(np.where(d['y'][:,63]>0,.999,.001)[:,None],(1,64));compare('persistence',saved['persistence'],persistence,1e-12,1e-12)
        reduced=reductions(markov[:,:32],oracle[name][:,:32],d['y'][:,64:96]);check_reduction('simple_'+name,report['simple'][name]['markov'],reduced)
        check_reduction('persistence_'+name,report['simple'][name]['persistence'],reductions(persistence[:,:32],oracle[name][:,:32],d['y'][:,64:96]))
        if name=='dev_id':simple_primary=reduced['kl']['mean']
    for arm in ARMS:
        compare('reported_primary_'+arm,report['primary_kl'][arm],prim[arm]);compare('reported_cal_scores_'+arm,report['cal_scores'][arm],cal_scores[arm])
        for condition in ['long','gap']:compare('reported_secondary_'+arm+condition,report['secondary_kl'][arm][condition],sec[arm][condition])
    lock=json.loads((source/'selection_lock.json').read_text())
    require('selection_record',lock['lr']==report['learning_rates'] and lock['cal_scores']==report['cal_scores'] and lock['selected_classical']==report['decision']['selected_classical'] and lock['completed_fits']==20 and lock['no_development_predictions_examined'] is True)
    criteria={'tree_vs_chain_all_seeds':bool(np.all(np.asarray(prim['q_tree'])<=.9*np.asarray(prim['q_chain']))),'tree_vs_classical':bool(np.mean(prim['q_tree'])<=.9*np.mean(prim[selected])),'tree_vs_current_only':bool(np.mean(prim['q_tree'])<=.8*simple_primary)}
    for name in ['long','gap']:criteria[name]=bool(np.mean(sec['q_tree'][name])<=1.1*np.mean(sec[selected][name]))
    costs=report['cost']
    for arm in ARMS:
        expected_time=sum(r['training_seconds'] for r in fits if r['arm']==arm)
        close('training_time_sum_'+arm,abs(costs[arm]['training_seconds']-expected_time),1e-8)
        for key,value in profile_report['arm_profiles'][arm].items():require('cost_receipt_binding',costs[arm][key]==value,arm=arm,field=key)
    for label in ['training_seconds','latency_seconds','peak_rss_kib','peak_cuda_allocated_bytes']:criteria['cost_'+label]=bool(costs['q_tree'][label]<=2*costs[selected][label])
    require('cost_training_bound',sum(r['training_seconds'] for r in fits)<=report['elapsed_seconds'] and all(np.isfinite(r['training_seconds']) and r['training_seconds']>=0 for r in fits))
    straddling=[k for k,v in criteria.items() if v!=report['decision']['criteria'][k]]
    if report['decision']['advance']!=all(criteria.values()):straddling.append('advance')
    # A threshold disagreement is unresolved, even if all numerical errors are within tolerance.
    for other in ['q_chain',selected]:
        contrast=np.stack([trajectory[('q_tree',s)]-trajectory[(other,s)] for s in SEEDS]);values=contrast.mean(0);rng=np.random.default_rng(93901);means=[]
        for _ in range(100):means.extend(values[rng.integers(len(values),size=(100,len(values)))].mean(1))
        compare('bootstrap_interval_'+other,report['bootstrap'][other]['conditional_trajectory_ci95'],np.quantile(means,[.025,.975]))
        compare('bootstrap_mean_'+other,report['bootstrap'][other]['mean'],values.mean())
        require('bootstrap_units',report['bootstrap'][other]['independent_units']==512 and report['bootstrap'][other]['training_seeds']==3 and report['bootstrap'][other]['resamples']==10000)
    result=dict(audit_passed=not straddling,threshold_unresolved=straddling,checkpoint_count=state_checks,full_cal_replays=20,full_dev_replays=24,max_prediction_difference=max_prediction_difference,primary_kl=prim,secondary_kl=sec,selected_classical=selected,independently_reduced_criteria=criteria,advance=all(criteria.values()) and not straddling,limitations='Optimizer trajectories not independently retrained; timing/memory are audited receipts, not independently reproduced full training. Any threshold straddle stays unresolved.')
    write('audit_results.json',result);return result
if __name__=='__main__':main(work)
