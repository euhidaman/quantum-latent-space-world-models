# Independent adaptive coordinator and head implementation review

UTC: 2026-10-20T06:48:21.649783+00:00
Verdict: **REVISE before exact submission acceptance.** No ACCEPT sidecar issued. Protocol acceptance and new user authority remain intact; this is implementation review.

Read the archived adaptive authorization and registry. Head0GPU/.066666667CPU inclusive cap and at most three subsequent decision rounds stay inside the unchanged original4/12budget. New parallel ceilings do not relax scope, accounting, failed-gate preservation or reviewer control.

## Required corrections

1. **Coordinator authorization enforcement.** Current admission accepts any existing milestone whose name starts adaptive_, with no registry or round/dependency check. Enforce the registered head plus at most three properly recorded rounds, or restrict this reviewed version to adaptive_head_v1 until exact round support is separately accepted. Do not treat a mutable milestone name as scientific authorization. Ensure fit/audit stages have exact expected request and prerequisite roles; unknown stage is a failure.
2. **Persistence metric bug.** run.py passes baseline proprio to metrics for every mode, including persistence. Persistence proprio must instead repeat initial_proprio across horizons. Recompute it independently in the audit. Fixing this prospective code is not changing earlier experiment metrics.
3. **Fit evidence schema.** Require exactly three pinned assets in declared order/roles and exactly seeds17/29, checkpoint row metadata and input/target shapes/keys. zip silently tolerates missing assets. Keep CPU-versus-savedGPU tolerance distinct from same-device capture/proprio/integrity bit equality. Report finite diagnostics and denominator handling.
4. **Audit provenance and permissions.** Add resolved owned target/output/asset paths and network/tensor-open restrictions; consume and verify audit_manifest_sha256, source report gate hash, exact source files/assets, terminal/accounted target allocation/job/run binding. Require exactly two seed records and two expected tensor artifacts; no truncating zip or empty loop can pass. Preserve failure report with captured exception in exclusive own output.
5. **Audit all claimed arithmetic and parameter bindings.** Bind original_model to original pinned checkpoint; recompute original/FP32/oracle/persistence feature and proprio metrics at all declared aggregation levels and fractional improvement. Verify saved oracle equals design@coefficients plus initial features; refit visual weight/bias equals cast coefficients, not merely some replay-consistent state. Verify singular spectrum/cutoff/retained rank, projection/normal residual and per-model parity/invariance. The current 'all_metrics_recomputed' overclaims omissions. Keep original-vs-refit nonvisual equality and actual forward replay.
6. **Coordinator tests and ledger durability.** Existing eight-process test is a useful real race over locked admission/save, not an end-to-end simultaneous sbatch test. Add targeted mock tests for duplicate run, closed/unknown scope/stage, exhausted head/global/closure budget, missing/mismatched ACCEPT sidecar, queue/accounting uncertainty and ambiguous submission reservation retention. No real scheduler mutation in tests. Reconciliation shares the same flock; retain that. Use the same durable file+rename+directory-fsync commit discipline for reconciliation before enabling parallel writers.

## Sound parts retained

Conservative counting of all reserved jobs against simultaneous running-resource ceilings is safe and intentionally admits fewer than six queued jobs. Durable reservation precedes sbatch, timeouts retain it, nonblocking flock avoids concurrent submission mutation, queue is checked twice, exact reviewer-sidecar manifest binding is required, routes/resources/whole-minute walltime are constrained and global/nested accounting is reused. Supported allocation validation remains mandatory before compute. Fit causal hidden capture, FP64 residual target, common affine design and frozen nonvisual state are scientifically appropriate; conditional/head-only interpretation remains necessary.

These fixes need no user reconfirmation and no model/data download. Preserve any previously built snapshot; create a new exact package after corrections. The parent may proceed with independent implementation/research, but no executable ACCEPT or budget reservation follows from this review. One scientific hypothesis remains conditional affine-head suboptimality; no additional round is selected before this stage's reviewed result.

Next review: corrected coordinator/tests and exact immutable fit package, then dependent audit package after accounted result. No reviewer jobs, training, model arithmetic, agents or source/budget/output changes occurred.

## Exact inspected hashes

- `scripts/adaptive_coordinator.py`: `a97a6cbafb613593040c5ef51360f8118c35022e27348da3eca43935a84e7159`
- `scripts/test_adaptive_coordinator.py`: `759728d8cc5a735aeec4c62ab32b08464ef5f7fc28874f4d2e24e9ba6de8801b`
- `scripts/reconcile_pilot.py`: `6f85161dbcd074e3280b5fd401b8b5827ef7590219096865348a9b691264db86`
- `adaptive_head_v1/run.py`: `323d62012c39863c27f40273a72d40a3cb623798142b0d72271db613fa1ab86e`
- `adaptive_head_v1/audit.py`: `1669acc8cd10df876c23713b58c831f03ab4eb4949b83c39b6d8cce50ce83096`
- `adaptive_head_v1/build.py`: `c803ba0336974105c0d34ce1e71106850943241d288bf3050f26ec824f5ce7f5`
- `adaptive_head_v1/PROTOCOL.md`: `b5a1165abbd5289cd4423a6644b8d2900fa06fc918be3372d486701d95387a33`
- `archive/adaptive_authorization_20261020T064319Z/authorization.md`: `591d2dd4830b21bf6f4ac5d1a02549faa39b9d76be33656d600966953d895a19`
- `adaptive_feasibility_v1/registry.json`: `6968b2ff9bb35ce754de1dce6e5f299423ff1a736ffb3cef1de5d149de5b7beb`
