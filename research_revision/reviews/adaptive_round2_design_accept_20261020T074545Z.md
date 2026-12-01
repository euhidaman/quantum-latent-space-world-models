# Round2 anchored difference-kernel design — ACCEPT design only

UTC: 2026-10-20T07:45:45.828315+00:00

Protocol SHA256 `db4a0773ae42453489eff50f6be1dc4185110e8fefc9d087dbd6bcac3fbf480e`; config SHA256 `865b6dda3f6b6eb715a1dd7172329266f1a0bed2d2c819c63c5a5da0b57f59c9`. No executable submission accepted. This design follows accepted Round1 negative evidence and does not repair its historical scientific/numerical failures.

## Mathematical and scientific assessment

For difference evaluation functionals L_i g=g(t_i)-g(s_i), the finite Gram is Kdelta=B Kframes Bᵀ and is positive semidefinite. The proposed alpha=(Kdelta+.001I)^−1D gives the regularized representer solution coordinatewise, and query differences use the same functionals. This directly fits the anchored future residual loss, removing the absolute-fitting/anchoring mismatch identified in the earlier candidate. Tiny9labels/10endpointframes and full108labels/120endpointframes are consistent with the existing3nonoverlapping future-target blocks per training trajectory. Lambda convention and no hyperparameter selection are explicit.

The same fitted renderer for all seeds and recorded/blind forecasts is a useful controlled readout intervention. Exact initial-state persistence, frozen proprioception, separately labeled true-state queries, action-intervention forecasts, and coverage diagnostics support conditional interpretation. Oracle performance is not a bound or realizable arm. Improved causal features would support this particular classical readout repair; failure leaves renderer approximation, coverage, insufficient state and forecast error as alternatives. It cannot establish a unique primary cause, generalization, planning, quantum advantage or novelty. Two phase-specific fits are one fixed algorithm at the corresponding original training subsets, not permission to select the better fit for an evaluation phase.

The positive ridge defines a unique RKHS minimizer; wording about constants should be understood as difference observations being insensitive to a common offset, not asserting that a nonzero constant shift necessarily belongs to the Gaussian RKHS or remains an optimization gauge after regularization.

## Implementation prerequisites

- Deduplicate frame identities only after checking exact equality of BOTH normalized state and feature tensors at repeated references; retain equal physical states from different frames and report feature disagreement.
- Explicitly fail if positive-neighbor distances cannot be defined, or bandwidth is zero/nonfinite. Freeze the stated median convention; no fallback chosen after seeing scores.
- Keep source states/predictions and future oracle tensors in distinct paths. Anchor q=s0 must yield exact zero by grouped differences; verify synthetic and actual cases. Record finite/PSD/conditioning/residual checks and compare independent query expressions.
- Primary FP64 prediction and all added coefficient/readout costs must remain disclosed. FP32 drift is diagnostic only. Preserve saved predictions needed for independent arithmetic verification; list all expected tensor paths/byte estimates, not just85MiB coefficient storage.
- The independent audit should rebuild the training frame/pair map and kernel from pinned data, verify the solve/residual and coefficients, replay every causal/oracle/initial/action-variant output using its separate expression, and recompute exact per-window/trajectory metrics and frozen gates. Source hashes and frozen proprio remain identical. Do not rely solely on the producer's fitted-coefficient assertion.

## Cost and next gate

Planned fit2CPU×180seconds=.10CPUh and audit1CPU×180seconds=.05CPUh, zeroGPU, are within the proposed .30CPUh inclusive round cap and remaining global budget. Small108×108 solve with wide108×98,304 right-hand side is plausible on2CPUs, but total replay/outputIO must be included in the final runtime rationale. Count failed attempts; no automatic retries. Fresh eligibility/test-only preflight, shared coordinator reservations and original protected closure allowance remain mandatory.

One prioritized hypothesis is this fixed anchored readout intervention with frozen causal forecasts. No second kernel, new training data, architecture change, duration extension or simultaneous experiment is recommended. Next review: exact implementation/package and independently implemented audit before submission. At most one further decision round remains after Round2.
