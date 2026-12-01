# ACCEPT — corrected J6 material implementation for freezing

UTC: 2026-10-21T05:38:58.149587+00:00

- PROTOCOL.md: `7778e25ec01ada1bfe55fd4b406ff416bc6e5630ee9c9cce0613ab20e6836ddf`
- DERIVATION.md: `35a94224e3b52a88884adaa65d513d923b4d18fa3a8f079207d324227eaf4d48`
- reduction.py: `1456d2a4da7f3d472af5cd3013a157764e2b7b4cf48f76c69c83f1314d81c1df`
- inference.py: `b897a11f8ae0da0bda48a2e2fc85e89b2a27104e2d30d7080918dda3807313c0`
- reference.py: `c5fd3999c305437c12e2e4fe8f5fb8325fe19d0f1a96f638f399bd840c865133`
- independent.py: `47837de03bfc64750892aaf86f12d9c31d4042870251af53db4ade7b8691d1ee`
- evaluate.py: `54fed8fe6e4ad312c7aa6e8b722a58882162f3b3180e9b82b9859e3044a17909`
- audit.py: `199357ca23ea1346d27219dcf0ffad171162c61df95960a720daf84c3f6f7bca`
- runtime.py: `3b053cce22b6ae31a3fc2d9f45503bc13df8065538a3ec2921712f8f73a39f6c`
- build.py: `1735bee12d9ca71b7c148cf7d72891ee15dc1b8764ae68d0ebdc17408cde836d`
- register.py: `825fad6fd18c1dddd85d9f5c86cc52e51886c9bb729893971f2691be2ec956c7`

The two narrow findings in j6_material_revise_20261021T053730Z.md are resolved for these source hashes. Design053357Z remains unchanged; no numerical workload performed by reviewer.

Reduction now records and prebounds the explicit SVD input/thinU/singular-value/Vh/scaled-factor, diagnostic Gram, input/output core arrays and a conservative algebraic per-core working ledger, with actual SVD array sizes checked. Auditor independently reconstructs those sizes and verifies maxima. Keep this scoped to the named per-core arrays: it is not measured process/loop peak memory, does not include all accumulated saved cores or arbitrary cross-iteration Python lifetimes, and excludes opaque library workspace. ProcessRSS and actual serialized outputs remain the operational evidence. No memory-efficiency claim is accepted from the ledger alone.

The timer explicitly covers copy/SVD refactorization and excludes subsequent Gram diagnostics; runner/allocation covers the work. Manifest output declaration now correctly names states, extras and timings. Fixed source bounds remain comfortably small for the proposed4GiB job; this is not permission for growth beyond the frozen fixtures.

Per-x thin-SVD factor layout and fixed skip preserve the local Gram within1e-10 without a singular threshold. Independent action/count loops reconstruct each saved PRE from the prior POST, and local-Gram/skip/schema checks and dense references verify the declared outputs. Full-density-changing, rank-deficient, gauge and fresh causal fixtures are retained. The fixed five-repetition cyclic readout order and raw timing records support only exploratory matched readout comparisons. No library gauge-vector equality is required.

Freeze/register this source, then obtain exact evaluator-package review. Proposed120s oneCPU4GiB/80s guard and separately gated120s audit remain inside0GPU/.10CPUh inclusive stage. No lossy truncation, learner, new data, extra comparison or automatic retry. A passed fixture would show exact redundancy removal for this observable model, not superior world-model inference.
