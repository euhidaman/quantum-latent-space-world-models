# F3 amplitude peak bound — ACCEPT with floating-point qualification

UTC: 2026-10-20T18:57:37.142498+00:00
Derived mathematics only; no numerical computation or experiment/protocol change.

On an equally spaced midpoint grid with N>2K, discrete Fourier orthogonality gives VᵀV=NI and every row has squared norm2K+1. For nonzero real b, p_j=(v_jᵀb)²/(N||b||²) is bounded by(2K+1)/N. The continuous normalized Lebesgue density bound is(2K+1)/(2π). The note uses the correct sqrt(2) sine/cosine basis. Fixing b0=1 does not weaken the universal bound; it also does not prevent saturation at one chosen grid location, because b=v_j has constant coefficient1 and attains equality in ideal arithmetic. This does not establish an arbitrary shape or simultaneous multi-peak capacity.

The ideal uniform-mixture formula is correct. Degree3 and6 give7/256 and13/256 respectively. An exponential family containing cos(theta−theta0) can concentrate without a finite coefficient-independent continuous peak-height bound as its coefficient increases. On the finite grid it still has the trivial probability bound1 (or1−epsilon+epsilon/N with an exact uniform mixture). This is a concrete concentration/capacity confound despite equal coefficient counts, not proof of predictive superiority or an explanation of unobserved empirical errors.

## Required implementation qualification for using the bound

Treat7/256 as an ideal mathematical restriction, not a certified exact FP32 runtime inequality. Rounded basis entries are not exactly orthogonal; for a fixed full-rank rounded basis matrix V, exact arithmetic instead gives p_j<=v_jᵀ(VᵀV)^(-1)v_j. Matrix multiplication, squaring, summation and division add rounding error beyond that bound. The1e-8 mixture coefficient may also round when used in FP32, so its exact symbolic shrinkage must not be asserted for saved FP32 outputs. Existing finite/unitmass tolerances are implementation checks, not a machine-verified concentration certificate. No new numerical job is required for this qualification.

The restriction concerns the post-compression retained density. An intervening likelihood update may produce a sharper pre-compression density; future sensor/query smoothing can reduce the relevance of state-space peaks. Keep the current frozen degrees, score thresholds and budgets unchanged. The note supplies a plausible bandwidth explanation to investigate only if supported by later verified errors; it neither rejects the family nor establishes that increasing degree would help.

Next review: pending checks terminal evidence; no new workload recommended by this derivation.

- `portfolio_v2/fourier_amortization/CAPACITY_NOTE.md`: `cf71c6fcf56030f27bfb332b83d6de6a5cec8a0f0fb46a69d74a58d947e65a08`
- `portfolio_v2/fourier_amortization/models.py`: `0300a201ff70bb434508c6550e5bb4c11aafedb395cf6320caf25d1cee6ba6b7`
- `portfolio_v2/fourier_amortization/process.py`: `1a3d7b36cdc06ebdf4c71142e51b9043d295a4baa4421dbe37d96142bd37570c`
