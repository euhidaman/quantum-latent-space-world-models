# F3 no-fit parity decomposition — numerical audit passed

Known ordinary parity predictor KL=.23242903149 on F2development data. No fitting or new data. Independent two-state/four-state parity implementations agree; entropy-based KL audit max6.66e-16, chain residual5.55e-16. Producer24654887(7CPU seconds),audit24654995(8CPU seconds),total0GPU/.004166667CPUh. BothCOMPLETED/0:0; hashes/accounting in unique runs.

| HQMM-minus-control | Total KL gap | Parity term | Within-parity term | Signed parity fraction |
|---|---:|---:|---:|---:|
| Classical9 |−.3186023|−.2973287|−.0212736|.93323|
| Classical4 |−.3143132|−.2932130|−.0211002|.93287|
| GRU8 |−.0206121|−.0011115|−.0195007|.05392|

These are exact predictive-error decompositions, not causal fractions of an internal mechanism. Ordinary parity accounts for most of the gap against the weak generalizedHMM controls, but very little of the smaller GRU contrast. It is incorrect to conclude all HQMM improvements are parity-only.

HQMM seeds17/29/43 improve over parity baseline by.03261/.01698/.000675nat; TV=.04694/.04947/.03734. Frozenparity-equivalence screen (|KLgap|≤.02 andTV≤.10) failsseed17, passes29/43. AllGRUseedspass. This screen does not change F2's failed competence criteria. Within-parity differences can reflect ordinary optimization/recurrence, not necessarily hidden-velocity inference or coherence.

[Producer](../../runs/portfolio_parity_produce_20261020T102302Z_9abeec05/report.json),[audit](../../runs/portfolio_parity_audit_20261020T102503Z_a7f7aada/report.json). All12arm/seed/trajectory/horizoncomponents and fixedbins retained; conditionaltrajectoryintervals do not estimate training-seedpopulation uncertainty. Independent final acceptance: reviews/portfolio_parity_result_accept_20261020T103121Z.json.
