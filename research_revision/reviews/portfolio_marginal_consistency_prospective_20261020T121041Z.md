# F7 prospective marginal-consistency audit — REVISE numerical proposal; ACCEPT algebra

UTC: 2026-10-20T12:10:41.694677+00:00

Note SHA256: `4bb13abc5240d0cc097605994ff5c18a358b22f68e62ea07f84afb0208bdec2f`.
Inspected model source SHA256: `8db9eb1cb8992bc0f9f124050c8e6123ec6fbed75d98dff72c271617f1d438bd`.

## Mathematical assessment

The identity is correct: each branch contributes p_y times its normalized post-state, which is exactly the unnormalized instrument output. Summing branches gives the missing-observation state; the next-outcome probability is a linear functional of that state. The same argument holds for the classical nonnegative instrument. Zero-probability branches require no conditional-state construction and contribute zero. Completeness plus a normalized input state supplies probability normalization. This is an established probability/channel property, not a quantum-specific distinction.

The inspected GRU delays the previous outcome and visibility input to the next recurrent step. Its missing-token recurrence has no algebraic constraint enforcing equality to a mixture over four observed-token recurrences. The proposed8→9 indexing matches that interface, provided p(y8) is obtained before y8 is revealed and only y8 visibility changes. Describing the mask-schedule limitation and avoiding invalid-probability/calibration/performance-causality claims is appropriate. A synthetic intervention on visibility is not itself a controlled intervention on the simulator's hidden dynamics.

## Decision relevance

Retire the numerical F7 proposal for now and retain the analytic note. The present decision is unchanged by either possible result:

- A nonzero discrepancy would quantify an already-known architectural freedom on an unseen mask schedule; it would not establish that this freedom caused the observed F2 score gap.
- Agreement on16 prefixes would not establish global consistency or eliminate the need for a competent classical instrument comparator.
- A capable classical positive filter is required for a fair instrument/mechanism comparison in either case, and F4 already addresses that unresolved competence dependency.

The proposed bounded cost is affordable but affordability does not supply a useful experimental discriminator. Replaying all24 endpoint/seed/arm combinations and a separate audit would mostly confirm the proven instrument identity and add a descriptive GRU statistic without changing the next action. No implementation/submission sidecar is issued. No claim is made that GRU inconsistency was observed; no numerical work was performed.

The highest-priority next evidence remains the existing F4 duration comparison and its independent audit. Preserve its frozen protocol and current reservation. Only reopen a marginal-consistency experiment if a specific later matched intervention and decision criterion makes the statistic consequential; do not add it as an automatic follow-up. F4 periodic review remains12:27:06UTC or earlier state/result change. No scheduler query was necessary for this mathematical review.
