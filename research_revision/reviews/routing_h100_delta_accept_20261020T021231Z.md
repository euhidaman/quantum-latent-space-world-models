# Independent H100-accounting delta review

UTC: 2026-10-20T02:12:31.123874+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT** exact delta in prepared/routing_review_20261020T021154Z. This supersedes the missing automatic GPU-subtype check limitation in routing_implementation_accept_20261020T021141Z.md; all other approval scope and result gates remain.

Inspected the diff and verified all snapshot/live hashes. validate_gpu_type now requires exactly gres/gpu:h100=1 for the existing one-GPU request, and reconciliation invokes it before changing reservations/accounting. Missing, different, MIG or wrong typed count fails closed; existing aggregate GPU/CPU checks still apply. Independently ran4 standard-library tests with bytecode writes disabled: all passed, including the new H100/CPU positives and missing/A100/MIG/wrong-count negatives. No scheduler call, training or shared software change was performed by reviewer. Actual receipt still needs memory/node/resource inspection and scientific output verification.

No additional job, spending, hypothesis, model/data, or replacement training is introduced. Current single priority remains valid same-input PSC/TT auxiliary plumbing after the active feature prerequisite; ordinary supervised coordinate/action learning and residual capacity remain classical explanations, with numerical/information failures as falsifiers. Preserve active job reservation until terminal accounting.

Next review: feature result/material state change, or by **2026-10-20 02:42:31 UTC** during bounded parent-coordinated monitoring. No automatic reviewer wake or persistent service.

Exact SHA256:
- `approved_routing.py`: `99a321a67ae7445b08e6f515058da40eb3107ec2807950b53bea4e278d8a0833`
- `test_approved_routing.py`: `9441baf1629172a336df59990683d8709aa8a7760a4731185936c64ac606ab97`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `reconcile_pilot.py`: `5c22e7548501828879d5f202aed7cd8fda6a0d648cd0f234cce34acc01641936`
