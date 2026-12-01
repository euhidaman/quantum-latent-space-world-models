# J6: exact observable-preserving auxiliary reduction

Prospective21October2026, after final J5 ACCEPT052647Z. Single correctness/profile check of the reviewed per-physical-label Kraus reduction; no fitting, lossy truncation, new task/data or quantum-superiority criterion. Nested cap0GPU/.10CPUh,120s1CPU4GiB evaluator plus120s independent audit, at most120s remaining for diagnosed reviewed failure. No automatic retry. Existing cumulative spending and closure reserves remain.

## Fixed question and alternatives

Can exact per-label Gram refactorization remove the redundant auxiliary labels observed in J5, while preserving all declared causal probability outputs, and what costs remain relative to the unchanged classical representation? Mathematical preservation is established in DERIVATION.md; this experiment tests implementation, achieved bytes and SVD/contraction overhead. A speedup is not assumed. It does not test novel channel theory, learned prediction or superiority over classical filtering.

## Inputs and intervention

Bind the accepted J5evaluator manifest/report/arrays and audit report by hash. Use all72 saved fixture identities (n2/3/4, seeds71011/71013, H1/H2) in their fixed sequence. Initial purified cores come from the saved initial state only. Reexecute the same declared action/count operations on the NEW arm's own prior, followed immediately by local reduction at every initial/action/conditioning/future-action state. Never replace a later state with archived reference cores or density. The copied J5action/sensor/readout code stays byte-identical under inference.py. Saved source outputs serve as verification/control only, never a rollout input beyond initialization.

For each core[L,6,k,R], if k<=L*R, skip reduction and copy it exactly. This skip is fixed before execution. Otherwise for each x perform reduced SVD of M_x[k,L*R] and set N_x=S_x Vh_x, keeping all min(k,L*R) singular values including zeros; reshape back to[L,6,L*R,R]. No numerical-rank cutoff, optimizer, inverse small singular values or dense physical expansion. Save every PRE and POST core, shapes, Gram residual and elapsed reduction time. Pre/post local Grams must agree within FP64absolute1e-10, finite/equal shapes mandatory. Post k<=min(pre k,L*R), bonds unchanged, output normalized/nonnegative within1e-10. No singular-vector sign comparison.

Compare final count readouts for cells0/2 and all states to J5saved classical/reference outputs; n2/n3 full diagonal probabilities also checked. n4 remains a partial global readout test, while per-core Gram equality is an exact-algebra certificate for the reduction itself independent of environment. Same1e-10 thresholds as J5. Preservation of full rho is explicitly NOT required.

## Fixed supplementary fixtures

1. Two-core real tensor with bond2 and auxiliary7 at each site, RNG72011 standard-normal entries. Set the first physical slice of core0 to zero and make its second bond column equal the first for every physical slice (rank-deficient Gram). Normalize by compact norm. Compare full n2 diagonal before/after reduction. Repeat after applying bond gauge diag(-1,2) to core0 and its inverse to core1. No physical information changes under the bond gauge; independently chosen auxiliary refactorizations need not have equal cores.
2. One-site six-outcome factor with A[0,0,0,0]=sqrt(.4), A[0,1,1,0]=sqrt(.6), all else zero. Reduction must preserve the diagonal and normalization within1e-10 while full-density Frobenius difference exceeds1e-8. Its sign convention is irrelevant; no prescribed offdiagonal sign.
3. Fresh causal branch from saved n2/seed71011 initial mixture: action[1,-1], observed counts(0,1,0,0,0,0), then future action[1,0] with no sensor. Insert reduction after each operation. Independent dense law verifies full n2 diagonal/normalizers and query outputs; never feed reference into recurrence.

These fixtures address zero/rank-deficient slices, physical-label dependence, gauges and continued causal composition. They are correctness cases, not statistical replications or performance tasks.

## Cost and profile

All retained and pre-reduction cores in the original72paths are no larger than J5's approved31104-entry/1MiBstate limits: fixed ranks, and auxiliary sizes cannot increase under reduction. Largest SVD input from the original declared paths is at most k*L*R entries with paired J5shape bounds; new local factor never exceeds old bytes. Special n2fixtures are smaller. No explicit full r^4 transfer in inference. Gram diagnostics may form at most96x96 matrices (n4middle bonds8x12), with preallocation bounded64MiB; SVD-library workspace is additionally covered by RSS. Output cap100MiB includes allpre/post cores, metrics and independent audit data. Recent own scratch quota9536MiB/1024GiB leaves ample room; record fresh check before significant writes.

Record core bytes for online reduced arm, archived unreduced J5 arm and archived classical control at every aligned state, with all ranks/auxiliary sizes and no omission of growing observation bonds. Record reduction, action/sensor and readout time separately; runner/allocation include all work.

For readout-only timing, use the same saved aligned72states in one job: one warm-up per state/arm, then five repetitions alternating the three-arm order by repetition (online-reduced, archived-unreduced, archived-classical). Time only the two declared cell-count queries; preserve raw timings by state/repetition/arm. These are exploratory timings, not a total recurrence benchmark or statistically independent biological trajectories. Do not compare historical J5time to a new timing as if matched. All SVD/action/update costs remain separately visible. No minimum speedup or saving is a pass criterion; no effect threshold selected after results.

## Independent audit and decisions

Auditor must not import the reduction implementation. Verify exact fixture/schema/source identities, all local pre/post Grams by independent contractions, auxiliary bounds/skip identity, every saved count query, n2/n3 full probability checks, supplementary gauge/zero/full-density/fresh-branch results, normalization, finite profiling values and arithmetic byte summaries. Rehash producer artifacts after replay. Source action/sensor code identity to accepted J5 is a prerequisite; do not claim independent numerical full n4joint certification. Failures persist named contexts and unchanged thresholds.

Success establishes an exact implemented removal of redundant local auxiliary storage for this observable model. It does NOT control bond growth or prove a useful compressed predictor. If costs remain poor relative to classical inference, state so. Any subsequent lossy compression/learning comparison needs a separately frozen scientifically justified algorithm and strong positive classical controls; no automated sweep or mandatory scale-up follows. The unchanged J4failed primary and F3failed numerical gate remain preserved.
