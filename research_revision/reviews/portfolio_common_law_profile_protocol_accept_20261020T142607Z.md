# F10 corrected protocol and preliminary source gate

UTC: 2026-10-20T14:26:07.663381+00:00

Verdict: **ACCEPT the corrected correctness/profile protocol for registration; source/package acceptance remains pending.** This does not authorize downstream fitting or constitute an exact submission sidecar.

## Reviewed files

- `PROTOCOL.md` SHA256 `5e46b6161ba3bdbbd3871d2d65e87095c4a3c38fcc36b8ef2718c928f93f827f`
- `common_models.py` SHA256 `16e98b6db0c45330479a18a7e781117f05eaa8c2e38fead82a9ace4082052a3c`
- `profile_common.py` SHA256 `862e03949049dec6b3d4399c206fac190e831905c0df780144e699ab017feb29`
- `independent.py` SHA256 `62bfa03cba41dd50340ac92a7738ecc3cc928e827f0afc5f95e4ca26e3f57217`
- `audit_common.py` SHA256 `0b033a354b5ed387f9332eb70d542d900cf70ecdc111b2e25363a9d4e43f7b6d`

## Corrections resolved

The protocol fixes the initial rank-two singular spaces, requires a finite/gapped rank-two word matrix, and compares projected derivative matrices across both finite-difference steps in Frobenius norm. The implementation's reduced-null-basis calculation and the audit's full null-space projectors are equivalent for these Frobenius quantities. Independent NumPy code reconstructs operators, word probabilities and both perturbations from raw tensors; it replays the NLL finite difference against the explicitly attributed producer autograd result. Initializer normalization uses |v_i|=1/sqrt(d). Every fixed arm/seed is retained. Scientific escape flags are separate from execution status. Failure of a sufficient test blocks this initializer/check configuration rather than establishing family impossibility.

The code uses only the first32 training rows; no development evaluation or oracle loss enters the fixture. Raw parameters800/900/776, state DOF15/20/7, complete instruments, masked causal rollout, exact realification and fixed25-update CPU profiling remain consistent with the protocol. The requested producer120s+audit60s on one CPU totals0.05 CPU-hours within the proposed0.075 inclusive cap. No numerical workload was run by this reviewer, so runtime and escape remain unverified.

## Source corrections before exact package acceptance

1. The audit should regenerate each exact seeded initializer Common(kind,seed) and compare saved initial model tensors exactly, with exact expected tensor keys. Checking the same two-state observable law does not establish use of the stipulated nonsymmetric internal initialization: a symmetric trapped model could satisfy that law too. This regeneration is an initialization/interface check, not a training rerun.
2. Independently compare the first recorded training loss to the reconstructed initial full-history NLL. Existing final replay,25-loss cardinality, optimizerstep/settings and directional-gradient checks do not themselves bind losses[0] to that initial objective.
3. Clarify in the protocol that a missing competent EM comparator under a future common initializer is an unmet comparison prerequisite. It must not be counted as a valid favorable density comparison. No such future fit is accepted now.

These are bounded provenance/interpretation improvements; do not change seeds, directions, thresholds, update counts or model families. Exact immutable package review must still inspect paths, transitive dependencies, reference hashes, offline behavior, accounting/guard bindings and the corrected audit before submission.

## Decision

This is a concrete dependency check rather than a generic model sweep. Passing it would establish usable initialized control interfaces and measured fixture costs, not a novel method, quantum advantage, pure phase effect, or predictive competence. The one next step is the corrected immutable correctness/profile package. Subsequent learning requires its own reviewed protocol and result-dependent decision.
