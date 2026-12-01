# Common initial observable law — independent mathematical review

UTC: 2026-10-20T14:15:27.013246+00:00

Verdict: **ACCEPT the stated algebra; REVISE before treating this as an executable mechanism comparison.** No jobs, model fits, numerical experiments or expanded study are approved by this note.

Reviewed draft SHA256: `4f7d86bb5b32f3243644c303a6775743376a571fb93da463ae2d248e8ee2b2bb`.
Reviewed implemented baseline models.py SHA256: `8db9eb1cb8992bc0f9f124050c8e6123ec6fbed75d98dff72c271617f1d438bd`.

## Algebra

For equal-size groups and S exchanging their projectors, each branch U S^b gives tr(P_g K rho K†)=w_k t_b e[y,g] q[g xor b]. Summing branches yields e[y,g](Bq)[g] with B=(1-eta)I+eta X. Completeness follows by summing E_y=I inside each unitary conjugation. These identities hold with cross-group coherence and without requiring the internal unitaries to agree. Induction proves matching complete observable laws, including conditional and missing-observation histories, given equal initial group masses and the same B/e. The missing update is Bq, not identity. The static case is the special B=I construction.

The classical counterpart requires strong group lumpability: each source column in group h has destination-group sums B[g,h], and outcome factors depend only on destination group. Positive within-group weights and 0<eta<1 permit every transition to be positive, hence finite logits. This removes the exact zero-support obstruction. It does not assert equality of hidden trajectories, tangents, optimization conditioning, or model families.

## Remaining symmetry trap

Strict positivity alone does not make the initialization an adequate learning control. Let each group contain m states, T[j,i]=B[group(j),group(i)]/m, pi[i]=q[group(i)]/m, and L_y[j,i]=e[y,group(j)]T[j,i]. All entries are positive. Nevertheless the model is invariant under within-group permutations. Full-batch EM preserves these equalities; an exactly symmetric deterministic gradient/Adam update also preserves them in exact arithmetic. The internal labels remain redundant and the model stays in a two-group observable family. Numerical roundoff is not a legitimate symmetry-breaking strategy.

Generic internal transitions may break that invariance while retaining the common initial law, but this must be established for the actual initializer and fitting parameterization. Likewise initial coherence is not by itself a proof of a usable coherent learning direction: branch averaging may erase it, and gauge/null directions remain. Require a prospective analytic or bounded correctness check that relevant observable-word derivatives leave the common two-group subfamily for both proposed parameterizations. Do not require every raw coordinate to have nonzero gradient, which would conflict with gauges. Freeze any nonsymmetric choice without inspecting fitting outcomes. Eta=1/2 also resets group memory immediately despite satisfying strict positivity; its interpretation must be explicit if chosen.

## Feasibility and decision value

This is a useful control lemma, not yet a decisive new experiment. A generic d4/real-PSD/classical accuracy comparison would establish only a tuning- and capacity-dependent tradeoff; it would not isolate complex phase, achieve novelty by using a density matrix, or show dense memory savings over the known eight-state classical quotient. F5 gives a necessary d>=4 condition, not d4 sufficiency. The strong EM result is a practical reference but has a different objective/optimization contract.

**One highest-priority missing discriminator:** specify one concrete mechanism intervention and show analytically that the proposed common-law initializer permits it to affect future probabilities while the relevant ordinary controls can also leave the initial two-state family. Bind that intervention to a resource measure and falsifier before deciding whether any fitting adds value. Until then retain this as design-only; no new categorical tuning campaign follows from the construction.

Evidence is direct algebra and source inspection, not numerical gradient validation. Next review is the F9 result gate or a materially revised exact mechanism proposal. No periodic wake is installed by this review.
