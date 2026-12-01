# Proposed next programme: establish a coherent observation/action/state interface

Authorized prospectively by portfolio_v1/AUTHORIZATION.md. Frozen gain screen v1; no training or asset downloads. Historical proposal retained unchanged.

## One question and rationale

Do raw recorded states and raw visual motion follow different action gains, rather than a one-frame offset? The source generator uses location+action and its collision logic can reject a whole move; the evaluation environment uses location+2*action and a different intersection update. Round3 found raw same-state/image disagreement, with no offset satisfying its fixed criterion. These are separate facts; exporter provenance remains missing. A gain hypothesis is prospective and cannot retroactively change Round3.

## Smallest bounded test

Use only the same16 approved episodes and fixed train/development assignment. No encoder or learned predictor runs. Reuse audited observations, then read raw images only if needed to verify centroids/source hashes. Require calibration rank3 and condition≤1e8; otherwise report inconclusive without regularization. Fit one affine coordinate map from the twelve TRAIN INITIAL frame0 centroids to their recorded initial states. Freeze that map for every later frame and all four development episodes. This avoids fitting away trajectory divergence using all time points as the previous offset diagnostic did. Report initial calibration rank/condition and leave-one-training-trajectory-out residuals; do not tune the map on development.

On all four development episodes report state displacements, calibrated visual displacements and actions, at every shared transition t=0..48 (state[t+1] exists); do not include image-only49→50 in the shared primary comparison. Gain error is the mean of squared errors over the two coordinates. Compare fixed gains1 and2, same time index0, for each modality. Report per-trajectory residual MSE and its horizon profile, with all transitions retained. Separately report the FIRST transition of each episode to reduce accumulation, without assuming it is collision-free. Do not select favourable transitions after viewing errors. Wall occlusion, collision handling and centroid bias remain explicit confounds; use plots to locate them, not to change primary inclusion.

Prospective necessary conditions for a gain explanation: initial development mapping RMSE≤0.1state units on each of four trajectories, and a different fixed gain wins for the two modalities on first-transition residuals in every development trajectory, with≥10x squared-error separation: winning error must be strictly smaller and≤losing error/10; equal errors, including bothzero, are a tie and inconclusive. If either condition fails, the gain claim is inconclusive; do not loosen thresholds. Even if both pass, full-trajectory mismatch plus collision differences require exact exporter/configuration provenance before relabeling data or claiming a complete explanation. This is a strong descriptive engineering screen, not a statistical discovery claim from n=4.

Leave-one-training-trajectory-out errors are descriptive and cannot select a different map or threshold. The independent audit must reconstruct the initial affine map and displacements with an independent solve/reduction, bind raw/member/observation/source/config hashes, and retain all16episodes.

Source-only work may look for the pinned official export entry point and its rendering/configuration parameters under the existing official-source authorization. No guessed65/224 resize convention is required by the empirical initial-coordinate map. If exact exporter source/configuration cannot be located, report the missing provenance; do not silently substitute the current evaluator as historical truth.

## Resources and gates

CPU producer1core/8GiB/120s (.033333CPUh); dependent independent audit1core/8GiB/60s (.016667CPUh). Planned0GPU/.05CPUh; inclusive cap0GPU/.10CPUh permits at most one diagnosed bounded retry. Deduct from remaining global4GPU/12CPU ceilings, not a new allowance. Current measured extractor22s and audit of the same volume motivate these upper requests. Fresh eligibility/test-only, atomic reservation, immutable snapshots and exact independent review remain mandatory.

Freeze executable/data hashes and thresholds before execution. Preserve all raw/predicted tables, paired plots, source/config provenance and failures. Close this experiment after audit and independent result review; any next experiment requires its own frozen package and cap under current portfolio authority. Existing original/host/purified/classical checkpoints and historical results remain untouched.

## Connection to the research objective

Wall-specific state-conditioned mechanisms require resolving these semantics. Independently specified causal simulator tasks do not depend on this result. This test addresses that dependency; it cannot demonstrate quantum benefit, prediction generalization or SOTA. After a coherent interface is established, the next training proposal should first test a competent classical visual pipeline and isolate potentially misleading proprioceptive supervision with a single-factor control. Only then can a matched structured-memory comparison be justified. Main-track claims still require new mechanism evidence, recognized benchmark/control evaluation, protected tests and a separately costed campaign (EXPERIMENT_PLAN.md).

## Executable audit binding
Reuse audited observations SHA256 bad68b92ff4e0a001c70e6ff379851269fbd7b14021d46a299f7ee45f7b7b97a. Producer uses FP64 SVD least-squares; audit independently solves normal equations and reduces coordinate errors by dot products. Comparison atol1e-8,rtol1e-9 for numerical audit only, not scientific threshold. Both retain all16 episode tables. No raw pixels reloaded; upstream centroid/raw validation remains bound by the R3 accepted report.
