# PushT causal reference audit — no-go for numerical expansion on present evidence

21 October2026. Static source/metadata inspection only; no simulator import, numerical run, installation or asset download. This completes the finite dependency audit requested by independent review082939. It does not declare the simulator defective or reject quantum-inspired representation families.

## Exact inspected artifacts

- Official JEPA-WM commit13cf1d9c7e476f53c17714d2e0f1dc239a883ce0, MIT license. Local environment SHA6ba34790b6c2ce017a76322c2f1c205ef97d4d3b08a620f844a57075c608a723, wrapper SHAed4689253c571c66250503bfaea4c67f3accf88228141096d7de7971f5215942. Both freshly rehashed against the original retrieval receipt.
- PUSHT_SOURCE_CONTRACT_AUDIT.json records method line locations, source hashes, interpreter and dependency metadata. Approved Wall environment exposes NumPy2.2.2+computecanada and Matplotlib3.10.1+computecanada distribution metadata. gym/pygame/pymunk/shapely/scikit-image/OpenCV distribution metadata was not found there. This is not proof that modules are absent from the cluster; no cluster-wide search or import was performed.
- Source defaults are not the exact published evaluation configuration. Wrapper forwards with_velocity/with_target from cfg; that concrete configuration is not established by these two files. Existing BENCHMARK_PROTOCOL_MATRIX.md already records missing executable/goal/split mapping.

## Source-supported causal inventory

| Component | Observed source | Consequence / uncertainty |
|---|---|---|
| Initialization | reset() rebuilds space; seeded positions/angle or reset_to_state; optional velocity tail initialized zero | Controlled initial conditions are available in principle; a posterior prior conditioned on observations is not thereby specified. |
| Command | step(): scale100 default, relative target default, PD gains100/20,100Hz physics/10Hz control | Ten substeps per command under these defaults. Pin actual configuration; do not infer the raw dataset action convention from defaults. |
| Observation | _get_obs(): agent/object positions, object angle, optional agent velocity; image and proprio output | No block velocity export. Rendered pose history may already identify useful dynamics; omitted fields do not prove stochastic uncertainty or a need for a large belief. |
| Reset helper | _set_state(): agent velocity/poses assigned, then one physics substep | Not certified arbitrary full-state restoration. Existing body velocities/contact caches are not explicitly restored; relevance to the next control step remains untested. |
| Physics | _setup(): gravity0, damping0; fixed geometry/body settings | Effective damping/contact semantics depend on pinned PyMunk implementation. Do not assert long-lived hidden momentum from field names. No randomized friction law is specified by this audit. |
| Evaluation wrapper | prepare resets from seed/state; success uses joint position norm<20 and angle<pi/9 | This is initial-goal evaluation, not evidence of arbitrary midtrajectory checkpoint restoration or a belief-scoring protocol. |

## Two candidate reference routes, neither validated here

**A: complete internal-state snapshot.** Specify all relevant body/controller/configuration/random state and solver/contact state, then validate uninterrupted versus restored branch equality at contact/noncontact cases. Bitwise or fixed numerical tolerance must be chosen before execution. Exported pose vector is insufficient evidence of this route.

**B: reset and full-history replay.** Given fixed executable/dependencies, exact initial conditions, seed and every past action, reinstantiate and replay to the branching time, then apply a counterfactual suffix. This can reconstruct hidden simulator state without serializing it, subject to reviewed determinism checks. Full replay has history-dependent computation; if an algorithm retains history for inference, count it as memory. Reference-only evaluation replay is separately costed. It does not reveal simulator truth to the model.

Both routes supply conditional forward dynamics only. A belief experiment still needs a justified prior over hidden states/parameters and a common observation likelihood or validated learned representation. Pixel determinism/short history does not establish an irreducible outcome distribution; a pose decoder alone does not define p(image|state). No posterior uncertainty is manufactured by adding arbitrary noise after inspecting comparative results.

## Practical mechanism and decision

Contact-sensitive pushes are a real task motivation, but current sources/assets do not establish: (i) unresolved predictive ambiguity after a strong common history frontend, (ii) a trusted generative likelihood/reference, (iii) a deployment constraint under which compressed belief memory or update cost matters relative to perception/dynamics, or (iv) a specific efficient adaptation beyond already tested/known predictive compression.

Therefore **NO-GO for a new fit or simulator profile now**. Installing dependencies or creating arbitrary hidden friction would not resolve these scientific gaps by itself. No numerical request is reserved, including the prior hypothetical .05CPUh profile envelope. This is an application-selection decision, not an external permission blocker or a broad representation rejection. A later distinct contract may reopen the application with a concrete informative question and reviewed controls; no new user permission is needed for routine design within standing scope.

Keep J9's narrow classical adequacy result, J7's negative recurrence, J2c's strong tree control, J2d/F3 failed numerical gates and F4's classical advantage. Useful adaptation remains possible, but current evidence does not justify another small generic predictive-loss or scalar-capacity fit. No main-track/SOTA/uncertainty/planning claim follows. No asset request is currently precise or scientifically justified enough to send to the user.

## Resource and handoff

This audit used lightweight AST/hash/distribution-metadata reads only; zero new Slurm allocation. All historical jobs already accounted: remaining3.568888889GPUh/9.640833333CPUh, zero reservations; closure allowance unchanged. Next research action is to identify one externally specified task and operating constraint with a tractable reference, rather than install or run this unselected candidate. If no such task is defensible, numerical work remains unselected while mathematical/literature synthesis continues. No automatic background monitoring or wake mechanism exists.

Final independent static review: ../../reviews/pusht_source_contract_final_review_20261021T083244Z.md ACCEPT. Main read it and incorporated editorial qualifications. No runtime certification or numerical admission. Task-selection card: CONTACT_TASK_SELECTION_CARD.md.
