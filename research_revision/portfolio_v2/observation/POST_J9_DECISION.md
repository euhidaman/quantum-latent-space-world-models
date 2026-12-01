# Post-J9 task, reference and tradeoff decision

21 October 2026. Prospective research decision; no executable experiment, reservation, asset request or scientific result is implied. F3–J9 stay closed, as do earlier J2b/J2c/J2d. This is a targeted synthesis of the existing portfolio, not a new literature survey.

## Decision in one sentence

Investigate **prediction-oriented compression of a contact-conditioned belief** as a possible adaptation of positive tensor memory, but leave numerical expansion unselected until a common observation model and trustworthy counterfactual reference can be specified for an externally useful task.

The proposed contribution would be a learning/compression procedure preserving contact-relevant future distributions per unit of operational memory, not new quantum mathematics. It must improve a practically relevant accuracy/resource tradeoff against an equally prediction-trained classical representation, rather than necessarily winning every metric. Existing ingredients and real-valued implementability do not reject it; neither supplies evidence of value.

## Why this is the next research question

J7's fixed constructive truncation is numerically correct but loses accuracy, retained bytes and instrumented cost to a categorical mixture. F3's qualified descriptive objective effect suggests a training-objective question, while F4 and F3's failed replay forbid treating it as demonstrated amplitude superiority. J9 confirms joint correlations matter yet K32 is already accurate (mean TV .00011594). Its failed frozen regime gate remains failed. No harder occluder, smaller classical K, revised threshold or tensor fit is selected to rescue it. J9 did not test whether another representation could match K32 with fewer bytes; that frontier remains open, but ~15KB numeric state without a demonstrated deployment constraint is not presently a persuasive practical bottleneck.

**Explanation level:** the tested recipe comparison and fixed task-selection result are observed outcomes of J7/J9, not causal identification of which component caused them. Neither establishes a family capacity theorem. Earlier J2b already tested graph-contact scaling; the stronger J2c dynamic classical tree then won all48 comparisons. J2d predictive refinement failed its numerical gate and its descriptive improvement missed its10% criterion. Repeating those recipes is not the proposed next step: a contact application would need a physically grounded causal sensor/reference and a distinct efficient learning or integration procedure. F3's immediate compression errors already favored the exponential comparator, so own-recurrence input shift alone cannot explain its result. Optimization, representation and recurrence effects remain partially confounded. J8's failed profile supplies no completed representative comparison.

## External task and causal contract

Contact manipulation supplies an independently motivated prediction problem: a commanded pusher can miss or engage an object, changing its future pose sharply. This matters to choosing a push, not merely reconstructing a hidden probability vector. DINO-WM v2 Appendix A.4.2 links history and causal masking to PushT performance; JEPA-WM v4 Appendix G.1's action-precision analysis describes contact sensitivity. These are published task motivations, not evidence of quantum benefit or proof that the standard task needs stochastic memory.

Candidate causal path:

1. Available image history and pusher commands/proprioception only → one common perception/likelihood model.
2. Owned recurrent belief over object pose/motion and only physically justified hidden variables → common action-conditioned contact transition.
3. Fixed, prospective action sequences → distribution of future object pose and contact/no-contact events. Future images, simulator state and reference beliefs are evaluation/training targets only, never inference inputs.

Short image history can leave velocity uncertain. Additional hidden friction, randomized physics or occlusion is **not assumed to exist in standard PushT**. Adding it would define a separate controlled task whose relevance and data law must be justified before execution. Correlation alone is insufficient: it must affect the declared predictive decision after a competent classical method has received the same history.

For simple rendered geometry, use an explicit pose/centroid frontend as a strong control; V2's centroid victory over DINO remains visible. The approved DINO encoder is retained as an available common learned frontend, not presumed necessary. Its features do not automatically define a likelihood. All retained frames/features count as memory. A comparison changing frontend and belief simultaneously cannot isolate the mechanism.

## Mathematical mechanism — derived, not a novelty claim

For a normalized finite belief b and a fixed action query with column-stochastic future-outcome matrix Q, predicted outcomes are p=Qb. A valid compressed belief b+delta has sum(delta)=0. If all p_y>0 and relative perturbations are small,

    KL(Qb || Q(b+delta))
      = 1/2 delta^T Q^T diag(1/p) Q delta + O(||Q delta / p||^3).

This follows by expanding -log(1+(Q delta)_y/p_y); the first-order term vanishes. The remainder notation is local for a fixed finite positive p, not uniform as p approaches zero. For several fixed queries, sum the corresponding forms with predetermined weights. State-space norm truncation and this predictive metric generally differ. Directions in the common kernel of the query maps are invisible to those queries, but need not remain irrelevant after a new observation or action. A small query suite is not automatically a sufficient recurrent state.

A positive factorization q(x)=sum_a |X(x,a)|^2/Z with finite Z>0 constrains valid beliefs; an algorithm could optimize its bounded factors using predictive losses on its own training recurrence. Pure amplitudes, mixed purifications and nonnegative probability factors are different candidate capacities. This is a proposal, not an implemented improvement. Exact complex-to-real equivalence is a correctness control. Any benefit could come from the objective, optimizer, capacity or normalization rather than phases/purification.

