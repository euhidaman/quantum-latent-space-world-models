# J2d prospective stationarity hypothesis — ACCEPT with explicit limits

UTC: 2026-10-20T17:16:08.407111+00:00

Note SHA256: `5ca4308498ce658ea15b7e5963fff44c60f4b6e8f0c117b69f8cd00938e02f95`

I have read the prospective note only, not diagnosis24680214's outputs. This is a mathematical assessment, not a diagnosed cause or permission to modify numerical gates.

For four binary sites, the first/last TT cuts cannot exceed rank2, so the only restrictive cut is the4×4 middle unfolding. Full outer SVD steps preserve the matrix problem up to orthogonal changes of basis. Truncation to rank2 therefore gives a best Frobenius approximation A2 to A=sqrt(p). For normalized p, <A,A2>=||A2||² and the normalized signed overlap is||A2||. The best rank2 direction maximizes that signed overlap.

If every reconstructed A2 entry is strictly positive, the absolute-value map used in Hellinger is locally smooth and agrees with that signed overlap. On the smooth fixed-rank stratum the normalized Hellinger objective is consequently stationary there, including radial/gauge null directions. This establishes local stationarity; it need not establish a global Hellinger optimum over all sign patterns, since entrywise absolute value can change matrix rank. Positivity of A does not itself guarantee positivity of its rank2 truncation. Rank/nonzero and strict entry-positivity assumptions must be checked, not silently inferred.

Near such a stationary point, Adam's epsilon denominator can turn tiny floating-point gradient differences into different subsequent paths. The derivative argument makes this plausible, not inevitable: the actual outcome depends on local curvature, epsilon, learning rate, arithmetic and candidate-selection tolerance. Identical retained initial candidates alongside differing later curves would be consistent with this explanation. It would not prove it or excuse inaccurate replay generally.

The current diagnostic samples one derivative coordinate per core; small sampled values alone do not verify a small full gradient or strict positivity of the complete initializer. Keep any resulting attribution conditional unless those additional premises are evidenced. A differing predictive path or materially different selected output still warrants implementation diagnosis. No post-result tolerance widening, silent rejection of failing curves, or changed optimizer stopping rule follows from this note.

No numerical workload was run and no new experiment is recommended. Next gate remains the already-approved diagnostic's evidence/accounting review; any stabilization needs a recorded prospective change and exact-package review.
