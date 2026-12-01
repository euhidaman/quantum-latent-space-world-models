# F2a continuous instrument — source review

UTC: 2026-10-20T15:53:11.397955+00:00

**REVISE two small interface/audit issues before freeze.** Mathematical design and bounded integration purpose are accepted; no numerical results or submission acceptance are inferred from source inspection.

The inspected rotation convention and Bloch sign agree. Gaussian overlap exp(−d²/8), latent trace distance, predictive density TV/mean, L0 handling and skipped-emission controls are consistent. The audit correctly converts Hermite nodes to a standard-normal reference z=sqrt(2)*nodes and weights/sqrt(pi), using f_mu(z)/f_0(z)=exp(z*mu−mu²/2). Its analytic TV comparison is distinct from producer quadrature. Supplied states are appropriately not called demonstrated reachable histories, and the tiny-signal absolute-error limitation is disclosed. No new learning claim or F12 reopening occurs.

## Corrections

1. **Reusable function input domain.** emission() validates sigma, but overlap()/missing() do not; sigma<=0/nonfinite or invalid means can silently produce an invalid/undefined claimed normalized map. Validate finite one-dimensional means and finite positive sigma consistently, and compatible rho/means dimensions for observed/missing. Either explicitly document valid normalized Hermitian PSD rho as a caller precondition, or validate it where appropriate; do not claim arbitrary arrays are normalized instruments. Include a small scheduled invalid-domain rejection fixture or narrow the public interface claim to tested valid inputs.
2. **Audit declared strict checks.** The independent audit currently rolls conditional-state disagreement into global maxerr<1e-8, despite declared trace/PSD/realification tolerances1e-12. It does not independently bind the actual producer real-block outputs or conditional likelihoods. Save those small outputs and independently reconstruct/compare conditional likelihood and real blocks, explicitly enforce1e-12 state trace/PSD and realification agreement, and apply trace/PSD checks to final grid states. Do not loosen the analytic integration1e-8/GH1e-7 tolerances or change cases. These additions are correctness evidence, not new scientific endpoints.

The exact case/array provenance, source/end hashes, own terminal target accounting and approved route checks are otherwise materially consistent with the reviewed workflow. Timing is descriptive and tiny predicted differences may remain numerically unresolved. The fixed small artifact is comfortably below the planned1MiB scale; exact manifest/empty output/authority/resource checks remain for packaging.

Planned120total one-core seconds=.033333333CPUh,zeroGPU, within .05CPUh inclusive cap. Independent numerical checks must run through the costed jobs, not on login. No workload was executed by this reviewer.

Exact reviewed bindings:

- PROTOCOL_DRAFT.md: `060bc76d71f94dba38206df4dea2e6ae496513ac1dc32700b5e1eb59cbd36834`
- instrument.py: `f8916e87e5d8e7bac2c78a891cf69628ec590ef254a3a4f777dd45a9c3ccace0`
- produce.py: `a93d986a443d153f010f638f71618bf633d22bd805825af74b1aa44824e3cadf`
- audit.py: `9ae3272593ccf96d0b058c1a78e1d84fafa0e8e14fb598e85f5b10caff09885f`
- build.py: `f8ec072b60d088caae12ec19bd10de7726d1927cd768b3a78099c796d345e628`
