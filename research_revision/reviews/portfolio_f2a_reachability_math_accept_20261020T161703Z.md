# F2a reachable-history bridge — ACCEPT as a derivation

UTC: 2026-10-20T16:17:03.777613+00:00
Source: `/home/euhid/qiwm_nibi/research_revision/portfolio_v2/observation/REACHABLE_HISTORY_DERIVATION.md`
SHA256: `353a9e1bcb2d6b0217cc47718b4b94bd37960dcd352c385ddc02c13d36a9ad89`

The construction is algebraically correct for d>0, sigma=1 and the declared Gaussian diagonal instrument. Subtracting Gaussian log densities gives log(f0/f1)=-dz. The two proposed observations therefore give odds9 and1/9 from I/2, hence diagonal posteriors(.9,.1) and(.1,.9). For the implemented R(theta)=[[cos,-sin],[sin,cos]], rotation through pi/4 maps a diagonal(a,b) to diagonal entries(a+b)/2 and off-diagonals(a-b)/2. The resulting states are precisely rho+/-=(I+/- .8 sigma_x)/2, with the signs in the note correct.

Thus the prior 'supplied, not established reachable' limitation is resolved analytically for this specified constructed instrument and two DIFFERENT observed histories. It is not resolved empirically by rerunning F2a, nor does it require a new numerical job. Exact observations are measure-zero events but the smooth conditional-density update is well defined; nearby positive-probability observation intervals yield nearby states. This is an operational construction, not a claim of exact finite-bin equality or typicality.

The missing-emission factor g=exp(-d^2/8) multiplies the off-diagonals at each step, so the difference of the two states has eigenvalues +/- .8g^L. Half trace norm is .8g^L. The next pi/4 rotation changes population weights by that amount, yielding density TV .8g^L erf(d/(2sqrt(2))), as stated. At d=0 there is no informative posterior preparation from I/2. Common action and common prior do not mean common observed history. Real Bloch/block implementations reproduce preparation and prediction, so no uniquely complex, learning, natural-data or quantum-performance conclusion follows.

Minor optional strengthening, not an acceptance blocker: rarity also arises as d approaches zero because |z|=log(9)/d diverges, not only for large-d overlap events. Both extremes can make this preparation unrepresentative. This reinforces rather than changes the existing typicality caveat.

No numerical computation, source modification, job or spending was performed. The accepted F2a fixture remains frozen and its absolute tiny-signal limitation remains. Next action stays the previously recommended shared-sensor causal-task design, not another fixture campaign. J2b job24674944 was reported submitted16:14:36UTC; parent handles monitoring, and next review is terminal/material change or16:44:36UTC if still active.
