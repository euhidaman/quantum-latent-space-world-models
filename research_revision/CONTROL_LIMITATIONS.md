# Stage C1 control limitations — prospective interpretation

The frozen protocol already limits results to within-layout engineering. These
analytic notes elaborate those limitations without changing code, data, scores,
training or acceptance rules. No additional run is requested.

## Static rank and parameter budget

DERIVED: Any4x4 nonnegative joint matrix P has a nonnegative TT factorization
C=I4,D=P at bond4. Padding gives bond8. Strictly positive softplus cores cannot
represent the zeros in I exactly, but can approximate them in the normalized
joint arbitrarily closely by relative scaling. Thus the TT arm's bond8 is not a
meaningful static rank bottleneck on this16-outcome fixture. It was selected to
match64real initialization outputs and31488total trainable weights. It does not
match a PSC effective-dimension or asymptotic rank constraint. Neural conditional
fitting and local stochastic dynamics still restrict what a finite trained
parameterization achieves across histories. No learned performance follows from
the static factorization construction.

Most parameters are the common image/proprio bridge and feature readout. A loss
improvement could come from ordinary coordinate/action supervision and a learned
feature bias. The point's observed raw proprio already supplies both position
coordinates; the bins are not latent objects or known multimodal future modes.

## Dynamics and timing

PSC local product unitaries preserve global density eigenvalues before
conditioning and cannot create inter-coordinate interaction. TT local stochastic
maps may dissipate information. Gauge freedoms and redundant factorizations make
raw scalar counts inadequate as effective-capacity measures. Measured training
and48window scoring times include software overhead; candidate-interface time
excludes frozen-host inference. PSC always runs first within each seed; timings
are descriptive, not randomized hardware benchmarks or a speed frontier.

## What a useful outcome is

Successful gates establish runnable gradients, normalized action-conditioned
predictions, separate observation filtering, frozen-host readout integration and
recoverable artifacts for both arms. Negative or mixed validation effects are
preserved. They do not choose the ultimate core, calibrate uncertainty or test an
expressivity theorem. Replacement needs its own interacting recurrence, decoder,
matched recurrent classical control, compression verification and cost approval.
