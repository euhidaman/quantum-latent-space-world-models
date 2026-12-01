# D1 completed: audited negative learned-dynamics comparison

21 October 2026. Numerical audit and independent final interpretation accepted in [review141153](../../reviews/d1_final_result_accept_20261021T141153Z.md). Synthetic fully observed, action-conditioned state prediction on four driven nonlinear coupled oscillators; no visual, planning, uncertainty-calibration, SOTA or quantum-hardware result.

## Question and frozen execution

Does adding three action-conditioned ZZ interaction generators to a four-subsystem unitary latent core improve predictive rollout, while remaining competitive with classical cores? Q-edge/Q-local share local rotations, global learned encoder and projective readout/decoder. Edge adds15parameters; Q-local can already carry correlations through its global encoder/readout. O-full is a stronger/larger orthogonal Cayley control; GRU is unconstrained recurrent control with radial memory. Initial retention differs, as measured in the accepted correctness run. This comparison does not isolate entanglement or equal-capacity advantage.

Protocol SHA256 `12f4e65e4a5b54ae83127854f32663a8cb8a798d56782c2862ebb67d172fdd6c`; CPU source manifest `ad87b4e8d0873d281ad233de1535561ffd80f99f6fef4b8c8d2d5b05a463c69a`. Both unchanged. TRAIN512/calibration64/development128 independent trajectories; seeds81001/81002/81003. Generated classical RK4 process, TRAIN-only normalization, origin-state plus causal actions, no future observations in inference. All data are exploratory development; no protected tests. Fixed TRAINwindowH8; primary developmentH1:32. Each arm receives two1024-update calibration pilots and three4096-update finals (seeds81901,81902,81903). All20fits,57344updates,244checkpoints retained. Final calibration selectedLR.003for everyarm and O-full/ridge as comparators. No development selection, extension or changed criterion.

## Predictive results

Primary normalized MSE over development horizons1–32 and128trajectories; lower is better. Each row's three columns are paired training seeds, not independently sampled windows.

| Arm | Seed81901 | Seed81902 | Seed81903 | Mean |
|---|---:|---:|---:|---:|
| Q-edge | 0.450201035 | 0.538226485 | 0.351054192 | 0.446493904 |
| Q-local | 0.641129851 | 0.345286667 | 0.425628722 | 0.470681747 |
| O-full | 0.012558620 | 0.007109491 | 0.011992777 | 0.010553629 |
| GRU | 0.021811405 | 0.015560554 | 0.018505417 | 0.018625792 |

Strong simple controls: ridge **0.000112175**, persistence **1.733723096**, constant velocity **3.316440403**. Ridge is a TRAIN-fitted action-conditioned linear state predictor, not oracle physics. All learned arms beat persistence, but all lose to ridge. Q-edge meanerror is42.31×O-full and3980.3×ridge. O-full also loses to ridge by94.1×. This task has a very strong inexpensive approximately linear solution in the sampled regime; it does not establish a practical need for a quantum-inspired core.

**Frozen mechanism criterion: FAIL. Practical criterion: FAIL.** Q-edge/Q-local seedratios .70220,1.55878,.82479: gains in two seeds and a loss in one. The reduction in mean primary error is5.14% (1−meanQ-edge/meanQ-local); the mean of paired seed-relative improvements is−2.86%, so these two aggregations must not be confused. The the paired-trajectory meancontrast is−.02418784 with95%bootstrapinterval[−.05461665,+.00541750], crossingzero. This interval averages the three fitted seeds before resampling128trajectories; it is conditional on these fits, not384independentunits or broadseed-significance. Q-edge minus O-full meancontrast .43594026, interval[.41790879,.45465723]. No reproducible added-edge benefit under the frozen criterion; no uniquely quantum benefit.

## Reconstruction, horizon and optimization diagnosis

All12final H0gates pass<=.02. Small H0error makes gross initial reconstruction failure an unsupported primary explanation here, but it does not rule out readout/representation effects on future states. Do not subtract H0 to redefine the primary metric.

Mean per-horizon normalized MSE:

| Arm | H0 | H1 | H4 | H8 | H16 | H32 |
|---|---:|---:|---:|---:|---:|---:|
| Q-edge | 0.000410133 | 0.000497248 | 0.00101877 | 0.00241197 | 0.144316 | 1.48188 |
| Q-local | 0.000432744 | 0.000519806 | 0.00105614 | 0.00291568 | 0.141826 | 1.58866 |
| O-full | 0.000245019 | 0.00027458 | 0.000585145 | 0.00105218 | 0.00409161 | 0.0441626 |
| GRU | 0.000211852 | 0.000263536 | 0.0005436 | 0.00114355 | 0.00633359 | 0.0832534 |

Q-edge andQ-local predict well at the trained short horizon relative to persistence, then deteriorate sharply at longer horizons. The fixed loss trainsH1:8 while primary evaluation extends to32; this is an observed deployment/training-horizon gap, **not proof that the objective alone causes it**. O-full/GRU have the same horizon setup and substantially smaller long-horizon error. Restricted dynamics, optimization, capacity and representation remain confounded.

