# Research thesis — prospective, 2026-10-20

## Evidence boundary

**OBSERVED:** the untouched action-conditioned Wall baseline loads and rolls out correctly. The auxiliary PSC/TT pilot is completed and preserved; it is not a predictor replacement. The subsequent dense purified/orthogonal replacement fits improve their training objective, but both lose to input persistence on reused development trajectories. Recorded-action mean feature MSE is approximately1.885 versus persistence0.514333; normalized proprio MSE approximately0.575–0.600 versus0.080005. The paired family ranking varies. These pilots establish neither useful world modelling nor SOTA.

**ORIGINAL PROPOSAL:** read-only `/home/euhid/qiwm_migration/QIWM_MATHEMATICAL_FOUNDATIONS.md`, especially §§1–5,13–14, proposes structured joint predictive beliefs, valid action channels and observation instruments, eventually locally purified slot chains with cost-controlled comparisons against nonnegative TT and classical predictors. Historical migration outcome paragraphs are not new Nibi evidence; migration remains stopped.

**IMPLEMENTED:** a dense16x4 complex factor, action-conditioned unitary evolution, diagonal population readout and deterministic neural feature/proprio decoder. No observation filtering, stochastic outcome likelihood, tensor-chain compression, object association, calibrated uncertainty or control experiment is implemented by this core. Its generic real orthogonal control is not an exact realification of the complex model.

**HYPOTHESIS:** a structured probabilistic recurrent memory might improve prediction of ambiguous action-dependent outcomes at a fixed effective state and computation budget. This remains unsupported. Current Wall data has one geometry, strong proprio input and no declared multimodal target; it cannot settle that hypothesis.

## Three directions, ranked before diagnostic results

Scores1–5 are reasoned priorities, not evidence or acceptance predictions.

|Rank / direction|Motivation|Novelty confidence|Falsifiability|Practical value|Compute feasibility|Decisive weakness|
|---|---:|---:|---:|---:|---:|---|
|1. Structured action-conditioned recurrent memory with valid observation updates, inside a spatially competent predictor|5|2|5|4|3|Could be an ordinary normalized recurrent filter with a different parameterization|
|2. Locally purified joint slot dynamics versus nonnegative TT at matched measured resources|4|2|4|4|2|Prior rank separations already exist; task must genuinely require joint ambiguity and local readouts|
|3. Pure unitary density-state visual prediction with phase ablations|3|1|4|3|4|Direct UWM-JEPA/QSWM overlap; full-state spectral constraint; output uncertainty need not be fixed|

**Leading direction:**1, conditional on basic predictive competence. The proposed contribution would be an empirically falsifiable account of when a valid structured memory/filter earns its cost in action-conditioned visual prediction, not “the first density-matrix world model.” The first investigation repairs the competence prerequisite using classical controls. Direction2 is a possible later specialization, not an additional campaign. Direction3 is a required ablation rather than the central novelty claim.

The strongest alternative explanation is ordinary spatial information retention plus easier residual fitting. Further alternatives: larger effective state, normalization, identity initialization, regularization, decoder capacity, more history or tuning. Controls must address these before attributing gains to coherence or purification.

## Mathematical specification and status labels

### Current dense model — DERIVED FROM IMPLEMENTATION

Let z0∈R^(P×F), P=256,F=384 be frozen DINO features; u0∈R² normalized proprioception; at∈R^10 concatenates five normalized raw2D actions. The bridge mean-pools patches, concatenates u0, maps386→64→128, reshapes into H∈R^(32×4), and normalizes its Frobenius norm. A=H[0:16]+iH[16:32], ρ=AA†, trρ=1.

Storage is2dr=128 real scalars for d16,r4. Generic exact-rank4 density matrices have2dr−r²−1=111 real degrees of freedom; normalized factors have127 before removing the16-dimensional U(4) right gauge. Rank≤4, positivity and trace follow directly from factorization. A→AV for unitaryV preservesρ; a global phase is included. Rank-deficient strata have smaller dimension. A reduced subsystem of a joint unitary model can change spectrum; this restriction concerns the full density carried by the current model. A simultaneous change of basis in state, transitions and measurements preserves predictions; basis-dependent “coherence” is not identifiable without a fixed operational interface.

