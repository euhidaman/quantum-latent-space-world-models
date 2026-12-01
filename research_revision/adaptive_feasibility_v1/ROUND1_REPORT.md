# Decision Round 1: fixed optimization continuation

## Verified outcome

Longer training improved tiny-subset fit, but did not establish the predeclared classical predictive competence. All three aggregate gates failed: tiny fitting, development competence, and useful visual action conditioning. No quantum-inspired model was trained in this round and no quantum benefit is established.

Recorded-action and action-blind PatchGRU models use unchanged architecture, data, objective and optimizer. Seeds 17/29 continue original model and Adam states; seed 43 is a fresh replication. Tiny fits end at 4,000 updates; development fits at 3,000. There are 36,000 new updates across twelve fits. Only final checkpoints are compared; all histories and outputs are retained.

## Feature MSE / persistence

Lower is better. Tiny gate requires <=0.10 at H1 and H3; development requires <=0.90. H1/H3 correspond to 5/15 raw actions. Development uses four repeatedly inspected trajectories, not untouched evaluation.

|Phase|Seed|Recorded H1|Recorded H3|Blind H1|Blind H3|
|---|---:|---:|---:|---:|---:|
|tiny|17|0.12946|0.08069|0.13484|0.08573|
|development|17|1.09598|0.91058|1.05979|0.95853|
|tiny|29|0.12092|0.07881|0.13868|0.09016|
|development|29|1.07614|0.89914|1.01163|0.87704|
|tiny|43|0.12496|0.07983|0.14031|0.08938|
|development|43|1.05033|0.85151|1.02523|0.86172|

Recorded actions remain useful for proprioception, but the blind models have lower development visual H1 error for all three seeds. Longer optimization therefore does not repair the visual action-information failure in this configuration. It does not prove that all optimizers or recurrent architectures fail, or that actions are irrelevant.

Seed-averaged blind-minus-recorded feature MSE is -0.012229 at H1 (four-trajectory sample SD 0.008678; all four differences negative), and +0.007729 at H3 (SD 0.021915; mixed signs). Positive favors recorded actions. Corresponding proprio differences are +0.054989 and +0.178859. These are descriptive effect sizes from four trajectory clusters, not twelve independent windows or a confirmatory significance claim. The complete producer-derived CSV and JSON remain under their provisional filenames; their values are supported by the successful saved-metric audit, independently confirmed in reviews/adaptive_round1_final_result_accept_20261020T074351Z.md.

## Verification and deviations

- Initial jobs 24646793/24646798 failed before fitting because the wrapper omitted the cuBLAS deterministic setting. Zero fitted checkpoints; both failures preserved and charged.
- Corrected jobs 24647264/24647267 completed in 139/134 allocated seconds and saved all twelve checkpoints, optimizer/RNG states, predictions, interventions, streams, losses, and per-trajectory records.
- CPU audit 24647607 failed its frozen elementwise parity criterion and consumed 51 CPU seconds. This original criterion remains **failed**, not retrospectively relaxed.
- Separate diagnostic GPU audit 24647965 completed in 62 allocated seconds. Forty final/source/early/variant replays are bit-exact under the producer backend. Independent saved metric reductions, initialization/stream/step checks and scientific gate calculations passed.
- Cross-backend audit retains 12 elementwise violations in total. Maximum absolute difference across all comparisons is 3.05176e-5; maximum aggregate MSE drift is 7.16298e-9. Same-backend correctness does not establish universal cross-backend reproducibility. Fsynced per-comparison records survive partial failures.

No original model or checkpoint was changed. No new asset, protected test, host output in replacement inference, or changed scientific threshold was used.

## Costs and artifacts

Round actual cost: 0.131944444 GPU-hours and 0.278055556 CPU core-hours, including failures and audits, against caps 0.15/0.40. No reservations remain.

Training packages: runs/adaptive_r1_recorded_retry1_20261020T072145Z_7b6117d1 and runs/adaptive_r1_blind_retry1_20261020T072146Z_8bcdfc9d. Large immutable outputs are in identically named scratch run directories. Final diagnostic audit: runs/adaptive_r1_audit_gpu_20261020T073621Z_d1269979/report.json. Failed attempts, superseded unsubmitted packages, preflight estimates, allocation checks and accounting receipts are preserved.

## Next decision

Do not scale the same duration-only branch or unlock a quantum comparison. A prospective conditional visual-readout diagnostic is under review: retain frozen proprio dynamics and compare a single train-only anchored renderer queried at predicted versus true future states, with the latter explicitly an oracle diagnostic. Freeze exact objective, controls, coverage checks and cost before execution. It can resolve a shared pipeline dependency without claiming a novel world model or unique causal explanation.
