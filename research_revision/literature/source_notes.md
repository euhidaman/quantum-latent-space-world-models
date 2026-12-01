# Source notes and applicability checks

## JEPA and host interface

The common JEPA pattern is a context encoder predicting features from a stopped target encoder. [I-JEPA §3](https://arxiv.org/html/2301.08243) masks image target blocks and uses squared error. [V-JEPA §3 Eq. 1](https://arxiv.org/html/2404.08471) masks spatiotemporal tubelets and uses `L1`. [V-JEPA 2 §2 Eq. 1](https://arxiv.org/html/2506.09985) continues masked video feature learning; its §3 action-conditioned predictor is a **separate** trained model on frozen ViT-g features. [V-JEPA 2.1 §2.3 Eq. 2](https://arxiv.org/html/2603.14482) adds context-token supervision and intermediate layers; §3.4's navigation diffusion model is separate again. Therefore “V-JEPA encoder released” does not mean “action-conditioned checkpoint ready.” These losses also do not normalize a density over futures.

[DINO-WM §3](https://arxiv.org/html/2411.04983) supplies an action predictor and planning over frozen DINO features. [JEPA-WM Eqs. 1–5 and Table 1](https://arxiv.org/html/2512.24497) offer a recent comparable host and small Wall checkpoint. Their predictor's output is a feature tensor; a probability over discrete slots must be newly defined, trained and tested. Paper planning success and physical experiments belong to their reported setup, not this Nibi code. These dependencies are now verified for the bounded latent baseline; see BASELINE_REPORT.md and the independent baseline review. This does not reproduce planning success.

## Expressivity theorem boundary

[Glasser et al. §2 Eqs. 1–6](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf) define a nonnegative TT, Born model and local purification on **finite discrete** joint arrays. Their §4 Propositions 1–5 include particular rank inequalities and separations, while also documenting incomparable pairs. A suitable finite slot distribution can be expressed by M2, but the paper does not show that a learned neural bridge can find it, that action-conditioned filtering preserves a bond budget, or that Nibi GPUs run it faster. Nonnegative TT is therefore the decisive structural control. Both exact representation and achieved score/cost must be measured.

[Werner et al.](https://www.research.unipd.it/retrieve/e14fb26f-89f5-3de1-e053-1705fe0ac030/PhysRevLett.116.237201.pdf) justify local purification as a way to preserve positivity in a 1D open quantum-system simulation. The positivity algebra transfers; physical locality, dynamics and error guarantees do not. [Srinivasan et al. Theorems 4.1–4.2](https://arxiv.org/html/2010.10653) concern stationary/uniform non-terminating processes and a specified normalization limit. A context-conditioned filter with arbitrary neural parameters does not meet those conditions merely because it uses tensor contractions.

## Quantum channel and phase boundary

[Adhikary et al. Definition 6](https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf) gives the constrained Kraus form for a HQMM. For a **fixed** action and fixed exogenous context, M3's normalized operator set gives a linear CPTP map; an instrument's outcome maps add to such a map. If an operator is selected as a function of the current density, the total update is generally nonlinear, so that CPTP description is inapplicable. A normalized complex factor has gauge freedom. With only diagonal evolution/readout, off-diagonals never affect observable joint probabilities; the M-spec's Hadamard/dephasing fixture checks this before any “coherence” interpretation. A real two-channel implementation can represent complex arithmetic at a possible cost difference, so quantum hardware or inherently new information is not implied.

## Benchmarks and statistical boundary

[PlaNet](https://proceedings.mlr.press/v97/hafner19a.html) establishes a stochastic recurrent world-model alternative; [Scene Transformer](https://openreview.net/pdf?id=Wm3EA5OlHsG) and [MotionDiffuser](https://openaccess.thecvf.com/content/CVPR2023/html/Jiang_MotionDiffuser_Controllable_Multi-Agent_Motion_Prediction_Using_Diffusion_CVPR_2023_paper.html) establish joint future prediction as existing research. They are rationale for controls, not identical host/data comparisons. [UWM-JEPA](https://arxiv.org/html/2605.25313) already links a density latent to a JEPA-like setting on a controlled task, so novelty must be narrower. The approved Wall metadata audit found one shared geometry among1920trajectories, and its point-agent setup is not evidence for true multi-object ambiguity. Scientific H1 remains blocked on a separate task with observable joint futures and enough independent scene families for a useful precision assessment.

## Experiment-connected update, 2026-10-19

**SOURCE-SUPPORTED J5:** JEPA-WM v4 AppendixG.1 reports similar Wall rollout losses despite different planning behavior, and labels its conditioning-mechanism explanation tentative. AppendixF specifies an actual iterative planner. **DERIVED implication:** our four candidate costs and passing action-causality checks establish interfaces, not planning success; feature-loss improvements alone are insufficient. [Primary paper](https://arxiv.org/html/2512.24497v4).

**SOURCE-SUPPORTED H2:** Adhikary etal Definition6/Eq8 requires normalized positive states and Kraus completeness across outcomes. **DERIVED implementation limitation:** our local unitary product is a restricted channel, preserves the global density spectrum before conditioning and cannot create inter-coordinate interaction. TT stochastic dynamics need not preserve that spectrum. Equal raw weights therefore do not isolate phase or mixedness. [Primary proceedings](https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf).

**SOURCE-SUPPORTED T1:** Glasser etal §4 compares exact representation ranks; §5 Eq9 describes likelihood fitting. The paper explicitly leaves approximate-representation effects open. **DERIVED implication:** our2site equal-parameter optimization comparison is not a theorem test or complexity demonstration. Gauge directions and optimizer dynamics remain classical explanations. [Primary proceedings](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf).

**OBSERVED:** metadata one-layout finding and7CPU checks are documented in findings.md; real-data scores pending. **PROPOSED:** StageC1 freezes trajectory membership and evaluation before features; no independent-scene claim. Ultimate interacting latent-core replacement remains untrained.

### Compression prerequisite, not an auxiliary-pilot change

**SOURCE-SUPPORTED:** Werner1412.5746v2 AppendixD Lemma6/Eq56 requires mixed canonical form to translate discarded singular values into normalized factor error. **DERIVED:** arbitrary local discarded fractions do not supply global error certificates. The rendered v2 Eq20 coefficient also fails an explicit elementary counterexample; use our independently derived conservative factor2 bound, pending scoped reviewer record. Published-version correction status is unverified. See [compression audit](../COMPRESSION_BOUND_AUDIT.md). No truncation is used in StageC1.

## Proper-score applicability audit — 20261020T021439Z

SOURCE-SUPPORTED: Gneiting & Raftery (2007), JASA102(477):359–378, final journal PDF hosted by author, DOI10.1198/016214506000001437. Read §3 Example3(p363) and §4.1 Eq19(p365): logarithmic score and KL divergence, strict propriety in the stated probability class. Source: https://sites.stat.washington.edu/people/raftery/Research/PDF/Gneiting2007jasa.pdf.

DERIVED: the pilot uses capped negative log probability, not the unmodified mathematical log score. Its 1e-8 floor can destroy strict propriety; see PROPER_SCORE_AUDIT.md for a two-outcome counterexample. Lower pilot loss cannot certify calibration. The frozen implementation/metrics are preserved; this is an interpretation audit, not a changed evaluation or extra run. Uncapped-score/calibration analysis for a future replacement requires a prospective protocol. No training result has yet been observed.

## Results-linked conditioning analysis — 20261020T024043Z

SOURCE-SUPPORTED: Arjovsky, Shah & Bengio, ICML2016 final PMLR48:1120–1128, §2 Eq3 bounds recurrent gradient norms under orthogonal weights using activation Jacobians; §4.1 Eq7 expresses complex matrix products as real block operations. Primary source: https://proceedings.mlr.press/v48/arjovsky16.pdf. These RNN assumptions do not transfer directly to normalized belief contractions.

OBSERVED: job24630416 completed all four fixed arms/seeds. PSC has lower mean categorical NLL but worse NLL on trajectory772, slightly worse mean featureMSE, and longer measured training time. All auxiliary candidate ranks match the untouched-host rank. See PILOT_REPORT.md and independent final review; this is one layout/four validation trajectories, not a mechanism test.

DERIVED/PROPOSED EXPLANATION: in the zero-output limit, exp(skewG)=I whereas two uniform stochastic softmax factors compose to uniform mixing. Equal raw weights therefore do not match initial memory retention. This classical optimization explanation is plausible, not causally measured. A future host-free comparison should match memory retention and decoder/information before interpreting a phase-specific benefit; no such additional run is authorized here.

## Core profile capacity control — 2026-10-20

**Source-supported:** Wisdom, Powers, Hershey, Le Roux & Atlas, *Full-Capacity Unitary Recurrent Neural Networks*, NIPS2016 final proceedings, §3 Lemma3.1/Theorem3.2: U(N) has real dimension N²; a smooth parameterization with fewer real dimensions cannot cover it. [Primary PDF](https://proceedings.neurips.cc/paper_files/paper/2016/file/d9ff90f4000eacd3a6c9cb27f78994cf-Paper.pdf). This is a coverage result, not a test of QIWM prediction quality.

**Derived, prospective implication:** the 16-dimensional purified generator's256 basis matrices span its Lie algebra. Our classical256-edge family is a restricted subset of the496-dimensional real32×32 skew algebra. Equal trainable parameter counts therefore do not match transition families. Moreover, global phase disappears in AA† and the decoder observes only16 diagonal probabilities. Do not infer observable capacity equality from basis cardinality. Frozen architecture remains unchanged; a later improvement could reflect parameterization/optimization, not a quantum-specific mechanism.

Arjovsky2016 §2/Eq3 and §4.1/Eq7 were rechecked for norm retention and realification. Their nonlinear recurrent architecture differs from our action-only linear state evolution and probability decoder. This supports memory control as an ordinary classical explanation, not a direct performance guarantee.

## Profile boundary versus HQMM inference — 2026-10-20

**Source-supported:** Srinivasan,Gordon,Boots2018 final AISTATS/PMLR84, §3.2 and Eq9 describe outcome-indexed Kraus updates with a completeness constraint; the trace of an unnormalized outcome update gives its probability. [Primary PDF](https://proceedings.mlr.press/v84/srinivasan18a/srinivasan18a.pdf).

**Derived implication for the current code:** our single action-conditioned unitary followed by a learned feature decoder is not that outcome-likelihood/filtering model. Its regression loss does not identify latent cells as observation events. Trace normalization/PSD tests establish algebraic validity only. Learning normalized observation instruments or dissipative transitions would require new definitions, controls, implementation and costed approval; these are not silently added to the active profile.

## Completed core evidence linked to prior literature — 2026-10-20

**Observed:** CORE_PROFILE_REPORT.md and independent final review20261020T034945Z establish matched initial retention and host-free action-conditioned differentiable execution on bounded fixtures. Purified median instrumented step was7.44% slower in one profile; no predictive-quality comparison was performed. The previous auxiliary retention confound is controlled at initialization; no resulting scientific benefit is inferred.

**Derived interpretation:** Arjovsky2016 §4.1 Eq7 remains a classical realification explanation, Wisdom2016 §3 remains a coverage caveat, and Srinivasan2018 §3.2/Eq9 remains a likelihood/filtering distinction. None predicts a phase-specific benefit here. Diagonal-generator initial null directions and different observable capacities remain optimization explanations after matching retention. No new literature theorem or retrospective evaluation rule is introduced. The next action-use/orthogonal comparison is prospective and separately unapproved.

## Training-comparison prospective interpretation — 2026-10-20

SOURCE-SUPPORTED: Hafner etal2019, final ICML/PMLR97:2555–2565, §2 Eq1 and model-based planning subsection: action-conditioned state transitions are distinct from observation/reward models, with future action sequences evaluated through predicted states. Primary PDF:https://proceedings.mlr.press/v97/hafner19a/hafner19a.pdf. Our deterministic regression core lacks their stochastic inference, rewardmodel and executed planning evaluation. DERIVED experimental implication: lower reconstruction loss alone does not establish useful action dynamics; fixed static-readout and action-intervention checks directly probe an engineering prerequisite, not PlaNet reproduction or control performance. No changes to frozen training endpoints.

## Reviewed first training results and prospective action control — 2026-10-20

OBSERVED: sixfixed500-update runs produce lower featureMSE than initialization, but statictrainedreadout yields slightlylower meanfeatureMSEall6. Reversalincreases means, physicalzero mixed; pairedpurifiedeffects vary. Independent savedtensor audit041958/review042136 verify these distinctions. Initialpurifieddiagonal-head gradients around1e-12 versusothercoordinates~1e-4 supportnear-nulltheory, not a numericalrank theorem.

DERIVED interpretation: Hafner2019 action-conditioned transition formulation motivates separating actioninformation from autonomous recurrence; the paper doesnot validateour particularablation or performance. Arjovsky/Wisdom classicalconditioning/coverage caveats remain. PROPOSED undernewauthorization: trainmatchedphysical-zero counterparts,bothfamilies/sameseeds/streams/500updates, toremove test-time-onlydistribution-shiftconfound; nofitpersistencecontext measuresoverallpredictiongap. No additionalphase-specificmechanism isclaimed.

## Completed single follow-up — 2026-10-20, independent final ACCEPT044612UTC

OBSERVED: trainedaction-blindcontrols complete6×500updates. Recordedinputs reducebothmeanerrors versusblindall6pairs; feature24/24trajectorypairs,proprio18/24. Nofitinputpersistence(feature.514333,normalizedproprio.080005) outperforms bothrecordedandblind learnedcores. DetailedCORE_BLIND_REPORT.md retainsallpairs andfirstmixedresults.

INTERPRETATION, limited: matched trainingtime/init/decoder/splits supportsactioninformationutility withinthistrainingprocedure. Removingtransitions aftertraining stillslightlyimprovesfeaturemeans inallfirstfits; trainingwithactionscanchangebridge/decoder fitting, so thisdoesnot isolateusefulrecurrentfeatureevolutionat inference. Persistencegap rulesout claimingthatthese learnedcores outperformcheapinitialobservationprediction. It doesnotuniquelydiagnose pooling,latentreadout,decoderoroptimization.

SOURCE CONNECTION: Hafner2019 §2 Eq1 distinguishesaction-conditioned transition fromobservation/reward models andplanning; our evidence remainsregression/engineering,notcontrol. Arjovsky2016 realification andWisdom2016 capacity caveats remainunresolvedphase/classical explanations. No newpaperclaimorposthocmetric, and no additionalexperiment. Theonefollowupauthorization is exhausted afterfinalreview.

## Main-track audit — 2026-10-20 (supersedes stale pending claims above)

**OBSERVED:** baseline, auxiliary pilot and original core train/action-blind comparison are completed; see cumulative RESULTS.md. Both learned dense cores lose persistence. New CPU diagnostic24643511 passed exact realification (forward1.33e-15, derivative1.43e-13). New GPU24643953 is pending; no new predictive result yet.

**SOURCE-SUPPORTED:** [DINO-WM v2 §4.4](https://arxiv.org/html/2411.04983v2) motivates preserving spatial features; [JEPA-WM v4 §§4–5/G.1](https://arxiv.org/html/2512.24497v4) separates rollout fitting and planning behaviour. **PROPOSED:** our frozen H0/tiny-fit/patch-GRU diagnostic tests shared reconstruction and residual optimization as classical explanations. It cannot isolate pooling causally, because patch recurrence also changes effective state and readout.

**SOURCE-SUPPORTED:** [V-JEPA2 v1 §3](https://arxiv.org/html/2506.09985v1) and [V-JEPA2.1 v3 §3.3](https://arxiv.org/html/2603.14482v3) use separately trained action-conditioned components. [LeWM v3 §3](https://arxiv.org/html/2603.19312v3) and [ALeWM v2 §3](https://arxiv.org/html/2609.32921v2) provide current representation/capacity alternatives. **DERIVED:** a fixed frozen-encoder comparison addresses a narrower claim than their whole-system efficiency; account for pretraining and planning costs.

**SOURCE-SUPPORTED:** [UWM-JEPA v1 §§2–3](https://arxiv.org/html/2605.25313v1) directly overlaps density/unitary JEPA; [QSWM v1 §§3–6](https://arxiv.org/html/2608.05371v1) overlaps quantum-structured dynamics. **DERIVED:** neither a new name nor density-state notation establishes novelty. Their results and conditional representation arguments do not validate our failed cores. [FactorJEPA v1 limitations](https://arxiv.org/html/2608.01049v1) leaves action-conditioned forecasting/closed-loop planning untested; do not count it as demonstrated control.

**SOURCE-SUPPORTED:** [PlaNet §3](https://proceedings.mlr.press/v97/hafner19a/hafner19a.pdf), [DreamerV3 v2](https://arxiv.org/html/2301.04104v2) and [Hieros v3](https://arxiv.org/html/2310.05167v3) establish recurrent stochastic/state-space alternatives. **PROPOSED:** the future filtering comparison should share information, decoder and retention with a strong classical filter; reward-trained online scores cannot be pasted into an offline visual-goal table.

**DERIVED:** valid channels require Kraus completeness; valid outcome conditioning requires a declared instrument and outcome measure. Current normalized internal populations plus MSE decoder are not a probabilistic forecast. Exact realification is mathematical equivalence and a numerical correctness check, not evidence for a uniquely complex computation. Full assumptions/complexities and gauge freedoms are in RESEARCH_THESIS.md; primary equation/theorem anchors and novelty limits in LITERATURE_MATRIX.md.

**UNVERIFIED external dependency:** exact published PushT planner YAML/settings at inspected official JEPA source commit. Read-only source wrapper defines success with position/angle thresholds; environment95%coverage reward is distinct. Source/license/hash receipt: sources_20261020/official_pusht_source_receipt.json. No simulator execution or new data/model download.


SOURCE-SUPPORTED refinement: PLDM version2502.14819v4§3.3Eqs1–7 supplies a direct classical action-prediction/ensemble-planning control; NeurIPS2025 publication metadata verified. Exact references and inclusion boundary in LITERATURE_MATRIX.md/EXPERIMENT_PLAN.md. DERIVED: unitary spectral entropy invariance does not imply invariant basis-outcome Shannon entropy or calibrated uncertainty.


Source-supported refinement: JEPA-WM v4 AppendixF/Table10 andG.2 resolve paper-levelPushTplanning/evaluation settings; executableYAML/split/goalIDs stillunverified. See BENCHMARK_PROTOCOL_MATRIX.md. This protocol is oneplan forPushT, so do notcallit repeatedclosed-loopMPC. Publishedcost multiplication is explicitlyderived, not measuredhere.


OBSERVED final diagnostic: all four competence gates fail, with residual partial progress and endpoint-dependent action effects. Target-only affine bounds for residual/H0 lie below their thresholds; no rank-only impossibility conclusion. DERIVED: the centered low-rank oracle relaxes causal hidden-state constraints and cannot prove learnability. See DIAGNOSTIC_REPORT.md and the reviewed no-fit protocol. PROPOSED next step: conditional least-squares visual-head fit; not executed.

## Adaptive feasibility recheck — 2026-10-20

**Source-supported:** [UWM-JEPA v1 §§4.2–4.5](https://arxiv.org/html/2605.25313v1) reports action-path collapse in its teacher-target setup and restoration using simulator-generated counterfactual targets. That procedure requires simulator-state access. Its main LSTM comparator collapses to a majority prediction; appendix controls and optimization details matter before transferring the result. **Inference/limit:** future targets containing action effects does not generally prove that a causally restricted predictor can ignore actions; this is a configuration-specific empirical observation, not a universal identifiability theorem. Our blind-versus-recorded visual result therefore warrants alignment/metric/representation diagnosis, not adopting its causal explanation untested. No counterfactual targets or simulator assets are authorized by this literature observation.

**Source-supported:** [QSWM v1 §§4–6](https://arxiv.org/html/2608.05371v1) tests cellular automata, complex realification/normalization and a real outer-product density variant; compactness assumes bounded tensor structure and compares with an unstructured table. **Derived:** the displayed density construction has rank at most one; adding epsilon to its trace denominator gives trace below one for nonzero epsilon, not an exactly normalized state. Congruence plus state-dependent normalization is not generally a linear trace-preserving channel. Its empirical variant consequently does not demonstrate general mixed-state filtering or calibrated belief. This limits the relevance of reported short-horizon scores to our eventual channel hypothesis.

**Prospective contribution sentence:** Determine whether a valid structured action-conditioned memory improves ambiguous visual prediction at matched information and measured resources, beyond a competent spatial classical recurrent predictor. This is a proposed contribution, not established novelty or a result. Current Wall data lacks declared outcome ambiguity; feasibility repairs cannot establish uncertainty benefit.

### UWM-JEPA positive-control clarification
[Appendix S3, Table S3](https://arxiv.org/html/2605.25313v1) reports directly supervised recurrent accuracy0.960±0.000 for h=12, versus the main UWM-JEPA-CF0.770±0.011 under a different objective. This is not a matched-objective superiority comparison; it establishes that ordinary recurrence can solve the indicator. Our future comparator must be demonstrably competent.

## 2026-10-20: experiment-connected source-code evidence (not a new paper)

Pinned official JEPA-WM13cf1d9c7e476f53c17714d2e0f1dc239a883ce0: app/plan_common/datasets/wall_dset.py get_frames directly indexes images/states/actions at equal supplied indices; evals/simu_env_planning/envs/wall_env/envs/wall.py step advances position then renders, channels_to_img masks wall/dot overlap. Raw ZIP exporter/version is not identified. These inspected facts motivate a timing diagnostic; they do not establish an offset. The frozen encoder cache used eval mode and image hashes now permit raw-member comparison. See adaptive_feasibility_v1/ALIGNMENT_IDENTIFIABILITY_NOTE.md and reviewer source audit20261020T080307Z.

Implication for UWM-JEPA/HQMM mechanism proposals: observed conditional visual variance cannot be labeled uncertainty without a correct observation/state interface and declared outcomes. Round2 oracle readout failure remains compatible with sparse coverage and input insufficiency; it does not demonstrate an advantage for density-state representations.

### JEPA-WM v4: timing semantics and predictive/control distinction, rechecked08:22UTC

Primary text https://arxiv.org/html/2512.24497v4 AppendixE/Table8 describes1920Wall trajectories of50steps; it does not resolve the51raw-image/50state export convention. AppendixG.1 reports equal rollout losses for two action-conditioning designs but different planning behaviour; its mechanism explanation is explicitly tentative. This reinforces that our feature-MSE diagnostics cannot establish planning usefulness. AppendixF/Table10 fixes Wall/PushT planning at horizon6, frameskip5,30rawsteps and one executed full plan; these should not be conflated with a replanning controlled protocol. These are authors’ reports, not local reproductions. No experimental rule changed.

### Finalround source clue (implementation fact, not paper claim)

Pinned official JEPA-WM data/single.py:175 uses location+action, while envs/wall.py:119 uses location+2*action. File hashes are in ../adaptive_round3_v1/source_gain_evidence.json. This supports a prospective dual-gain/export-semantics hypothesis; it does not prove archive creation history. Current raw lag diagnostic has no passing offsetcandidate. No citation, mechanism advantage or revised evaluation threshold is inferred.

## Portfolio refresh 2026-10-20

Souissi & Barhoumi, *Causal Architecture in Hidden Quantum Markov Models*, arXiv:2602.19120v1,22Feb2026, https://arxiv.org/html/2602.19120v1 . Read introduction, operator definitions and stated ordering construction: transition/emission maps need not commute; classical lifted cases have a restricted equivalence. This concerns quantum-process architecture, not evidence of classical visual prediction gains. It motivates explicit action→outcome time indexing. Do not transfer channel distinguishability into practical superiority. Text also contains a duplicated inconsistent Kraus-domain phrase near§2; use our dimension-checked derivation rather than copying it.

Ciolli, Mørup & Schmidt, *TNSPC: Learning from Partially Observed Data Using Tensor Network Structured Probabilistic Circuits*, MLSP2025, DOI10.1109/MLSP62443.2025.11204307. Metadata/abstract verified at https://orbit.dtu.dk/en/publications/tnspc-learning-from-partially-observed-data-using-tensor-network-/ . CP/TT/TTN imputation is a relevant classical alternative. Full method/experiments not yet retrieved; no equation-level claim or world-model capability inferred from abstract.

HQMM primary proceedings revisited: https://proceedings.mlr.press/v84/srinivasan18a.html ; established instrument filtering, not novel here. Reviewer independently inspected Eq9/§3.2. Classical causal simulator plus exact Bayes is preferable to solely quantum-teacher synthetic data for avoiding a built-in family advantage.

2026-10-20 full-text check: HQMM2018 PDF§3.2/Eq9 explicitly supplies complete operators, trace likelihood and normalized update; Algorithm1 embeds classical HMMs. Its synthetic learning experiments use HQMM-generated sequences, limiting transfer to classical physical tasks. Our masked-history target supervision is a different objective from observed-sequence likelihood and must be labelled accordingly. https://proceedings.mlr.press/v84/srinivasan18a/srinivasan18a.pdf

Revisited arXiv2010.10653v1 §§4–6: uniform tensor-network/stochastic-model equivalences and finite-dimensional inclusion do not quantify compactness or finite-data learning. §6 discusses adding action indices to controlled processes, so merely making an HQMM action-conditioned is not a compelling novelty claim. https://arxiv.org/html/2010.10653v1

## Optimization confound refresh — 2026-10-20

Adhikary, Srinivasan, Gordon & Boots, *Expressiveness and Learning of Hidden Quantum Markov Models*, AISTATS2020,PMLR108:4151–4161. Read§4.1–4.2: COSM compares retraction learning against GivensSearch, and HMM EM with5restarts on Splice using5folds. Same latent-state count comes with rapidly larger HQMM parameter counts. Thus optimization and capacity are known explanations; our reparameterized Adam must not represent the best possible HQMM optimizer. https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf

Ning Ning, *Newton–Schulz Retraction-Based Inference Enables Hidden Quantum Markov Models to Outperform Classical HMMs*, arXiv2608.06554v1,6Aug2026. Read§3.2 assumptions and§4–5: approximateStiefel updates, conditionalstationarity theorem, syntheticHMM/HQMM andSplice comparisons. Reported relative gains use descriptionaccuracy (transformed length-normalized loglikelihood), not the same percentage reduction in NLL. The smoothness/gradient/approximation assumptions do not automatically hold for our parameterization or zero-likelihood boundary. Direct optimizer prior; no visual/action-conditioned planning evidence established by these experiments. Abstract priorityclaims are not independentlyendorsed. https://arxiv.org/html/2608.06554v1

Srinivasan, Downey & Boots, *Learning and Inference in Hilbert Space with Quantum Graphical Models*, NeurIPS2018. Read§3.3/Eq21,§5.1–5.2,§6: positive-kernel conditioning connects to Nadaraya–Watson; approximate learned operators require projection. Experiments use Swimmer/Mocap10stepMSE and PTBperplexity, withPSRNN/LSTM; these do not establish action-intervention planning. This substantially limits novelty of embedding continuous observations into density states. https://papers.neurips.cc/paper/8235-learning-and-inference-in-hilbert-space-with-quantum-graphical-models.pdf

## Belief Net — verified2026-10-20

Chen, Chang, Mehta, *Differentiable Filtering for Learning Hidden Markov Models*, L4DC2026,PMLR331:1035–1054; inspected [arXiv2511.10571v2](https://arxiv.org/html/2511.10571v2),24April2026. §3Eq1–3 parameterizes classical initial/transition/emission logits and differentiates the normalized filter. AppendixB4 uses AdamW and validation-selected settings; B1 gives EM20iterations/five starts. Thus our weak random-classical result is not evidence against competent classical filtering. Their complete-history likelihood equivalence does not directly cover our masked-history marginal-score objective. Action-conditioned transition and masking require explicit adaptations; not a claimed reproduction. No implementation downloaded.

## Quantum HMM compression — verified2026-10-20

Sundar and Elliott, *Quantum dimension reduction of hidden Markov models*, PRA113,062461(2026),[DOI10.1103/plt9-cm1x](https://journals.aps.org/pra/abstract/10.1103/plt9-cm1x),arXiv2601.16126. Publishedversion§III assumes finite stationary ergodicHMM, dilates alphabet, compresses iMPS, reconstructs generator. Toy and speech-derived examples compare a simple classical state-merging control. This is post-training generatorcompression, not learned visualprediction; addedalphabet cost and quantumphysicalmemory are distinct from our classicalruntime/storage. Direct overlap limits genericcompression novelty.

## Controlled quantum compression — verified2026-10-20

Sundar and Elliott, *Dimension Reduction for Quantum Adaptive Agents*, [arXiv2607.19156v1](https://arxiv.org/html/2607.19156v1),21July2026. Thm1 routes stationary finite-memory output-independent inputs; primitivity identifies canonicalstationarybond. Eq4/Thm2 repair each projected stimulusinstrument; accuracycertificate has mixing/nonzero-overlap assumptions underreference driving. SMG distinguishes an empirical discarded-weight guide from proven bounds. Renewalclock/cyclicwalk examples use memoryless driving; clockexcludesrank1. Validity for arbitraryinputs is not uniformaccuracyunderinterventions. This directly precedes action-conditionedinstrumentcompression; our integration cannotclaiminventingit. Sourcearchive exists but not downloaded. No classicalhardware speedup or visualtask result inferred.

## Value-directed classical compression — verified2026-10-20

Poupart and Boutilier, *Value-Directed Compression of POMDPs*, NeurIPS15(2002),[primarypaper](https://proceedings.neurips.cc/paper_files/paper/2002/file/14ea0d5b0cf49525d1866cb1e95ada5d-Paper.pdf). §3Thms1–2/Eq5 give reward-preserving invariant-subspace conditions for losslesslinearcompression; §4minimizesresiduals forlossycompression andboundsdecisionerror. Assumes discrete discountedPOMDP andspecifieddynamics/reward. This already targets taskrelevance instead of rawstatefidelity. A proposed quantumgoal-awarecompression must compete against suchclassicalprinciples, notclaimthemotivationasnew. PDFtextmath is garbled; noexactboundtranscribed. Noexperimentorboundtransferred toourpipeline.

## HQMM realization rank — verified2026-10-20

Monras, Beige, Wiesner, *Hidden Quantum Markov Models and non-adaptive read-out of many-body states*, [arXiv1002.2337v2](https://arxiv.org/abs/1002.2337v2), revised30August2012; metadatajournalreferenceApplied Mathematical and Computational Sciences3,93(2011). [§6,Eqs85–86](https://arxiv.org/html/1002.2337v2) factors a finite Hankelblock through linearhiddenstate coordinates and explicitly warns that positivity is not enforced by rank. Relevanttoourrank8derivation; no empiricalerrorfloor or positive-realizationexistence follows. HTMLheader omitsauthors and renders a2026date inconsistentwithversionmetadata; bibliography usesabstractrecord, not thatheader.

## Predictive information capacity — verified 20 October 2026

**Established prior:** John Preskill, *Quantum Shannon Theory*, arXiv:1604.07450v5 (8 July 2025), [primary author text](https://arxiv.org/pdf/1604.07450v5), §10.6.2 Eqs10.211–10.214 and Eq10.64. Accessible classical information is bounded by ensemble Holevo information, itself at most log Hilbert dimension. Mixed ensembles are covered. **Our derivation:** fixed-action future words define a POVM on the boundary density state, so disjoint past/future mutual information lower-bounds required memory dimension. All persistent memory must be counted. This supplies an exact-realizability obstruction, not a finite masked-score error floor. F5 freezes an integer-probability, outward-interval calculation before execution.

**Related primary work:** Gu, Wiesner, Rieper and Vedral, *Quantum mechanics can reduce the complexity of classical models*, Nature Communications3,762(2012), [doi:10.1038/ncomms1761](https://www.nature.com/articles/ncomms1761). Introduction and quantum epsilon-machine theorem concern predictive stochastic simulation and memory entropy, not neural learning speed or classical-hardware storage. This precedes the generic quantum predictive-memory motivation. Our diagnostic is an application of established information bounds, not a new theorem.

**Arithmetic implementation contract:** [Python3.11 decimal documentation](https://docs.python.org/3.11/library/decimal.html), ln, next_minus/next_plus and ROUND_FLOOR/CEILING explicitly support the chosen outward enclosure. High precision alone is not certification. Actual libmpdec/Python versions are recorded per run; numerical outputs remain pending.

## Classical normalized predictive memory — verified20October2026

Downey et al., *Predictive State Recurrent Neural Networks*, NeurIPS30(2017), arXiv1705.09353. [Proceedings PDF](https://proceedings.neurips.cc/paper/2017/file/2bb0502c80b7432eee4c5847a5fd077b-Paper.pdf) §4.1 Eq5 uses bilinear recurrence with L2 normalization; §4.2 explicitly limits consistency to the discrete realizable case after this substitution. §4.3/§5 discuss CP factorization, conditioning and multiplicative gating. §6 uses20hidden states and2SR initialization for PSRNN versus random recurrent controls. Thus normalized bilinear memory and tensorized gates are classical prior art; initialization and normalization are strong competing explanations for F2. Its reported MSE/character experiments do not reproduce our masked controlled likelihood task. A faithful controlled adaptation needs action/missing-observation semantics and its own validation, not just the PSRNN name. No implementation downloaded.

Hefny, Marinho, Sun, Srinivasa and Gordon, *Recurrent Predictive State Policy Networks*, ICML2018,PMLR80:1949–1958. [Primary paper](https://proceedings.mlr.press/v80/hefny18a/hefny18a.pdf) §3 Eqs1–2 defines linear predictive-state extension and conditioning; footnote2 distinguishes future action intervention from action observation. This is direct classical prior for action-conditioned recurrent belief and control. Kernel features/consistent initialization assumptions and policy optimization differ from our current symbolic test. Only the model definitions and these assumptions were checked here; no local reproduction or performance comparison is claimed.

## Continuous likelihood interface — checked20October2026

Jacobs and Steck, *A straightforward introduction to continuous quantum measurement*, Contemporary Physics47(5),279–303, DOI10.1080/00107510601101934; [author PDF](https://steck.us/papers/straightforward.pdf), §3 and§4Eqs22–24. Gaussian-weighted measurement operators give a trace probability density. This precedes our finite-dimensional diagonal component-density construction. Our proposed Gaussian overlap/missing-observation Schur map is a derived application, not a new general measurement theorem. It does not imply physical camera backaction, visual calibration or superiority. HSE-HQMM2018 already treats continuous observations. No claim of first continuous HQMM is warranted. PDF masthead identifies the2006issue; author's site labels2007. DOI resolver retrieval failed, so no online-publication date asserted.

## Squared-TT sequential filtering — verified 20 October 2026

Zhao and Cui, *Tensor-train methods for sequential state and parameter learning in state-space models*, JMLR25(244):1–51(2024), [primary PDF](https://www.jmlr.org/papers/volume25/23-0743/23-0743.pdf). Read §3.1 Eq13, Algorithm2 and §4 Proposition6/Theorem8. Squaring a TT approximation to the density's square root preserves nonnegativity; a defensive reference term controls support. Sequential filtering, marginalization and transport-based debiasing are already provided. Bounds require explicit approximation/likelihood assumptions and include normalization/evidence factors; no uniform long-horizon guarantee transfers here. The transition/likelihood are evaluable model ingredients, unlike learning arbitrary visual dynamics. **Implication for J:** positive squared-TT belief filtering alone is not novel. A distinct contribution needs a specified dynamic approximation or learning advantage against this classical construction. No source code downloaded or local reproduction claimed.

## Classical initialization alternatives checked — 2026-10-20 12:06UTC

**SOURCE-SUPPORTED:** Hsu, Kakade and Zhang, *A Spectral Algorithm for Learning Hidden Markov Models*, JCSS78(5):1460–1480(2012), arXiv0811.4413v6. [Primary text](https://arxiv.org/pdf/0811.4413v6), §2.3 Condition1, §3.1 Lemma2, Theorem6: recovery uses full-column-rank transition/emission conditions and singular-value-dependent sample bounds; grouping observations can relax the emission-rank requirement. **DERIVED LIMIT:** our four-symbol/eight-state quotient cannot satisfy full-column-rank single-symbol emissions. Controlled blocks and finite sample conditioning require separate justification; the theorem is not an off-the-shelf guarantee for our256 training trajectories.

**SOURCE-SUPPORTED:** Jiang, Kulesza and Singh, *Improving Predictive State Representations via Gradient Descent*, AAAI30(1)(2016), DOI10.1609/aaai.v30i1.10270. [Final paper](https://ojs.aaai.org/index.php/AAAI/article/view/10270/10129), Eq1–4, Eq6, Fig1: spectral initialization followed by gradient refinement is prior work, including ring-HMM examples. General PSR predictions can be signed; their absolute-value sequence normalization and contrastive divergence differ from our locally normalized masked marginal score. **INFERENCE:** a spectral comparator is scientifically relevant but entails a new family/objective or a justified positive projection, not an initialization-only C9 change.

**SOURCE-SUPPORTED:** Hefny, Marinho, Sun, Srinivasa and Gordon, *Recurrent Predictive State Policy Networks*, ICML2018,PMLR80:1949–1958. [Final paper](https://proceedings.mlr.press/v80/hefny18a/hefny18a.pdf), §3 Eq1–3 and §6: action interventions, state extension/conditioning, two-stage regression and BPTT are established; experiments use partially observed MuJoCo control with ten seeds and selected model sizes. **INFERENCE/LIMIT:** structured predictive memory and a planning/control path are not quantum-specific novelty. Their tuned RL results do not benchmark our categorical filter; any future comparison must count initialization data, observation-window augmentation and tuning.

**DECISION:** Retain data-independent initialization as a conditional single-factor diagnosis after F4. Do not launch a spectral-method sweep or claim all classical alternatives exhausted. No implementation/source dependency or model/data download was obtained. Publisher metadata and equations, rather than secondary summaries, support these entries.

## Normalization and effective step size — 2026-10-20 12:14UTC

**SOURCE-SUPPORTED:** Twan van Laarhoven, *L2 Regularization versus Batch and Weight Normalization*, arXiv1706.05350v1(2017), [primary PDF](https://arxiv.org/pdf/1706.05350v1), §§3/5, Table1, analyzes inverse-gradient scaling and the remaining scale dependence of adaptive optimization in normalized models. **DERIVED APPLICATION:** PARAMETERIZATION_GEOMETRY.md proves the corresponding positive-scale gauge for our Cholesky-normalized Kraus stack; equal raw scales/default learning rates do not ensure equivalent optimization. **LIMIT:** no weight decay was used here; stochastic weight-norm equilibrium assumptions and general BatchNorm statements are not transferred. No portion of the observed predictive gap is causally attributed to this algebra.

## Recent conditional-future work — checked 2026-10-20T12:42:04.639607+00:00

**SOURCE-SUPPORTED:** Chen et al., arXiv2610.10756v1, [primary text](https://arxiv.org/html/2610.10756v1), §§I–III, Eq2 and AppendixE Eq35, combine compressed stochastic memory with quantum amplitude estimation. Their cost counts coherent circuit/oracle operations and memory registers; examples include cyclic walks. **LIMIT/INFERENCE:** this does not supply a speedup for our classically executed density tensors, nor validate learned visual predictions. Quantum state preparation and event-oracle access are material assumptions. Keep hardware sampling advantage separate from classical inductive bias. No numerical result or new branch follows.

## F8 result and ordinary fitting controls —20October2026

**OBSERVED:** portfolio_v1/classical_em/REPORT.md and independent finalreview135207Z establish competent masked prediction from ordinary controlled classical EM, with all three saved initial instruments retained. **SOURCE-SUPPORTED CONTEXT:** Adhikary et al.,AISTATS2020§4.2 already use HMM EM with multiple restarts in HQMM comparisons (https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf). Our joint controlled instrument, masked evaluation, fixed three initials and objective differ; this is not a reproduction of its results. **INTERPRETATION:** weak reparameterized-Adam classical fits cannot establish a density advantage. Separate training-history/objective changes from optimizer/boundary effects prospectively. No new source search or download was required for this evidence update.

## Temporal-generator comparison — verified20October2026

Deb,Beige,Clark, *Comparing quantum and classical finite state generators*, [arXiv2604.10315v2](https://arxiv.org/html/2604.10315v2),8October2026. **Source-supported:** §§III–V compare bit/qubit instruments; §V.4 studies correlations under intervening channels. **Limit:** physical-state counts and this sampled correlation statistic do not establish learned prediction or classical-compute efficiency. **Derived caution:** a classical HMM belief need not reset after an observation; outcome operators generally preserve history dependence. Do not transfer the introduction's broad memory language to all classical filters. For QIWM, retain conditional prediction scores, strong learned classical controls and explicit resource accounting. No new experiment follows from this source alone.

## Riechers–Elliott–Shai, arXiv2507.07432v1 — primary review20Oct2026
[Primary fulltext](https://arxiv.org/html/2507.07432v1). §§IV.4,V,AppendicesE–G: ordinary Transformer/LSTM/RNN/GRU activations admit affine probes recovering quantum/post-quantum belief geometries on selected generated processes. AppendixF equations43–47 and10-fold selection describe the probe. Random-network controls are included. This is evidence about synthetic prediction/representation, not action-conditioned visual planning or practical quantum acceleration. HTML labels v1/10July2025 but renders24August2026; preserve both rather than infer a revision.

Implication (our inference): geometry recovery alone cannot distinguish our structured instrument from competent continuous classical recurrence. F12 remains a constrained-family feasibility test with explicit capacity/optimizer confounds. A positive result would still require a competitive recurrent/PSR control and genuine visual/control integration.

## Lumbreras et al.,2603.25138v1 — action instruments,20Oct2026
[Primary](https://arxiv.org/html/2603.25138v1),§2.5,Assumption3.1/Eq24,Theorem5.6. Input-output quantum hidden memory with action instruments is prior work. The guarantee needs a bounded linear recovery map reconstructing post-instrument quantum/classical state from its classical marginal for every input operator. Its optimistic-MLE episodic regret result concerns this observable quantum environment class, not our neural training pipeline. Our4-outcome d4 instrument has not been shown to satisfy Eq24; dimension alone is insufficient without the instrument's kernel/image. Do not transfer its guarantee or advertise controlled quantum filtering as new.

## Monràs–Winter1412.3634v1 — realization caveat,20Oct2026
[Primary](https://arxiv.org/html/1412.3634v1),§4/Eqs43–44 and§7/Theorem21. Minimal linear realizations use accessible/observable quotients; a compatible semidefinite-representable mapping cone characterizes finite CP realizability. A finite Hankel-rank bound alone is not sufficient. Our inference: F5'snecessarydimensions and F10'slocalrankescape do not prove exact d4realizability or learnability. No practical sample-efficiency claim follows.

## Visual-memory task contracts —20Oct2026
**Pašukonis,Lillicrap,Hafner**, *Evaluating Long-Term Memory in3DMazes*, [2210.13383v1PDF](https://arxiv.org/pdf/2210.13383),§§3.1–3.3: first-person navigation with hidden map/object locations; offline9x9/15x15 datasets and online/probing evaluations are distinct. The releasedoffline sets each use29k training/1k evaluation trajectories,1000steps. These do not match every later MemoryMaze-derived protocol. Relevant external setting, not approved assets or our result.

**Po et al.**, *Long-Context State-Space Video World Models*, [2505.20171v1](https://arxiv.org/html/2505.20171v1),§§4.1–4.3/5.1: blockSSM plus localattention, actionconditioning and fixedcontextstate. Their MemoryMaze setting conditions on position/observation pairs without layout input. Compare available information before transferring prediction scores to action-only control. The dense-localcomponent and trainingnoise schedule are material classicalcontrols.

**Laird and Clark**, *On Memory: A comparison of memory mechanisms in world models*, [2512.06983v1](https://arxiv.org/html/2512.06983v1),§3: burn-in processes the later query sequence, then predicts it from earlier context plus retainedmemory. This tests recall of previously seen content; it is not our untouchedfutureforecast protocol. Their image/latentrecallmetrics do not by themselves establish planning. Naming every MemoryMaze result the same benchmark would be invalid.

## 20October2026 — theory-to-experiment strategy correction

Primary full-text checks revisited Gu1102.1994v5 (constructive physical-memory result), GlasserNeurIPS2019 Props1–7 (exact ranks, including incomparable families), AdhikaryAISTATS2020 Def6/Eqs8–11/experiments (valid instruments and suitable optimization), Zhao–CuiJMLR2024 §3.1/Lemma1/Theorem8 (squared-TT and assumption-dependent recursive errors), Werner1412.5746v2 Lemma6 (canonical compression), and UWM-JEPA/QSWM assumptions/experiments. Exact source links and bounded statements are consolidated in ../THEORY_TO_EXPERIMENT.md rather than duplicated here.

**Correction:** equivalence/known mathematical components constrain novelty claims but do not disqualify an adaptation, better learning/compression procedure or useful integration finding. F12 remains a valid fixed negative comparison. A new J2a scaling diagnostic tests recurrence/compression on a classical generator with known laws, not a Glasser theorem construction or natural visual benchmark. Dense oracle work and positivity/clipping changes are disclosed.

**Bibliography correction:** Gu et al. journal article number is763, not762 in an earlier local matrix row, verified via arXiv1102.1994v5/DOI10.1038/ncomms1761. v2 uses an earlier title. Preserve earlier record as history.

## Predictive-state compression cross-check — 20 October 2026

Hamilton, Milani Fard and Pineau, ICML2013, PMLR28(1):178–186. [Primary](https://proceedings.mlr.press/v28/hamilton13.pdf), §§2–4/Eqs1–9: recursive predictive tests and compressed moment estimation. Analysis is explicitly uncontrolled, assumes sparse test-history structure and full-rank sufficient histories; noisy compressed regression trades approximation and estimation error. It does not validate arbitrary chosen queries as a sufficient state.

Hamilton, Milani Fard and Pineau, JMLR15(2014):3575–3619, *Efficient Learning and Planning with Compressed Predictive States*. [Primary](https://jmlr.org/papers/volume15/hamilton14a/hamilton14a.pdf), §4.2/Theorems1,3,4: action-observation compressed operators, noise/sparsity and distributional scaling assumptions; recursive error depends on operator norms. §6.4 reports memoryless control outperforming CPSR on original PocMan, while a less observable variant favors CPSR. Task observability must actually exercise memory. These are classical alternatives, not blanket impossibility results for tensor adaptation.

Derived implication: reducing error on selected future queries need not preserve all future distributions or stable recurrent filtering. A query-aware tensor study must retain whole-state error checks, use disjoint query evaluation and later test recurrence. Positive normalization alone provides neither predictive sufficiency nor calibration.

## Observable-aware compression prior — 20 October 2026

**Kim, Jeong, Oh**, *New directions in dynamical expectation estimation*, arXiv2609.18246v1,16September2026. [Primary](https://arxiv.org/html/2609.18246v1), §3Eq1 combines contraction mismatch with Hilbert–Schmidt target-residual penalties; §4Eqs2–3 separates first-order and product-error contributions. The favorable scaling requires both residuals small and a nonvanishing comparator first-order term. §5 uses fixed nearest-neighbor circuit settings and selected observable, not filtering or learned classical dynamics. Generic observable-aware truncation is prior art. An adaptation to positive probabilistic beliefs with action-conditioned query distributions remains a hypothesis, and must disclose extra work and unconstrained-query errors.

**White, Zaletel, Mong, Refael**, *Quantum dynamics of thermalizing systems*, PhysRevB97,035127(2018), DOI10.1103/PhysRevB.97.035127; arXiv1707.01506v2. [Primary](https://arxiv.org/html/1707.01506v2), §III protects selected reduced operators during truncation; §§IV–V compare thermalizing spin dynamics. Its diagnostic positivity behavior is not a universal PSD guarantee. Preserving current local expectations does not by itself preserve arbitrary future queries. This is a substantive classical tensor comparator/conceptual predecessor, not a reason to demand new quantum mathematics.


## Classical tree control — verified20October2026

Chow and Liu(1968), IEEE TIT14(3):462–467, DOI10.1109/TIT.1968.1054142. [IBM primary record](https://research.ibm.com/publications/approximating-discrete-probability-distributions-with-dependence-trees) verifies optimal dependence-tree approximation. Original NYU PDF returned403; no claim of full-paper inspection.

Bhattacharyya, Gayen, Price and Vinodchandran, *Near-Optimal Learning of Tree-Structured Distributions by Chow-Liu*, [author manuscript dated24February2021](https://www.cs.utexas.edu/~ecprice/papers/chow-liu.pdf), arXiv2011.04144. §3Eq3.1 states the marginal-entropy minus tree-MI identity. Theorem1.2 needs a tree-structured distribution and independent samples; misspecified distributions have different sample requirements. J2c uses exact known-belief marginals, so these learning guarantees do not apply. It tests recurrent approximation, not sample-efficient learning. Full-state projection optimality does not guarantee future-query optimality.

## Measurement-theory application

Watrous, *The Theory of Quantum Information*, [chapter2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), Theorem2.22 and Eqs2.258–2.262 verify CP/Choi and instrument conventions. D’Ariano, Perinotti, Tosini, [arXiv1907.07043v3](https://arxiv.org/html/1907.07043v3), §3.1Theorem1 links identity atomicity to no-information-without-disturbance; §4 treats restricted preparation/effect sets. Applied here only under explicit state-space assumptions. A classical restricted-state sensor is not forbidden. Our diagonal-overlap calculation and identity-Choi proof are standard special-case derivations, not claimed novelty.

Pfaff, Kurz, Hanebeck, [Multivariate Angular Filtering Using Fourier Series](https://isas.iar.kit.edu/pdf/JAIF16_Pfaff.pdf), JAIF11(2),December2016 issue, releasedApril2017. Primary§§I–II: direct-density and squared-root Fourier filtering already address correlated angular beliefs; coefficient-grid cost grows with dimension. Follow-up page fetch timed out, so detailed experiment/equation claims are not yet verified. A future circular hidden-state task must include this classical baseline; complex Fourier arithmetic alone is no novelty claim.

## 2026-10-20 — squared-TT sequential error bounds revisited for J2d

Zhao–Cui, JMLR25(244):1–51 (2024), [published paper](https://www.jmlr.org/papers/volume25/23-0743/23-0743.pdf), §§4.1–4.2, Assumption1, Theorem8, discussion before Proposition11. Source-supported: bounded observation likelihood or bounded transition-integrated likelihood, plus bounded local square-root approximation errors, gives an accumulated Hellinger bound containing the observation-evidence denominator. This is an approximation guarantee conditional on achieved errors; it is not a guarantee that fixed-rank Adam finds them. Their discussion explicitly leaves additional square-root Sobolev analysis open. Resource: density approximation error, not GPU memory or sample complexity; applies to their sequential construction, not automatically our normalized local loss.

Derived experimental implication: J2d must retain full-state error and recurrent held-out forecasts alongside optimized query loss. A small selected-query discrepancy alone does not meet the theorem's state-error premise. The current .05H² term is a prospective practical tether, not a proved stability coefficient. Existing classical squared-TT filtering remains closest prior; the candidate contribution is a useful causal approximation procedure if measured benefits justify it.

## 2026-10-20: circular filtering and structured world-model overlap

**Verified prior work:** Pfaff, Kurz, Hanebeck, *Multimodal Circular Filtering Using Fourier Series*, FUSION2015, [author paper](https://isas.iar.kit.edu/pdf/Fusion15_Pfaff.pdf), §§III,V–VI. Truncated square-root Fourier series preserve nonnegative densities; action shifts use coefficient phases. Two circular-motion simulations share known likelihoods/transitions across filters; the ambiguous distance-sensor case compares against grid and particle filters, using a1000-point grid reference. Fourier accuracy/storage success there is published evidence, not ours. Narrow peaks require more modes. Thus a plain circular square-amplitude filter is established prior work; learned visual likelihoods or a distinct approximation objective would need separate validation.

**Verified preprint:** Li, Zhang, Xie, Lan, Pan, Xu, *Koopman Dreamer: Spectrally Constrained Latent Dynamics for Stable World-Model Imagination*, arXiv2607.19719v1,22July2026, [primary text](https://arxiv.org/html/2607.19719v1), §§IV–V,AppendixA. Rotation–scaling blocks combine with action/bilinear and stochastic terms. Proposition1 assumes bounded residuals/local Lipschitz interaction; effective amplification is spectral radius plus the interaction bound, not the radius alone. The nine DMC tasks use proprioception,500K interactions; baseline curves are published DreamerV3 benchmark data rather than all reproduced runs. This overlaps generic U2 spectral-core claims, while leaving task-specific integration questions open. No inference of visual superiority or global stability follows.

## NS-RIS primary-source check — 20 October 2026

Ning Ning, *Newton–Schulz Retraction-Based Inference Enables Hidden Quantum Markov Models to Outperform Classical HMMs*, arXiv:2608.06554v1,6August2026, DOI10.48550/arXiv.2608.06554. [Primary full text](https://arxiv.org/html/2608.06554v1). §3.1/Algorithms1–2 applies approximate polar orthogonalization to both momentum and parameter feasibility. §3.2/Theorem1 assumes smoothness, unbiased bounded-variance projected gradients and bounded finite-iteration error; its target is stationarity. §§4–5 report synthetic HMM/HQMM likelihood and Splice classification comparisons with EM/COSM, not action-conditioned visual prediction. These are published findings, not our reproductions; equal latent dimension is not matched parameter/storage capacity. No global optimum, calibrated visual-world-model advantage or CPU/GPU quantum advantage follows.

**Derived implementation concern (not a reproduced failure):** the displayed coefficients satisfy3.4445−4.7750+2.0315=.701. Thus the scalar polynomial sends singular value1 to.701; it is not an exact orthogonal fixed-point map. With one-column unit-norm input and zero scaling epsilon, one iteration gives norm.701 and squared norm.491401. This is an exact counterexample to interpreting each finite call as exact Stiefel feasibility, not a disproof of the conditional theorem or all reported experiments. The algorithm explicitly labels its map approximate; admissible feasibility residuals must be checked, and a normalized rollout state does not by itself normalize outcome probabilities when Kraus completeness fails. Before adoption, independently verify the complete executed update and likelihood normalization; consider exact polar/QR controls. The paper supplies a concrete learning-method lead rather than permission to revive F12 or copy an unchecked algorithm. Independent mathematical review requested.

## Fourier belief task-design source
Dritschel–Rovnyak0903.3639v1 metadata and author manuscript §1,p2 read20October2026. Exact scalar spectral-factorization statement and derived task implications are in portfolio_v2/observation/FOURIER_BELIEF_CANDIDATE.md; not a learning guarantee. Multivariable extensions/addenda surfaced but not adopted without full verification.

## Classical task-directed compression overlap
Poupart and Boutilier,*Value-Directed Compression of POMDPs*,NeurIPS2002, §§2–3, [proceedings](https://papers.neurips.cc/paper/2192-value-directed-compression-of-pomdps.pdf). Finite discounted POMDPs; sufficient reward/update-preservation conditions motivate compact belief representations. This is established task-directed classical compression, not a guarantee for a neural Fourier projector or a visual model. Our next design must identify an actual algorithmic/empirical adaptation beyond targeting prediction. CMU E-PCA manuscript retrieval timed out; do not claim its details verified from this attempt.

## 20 October 2026 — F3 overlap check before numerical execution

**Verified prior work:** Pfaff, Li, Hanebeck, *Deep Likelihood Learning for 2-D Orientation Estimation Using a Fourier Filter*, FUSION2021, DOI10.23919/FUSION49465.2021.9627032. [Author PDF](https://isas.iar.kit.edu/pdf/Fusion21_Pfaff.pdf), §§II–IV, equations8–11 and15: network-generated squared Fourier likelihoods, real/complex parameterizations and Hellinger-related training already exist. Their visual experiment uses synthetic rotated shapes and a known circular random walk. This directly limits claims of new image-to-amplitude filtering. **Our prospective distinction:** compress an updated belief using future-query supervision, with owned recurrence and explicit exponential-family comparison. That adaptation remains unproven and is not automatically novel.

**Verified classical alternative:** Roy, Gordon, Thrun, *Finding Approximate POMDP Solutions Through Belief Compression*, JAIR23:1–40(2005). [Author draft](https://web.mit.edu/nickroy/www/papers/jair04.pdf), §4 equations4–5 and §6: nonlinear link functions and belief compression for planning precede this work. The exponential comparator is scientifically necessary; our fixed Fourier basis is not a reproduction of learned E-PCA. [Final author version](https://web.mit.edu/nickroy/www/papers/jair05.pdf); metadata confirmed by Gordon's author page.

**Metadata verified, detailed result not yet verified:** Boularias, Izadi, Chaib-draa, *Prediction-Directed Compression of POMDPs*, ICMLA2008:99–105, DOI10.1109/ICMLA.2008.115; [author publication record](https://rl.cs.rutgers.edu/publications.html). The primary PDF mirror returned403. Do not cite a theorem or experimental superiority from its abstract. Its title/metadata already rule out a first-use claim for prediction-directed compression.

## F3 recurrence training context — verified primary20October2026

Sun, Venkatraman, Boots, Bagnell, *Learning to Filter with Predictive State Inference Machines*, ICML2016,PMLR48:1197–1205. [Paper](https://proceedings.mlr.press/v48/sun16.pdf), §4.2 Theorem4.1: exact predictive states require infinite trajectories, realizability and perfect learning. §4.3 Algorithm2 collects learner-induced filtering inputs; Corollary4.4 bounds one predictor by regret plus best aggregate-data error, with no-regret specialization requiring additional conditions. These are filtering/supervised-risk statements, not GPU-memory or arbitrary neural-optimization guarantees.

**Prospective implication:** if F3's immediate errors improve but owned recurrence deteriorates, distribution shift is a concrete classical explanation worth testing with an independently frozen training-input intervention. This is not permission to alter the current1000-update experiment or evidence that aggregation will work. Learned predictive filtering is established prior work.

## QIB scope conflict — 20October2026

See [primary-source comparison and derived readout example](../portfolio_v2/observation/QIB_SCOPE_NOTE.md). The 2016 no-advantage claim is explicitly challenged by the 2023 fixed-dimension analysis; do not use it to retire density beliefs. Independent source/mathematical review requested. No practical predictive result follows from the entropic comparison.

## MPS optimization geometry — primary verification20October2026

Tang, Khoo, Ying, *Initialization and training of matrix product state probabilistic models*, [arXiv2505.06419v1](https://arxiv.org/html/2505.06419v1),9May2025. §II reports missed boundary correlations for random-start Born-machine gradient descent on a periodic16-spin Ising problem, even at rank20. Eq7/Algorithm1 uses amplitude-space quadratic regularization and sequential site updates. Proposition1 identifies each exact site update with a projected amplitude-gradient step; it is not a global-convergence theorem. §IV.3 reports improved optimization; §V uses TTNS-Sketch warm starts. These are existing algorithms and empirical results. Rank, contraction and sample costs remain relevant despite linear-in-sites language. No sample-complexity guarantee is transferred here.

**Prospective connection:** an optimization question can be scientifically distinct from a representation question. Compare disclosed training geometry on fixed data/representation only if a concrete error decomposition warrants it. This source does not diagnose our F3 neural map, repair J2d's independent-replay failure, or reopen the frozen F12 screen. No code was downloaded.

## Predictive-state classical comparator — primary verification20October2026

Hefny et al., *Recurrent Predictive State Policy Networks*, [PMLR80:1949–1958](https://proceedings.mlr.press/v80/hefny18a/hefny18a.pdf),2018. §3Eqs1–2 represents state via conditional future observations, updates through extension and conditioning, and assumes sufficient predictive observability. §5Eq5 combines policy and prediction objectives; experiments concern partially observed control. Thus future-prediction supervision and learned recurrent filtering are established classical mechanisms. Our finite F3 query set has not been shown sufficient, and F3 trains no policy or learned environment dynamics. A future quantum-inspired comparison must isolate approximation geometry rather than claiming predictive supervision itself as novelty.

## Joint identity memory: targeted primary-source check, 21 October 2026

Liang and Meyer, *Neural Enhanced Belief Propagation for Data Association in Multiobject Tracking*, [arXiv:2203.09948v3](https://arxiv.org/html/2203.09948v3), 16 June 2022. §§III–IV model uncertain existence and associations; Eq.3 adds learned nonnegative corrections to normalized association messages, and Eq.4 modifies false-alarm messages. Loopy BP provides approximate marginals (§II-A); learned shape/motion information is part of the method. This is a strong classical hybrid perception/belief precedent. It does not establish our proposed joint intervention-prediction accuracy or storage tradeoff. A comparison must give controls the same raw information and account for retained features.

Zaech, Liniger, Danelljan, Dai and Van Gool, *Adiabatic Quantum Computing for Multi Object Tracking*, [arXiv:2202.08837v1](https://arxiv.org/html/2202.08837v1), 17 February 2022. §4 Eqs.6–8 formulate constrained assignments and quadratic association costs, with dummy tracks/detections. §5 uses classical solvers for larger problems; Eq.24 derives a constant objective shift on feasible assignments. §6 uses quantum annealing hardware for small examples. This overlaps quantum-labelled tracking but optimizes assignments, rather than validating a recurrent predictive belief compressor on a CPU/GPU. No annealing speedup transfers to our proposed approximation.

## J5 targeted source revisit,21October2026

[Werner1412.5746v2](https://arxiv.org/pdf/1412.5746v2): Algorithm and AppendixD motivate local purification and canonical truncation. The existing COMPRESSION_BOUND_AUDIT.md correction remains authoritative; no unverified printed constant is imported. [Adhikary et al., AISTATS2021](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf), Theorem5.1, concerns non-terminating uniform LPS/HQMM equivalence, not arbitrary nonuniform spatial filtering. J5's detection-bit/count-automaton construction is a derived integration proposal, not a theorem attributed to either source or evidence of competitive performance.

## Local Kraus reduction,21October2026

[Watrous2018, Chapter2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), Theorem2.22 and Corollary2.23 (printedpp82–84), provide finite-dimensional CP/Kraus representations and their freedom. Our per-physical-label Gram refactorization is a derived application, not new channel theory. It preserves declared diagonal probabilities but need not preserve the full physical density; future equivalence requires J5's restricted observable model.

## Purification choice and compression — targeted follow-up, 21 October 2026

**Established prior:** Hauschild et al., arXiv:1711.01288v2 (7 Jan 2019), PRB98,235163(2018), [primary text](https://arxiv.org/html/1711.01288v2). Eq1 and §§II–III: ancilla unitaries preserve the full density operator; local disentangling seeks lower-entanglement purifications. Benchmarks concern thermal states and quantum quenches. This is approximate optimization, not a guarantee of efficient global optimum or predictive learning. Resource: tensor bond/entanglement and numerical simulation effort.

**Established prior:** Godinez-Ramirez, Milbradt and Mendl, arXiv:2409.08127v2 (14 Aug 2025), PRA112,012224(2025), [primary text](https://arxiv.org/html/2409.08127v2). Eqs28–29 map Kraus completeness to isometries; Eqs37–41 optimize approximation of a reference superoperator and vary channel rank. Assumptions include real nearest-neighbor operators and translation symmetry; tests use Kitaev-wire and PSPL models. This optimizes approximate channels, not merely a fixed-channel gauge. It establishes neither learned visual prediction nor classical-world-model superiority. Use arXiv version metadata; the HTML display date differs.

**Project inference/prospective question:** J6's physical-label-dependent Gram refactor preserves declared probabilities, but need not preserve full rho. Therefore it must not be equated with a global ancilla-only unitary. J7 tests one fixed refactor/rounding recipe. Future representation selection could be useful, but novelty and benefit require a specific observation-preserving algorithm, total cost and fair classical comparison. These references constrain generic novelty claims without eliminating that adaptation question. No new numerical result or additional experiment follows from this note.

## Classical association memory — targeted visual integration check,21October2026

Vo, Vo and Phung, *Labeled Random Finite Sets and the Bayes Multi-Target Tracking Filter*, arXiv:1312.2372v2 (28Feb2017), DOI10.1109/TSP.2014.2364014; [primary text](https://arxiv.org/html/1312.2372v2). §§II-C/D, Eqs3–7 assume conditionally independent point detections, independent Poisson clutter and independent object evolution; Eq11 represents labeled joint beliefs by weighted product components. Proposition5 gives exact discarded mass for unnormalized truncation and a normalized L1 bound of twice the discarded fraction. §IV uses ranked assignment to avoid exhaustive hypothesis enumeration. This supports a strong classical association-memory comparator, not an unconditional scalability or normalized-error optimality guarantee.

Project implication (derived): a fixed occluder can enter per-object detection probability; mutual occlusion or merged detections generally need a different joint likelihood. Do not call a standard independent-detection GLMB filter an exact oracle under those changed assumptions. Use a fixed-known-label specialization and share commands/frontends before assessing tensor compression.

## 21October2026: targeted efficient construction dependency (Zhao–Cui2024)

Source: https://www.jmlr.org/papers/volume25/23-0743/23-0743.pdf , §2.2 pp7–8, Algorithm1, §3.1, §7 limitations. Existing verified bibliography entry retained. The paper describes cross/alternating construction with O(m l r²) function evaluations and O(m l r³) arithmetic; required ranks can grow with dimension/concentration. Squared-density approximation and sequential filtering already exist. These counts do not establish a bounded cost to compute our marginal posterior oracle or guarantee learned compression. **Derived project implication:** any J8-inspired efficient algorithm must account for oracle evaluation, achieved error, rank and iterations; dense sqrt(q) is only a diagnostic. No novelty claim for squaring a tensor train. No implementation downloaded or new experiment selected from this read.

## Targeted post-J9 contact-task check —21October2026

Revisited existing primary sources rather than restarting review. [DINO-WM v2 Appendix A.4.2](https://arxiv.org/html/2411.04983v2) reports causal-mask/history ablations on PushT. History helps in that setup; this does not establish irreducible uncertainty or a calibrated likelihood. [JEPA-WM v4 Appendix G.1, Action precision Push-T](https://arxiv.org/html/2512.24497v4) supports contact-sensitive action precision as motivation, not hidden-friction or large-belief claims.

**Source-code observed:** pinned official JEPA source commit13cf1d9c7e476f53c17714d2e0f1dc239a883ce0 exports poses and optional agent velocity; _set_state assigns these then advances physics. It is not a demonstrated full checkpoint roundtrip. Missing fields do not establish predictive relevance. Receipt and exact lines: ../portfolio_v2/observation/PUSHT_SOURCE_CONTRACT_AUDIT.json. **Proposed/derived:** full-history reset replay is another possible reference, but neither it nor an image-conditioned posterior is validated. Finite go/no-go audit: ../portfolio_v2/observation/PUSHT_CAUSAL_REFERENCE_AUDIT.md. No new asset or numerical evidence.

## Dynamics extension21October2026

Cross-reference THEORY_TO_EXPERIMENT.md dynamics table for exact assumptions/equation locations; LITERATURE_MATRIX.md has verified primary links. Important corrections: old dense unitary core already permits interactions; local architecture bias remains untested. Locality/TEMPO claims cannot pass through an arbitrary learned encoder or memory cutoff. QNG is prior art; metric computation and singular directions have real classical cost.2608.19779latestv2 is a preprint with restricted exact/asymptotic finite-state comparison, not a finite-GPU performance theorem. Preserve project's independent critique of the printed Werner sqrt(2) norm bound; use safe2delta normalized-factor derivation. New D1 mechanism is learned action-conditioned local-circuit dynamics, not probability compression rebranding.

QSWM2608.05371v1 latestversionverified21October; inspected§§4–6 equations and stated classical controls. Its empirical complex transition is not guaranteedunitary, densityvariant realrankone; generic actionformalism not evidence of empirical control/planning. This limits the novelty claim to a useful specific action-conditioned structured learning/integration method, if demonstrated. D1 remains a prospective bounded mechanism comparison. Lindblad originalDOI10.1007/BF01608499 metadata found, primaryfulltext route returnediframe only; no new theorem quoted from unreadfulltext.

21October: targeted primary HNN1906.01563v3 inspection§2Eq2–3/§3.1 verifies learned scalar Hamiltonian/symplectic-gradient and derivative-supervision assumptions. Relevant strong structured classical alternative for any later practical physics claim; not newly executed or retroactively part of D1. User's quantum-inspired goal does not justify omitting suitable classical physics priors.
