# ACCEPT — independently validated negative J7 result

UTC 20261021T070827Z. Accept the completed fixed comparison and its negative primary disposition for closure. This is not acceptance of practical tensor benefit, a family-level rejection or a new experiment.

## Provenance and independent verification

Producer24730878: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_recurrent_compression_evaluate_20261021T064541Z_b9be63c0`, report `5bedbdffdb791191674a02718a386f38e10a320c6cbae508bf0d2a209a403bbc`, manifest `dab0960ee99e13bfd11f8b2feebfb412e2372ba8f7e932887a6e46450726dde1`. Audit24731593: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_recurrent_compression_audit_20261021T065814Z_f00013b6`, report `8cd76f07275efde136b7e2c3452ca8eca0655e5faa7b8a2eaa1b28029e2b8923`, manifest `29e23acbce2f1a9bab5a233c4d785c7518cdde178a7150d5f27874cef528c183`.

At readiness I independently streamed and verified all387 producer output hashes and exact192 case identities. At this final review I rehashed all35 producer and36 audit source files, both reports, and all3 audit outputs including descriptive_costs.json; all match. Read terminal allocation/accounting bindings and completion logs. The costed independent audit replays all192cases/59,520operations, including causal PRE-from-audited-POST recurrence, selected-subspace checks, mixture laws, full probability/query reductions, failures and primary bootstrap. Maximum normalized error2.19824158875781e-14 is below frozen1e-10. No arm/case support failures or missing scientific suffixes were reported. This reviewer performed no model/replay computation.

Both terminal jobs COMPLETED0:0 on approved CPU base route,1CPU/4GiB/noGPU: producer270seconds, audit303seconds. Including failed profile22seconds and successful retry19seconds gives614CPU seconds=.170555556CPUh,0GPU. Global spent.431111111GPUh/2.333055556CPUh; remaining3.568888889GPUh/9.666944444CPUh, no active/reserved jobs. Original profile resource gate remains false; the separately reviewed1.30CPUh revision did not change scientific gates. Producer/auditor runners245.62/298.23s and peakRSS168508/257484KiB. Producer saved3.746GB before report; audit compact output16.43MB. Storage/trace overhead is not retained filter state.

## Scientific result

Primary n4 mean future joint-occupancy TV:

| Arm | Mean TV | Mean history TV | Mean retained history numeric bytes |
|---|---:|---:|---:|
| Exact dense |0|0|10,368|
| Purified rank2 |.097405956|.216308396|1,872|
| Positive mixture M9 |.025757929|.065552435|1,645.31|
| Purified rank4 |.056546055|.127294942|24,279.38|
| Positive mixture M130 |.000510644|.001183566|13,383.59|

Primary purified2-minus-mixture2 difference +.071648027, paired16-seed-block bootstrap95 interval[+.054835142,+.091371012]; the required improvement criterion is FALSE. All16 paired seed means are worse: range+.030046309 to+.171016648, seedSD.038008817. All four condition means are worse. At horizons1/2/4 the purified2 means are.136917/.100388/.054913 versus mixture2 .038472/.025414/.013387. This is consistent negative evidence within this reused development task, not confirmatory population significance. Rank4 is context and cannot rescue the primary.

The same directional mean comparison holds at n2 and n3. Rank4 reduces purified error, but the higher-capacity mixture is much more accurate here. Actual retained bytes are not equal despite matched safe caps; the mixture adapts component count. Dense exact inference is a serious small-task control: purified rank4's mean state payload already exceeds the dense n4 state, so these dimensions demonstrate no retained-memory advantage for that arm. Numeric state tables exclude metadata, shared arrays, transient workspace and saved traces. No equal-expressivity or asymptotic-efficiency conclusion follows.

## Measured cost scope

For n4, mean instrumented history action/sensor, forecast action and readout times in milliseconds:

| Arm | History action | Observed sensor | Forecast action | Readout |
|---|---:|---:|---:|---:|
| Exact |.0570|.1198|.0549|.00923|
| Purified2 |5.392|7.266|5.508|1.000|
| Mixture2 |.1277|.3675|.1210|.6545|
| Purified4 |6.145|12.393|6.365|1.181|
| Mixture4 |.1419|.6328|.1387|.6890|

Across the64 n4 cases, nonoverlapping internal update sums/readout sums are purified2 23.313/1.536s, mixture2 .708/1.005s, purified4 30.431/1.815s, mixture4 .996/1.058s, exact .278/.0142s. These timing intervals include method-specific checks/copies/Gram work; they exclude much shared loading, diagnostics, serialization and process overhead. They are not matched optimized whole-filter benchmarks or independent timing trials. Allocation totals remain the authoritative compute cost. No observed speed advantage is supported.

Mean local evaluated purified bounds .141920(rank2)/.120114(rank4), both median0, are conservative local rounding bounds over recorded events. They are not actual local TV errors, additive global filtering bounds or evidence that every step loses information. Conditioning can amplify previous error; state and future-query TV are different quantities. Tiny negative omitted-mass values at machine precision elsewhere are roundoff within the frozen audit tolerance, not physical negative mixture mass.

## Interpretation and one next question

Close the fixed J7 recipe negative. It has no gradient optimizer, so insufficient gradient training cannot explain this run. It does not distinguish all representation choices, truncation objectives, causal conditioning effects or larger tasks. The on-site SVD-factor→PSD-root coordinate change preserves inter-site spectra and is not an exact-arithmetic rescue mechanism. Known classical implementations do not veto useful adaptations, but no practical quantum-inspired benefit has emerged from this comparison.

One potentially decision-changing next question is a **bounded saved-own-input representative diagnostic**, not another recurrent fit: on a prospectively fixed balanced set of normalized pre-rounding own-state inputs, compare the current LP2 truncation with TT-SVD of global sqrt(q) at amplitude rank4 and a direct-probability rank4 approximation with declared clipping. Use identical q and common future-query operators, preserving errors to q separately from errors already present versus the exact historical reference. Select states by frozen identity/time rules across all16blocks/conditions, never largest observed errors. Include exact q as the local reference and no new inference data or exact-posterior resets.

For uniform caps and physical dimension6, LP bond r with auxiliary<=LR has safe scalar count12r²+6(n−2)r⁴, equal to the raw pure-TT cap at R=r². Thus LP2 versus pure rank4 can match an upper payload cap; actual storage, expressivity and computational cost still differ. Root rank4 probabilities can require direct-probability rank16, so the direct4 context is a storage comparison, not equal representational capacity. Root(q) construction is exponential and may change full rho; it is neither a full-density gauge nor a deployable compact algorithm. A positive local result would justify asking about an efficient re-purification procedure; a negative one closes only that specific root/TT-SVD construction. It cannot retrospectively rescue J7 or prove a family limit.

This is a conditional design recommendation only. Before selecting it, freeze the matched-input extraction, fixed representative algorithms, practical effect criterion and a small measured CPU-only cost envelope (a proposed inclusive cap no greater than.10CPUh would require its own feasibility/exact review). If it cannot affect whether an efficient compression method is pursued, omit it and prioritize the already-identified common visual likelihood/reference contract. No extra scalar training, rank/gauge sweep or larger integration job is approved here.
