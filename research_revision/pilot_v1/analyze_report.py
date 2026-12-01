"""Descriptive frozen aggregation only; no model execution or threshold fitting."""
import json,sys,hashlib,statistics
from pathlib import Path
report_path=Path(sys.argv[1]);destination=Path(sys.argv[2])
assert destination.resolve().is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision'))
r=json.loads(report_path.read_text());assert r['status']=='passed'
assert len(r['arms'])==4 and {(a['arm'],a['seed'])for a in r['arms']}=={('psc',17),('tt',17),('psc',29),('tt',29)}
assert r['matched_initial_weights_and_batch_streams'] and r['host_inputs_unchanged']
windows=r['windows'];episodes=sorted({w['episode']for w in windows if w['split']=='validation'})
assert len(episodes)==4
mean=statistics.mean
out={'report_sha256':hashlib.sha256(report_path.read_bytes()).hexdigest(),'kind':'descriptive within-layout engineering only','validation_trajectories':episodes,'arms':[],'paired_psc_minus_tt':[]}
for arm in r['arms']:
    row={k:arm[k]for k in ('arm','seed','parameter_count','train_seconds','final_48window_evaluation_seconds','four_candidate_interface_seconds','peak_cuda_allocated_bytes')}
    for split in ('train','validation'):
        ids=sorted({w['episode']for w in windows if w['split']==split})
        row[split]={}
        for phase in ('initial','final'):
            row[split][phase]={}
            for metric in ('nll','feature_mse','observation_nll'):
                vals={str(e):mean([arm[phase+'_metrics'][metric][i]for i,w in enumerate(windows)if w['episode']==e])for e in ids}
                row[split][phase][metric]={'trajectory_values':vals,'mean':mean(vals.values()),'range':[min(vals.values()),max(vals.values())]}
    out['arms'].append(row)
for seed in sorted({a['seed']for a in out['arms']}):
    p=next(a for a in out['arms']if a['seed']==seed and a['arm']=='psc')
    t=next(a for a in out['arms']if a['seed']==seed and a['arm']=='tt')
    for metric in ('nll','feature_mse','observation_nll'):
        pv=p['validation']['final'][metric]['trajectory_values'];tv=t['validation']['final'][metric]['trajectory_values']
        differences={e:pv[e]-tv[e]for e in pv}
        out['paired_psc_minus_tt'].append({'seed':seed,'metric':metric,'trajectory_differences':differences,'mean':mean(differences.values()),'range':[min(differences.values()),max(differences.values())]})
out['host_validation_feature_mse']={str(e):mean([r['untouched_host_feature_mse'][i]for i,w in enumerate(windows)if w['episode']==e])for e in episodes}
out['host_validation_feature_mse_mean']=mean(out['host_validation_feature_mse'].values())
with destination.open('x')as f:json.dump(out,f,indent=2)
print(json.dumps({'arms':[{'arm':a['arm'],'seed':a['seed'],'validation_final':{k:v['mean']for k,v in a['validation']['final'].items()},'train_seconds':a['train_seconds']}for a in out['arms']],'paired_means':[{'seed':p['seed'],'metric':p['metric'],'mean':p['mean']}for p in out['paired_psc_minus_tt']],'host_mse':out['host_validation_feature_mse_mean']},indent=2))
