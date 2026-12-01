# Core profile implementation notes

Design accepted before code in reviews/core_profile_design_accept_20261020T025534Z.md.
CPU immutable package accepted in reviews/core_cpu_package_accept_20261020T030313Z.md.
All implementation is under core_profile_v1; completed auxiliary code/results are preserved.

- `latent_core.py` contains only torch/math imports. `rollout` takes the three
  allowed inputs, initializes once, applies action-only matrix exponentials and
  decodes the new state. No asset loader, predictor, target or residual is present.
- CPU preparation validates the existing frozen-encoder feature cache and copies
  four specified training windows. Targets are separately stored solely for loss.
  The GPU profiler cannot open the original host cache/checkpoint; its tensor-file
  audit allows only sanitized inputs/references and its own output directory.
- Both arms have72,482 real parameters and128 real state scalars, but basis buffer
  sizes and matrix-exponential costs differ. Raw matched parameter initialization
  and50-step identity-memory checks address the previous retention confound.
- The16-probability readout is normalized, but feature/proprio regression does not
  identify its cells as calibrated coordinate events. Four-by-four shape alone
  does not provide coordinate-bin semantics, likelihood or uncertainty calibration.
- Purification gauge/global phase are unobservable; a full256-dimensional skew
  basis is not256 observable learned directions. Unitary updates preserve spectrum
  and rank. This implementation has no dissipative/evidence update or compression.
- CPU basis constants originate in float32; Gram tolerance1e-7 covers their
  representation. Dense skew/unitarity/density oracles use double and frozen1e-9.
  Selected central finite differences sample three parameters, not all Jacobians.
- GPU measured full-step time includes finite-gradient checks and Adam/clipping.
  Raw alternating-arm timings, warmups and allocator baselines are retained. Both
  models share residency; incremental peaks are not isolated-process memory.
- Prospective exact-TRES GPU allocation validation fixes the CPU package review's
  substring concern without altering the already accepted CPU snapshot.

## Capacity interpretation (no protocol change)

Spanning the full skew-Hermitian basis does not mean a fixed trained action MLP
reaches all unitary matrices: its action input has only10 continuous coordinates.
The Lie-basis count describes available coefficients when free, not surjectivity
of that fixed action-to-operator map. The purified dynamics can be realified as
structured classical real dynamics; this is a quantum-inspired inductive bias,
not quantum computation or a representational impossibility for classical models.
The actual orthogonal control uses a different restricted256-edge family. Its
matched initial retention and raw counts remove specific confounds, not all
reachable-state/optimization/gauge differences. No new arm or run is introduced.

## Identity-phase gradient limitation — prospective reviewer finding

Derived, not a new measured per-coordinate result: for diagonal realD and
rho'=exp(iεD)rho exp(-iεD), d(diag(rho'))/dε at0 =diag(i[D,rho])=0.
At the common identity initialization, all16 imaginary-diagonal generator
coordinates are therefore invisible to the immediate diagonal readout; with
identity subsequent transitions they are invisible across the whole initial
rollout. The iI combination remains a global-phase null direction after learning;
relative phases can become observable through later noncommuting mixing.
The orthogonal ring basis has no edges(j,j+16), so it need not share these
coordinatewise initial nulls. This leaves an optimization confound despite the
successful initial-memory control. Aggregate gradient norms/exact-zero counts
alone do not isolate this subspace. Current profile protocol and outputs are
unchanged; no additional diagnostic job or phase-specific benefit claim follows.
