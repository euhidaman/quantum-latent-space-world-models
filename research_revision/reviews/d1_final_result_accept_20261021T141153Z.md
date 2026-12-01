# ACCEPT — independently validated negative D1 recipe result

UTC 2026-10-21T14:11:53.151557+00:00. This accepts evidence and fixed negative disposition, not a useful quantum-inspired advantage or a family-level impossibility.

## Validity, completeness and accounting

Producer24750887 COMPLETED0:0,1006allocatedCPU seconds; independent audit24751531 COMPLETED0:0,30seconds. Rehashed26package bindings per run and all293producer/2audit outputs; target and allocation/job/manifest/accounting bindings match. Audit passed991,958scalar comparisons with failures[], maximum recorded discrepancy1.173515816e-5 within the original per-array absolute/relative thresholds. All20runs/57,344updates/244checkpoints retained. Selectedfinal checkpoint prediction/metric replay, initial state validation, intermediate schema/Adam/RNG and source integrity checks passed; intermediate optimizer trajectories were not independently replayed. No tolerance changed.

D1 inclusive total27checks+20profile+1006fit+30audit=1083CPU seconds=.300833333CPUh,0GPU. Resumed execution1056seconds; originalblockedpreflights add no invented compute. Fitrunner997.904s/peakRSS613172KiB; auditrunner21.142s/559920KiB. Global remaining3.568888889GPUh/9.34CPUh, zero reservations. Measured fit output80.62MB before report. Request/reservation was an upper bound; actual allocation is charged.

## Audited outcome

Both frozen mechanism and practical flags are FALSE. All12final H0 reconstruction flags pass<=.02. CALselects O-full and ridge, and all learned arms choose LR.003 under the frozen pilot rule. Allarms remain visible. The following are scalar summaries of audited saved JSON, not a new tensor/model replay:

| Arm | Mean primary h1–32 | MSE at h8 | MSE at h32 | Mean zero-action primary |
|---|---:|---:|---:|---:|
| Q-edge | .446494 | .002412 | 1.481881 | .402301 |
| Q-local | .470682 | .002916 | 1.588661 | .430242 |
| O-full | .010554 | .001052 | .044163 | .008274 |
| GRU | .018626 | .001144 | .083253 | .010638 |
| Ridge | .000112175 | .0000262404 | .000288046 | not part of saved intervention comparison |

Persistence primary1.733723; constant-velocity3.316440. Passing persistence competence is therefore real but insufficient: cheap train-only ridge dominates every learned pipeline by a large margin. Ridge is evidence that this small fully observed task is predictively tractable under the allowed data, not proof that it is exactly linear or every richer task unnecessary.

Edge-minus-local seed differences[-.190929,+.192940,-.074575]; mean-.024188 and conditional128trajectory bootstrap95%[-.054617,.005418]. Edge improves69/128seed-averaged trajectories; heterogeneity and one reversed seed prevent the frozen all-seed10%criterion. Edge-minus-Omean+.435940, interval[.417909,.454657]; all128seed-averaged trajectories favor O, and all128alsofavorGRU. Do not treat384seed/trajectory pairs as independent or the conditional interval as comprehensive training-seed uncertainty.

## Mechanism and optimization limits

H0passes remove the specific failed reconstruction gate as the leading failure flag; they do not prove sufficient learned coordinates or optimal decoder geometry. Q-edge h8 is a single-horizon MSE, not the mean of h1–8. Its h16mean.144316 and h32mean1.481881 show pronounced deterioration outside the trained H8rollout. O/GRU trained with the same horizon deteriorate much less. Thus a short-horizon objective mismatch is a plausible unresolved contributor, not an established unique cause or excuse to discard the H32primary.

AllQ-edge/Q-local/GRU seeds improve finalCAL by>10%from3072to4096; two of threeO seeds do too. This supports the frozen ongoing-optimization flag, not convergence, globalcapacityfailure or permission to extendtraining. Local-edge benefit remains confounded by15extra core coefficients and globalencoder/readout; Q-local is not a correlation-free model. O-full has more parameters and a different transformation family; common information/statebytes do not equate geometry or initialretention. The strong classical result nonetheless establishes the recipe's lack of competitiveness under this matched training opportunity.

Mean intervention-displacement MSE is approximately.056931Q-edge,.053878Q-local,.002638O,.007648GRU. Both quantum-inspired arms also have substantially worse matched zero-action forecasts. Accurate action-conditioned prediction, not merely action sensitivity, is the relevant evidence. No planner or control result was tested. Native q/p errors also favor the classicallearnedcontrols; the difference is not solely normalization vocabulary.

Summed per-run recorded intervals acrosspilots/finals: Q-edge335.998s,Q-local296.332s,O238.052s,GRU117.686s. These intervals include updates/periodicCAL/checkpoints but exclude finalprediction/save and shared setup; use total1006allocatedseconds for completefitcost. State128bytes/example is shared, while parameters,caches,Adamstate and fullprocessmemory differ. This is a modestCPUrecipe comparison, not a general runtime scaling benchmark.

## Decision and one next action

Close the fixedD1recipe negative and preserve its complete audited evidence. Do not automatically extend epochs, change training horizon, harden the oscillator task, run D3preconditioners, or infer that interacting unitary/dissipative models are generally useless. No numerical follow-up on this near-linearly-predictable regime presently has a demonstrated practical need. The one recommended next action is a short prospective decision contract for a genuinely motivated driven hidden-memory/dissipation task with common causal observations and a strong augmented classical reference; it must identify a prediction dependency absent from D1 before any D2implementation/spend. The outstanding H8→H32optimization question can remain documented rather than launching a rescue sweep.

## Bound reports

- Producer /home/euhid/qiwm_nibi/research_revision/runs/portfolio_local_dynamics_fit_cpu_20261021T134808Z_e0bcb7e9/report.json SHA bf7731604065e8ef419e222979dd1ac684e8edf2189354be0438ac1a462b44d5
- Audit /home/euhid/qiwm_nibi/research_revision/runs/portfolio_local_dynamics_audit_cpu_20261021T140747Z_e200523e/report.json SHA 472d6d87019ed6355390a305461c96b251997ee0b5511a732ff83e2b253dc276
