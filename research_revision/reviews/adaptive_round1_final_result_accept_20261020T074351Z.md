# Round1 final evidence review — ACCEPT validated negative evidence

UTC: 2026-10-20T07:43:51.237261+00:00

ACCEPT completion and integrity of the bounded experiment under the explicitly amended backend diagnostic. **All three scientific gates remain false; original CPU/GPU parity remains false.** This acceptance permits an evidence-dependent proposal, not a quantum comparison or automatic new job.

## Bound reports

- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_recorded_retry1_20261020T072145Z_7b6117d1/report.json` SHA256 `bcd71c8a0294a615e4e863a799b51209a5210644b2bde7d2b984d13c790f441c`.
- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_blind_retry1_20261020T072146Z_8bcdfc9d/report.json` SHA256 `5d8211d5f15615e1ec5251ea444666f22240c645ca99a53f978027e5c7ac45de`.
- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_audit_gpu_20261020T073621Z_d1269979/report.json` SHA256 `d88e4e0a621cc071e4bf967d5ddaf88e2c47ce0d452512ce26f9eb9bfb9ebb79`.

GPU diagnostic manifest `ebcc520a32fd903bc2e91df7774cc1ba5bc255b6ac1062bd8e0bbec66bbd13f5`; all18 package hashes reread/matched. Scratch/home diagnostic reports are byte-identical, and40unique comparison records exactly match the durable JSONL. Reports bind12fits/36000newupdates, source models, shared seed streams, initial states, step counts and all saved metrics. The previously reviewed audit executed these tensor checks; I inspected its exact implementation and results rather than performing another model run. I independently recomputed the compact JSON trajectory-effect means/SDs and confirmed them.

## Runtime and numerical boundary

Job24647965 COMPLETED0:0 with62allocatedseconds/1H100/2CPU/8GiB on approved base; audit program27.544seconds. All40 source/final/early/action-variant GPU replay comparisons are bit-exact under recorded torch2.7.0,H100,deterministic/TF32-off/cuBLAS:4096:8/batch3 settings. Saved metric reductions/invariants passed unchanged1e-10 arithmetic criteria.

Original CPU parity did **not** pass:12feature-element violations remain across four tiny final snapshots at unchanged1e-5 absolute/relative tolerance. Global maximum absolute CPU/GPU error3.0517578125e-5; maximum aggregate MSE drift7.1629835396e-9. These are small metric changes but do not erase elementwise failure. Earlier failed CPU job24647607 is preserved and charged. Same-backend consistency plus small aggregate drift is conditional reproducibility, not universal reproducibility or an all-original-criteria pass.

## Observed scientific result

- Tiny recorded featureH1/persistence ratios .12946/.12092/.12496 for17/29/43 exceed the frozen.10 criterion; H3 ratios .08069/.07881/.07983 meet it. Proprio passes. Tiny gate fails for every seed atH1.
- Development recorded featureH1/persistence ratios1.09598/1.07614/1.05033 are worse than persistence, failing the.90 criterion. H3 ratios .91058/.89914/.85151 vary by seed;17fails. Proprio remains better than persistence. Development competence fails.
- Blind visualH1 is better for allthree seeds, while recorded proprio is better. VisualH3 signs vary. Joint action-information gate fails. Averaging seeds within each of four trajectories, blind-minus-recorded feature effect is-.01222879 atH1 (allfour trajectory effects negative),+.00772859 atH3 (mixed trajectories). Proprio effects are+.05498921 and+.17885943; allfour trajectory means favor recorded at both horizons. These descriptive paired effects are not significance claims or12independent evaluation units.
- Direct17/29 continuations improve tiny visual errors but worsen reused-development visualH1 **and H3** compared with their500-step source checkpoints. Recorded17 H1/H3 .28321/.53491→.31960/.58561; recorded29 .28314/.54022→.31381/.57825. Blind continuations also worsen development at both horizons. Therefore the tested duration extension did not repair competence. This supports considering fitting/generalization/readout/coverage limitations, not a universal capacity floor or proof that more optimization could never help. Seed43 is a fresh replication and must not be mislabeled as original-checkpoint continuation.

## Accounting

All failed training attempts, successful retries, failed CPU audit and finalGPUaudit are included. Round1 spend .131944444444GPUh/.278055555556CPUh inside .15/.40caps. Global spend .300555555556GPUh/.934166666667CPUh; remaining3.699444444444GPUh/11.065833333333CPUh, zero reservations. Archived scheduler receipts were inspected; no new scheduler query or job was performed by reviewer. Round1 may close with failed scientific prerequisites; unspent resource balance does not itself authorize scope expansion.

## One prioritized next hypothesis

Test one fixed train-only **anchored state-conditioned readout**, retaining frozen causal recorded/blind proprio forecasts, against the same renderer's explicitly labeled true-future-state diagnostic. A prospective difference-kernel formulation BKBᵀ for targetsΔz directly matches the anchored residual loss and avoids the earlier absolute-fit/anchor objective mismatch.108future difference labels use120unique training endpoint frames (tiny9/10); retain duplicate physical states and check coverage/state insufficiency. Freeze all kernel/ridge/numerical rules and separate tiny/full phase fits without tuning before evaluation. This is a conditional classical readout/coverage test, not unique causal decomposition or quantum evidence; the oracle is not a performance upper bound. Exact cost, immutable implementation and audit remain separately review-gated within the remaining two adaptive rounds.

Next review: frozen Round2 protocol/package, or a material correction to this evidence. No further Round1 training is recommended.
