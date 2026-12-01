# J2c — adaptive classical tree control, independently accepted

[Protocol](PROTOCOL.md), [final independent review](../../reviews/portfolio_j2c_final_result_accept_20261020T164830Z.md). All48mask-cases/24underlying trajectories preserved;3seeds/4episodes per size, masks paired. No learning or new assets.

## Primary oracle forecast KL, nats

|n,gap|Root2|Root4|Direct2|Direct4|Tree|Product|PF128|PF512|
|---|---|---|---|---|---|---|---|---|
|8,0|0.0046747219|0.0002421661|0.015082799|0.00033235868|0.00049901777|0.023575164|0.045496839|0.0095234647|
|8,8|0.0015670827|3.6770475e-05|0.010029495|0.00017128795|0.00023805006|0.0090883793|0.022713852|0.0053174238|
|12,0|0.0063742217|0.00015562701|0.01408558|0.001101437|0.00014819752|0.01958934|0.058800892|0.014965217|
|12,8|0.0019902693|1.5994088e-05|0.0041411416|0.00016813596|6.2302689e-05|0.0061860863|0.028034204|0.0064875481|

Tree beats root2 in all48paired mask-cases and12seed-block means. Root4 wins3/4cellmeans against tree, narrowly reversing atn12/gap0. Whole-stateTV tree .0513–.0579 versusroot4 .0134–.0320; selected-query accuracy is not sufficient-belief evidence. All paired differences, horizon/whole-state metrics and seeds are preserved in the JSON reports.

## Interpretation and resources

Adaptive ordinary pairwise structure strongly explains much of root2's benefit over direct SVD. It weakens a need-for-tensors claim in this process, without rejecting positive factors or useful adaptations. Rootr admits directr²; equalrank does not match probability capacity. Adaptive tree topology versus fixed tensor order remains explicit.

Atn12 tree retains392bytes including topology, root2 704,root4 2368. Every method also expands a32768byte dense belief and keeps diagnostic histories. Per24-step update times are53.1–53.3ms tree versus19.6–19.9ms root2/root4, plus about29.6ms common dense forecasting. These single-run instrumented timings include checks, not an optimized speed benchmark. No demonstrated deployment-memory advantage or dominance across all axes.

Producer24677941 and audit24678300 COMPLETED0:0 on approvedCPUroute,1CPU8GiB,23+50allocatedseconds=**.020277778CPUh**,zeroGPU. Audit replay3.4417e-15,metric7.1693e-14; independent Prim/Prufer and own-prior recurrence passed. No experiment failures/retries. Globalremaining3.591388889GPUh/10.126666667CPUh after accounting.

## Decision and limits

Next investigate an actual adaptation: same-root-representation/equal-work generic versus prediction-directed refinement with fresh trajectories and held-out queries/actions, unrefined root and competent tree context. Freeze/review exact package first. Added compute must be justified by predictive improvement. Do not insert another hardness/ordering sweep merely to exhaust confounds. Generic query-aware compression is prior work; causal positive-belief integration could still be useful.

Tensor-native computation and learned/shared observation-model integration remain downstream dependencies. No learned visual world modelling, planning, calibrated uncertainty, SOTA or quantum computational advantage established. F12 remains closed negative.

## Artifacts

- [Producer](../../runs/portfolio_tree_control_produce_20261020T163316Z_ad1e3841/report.json)
- [Independent audit](../../runs/portfolio_tree_control_audit_20261020T163959Z_57d11003/report.json)
- Complete arrays/hashes remain under matching producer directory in `/scratch/euhid/qiwm_nibi/runs/`.
