# Controlled classical EM candidate — ACCEPT conditional analysis only

UTC: 2026-10-20T13:09:21.867904+00:00

Note SHA256: `45b43dc702a9032b9ec1b97ab3eb1ea1767893d16c7d9eab6a148072ad04f7df`.

## Mathematics

The action-indexed joint-instrument update is correct. For fixed supplied actions and observed training outputs, the smoothed pair posterior is proportional to alpha_t(i) L[a_t,y_t](j,i) beta_(t+1)(j). Summing these posteriors gives expected complete-data counts. Maximizing sum N log L subject to each action/input column summing to1 yields the stated normalized counts. Averaging initial-state posteriors gives the initial distribution update. Neither update uses simulator hidden-state labels.

For exact E/M steps and finite starting likelihood, the ordinary EM lower-bound argument supplies monotonic observed-sequence training likelihood. A future executable must explicitly handle zero-total columns, for example by retaining their previous normalized values when their expected contribution is zero; pseudocounts/floors require their own stated objective. Scaled forward/backward recursions, posterior marginal consistency and exhaustive tiny-sequence checks are appropriate prerequisites. A normalized joint instrument is more general than a standard factorized transition/emission HMM, so the note correctly derives this adaptation rather than claiming an exact reproduction of an external implementation.

The prior-method claim is verified: [Adhikary et al., AISTATS2020, training description and §4.2](https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf) reports HMM EM with five random restarts. That supports an ordinary classical optimization alternative, not our specific controlled objective or a guaranteed local improvement.

## Information and interpretation

F2 already exposes all training outcomes as targets. Reusing them in smoothing adds no dataset labels, but changes how training uses information and changes the fitted objective. It is therefore a practical comparator, not an isolated optimizer/initialization cause test. “Completely labeled” should mean all observable outputs supplied, never latent states. Development inference must retain the original mask and strictly causal visible-history access. A training-likelihood improvement cannot be assumed to improve the masked-history score.

Allowing sparse count parameters changes the boundary from finite softmax logits; disclose this along with objective, initialization, restart and computational differences. Exact-process obstruction for d3 remains independent of optimizer choice. No quantum advantage or exhausted-classical-alternatives claim follows.

## Conditional decision

This is a useful fallback only if reviewed F4 leaves classical competence unresolved and the next question is practical learnability of the classical family. It is unnecessary if F4 resolves that dependency, and should not automatically accompany a retention-initialization test. Preserve the single-question choice after F4; do not launch an optimizer/restart sweep from this note.

No executable, cap, reservation or submission is accepted here. No numerical work, source/result/ledger edit or scheduler query was performed. Next F4 reviewer cadence remains13:29:55UTC or earlier state/result change. The highest-priority action remains completion and independent audit of the already queued F4 job.
