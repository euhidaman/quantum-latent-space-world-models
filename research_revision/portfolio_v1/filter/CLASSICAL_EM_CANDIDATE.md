# Classical controlled-instrument EM — conditional alternative, not selected

Prospective analysis while F4 is queued. No code, fit, resource reservation or new data. F4 and its audit remain prerequisites to choosing the next experiment. This is a possible competent classical comparator, not a new quantum mechanism or a precommitted run.

## Why consider it

The F2 classical joint instrument is trained by reparameterized Adam on masked-history marginal scores. A failure after longer optimization would not exhaust classical filtering: established HMM EM provides a different optimization/objective route. Adhikary et al., AISTATS2020, Section4.2, already use HMM EM with multiple restarts in HQMM comparisons (https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf). Current source_notes.md records the verified experiment. Equal raw learning rates are insufficient fairness.

## Derived controlled EM update

Let L[a,y]_{ji}=P(y,s_next=j | s_current=i,a), with nonnegative entries and sum_{y,j} L[a,y]_{ji}=1 for each a,i. Actions are externally supplied. For a completely labeled training sequence, forward-backward smoothing gives xi[t,j,i]=P(s_t=i,s_{t+1}=j | all training labels, supplied actions). Sum xi over positions sharing action a and outcome y to obtain N[a,y,j,i]. The unconstrained maximum-likelihood M step is L[a,y]_{ji}=N[a,y,j,i]/sum_{y_prime,j_prime}N[a,y_prime,j_prime,i]. Update initial-state probabilities by the mean posterior at time0. Scaled forward/backward messages prevent direct long-product underflow. These are the standard expected-count updates applied to the action-indexed joint instrument, not a proposed new algorithm.

Exact E/M steps with positive visited denominators do not decrease full-sequence training likelihood, by the ordinary EM lower-bound argument. Numerical floors, pseudocounts, empty counts or approximate smoothing require a separately stated objective and checks; they cannot silently retain the unregularized monotonicity claim. A count-based parameterization can approach/attain sparse entries and differs from finite joint-softmax logits. Degeneracy and local optima remain.

## Information and comparison limits

F2 already receives every training outcome as a loss target, including masked intervals. Using these same training labels in an EM smoothing E step is not extra dataset information; however, it changes the objective from masked-history marginal prediction to fully observed sequence likelihood, changes optimization and exposes training filtering states to all labels. It is therefore not an initialization-only causal comparison. Development inference must keep the original fixed visibility mask and use only past visible outcomes; missing steps marginalize outcomes. Hidden simulator states/oracle probabilities cannot enter fitting or initialization. Development likelihood remains on exactly the frozen F2 metrics and trajectories, with their reused-development label preserved.

If selected after F4, this should be a bounded practical classical-competence test with all seeds/restarts and tuning costs reported, not a claim that EM is the sole reason for a score change. State count, initializations, iterations, numerical safeguards, seed count, metrics and resource cap must be frozen in an executable protocol before a run. Validate expected-count gradients/normalization on tiny hand-enumerated sequences and likelihood monotonicity under the stated objective, then audit saved masked predictions independently. No true transition initialization or privileged-state teacher is permitted.

## Decision boundary

Prefer a single-factor initialization test when F4 evidence specifically supports that confound. Consider this ordinary stronger optimizer/fitting baseline when the remaining question is whether the classical instrument family can learn useful predictions at all. Do not execute both as a broad sweep. If the current classical model becomes competent, reassess whether EM resolves any concrete remaining dependency; it may be unnecessary. F5 prevents calling the d3 model exact for this process regardless of the optimizer. Any later quantum/classical comparison must disclose different objectives and tuning, or retrain under a fair shared contract.
