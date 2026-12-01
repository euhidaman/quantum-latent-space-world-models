# ACCEPT — prospective decision and source-audit priority

UTC: 2026-10-21T08:29:39.327825+00:00
Document: /home/euhid/qiwm_nibi/research_revision/portfolio_v2/observation/POST_J9_DECISION.md
SHA256: 49d19b1a2671162eaa5271e2a3bded3a4ad593f3cf50e85fe324104958e4b098

Scope: mathematical/source/interpretation review only. No numerical experiment, runtime estimate, asset acquisition or execution admission is accepted.

## Decision

The document appropriately leaves numerical expansion unselected. Contact-relevant predictive compression is a legitimate adaptation question; known positive tensors or classical implementability do not disqualify it. However, no efficient new update/learning procedure or demonstrated practical memory/latency constraint has yet been specified. Thus this is an application hypothesis and a bounded source-audit priority, not a sufficiently distinct successor experiment to J2d/F3. The document correctly preserves their failures, J7's fixed negative comparison and J9's narrow failed selection gate. J9 does not rule out matching classical accuracy with fewer bytes.

Its operational-memory discussion is useful: a roughly15KB belief payload is not automatically a deployment bottleneck, and shared perception, retained history, dynamics, caches and temporary arrays may dominate. A meaningful adaptation could improve a Pareto operating point without winning every accuracy metric or proving a new mathematical theorem. Interpret “outperform” in that resource-aware sense. No new scalar capacity sweep, sensor hardening or repeated generic predictive-loss experiment is justified by this document alone.

## Mathematical claims

For fixed positive p=Qb and e=Qdelta with sum(e)=0, expansion gives KL(p||p+e)=one-half sum(e_y squared/p_y)+R. For max|e_y/p_y|<=eta<1, a concrete bound is |R|<=sum(p_y |e_y/p_y| cubed)/(3(1-eta)). This verifies the quadratic form and the stated local remainder qualification. It supplies no uniform rare-outcome bound, learning guarantee, recurrence sufficiency or novelty. The common-query nullspace caveat and separation of objective/optimization/capacity are appropriate. Positivity requires nonzero finite normalization Z; this is an implicit valid-belief assumption, not a new numerical gate.

## Primary-source checks

[DINO-WM v2 Appendix A.4.2](https://arxiv.org/html/2411.04983v2) does report history/causal-mask ablations on PushT and interprets history as potentially capturing dynamical information. That ablation does not establish an irreducible stochastic posterior, a calibrated observation likelihood, or the necessity of a large belief state.

[JEPA-WM v4 Appendix G.1, Action precision Push-T](https://arxiv.org/html/2512.24497v4) supports contact-sensitive action precision as a task motivation. It does not demonstrate hidden friction, stochastic memory requirements or an advantage for quantum-inspired representations. The decision document correctly limits both citations.

I rehashed the two locally pinned official-source files against official_pusht_source_receipt.json: wrapper ed4689253c571c66250503bfaea4c67f3accf88228141096d7de7971f5215942 and environment6ba34790b6c2ce017a76322c2f1c205ef97d4d3b08a620f844a57075c608a723, commit13cf1d9c7e476f53c17714d2e0f1dc239a883ce0. No simulator import or execution was performed.

In the pinned environment, step() lines476–494 applies PD velocity updates and physics substeps; observation lines542–556 exports positions/block angle and optionally agent velocity, not block linear/angular velocity. _set_state() lines646–668 assigns the optional tail to agent.velocity despite its local variable name vel_block, assigns poses, and then advances space by one simulation step. reset() rebuilds the space before calling this setter. The exported vector/setter is therefore not demonstrated as an arbitrary full checkpoint roundtrip. Existing contact/solver-state restoration is not shown. This is a source-interface limitation, not proof of faulty official code or a meaningful hidden-state ambiguity.

## Narrow refinements to carry into the next source audit

1. Treat missing exported fields as a hypothesis about predictive relevance. The pinned setup also sets space.damping=0; effective velocity persistence and substep semantics depend on the pinned physics implementation and configuration. Do not infer that block velocity or contact caches affect the next control-step prediction merely because they exist. Conversely, the paper's history benefit does not prove exact observability from short histories.
2. Full-state serialization is one possible reference route, not a mandatory architecture requirement. A reproducible fresh reset plus complete action-history replay may construct the same internal state and enable branching without exporting every solver field. State the prior/history/observation law and what equality is required. Either route still needs later separately reviewed replay validation before being called a trustworthy reference.
3. Replace “supported explanations” of J7/J9 with “observed comparative outcomes and task-selection conclusions” where causal attribution might be implied. J7 establishes performance of a fixed recipe, not which component caused it. No new numerical work is needed for this wording refinement.

## One concrete next action

Complete the proposed source-level causal reference contract audit: inventory the exact reset, exported observation, dynamics/configuration and dependency semantics; compare full-state restoration with fresh-history replay as candidate reference routes; identify a physically supported ambiguity and a specific practical operating constraint. Deliver a go/no-go contract before proposing any interface execution. This is one finite dependency audit, not permission for a new fit. If the audit yields only a deterministic adequately observed small state with no useful tradeoff, leave this application unselected while retaining the broader representation families as open research options.