All3Q-edge,all3Q-local,all3GRU and2/3O-full final CALcurves improve>10%between3072and4096. These are the frozen ongoing-optimization flags, not convergence certificates. No fit is extended. The evidence rejects this finite training recipe's competitive claim; it does not establish that more optimization would close the gap, nor reject unitary/complex/tensor families. Initial-to-final CALcurves and every update loss/gradientnorm are retained. CALuses horizon16, so its scalar is not the developmentH32 primary.

Mean matched zero-action forecast MSE: Q-edge0.402301, Q-local0.430242, O-full0.008274, GRU0.010638. Mean action-intervention displacement MSE: Q-edge0.056931, Q-local0.053878, O-full0.002638, GRU0.007648. Independent zero-action physical continuations provide the proper targets. Action sensitivity does not imply accurate control or planning; neither was evaluated.

## Cost and numerical validity

| Arm | Trainable parameters | Sum recorded fit-loop seconds |
|---|---:|---:|
| Q-edge | 5811 | 335.998 |
| Q-local | 5796 | 296.332 |
| O-full | 8216 | 238.052 |
| GRU | 9384 | 117.686 |

Fit-loop timers include training, calibration/checkpoint operations but exclude final prediction/postprocessing and shared startup; allocation accounting below is authoritative. CPUprofile steady update estimates22.25/19.35/16.00/7.84ms forQ-edge/Q-local/O/GRU apply to this workload/node, not H100 throughput. Each latent stores128bytes; cached operators/indexbuffers173440bytes permodel, plus parameters/gradients/Adam/activations/process overhead. Do not call128bytes operational memory. Fullfit peakRSS613172KiB,80,617,893outputbytes before report. All CPUonly, zeroGPUspending.

| Stage | Job | Requested seconds/CPU | Allocated CPU seconds | Disposition |
|---|---:|---:|---:|---|
| Prior correctness |24744710|180/1|27|Accepted; preserved, not repeated|
| Profile |24750785|180/1|20|Accepted cost admission|
| Fullfit |24750887|2100/1|1006|Complete; producer readiness accepted|
| Independent audit |24751531|120/1|30|Passed frozen numerical checks|

D1total1083CPU seconds=.300833333CPUh including prior correctness; this resume1056seconds=.293333333CPUh. Globalspent.431111111GPUh/2.660000000CPUh; remaining **3.568888889GPUh/9.340000000CPUh**, noreservations. Same4/12globalceiling; noreset. Blocked historical profile packages and schedulerreceipts remain, no duplicate/cancel-resubmit cycle.

Numericalaudit:991958scalarcomparisons,failures[], maximum absolute discrepancy1.173515816e-5 against frozen predictiontol1e-4+1e-4|reference| and metrictol3e-5+1e-4|reference|. Independent NumPyreplay20last checkpoints,244schema/Adam/RNG checks, regenerateddata/ridge/zero-actionDOP853reference, metrics/bootstrap/selection/criteria and hashes. No independent replay of every optimizer trajectory or224intermediate numerical predictions claimed.

## Exact artifacts

Home runs (same basenames under `/scratch/euhid/qiwm_nibi/runs` hold large artifacts):

- Profile: `runs/portfolio_local_dynamics_profile_cpu_20261021T134424Z_9bea8758`.
- Fit: `runs/portfolio_local_dynamics_fit_cpu_20261021T134808Z_e0bcb7e9`; reportSHA `bf7731604065e8ef419e222979dd1ac684e8edf2189354be0438ac1a462b44d5`.
- Audit: `runs/portfolio_local_dynamics_audit_cpu_20261021T140747Z_e200523e`; reportSHA `472d6d87019ed6355390a305461c96b251997ee0b5511a732ff83e2b253dc276`.
- Fitoutputs: `summary.json`, `records.json` (allpertrajectory/horizon/native/actionmetrics), `curves.json`, `run_index.json`, `selection.json`, `cheap_controls.json`, `data.npz`,20predictionarchives,20traininglogs,244checkpoints,dependencies/progress/reporthashinventory.
- Reviews: profile134754, fitexact134855, prospectiveinterpretation135025, readiness140732, auditexact140829; finalresultreview141153 accepted and recorded.

## Decision

Close the fixed D1 comparison as an independently accepted, numerically valid negative competitive result. Do not rerun it or retroactively rescue failed criteria. It establishes a working learned action-conditioned pipeline and short-horizon competence, but no useful quantum-inspired advantage. Do not scale this recipe toward a paper/SOTA claim. The unresolved training-horizon/optimization restriction is a concrete diagnostic question, not evidence of eventual superiority. Any follow-up must be a separately frozen matched comparison with adequate optimization, preserving this result and the strongridge baseline. D2retainedenvironment andD3geometry remain prospective; neither gained evidence merely becauseD1lost.

Final decision after reviewer141153: no numerical follow-up on this easy-to-predict oscillator regime is selected. Do not automatically extend the fits, change horizon, add geometry/preconditioners or harden the task to rescue the criterion. Next independent research action is a prospective D2 hidden-memory/dissipation task contract with a strong augmented classical reference and a demonstrated missing-history dependency; no D2 implementation or spend selected.
