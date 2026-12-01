# Independent auxiliary correctness result and prospective StageC1 review

UTC: 2026-10-19T16:47:29.936332+00:00
**ACCEPT** the seven named small correctness results and the exact StageC1 prospective protocol/data/config definitions below. This is **not** acceptance of the forthcoming feature-preparation or training execution code; those snapshots require review before submission.

## Evidence

Job24587334 completed all7 tests,0 failures/errors,15.909s harness. I inspected the complete test log, correctness report and matching immutable code manifest. The recorded scheduler receipt reports COMPLETED,exit0:0,36 allocated seconds,1CPU,noGPU on the approved CPU account/partition. Ledger charged0.0100 CPU core-hours; cumulative0.2927777778 CPU core-hours and0.0127777778 GPU-hours spent, zero reservations at this review. Remaining11.7072222222 CPU core-hours/3.9872222222 GPU-hours. I reviewed saved execution evidence; I did not rerun tests or independently query scheduler state.

Passed fixtures cover the previously reviewed dense LPS/unitary/TT/Bayes references, finite per-tensor gradients and tiny descent, one finite-difference coordinate, global-phase gauge, normalization, action-prefix ordering, state_dict identity, bins and candidate expression. This supports named small implementation checks only, not complete StageA/Stage0, training-resume, float32 GPU correctness, valid full integration, scalable tensor networks or replacement.

## Frozen prospective definitions

Independently recomputed the SHA ordering: the declared12 training/4 validation episode IDs match the score-independent rule exactly, are disjoint, match audited metadata rows, and all are excluded from future untouched evaluation. Metadata audit hash matches. There is no final test. All episodes share one wall/door layout; the fixed near-trajectory RMS screen is an engineering duplicate guard, not scene independence. Its48 train/validation pair distances must be evaluated and recorded before image/feature use, and a failed guard must stop rather than silently reselect.

The protocol correctly defines initial-only visual/proprio inputs,3 five-action steps, fixed bins, separate teacher-evidence filtering loss, no validation model selection, two seeds and200 final-step updates. The unchanged host MSE baseline, common residual/readout inputs and raw real-parameter count equality are appropriate for this narrowly descriptive integration check. Effective degrees of freedom, recurrent transition class and inference cost remain unmatched and must be reported. Future target frames must remain training targets only in the execution graph.

Per-trajectory aggregation and separate seeds avoid pretending windows are independent environments. Four same-layout validation trajectories provide an engineering diagnostic only. The four-candidate score interface does not execute a simulator or establish correct action ranking. No observed loss decrease is required for the engineering verdict; preserve parity, worsening and failures. These prospective limits fit existing approval and do not require a new scientific decision.

## Connection to core objective / one next hypothesis

This prepares common input, action/filtering and readout machinery useful for an eventual quantum-inspired core. It **retains the host transition** and therefore cannot establish a core replacement result. The existing prioritized hypothesis remains that both matched-input auxiliary arms execute valid learnable plumbing. Ordinary proprio/action prediction and extra bridge capacity are classical explanations for apparent gains. Dense mismatch, gradient/numerical failure, information leakage or unmatched histories falsifies validity. Smallest fair next comparison is exactly the frozen fixed-capacity/two-seed engineering pilot, with measured resources and no additional tuning. Feature preparation and training requests are each provisionally5min x1H100 x2CPU (each0.083333GPUh/0.166667CPUh), within remaining budget but **not yet accepted for submission** until their exact code/run manifests and fresh preflight/reservations are reviewed.

Next review: exact feature-preparation snapshot before submission, then its outputs/accounting; material changes invalidate the relevant tuple. Parent coordinates reviews promptly and within30min during meaningful queued/running changes. No background monitoring or autonomous wake is claimed.

## Exact SHA256 tuple

- `runs/aux_correctness_20261019T164149Z_fe7ca158/manifest.json`: `e328278ce2010564fbbe70fce840fbd3abfc2bdb3a5f2e21f81dba022d447650`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/correctness.json`: `b3922c16293a9c879ed2ed795024294ce2762b787f5faabae04dcdd2071d373a`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/slurm.out`: `6a8cbb321b9859d619d3b927de105311264b8c2a8aaca922c9ccbe012fb9b574`
- `pilot_budget.json`: `0030cc04e7bea18a57711382eea1b32021b6f117fe2bfed484adb41893dc95ab`
- `runs/aux_correctness_20261019T164149Z_fe7ca158/accounting_20261019T164636043504Z.json`: `2d3c4dce05d92f8b5010d42e8dbef0399a67713072b326d6971c1a69ed2ac17b`
- `pilot_v1/PROTOCOL.md`: `798a85ab25c1b93071fbff5230393fef38f79a444f9b12dea020e680c857bae9`
- `pilot_v1/data_manifest.json`: `2da95b2cb55035bb48ab08016098ed54144f4bdea4030c40f927161f16a63d0f`
- `pilot_v1/config.json`: `c8b04a11803c22a2e0a7c88cb487a6efbdc33c15c780a983bfd5f7c1fbd311ad`
