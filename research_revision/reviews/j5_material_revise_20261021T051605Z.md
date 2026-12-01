# REVISE — J5 material implementation guards and audit completeness

UTC: 2026-10-21T05:16:05.168366+00:00

No numerical code executed. Exact inspected versions:

- PROTOCOL.md: `0103d5102e57605028dec81f319590b97f1b3fba900015d294e0071fdbfc7582`
- core.py: `b897a11f8ae0da0bda48a2e2fc85e89b2a27104e2d30d7080918dda3807313c0`
- reference.py: `c5fd3999c305437c12e2e4fe8f5fb8325fe19d0f1a96f638f399bd840c865133`
- evaluate.py: `23b8fcbb7a763aa04e4dd54dffbbdc29df9ccfb9eb73ca1abc1b0d316f89983f`
- audit.py: `1d5f83682d935a6ca2ce2f995164ee88b91606f2650ea97c7f686fee41321bfa`
- runtime.py: `1bc8b43faae28f9dd13b3c0f25dc3a24746085e7ecfe2ae12dc4a54a2ec8f229`
- build.py: `d54ffdf9b67dbc1787ecbc4289f40a9c75a22f96f30fac953c1d4bb640f35ca8`
- register.py: `fa31ece0f05378e84971d29951c9577c9c775de0354825001adf323e290ffbf7`

## Findings required before freezing

1. **Complete saved schema and fixture identity.** Audit checks ranks/physical size and finite cores but not exact dtype/shape for all arrays, law cores, initial parameters, references or readouts. The comparison helpers permit broadcasting. Twelve arbitrary groups and72 rows are not the exact prescribed Cartesian n/seed/history set, and action t/future h values are not fixed by the sequence assertion. Generate the exact expected records and core bonds/auxiliary sizes from the fixed histories/count-state widths; check exact metadata, shapes, FP64 types, finite values and unit masses before arithmetic. Include all28 sensor-law cores and metadata, and report key sets/boolean/size fields. A lower-rank alternative or omitted fixture must not silently meet only the aggregate count.

2. **Postwork target integrity.** audit.work calls target() only before loading. Call it again immediately before successful return so producer manifest, report, allocation/accounting, source and all referenced output hashes are revalidated after inspection. runtime.verify rehashes the auditor package, not its target output files.

3. **Numerical failure localization.** close/check must assert equal shapes and finite values before subtraction. Persist a named comparison context and maximum discrepancy before the potentially failing assertion, through the existing flush/fsync progress helper. Include fixture/history/state operation and check label. This is particularly important for expensive compact normalization/diagonal checks: a generic error number after a case marker otherwise forces another diagnostic allocation. Persist maximum errors for completeness/invariants as well as primary states, and ensure report checks do not accept NaN or an inconsistent claimed maximum.

4. **Timing scope.** dense_reference currently records only in-history step/condition calls; future predictions, prior construction, reference readouts, full-law checks and diagonal checks are omitted. Other arm timers also cover selected action/condition/readout calls rather than total work. Either add the omitted matched sections or label these exact subsets and report them separately; do not imply the fields are total mutually comparable implementation costs. This changes measurement clarity, not scientific thresholds.

## Substantive source assessment

The initial incoherent mixture, noise-index expansion, unique count-state path with auxiliary detection labels, probability-core summation over detection bits, gauge/sign operations and sequential normalization/readout agree with the accepted mathematical construction. The independent audit uses separate matrix transition and tensor contractions and does not import producer inference functions. Full n2 sensor cores are indeed saved; their separate replay is useful. Full n2/n3 diagonal and partial n4 marginal scope is maintained. No algebraic discrepancy found by inspection; that is not runtime correctness evidence.

Source work remains within the fixed finite no-fit design. The declared state/core limits and per-run100MiB output guard are plausible; sequential per-state diagnostics and the independent audit must still fit their actual120s/80s boundaries. Do not execute numeric tests on login to obtain acceptance. After the four corrections, freeze source for review, then exact evaluator package gate. No new experiment or additional budget recommended.