G(at)=.05Σ_j c_j(at)Bj is skew-Hermitian, U=expG, A′=UA. The action MLP is10→32→256; its final head is zero initially. Hence both old arms initially have identity evolution, correcting the auxiliary pilot’s retention confound. An exact unitary preserves singular values ofA and the rank/eigenvalues/purity/von Neumann (spectral) entropy ofρ. Basis-outcome Shannon entropy can change under rotation; spectral entropy is not generic predictive uncertainty. It can rotate populations but cannot implement arbitrary dissipative dynamics or Bayesian evidence assimilation. A learned neural readout can conceal this restriction but does not remove it from the state dynamics.

Readout pi=Σα|Aiα|², Σpi=1; p→64hidden values, concatenated with fixed patch coordinates, decoded toPF features and2proprio coordinates. These p values are internal basis probabilities, **not calibrated probabilities of Wall coordinates or futures**. A neural regression decoder has no normalized observation likelihood. Training minimizes featureMSE+.1proprioMSE over open-loop H3 targets, with future observations only in the loss. No host predictions enter inference.

Bridge cost O(PF+386·64+64·2dr); dense generator/exponential cost O(d⁴+d³) with the explicit d²basis bank (the current einsum is not a specially optimized structured assembly); application O(d²r), readout O(dr). Current positional decoder cost O(P·68·64+P·64·F), often dominant. State O(dr), basis storage O(d⁴), activations and BPTT O(H) in horizon; total bytes must include features/decoder/optimizer, not justA. FLOP-equivalent costs require real arithmetic factors for complex operations.

### Exact classical equivalence — DERIVATION / correctness test

For U=X+iY and A=B+iC,
R(U)=[X −Y;Y X], R(A)=[B;C], and R(UA)=R(U)R(A).
R(UV)=R(U)R(V); R(expG)=expR(G). UnitaryU gives real orthogonalR(U), constrained to commute with the complex structure J=[0 −I;I 0]. The readout isΣα(Biα²+Ciα²). Thus the same model, loss and gradients are representable with real arithmetic exactly; finite precision is tested separately. The existing generic SO32 edge-basis family does not share this structural restriction or effective tangent dimension.

Consequently distinguish mathematical equivalence, inductive bias, parameter/compute efficiency, and empirical performance. There is no quantum computational advantage on classical hardware. A complex-versus-unrestricted-real experiment tests constraints/optimization, not access to otherwise impossible numbers.

### Candidate filtering extension — PROPOSED, not implemented or approved for training

Keep spatial observation memory with identical access/decoder in all arms. Map observed history z≤t,a<t into a low-rank factorAt. Blind prediction uses only previous state and supplied actions. For fixed externally supplied action/context, choose K1..Km withΣKk†Kk=I and Φa(ρ)=ΣKkρKk†.
One constructive parameterization stacks K blocks into an md×d isometry Q from thin QR of a full-column-rank matrix; Q†Q=I proves trace preservation, and each KρK† is PSD. QR rank/phase conventions and near-rank-deficiency require checks. The state update is linear inρ only when its operator does not depend onρ.

Factor update A−=[K1A … KmA] preserves PSD and trace, but increases rank storage to mr (capped by d only after exact factor reduction). Dense QR/channel assembly costs O(md³); multiplication O(md²r); storingA− costs O(dmr). A truncated rank-r SVD ofA− costs O(d·mr·min(d,mr)) in the dense bound. Renormalized truncation is nonlinear; it is not the exact channel.

