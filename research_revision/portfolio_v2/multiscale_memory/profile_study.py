"""Complete cost admission; no DEV comparative prediction or model selection."""
import json,math,subprocess,sys,time
from pathlib import Path
import numpy as np
import data,metrics,model
from runtime import ROOT,M,OUT,target,main,write,progress,deadline,sha

def work():
    pm,pr=target();assert pr['admission'];costs={}
    for arm in model.ARMS:
        subprocess.run([sys.executable,str(ROOT/'profile_worker.py'),arm],check=True,timeout=max(1,M['request']['wall_seconds']-40-(time.monotonic()-__import__('runtime').START)))
        costs[arm]=json.loads((OUT/(arm+'_profile.json')).read_text());deadline();progress(profiled_arm=arm,seconds_per_update=costs[arm]['update_median_seconds'])
    # Explicit counted component ledger: no incidental repeated workload used as coverage.
    perarm={};audit_perarm={};fit_bytes=64*1024**2
    for arm,c in costs.items():
        w=c['workload_components'];ser={k:w['serialization_build_seconds'][k]+w['serialization_write_seconds'][k] for k in w['serialized_bytes']}
        perarm[arm]=26000*c['update_median_seconds']+57*c['cal512_seconds']+3*(c['dev512_seconds']+c['gap512_seconds'])+57*c['checkpoint_write_seconds']+10*c['fixture_seconds']+5*c['construction_seconds']+5*ser['final_cal']+6*ser['dev']+6*(w['producer_three_slice_reduction_seconds']+ser['reductions'])
        audit_perarm[arm]=5*w['independent_cal_seconds']+3*(w['independent_id_seconds']+w['independent_gap_seconds'])+10*c['independent_fixture_seconds']+57*(c['checkpoint_read_seconds']+w['canonical_validation_seconds']+w['max_rng_validation_seconds'])+6*w['audited_three_slice_reduction_seconds']
        fit_bytes+=w['fit_output_bytes_for_arm']
    # Use largest measured common component across isolated workers; shared once or stated count.
    maximum=lambda key:max(c['workload_components'][key] for c in costs.values())
    serialization=lambda key:max(c['workload_components']['serialization_build_seconds'][key]+c['workload_components']['serialization_write_seconds'][key] for c in costs.values())
    hash_rate=maximum('hash_seconds_per_byte')
    audit_bytes=128*1024**2+8192*4096
    fit_hash=max(10.,fit_bytes*hash_rate);audit_hash=max(10.,(fit_bytes+audit_bytes)*hash_rate)
    shared_components=dict(dataset_loading_and_generation=pr['data_generation_seconds'],references=maximum('producer_reference_id_seconds')+maximum('producer_reference_gap_seconds'),simple_models=maximum('markov_fit_seconds')+maximum('markov_id_seconds')+maximum('markov_gap_seconds'),simple_reductions=4*maximum('producer_three_slice_reduction_seconds'),bootstrap=2*maximum('bootstrap_seconds'),reference_simple_serialization=2*serialization('reference')+2*serialization('simple'),bounded_metadata_serialization=64*1024**2*max((c['workload_components']['serialization_build_seconds']['reductions']+c['workload_components']['serialization_write_seconds']['reductions'])/max(1,c['workload_components']['serialized_bytes']['reductions']) for c in costs.values()),output_hashing=fit_hash)
    shared_projection=sum(shared_components.values());fit_projection=sum(perarm.values())+shared_projection
    audit_components=dict(references=maximum('reference_id_seconds')+maximum('reference_gap_seconds'),simple_and_selection_reductions=8*maximum('audited_three_slice_reduction_seconds'),bootstrap=2*maximum('bootstrap_seconds'),seeded_initial_validation=maximum('seeded_initial_validation_seconds'),durable_events_upper_bound=8192*maximum('durable_event_seconds'),bounded_metadata_serialization=shared_components['bounded_metadata_serialization']*2,all_input_output_hashing=audit_hash)
    audit_projection=sum(audit_perarm.values())+sum(audit_components.values())
    projected_total_bytes=fit_bytes+audit_bytes+pr['actual_output_bytes_before_report']+32*1024**2
    storage_admission=projected_total_bytes<=1024**3
    fit_wall=60*math.ceil((2*fit_projection+180)/60);audit_wall=60*math.ceil((2*audit_projection+60)/60)
    l=json.loads(Path('/home/euhid/qiwm_nibi/research_revision/pilot_budget.json').read_text());stage=l['milestones'][M['milestone']]['totals']
    # Current profile reservation remains charged conservatively; no assumed refund.
    room=all(t['gpu_hours']['remaining_unreserved']>=fit_wall/3600+g and t['cpu_core_hours']['remaining_unreserved']>=(2*fit_wall+audit_wall)/3600+c for t,g,c in [(l['totals'],.02,.1),(stage,0,0)])
    admission=dict(accepted=bool(fit_wall<=7200 and audit_wall<=1200 and room and storage_admission),fit_wall_seconds=fit_wall,audit_wall_seconds=audit_wall,fit_projection_seconds=fit_projection,audit_projection_seconds=audit_projection,per_arm_fit_seconds=perarm,per_arm_audit_seconds=audit_perarm,shared_fit_components=shared_components,shared_audit_components=audit_components,shared_fit_projection_seconds=shared_projection,projected_fit_output_bytes=fit_bytes,projected_audit_output_bytes=audit_bytes,projected_total_output_bytes=projected_total_bytes,storage_admission=storage_admission,budget_room=room,criteria='Complete frozen workload2x+180s fit<=7200; audit2x+60s<=1200; both scoped/global budgets and closure protected')
    result=dict(resource_admission=admission,arm_profiles=costs,checks_report=M['target']['report'],no_comparative_accuracy_claim=True)
    write('resource_profile.json',result);return result
if __name__=='__main__':main(work)
