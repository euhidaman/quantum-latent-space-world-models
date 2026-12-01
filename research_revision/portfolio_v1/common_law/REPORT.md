# F10 common-law correctness and profile — completed and independently accepted

All nine fixed fixtures completed. Initial predictions match the declared
same two-state HMM for observed and missing histories. Both the predeclared
first-order escape screen and the separate25-update escape flag pass in every
family/seed. This establishes usable initialized interfaces, not useful
prediction or a quantum-inspired advantage.

| Family | Seed | Projected derivative norm (eps5e-5) | Final Hankel sigma3/sigma1 | Mean timed step, ms |
|---|---:|---:|---:|---:|
| complex4 | 17 | 0.0007486463 | 0.05399042 | 18.670 |
| real6 | 17 | 0.0008710284 | 0.05977353 | 19.660 |
| classical8 | 17 | 1.010862e-05 | 5.978828e-06 | 7.558 |
| complex4 | 29 | 0.000662504 | 0.0574144 | 18.825 |
| real6 | 29 | 0.001487055 | 0.0730317 | 20.874 |
| classical8 | 29 | 5.778516e-06 | 2.178982e-06 | 7.733 |
| complex4 | 43 | 0.0007291601 | 0.04089748 | 17.481 |
| real6 | 43 | 0.0007663437 | 0.06074661 | 19.933 |
| classical8 | 43 | 8.620609e-06 | 6.042494e-05 | 7.942 |

The initial word matrices satisfy the rank-two/gap checks. These derivatives
are with respect to a unit direction in each family's raw parameterization;
their magnitudes are not coordinate-invariant measures of expressivity.
Matching the complete initial observable law leaves different hidden states,
gradient conditioning and optimization. The much smaller classical derivative
response must not be hidden or called equivalent optimization.

Only the first32 training trajectories were used. No development score,
checkpoint selection, protected evaluation or new asset was used. All225
fixture updates, source files, initial/final parameters, directions, finite
differences, losses, gradients, timing traces, Adam/RNG states and predictions
are preserved. The fixed word probabilities are interface probes, not a new
training dataset.

## Verification and cost

The dependent audit reconstructs seeded initials exactly, independently
propagates probabilities in NumPy, rebuilds both perturbations and fixed null
projectors, and checks independent directional NLL differences against the
producer's attributed autograd result. It also verifies the first loss,
all25-step optimizer settings, complete masked realification, causal prefixes,
missing-label invariance, final word matrices and raw parameter counts.
Maximum independent final replay discrepancy2.77556e-16. Initial gradient
finite-difference discrepancy is at most1.814e-11. All16 producer sources,
one data reference and19 outputs were rehashed after completion; audit
sources/references also match.

Producer24668532: COMPLETED0:0,33 allocated CPU seconds,19.133062 runner
seconds,583320KiB peakRSS. Audit24668719: COMPLETED0:0,27 allocated CPU
seconds,4.880899 runner seconds,479940KiB peakRSS. Both oneCPU8GiB, zeroGPU,
approved route, no failure/retry. Total60CPU seconds=0.016666667CPU core-hours.
The CPU timings describe small fixed fixtures on their allocated host, not
universal hardware or learning performance.

Raw parameters are800/900/776 for complex4/real6/classical8; state DOF15/20/7,
dense state bytes256/288/64 and operator bytes6144/6912/6144. The corrected
RESOURCE_COUNTS.md distinguishes normalized parameter counts from known
gauges and observable-law identifiability. No dense state-memory saving is
established by the density representation.

Producer report SHA921265cbe01cc2b249de78e6c6084a828f2ab8665c380e7ab286d865fc26a185;
manifest50699d76c4437e6e4372c6cfc9497d079dc663b3639cffff93f580de1482d2ad.
[Producer](../../runs/portfolio_common_law_produce_20261020T142651Z_0af6317f/report.json).
Audit report SHA8cc52930c0ff606e51a53d32ce749747f55bf0ff3b6dba29833bce3d8ab2f30f;
manifestc25e4599bc86e64e8bd54eb782db9a215fb2f3ed4307e2de9fe62187aa2d3ade.
[Audit](../../runs/portfolio_common_law_audit_20261020T142947Z_272f57f0/report.json).
Protocol722aa5f078694efb2be42102fd085b69a3e788cea96f3425b2620a1a43e9bb0b.

## Next dependency

[Final interpretation ACCEPT](../../reviews/portfolio_common_law_final_result_accept_20261020T143708Z.md) is recorded. F11 is a conditional fixed500-update
EM check from these exact initial classical states, with the existing
competence gate. If that comparator fails, this fixed initialization candidate
closes without a favorable density comparison or an initialization sweep.
Only after audited classical competence would a separately frozen paired
learning package be considered. No density performance result exists here.
