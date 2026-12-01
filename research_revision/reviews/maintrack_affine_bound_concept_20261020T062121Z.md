# Independent affine-head bound concept review

UTC: 2026-10-20T06:21:21.969177+00:00
Verdict: **ACCEPT concept for one prospective, bounded, no-fit diagnosis; no executable submission accepted yet.**

## Question and derivation

The frozen PatchGRU visual head is affine32→384, shared across all patches/windows/horizons. In exact arithmetic, stack predictions as P=HWᵀ+1bᵀ. Centering rows with C=I−11ᵀ/N gives rank(CP)≤32. For a target matrix Y∈R^(N×384), the optimal unrestricted affine-rank32 approximation has squared error tail Σ(j>32)σj(CY)². Dividing by N·384 yields a lower bound on the architecture's feature MSE. The oracle permits arbitrary hidden rows and the best target-dependent subspace, so it is a relaxation of the actual recurrent predictor. It is an analysis using targets, not an implementable predictive baseline or permitted inference input.

For residual arms take Y=future−initial, with the initial patch repeated at each selected horizon. For absolute arm take Y=future. Different target matrices imply different bounds. Neither bound applies to a stronger nonlinear readout or to the old nonlinear probability decoder. This diagnosis cannot establish a pooling collision or an old-core irreducible error floor.

## Freeze before analysis

Use only the existing three tiny episode0 windows, existing sanitized tensors and hashes. Analyze H1 and H3 individually plus their joint concatenation; these are the frozen tiny gate's relevant horizons. The joint head constraint is stronger than independently choosing subspaces, but only a necessary condition for both gates. With equal row counts the joint necessary target is the arithmetic mean of the two frozen0.1×persistence-MSE thresholds. A pooled H1/H2/H3 bound alone cannot certify failure of the H1/H3-only gate. Record all six residual/absolute analyses, singular spectra or tail sums, target energies, denominators, centering convention, precision, dimensions and numerical checks. No learned subspace, oracle reconstruction or revised gate should replace the fixed experimental endpoints.

Compute with float64 and check finite/nonnegative tail values and energy reconstruction. The rank theorem is exact-arithmetic mathematics. Float32 matrix products and residual addition can perturb strict rank; unless a valid roundoff envelope is derived, describe threshold conclusions as numerical evidence about the exact-arithmetic head family, not an unconditional IEEE-implementation impossibility certificate. Require a declared positive comparison margin and retain uncertainty near threshold. A lower bound below threshold does not prove learnability, optimization sufficiency or attainability by the constrained recurrent hidden states.

## One prioritized hypothesis

**The fixed 32-dimensional affine feature readout may make the tiny feature gate unattainable even with ideal hidden states.** Classical explanation: output subspace capacity, independent of quantum structure. Falsifier for this specific explanation: bound lies comfortably below the threshold; then this rank-only argument cannot explain the observed miss. Smallest fair analysis is the exact six target-only calculations above, no fitting/inference, no seeds or new data. It does not resolve the separate development/action-information failures or imply a useful next model.

Proposed resource ceiling120seconds,one CPU,8GiB,zero GPUs costs0.033333333CPU-hour; reserve and charge within the already authorized diagnostic and original cumulative caps, including any failure. Parent must prospectively record this as a separate result-analysis step because the original experiment configuration listed one CPU correctness and one GPU run. Keep original manifests/gates unchanged. Exact immutable code/config/hash package and refreshed scheduler/budget preflight require independent review before submission. Existing GPU scientific stop-scaling decision remains in force. No new training/scaling authorization is inferred from the unused allowance.

## Evidence and next review

Direct source inspection only; no decomposition/SVD/model execution occurred here.

- models.py SHA256: `b0b68ab98c2b044c0689d7ebb5b9d92c036090d5ed9fab4df56e2ec372641422`
- config.json SHA256: `d69124c5c6efdb913d8aaca798e8b27dc2f7ffc77bc4f461f7fb2d457f177dc8`

Next review: prompt pending saved-tensor audit result, or exact proposed SVD package if prepared; otherwise the active-job30minute cadence through parent followup. Do not launch a second research hypothesis in parallel.
