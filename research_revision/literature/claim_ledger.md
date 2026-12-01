# Claim-to-source ledger

Statuses: **SOURCE-SUPPORTED** means the stated paper/release passage was read; **DERIVED** is an explicit consequence with assumptions; **PROPOSED** is our design; **OBSERVED** is a local project fact; **UNVERIFIED** is a dependency or unsupported extrapolation. A source can support a narrow statement without supporting the proposed Nibi outcome.

| Claim ID / status | Supporting location and exact scope | Assumptions / applicability to QIWM |
|---|---|---|
| J1 / SOURCE-SUPPORTED | [I-JEPA CVPR 2023 §3](https://openaccess.thecvf.com/content/CVPR2023/papers/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.pdf): masked target blocks, full-image EMA target encoder, stopped target, squared feature error. | Within-image features; no action semantics or calibrated distribution. Host candidate only as encoder. |
| J2 / SOURCE-SUPPORTED | [V-JEPA arXiv:2404.08471 HTML §3, Eq. 1](https://arxiv.org/html/2404.08471): masked spatiotemporal feature prediction with `L1` to stopped EMA target. | Video context is observational, not action intervention; released encoder does not imply action model. |
| J3 / SOURCE-SUPPORTED | [V-JEPA 2 v1 §2 Eq. 1 and §3 Eqs. 2–4](https://arxiv.org/html/2506.09985): video pretraining then separate frozen-encoder action predictor; §3 specifies DROID, 7D state/action and feature geometry; §4 reports real-arm planning. | Recorded manipulation and paper's camera/action setup; neither target uncertainty nor Wall compatibility follows. Asset bytes/runtime here unverified. |
| J4 / SOURCE-SUPPORTED | [V-JEPA 2.1 v3 §2.3 Eq. 2 and §3.4](https://arxiv.org/html/2603.14482): context loss/deep supervision and a separately trained navigation diffusion predictor evaluated open-loop. | Exact navigation checkpoint not verified in official release; encoder weights alone cannot run that planner. |
| J5 / SOURCE-SUPPORTED | [JEPA-WM v4 Eqs. 1–5, §5.3 Table 1](https://arxiv.org/html/2512.24497): frozen visual encoders, action-conditioned predictor and goal planning; rendered Wall small DINOv2-S vs recorded DROID larger DINOv3-L. | Paper task outcomes are its own, not Nibi reproduction or multimodal belief evidence. TMLR proceedings metadata remains unverified. |
| J6 / SOURCE-SUPPORTED | [JEPA-WM model card/file](https://huggingface.co/facebook/jepa-wms/blob/main/jepa_wm_wall.pth.tar) and [commit](https://huggingface.co/facebook/jepa-wms/commit/9b9c41ef249466630dbf1a20e78391865d07b3b9): public Wall checkpoint listed at 212 MB, repo CC-BY-NC-4.0, file SHA in approval register. | File listing does not establish full dependencies, runtime, accurate local byte size or license for other assets. Subsequently approved and verified locally; see DOWNLOAD_APPROVALS.md. |
| J7 / SOURCE-SUPPORTED | [JEPA-WM dataset card](https://huggingface.co/datasets/facebook/jepa-wms/blob/main/README.md) and [Wall tree](https://huggingface.co/datasets/facebook/jepa-wms/tree/main/wall): gated zip, CC-BY-4.0 card, 224px RGB/2D state/action metadata; tree flags Pickle imports. Authenticated metadata/HEAD now confirms revision `6116f042ae7ae4c8e3f1fd2f194f432615664182` and 1,668,205,895 bytes; see [metadata record](../asset_metadata.json). | User access and exact download approval recorded; archive downloaded and hash-verified, expanded metadata size58,963,686,178 bytes. Only bounded tensor members are read with weights_only=True; custom config object is not loaded. Scientific scene ambiguity remains unverified. |
| W1 / SOURCE-SUPPORTED | [DINO-WM PMLR 267](https://proceedings.mlr.press/v267/zhou25t.html) and [arXiv v2 §3/appendix](https://arxiv.org/html/2411.04983): frozen DINOv2 features, action predictor and visual-goal planning, rendered Wall/Push-T. | Original host fallback; published tasks do not validate QIWM joint uncertainty. |
| T1 / SOURCE-SUPPORTED | [Glasser et al. 2019 §§2–4, Propositions 1–5](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf): definitions of nonnegative TT, Born and LPS; particular rank separations; some pairs incomparable. | Finite discrete distributions and exact representation ranks. No neural optimization, action dynamics or general speed advantage. |
| T2 / SOURCE-SUPPORTED | [Werner et al., PRL 116.237201](https://www.research.unipd.it/retrieve/e14fb26f-89f5-3de1-e053-1705fe0ac030/PhysRevLett.116.237201.pdf): locally purified tensor representation preserves positivity for open 1D quantum-system simulation. | Positivity technique can inform M2; physical evolution/error guarantees do not apply automatically to a learned world model. |
| H1 / SOURCE-SUPPORTED | [Learning HQMM, AISTATS 2018](https://proceedings.mlr.press/v84/srinivasan18a.html); [Adhikary et al. AISTATS 2020 Definition 6](https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf): Kraus completeness constrains valid discrete HQMM updates. | Our M3–M4 impose comparable constraints for fixed external context, but are a new neural conditional architecture. |
| H2 / SOURCE-SUPPORTED | [Quantum Tensor Networks... arXiv:2010.10653 Theorems 4.1–4.2](https://arxiv.org/html/2010.10653): representation correspondence for uniform/non-terminating stochastic-process models under paper's conditions. | Nonuniform action-conditioned filters with learned features fall outside the direct theorem. |
| C1 / SOURCE-SUPPORTED | [PlaNet ICML 2019](https://proceedings.mlr.press/v97/hafner19a.html): recurrent stochastic latent dynamics for planning from pixels. | A credible classical alternative; not matched to our data until implemented. |
| C2 / SOURCE-SUPPORTED | [Scene Transformer](https://openreview.net/pdf?id=Wm3EA5OlHsG), [MotionDiffuser CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/papers/Jiang_MotionDiffuser_Controllable_Multi-Agent_Motion_Prediction_Using_Diffusion_CVPR_2023_paper.pdf): learned joint multi-agent futures. | Joint prediction is existing prior art; their datasets/compute do not transfer as QIWM outcomes. |
| N1 / SOURCE-SUPPORTED | [UWM-JEPA arXiv:2605.25313](https://arxiv.org/html/2605.25313) describes density latent/unitary rollout on a controlled task. | Preprint narrows novelty; independent result verification and method comparability incomplete. |
| N2 / SOURCE-SUPPORTED | [FactorJEPA arXiv:2608.01049](https://arxiv.org/html/2608.01049) describes factorized crowded-scene prediction. | Preprint narrows novelty; release and claimed outcomes not locally reproduced. |
| M1 / DERIVED | For nonzero `A`, `rho=AA†/||A||²`: `v†rho v=||A†v||²/||A||²≥0`, `rho†=rho`, `tr rho=1`. See [math spec M1](../MATHEMATICAL_SPEC.md). | Finite complex matrix and nonzero denominator; correctness fixture, no predictive claim. |
| M2 / DERIVED | For a fixed context, `Σ_i K_i†K_i=I` gives a trace-preserving positive Kraus sum; summing observed instrument outcomes gives the unconditional channel. See [M3–M4](../MATHEMATICAL_SPEC.md). | If neural operators depend on current `rho`, a single linear CPTP map claim fails. Numerical constraints still need tests. |
| M3 / DERIVED | A deterministic feature map cannot distinguish two histories with identical input features; equal input implies equal deterministic output. See [review §D](../JEPA_QUANTUM_LATENT_REVIEW.md). | More raw history or encoder change may recover information; phase/larger lift alone cannot. |
| P1 / PROPOSED | PSC vs nonnegative TT under matched input/labels/budget, proper joint score and resource frontier; [protocol](../EXPERIMENT_PROTOCOL.md). | Needs independent ambiguous task, audited split, approved assets/compute and measured variance. |
| O1 / OBSERVED | [Nibi tests](../../TEST_REPORT.md), [spec](../../SPECIFICATION.md), [code](../../src/qiwm_nibi/models.py): 42 CPU checks across initial full run and targeted rerun; tiny two-site static implementation. | Does not establish integrated host, baseline reproduction or Stage 0 programme completion. |
| U1 / UNVERIFIED | Remaining: task-compatible ambiguity data and durable storage for large irreplaceable artifacts. Archive size, approved encoder, official source commits and bounded runtime setup are now recorded in STATUS.md. | Blocks corresponding future scientific/storage decisions, not the approved baseline; see [approval register](../DOWNLOAD_APPROVALS.md). |

Any manuscript claim of superiority must refer to a later measured, versioned protocol outcome, not T1's existence theorem or an unverified JEPA checkpoint listing.

## Continuation claim amendments (previous records retained)

| ID/status | Evidence | Implication |
|---|---|---|
| J8 / SOURCE-SUPPORTED | JEPA-WM v4 AppendixG.1: prediction-loss agreement need not imply matching planning behavior. | Candidate costs do not establish control utility. |
| H4 / DERIVED | Local unitary spectrum preservation; code auxiliary.py and CPU dense-oracle tests. | PSC/TT differ in dynamics class; parameter counts alone do not isolate a quantum mechanism. |
| T3 / SOURCE-SUPPORTED | Glasser §4 exact-rank comparisons, §5 Eq9 fitting; approximate representation left open. | No theorem-backed expected pilot advantage. |
| O2 / OBSERVED | Baseline24567810 verified and independentlyACCEPTED; BASELINE_REPORT.md. | Bounded frozen latent interface, not planning or replacement. |
| O3 / OBSERVED | Metadata24586967:1920unique exact trajectories,onegeometry. CPU24587334:7tests pass. | Within-layout engineering only; no ambiguity/scenario independence demonstrated. |
| P2 / PROPOSED | StageC1-v1 frozen12/4trajectory split; learned PSC/TT support stage. | No training result yet; final checkpoints only and no score-based protocol adjustment. |

| T4 / SOURCE-SUPPORTED + DERIVED | [Wernerv2 Lemma6/Eq56](https://arxiv.org/pdf/1412.5746v2), canonical compression; [local audit](../COMPRESSION_BOUND_AUDIT.md) supplies independent bound/counterexample. | Canonical/global errors required. Do not reuse v2 Eq20 coefficient; published correction status unverified. No current pilot compression. |

| S1 / SOURCE-SUPPORTED + DERIVED | Gneiting & Raftery2007 §3 Example3/§4.1 Eq19, DOI10.1198/016214506000001437; [audit](../PROPER_SCORE_AUDIT.md). | Log score is strictly proper under its stated conditions; our flooredNLL is not globally strictly proper. No calibrated-uncertainty claim follows from lower pilot loss; frozen metrics unchanged. |

| R1 / SOURCE-SUPPORTED | [Arjovsky et al.2016](https://proceedings.mlr.press/v48/arjovsky16.pdf), §2 Eq3; §4.1 Eq7. | Recurrent conditioning and realification are established context; no direct belief-model performance theorem. |
| O4 / OBSERVED | [Final pilot report](../PILOT_REPORT.md), job24630416 and independent final ACCEPT. | Four runs pass; lower PSC meanNLL, lower TT meanfeatureMSE and faster measured training, trajectory772 reverses NLL ranking. Within-layout only. |
| O5 / OBSERVED, descriptive after run | Saved host-only candidate audit and floor audit in the training home run. | Same host/auxiliary ranking; no saved observed-label floor activation. Neither proves planning utility or calibration. |
| D5 / DERIVED / mechanism UNVERIFIED | Zero-output transition limit in auxiliary.py: PSC identity versus TT uniform mixing. | Raw initialization match does not isolate quantum effects. No memory-matched causal control or core replacement was run. |

| R2 / SOURCE-SUPPORTED + DERIVED | Wisdom etal.2016 final §3 Lemma3.1/Theorem3.2; source_notes core capacity entry. | Dimension/coverage distinguishes transition families; equal parameter counts and matched initial memory do not establish equal observable capacity or a quantum mechanism. |
| P3 / IMPLEMENTED, execution VERIFIED | Frozen core_profile_v1 protocol; CPU24632748 and corrected GPU24634366; independent final ACCEPT20261020T034945Z. | Host-free inference; same decoder/input/history and identity initial retention. Correctness/profile only; both failed allocations preserved/accounted. See CORE_PROFILE_REPORT.md. |

| D6 / DERIVED | A fixed smooth actionMLP maps10 input coordinates into256 coefficients. Complex matrix realification is a structured real operator (Arjovsky2016 Eq7). | A complete generator basis does not prove the fixed action-conditioned map is onto; classical simulation and different reachable families remain explanations. No protocol change. |

| H5 / SOURCE-SUPPORTED + DERIVED | Srinivasan2018 §3.2/Eq9 versus current latent_core.py regression decoder; source_notes boundary entry. | Valid density and normalized latent readout do not establish a calibrated observation likelihood or HQMM filter. Current profile has neither observation instrument nor dissipative channel. |

| D7 / DERIVED, not new coordinate measurements | Identity-phase commutator derivation in core_profile_v1/IMPLEMENTATION_NOTES.md and independent prospective review20261020T031802Z. | All16 purified diagonal coefficients are initially first-order invisible to the readout; matched memory does not match gradient geometry. Active profile unchanged. |

| O6 / OBSERVED | CPU/GPU reports and independent saved-tensor audit; CORE_PROFILE_REPORT.md. | Both72482parameter arms pass frozen correctness gates, including matched50-step initial retention. Four trainingwindows/one seed; no validation-quality result. |
| O7 / OBSERVED | GPU24634366 ten timed steps/arm:12.853ms purified,11.963ms orthogonal; recorded step allocatedpeak90.057MiB sharedprocess. | Timing repeats are not independent scientific units; encoder excluded, no wholeprogram/device/isolated-arm memory measurement. |
| P4 / PROPOSED, not authorized | core_profile_v1/TRAINING_COMPARISON_PROPOSAL.md, measured cost appendix. | Twoarms×threepairedseeds×500updates; proposed4min request/.10GPUh .20CPUh campaign. Batch4 cost extrapolated, not measured. Requires separate scope approval and frozen package review. |

| H6 / SOURCE-SUPPORTED + DERIVED | Hafner2019 final §2 Eq1/model-based planning; new source-note entry. | Action-conditioned transition is a planning prerequisite; current regression-only core lacks reward/filter/control evaluation. Action/static diagnostics are engineering evidence only. |
| A1 / AUTHORIZED, execution pending | User2026-10-20; archive/two_stage_authorization_20261020T040344Z. | Supersedes P4 unapproved status: fixed2arms×3seeds×500updates cap.10/.20, then exactly one independently reviewed result-justified follow-up inside global4/12. No extra assets/budget. |

| O8 / OBSERVED | CORE_TRAIN_REPORT.md,24637139, independentreview042136 andsavedtensor audit041958. | Six500step runs; no consistentpurifiedbenefit. Staticmeanfeaturebetterall6, actioninterventioneffects mixed. Largepretrainedhostgap notmatched-capacitycomparison. |
| D8 / DERIVED interpretation | Staticablation versus train-timeactionblinding definitions in core_blind_v1/PROTOCOL.md. | Staticremoves evolution; test-timeactionchanges alone confoundlearnedactionuse with distributionshift. Trainedautonomousrecurrence is the nextcontrol, notnewscientificfindingyet. |
| P5 / PROSPECTIVE authorized | core_blind_v1 frozenprotocol; decisionarchive/followup_decision_20261020T042231Z. | Exactlyonefollowup, sixmatchedblindruns, nofitpersistence context; .10GPUh/.20CPUh insideglobalceiling. No outcomeclaimedbeforeexecution. |

| O9 / OBSERVED, independently verified044612UTC | CORE_BLIND_REPORT.md,job24638033 andpostrun_verification.json. | Recordedinputs outperformtrainedblindcontrols onbothmeanendpoints all6pairs; notallpropriotrajectories. Onegeometry/reusedvalidation; notcausalworldintervention orquantumadvantage. |
| O10 / OBSERVED negative result | Prospectivelydeclared nofit inputpersistence, followupreport/savedpredictions. | Persistence.514333feature/.080005proprio beatsbothlearnedfamilies; currentcorequalitynotusefulbeyondthisreference. No singlebottleneckattribution. |
| D9 / DERIVED interpretation | Firststaticablation plussecondtrainedblindcontrast. | Actioninformationmayhelpoptimization/representationwhileposttrainingstaticfeaturedecodeisbetter; pairedfittingeffect doesnotaloneproveusefulinference-timefeaturetransition. Furtherworknotauthorizednow. |

## Main-track claim reconciliation — 2026-10-20

|Type|Claim / evidence|Boundary and action|
|---|---|---|
|Observed|Dense purified/orthogonal predictors lose persistence; CORE_TRAIN_REPORT.md and CORE_BLIND_REPORT.md, preserved artifacts/reviews|No useful-world-model, calibrated uncertainty, planning or SOTA conclusion|
|Observed numerical correctness|CPU24643511 exact complex-to-real forward/gradient test passed; current independent package/result review|Generic orthogonal arm is not the equivalence oracle; no performance implication|
|Source-supported prior overlap|UWM-JEPA2605.25313v1; QSWM2608.05371v1, primary sections in LITERATURE_MATRIX.md|Do not claim first density-state JEPA or quantum-structured world model|
|Source-supported alternatives|DINO-WM spatial tokens; LeWM/ALeWM representation/capacity; PlaNet/Dreamer/Hieros recurrent stochastic/SSM alternatives|Compare full information, history, decoder, data/tuning and measured costs|
|Derived|Unitary evolution preserves spectrum; valid filtering needs more than unitary rotation; real block arithmetic is exact|A plausible architectural limitation, not a proven empirical cause|
|Proposed/frozen|H0 reconstruction + decomposition + tiny-fit + patch-GRU controls, maintrack_diagnostic_v1|GPU24643953 pending; no post-result threshold changes; report four gates separately|
|Proposed|Structured channel/instrument memory under ambiguity at a fixed resource budget|No implemented/validated likelihood or approved new task yet|
|Unverified|General SOTA, main-track readiness, exact published PushT planner configuration|Do not claim; current artifacts specify prerequisites and verification gaps|

The central active register is ../CLAIM_EVIDENCE.md. Older prospective/pending text is historical, not current state.


Final 2026-10-20 closure: E4/E5 and D5 in ../CLAIM_EVIDENCE.md now link to completed diagnostic and rank-analysis reports/reviews. All four original gates remain failed. Conditional head fitting is the single prospective next hypothesis; no further experiment authorized by unused balance. No calibration/planning/SOTA/quantum advantage evidence.

Adaptive recheck: UWM action-target dependence is configuration-specific (source-supported observation); no universal theorem inferred. QSWM rank-one/epsilon/channel limitations are algebraic deductions from §5, not claims made by its authors. No new empirical QIWM advantage. Sources/sections and exact implications in source_notes.md.

UWM direct supervised positivecontrol verified inAppendixS3/TableS3; see source_notes. Do not describe its main LSTM-JEPA failure as a limitation of recurrence generally.

- SOURCE-SUPPORTED: pinned official Wall loader directly indexes image/state/action; evaluator renders post-step state. Archive export convention UNVERIFIED. OBSERVED: R2 fixed kernel fails development competence. DERIVED: affine time-lag identification fails under constant-velocity motion (intercept absorbs lag). PROPOSED: finalrawdiagnostic; no inferred stochasticity or quantum advantage. Supporting note: ../adaptive_feasibility_v1/ALIGNMENT_IDENTIFIABILITY_NOTE.md.

- SOURCE-SUPPORTED gain difference in two official code paths: adaptive_round3_v1/source_gain_evidence.json. CONJECTURE only: archive modality desynchronization from differing gains/collision logic. Prospective followup required; simpleoffsetcriterion remains failed.

- Established prior: normalized Kraus-instrument outcome filtering exists in HQMM (Srinivasan2018§3.2/Eq9); proposed action-conditioned implementation is not invention of this mechanism.
- Proposed: useful resource/accuracy tradeoff under classical partial-observation dynamics; no supporting experiment yet. Exact Bayes is expected-risk reference, not a baseline to claim beaten from finite-sample noise.
- Unverified lead: TNSPC dynamic/world-model relevance. Only publication metadata and imputation abstract verified; excluded from mechanism-performance claims.

2026-10-20: Source-supported overlap: BeliefNet filtering, passive/controlledquantumcompression (see latestsource_notes). Inference: genericpositiveinstrument or action-conditionedcompression alone cannot be our novelty. Proposed: practicalpredictivequality/cost underobservationgaps still needs fairclassicalcontrols andvisualintegration. No empiricalsupport from thosepapers transferred toourruns.

Source-supported: value-directed classicalbeliefcompression is longstanding(Poupart/Boutilier2002). Proposedquantumcompression needs a distinct validated mechanism andmatchedclassicalalternative; no currentnewtheoremclaimed.

- ESTABLISHED: accessible information <= Holevo chi <= ln(d), Preskill1604.07450v5 Eqs10.211–10.214/10.64. DERIVED: fixed-action finite future words form one POVM on a complete density memory. PROPOSED F5: test whether exact process block information excludes d3. No numerical conclusion yet; no finite masked-score or performance claim follows.

- SOURCE-SUPPORTED: normalized bilinear predictive memory, factorization and initialization are established classical mechanisms (PSRNN2017§4–6). Controlled predictive states explicitly condition on action interventions (RPSP2018§3). INFERENCE: F2's gap cannot be attributed to quantum structure without controls for these ordinary mechanisms.

- DERIVED/PROPOSED: normalized Gaussian component densities define a complete diagonal continuous instrument; hidden emissions integrate to a Bhattacharyya Gram Schur channel. See portfolio_v1/filter/CONTINUOUS_OBSERVATION_DESIGN.md. Independent mathematical review accepted110841Z; no implementation or empirical claim. SOURCE-SUPPORTED context: Jacobs/Steck§4Eqs22–24, HSE-HQMM2018continuous observations.

2026-10-20 J novelty gate: see `source_notes.md`, “Squared-TT sequential filtering.” Established prior work covers positive amplitude-based sequential filtering. Our dynamic learned visual integration and resource advantage remain proposed/unverified.

- **SOURCE-SUPPORTED:** classical spectral initialization and gradient refinement are established alternatives (Hsu2012Condition1/Lemma2; Jiang2016Eq4/6; Hefny2018§3). **DERIVED:** four outcome rows cannot have column rank8, so the single-symbol Hsu condition fails for the quotient. This does not rule out block/controlled PSRs. **UNVERIFIED:** such an estimator would improve our finite-data score; no numerical PSR result exists.

**DERIVED/PRIOR:** scale invariance of normalized operators does not imply invariant optimizer trajectories. Our Cholesky-specific algebra is independently accepted121430Z; broader normalization context vanLaarhoven1706.05350v1. **UNVERIFIED:** magnitude of its contribution to F2 predictive differences.

2610.10756v1: hardware resource claims do not transfer to classical execution; see source_notes.

- OBSERVED F8: classical9EMpasses unchangeddevelopmentcompetence across three fixed initials; see report/finalreview135207Z. DERIVED INTERPRETATION: classicalfamily inability does not explain priorfailedfits. UNRESOLVED: objective versusoptimizer/boundary cause. Neither result establishes quantum superiority or universalfailure.

|Temporal correlation advantages imply learned-world-model benefits|Unsupported|Deb etal2604.10315v2,§V.4|Different task/resource model; no inherited QIWM advantage|

- Source-supported: ordinary neural predictors can expose quantum-like belief geometry (2507.07432v1§IV.4/AppG). Unestablished: an explicit density-state layer improves practical prediction.

- Prior:2603.25138v1 already formulates action-conditioned quantum memory. ItsEq24observability premise and regret guarantee remain unverified for QIWM.
- Prior/limit:1412.3634v1Theorem21 imposes compatible CP-realization structure beyond finite Hankel rank; ourd4exactrealizability remains unproved.

- Source-supported: MemoryMaze protocols differ across2210.13383,2505.20171,2512.06983. Ourinference: establish causalinputs, burn-in, target and control metric before benchmarking; none is our verifiedSOTA result.

## Strategy revision,20October2026

**SOURCE-SUPPORTED:** physical quantum-memory entropy reductions and restricted exact tensor-rank separations exist under stated assumptions; see THEORY_TO_EXPERIMENT.md primary anchors. **NOT ESTABLISHED:** GPU-memory/latency savings, easy optimization, natural visual benefit or family-wide failure from F12. **PROPOSED:** task-aware positive compression and normalized continuous-observation integration can be useful adaptations. **DERIVED:** conservative factor-distance/TV and evidence-dependent observation amplification bounds in theory map. **OBSERVED:** F12 remains unchanged. **CORRECTED INTERPRETATION:** classical implementation equivalence is a control obligation, not an empirical/algorithmic novelty veto.

- SOURCE-SUPPORTED: predictive-state compression and its conditional learning/error bounds predate this project (Hamilton2013§§2–4;2014§4.2). Generic predictive compression is not novel.
- DERIVED: a selected finite query loss does not prove predictive sufficiency or stable filtering; it is an objective that can be compared empirically.
- PROSPECTIVE: a positivity-preserving factor refinement may improve selected forecasts at fixed rank; neither novelty nor improvement is established.

- SOURCE-SUPPORTED: generic observable-weighted tensor truncation is prior work (Kim2026§3Eq1; White2018§III). Our prospective query-loss idea must be an attributed adaptation, not a first principle claim.
- UNVERIFIED/PROSPECTIVE: extra query-aware fitting yields a useful positive-belief error/cost tradeoff on independent classical dynamics. No current QIWM run tests that objective.

J2c classical-control basis: prior tree projection identity verified in2021primary§3Eq3.1; independently derived inprotocol. Recurrent predictive effectiveness remains unmeasured. No finite-data guarantee transferred.

- J2d/theory,20Oct2026: conditional sequential square-root error control is established prior, not an optimizer guarantee or result for our recipe. Verified locations and experimental implication: source_notes.md, “squared-TT sequential error bounds revisited for J2d.” No new empirical claim.

2026-10-20: source-supported square-root circular filtering and spectral world-model prior work added to source_notes; proposed visual/symmetry adaptations remain untested. Known ingredients and real equivalence are not impossibility results.

NS-RIS learning lead: [primary-source/derived feasibility note](source_notes.md). Conditional optimization guarantee and published nonvisual experiments; adoption blocked on exact normalization audit. This does not alter F12.

F3 novelty: no claim of first neural squared-Fourier filter or first prediction-directed belief compression. Primary2021 equations/visual experiment overlap verified. Specific future-supervised amortized compression benefit remains proposed, unobserved.

- QIB-20261020: source-supported dispute plus derived finite readout/closure analysis; see portfolio_v2/observation/QIB_SCOPE_NOTE.md. No unrestricted classical-source impossibility or GPU advantage adopted. Independent review pending.

- Prior/qualified: Tang–Khoo–Ying2505.06419v1 Prop1 is a sitewise amplitude-gradient identity; reported optimizer successes are empirical. It cannot prove our neural Fourier compressor learns well. Source notes record exact locator.
- Prior/qualified: Hefny18 predictive-state recurrence/prediction training precedes this project. F3 finite-query sufficiency is unproved. No policy/planning result exists here.

## 21 October 2026: joint identity candidate

- **Source-supported:** learned corrections to classical association messages already exist (Liang–Meyer2203.09948v3, Eq.3). Hybrid learned belief filtering is not itself novel.
- **Source-supported distinction:** Zaech et al.2202.08837v1 studies assignment optimization/annealing; it is not evidence for our CPU/GPU predictive compression.
- **Derived, awaiting review:** identical object marginals can conceal different action-conditioned joint outcomes; see observation/JOINT_IDENTITY_DIRECTION.md witness. This demonstrates a task dependency, not an amplitude advantage.
- **Proposed/unverified:** query-preserving amplitude or purification compression might improve a joint prediction/cost frontier relative to strong explicit-hypothesis and classical tensor controls. No experiment or benefit established.

## F4-oracle final accepted,21October2026

[Full report](../portfolio_v2/fourier_oracle/REPORT.md): independent audit24721601 passed all44checkpoints; reviewer portfolio_f4_oracle_final_result_accept_20261021T042227Z accepts scoped findings. TRAIN mean KL amplitude6 .0479766/amplitude12 .00755470 versus exponential6 .0000982294/exponential12 .000000186687. Amplitude6 direct optimization missed the frozen material-gap criterion; larger amplitude capacity helped, yet exponential6 remained better on every selected trajectory mean. Constructive fixed-recipe evidence, not global capacity limits, deployable recurrence or generalization. F3's numerical failure remains unchanged. Stage189CPUseconds,zeroGPU,all accounted. No further scalar fit prioritized; finite multi-object belief reference is a separate prospective dependency.

| J5 / DERIVED, UNTESTED | [Local detection instrument](../portfolio_v2/joint_instrument/DERIVATION.md) maps the declared count likelihood into local auxiliary branches and a count automaton. | Same ordinary probability automaton exists; no memory, inference or novelty advantage follows. Fixed six-cell automaton width is polynomial in object count. Numerical implementation is not yet verified. |

| K1 / DERIVED, UNTESTED | [Per-label Gram reduction](../portfolio_v2/kraus_reduction/DERIVATION.md) preserves each local transfer and all diagonal beliefs while bounding auxiliary size by the product of adjacent bonds. | Established Kraus algebra; not full-density invariance, not a bound on growing bonds, not observed efficiency or superiority over classical filtering. |

- PRIOR-REPRESENTATION-CHOICE: established tensor-network prior; see source_notes targeted21October entry. Generic purification selection is not our novelty.
- DERIVED-J6-QUOTIENT: J6 only preserves the declared observable algebra; full-rho-preserving prior does not automatically cover it. Numerical evidence remains J6 final report.
- PROPOSED-CAUSAL-COMPRESSION: useful representation selection under observed recurrence is an untested adaptation opportunity. J7 fixes the recipe; no gauge search or new superiority claim.

- PRIOR-ASSOCIATION-MIXTURE: see Vo–Vo–Phung source_notes; standard likelihood assumptions matter. No novel claim for weighted association hypotheses or omitted-mass bounds.

- Source-supported/derived,21October07:36: Zhao–Cui2024 §2.2 complexity is conditional on function oracle/basis/ranks; squared-TT sequential filtering is established. J8 dense root construction gives no efficient-construction or novelty guarantee. See targetedsource_notes; no empirical benefit claimed.

## Current adjudication after J9 —21October2026

Earlier dated UNTESTED/pending rows are historical: J5/J6 exact checks passed; J7 recurrence primary failed under complete independent audit; J8 failed profile gives no completed scientific comparison; J9 is independently accepted with ambiguitytrue/memoryneedfalse/regimefalse. F3 descriptive C1 remains qualified by failed numerical validation; C2 classical loss and stronger A12projection remain. See ../RESULTS.md and canonical reports; no generic family rejection.

**SOURCE-SUPPORTED:** published PushT contact sensitivity/history effects motivate an application question, not a stochastic posterior or quantum benefit. **DERIVED, reviewed082939:** local predictive KL quadratic form differs from state norm; finite-query sufficiency is not implied. **PROPOSED, no experiment selected:** contact-conditioned positive predictive compression with objective-matched classical controls. Static source audit does not certify simulator replay or useful hidden information.

21October2026: dynamics sources verified at primary equations/theorems (see main THEORY_TO_EXPERIMENT.md). Local unitary norm preservation = established; useful learned interaction bias = proposed; D1 numerical correctness/performance = pending. Environment retention and geometry = prospective distinct mechanisms. Current2608.19779v2 separation is restricted, no real-GPU advantage claim. No old negative result removed or reinterpreted as success.
