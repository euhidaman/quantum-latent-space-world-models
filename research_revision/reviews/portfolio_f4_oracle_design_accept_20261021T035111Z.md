# F4 coefficient diagnostic: corrected design acceptance

UTC: 2026-10-21T03:51:11.309106+00:00

**Verdict: ACCEPT design for implementation, not numerical execution.** Protocol SHA256 `94506ac23f9b32154e37991a01b2c85d0c1179d337ef0630346f3ee6216c86b0`.

Both requested definitions are now explicit. Finalstart selection is per-input argmin of four-query composite TRAIN objective with fixed projection/zero/jitter tie order, and the same selected coefficients determine every metric. The existing six evaluation-query plans are scored on the same TRAIN inputs without calibration/development-array access, start selection or primary-threshold change.

The64posteriors/16trajectory units, both families atK3/K6, three starts/1000fixed independent-row updates, learned K3 anchors, projection controls and exact zero-padding witness provide the scoped attainable-error diagnostic. It yields constructive feasible upper bounds, not a proof of global optimality, family capacity or deployed recurrence. Any failures and per-start/trajectory exceptions remain visible.

Resource authority is unchanged: proposed0.20CPUh inclusive/0GPU, profile before concrete fit request, no silent split/shortening, no automatic retry or new assets. Implementation must cover both query sets and all serialization/audit costs in admission. Original F3 numerical failure remains immutable and cannot be converted to success by this design.

Next review: material source and exact CPU correctness/profile package. No execution sidecar is issued by this design verdict.