For observation outcomes y in a **declared finite alphabet**, an instrument Iy(ρ)=Σα Myα ρ Myα† withΣyαMyα†Myα=I gives p(y|history)=trIy(ρ) andρ+=Iy(ρ)/p(y). Nonnegative normalized likelihood and PSD follow; condition only on actually observed y. A point-valued MSE feature target is insufficient to learn calibrated outcome probabilities. A continuous observation model instead needs a normalized density with an explicitly defined measure. A visual feature-conditioned “measurement” chosen after seeingy does not automatically satisfy completeness.

A compression statement that is safe to use: for normalized factorsX,Y, ||XX†−YY†||1≤2||X−Y||F, by expanding(X−Y)X†+Y(X−Y)† and Schatten Hölder. Measurement total variation≤half the trace norm. This is our derivation, not the disputed coefficient in a historical preprint. Canonical local truncation errors must be related to a global factor error before using it; see COMPRESSION_BOUND_AUDIT.md. No compression advantage is currently measured.

### Mechanistic prediction and falsifiers — CONJECTURE

After competent spatial prediction is established, a low-rank channel/instrument memory should preserve action-relevant ambiguous hypotheses during observation gaps and update outcome probabilities when evidence returns, at lower measured cost than the strongest validation-selected classical filter.
Primary future mechanism endpoint: held-out **joint** outcome log score on simulator-defined ambiguous outcomes; secondary calibration and common-planner success. Rank, latency and calibration claims require their own comparisons.

Falsify/weakly support as follows: no improvement over a normalized GRU/RSSM or nonnegative stochastic belief under matched information/tuning/resources; improvement disappears with a shared stronger decoder; exact realified model differs beyond numerical tolerance; pure unitary performs equally under changing uncertainty; performance comes entirely from initial-feature skip. Any of these prevents a phase/purification claim. Dephasing changes capacity and optimization, so it is not a clean isolated “quantumness” switch.

## Publication target

An ICML main-track methods/analysis paper is the provisional best fit **if** the mechanism and practical value survive. Current evidence is insufficient. A recognized visual-control comparison and a meaningful ambiguity/generalization setting are missing; no paper-scale campaign is authorized. See LITERATURE_MATRIX.md, EXPERIMENT_PLAN.md, CLAIM_EVIDENCE.md and VENUE_READINESS.md.

## Adaptive evidence update — 2026-10-20

**Observed:** conditional least-squares head fitting reduced tiny visual error by only6–7%; fixed longer recurrent training improved tiny fit but worsened development errors for the two continued seeds. All Round1 competence/action gates failed. The cached original host is much more accurate under this metric, but is not a resource/data-matched reproduction. See adaptive_feasibility_v1/ROUND1_REPORT.md.

**Prospective dependency test:** a single train-only anchored state-conditioned kernel readout retains frozen recurrent proprio predictions. True future state is queried only in a separately labeled oracle diagnostic. This tests one shared visual-readout/coverage limitation; it changes the readout prior and can add substantial coefficient storage, exploits one geometry and existing proprio, and cannot establish a quantum mechanism or a general world model. It is supporting diagnosis, not the proposed main-track contribution.

**Derived limitation:** action-conditioned Bayes squared-error improvement measures conditional-mean information, not all distributional information. Equality of conditional means does not imply conditional independence; see adaptive_feasibility_v1/ACTION_INFORMATION_NOTE.md. No uncertainty claim can be inferred from the current MSE-only deterministic setup.

**Round2 observed update:** the proposed readout dependency test is now complete and negative for development competence (ROUND2_REPORT.md). Improvement of tiny conditional fit does not generalize; no new quantum comparison is justified. Finalround tests raw timing/cache consistency before any further architecture proposal.

## Final adaptive decision

The three-round programme closes with failed competence gates and unresolved raw image/state semantics (adaptive_feasibility_v1/PROGRAMME_REPORT.md). No new quantum comparison is justified. The proposed contribution remains a **hypothesis**: a valid structured action-conditioned memory improves ambiguous visual prediction at matched information and measured resources beyond a competent spatial classical recurrent predictor. No present experiment establishes novelty or that benefit. A source-convention screen is the smallest proposed dependency test; a main-track campaign remains separately costed/unapproved.
