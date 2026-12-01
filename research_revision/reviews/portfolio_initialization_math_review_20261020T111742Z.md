# Independent initialization analysis review

UTC: 2026-10-20T11:17:42.241516+00:00
Verdict: **ACCEPT the perturbative and eigenvalue algebra**, with a wording clarification below. No new initialization experiment is selected or accepted.

Inspected INITIALIZATION_ANALYSIS.md SHA256 `85b50c62c0de1e5161f7bdd03217ee3c0548981375e534276660b0bf03adb316`. No numerical research computation performed.

## Expansion and probe scaling

For a fixed bounded logit direction Z and scale s, column-wise softmax is analytic at s=0. Writing L_y(s)=J/(mn)+s A_y+O(s²), the column-normalization derivative imposes sum_y 1ᵀA_y=0. Therefore T(s)=J/n+sB+O(s²), and on the zero-sum subspace T(s)delta=O(s||delta||). At s=0 the state is reset to uniform and the output distribution is uniform.

For two histories differing only in the first observed outcome, positive denominators near1/m ensure their normalized posterior difference isO(s) and sums to zero exactly. The next output map has constant row1ᵀ/m plus anO(s) perturbation, so the difference isO(s²). Each further common-action missing-observation step applies a transition whose restriction to zero-sum differences isO(s). Thus at prediction index t≥1 the output difference isO(s^(t+1)), for each fixed t, as stated.

The assumptions should be read as fixed dimensions, a bounded smooth logit perturbation and regular/common initial belief, identical supplied actions across the two histories, and probabilities bounded away from zero near s=0. The note properly disclaims a numerical estimate at s=.1, arbitrary long-time uniform control, or explanation of all fitted performance. Dimension- and direction-dependent constants matter. No empirical effect size follows from these big-O statements.

## Lazy prior formula and precise update meaning

Identical outcome/action logits beta*1[j=i] give L_y=T/m, where T=(exp(beta)I+J−I)/(exp(beta)+n−1). Its uniform eigenvector has eigenvalue1 and every zero-sum vector eigenvalue(exp(beta)−1)/(exp(beta)+n−1). Solving for beta yields the note's formula for0≤lambda<1. The prior supplies retention without true parity/action topology, and may be poorly suited to an alternating process.

Clarify the phrase 'observations do not update state': conditioning on any y yields L_y b/(1/m)=Tb, **the same predicted state as marginalization**, rather than the old b in general. Dynamics are not identity unless the limiting lambda=1 case were attained. With the actual uniform initial belief and exactly symmetric operators, b remains uniform and no history difference is excited, despite the nonzero eigenvalue on hypothetical zero-sum perturbations. Observation sensitivity requires symmetry breaking; that changes both encoding/readout and contraction, not just one scalar memory parameter.

## Interpretation and next action

The distinction among observation encoding, hidden transport and output readout is essential and correctly stated. An output-TV probe is observable-history sensitivity, not an information-capacity measure. A future initialization intervention would need a frozen training-independent rule, matched historical baseline/batches/optimization, measured gradient changes and proper reporting of its altered prior. No such follow-up is warranted automatically from the algebra.

Keep F4 as the sole prioritized execution and await its audited result before selecting another classical-initialization test. Parent last reported pending state; no new scheduler query made in this math review. Next execution-review deadline remains11:31:48UTC or earlier substantive change. Reviewer wrote only this review, with no code/results/ledger edits, job or numerical experiment.
