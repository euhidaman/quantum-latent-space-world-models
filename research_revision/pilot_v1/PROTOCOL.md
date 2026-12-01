# Stage C1 v1 — within-layout auxiliary integration

Frozen prospectively 2026-10-19, after metadata audit and before selected image
features or model scores. This narrows the approved engineering pilot; it is
not the independent-scene scientific Stage D or latent-core replacement.
The prior protocol is retained in EXPERIMENT_PROTOCOL.md and archive/.

## Dependency resolved

Can the mixed PSC and nonnegative TT implementations learn through the same
frozen Wall inputs, action transitions, observation update and feature readout,
while retaining probability/numerical/causal invariants? This checks integration
needed before a separately costed replacement, not a phase benefit mechanism.

## Inputs and split

data_manifest.json freezes 12 training and4 validation whole trajectories from
the one-layout approved archive. Episode0 is training (already used for the
baseline); all16 are excluded from future untouched evaluation. No final test.
Selection uses a score-independent SHA ordering; exact state/action duplicates
cannot cross splits. Before images, compute every cross-split full-trajectory
state/action RMS pair. Stop if BOTH state RMS<1pixel and action RMS<0.1 raw unit;
record all values; never silently reselect. This only screens extremely similar
trajectories, not semantic independence. All1920 share geometry; no scene or
generalization claim, and correlated windows are not independent units.

Starts0,15,30; context is the initial frame/proprio only; target frames start+
5,10,15; group5 consecutive 2D actions into10 values. Image50 is excluded.
The windows have disjoint action intervals but share endpoint observations.
Raw positional states are observed proprio and privileged binned supervision,
not hidden multi-object futures. Fixed [16,32,48] bins, support[0,65).
Use the exact verified official preprocessing, pretrained normalization and
frozen encoder/predictor. No statistics fitted on validation. Hash metadata,
each selected image payload, reference sources and before/after host weights.

## Models and controls

src/qiwm_nibi/auxiliary.py specifies two coordinates,d4, PSC chi2/kappa2 vs TT
chi8; common bridge/readout/likelihood and equal real trainable parameter counts.
PSC uses local action/context-conditioned unitaries; no interaction, Kraus-rank
growth or compression. TT composes local stochastic matrices. These are different
dynamics classes: unitaries preserve density spectrum before observation, while
stochastic maps may dissipate. Gauge/null directions differ. Equal raw parameter
counts do not equate effective capacity or computational cost.

Readout adds one shared384-feature residual to all256 frozen host patches. The
untouched host prediction is a feature-MSE reference. Both arms receive identical
initial features, proprio, actions, targets and optimizer/batches. Future target
features never enter rollout; the separate teacher-evidence filter branch only
contributes observation likelihood training loss. Context operators depend on
initial exogenous observations, not current density. No end-to-end host gradients.

## Fixed run, endpoints and interpretation

config.json fixes2seeds(17,29),200Adam steps,batch4,lr0.001,clip1,onecapacity,
NLL+featureMSE+0.1observationNLL,final-step checkpoint only. No search or best
validation selection. Full paired inputs and batch ordering match. Save initial
and final per-window metrics, predictions, checkpoints including optimizer/RNG,
parameter counts, loss traces, gradients, timing and peak allocator memory.
Report per-trajectory averages, paired PSC-minus-TT differences and range across
4 validation trajectories/2initialization seeds, separately. Seeds and windows
do not create independent environments. No significance or success threshold on
loss; negative/inconclusive findings remain results.

Engineering gates: finite gradients/outputs, normalized probabilities atol1e-5,
repeat and last-action prefix atol1e-6, immutable cached host outputs, hashes.
CPU correctness additionally checks dense oracles, complex finite differences,
unitary/stochastic constraints, Bayes conditioning and state_dict fidelity.
Action-negated open-loop prediction differences are descriptive, with no fitted
effect threshold. Save final gradients on first batch; report null directions.

Finite-candidate interface: first validation trajectory/start0 only,4fixed raw
action candidates(recorded,zero,negated,time-reversed15actions),correctly
renormalized; host outputs cached for each. Goal is observed target at15. Cost
is terminal featureMSE+0.1 expected normalized squared bin distance(/18).
Record all costs/ranks/probabilities; no simulator execution or CEM/planning
success claim. The recorded candidate is not a ground-truth optimal action.

## Resources and review

Seven tiny CPU tests precede GPU preparation. Feature cache request1H100,2CPUs,
16GiB,5min; approximately160 encoded frames and48 short host rollouts plus4
candidates. Baseline42.6s included load;5min allows bounded ZIP reads/encoding.
Write<250MiB cache in unique scratch run; quota checked. Training request is
prepared separately after this cache is validated and independently reviewed;
estimate5min on1H100/2CPUs for800tiny updates, no host forward/backward.
Both requests must pass current preflight, budget reservation, concurrency1 and
independent review. Existing4GPUh/12CPUh ceiling includes all failures. No new
assets, no replacement training. If a gate fails, preserve outputs and diagnose;
no automatic retry. A later causal phase/dephasing or interacting replacement
study is prospective and needs its own protocol/cost/authorization assessment.
