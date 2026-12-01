# Reviewer clarification: anchored readout and closure

UTC:2026-10-20T08:39:25.987318+00:00

Addendum to final review SHA256 `5b581a2020bdb42165d4e1e0c4546a3ca2f3564a8e1751286ba87bff6a45953b`. Original review, acceptance sidecar and bound result files remain unchanged.

My phrase “anchored state-only kernel readout” was imprecise. Round2 predictions depend on initial visual features and initial state as well as the queried future state (predicted proprioception in the causal path, true future state only in the explicitly diagnostic oracle). The kernel component maps state, but the complete anchored predictor is not a function of future state alone. Identical future states therefore need not produce identical anchored predictions across different initial conditions. The pure state-only within-state variance bound must not be transferred automatically to this anchored predictor. This clarification does not change any metric, audit verdict, negative competence gate or programme closure.

Reviewed PROGRAMME_REPORT.md SHA256 `022fab8c29caaa597c5aba6fe9f9f17c547a149fd23b912226cd84ac701b9d15`. Its scope, costs, failed criteria, original CPU parity caveat, host mismatch, lack of quantum benefit and stopping decision are consistent with reviewed evidence. One wording precision: the four development trajectories are the aggregation/resampling units; their statistical independence is not established merely by being distinct trajectories. Prefer “four trajectory-level evaluation units, with correlated windows” to an unqualified independence assertion. The paired reused-development results remain descriptive, not confirmatory.

No additional job or empirical work authorized. Next review only for a new authorized material package or a substantive correction.
