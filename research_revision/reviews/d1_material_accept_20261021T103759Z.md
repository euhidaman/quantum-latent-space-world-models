# ACCEPT — D1 corrected material source for immutable correctness/profile preparation

UTC: 2026-10-21T10:37:59.738391+00:00
SOURCE_MANIFEST.json SHA256: b40c9d45bfc9c64464461f4934f03c4d9e498f46251bbaffb695625e2a68ea1c
Protocol SHA256: 12f4e65e4a5b54ae83127854f32663a8cb8a798d56782c2862ebb67d172fdd6c

This accepts the reviewed implementation for registration and preparation of an immutable CPU correctness/profile package. It does not authorize a submission by itself, certify numerical results, or admit the full training programme before measured gates and exact-package review.

## Corrections verified

The previous material findings and subsequent narrow deltas are resolved sufficiently for the costed correctness/profile stage. Canonical20run metadata and244checkpoint identities are enforced; state/buffer schemas and seeded initialization are checked, including both learning-rate pilots. Adam hyperparameters, moment shapes/finiteness, step counters and parameter mappings are inspected. NumPy sample-stream progression is regenerated and now advances its cache incrementally rather than restarting for every checkpoint, so the admission surrogate no longer undercounts that work. Torch/CUDA RNG tensors are retained and schema checked; optimizer trajectories are not independently rerun, as disclosed.

Data and zero-action arrays have explicit FP64 shapes, saved predictions explicit FP32 shapes, finite/row coverage checks, and curve/training metadata checks. Every update's training loss/gradient evidence is retained. Native q/p errors, ratios, contrast means/seed differences, selections and decision fields are checked. Selection and fixed threshold decisions use validated saved arithmetic values; separate NumPy reference parity must still pass. This avoids silently using a different arithmetic route to choose a learning rate.

Numerical comparisons/checkpoint stages update durable diagnostics. Runtime preserves failure status without invoking the old storage assertion from its finally block; output writers serialize to an owned buffer, enforce remaining capacity, and create files exclusively. Target handling validates terminal accounting, allocation/job/manifest identity and rehashes source/output evidence after work. The builder includes full future audit and protected global closure costs at fit admission; registration binds the material review to this exact source manifest. Standing coordinator/preflight/unique-submission rules remain required.

The profile now includes prediction containers, data serialization/loading, large training-record JSON, error/summary/bootstrap reductions, checkpoint parsing/seed checks, two hash passes, RNG work and a conservative1024durable64KiB diagnostic-write allowance measured from eight writes. The profile checkpoint truthfully records one actual optimizer update. Strict500MiB output guards remain in place. This is still an empirical component-based upper surrogate, not a runtime theorem; both audit<=600s and fit<=3600s, stage/global balances and actual output size must pass before training. No dropped runs, shortened horizons or silent threshold repair are permitted after rejection.

## Mathematical and scientific scope retained

Static inspection still supports the signed realification of the exact ordered Pauli circuit, the independent complex readout/replay, Cayley orthogonality for skew generators, and the separately coded GRU recurrence. Initial generator speeds and retention remain unequal by design and are measured before training; they are not misrepresented as matched geometry. The global encoder/readout,15extra edge parameters, favorable graph-matched undamped process and finite optimizer budget constrain attribution. No physical Hamiltonian integration, phase-specific superiority, calibrated uncertainty, visual competence or planning claim is admitted.

The forthcoming CPU job must establish numerical forward/gradient/reference checks; the GPU profile must establish actual cost. Source inspection cannot establish either. A failed numerical or cost gate remains a failed gate and must be preserved. No new mathematical formula concern blocking this implementation was found in the reviewed local-dynamics files.

## Next action

Register using this bound material review and freeze the CPU correctness/profile package for exact manifest/resource/provenance review. Do not submit until that separate gate is accepted.

## Bound source hashes

- audit.py: `7e2325ed5e5fe4023ddc6692586b40e3acabafcb0b8704e474e6e66a69a0752b`
- auditor.py: `90027748bdc29e5e1874314de8914efa5038cb515e29698e5801fe6ea885a36e`
- build.py: `4ec3c325e80b6e5f846e3a0478a69846f908e2841c8155910289a9fc4d6ab407`
- checks.py: `164fb47b48c01525c64f4d62cbdb20388fd42f2919e85792e5b6c82149bec619`
- data.py: `068b3cd719c3b354a185d7eade4c4df184de4065c674b02c407a5ffdf350f869`
- evidence.py: `2a7c243f8ee2c135d3cb37e1416830e53f612258d1658f7111d57c67aa8a6c11`
- fit.py: `db78d4fd5ae5aef74548bad085a85e7f4bf6164fad782407a7b5e6c8680222f0`
- independent.py: `5666d6eb2df623cdb63db48e3c1095b5bbb886c8d3936fb313fee3573c9bb761`
- learning.py: `bd434b8e84f0bb71cb966d18b8fd7bc416a463f2968d852664cef206dc76f9c7`
- metrics.py: `221bac7d4957f970c69d2ca54e81a1647e74354291c70a484368c3d80e1ba327`
- model.py: `adc72be47de8c0a27888287a20c04db49cfeabbba60a207d33e84c2df32f078e`
- profile.py: `c1219a2dc8fb477e5addead967b3e7750f998dc5b0f94c7a9e5ec5bd5c00318b`
- register.py: `acd60c9ecbd0567e0fbee7d9c0b835bacf77b5b1168c082319f35188179b1da3`
- runtime.py: `e7e7db6c98d8420be5b30c7471a55000f64b795a8633fa69d4c6aa45cfbd6ec2`
- PROTOCOL.md: `12f4e65e4a5b54ae83127854f32663a8cb8a798d56782c2862ebb67d172fdd6c`
- AUTHORIZATION_ADDENDUM.md: `7542a70e7f07e83665655290356ac0f984672a64c2c65a5cca5c21c8d844bc51`
