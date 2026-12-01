"""Register reviewed scoped experiment under the shared ledger lock; no submission."""
import datetime,fcntl,hashlib,json,shutil,sys,os,re
from pathlib import Path
R=Path('/home/euhid/qiwm_nibi/research_revision');sys.path.insert(0,str(R/'scripts'))
from adaptive_coordinator import save
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
review=Path(sys.argv[1]);assert review.resolve()==review and review.is_relative_to(R/'reviews') and review.stat().st_uid==os.getuid() and re.match(r'^# ACCEPT\b',review.read_text())
source=R/'portfolio_v2/local_dynamics/SOURCE_MANIFEST.json';assert sha(source) in review.read_text();frozen=json.loads(source.read_text());assert all(sha(source.parent/n)==h for n,h in frozen['sha256'].items())
accepted=dict(reports=[])
name='portfolio_local_dynamics_v2';stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
with (R/'pilot_budget.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX);l=json.loads((R/'pilot_budget.json').read_text());assert name not in l['milestones']
 a=R/'archive'/('d1_registration_'+stamp);a.mkdir()
 for p in [R/'pilot_budget.json',R/'portfolio_v1/experiment_registry.json']:assert p.resolve()==p;shutil.copyfile(p,a/p.name)
 l['milestones'][name]=dict(ceilings=dict(gpu_hours=1.25,cpu_core_hours=2.75),existing_job_ids_excluded=[j['job_id'] for j in l['jobs']],purpose='Learned local-interaction state world-model pipeline and strong classical controls')
 e=dict(milestone=name,state='frozen',hypothesis='Do learned edge generators improve controlled classical dynamics prediction at competitive measured cost?',protocol_sha256=sha(R/'portfolio_v2/local_dynamics/PROTOCOL.md'),permitted_tasks=['checks','profile','fit','audit'],prerequisite_reports=accepted['reports'],result_acceptances=[],planned_request=dict(gpu_hours=1.05,cpu_core_hours=2.316666666667),registered_utc=stamp,material_review=str(review),material_review_sha256=sha(review))
 l['portfolio_programme']['experiments'].append(e);save(l)
 reg=json.loads((R/'portfolio_v1/experiment_registry.json').read_text());reg['experiments']=l['portfolio_programme']['experiments'];p=R/'portfolio_v1/experiment_registry.pending.json'
 with p.open('x') as f:json.dump(reg,f,indent=2)
 p.replace(R/'portfolio_v1/experiment_registry.json')
print(json.dumps(e,indent=2))
