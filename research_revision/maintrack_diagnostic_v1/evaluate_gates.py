"""Prospectively frozen numerical gates; successful execution is distinct from competence."""
import json, math, sys, hashlib
from pathlib import Path


def mean_by_horizon(record, endpoint, split=None):
    rows=record['per_trajectory']
    if split is not None:rows=[x for x in rows if x['split']==split]
    assert rows
    return [sum(x[endpoint][h] for x in rows)/len(rows) for h in range(len(rows[0][endpoint]))]


def ratio(a,b):
    assert math.isfinite(a) and math.isfinite(b) and a>=0 and b>=0
    return None if b==0 else a/b


def evaluate(report,cfg):
    assert report['status']=='passed' and len(report['runs'])==14
    result={'execution':'passed','gates':{},'comparisons':[],'interpretation':'Exploratory development only; no test or quantum-mechanism claim.'}
    h0=[];tiny=[];dev=[];action=[]
    for seed in cfg['seeds']:
        old=next(x for x in report['runs'] if x['phase']=='h0' and x['seed']==seed)
        hs={}
        for endpoint,key in (('feature_mse','features'),('proprio_mse','proprio')):
            scale=max(report['h0_target_energy'][key],1e-12)
            hs[endpoint]=old['final'][endpoint][0]/scale
        h0.append(all(v<=cfg['h0_relative_mse_threshold'] for v in hs.values()))
        result['comparisons'].append({'phase':'h0','seed':seed,'target_energy_ratios':hs,'gate':h0[-1]})
        for phase in ('tiny','development'):
            rec={x['arm']:x for x in report['runs'] if x['phase']==phase and x['seed']==seed}
            assert set(rec)==set(cfg['arms'])
            split='validation' if phase=='development' else None
            vals={a:{e:mean_by_horizon(r['final'],e,split) for e in ('feature_mse','proprio_mse')} for a,r in rec.items()}
            pers=report['persistence'][phase]
            ratios={a:{e:[ratio(v,p) for v,p in zip(z,pers[e])] for e,z in x.items()} for a,x in vals.items()}
            rr=ratios['residual'];decision=True
            for e in ('feature_mse','proprio_mse'):
                limit=cfg['tiny_persistence_ratio_threshold'] if phase=='tiny' else cfg['development_'+('feature' if e=='feature_mse' else 'proprio')+'_ratio_threshold']
                decision &= all(rr[e][h] is not None and rr[e][h]<=limit for h in (0,2))
            (tiny if phase=='tiny' else dev).append(bool(decision))
            comparison={'phase':phase,'seed':seed,'means':vals,'persistence_ratios':ratios,'gate':bool(decision)}
            if phase=='development':
                comparison['action_information_gate']=all(vals['residual'][e][h]<vals['residual_blind'][e][h] for e in ('feature_mse','proprio_mse') for h in (0,2))
                action.append(comparison['action_information_gate'])
                paired=[]
                for a in ('absolute','residual_blind'):
                    for target in rec['residual']['final']['per_trajectory']:
                        if target['split']!='validation':continue
                        control=next(x for x in rec[a]['final']['per_trajectory'] if x['episode']==target['episode'])
                        paired.append({'control':a,'episode':target['episode'],
                                       **{e+'_control_minus_residual':[x-y for x,y in zip(control[e],target[e])] for e in ('feature_mse','proprio_mse')}})
                comparison['paired_trajectory_effects']=paired
            result['comparisons'].append(comparison)
    result['gates']={'h0_reconstruction':all(h0),'tiny_future_fit':all(tiny),
                     'development_competence':all(dev),'development_action_information':all(action)}
    result['all_reference_gates_pass']=all(result['gates'].values())
    result['decision']='stop scaling; diagnose/report failed prerequisites' if not result['all_reference_gates_pass'] else 'prepare separately costed core/benchmark proposal; no automatic training'
    return result


if __name__=='__main__':
    out=Path(sys.argv[1]);run=Path(__file__).resolve().parent
    cfg=json.loads((run/'config.json').read_text());p=out/'report.json'
    r=evaluate(json.loads(p.read_text()),cfg)
    r['report_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
    r['evaluator_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    with (out/'gates.json').open('x') as f:json.dump(r,f,indent=2)
    print(json.dumps(r['gates']))
