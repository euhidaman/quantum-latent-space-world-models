# Final Round3 alignment diagnostic protocol — ACCEPT design only

UTC: 2026-10-20T08:08:43.736725+00:00

Protocol SHA256 `011899bda43d4bd1f7eada4a40b6e11ba8a01a3523c03d211e9e83c992ba79b2`; config SHA256 `48c547d6a92ad04276970a1312479dd31faf809e9b5e2330a8bf7eab27acd811`. No executable submission accepted.

The fixed image-state lag convention state[t]↔image[t+lag], common valid-index windows, per-episode equal-state image statistics, and all-four-development10×/unique-minimum conjunction are appropriate conservative diagnostics. Training-only affine centroid calibration avoids inventing65→224 coordinate scaling, but can absorb systematic spatial offsets and remains susceptible to wall masking/quantization. Failure to support a lag cannot prove lag0correct. The conjunction identifies a candidate, not exporter provenance or permission to correct training data.

The action-lag analysis remains descriptive under collisions and unknown export semantics. Preserve all candidate residuals and per-trajectory values. Raw image nonidentity at equal states rules out cache corruption as the sole explanation for those pairs, while raw identity with materially different cached features can expose a separate consistency problem. No encoder rerun is needed to formulate these checks. All16episodes remain reused engineering data.

Implementation prerequisites:

- State 'no world-model training', not 'no model fitting': the diagnostic deliberately fits affine calibration using training episodes. No calibration selection using development errors beyond the explicitly frozen lag-candidate assessment.
- Use raw physical states/actions for2×action displacement comparison. The factor2 comes from the pinned evaluation environment; archive-export semantics remain unverified. Retain train-only affine action calibration separately and avoid causal attribution from its residual.
- Require explicit full-rank/numerically stable calibration designs or mark the affected comparison inconclusive. Do not silently add ridge or alter solver thresholds. Independent normal equations must not be trusted without rank/conditioning checks.
- Synthetic known-lag sequences must have changing/non-affine temporal motion. Constant velocity is insufficient: a lag-dependent affine intercept can exactly absorb the shift. Tied real lag fits remain inconclusive; no tie-breaking favoring a hypothesized offset.
- Check source/member hashes, selected-ID maps, frame/state/action/cache correspondence before arithmetic. Do not inspect other episodes merely because a whole metadata tensor is loaded.
- Estimate output size and enforce8MiB JSON bound before final writing; preserve all declared repeat-pair evidence or fail explicitly rather than truncate. Include hashing/extraction and pairwise-pixel calculations in runtime rationale.

Planned producer1CPU180seconds plus audit1CPU180seconds is .10CPUh, zeroGPU, inside inclusive .20CPUhcap. A single diagnosed retry per task is conditional on affordability and fresh exact review; no automatic retry loop. Preserve protected global closure allowance. This is the final adaptive decision round: close with audited outcome or explicit blocker. Any correction, reencoding or subsequent training requires a separate costed proposal after closure.

One prioritized hypothesis: a consistent modality index mismatch contributes to repeated-position visual discrepancies. The declared tests may falsify that simple explanation, and must preserve competing rendering/cache/hidden-state explanations. Next review: immutable producer/audit implementation and resource package before submission.
