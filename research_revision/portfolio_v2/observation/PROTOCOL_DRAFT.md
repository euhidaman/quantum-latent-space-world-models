# F2a continuous-instrument interface and memory coupling

Prospective correctness/mechanism check,20October2026; no training, no F12 reopening, no new assets. Question: does the implemented continuous square-root instrument obey its normalized generative law, and how does separating emissions change retained predictive memory during missing observations?

## Mathematical fixture

Two-dimensional normalized states rho±=(I±.8 sigma_x)/2. Real Gaussian emissions f0=N(−d/2,1), f1=N(d/2,1); d∈{0,1,3,6}. Instrument J_z(rho)=diag(sqrt(f))rho diag(sqrt(f)); outcome density trJ_z. Missing outcomes integrate to G⊙rho, with offdiagonal g=exp(−d²/8). Gap lengths L∈{0,4,12}; no action duringgap. Then a known real rotation R(theta)=[[cos(theta),−sin(theta)],[sin(theta),cos(theta)]], theta∈{0,pi/4}, acts once and emits the next outcome. Equal initial diagonals isolate offdiagonal state information. rho± are supplied valid states, not proven reachable histories; at d0 this uninformative instrument cannot produce distinct summaries from a common identical prior/history. Inputs are two declared valid state summaries and common supplied actions; no target-based update.

Derived predictions: trace distance aftergap=.8g^L. At theta0 next outcomes agree; theta pi/4 their density-TV=.8g^L erf(d/(2sqrt2)) and absolute mean difference=.8g^L d. d0 means emissions identical; gap0 means identity beforeaction. Dephasing aftereverymissingstep removes the tested offdiagonal atL>0; atL0 this control performs no dephasing and agrees with the main map. Identity-on-missing comparator is intentionally a different generative law, not an acceptable approximation claimed equivalent. Exact real-block representation is an equivalence control, not a quantum-benefit baseline. A classical three-coordinate Bloch representation gives the same information/cost up to implementation conventions; no advantage claim.

## Checks and outputs

Producer independent scalar scipy.integrate.quad entries for integrated instrument versus analyticG; normalized conditional updates at z−8,−2,0,2,8; positivity/trace; action indexing; exact realification. Gap/action grid outcomes, density-TV via numerical integration and predictive mean via integration, all saved with configs and CPU timings. Use finite checks, tolerances integration1e-8, realification1e-12, trace/PSD1e-12. Exact controls include diagonal restriction, skipped-emission identity and Bloch recurrence. No stochastic dataset or statistical significance claim; this is a deterministic analytical fixture. No new theorem of performance. Absolute tolerances do not establish relative accuracy of tiny d6/L12 differences; report theoretical values and absolute errors without claiming precise resolved tiny signals. Functions under test become the reusable continuous-observation interface; a later port needs equivalence checks.

Audit independently reads saved arrays, uses128-node Gauss–Hermite integration for normalization/overlap/moments plus analytic erfTV, and verifies every gridcase and provenance/source/output hashes. Allowed GHerror1e-7 for overlap/moments; computedTVusesanalyticformula ratherthan GHabsolutevalue. Save complete percase results; do not drop failing cells or raise tolerances after results.

## Decisions and path

Ifvalid, the result establishes an interface restriction: decoder separation and hidden-output memory are coupled in this instrument. It does not show that quantum-inspired filtering beats a classical world model. A practical learning protocol must share emissions with strong classical HMM/recurrent mixture controls and disclose posteriorinstrument differences; only then test sensor-gap performance. Alternative observation updates are legitimate architecture decisions with unchanged likelihood, not automatic improvements. If numericalcheckfails, diagnose implementation or quadrature before any fitting.

This resolves a separate world-model-integration dependency while J2 studies compression. No natural visual, calibrated real-world uncertainty, planning or SOTA claim. The planned visual path is shared frozen approved DINOfeatures and train-only common emissions on an explicitly generated occluded classical scene; no external asset selected.

## Cost

Producer60seconds1CPU4GiB +audit60seconds1CPU4GiB=.033333333CPUh,0GPU; stage cap.05CPUh inclusivefailures. Small2x2deterministicintegrals/24gridcases, notraining.45secondguardeach, noautomaticretry. Outputs<1MiB. Each exact package independentlyreviewed, reservedandpreflighted bysinglecoordinator; globalclosureallowanceretained.
