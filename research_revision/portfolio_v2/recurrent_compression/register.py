"""Register reviewed scoped experiment under the shared ledger lock; no submission."""
import datetime,fcntl,hashlib,json,shutil,sys,os,re
from pathlib import Path
R=Path('/home/euhid/qiwm_nibi/research_revision');sys.path.insert(0,str(R/'scripts'))
from adaptive_coordinator import save
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
review=Path(sys.argv[1]);assert review.resolve()==review and review.is_relative_to(R/'reviews') and review.stat().st_uid==os.getuid() and re.match(r'^# ACCEPT\b',review.read_text())
acceptance=R/'reviews/j6_final_result_accept_20261021T054952Z.json';accepted=json.loads(acceptance.read_text());assert accepted['verdict']=='ACCEPT'
name='portfolio_recurrent_compression_v2';stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
with (R/'pilot_budget.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX);l=json.loads((R/'pilot_budget.json').read_text());assert name not in l['milestones']
 a=R/'archive'/('j7_registration_'+stamp);a.mkdir()
 for p in [R/'pilot_budget.json',R/'portfolio_v1/experiment_registry.json']:assert p.resolve()==p;shutil.copyfile(p,a/p.name)
 l['milestones'][name]=dict(ceilings=dict(gpu_hours=0,cpu_core_hours=.60),existing_job_ids_excluded=[j['job_id'] for j in l['jobs']],purpose='Fixed positive canonical rounding versus exact and positive mixture own-state filtering; no fitting or new data')
 e=dict(milestone=name,state='frozen',hypothesis='Does fixed rank2 positive tensor recurrence improve n4 future occupancy TV over comparable-payload mixture filtering, with all states/costs audited?',protocol_sha256=sha(R/'portfolio_v2/recurrent_compression/PROTOCOL.md'),permitted_tasks=['profile','evaluate','audit'],prerequisite_reports=accepted['reports'],result_acceptances=[dict(verdict='ACCEPT',review_path=str(acceptance),review_sha256=sha(acceptance),reports=accepted['reports'])],planned_request=dict(gpu_hours=0,cpu_core_hours=1920/3600),registered_utc=stamp,material_review=str(review),material_review_sha256=sha(review))
 l['portfolio_programme']['experiments'].append(e);save(l)
 reg=json.loads((R/'portfolio_v1/experiment_registry.json').read_text());reg['experiments']=l['portfolio_programme']['experiments'];p=R/'portfolio_v1/experiment_registry.pending.json'
 with p.open('x') as f:json.dump(reg,f,indent=2)
 p.replace(R/'portfolio_v1/experiment_registry.json')
print(json.dumps(e,indent=2))
