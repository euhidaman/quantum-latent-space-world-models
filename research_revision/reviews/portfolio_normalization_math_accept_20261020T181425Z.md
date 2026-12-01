# Continuous instrument normalization — mathematical ACCEPT

UTC: 2026-10-20T18:14:25.892186+00:00

Reviewed source: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/observation/NORMALIZATION_AUDIT.md`
SHA256: `f68634a0f33cad91e82a8bf9e029356657d78e66ae89f853e7c187e53f1f4257`

## Verdict

ACCEPT the self-contained algebra and its explicitly conditional interpretation. This is a derivation review, not numerical execution, source-code reproduction of NS-RIS, or experiment admission.

For PSD trace-one rho, total outcome mass equals tr(C rho), so the operator-norm completeness bound uniformly bounds its defect. The length-T mass bounds follow by positivity and induction for the summed instruments (including history-dependent choices only when each selected instrument satisfies the same uniform bound). They do not bound predictive error. State-wise posterior normalization alone does not normalize the competing outcome masses; normalizing by tr(C rho) generally introduces nonlinear state dependence. Right polar correction K C^(-1/2) is complete when C is positive definite; the dimensions, stated leading costs, and rank-deficiency caveat are correct.

The note appropriately leaves floating-point residuals, conditioning and algorithmic comparison empirical. The cited polynomial/retraction criticism needs a separate primary-source reading; this verdict does not establish what a paper or implementation actually does. No new workload is recommended merely because a finite normalization defect is possible. A later algorithm comparison requires a concrete predictive task and strong classical controls.

Next review: a materially revised derivation or separately authorized executable package; no background monitoring.
