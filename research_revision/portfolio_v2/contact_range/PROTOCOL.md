# J2b: contact-range compression diagnostic

Prospective 20 October 2026; a new regime question, not extension of F12 or refitting J2a. J2a has tiny rank-four forecast KL and only small rank-two errors; optimizing those errors is not presently informative. Its local contact/sensor graph may create unusually easy cuts for the fixed tensor ordering.

## Question and competing explanation

Does changing only the interaction/sensor contact graph from a line to all pairs create meaningful approximation error for fixed-rank positive tensor beliefs? Competing explanation: both root and direct tensors benefit mainly from favorable ordering/local correlations, so J2a says little about more distributed dependencies. This is a known-dynamics, classical-process regime diagnostic, not a novelty, learning or visual-performance test.

## Process, matching and independent units

Reuse J2a prior, CNOT probability .8, independent bit-flip .03, sensor error .1, 24 filter steps, 28 supplied actions, gap masks 0 or 8 (steps8..15), and horizon1/4 forecasts at origins8..19. Sizes4,8,12. Graph line has ordered edges(i,i+1). Graph complete has edges(i,j) for all i<j, in lexicographic order. An action selects an edge uniformly, followed by the same classical stochastic target-XOR and independent flips. Sensor alternates control-bit and edge parity exactly as before. Thus contact range jointly changes the action and sensing edge, a declared inseparable contact definition; it does not isolate transition range from sensing range.

Seeds1801,3001,4401, four episodes per size/graph. Same generation seed and initial/prior/noise random streams across graph conditions where possible, but each graph's edge mapping differs; masks remain strictly paired within graph. Treat12 underlying trajectories per size/graph as units and retain seed summaries; graph comparisons are descriptively paired by seed/episode, not independent replication of the same realized states. Total144 mask-cases,72 underlying graph-specific trajectories. Fixed24-step histories mean fewer expected observations/interactions per variable as n grows; cross-size curves therefore describe this exposure regime, not a clean asymptotic scaling law. Within-size graph comparisons hold exposure length fixed. No protected data, no external assets. Existing J2a trajectories remain exploratory history and are not included as fresh evidence.

All arms receive only available past sensor values and supplied actions, same known prior/transition. Oracle and hidden state are evaluation-only; every approximate filter recurs from its own previous belief. Future sensors never enter filtering or forecasting.

## Arms and metrics

Unchanged exact Bayes, root TT-SVD ranks2/4, signed-direct TT-SVD ranks2/4 with recorded clip/renormalization, product projection, bootstrap128/512. Same code paths and resource reporting as J2a; no optimizer/training/tuning. Fixed tensor order0..n−1 in both graphs. Uniform unordered contact selection is invariant to relabeling; its oriented i<j control-to-target action law and nonuniform prior are not. No best-order search.

Primary: oracle predictive KL averaged over ALL unordered outcome pairs i<j, horizons1/4 and origins8..19. This prospective evaluation differs from J2a to exercise long-range dependencies; compare graphs within J2b, not numerical aggregate scores across experiments. It still does not prove predictive sufficiency for higher-order or temporal outcomes. Secondary: the old adjacent-plus-(0,n−1) query subset, fixed(0,n−1) pair, and the edge acted at the forecast origin t (the same physical pair scored at t+1 and t+4, not the future action edge); report each by horizon. Preserve scoring-only1e-10 support on both distributions. Secondary whole-state TV/Hellinger/jointKL, marginals/parity errors, zeros, negative mass, factor coefficients/bytes and actual dense state/workspace, update/compression/forecast times. Shared forecast kernel is exact given each approximate current state. Dense expansion remains a diagnostic cost; do not claim tensor-native scaling.

## Gates and prospective decisions

All J2a correctness/audit gates remain, generalized to every n4 graph edge: independently materialized transitions; exact full-rank reconstruction; hidden-outcome invariance; action sensitivity/prefix; exact case/schema/hash validation; independently replayed own-prior updates and particles; forecast replay1e-9 and metric1e-8. Root amplitude bound unchanged. No post-result tolerance change or missing cases.

This diagnostic has no scientific success threshold. Report all cells, including negligible errors and classical dominance. A new objective-refinement comparison is justified only if non-negligible forecast error and task/whole-state mismatch supply a concrete target. If both tensor variants remain effectively exact, do not optimize trivial residuals: analyze actual tensor-native inference or a different documented dependency instead. A hard complete-contact regime does not prove a quantum benefit. A graph-dependent difference diagnoses the contact assumptions, not representation-family superiority.

## Cost and stopping

Producer300s oneCPU8GiB; independent audit180s oneCPU8GiB; total requested .133333333CPUh,0GPU. Inclusive cap .20CPUh. J2a same sizes/cases needed51+40 allocatedCPU seconds; changed edge tables do not change exponential state count or SVD dimensions. Query enumeration rises from12 to66 pairs at n12, within the retained runtime/storage guard; the first runtime estimate remains uncertain. Retain280/165second runner guards,500MiB output bound and all provenance. No automatic retry or duplicate. Exact source/package review, atomic reserve and scheduler preflight precede each submission. Preserve global closure allowance.

## Analytical ordering calibration (not a new empirical result)

For independent generic full-rank two-bit distributions, grouped order (all first variables, then all second) has central matrix rank2^(n/2); pair-interleaved order has maximum rank2. The statement applies to probability tensors and positive-root tensors when each pair table and its elementwise square root are full rank, because their central cuts are Kronecker products. An exact pair-factor classical model stores only four entries per pair. This derived fixture demonstrates that ordering can dominate apparent representation efficiency; it is not a Born rank advantage or a natural-world claim. J2b instead uses interacting, overlapping edge choices.
