"""Small pure admission fixtures; no scheduler calls or scientific computation."""
import copy,json
from pathlib import Path
from portfolio_contract import validate_portfolio
from adaptive_coordinator import admission
R=Path('/home/euhid/qiwm_nibi/research_revision')
l=json.loads((R/'pilot_budget.json').read_text());p=R/'runs/portfolio_gain_produce_20261020T094344Z_7a686365';m=json.loads((p/'manifest.json').read_text())
def blocked(ll,mm):
 try:validate_portfolio(ll,'portfolio_gain_v1',mm)
 except (RuntimeError,KeyError):return
 raise AssertionError('invalid contract admitted')
validate_portfolio(l,'portfolio_gain_v1',m)
for key in ('protocol_sha256','authorization_sha256','task'):
 b=copy.deepcopy(m);b[key]='wrong';blocked(l,b)
b=copy.deepcopy(m);b['gate_reports']=[];blocked(l,b)
b=copy.deepcopy(m);b['sha256']['PROTOCOL.md']='wrong';blocked(l,b)
q=copy.deepcopy(l);q['jobs'].append({'milestone':'portfolio_gain_v1','task':'produce'});blocked(q,m)
q=copy.deepcopy(l);q['portfolio_programme']['state']='closed';blocked(q,m)
q=copy.deepcopy(l);q['portfolio_programme']['experiments'][0]['state']='closed';blocked(q,m)
q=copy.deepcopy(l);q['portfolio_programme']['experiments'].append(q['portfolio_programme']['experiments'][0]);blocked(q,m)
for historical in ('adaptive_head_v1','adaptive_round1_v1','adaptive_round2_v1','adaptive_round3_v1'):
 try:admission(l,m['request'],historical,p)
 except (RuntimeError,AssertionError):continue
 raise AssertionError('historical stage reopened')
q=copy.deepcopy(l);q['portfolio_programme']['experiments']=[];blocked(q,m)
# An unrelated independent branch requires no artificial earlier-round gate.
q=copy.deepcopy(l);e=copy.deepcopy(q['portfolio_programme']['experiments'][0]);e.update(milestone='portfolio_independent_v1',prerequisite_reports=[],result_acceptances=[]);q['portfolio_programme']['experiments'].append(e)
b=copy.deepcopy(m);b['milestone']='portfolio_independent_v1';b['gate_reports']=[]
validate_portfolio(q,'portfolio_independent_v1',b)
print(json.dumps({'status':'passed','wrong_bindings_blocked':True,'duplicate_task_blocked':True,'closed_historical_stages_blocked':True}))
