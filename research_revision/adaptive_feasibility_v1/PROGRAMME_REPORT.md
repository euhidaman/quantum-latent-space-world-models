# QIWM adaptive feasibility: completed negative/inconclusive programme

Closed 2026-10-20 after the authorized head stage and three decision rounds. All recorded jobs terminal/accounted, all result gates independently reviewed, no active reservation or unattended monitoring. The goal remains a useful quantum-inspired latent-core replacement; these supporting experiments do not establish that goal or a main-track/SOTA result.

## What was tested and what happened

|Stage|Observed result|Actual GPUh / CPU coreh|Detailed evidence|
|---|---|---:|---|
|Frozen-feature affine visual-head refit|Tiny training MSE improves6.30% / 6.79%; historical competence gate still fails. Frozen weights/proprio preserved; FP64 solve/FP32 replay verified.|0 / .011388889|[HEAD_REPORT](HEAD_REPORT.md)|
|Round1: longer optimization, same classical architecture|12 paired seed/arm/phase fits. Tiny fit improves; continued-seed development H1/H3 worsen; all three gates fail.40 GPU replays exact, original CPU parity failure preserved.|.131944444 / .278055556|[ROUND1_REPORT](ROUND1_REPORT.md)|
|Round2: fixed anchored Gaussian visual readout|Tiny fit improves, but all 12 seed×arm×H1/H3 aggregate development comparisons worsen against saved heads. True-state oracle also loses to persistence; all three gates fail.12 independent FP64 replays verified.|0 / .048611111|[ROUND2_REPORT](ROUND2_REPORT.md)|
|Round3: raw temporal alignment/cache diagnostic|No ±1 offset passes fixed criterion.61 same-state cached endpoint pairs have different rawimages;0 identical-image/cache discrepancies detected. Independent raw extraction/calibration audit passes.|0 / .011388889|[ROUND3_REPORT](ROUND3_REPORT.md)|
|Adaptive programme total|Includes allocated preparation, failures, retries, audits and GPU companion CPUs.|.131944444 / .349444444|[Live ledger](../pilot_budget.json)|

Round1 includes failed prefit cuBLAS jobs24646793/24646798, successful retries24647264/24647267, failedCPUparity audit24647607 and separateGPUaudit24647965. Headstage preserves failed24645699, retry24645905, audit24646176. Round2 jobs24648710/24648911; Round3 jobs24649938/24650337. Unsubmitted revised snapshots are retained but incur no Slurm allocation. Full identifiers, manifests, immutable code hashes, configurations, source/data provenance, checkpoints, predictions and accounting receipts reside in the linked stage reports/registry. No model/data download was added.

## What the evidence establishes

The tested repairs do not establish classical replacement competence. They reject a duration-only repair and this particular fixed readout on this reused development split, not every optimizer, architecture or decoder. Round2 recorded H1 refit-minus-saved effect averaged+.06746 (descriptive trajectorySD.13200), H3+.25303 (SD.33986); effects are not uniformly negative across every trajectory. All72 arm/seed/trajectory/horizon entries are in [effect CSV](round2_development_effects.csv), with descriptive variation in [effect JSON](round2_development_effects.json). There are four trajectory-level evaluation units; windows within each trajectory are correlated, and statistical independence across trajectories is not established. No confirmatory significance claim.

Raw same-state/image disagreement limits interpretation of state-conditioned readout oracles. Cache corruption alone cannot explain those61pairs, but not every encoding has been independently regenerated. The tested offsets fail the criterion; lag0 is not thereby validated. The pinned generator and evaluator use different action gains and collision updates. Historical exporter semantics remain unresolved: this is a prospective provenance hypothesis, not a verified dataset bug, a permitted data correction, or evidence of stochastic uncertainty.

## Classical comparison and quantum claim

Earlier dense purified/orthogonal cores lost to persistence and showed no consistent purified-family advantage; those negative results remain in RESULTS.md. The current PatchGRU experiments are classical support stages, not new quantum comparisons. The cached unmodified host is far stronger on the same feature metric (development H1≈.01306,H3≈.01272), but its training scale/possible overlap and resources are not matched. Its performance argues against calling image/action prediction intrinsically impossible. Neither normalized latent weights nor exact realification correctness establishes a useful probabilistic world model or computational advantage.

No competent replacement, quantum-inspired benefit, protected-test generalization, planning gain or SOTA performance has been established. Literature overlap with UWM-JEPA, Quantum-Structured World Models, HQMMs and classical structured/stochastic recurrence remains central; complex/density/unitary notation is not a novelty claim. See [literature matrix](../LITERATURE_MATRIX.md), [research thesis](../RESEARCH_THESIS.md) and [claim ledger](../CLAIM_EVIDENCE.md).

## Publication readiness and next action

A credible main-track contribution still needs: coherent observation/action semantics; a competitive classical pipeline; a falsifiable structured-memory mechanism and matched information/capacity/decoder/tuning controls; protected independent evaluation; recognized benchmark and downstream control results; measured full costs; and a novelty argument beyond existing density-state/JEPA/filtering work. The current 16-trajectory single-geometry development study cannot support general SOTA. Controlled mechanism experiments and published standard-protocol comparisons remain distinct in EXPERIMENT_PLAN.md. Venue selection remains conditional on evidence, not a deadline-driven success claim.

The three decision rounds are exhausted. **No further experiment is submitted.** One next proposed test examines whether initial-frame-calibrated visual motion and stored state motion follow different action conventions, planned0 GPU-hours / 0.05 CPU core-hours with inclusive0 GPU-hours / 0.10 CPU core-hours cap. It uses the existing 16 episodes and no training or new assets, but requires a new stage authorization and exact executable review. [Concrete next proposal](NEXT_PROGRAMME_PROPOSAL.md). Even a positive screen would not automatically justify relabeling or training; exporter/configuration provenance and a coherent causal interface remain necessary.

## Remaining budget and review

Global spent **.300555556 H100 GPU-hours / .994166667 CPU core-hours**; remaining **3.699444444 GPU-hours / 11.005833333 CPU core-hours**, reserved 0, against unchanged 4/12 ceilings. This is unused budget, not new spending authority beyond the completed programme. [Final independent review](../reviews/adaptive_round3_final_result_accept_20261020T083536Z.md) accepts validated evidence and closure, not scientific success. Last review08:35:36 UTC. Monitoring ended after all jobs completed; no automatic wake/background service. Resume only through the exact handoff in STATUS.md.

Reviewer clarification: [closure addendum](../reviews/programme_closure_clarification_20261020T083925Z.md) confirms that the complete anchored readout uses initial features/state as well as future-state queries. It is not a purely future-state-only predictor. Results and acceptance are unchanged.
