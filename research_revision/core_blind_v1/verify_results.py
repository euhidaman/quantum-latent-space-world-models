"""Read-only result/hash/accounting verification; exclusive compact evidence archive."""
import datetime,hashlib,json,os,shutil,sys,statistics,math
from pathlib import Path
R=Path('/home/euhid/qiwm_nibi/research_revision');run=Path(sys.argv[1]);assert run.resolve().is_relative_to(R/'runs') and not run.is_symlink();m=json.loads((run/'manifest.json').read_text());out=Path(m['output_directory']);assert out.resolve().is_relative_to(Path('/scratch/euhid/qiwm_nibi/runs'))
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1024**2),b''):h.update(b)
 return h.hexdigest()
report=json.loads((out/'report.json').read_text());assert report['status']=='passed';cfg=json.loads((run/'config.json').read_text());ledger=json.loads((R/'pilot_budget.json').read_text());jobs=[j for j in ledger['jobs'] if j['job_id']==report['job_id']];assert len(jobs)==1;j=jobs[0];assert j['status']=='accounted' and j['scheduler_state']=='COMPLETED' and j['exit_code']=='0:0' and j['request']==m['request'] and j['milestone']==m['milestone'] and j['run_directory']==str(run)
for n,h in m['sha256'].items():assert sha(run/n)==h,n
allocation=json.loads((run/'allocation_check.json').read_text());assert allocation['status']=='passed' and allocation['job_id']==report['job_id'] and allocation['manifest_sha256']==sha(run/'manifest.json')
expected_files={'sanitized_data.pt','persistence_predictions.pt'}|{f'{prefix}_{a}_{seed}_{stage}_recovery.pt' for prefix in ('own','reference') for a in cfg['arms'] for seed in cfg['seeds'] for stage in ('initial','final')}|{f'{a}_{seed}_{stage}.pt' for a in cfg['arms'] for seed in cfg['seeds'] for stage in ('initial','final')}
assert len(report['created_files'])==len(expected_files) and {Path(x['path']).name for x in report['created_files']}==expected_files
for item in report['created_files']:
 p=Path(item['path']);assert p.parent==out and p.resolve().is_relative_to(out) and p.stat().st_uid==os.getuid();assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256']
assert len(report['runs'])==len(cfg['arms'])*len(cfg['seeds']) and report['total_optimizer_updates']==len(report['runs'])*cfg['steps']
assert {(v['seed'],v['arm']) for v in report['runs']}=={(s,a) for s in cfg['seeds'] for a in cfg['arms']}
streams=json.loads((out/'batch_streams.json').read_text());data=json.loads((out/'data_audit.json').read_text());assert data['status']=='passed';train=[i for i,r in enumerate(data['rows']) if r['split']=='train']
dm=json.loads((run/'data_manifest.json').read_text());expected_rows=[{'episode':ep,'start':start,'split':sp} for sp in ('train','validation') for ep in dm[sp] for start in dm['window_starts']]
assert data['rows']==expected_rows and data['data_manifest_sha256']==sha(run/'data_manifest.json') and data['poison_invariance'] is True
assert set(streams)==set(map(str,cfg['seeds']))
assert streams==json.loads((run/'reference_streams.json').read_text())
reference=json.loads((run/'reference_report.json').read_text());assert sha(run/'reference_report.json')==cfg['reference_report_sha256']
reference_map={(r['arm'],r['seed']):r for r in reference['runs']}
for s,bs in streams.items():assert len(bs)==cfg['steps'] and all(len(b)==cfg['batch_size'] and len(set(b))==cfg['batch_size'] and all(type(i)==int for i in b) and set(b)<=set(train) for b in bs)
def valid_num(v):return type(v) in (int,float) and math.isfinite(v) and v>=0
def close(a,b):return math.isclose(a,b,rel_tol=1e-5,abs_tol=1e-6)
def check_metrics(name,metrics):
 rows=expected_rows if name in ('initial_recorded','final_recorded') else [r for r in expected_rows if r['split']=='validation']
 assert [{k:r[k] for k in ('episode','start','split')} for r in metrics['per_window']]==rows
 episodes=list(dict.fromkeys(r['episode'] for r in rows));assert [t['episode'] for t in metrics['per_trajectory']]==episodes
 for row in metrics['per_window']:
  for key in ('feature_mse','proprio_mse'):assert len(row[key])==3 and all(valid_num(v) for v in row[key])
 for t in metrics['per_trajectory']:
  ws=[r for r in metrics['per_window'] if r['episode']==t['episode']];assert t['windows']==len(ws)==3 and t['split']==ws[0]['split']
  for key in ('feature_mse','proprio_mse'):
   values=[statistics.mean(w[key][h] for w in ws) for h in range(3)];assert len(t[key+'_by_horizon'])==3 and all(valid_num(a) and close(a,b) for a,b in zip(t[key+'_by_horizon'],values));assert valid_num(t[key]) and close(t[key],statistics.mean(values))

