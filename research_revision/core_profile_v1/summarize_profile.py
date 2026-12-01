"""Descriptive profile summary only; does not fit or change acceptance rules."""
import json,statistics,sys
from pathlib import Path
run=Path(sys.argv[1]);assert run.resolve().is_relative_to(Path('/home/euhid/qiwm_nibi/research_revision/runs'))
r=json.loads((run/'report.json').read_text());assert r['status']=='passed'
summary={'scope':'one seed, four training windows, 10 instrumented timed steps per arm; timing repetitions are not independent scientific replicates','arms':{}}
for arm,a in r['arms'].items():
    steps=[s['seconds'] for s in a['steps'] if not s['warmup']];assert len(steps)==10
    summary['arms'][arm]={
      'step_median_ms':1000*statistics.median(steps),'step_range_ms':[1000*min(steps),1000*max(steps)],
      'forward_median_ms':1000*statistics.median(a['forward_seconds']),
      'peak_allocated_mib':max(s['peak_allocated_bytes'] for s in a['steps'])/2**20,
      'peak_reserved_mib':max(s['peak_reserved_bytes'] for s in a['steps'])/2**20,
      'max_incremental_peak_mib':max(s['incremental_peak_allocated_bytes'] for s in a['steps'])/2**20,
      'parameter_bytes':a['parameter_bytes'],'buffer_bytes':a['buffer_bytes'],
      'state_payload_bytes_per_example_derived':512,'cpu_gpu_maxabs':a['cpu_gpu_maxabs'],
      'post_update_behavior':a['post_update_behavior'],
      'first_same_batch_loss':a['steps'][0]['loss'],'last_same_batch_loss':a['steps'][-1]['loss'],
      'initial_transition_head_zero_entries':a['initial_gradients']['transition.2.weight']['zero_entries'],
      'last_hidden_action_weight_grad_norm':a['last_gradients']['transition.0.weight']['norm']}
summary['step_median_ratio_purified_over_orthogonal']=summary['arms']['purified']['step_median_ms']/summary['arms']['orthogonal']['step_median_ms']
summary['total_job_program_seconds']=r['elapsed_seconds'];summary['common_tensor_bytes']=r['common_tensor_bytes']
summary['training_projection_not_measurement']={
    'six_models_500updates_batch2_median_step_seconds':sum(summary['arms'][a]['step_median_ms'] for a in summary['arms'])*3*500/1000,
    'batch4_double_batch2_linear_scenario_seconds':sum(summary['arms'][a]['step_median_ms'] for a in summary['arms'])*3*500*2/1000,
    'limitations':'Batch4 throughput and evaluation unmeasured; fixed overhead and allocation startup extra; not a training authorization.'}
with (run/'profile_summary.json').open('x') as f:json.dump(summary,f,indent=2)
print(json.dumps(summary,indent=2))
