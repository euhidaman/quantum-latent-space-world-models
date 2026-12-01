# J novelty and next-discriminator assessment

UTC: 2026-10-20T11:16:31.381909+00:00
Verdict: **ACCEPT keeping J design-only; no current numerical dynamic-compression package is justified by a distinct stated mechanism.** This is a research assessment, not a permission block or empirical failure claim.

## Inspected local records

- `portfolio_v1/joint/MATHEMATICAL_FEASIBILITY.md`: `2b94e6e679e0364cba7fa56a1341800189e4c83d69b147f7817ffa1db05d85f5`
- `portfolio_v1/joint/RESEARCH_LOG.md`: `4907537fca1dbe3c02d186b5a6324f0beadec9f698cf83dc22e54c2a5e1d46d8`

## Primary evidence

Independently read Zhao and Cui, *Tensor-train methods for sequential state and parameter learning in state-space models*, JMLR25(244),2024, §3.1 Eq13, §3.2 Algorithm2 and §4 ([published primary PDF](https://www.jmlr.org/papers/volume25/23-0743/23-0743.pdf)). Eq13 constructs a normalized square of a TT approximation with an added defensive reference density. Algorithm2 combines the previous posterior with transition and observation factors, approximates the resulting square root, and integrates old states. §4 separates approximation and propagation errors with explicit assumptions; it does not supply arbitrary-rank, arbitrary-action uniform guarantees. The paper also describes conditional sampling/marginalization and rank-dependent costs. It warns that required rank can grow with function concentration. These directly precede positivity through squared amplitudes and recursive tensor-belief compression.

## Assessment

Current J specifies neither a new stochastic pushforward/compression operator nor a fair matched objective whose difference from this prior is explicit. Nonnegative output, local square-root evidence conditioning, or a low-rank amplitude representation alone is insufficient differentiation. Merely adding supplied actions to a transition does not settle novelty: a known action-conditioned transition can be inserted into an ordinary filtering recursion. This is an inference about the formulation, not a claim that the paper already evaluates the proposed robotics setting.

The two-object64-state ring can be an engineering fixture and exact probability oracle. Born-factor versus nonnegative-factor fits on it would mainly compare known representation classes, with additional optimizer/objective confounds, unless a distinct dynamic update is first specified. Dense posterior construction followed by square-root SVD is not a demonstrated scalable tensor filter. Local purification and summed-square marginal representations are sufficiently close that a notation-level comparison is needed before attributing benefits to the name of the representation.

The local feasibility note's transition lift is correct: K_ji=sqrt(T_ji)|j><i| yields a diagonal output with the classical propagated probabilities and destroys offdiagonal input information. Stacking K_ji X is an exact purification but can grow ancillary rank. Replacing that diagonal density by a coherent low-rank amplitude with the same diagonal is a different representation/update, not preservation of the full channel output. This is an algorithmic design dependency, not proof that useful tensor beliefs are impossible.

## One concrete missing discriminator

**Specify one complete controlled stochastic prediction/compression step and translate it into ordinary squared-TT notation.** Use the same posterior, transition-query access, local likelihoods and normalized joint error objective for both descriptions. State intermediate ranks, ancillary sizes, transition evaluations, normalization work and whether any dense state table is built. Then identify a particular cost/rank reduction that survives this translation; if both descriptions are the same algorithm, classify it as replication or integration rather than a new filtering mechanism.

A fixed collision/occlusion event can make this discriminator decision-relevant, but both methods must receive the same event/error budget. For normalized p,q, |p(E)−q(E)|≤TV(p,q)≤||sqrt(p)−sqrt(q)||_2 follows by Cauchy–Schwarz; this elementary bound supplies a common interpretation of a square-root error tolerance and is not a new contribution. A prior-method disadvantage must be derived or measured fairly, not inferred from choosing a weaker NMF solver. No broad task/rank/solver sweep is recommended.

Until that one discriminator exists, retain J's design-only state and do not spend on the current generic two-object comparison. No implementation of Zhao/Cui has been run here; inability or absence of reproduction is not negative empirical evidence about it. There is no observed advantage or main-track readiness for J.

## Scope and cadence

No jobs, numerical experiments, assets, agents, or source/result/ledger edits performed. Only this review is written. F4 monitoring remains owned by parent; this assessment is before11:31:48UTC, so it neither performs nor replaces that scheduled execution review. Next substantive J review requires the explicit operator/objective discriminator; F4 review remains due11:31:48UTC or earlier state/result/failure change.