summary={'runs':[],'paired_validation_effects':[],'limitations':'Reused within-layout validation; fixedfinal only. No quantum/scenario/calibration/significance claim. Action interventions use recorded targets, not true counterfactual labels.'}
for rec in report['runs']:
 assert len(rec['steps'])==cfg['steps'] and [v['update'] for v in rec['steps']]==list(range(1,cfg['steps']+1));assert rec['strict_restore_bit_exact'] and rec['repeat_prefix_passed'];assert rec['initial_sha256']!=rec['final_sha256']
 assert set(rec['metrics'])=={'initial_recorded','final_recorded','final_physical_zero','final_time_reversed','final_static'}
 for name,metrics in rec['metrics'].items():check_metrics(name,metrics)
 assert rec['blinded_interventions_bit_exact'] is True and set(rec['action_deltas'])=={'features','proprio','probabilities'} and all(v==0 for v in rec['action_deltas'].values())
 assert rec['initial_sha256']==reference_map[(rec['arm'],rec['seed'])]['initial_sha256']
 row={'arm':rec['arm'],'seed':rec['seed'],'training_seconds':rec['training_seconds'],'metrics':{},'validation_deltas':{}}
 for name,metrics in rec['metrics'].items():
  row['metrics'][name]={}
  for split in ('train','validation'):
   ts=[v for v in metrics['per_trajectory'] if v['split']==split]
   if ts:row['metrics'][name][split]={k:statistics.mean(v[k] for v in ts) for k in ('feature_mse','proprio_mse')}
 ref=row['metrics']['final_recorded']['validation']
 for mode in cfg['evaluation_modes'][1:]:row['validation_deltas'][mode]={k:row['metrics']['final_'+mode]['validation'][k]-ref[k] for k in ref}
 summary['runs'].append(row)
for seed in cfg['seeds']:
 pair=[r for r in report['runs'] if r['seed']==seed];assert len({r['initial_sha256'] for r in pair})==1
 p=next(r for r in summary['runs'] if r['seed']==seed and r['arm']=='purified');o=next(r for r in summary['runs'] if r['seed']==seed and r['arm']=='orthogonal')
 summary['paired_validation_effects'].append({'seed':seed,**{k:p['metrics']['final_recorded']['validation'][k]-o['metrics']['final_recorded']['validation'][k] for k in ('feature_mse','proprio_mse')}})
check_metrics('initial_recorded',report['input_persistence_context'])
summary['input_persistence_context']=report['input_persistence_context']
summary['blind_minus_recorded']=[]
for rec in report['runs']:
 old=reference_map[(rec['arm'],rec['seed'])];oldts={x['episode']:x for x in old['metrics']['final_recorded']['per_trajectory'] if x['split']=='validation'}
 ts=[x for x in rec['metrics']['final_recorded']['per_trajectory'] if x['split']=='validation']
 deltas=[{'episode':t['episode'],**{k:t[k]-oldts[t['episode']][k] for k in ('feature_mse','proprio_mse')}} for t in ts]
 summary['blind_minus_recorded'].append({'arm':rec['arm'],'seed':rec['seed'],'per_trajectory':deltas,'mean':{k:statistics.mean(d[k] for d in deltas) for k in ('feature_mse','proprio_mse')}})
recovery=json.loads((out/'reference_recovery_manifest.json').read_text());assert len(recovery)==12
ref_files={x['path']:x for x in reference['created_files'] if Path(x['path']).name!='sanitized_data.pt'}
assert {r['source'] for r in recovery}==set(ref_files)
assert len({r['recovery'] for r in recovery})==12
created_by_path={x['path']:x for x in report['created_files']}
for item in recovery:
 assert item['recovery']==str(out/('reference_'+Path(item['source']).stem+'_recovery.pt'))
 assert item['excluded_fields']==['predictions','prediction_rows'] and created_by_path[item['recovery']]['sha256']==item['recovery_sha256']
 assert item['original_preserved'] and item['source_sha256']==ref_files[item['source']]['sha256']==sha(item['source'])
 assert Path(item['recovery']).parent==out and sha(item['recovery'])==item['recovery_sha256']
metric_names={f'{arm}_{seed}_metrics.json' for arm in cfg['arms'] for seed in cfg['seeds']}
assert {p.name for p in out.glob('*_metrics.json')}==metric_names
compact_items=[x for x in report['created_files'] if Path(x['path']).name.endswith('_recovery.pt')]
assert len(compact_items)==24 and sum(x['bytes'] for x in compact_items)<150*1024**2 and not (run/'recovery').exists()
names=['report.json','data_audit.json','batch_streams.json','dependencies.json','reference_recovery_manifest.json',*sorted(metric_names)]
assert all(not (run/n).exists() for n in [*names,'postrun_verification.json','summary.json'])
compact_hashes={n:sha(out/n) for n in names}
for n in names:shutil.copyfile(out/n,run/n);assert sha(run/n)==compact_hashes[n]
receipt={'status':'passed','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'job_id':j['job_id'],'manifest_sha256':sha(run/'manifest.json'),'report_sha256':sha(run/'report.json'),'compact_evidence_sha256':compact_hashes,'verifier_sha256':sha(__file__),'verification_boundary':'JSON arithmetic/hash/accounting only; persistence and other tensor-derived metrics require independent saved-tensor audit, no model reexecution', 'metric_recomputation_tolerance':{'atol':1e-6,'rtol':1e-5},'source_unchanged':True,'files':report['created_files'],'accounting_receipt':j['accounting_receipt']}
# Compact recovery only; retain large original predictions/checkpoints in scratch.
archive=run/'recovery';assert not archive.exists();archive.mkdir()
compact=[]
for item in report['created_files']:
 if Path(item['path']).name.endswith('_recovery.pt'):
  dest=archive/Path(item['path']).name;shutil.copyfile(item['path'],dest);assert sha(dest)==item['sha256'];compact.append({**item,'archived_path':str(dest)})
assert len(compact)==24 and sum(x['bytes'] for x in compact)<150*1024**2
receipt['archived_recovery_files']=compact
with (run/'postrun_verification.json').open('x') as f:json.dump(receipt,f,indent=2)
with (run/'summary.json').open('x') as f:json.dump(summary,f,indent=2)
print(json.dumps(summary,indent=2))