Closest classical prior includes value-directed POMDP compression and predictive-state filtering, already verified in LITERATURE_MATRIX.md. Squared-TT filtering is also prior art (Zhao–Cui 2024). Generic prediction-aware compression or positive tensor filtering cannot be claimed as new. A defensible contribution would require a specific efficient update/learning adaptation plus useful evidence under matched controls.

## Trusted reference and strongest controls

A fully observed deterministic simulator rollout is a conditional transition oracle, **not** a posterior over hidden state given images. A reference must either enumerate a specified finite generative model or use independently converged integration/particles under a declared sensor/physics law. Quantization and approximate-reference error must be separated from compression error. Standard PushT samples do not themselves supply counterfactual posterior labels.

Strong controls: physics-informed particle/mixture inference with matched observation and transition; a competent classical recurrent predictor for learned dynamics; nonnegative/probability tensor or predictive-state memory trained with the same predictive objective where meaningful. Do not transfer J9's factorized exact-mixture closure to interacting contact dynamics. Compare operational bytes, shared model/caches/context, temporary memory, end-to-end update/query time and training cost; equal rank or coefficients alone is insufficient.

Freeze independent trajectory development/confirmation splits, query distribution and proper outcome score before any fit. Include state reconstruction only as a diagnostic, and one-step versus recurrent outcomes separately. A representation-by-objective comparison is preferable to attributing a new predictive objective solely to the purified arm. A practical optimization track may use suitable disclosed procedures; controlled ablations must keep tuning opportunity comparable. No planning benefit claim without a common planner evaluation.

## Feasibility audit of assets — no execution or downloads

Official JEPA-WM source at commit13cf1d9c7e476f53c17714d2e0f1dc239a883ce0 is already saved, MIT license, with hashes in literature/sources_20261020/official_pusht_source_receipt.json. Reinspection of pusht_env.py.reference shows PD action stepping in step(), image/proprio observations, and _set_state() assigning agent velocity from the optional state tail. That routine is **not evidence of restoration of all block linear/angular velocity and simulator contact state**. A reproducible counterfactual reference cannot assume the existing exported observation vector is a full checkpoint. This is an interface limitation to resolve, not a claim that the official environment is defective.

Approved Wall data/checkpoints provide no validated contact/hidden-physics likelihood for this proposed question. PushT dataset/checkpoint downloads remain unapproved. The existing paper-level benchmark matrix is retained; no local simulator run, new package installation or data acquisition occurred in this synthesis.

## Continue / revise / retire and cost

- Continue design if a physically justified ambiguity, common likelihood, trustworthy reference and relevant storage/latency constraint can be specified. The source-level full-state/observation contract audit is completed and independently accepted083244; it did not establish a justified executable. CONTACT_TASK_SELECTION_CARD.md records the resulting application-selection decision. Do not repeat that audit or fit first.
- Revise if a strong classical filter already meets the practical requirement: identify a genuinely useful lower-cost operating point or select a different externally motivated task. Do not manufacture poor controls.
- Retire the selected application if its ambiguity is absent or its reference cannot be validated at reasonable cost. This retires an application, not the amplitude/density family.
- A plausible future prerequisite envelope is at most .05 CPU core-hours for a bounded simulator-interface profile plus independent replay, zero GPU, **conditional on reviewed code and realistic measured requests**. This is a planning ceiling, not a reservation or validated runtime estimate. No training cost is asserted before profiling. Preserve global closure .02GPUh/.10CPUh. Current remaining3.568888889GPUh/9.640833333CPUh is not itself a rationale to run.

Numerical expansion is currently unselected on scientific/interface grounds, not because standing authorization ended. No user action or new asset approval is presently required; no external blocker is invented. Other portfolio directions remain open for a concrete different mechanism/task, without ceremonial parallel runs.

## Sources and evidence

- [DINO-WM v2, Appendix A.4.2](https://arxiv.org/html/2411.04983v2): history/causal-mask evidence; does not supply a posterior likelihood.
- [JEPA-WM v4, Appendix G.1](https://arxiv.org/html/2512.24497v4): action/contact precision motivation; standard protocol remains separate from a proposed belief task.
- Existing verified classical compression/filtering sources: ../../LITERATURE_MATRIX.md and ../../literature/source_notes.md.
- ../dynamic_reference/REPORT.md; ../recurrent_compression/REPORT.md; ../fourier_amortization/REPORT.md; ../fourier_oracle/REPORT.md.

## Independent design review and completed source audit

Review ../../reviews/post_j9_decision_review_20261021T082939Z.md ACCEPTS prospective reasoning only. Its three refinements are incorporated: causal attribution narrowed, missing exported fields do not establish relevant uncertainty, and reset-plus-complete-history replay is an alternative to full-state serialization. The finite source audit is now PUSHT_CAUSAL_REFERENCE_AUDIT.md with hash-bound static metadata in PUSHT_SOURCE_CONTRACT_AUDIT.json. No new numerical package is admitted.

Review083244 accepted the completed static audit and scoped prioritization. A common generative likelihood/posterior oracle is a requirement of this proposed belief test, not every possible learned world-model contribution. CONTACT_TASK_SELECTION_CARD.md closes the present application selection without numerical expansion.
