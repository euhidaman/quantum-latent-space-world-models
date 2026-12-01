# Independent supporting saved-result verifier review

UTC: 2026-10-20T06:18:03.210055+00:00
Verdict: **REVISE** supporting verifier; existing diagnostic GPU package acceptance is unchanged.

Inspected the two exact files below, without executing models or changing code/results. No concrete CPU audit snapshot has yet been submitted for acceptance. Proposed request 120 seconds/one CPU/8 GiB costs 0.033333 CPU-hour, subject to accounted target success, fresh preflight, available nested/global budget and exact snapshot review.

Required corrections before audit submission:

1. Independently recompute the H0 error, dynamics-delta error, cross term and decomposition identity from the saved old-core tensors. The current verifier only recomputes H0/future MSE, leaving the central diagnostic decomposition dependent on producer assertions. Preserve and document the frozen producer's arithmetic semantics/tolerance; do not change scientific gates.
2. Verify old prediction parity against the six pinned previous metric JSON files and their hashes. Reading `previous_metric_parity.passed` is a runtime assertion, not an independent parity check. Also check exact six old-core arm/seed records, with no omissions/duplicates, against manifest references.
3. Require development variant keys exactly physical_zero/time_reversed, no variants on other phases, and exact feature/proprio keys for action deltas. Current loops permit missing/empty variant dictionaries and incomplete action-delta evidence to pass vacuously. Keep zero blind deltas and bit-exact saved blind prediction comparison.

Positive findings: path/ownership checks, source/output hashes, accounted-job and allocation binding, exact 21 tensor filenames, 14 fits/13,000 updates, train-stream reconstruction, initial parameter equality, state parameter digests, independent per-window/per-trajectory reductions, and rerun of frozen gate logic are useful. Producer and verifier both subtract after conversion to float64 for metrics, so the tight saved-metric tolerance has a concrete basis. Model instantiation is only for strict state loading and ordered parameter hashing; no forward/backward/optimizer work is performed. Declare that distinction explicitly rather than calling all checks model-free.

No new scientific hypothesis, experiment or tuning recommended. Next review is the corrected exact audit package after diagnostic completion/accounting, or a material change/result before the existing active-job review deadline 2026-10-20T06:39:21Z.

## SHA-256

- `maintrack_diagnostic_v1/verify_results.py`: `c244ef12b99d8f6b007a938e93117fc274b43a387afd5b91df19f8b03e8ebbe2`
- `maintrack_diagnostic_v1/build_result_audit.py`: `b5463ab00968c4f5d8aed1e3a5e70a85aa459fb3800ff3d99d70fe9fd8b80ea0`
