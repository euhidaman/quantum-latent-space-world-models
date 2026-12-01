# J5 exact tensor-instrument correctness and profiling

Prospective21October2026. No result exists. Separate engineering dependency after the accepted negative J4 screen. Nested cap0GPU/.10CPUh including120s evaluator,120s audit and120s reserved only for diagnosed reviewed failure. No fitting, compression, new assets or scientific advantage test.

## Question

Can the local action/detection-branch construction implement the declared causal belief update and count forecasts without expanding the6^n physical density in its inference functions? Compare a locally purified tensor and a strong nonnegative probability TT using the same local transition/count automaton. Both exact algorithms MUST agree with dense reference. A disagreement is a correctness failure, not empirical superiority.

## Fixed fixtures and information

n=2,3,4; two initial-mixture seeds71011/71013. Each initial probability is an equal-weight mixture of two product laws; sample each component/site six-vector from RNG.uniform(.1,1), normalize. This is a classical independently defined fixture, not a quantum-generated performance dataset. Direct cores are nonnegative with internal rank2. Purification places the mixture label in the FIRST auxiliary index (size2) and propagates it on rank2 bonds; other auxiliary sizes1. Include a gauge-transformed copy in a separate invariant check, not as extra independent evidence.

Sensor probabilities p=(.95,.95,.05,.05,.75,.25). Actions at step t=0,1 are [-1,0,1,0][(i+t)%4]; local noise(-1,0,1) weights(.1,.8,.1). Same available information as the J3 physical law; these are explicit mathematical fixtures, not historical trajectories or new empirical data. Positive initial laws allow collisions and multiple compatible identity/detection assignments.

Two fixed histories for every n/seed:
- H1: action0, y=(1,0,0,0,0,0); action1, observed y=allzero. Both algorithms own their evolving state; never replace it with the dense reference.
- H2: action0, y has one count in each of cells0..n-1. One-step high-count stress only.

At the final state of each history, predict h0,h1,h2 with zero action and no future sensor, using each arm's OWN state. Read out the full distribution of occupancy count in cell0 and separately cell2 through count-message contractions. These are defined outcomes but no calibration/planning claim. Save every intermediate core set, normalizer, readout, timing and size. Dense reference is a third separate calculation for correctness only.

Extra fixtures: n2/seed71011 full28-outcome detected-count normalization via BOTH compact constructions (sum y<=2); for n2/3/4 verify full sensor-law completeness against product-binomial reference at all physical configurations (28/84/210 outcomes). Impossible y with n+1 detections must return an explicit zero-mass outcome without normalization; missing-frame update returns the prior unchanged and differs from observed zero under heterogeneous p. Fixed nontrivial identity action must differ from zero-action prediction on at least one declared initial mixture. Global amplitude sign and internal diagonal gauge diag(-1,2) with inverse must leave readouts/norm unchanged. These are correctness checks, not trained effect thresholds.

## Count-state sets and work bounds

At cut i, retain v with0<=v<=y and max(0,sum(y)-(n-i))<=sum(v)<=min(i,sum(y)). Initial/final states are0/y. The set can contain paths incompatible with a particular x, but local edges enforce detection at its actual cell and contribute zero otherwise. Construct these tiny integer sets before any tensor allocation; empty sets mean impossible evidence.

H1 first count widths <=2, thenzero width1: internal ranks<=4 throughout. Auxiliary sizes after two updates are first72/others36, and after two prediction steps first648/others324. H2 widths at n4 are1,4,6,4,1, so internal ranks8,12,8; auxiliaries first12/others6 after sensor andfirst108/others54 after two predictions. Largest declared core<=31104 FP64 entries, with total state<1MiB (assert actual before allocation). Sensor construction allocates sparse-edge entries in dense small cores; zero-filled entries count as storage. No hidden sparse-memory claim.

Normalization and count queries use an environment matrix on bond indices, contracting E_ab with A_a,x,k,r then A_b,x,k,s in two stages. Never materialize a full r^4 transfer. Each cell-count message has<=n+1 matrices of sizeR²; contract each physical value and advance count by1[x=cell]. Record largest explicit intermediate ndarray and final core bytes; process peak RSS additionally covers LAPACK/BLAS/Python/library allocations. Dominant ordered contraction cost per environment/physical value is O(k*(L²R+LR²)); width multiplies this for count messages. R and k maxima must be paired by fixture as above, not multiplied as if simultaneous. Independent dense reference is at most1296states; no large visual encoder or GPU involved. These bounds motivate120s oneCPU/4GiB with80s runner guard; profile outcome determines any later resource request.

## Acceptance and independent audit

All finite probabilities normalized and nonnegative within FP64absolute1e-10; direct cores nonnegative before gauge tests (gauge only on purification). Every saved final/intermediate diagonal for n2/3 and all declared compact readouts/norms for n2/3/4 must match independently propagated dense reference within1e-10. For n4 do not decode full purification during inference; independent auditor may evaluate fixed physical slices or dense reference readouts. Exact completeness/invariants tolerance1e-10; action and zero-versus-missing distinctions require difference>1e-8 on designated fixture, fixed before execution. No threshold on relative speed or memory, no learned statistical significance.

Auditor must independently contract saved cores, check schemas/count sets/auxiliary growth, reconstruct reference law with roll-based local transitions and direct binomial likelihood, replay count probabilities, recompute summaries and check all hashes. It must not import producer action/instrument/readout implementations. Preserve failed outputs and stop on failure. Do not relax criteria or automatically retry. Success admits only a correct finite tensor-native interface; it does not validate long recurrent stability, compression, learnability, natural-image inference or quantum advantage.

## Scientific decision afterward

If correctness fails, diagnose before any new run. If exact costs already exceed dense/classical costs in these sizes, retain them explicitly; do not call logical coefficient counts operational savings. Before a longer recurrent experiment, define a justified compression rule and strong positive classical approximation, freeze a new protocol and reviewer gate. No broader campaign or training follows automatically. The detection-bit instrument differs in offdiagonal state from sqrt-likelihood updating, while exact observed laws agree; that approximation choice must remain visible.
