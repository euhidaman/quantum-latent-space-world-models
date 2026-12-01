# Smallest subsequent training comparison — prospective, NOT authorized

Scientific comparison drafted before profile results; measured costing appended below.
This is a new approval decision even if it fits the global remaining balance.
No training campaign, new assets or submissions follow from this document.

## One question

Can the host-free recurrent core learn action-dependent three-step frozen-feature
predictions, and does its purified transition family offer a consistent benefit
over the matched orthogonal control once initial retention is equal?

Classical alternatives include ordinary norm-preserving memory, decoder/bridge
learning, parameterization/optimization differences and spatial position bias.
A lower training loss alone does not answer this question.

## Small bounded comparison

Use the same accepted core architectures, zero action-head initialization,
identical decoder/bridge parameter initialization per paired seed, H3, and the
existing approved cached features. No encoder or host predictor training.
Two arms × three paired seeds (17,29,43), fixed500 optimizer updates each,
batch4, Adam .001, same loss and gradient clip as the profile. Predetermine a
shared seeded training-window stream per pair. Alternate arm order across seeds;
report order. No sweeps, early stopping, best-checkpoint selection or retries
without diagnosis/cost accounting.

Use the existing12 training/4 validation trajectory IDs and three windows per
trajectory, all within the already inspected single Wall geometry. This is
engineering validation reused after auxiliary inspection, NOT an untouched
holdout or independent scenario/generalization test. Freeze exact split/cache/
config hashes and review the new protocol before execution. Profile's four rows
are a subset of training; no validation-target input enters inference.

At initialization and fixed final checkpoint, report featureMSE and normalized
raw-proprioMSE at each horizon and by trajectory, each seed separately. Pair arms
within seeds; aggregate windows within each trajectory before summarizing. Do not
count windows or optimizer steps as independent experimental units. Report raw
paired effects and ranges; three seeds/four trajectories do not support broad
significance or advantage claims.

At final checkpoint evaluate fixed recorded, physical-zero, and full-window
time-reversed action sequences using the SAME initial observations. Physical-zero
is raw action(0,0) transformed componentwise by the pinned action statistics:
mean(-.005564616061747074,.013197818771004677),
std(.752332866191864,.7466897964477539), repeated15times and regrouped3×10.
Do not substitute a normalized-zero tensor (which represents the mean raw action).
For reversal, reshape the recorded normalized3×10 actions to15×2, reverse all15
elementary time indices without swapping coordinates, then regroup3×10. This is
equivalent to reversing raw-time actions before the fixed componentwise transform.
Compare recorded-action error against each intervention. Also evaluate the initial decoded state repeated
across horizons (same trained bridge/decoder, no transitions) as a static readout
control. It is an ablation of the dynamically trained model, not an independently
optimized static baseline; improvement over it alone does not isolate an action
mechanism. These are diagnostics, not physical counterfactual ground truth: targets
remain the recorded trajectory. Predefine these interventions, never select them
from observed rankings. Retain a read-only original-host MSE reference only as
context; original-host outputs must never be inference inputs to either core.

## Remaining optimization limitation and records

At identity, the16 purified imaginary-diagonal coefficients have zero first-order
effect on diag(rho): diag([iD,rho])=0. This predicts a528-coordinate final-head
null block in exact arithmetic; relative phases may become observable after
noncommuting mixing, while global phase remains null. The classical ring family
does not necessarily share this initial null block. Both arms have zero upstream
action-hidden gradients initially. Preserve initial/final per-group and
per-coordinate gradient diagnostics; floating-point exact-zero counts alone do
not identify null subspaces. Do not claim matched effective Jacobians or optimizer
geometry. Do not silently change initialization or add arms to remove this limit.

## What would weaken the mechanism

Failure to improve validation prediction over static readout, or no consistent
error increase when recorded actions are replaced, weakens the claim that either
core has learned useful action-conditioned dynamics. If purified effects are
inconsistent across trajectory/seed pairs or disappear against the orthogonal
control, there is no support for a purified-family benefit. Even a consistent
improvement would leave effective capacity and optimization as explanations;
quantum advantage, calibrated uncertainty, long-memory generalization and planning
utility remain untested. Do not pivot objectives or change metrics after results.

## Gates and cost

First complete correctness/profile and independent review. Use the measured
cost-based resource proposal below, reserve a separately
approved campaign ceiling inside the original global budget, and obtain protocol/
implementation review before eligibility/test-only/submission. No new data or
model download is required. Larger horizons, new geometry and planner evaluation
are subsequent decisions, not this proposal.

Revision addresses reviews/core_training_prospective_review_20261020T031802Z.md.
Previous reviewed draft preserved under archive/. Active profile unchanged.

## Measured costing proposal — 2026-10-20, approval still absent

Evidence: completed core profile24634366, frozen report/summary in
runs/core_gpu_20261020T033643Z_a1976332. H10080GB, batch2/H3 instrumented median
step12.85296ms(purified)/11.96270ms(orthogonal), encoder excluded. Three seeds
×500updates×both median costs gives37.22seconds at the measured batch2 shape.
Batch4 is unmeasured: a transparent linear doubled-batch scenario gives74.45s,
not a measured guarantee. Add40s startup/data handling and30s final evaluation,
checkpointing and integrity work: approximately145s planning total. These latter
allowances are estimates; preserve actual timings if approved.

**Concrete first request:** one H100,2CPUs,16GiB,4minutes, concurrency1/no arrays.
This requests **0.066667GPU-hours /0.133333CPU core-hours**. Four minutes provides
about95s beyond the planning total for unmeasured batch4/evaluation overhead,
without changing resource/account/routing requirements to seek priority.

**Proposed separate campaign ceiling:** **0.10GPU-hours /0.20CPU core-hours**,
including failures/retries, allocated from the existing global remaining balance
3.935555556GPUh/11.596388889CPUh. This is a new scientific-scope approval request
proposal, NOT spending permission and NOT an extension of the completed profile.
No automatic retry is scheduled. A timeout or failure is preserved/diagnosed;
no retry unless the full requested allocation fits the remaining approved campaign
and global balances and its exact package passes review/fresh preflight.

The dataset is the existing approved feature cache; no new model/data download or
encoder execution. Fixed500updates and final-only evaluation must not be silently
shortened if the estimate is wrong. A partially completed comparison is incomplete,
not a successful subset. Timing repetitions in the profile are not independent
scientific units or evidence of prediction quality. Exact executable package and
new frozen protocol remain prerequisites after separate user approval.

## Independent consistency review and executable prerequisites

reviews/core_report_proposal_consistency_20261020T035230Z.md accepts this as an **unapproved costed proposal**, not a training package. The correctness/profile prerequisite is now complete. After separate approval, freeze the full12/4 trajectory/window manifest and sanitized artifacts, source/cache hashes, paired batch streams, exact aggregation and gradient diagnostic definitions. The current profile bundle contains only four training windows. Full-cache sanitization must receive leakage review and its resource cost must fit the new campaign cap if run through Slurm. Define matching rows/horizons/units for the read-only host contextual reference; it remains outside core inference.

The proposed cap cannot cover two full four-minute requests: if the first consumes all four minutes, only two minutes at the same resources remain. Include preparation/diagnostics/failures; never assume a retry is funded. No further profiling run is required for this proposal.
