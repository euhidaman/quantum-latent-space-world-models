## Current interpretation correction — 20 October 2026

Known mathematical ingredients and exact classical implementations do not rule out a useful research contribution. Novelty may lie in an adaptation, learning or compression procedure, integration, or a well-supported empirical finding. All older statements requiring a fundamentally new mechanism are interpreted through this correction. Direct overlap still requires precise attribution and competitive controls. [Theory map](THEORY_TO_EXPERIMENT.md) and [portfolio](DIRECTION_PORTFOLIO.md) identify the current concrete questions.

# Primary literature and novelty matrix

Cutoff/access: **2026-10-20**. A bounded scoping review, not proof that no other prior work exists. Versioned primary text checked below; bibliographic fields retrieved from primary metadata in `literature/sources_20261020/retrieval_manifest.json`. Full metadata and source hashes are retained; title/author strings are not invented. “Published result” below never means reproduced here. New assets were not downloaded.

|Reference / verified source|Specific support and assumptions|Implication / novelty limit|
|---|---|---|
|Terver,Yang,Ponce,Bardes,LeCun, *What Drives Success in Physical Planning with Joint-Embedding Predictive World Models?*, arXiv2512.24497v4,2026revision ([text](https://arxiv.org/html/2512.24497v4))|§3Eqs1–4 distinguishes encoder, action encoder, predictor and planning cost; §§4–5 study conditioning/rollout/planning. Frozen visual encoder plus trained action-conditioned dynamics.|Our official host reference. AdaLN, training horizon and planner can explain gains without structured state. Feature-error improvement is not automatically planning improvement.|
|Zhou,Pan,LeCun,Pinto, *DINO-WM*, arXiv2411.04983v2 ([text](https://arxiv.org/html/2411.04983v2))|§§3.1–3.2 frozen spatial DINOv2 features, action-conditioned transition and MPC; §4.4 patch/global feature comparison.|Spatial preservation is a serious classical explanation. Encoder alone is not a world model. Planning benchmarks require the full transition and action-search protocol.|
|Assran etal, *V-JEPA2*, arXiv2506.09985v1 ([text](https://arxiv.org/html/2506.09985v1))|§2 action-free video pretraining; §3 separately trains V-JEPA2-AC using action/proprio inputs and autoregressive loss; §4 robot planning.|Do not label base video representation checkpoint an action-conditioned planner. Larger pretrained encoders and robot interaction data complicate cost/data comparisons.|
|Mur-Labadia etal, *V-JEPA2.1*, arXiv2603.14482v3 ([text](https://arxiv.org/html/2603.14482v3))|§2 dense/deep self-supervision; §3.3 adds a frame-causal action predictor trained on DROID, with teacher forcing and rollout losses.|A newer dense-feature competitor, not a free drop-in model or authorized download. Its robot-control evidence cannot be inferred from representation scores alone.|
|Maes,LeLidec,Scieur,LeCun,Balestriero, *LeWorldModel*, arXiv2603.19312v3 ([text](https://arxiv.org/html/2603.19312v3))|§3Eqs1–3 prediction plus SIGReg, joint encoder/predictor learning; §3.2MPC and §4control.|Strong efficiency alternative: our frozen-feature method must account for pretraining and decoder cost. Different representation/training regime; do not transplant published numbers into a controlled table.|
|Achituve,Dikstein,Diamant,Netzer,Habi, *Adaptive Latent Capacity for World Models*, arXiv2609.32921v2 ([text](https://arxiv.org/html/2609.32921v2))|§3sequence-conditioned latent prefixes and MixSIGReg; experiments compare compact planning capacity.|Current classical compression competitor. A small latent alone is not novel; compare success-cost frontier, including selection/tuning costs.|
|Hafner etal, *Learning Latent Dynamics for Planning from Pixels*, ICML2019,PMLR97 ([paper](https://proceedings.mlr.press/v97/hafner19a/hafner19a.pdf))|§3Eq4RSSM deterministic+stochastic state, Eq3variational objective; §2CEM planning with reward.|Closest established stochastic-filter design. Learned posterior update and outcome prediction already exist classically. Reward-based online protocol is not our offline goal-conditioned setting.|
|Hafner,Pasukonis,Ba,Lillicrap, *Mastering Diverse Domains through World Models*, arXiv2301.04104v2 ([text](https://arxiv.org/html/2301.04104v2))|“World model learning,” Eq1RSSM; categorical stochastic state, recurrent dynamics, reward/continuation/reconstruction and actor–critic imagination.|Strong classical alternative to uncertainty/memory rhetoric. Standard performance depends on whole training/control system, not just the latent core. Nature landing page unavailable in this retrieval; no new published-version claim.|
|Mattes,Schlosser,Herbrich, *Hieros*, arXiv2310.05167v3 ([text](https://arxiv.org/html/2310.05167v3))|S5-based world model and hierarchical imagination; Atari100k experiments.|State-space recurrence and efficient parallel fitting are relevant alternatives. Atari scores do not compare directly with Wall/PushT. Hierarchy is an additional confound if borrowing its full agent.|
|Radha,Goktas, *UWM-JEPA*, arXiv2605.25313v1 ([text](https://arxiv.org/html/2605.25313v1))|§§2–3density state/unitary joint-state spectrum preservation; §§4–6action-target and blind-rollout controls; §7limits.|**Direct prior overlap.** No “first density-state JEPA” claim. Its hidden-velocity findings are published preprint observations, not our reproduction or a general advantage over recurrent models.|
|Jiang,Hossain,Yu,Zhu,Zhang,Guo, *Quantum-Structured World Models*, arXiv2608.05371v1 ([text](https://arxiv.org/html/2608.05371v1))|§§3–5complex/density-like model family; §4Theorems1–3; §6cellular-automata evaluation.|**Direct conceptual overlap.** Compactness assumes bounded tensor structure and compares with an unstructured table. Predictive sufficiency assumes the relevant conditional distribution is preserved/optimally attained; it does not prove training will attain it.|
|Wanaskar etal, *FactorJEPA*, arXiv2608.01049v1 ([text](https://arxiv.org/html/2608.01049v1))|Factorized layout/agent/interaction prediction; limitations explicitly leave action-conditioned forecasting and closed-loop planning untested.|Overlap with factorized feature/predictor design, **not established action-conditioned control evidence**. Avoid treating video forecasting metrics as planning performance.|
|Han,Wang,Fan,Wang,Zhang, *Unsupervised Generative Modeling Using Matrix Product States*, PhysRevX8,031012, DOI10.1103/PhysRevX.8.031012; arXiv1709.01662v3 ([text](https://arxiv.org/html/1709.01662v3))|§IIEq1Born probabilities, Eq2MPS, §II.2NLL; canonicalization allows exact normalization under stated chain structure.|Born likelihood/MPS generative modelling is established. Static distribution fitting does not demonstrate action-dependent visual dynamics.|
|Glasser,Sweke,Pancotti,Eisert,Cirac, *Expressive power of tensor-network factorizations for probabilistic modeling*, NeurIPS2019 ([paper](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf))|§4exact representation separations among nonnegative/Born/purified factorizations; §5fitting experiments.|Rank separations are prior art and depend on model classes/exact representation. No implication for finite-data optimization, approximate visual prediction, latency or SOTA.|
|Srinivasan,Gordon,Boots, *Learning Hidden Quantum Markov Models*, AISTATS2018,PMLR84 ([paper](https://proceedings.mlr.press/v84/srinivasan18a/srinivasan18a.pdf))|§3.2Eq9outcome-conditioned Kraus update; completeness and trace define sequence probabilities.|Channel/instrument filtering is established. Current neural-feature regression lacks this likelihood interface and cannot inherit calibration claims.|
|Srinivasan,Adhikary,Miller,Rabusseau,Boots, *Quantum Tensor Networks, Stochastic Processes, and Weighted Automata*, arXiv2010.10653v1 ([text](https://arxiv.org/html/2010.10653v1))|§4Theorem4.1 and §5Theorem5.1 connect non-terminating uniform Born/LPS to NOOM/HQMM under normalization/fixed-point assumptions.|Classical sequence-model equivalences limit novelty. Do not transfer asymptotic uniform-model results unchanged to finite action-dependent neural channels or compressed factors.|
|Arjovsky,Shah,Bengio, *Unitary Evolution Recurrent Neural Networks*, ICML2016,PMLR48 ([paper](https://proceedings.mlr.press/v48/arjovsky16.pdf))|§2norm/gradient motivation; §4.1Eq7complex-to-real construction.|Norm-preserving recurrence and realification are established. Long-memory toy performance does not guarantee calibrated belief or visual control.|
|Wisdom etal, *Full-Capacity Unitary Recurrent Neural Networks*, NeurIPS2016 ([paper](https://proceedings.neurips.cc/paper_files/paper/2016/file/d9ff90f4000eacd3a6c9cb27f78994cf-Paper.pdf))|§3Lemma3.1/Theorem3.2parameterization dimension limits.|Equal parameter totals need not equal operator families, local Jacobian dimension or optimization geometry. No direct world-model performance theorem.|
|Werner etal, *A positive tensor network approach for simulating open quantum many-body systems*, arXiv1412.5746v2 ([text](https://arxiv.org/html/1412.5746v2))|Purified evolution/compression and appendix factor-distance bounds, subject to canonical environments.|Historical Eq20coefficient discrepancy remains documented in COMPRESSION_BOUND_AUDIT.md. Use independently derived conservative bounds; do not claim an unverified published correction.|

|Sobal,Zhang,Cho,Balestriero,Rudner,LeCun, *Learning from Reward-Free Offline Data: A Case for Planning with Latent Dynamics Models*, NeurIPS2025, DOI10.52202/085713-1465 ([publisher](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3e7cf447f21cd11c846463affefce665-Abstract-Conference.html)); arXiv2502.14819v4 ([text](https://arxiv.org/html/2502.14819v4))|§3.3Eqs1–7 latent action prediction/ensemble, collapse prevention and MPPI; §4 navigation generalization under dataset changes.|Close end-to-end classical comparator for navigation and model-disagreement regularization. Not a measured PushT comparator in this paper; no score transfer. Publisher uses Uladzislau Sobal, manuscript uses Vlad Sobal.|

## Novelty and strongest alternatives

No defensible novelty claim currently follows from complex numbers, density-state JEPA, unitary dynamics, Born probabilities, locally purified factors, or tensor factorization individually. A contribution could be a justified adaptation, learning or compression procedure, world-model integration, or well-supported empirical finding. Its novelty and usefulness require precise prior-work comparison and strong controls; fundamentally new quantum mathematics is not required. The current evidence supports scoped investigation, not a positive novelty or superiority claim.

Competing explanations to test in order: spatial feature preservation/residual fitting; observation/history leakage; effective state and decoder capacity; ordinary recurrence/normalization/retention; regularization and tuning opportunity; only then channel/coherence/rank-specific effects.

## Search coverage and limits

Searches covered named models, action-conditioned visual planning, RSSM/S5 alternatives, Born/HQMM/LPS equivalences and direct overlap through cutoff. New LeWM/ALeWM results make a DINO-only comparison outdated. An exhaustive SOTA registry and all published-method executable settings are not yet verified. No benchmark score from a secondary summary is used.

## Adaptive feasibility recheck — 2026-10-20

**Source-supported:** [UWM-JEPA v1 §§4.2–4.5](https://arxiv.org/html/2605.25313v1) reports action-path collapse in its teacher-target setup and restoration using simulator-generated counterfactual targets. That procedure requires simulator-state access. Its main LSTM comparator collapses to a majority prediction; appendix controls and optimization details matter before transferring the result. **Inference/limit:** future targets containing action effects does not generally prove that a causally restricted predictor can ignore actions; this is a configuration-specific empirical observation, not a universal identifiability theorem. Our blind-versus-recorded visual result therefore warrants alignment/metric/representation diagnosis, not adopting its causal explanation untested. No counterfactual targets or simulator assets are authorized by this literature observation.

**Source-supported:** [QSWM v1 §§4–6](https://arxiv.org/html/2608.05371v1) tests cellular automata, complex realification/normalization and a real outer-product density variant; compactness assumes bounded tensor structure and compares with an unstructured table. **Derived:** the displayed density construction has rank at most one; adding epsilon to its trace denominator gives trace below one for nonzero epsilon, not an exactly normalized state. Congruence plus state-dependent normalization is not generally a linear trace-preserving channel. Its empirical variant consequently does not demonstrate general mixed-state filtering or calibrated belief. This limits the relevance of reported short-horizon scores to our eventual channel hypothesis.

**Prospective contribution sentence:** Determine whether a valid structured action-conditioned memory improves ambiguous visual prediction at matched information and measured resources, beyond a competent spatial classical recurrent predictor. This is a proposed contribution, not established novelty or a result. Current Wall data lacks declared outcome ambiguity; feasibility repairs cannot establish uncertainty benefit.

### Portfolio optimization comparators,2026-10-20

| Reference | Verified evidence | Implication |
|---|---|---|
| Adhikary etal,AISTATS2020,PMLR108:4151–4161 | §4 HMM-generated sequences andSplice; COSMvsGS; EM5restarts; capacitydifferences acknowledged | Densityfilterlearning and feasibleoptimization alreadyexist; Adamfailure is not familyimpossibility |
| Ning,2608.06554v1 | §3 conditionalstationarity;§4 descriptionaccuracy/§5Splice | New competingHQMMoptimization; scoresnotcomparable to ourKL or worldmodelperformance. No genericHQMMnoveltyclaim |
| HSE-HQMM,NeurIPS2018 | Eq21kernelconditioning,§5validityprojection,§6sequenceprediction | Continuousdensityembeddings alreadyprior; PSRNN/kernelrecurrence is a critical classical explanation |

| Additional verified prior work2026-10-20 | Overlap / implication |
|---|---|
| Belief Net,2511.10571v2 | Differentiable classical filtering is prior work; strengthen optimization controls. |
| Quantum HMM compression,2601.16126/PRA062461 | Generic post-training tensor compression is already established. |
| Quantum Adaptive Agents,2607.19156v1 | Controlled-instrument truncation/repair also prior; reference-distribution accuracy differs from arbitrary-input validity. |

| Value-directedPOMDPcompression,Poupart/Boutilier2002 | Classical reward/invariant-subspace preservation precedes any prospectivegoal-awarequantumcompression. No novelty from prioritizingdecision-relevantmemoryalone. |

| Preskill, Quantum Shannon Theory1604.07450v5; Gu et al., NatCommun3,762(2012) | Holevo memory bound and quantum predictive simulation | Complete persistent memory; fixed future measurement/control; entropy and physical dimension differ from classical storage | Generic quantum predictive-memory motivation is prior work. F5 applies the bound to our declared process; no novel theorem or empirical superiority follows |

| PSRNN2017§4–6; RPSP2018§3 | Classical normalized bilinear memory, factorization, controlled predictive-state filtering | Initialization, normalization and action intervention are explicit; continuous consistency is qualified | Closest explanations for density-filter learning gaps; action-conditioned recurrence and tensor gates alone are not novel |

| Jacobs–Steck, Contemporary Physics47(5),Eq22–24; HSE-HQMM2018 | Continuous Gaussian measurement and continuous-observation density filtering | Completeness integrates over a declared measure; missing output marginalization differs from deleting the emission | Gaussian visual-feature interface is mathematically feasible but established constructions alone supply no novelty or empirical benefit |

### J novelty refinement, 20 October 2026

Zhao–Cui JMLR2024 is a direct squared-TT sequential-filtering comparator; see literature/source_notes.md. Generic positive amplitude filtering is established prior. J stays design-only until a distinct dynamic/learning question and fair classical resource comparison are specified.

## Classical learning confound update — 2026-10-20

| Prior work | Verified mechanism/assumption | Consequence |
|---|---|---|
| Hsu–Kakade–Zhang2012,arXiv0811.4413v6 | Spectral observable operators; full-column emission rank and conditioning | Single-symbol condition fails for four outcomes/eight states; block methods require separate finite-data checks |
| Jiang–Kulesza–Singh2016,AAAI DOI10.1609/aaai.v30i1.10270 | Spectral start plus likelihood refinement; signed PSR normalization | New family/objective, not a clean C9 initialization-only intervention |
| Hefny et al.2018,PMLR80 | Controlled predictive-state regression plus recurrent refinement/policy | Action-conditioned structured memory/control is classical prior art; no generic novelty claim |

Exact links, sections, metadata and limitations are in literature/source_notes.md. No new fit or change to frozen F4 follows.

## Additional current source

| Source | Resource model | Relevance |
|---|---|---|
| Chen et al.,2610.10756v1 | Quantum circuit resource model | No inherited classical-compute advantage; source_notes details assumptions |

## Experimental consequence of classical fitting prior —20October2026

F8 ordinary controlledEM passes classical competence with the same available data/initials; see portfolio_v1/classical_em/REPORT.md. Published HQMM comparisons already include HMM-EM, so reproducing a weak Adam baseline would be inadequate. Objective, optimization and sparse-boundary effects remain separated from quantum mechanism claims. This is new local evidence, not a new literature claim or benchmark reproduction.

|Deb–Beige–Clark,2604.10315v2§V.4|Temporal correlations under channels|Physical bit/qubit comparison; not learned prediction or classical resource efficiency|

|2507.07432v1|Quantum/post-quantum belief geometry emerges in ordinary recurrent networks|Geometry alone is not novelty or advantage; predictive/resource comparison remains required|Primary§IV.4/AppG; source_notes.md|

|2603.25138v1|Controlled quantum hidden memory and regret under recovery-map assumptions|Action instruments alone are not novel; theorem assumptions unverified here|§2.5,Assumption3.1/Eq24,Theorem5.6|
|1412.3634v1|CP realization via compatible SDR mapping cones|Rank/DOF counts alone do not prove realizability or learning benefit|§4,Theorem21|

|2210.13383v1|Original visual-memory navigation/offline-probing benchmark|Navigation,probing and forecasting scores are differenttasks; data not authorized|§§3.1–3.3|
|2505.20171v1/ICCV2025|SSM+localattention visualmemory|Strong classicalcontext; positioninputs differ from action-onlycontrol|§§4–5|
|2512.06983v1|Memoryencoding/injection recall comparison|Laterquery burn-in tests recall, not unseenfutureprediction; cannot silently transferprotocol|§3|

## Observable-aware approximation additions

| Primary reference | Verified scope | Portfolio consequence |
|---|---|---|
| Kim–Jeong–Oh2609.18246v1,§§3–5 | Coupled state/observable objectives; conditional error decomposition and selected circuit evidence | Attribute the objective principle; test filtering adaptation against equal-work controls |
| White etal1707.01506v2,§III | Truncation protects selected reduced operators; no general positivity guarantee | Compare preservation with positive factor approximations; local fidelity is not future sufficiency |

| Chow–Liu1968; Bhattacharyya etal2011.04144,§3Eq3.1 | KL-optimal tree projection; learning assumptions distinct | Strong adaptive-topology classical control; no recurrent-query guarantee |

### 20October2026 overlap update

|Reference|Verified scope|Implication|
|---|---|---|
|[Pfaff etal FUSION2015](https://isas.iar.kit.edu/pdf/Fusion15_Pfaff.pdf)|Square-root Fourier filtering, known circular motion and ambiguous sensing|Required comparator if F2/U2 chooses periodic beliefs; repeating the representation alone is not an adaptation contribution|
|[Koopman Dreamer2607.19719v1](https://arxiv.org/html/2607.19719v1)|Spectral rotation–scaling world-model core; conditional controlled rollout bound; proprioceptive and LiDAR evaluation|Generic spectral dynamics already overlap; disclose published versus reproduced baselines, and isolate any proposed symmetry/learning adaptation|

NS-RIS learning lead: [primary-source/derived feasibility note](literature/source_notes.md). Conditional optimization guarantee and published nonvisual experiments; adoption blocked on exact normalization audit. This does not alter F12.

### F3 direct overlap, before fitting
Learned squared-Fourier visual likelihoods are already in Pfaff–Li–Hanebeck2021; nonlinear compressed beliefs in Roy–Gordon–Thrun2005. F3's candidate contribution must be a demonstrated predictive-compression learning/integration result; neither squared readout nor neural filtering alone is new. See literature/source_notes.md for exact sections, sources and the unresolved PDC2008 full-text retrieval.

PSIM (Sun et al.2016) supplies the closest recurrence-training context for F3's teacher-input mismatch. See source_notes; any later learner-input intervention is classical training methodology, not quantum novelty.

## Optimization and predictive-state additions,20October2026

|Prior work|Verified scope|Overlap and open question|
|---|---|---|
|Tang–Khoo–Ying,arXiv2505.06419v1|MPS sitewise function-space optimization and warm starts; source_notes.md gives limits|Learning geometry is established; a recurrent approximation adaptation requires its own evidence. No F12/J2d reopening.|
|Hefny et al.,ICML2018|Predictive-state filtering and combined control/prediction training|Prediction supervision is classical prior. F3 could only support a specific approximation procedure if it beats matched alternatives.|

## Joint-identity integration overlap,21October2026

| Primary source | Actual contribution checked | Consequence for candidate direction |
|---|---|---|
|[Liang–Meyer2203.09948v3](https://arxiv.org/html/2203.09948v3),§§III–IV/Eq.3|Classical probabilistic association enhanced with learned messages and raw features|Generic learned belief/perception integration is established; joint predictive compression needs a narrower comparison.|
|[Zaech etal2202.08837v1](https://arxiv.org/html/2202.08837v1),§§4–6|Assignment optimization with QUBO, classical solvers and small quantum-hardware examples|Quantum-labelled tracking exists; this does not establish CPU/GPU belief-compression benefit or planning.|

Our reviewed assignment derivation shows identical exact cut ranks for direct and positive-square-root static weighted-permutation tensors under the stated encoding. It rules out an unfair dense-only comparator, not all dynamic or approximate tensor benefits. F3 is now closed with qualifiedC1positive/C2negative observations and a failed numerical gate; task-directed supervision alone is not quantum novelty.

### Representation choice update, 21 October 2026

| Primary reference | Overlap and limitation for QIWM | Current decision |
|---|---|---|
| [Hauschild et al.,1711.01288v2](https://arxiv.org/html/1711.01288v2) | Purification choice is established prior; see source_notes. | No generic novelty claim. |
| [Godinez-Ramirez et al.,2409.08127v2](https://arxiv.org/html/2409.08127v2) | Channel optimization/compression is established prior; see source_notes. | Distinguish fixed observable refactor from learned approximate dynamics. |

J7 remains a controlled recurrence/compression feasibility test with five fixed arms, not a new-physics claim. A later learning/integration contribution would need its own concrete benefit and comparison, rather than novelty inferred from terminology.

## Post-J9 targeted task implication —21October2026

DINO-WM v2 A.4.2 and JEPA-WM v4 G.1 support history/contact-sensitive prediction as a practical motivation, not a belief-memory superiority claim. Existing predictive-state/value-directed/observable-weighted tensor filtering prior means generic query-aware compression is not a new contribution. A specific efficient adaptation and useful operating point are still missing. Pinned simulator-source audit and decision: portfolio_v2/observation/PUSHT_CAUSAL_REFERENCE_AUDIT.md. No new broad literature review or asset acquisition.

## Targeted dynamics extension —21October2026

| Primary source / checked version | Supporting location | Novelty and experiment implication |
|---|---|---|
| [Arjovsky, Shah, Bengio, Unitary Evolution Recurrent Neural Networks, ICML2016](https://proceedings.mlr.press/v48/arjovsky16.html) | §2,Eqs1–4 | Unitary recurrence and state-gradient motivation are prior art; D1 must establish task-specific learned interaction utility. |
| [Stoudenmire, Schwab, Supervised Learning with Tensor Networks, NeurIPS2016](https://proceedings.neurips.cc/paper_files/paper/2016/hash/5314b9674c86e3f9d1ba25ef9bb32895-Abstract.html) | §§2–3,product features/MPS training | Tensor adaptation/learning is a legitimate contribution type but already precedented. |
| [Vidal, PRL93,040502,2004](https://arxiv.org/abs/quant-ph/0310089) | Eqs22–25 | Conditional low-rank simulation cost; no generic learned-latent guarantee. |
| [Nachtergaele, Sims, Lieb-Robinson Bounds in Quantum Many-Body Physics,1004.2086v1](https://arxiv.org/abs/1004.2086) | Thm2.3 | Bounded local interactions; not a guarantee through global observation/readout. |
| [Werner et al.,1412.5746v2](https://arxiv.org/abs/1412.5746) | Local purification/Trotter; Lemma1 scrutinized | Positivity construction prior; use project's conservative derived error bound. |
| [Strathearn et al., Nature Communications9,3322,2018](https://arxiv.org/abs/1711.09641) | TEMPO influence-functional/ADT construction | Temporal compression depends on bath/memory/rank assumptions; direct classical-data transfer unproved. |
| [Ashtekar, Schilling, gr-qc/9706069v1](https://arxiv.org/abs/gr-qc/9706069) | Projective Hilbert/Kähler formulation | Geometry established; task alignment and optimization utility remain empirical. |
| [Stokes et al., Quantum4,269,2020](https://quantum-journal.org/papers/q-2020-05-25-269/) | Eqs5–13,QGT/FS/pseudoinverse | QNG prior; actual metric/solve overhead must be counted. |
| [UWM-JEPA,2605.25313v1](https://arxiv.org/abs/2605.25313) | Joint unitary latent/environment; counterfactual experiment | Direct retained-memory overlap; preprint, not novel ingredient. |
| [Lumbreras et al.,2608.19779v2](https://arxiv.org/abs/2608.19779) | Framework and AppendixThm23–31 | Physical finite-state/exact/asymptotic distinction, not practical real-GPU advantage. |

D1 controls ordinary recurrence, norm preservation, learned decoder and extra capacity explicitly; it does not isolate phase, geometry or tensor scalability. Prior scalar/categorical/compression failures remain as recorded, not renamed into new dynamics evidence.

**Direct overlap checked in full,21October:** [Jiang et al.,Quantum-Structured World Models,2608.05371v1](https://arxiv.org/abs/2608.05371) remains latestv1,5August2026,preprint. §5 uses normalized complex vectors with learned linear complex transitions and real rank-one density-like states with congruence/trace normalization; §6 uses elementary cellular automata, H4,length32,20epochs and real doubled/normalized/parameter controls. Generic framework includes actions, but that empirical benchmark is autonomous cellular dynamics. D1's action-conditioned exact local unitary circuit is a different recipe; this does not establish novelty of the general idea. Their bounded-bond compactness statement assumes the factorization and compares an unstructured table, not all classical models. No published result is treated as reproduced here.

**Strong structured classical comparison (prospective practical track):** [Greydanus, Dzamba, Yosinski, Hamiltonian Neural Networks, NeurIPS2019,1906.01563v3](https://arxiv.org/abs/1906.01563),§2Eqs2–3 and§3.1. Learns a scalar Hamiltonian whose symplectic gradient predicts dynamics; reported tasks include oscillators and an autoencoder/pixel pendulum. Its derivative supervision and coordinate assumptions differ from D1's state-only rollout loss; conservation belongs to continuous learned dynamics, not arbitrary numerical integration. A credible practical physics claim must consider suitable Hamiltonian/graph/residual dynamical controls, beyond the frozen D1 four-arm feasibility set. Do not add a post-hoc fiftharm or claim D1 covers all such methods. The existing cheap ridge baseline remains visible.
