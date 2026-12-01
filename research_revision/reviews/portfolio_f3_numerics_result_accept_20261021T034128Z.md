# F3 numerical diagnosis: result and disposition

UTC: 2026-10-21T03:41:28.827785+00:00

**Verdict: ACCEPT diagnostic completion and evidence; original F3 numerical acceptance remains BLOCKED.**

Report `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_fourier_numerics_diagnose_20261021T033633Z_a0c50aa4/report.json` SHA256 `7449ff401dd9a7324242f52009082bfaa9b2c9a64bdee724ada516aa7be31cd2`; manifest SHA256 `00695ba8b6db2667704656bb83a43c236588acb6420c24dab5ef02afe062f66f`. Job24718806 COMPLETED0:0,82allocatedCPU seconds/1CPU/4GiB/0GPU, approved account/base partition; accounted and no reservation remains. Runner46.378s,702248KiB peakRSS,32,118,941 bytes before report. All19source hashes and3output hashes verified. The108 persisted comparison rows exactly equal the report, cover18unique fixed initial/final models×6routes, and preserve unchanged thresholds. I inspected compact records/hashes; no numerical replay was executed by the reviewer.

## Findings

- Original NumPy64 exact-basis route reproduces the failed maximum KL discrepancy0.00011879546271553743. Eight of18model states have61total KL entries above1e-5. Its maximum owned-state error is5.29e-6.
- Checkpoint-basis correction and rounding operators to FP32 before promotion do not fix the failure. Matched NumPy/Torch64 implementations agree within3.25e-13 across recorded arrays. This strongly narrows implementation disagreement without proving a unique floating-point cause.
- TorchCPU32 differs from saved GPU32:250KL entries across10models exceed1e-5; maximum1.86736e-4. Maximum owned-state discrepancy8.32e-6. Same-dtype CPU replay is not an exact GPU replay.
- All immediate-KL maxima stay below1e-5 (largest3.43e-6 for CPU32), while recurrent KL fails. This is consistent with accumulation/sensitivity along owned recurrence. The diagnostic does not locate a unique kernel or establish theoretical instability.
- At the worst A_H211 comparison, trajectory133/origin24/query1, replay probabilities are approximately0.006–0.111. Largest KL-difference contributions come from central target mass. **Do not attribute this case solely to extreme tails, floor activation or near-zero outcomes.** The saved component sums account for the reported discrepancy.
- All six diagnostic routes give descriptive C1true/C2false. Mean absolute KL differences are small (per-model maximum about1.08e-7 for original NumPy64 and2.78e-7 for CPU32), but aggregate stability cannot satisfy a failed elementwise gate.

## One next action

Complete the interrupted original audit in one bounded adjudication: retain original exact NumPy route and all frozen thresholds; record numerical failures without aborting the remaining99checkpoint/schema/seed/stream/reference/control/curve/score/decision/bootstrap checks. Persist all results before final disposition. Report separate check-completion, integrity/arithmetic status and numerical-criterion status; final scientific numerical gate must remain failed whenever any original comparison fails. Do not label this a repaired successful audit, widen tolerances or retrain. A120s1CPU/4GiB request is plausible given the82s six-route allocation, pending exact implementation/workload review. This is useful closure evidence before another scientific comparison, not an uncontrolled retry.

After completion, distinguish independently checked saved-array descriptive aggregates from a validated cross-precision recurrence claim. Neither broad family rejection nor quantum benefit follows. No follow-on fitting experiment is selected here.

Global spent0.431111111GPUh/2.066944444CPUh; remaining3.568888889GPUh/9.933055556CPUh, no reservations. Diagnostic stage used82CPU seconds. Next review: exact adjudication package, then terminal closure.
