"""One reviewed resource-only revision; no numerical execution or submission."""
from pathlib import Path
import json,hashlib,shutil,datetime,fcntl,sys,ast
R=Path('/home/euhid/qiwm_nibi/research_revision');P=R/'portfolio_v2/recurrent_compression';stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ');A=R/'archive'/('j7_cost_revision_'+stamp);A.mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name in ['build.py','evaluate.py','PROTOCOL.md']:shutil.copyfile(P/name,A/name)
profile=R/'runs/portfolio_recurrent_compression_profile_retry1_20261021T063546Z_ba20e8ff';report=json.loads((profile/'report.json').read_text());assert report['status']=='passed' and not report['resource_admission']['accepted'] and report['resource_admission']['requested_seconds']==[1860,2640]
review=R/'reviews/j7_profile_result_and_cost_revision_20261021T064215Z.md';assert review.read_text().startswith('# ACCEPT')
f=P/'PROTOCOL.md';s=f.read_text();s=s.replace('After per-x reduction, subsequent approximation depends on that chosen auxiliary basis; this is a disclosed algorithmic choice.', 'Exact per-x auxiliary isometries are local on the combined physical-plus-auxiliary site and preserve inter-site Schmidt spectra. Canonical rounding is covariant when retained subspaces are separated; tied-cut basis conventions and numerical roundoff require the declared audit checks. No generic gauge-improvement mechanism is asserted.')
s='''# Current J7 resource addendum —21October2026, after complete profile\n\nScientific recipe/data/criteria unchanged. Complete profile24730325 passed numerics but its original900s/.60CPUh admission remains FALSE. Independent review064215 accepts preparation of inclusive1.30CPUh stage with exactly1860s evaluator and2640s dependent audit,1CPU4GiB each. Both below3h partition limit; historical41CPU seconds count, global4GPUh/12CPUh unchanged. No further automatic retry. The full dependent audit allowance is protected; do not submit another experiment before J7audit closes. These current resource terms supersede historical900s/.60CPUh text preserved below. resource_plan.json binds the exact profile, requests and review; immutable executable gates remain required.\n\nMathematical interpretation correction: local physical-controlled auxiliary rotations preserve full purification inter-site Schmidt spectra. The prior generic auxiliary-gauge improvement speculation was wrong; see observation/AUXILIARY_GAUGE_QUESTION.md correction. This does not alter J7 numerical algorithms, controls or success criteria.\n\n--- Original scientific protocol with dated resource history follows ---\n\n'''+s;f.write_text(s)
plan=dict(profile_manifest_sha256=sha(profile/'manifest.json'),profile_report_sha256=sha(profile/'report.json'),original_profile_protocol_sha256=json.loads((profile/'manifest.json').read_text())['protocol_sha256'],current_protocol_sha256=sha(f),original_resource_admission=False,requests_seconds=dict(evaluate=1860,audit=2640),inclusive_cpu_cap=1.30,prior_allocated_cpu_seconds=41,allowed_execution_only_changed_files=['build.py','evaluate.py'],review_path=str(review),review_sha256=sha(review),no_further_automatic_retry=True,audit_allowance_protected=True)
(P/'resource_plan.json').write_text(json.dumps(plan,indent=2))
f=P/'evaluate.py';s=f.read_text().replace('from runtime import M,OUT,main,target,deadline,progress,storage','from runtime import M,OUT,ROOT,main,target,deadline,progress,storage')
s=s.replace(" _,profile=target(M['profile_target']);assert profile['resource_admission']['accepted']", """ pm,profile=target(M['profile_target'])
 if not profile['resource_admission']['accepted']:
  plan=json.loads((ROOT/'resource_plan.json').read_text())
  assert plan['profile_report_sha256']==M['profile_target']['report']['sha256'] and plan['profile_manifest_sha256']==M['profile_target']['manifest']['sha256']
  assert plan['original_resource_admission'] is False and pm['protocol_sha256']==plan['original_profile_protocol_sha256'] and M['protocol_sha256']==plan['current_protocol_sha256']
  assert profile['resource_admission']['requested_seconds']==[plan['requests_seconds'][k] for k in ['evaluate','audit']]
  assert M['request']['wall_seconds']==plan['requests_seconds']['evaluate'] and M['request']['cpus']==1 and M['request']['gpus']==0 and M['request']['memory_gib']==4
  assert plan['inclusive_cpu_cap']==1.30 and plan['audit_allowance_protected'] and plan['no_further_automatic_retry']
""")
f.write_text(s)
# Changes only in packaging/admission. Numeric/profile functions stay identical.
f=P/'build.py';s=f.read_text();s=s.replace("task=sys.argv[1];assert task in ['profile','profile_retry1','evaluate','audit'];phase='profile' if task=='profile_retry1' else task;ledger=", "task=sys.argv[1];assert task in ['evaluate','audit'];phase=task;plan=json.loads((SOURCE/'resource_plan.json').read_text());ledger=")
s=s.replace("assert report['task'] in ['profile','profile_retry1'] and report['resource_admission']['accepted'];wall=report['resource_admission']['requested_seconds'][0]", "assert report['task'] in ['profile','profile_retry1'];wall=plan['requests_seconds']['evaluate']")
s=s.replace("assert report['resource_admission']['accepted'];wall=report['resource_admission']['requested_seconds'][1]", "wall=plan['requests_seconds']['audit']")
s=s.replace("assert type(wall) is int and 120<=wall<=900 and wall%60==0", """assert type(wall) is int and wall==plan['requests_seconds'][task] and wall%60==0 and wall<=10800
assert extra['profile_target']['report']['sha256']==plan['profile_report_sha256'] and extra['profile_target']['manifest']['sha256']==plan['profile_manifest_sha256']
assert report['resource_admission']['accepted'] is False and report['resource_admission']['requested_seconds']==[plan['requests_seconds'][k] for k in ['evaluate','audit']]
assert plan['current_protocol_sha256']==sha(SOURCE/'PROTOCOL.md') and sha(Path(plan['review_path']))==plan['review_sha256']
assert ledger['milestones']['portfolio_recurrent_compression_v2']['ceilings']['cpu_core_hours']==plan['inclusive_cpu_cap']==1.30
assert plan['no_further_automatic_retry'] and plan['audit_allowance_protected']
""")
s=s.replace("for p in [*SOURCE.glob('*.py'),*SOURCE.glob('*.md')]", "for p in [*SOURCE.glob('*.py'),*SOURCE.glob('*.md'),SOURCE/'resource_plan.json']")
s=s.replace(" for p in SOURCE.glob('*.py'):assert sha(run/p.name)==profile_manifest['sha256'][p.name],('source changed after profile',p.name)\n assert sha(run/'PROTOCOL.md')==profile_manifest['sha256']['PROTOCOL.md']", """ assert plan['allowed_execution_only_changed_files']==['build.py','evaluate.py']
 for p in SOURCE.glob('*.py'):
  if p.name not in plan['allowed_execution_only_changed_files']:assert sha(run/p.name)==profile_manifest['sha256'][p.name],('numeric source changed after profile',p.name)
 assert profile_manifest['protocol_sha256']==plan['original_profile_protocol_sha256']
""")
s=s.replace("references={},gate_reports=", "references={'resource_design_review':dict(path=plan['review_path'],sha256=plan['review_sha256'])},gate_reports=")
s=s.replace("assert m['protocol_sha256']==stage['protocol_sha256'];", "m['resource_plan_sha256']=sha(run/'resource_plan.json');m['profile_original_resource_admission']=False\nassert m['protocol_sha256']==stage['protocol_sha256'];")
f.write_text(s)
for f in P.glob('*.py'):ast.parse(f.read_text())
sys.path.insert(0,str(R/'scripts'));from adaptive_coordinator import save
with (R/'pilot_budget.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX);l=json.loads((R/'pilot_budget.json').read_text());e=next(e for e in l['portfolio_programme']['experiments'] if e['milestone']=='portfolio_recurrent_compression_v2')
 for f in [R/'pilot_budget.json',R/'portfolio_v1/experiment_registry.json']:shutil.copyfile(f,A/f.name)
 e['protocol_history'].append(dict(sha256=e['protocol_sha256'],archive=str(A/'PROTOCOL.md'),reason='Complete profile resource rejection; reviewed prospective cost-only revision plus corrected interpretation'))
 e['protocol_sha256']=sha(P/'PROTOCOL.md');e['state']='frozen';e['resource_plan']=str(P/'resource_plan.json');e['resource_plan_sha256']=sha(P/'resource_plan.json');e['resource_revision_review']=str(review);e['resource_revision_review_sha256']=sha(review);e['planned_request']=dict(gpu_hours=0,cpu_core_hours=4500/3600);e['audit_allowance_protected_cpu_hours']=2640/3600
 l['milestones']['portfolio_recurrent_compression_v2'].setdefault('ceiling_history',[]).append(dict(cpu_core_hours=.60,archive=str(A/'pilot_budget.json'),reason='Complete profile rejected original admission; reviewed prospective resource revision within existingglobal'))
 l['milestones']['portfolio_recurrent_compression_v2']['ceilings']['cpu_core_hours']=1.30;save(l)
 reg=json.loads((R/'portfolio_v1/experiment_registry.json').read_text());reg['experiments']=l['portfolio_programme']['experiments'];q=R/'portfolio_v1/experiment_registry.pending.json';q.write_text(json.dumps(reg,indent=2));q.replace(R/'portfolio_v1/experiment_registry.json')
print('Resource-only preparation complete',A,sha(P/'PROTOCOL.md'))
