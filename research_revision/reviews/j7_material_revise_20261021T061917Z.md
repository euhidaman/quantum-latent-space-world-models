# REVISE — J7 material implementation before freezing

UTC: 2026-10-21T06:19:17.716171+00:00

- audit.py: `ed24436c528c1c227cec7869ea0a70b84a7afd5d41901035a0aa926f542fde1d`
- audit_case.py: `c4cc975b7bd8b622957a9162c145c2e87db2e4c3785d8b8442da1299df737144`
- build.py: `af4eea452fce827b083fb761fbb5451c24cb4afce867eef194a7fe733cdbbbc3`
- data.py: `ee672dbd13a03d0a202ad2d36587d6de26b9c926967618278411c71439cbceea`
- evaluate.py: `ef86967af3a1b1ac0f15b53075de77ebe816f85f5528a2db826f002a251eb93d`
- exact_reduction.py: `1456d2a4da7f3d472af5cd3013a157764e2b7b4cf48f76c69c83f1314d81c1df`
- experiment.py: `a15c8adba760d5e8e325c0b5460a19b14745788d96dc7545274132a97ac48ba2`
- j3_reference.py: `36bd8f8f2ec714719896368fc6c5362cc41eb47f07280253a81a244dcf31e3de`
- mixture.py: `34cba44f34b03c9d5fd33309759054b1cd1d8ba26e438733e024bfec8af7b2b5`
- profile.py: `96b20696d006cf6f3fdbf1050d03d80ce5b939292aaaf6c0a73bc990e745c5a7`
- records.py: `b83f6affa86b2dffaefc406cc925470e1fa1a341eb65da6f66e29e943e96c84b`
- register.py: `60c48f1473d8d0b308ab6970ee69378559463084252305f927cc3ddd0b8c59f0`
- runtime.py: `baaab302d312172663a230708f532093949f573b7b4db2f4ec3340073b2a2180`
- tensor.py: `222cba7b15cad29e02732ca674f20d4872397dbf7cb35c22d7ac2e6b7402da80`
- tensor_inference.py: `de70a559ce509bd19955f967d060da5b46d436eac0c9ecc2c608dc8e39fe5c0d`
- verify.py: `e1624a0560dfae52e2174e6df257e26c95f5c413914574ccf6c06c11d0650b56`
- PROTOCOL.md: `80abd2fe94a61dafb976ee544327e2ebac5ecb7eb8b03d2749736ecfe07254f8`

## Assessment

The core recipe follows the accepted design: normalized observed update, exact auxiliary reduction, canonical QR/SVD rounding and renormalization, post-reduction; fixed rank and owned causal state; future branches copied; positive mixture branch enumeration/coalescing/pruning without reference resets. Selected SVD subspaces are independently checked via orthogonality, singular equations, spectral mass and reconstructed output instead of basis equality. Exact/model likelihood definitions and fixed primary reductions are coherent. No numerical run was performed by reviewer. The findings below are correctness/admission protections, not a request for another scientific arm or a novelty barrier.

## Required corrections

1. **Bind every loaded case identity and complete schemas.** In audit.py the case_files item is checked against (n,seed,condition), but loaded meta is not checked against that item. audit_case trusts meta identifiers. Duplicate valid saved cases renamed under different items could therefore pass the per-case audit and enter aggregates more than once. Assert exact metadata identity before any audit, and the exact192 identity set/order in aggregate helpers. Complete the input and output schemas: exact J3 keys/shapes/dtypes/finite probability normalization/count ranges for every consumed array; exact state kind, number of cores, endpoint/bond/physical/auxiliary dimensions, FP64, mixture weight/site mass and nonnegativity; exact used NPZ/state keys (no ignored extra or missing arrays). Preserve support-failed-case schema explicitly. Also independently check per-operation auxiliary diagnostic shapes/skip/Gram and named-array byte ledgers, and trace/worktime counts, rather than ignoring these reported fields.

2. **Complete resource admission, including I/O.** profile.save_reload stops its serialization timer before reading NPZ/JSON; auditor timings begin after reloading. Final complete file/source/output hashing, summary/bootstrap serialization and report work are not explicitly added. Natural-case serialization[n] is used even when structural maxima drive a much larger projected trace/output volume. Thus current claimed whole-workload audit/I/O surrogate is incomplete. Measure read+parse+write+hash paths on the relevant large saved fixtures, project actual predicted bytes/container counts, include final rehashes and aggregation/report overhead separately, and preserve producer versus audit estimates. Keep predeclared2x margins and measured smaller requests; if complete plan fails admission, stop as specified. No silent cap increase or partial-profile admission.

3. **Make the active memory bound true or explicitly narrow it.** Trace.total limits only stored numeric copies to512MiB. During profile, original trace and reloaded arrays coexist; tensors, QR/SVD inputs/outputs, expanded exact updates, coalescing dictionaries and JSON metadata are additional. Some numerical intermediates are checked only after allocation or not tracked together. This is not the protocol's active-per-case512MiB pre-allocation bound. Add conservative live named-array accounting/checks before the large contractions/copies/loads, including coexistence, or prospectively revise that text to its actual retained-trace guarantee plus a separately justified total bound below4GiB. Record largest explicit array, retained trace and processRSS separately. Small current shapes do not justify calling a partial ledger a measured peak.

4. **Persist numerical failure context before assertion.** Independent verify.close currently raises only (error,scale) and several tensor/QR/SVD/Gram checks assert without durable operation identity. Profile saves structural data only after the whole fixture sequence; a failed assertion can again leave no failing input identity or component maximum. Log and fsync current case/arm/phase/step/site/component plus finite/shape/error/tolerance context before numeric assertions, with bounded progress size. This should support diagnosis without changing tolerance or paying to rediscover which gate failed. Preserve current fail-fast unexpected-correctness behavior and per-case scientific support-failure distinction.

## Other observations

Data/runtime target hashes and scheduler bindings are structurally sound; reviewed guards remain external package gates. Profile source reuses producer algorithms but independent verifier does not import them, as intended. Binding all Python/protocol bytes from passed profile to later stages is appropriate. Approximation-induced actual zero likelihood is distinguished by independent decoded mass; nonfinite/otherwise inconsistent failures stop rather than being relabeled. The fixed seed-block primary and rank4 context remain intact.

The output projection may legitimately block the1GiB cap; do not run the comparison on a partial set. A pre-execution output-cap revision with explicit quota/live-memory/I/O costs could be reviewed separately, but this review neither selects nor requires it. No new experiment, rank, ordering, condition or data request is recommended. Resolve the above and resubmit stable material sources for acceptance before registration/freeze.
