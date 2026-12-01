# Round3: raw image/state/action alignment — audited and independently accepted

Independent final result review: ../reviews/adaptive_round3_final_result_accept_20261020T083536Z.md (.json binds both reports). Reviewer comparison of327 analysis floats found maximum difference7.9581e-13. Acceptance concerns evidence integrity and closure, not scientific success.

## Execution and evidence

CPU producer24649938 completed22allocatedseconds; CPU audit24650337 completed19seconds, both1CPU/8GiB, zeroGPU. Roundtotal41CPU-seconds=.011388889CPUh. Producer runner7.0523s/RSS766288KiB; audit7.2262s/RSS703544KiB. Fresh approved-route preflights and exact review sidecars are in immutable run directories. Actual route for both:rrg-lajoiepy_cpu/cpubase_bycore_b1. Estimates were uncertain; no duplicate submission/cancellation. Audit request reduced from proposed180s to60s based on measured producer22s.

- Producer: runs/adaptive_r3_extract_20261020T081747Z_2ff332c3; manifest0cce1c3c76fcd52b18c22950d4bcc7c0c4e35391b397e571b1d3598f1d26236e; report70aa703957552a21c6ba359034e79a4d764a5c2b4deef29baae6049751ac4199.
- Audit: runs/adaptive_r3_audit_20261020T082805Z_e27ece2d; manifest9fce77e65d57eea3a538ee197599285163441e3d09d0beb71984118d6aaedd46; reportf58a90541737cd5e16cd3187fad73bea55be432a31f7b39a3f29e95d96325b1e.
- Compact observations1,598,951bytes, SHAbad68b92ff4e0a001c70e6ff379851269fbd7b14021d46a299f7ee45f7b7b97a, preserved on scratch and copied byte-for-byte to producer home run.

All16 previously used trajectories retained,12train/4development. No protected test or new asset. All four synthetic checks pass. Audit independently re-extracted raw observations, used marginal centroid reduction and a normal-equation calibration solve, and matched numerical summaries at frozen1e-8 tolerance. Equal-state pixel-statistic code is shared, not independently implemented. Raw member SHA/CRC and cached data integrity were verified; the entire1.668GBarchive was not rehashed. No encoder rerun, fitting of world-model weights, checkpoint change or data reindexing.

## Frozen results

No lag satisfies the prespecified offset-candidate conjunction. Lag means pairing state[t] with image[t+lag], t=1..48.

|Image lag|Same-state pairs with different raw images /2228|Development centroid-to-state MSE, episodes1119/1232/772/858|
|---|---:|---|
|-1|2081|15.2883 /11.8917 /140.7506 /27.2583|
|0|2076|18.8502 /12.0420 /155.5719 /29.3242|
|+1|2074|23.5956 /12.7091 /172.4154 /32.7290|

All affine designs rank3, condition407–411. Lag-1 has smaller development MSE than0 but nowhere the required10x reduction, and repeated-state pixel consistency still fails. This does not validate lag0 or prove a global impossibility of other temporal mappings. Pixelpairs are correlated observations; development evaluation units remain four trajectories; independence across trajectories is not established.

Among cached endpoint comparisons,61pairs have equal recorded states and different raw images. No identical-image pair has cached-feature discrepancy beyond1e-5 atol/rtol. Raw nonidentity rules out cache corruption alone as the explanation of those pairs; absence of flagged identical-image pairs does not verify every encoding or prove no cache bug elsewhere.

State-transition/action train-only affine error favors lag0 over±1 in all4development trajectories. Fixed gain2 coordinate equality fraction is0 at the frozen1e-5 threshold. These metrics include collisions; no automatic timing or action-scale correction follows.

## Interpretation and next hypothesis

Observed: the raw multimodal interface has unresolved same-position/visual discrepancies; simple±1offset repair is unsupported. This limits state-conditioned oracle/readout interpretation and makes further scaling premature. It does not show that the image/action prediction problem is impossible, explain all earlier training failures, or establish stochastic/calibrated uncertainty.

Source-supported: the pinned generator uses location+action; the evaluator uses location+2*action, with different collision updates. Provenance hypothesis only: state and visual streams may reflect different dynamics conventions. The archive exporter and exact configuration are not identified. No dataset-bug or unique-cause claim is justified yet. See ../adaptive_round3_v1/source_gain_evidence.json and ALIGNMENT_IDENTIFIABILITY_NOTE.md.

No quantum-inspired comparison was run because classical competence was not established. No quantum benefit, planning result or SOTA evidence follows. The adaptive programme's three decision rounds are exhausted. Recommended single next step is the initial-frame-calibrated gain/convention screen in NEXT_PROGRAMME_PROPOSAL.md,0GPU/.10CPUh inclusivecap, requiring new stage authorization and exact review; no fourth-round submission is made.
