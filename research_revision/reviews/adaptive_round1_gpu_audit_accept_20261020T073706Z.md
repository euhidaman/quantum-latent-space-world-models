# Corrected GPU diagnostic audit package — ACCEPT

UTC: 2026-10-20T07:37:06.024417+00:00

Exact run `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_audit_gpu_20261020T073621Z_d1269979`; manifest SHA256 `ebcc520a32fd903bc2e91df7774cc1ba5bc255b6ac1062bd8e0bbec66bbd13f5`. All18 source hashes matched. Audit.py SHA256 `9d5d321f4e109756fcffcf82d7146a227f20b4e5b6d8eb831721a2efdc51463a`. Unique output directory resolves inside authorized scratch and is empty. Approved manifest task audit_gpu is registered, no active reservations exist, producer gate reports retain their exact accepted hashes.

The earlier recoverability issue is resolved: an exclusive replay_diagnostics.jsonl begins with backend/runtime settings; each completed CPU/GPU comparison is appended, flushed and fsynced before the GPU equality assertion. Failure reports recover accumulated records. The failed comparison includes both equality flags and GPU maximum absolute differences. A hard kill may prevent the final report, but the completed diagnostic lines remain independently inspectable.

Original CPU1e-5 elementwise tolerance and mismatch reporting are unchanged and separate from strict GPU bit equality and1e-10 saved metric integrity. All final/source/early/variant comparisons are scheduled, original failed CPU audit is preserved, and no optimizer/training code is invoked. Conditional successful completion must not be described as all original reproducibility criteria passing; even if this node's CPU comparisons happen to match, the earlier CPU audit failure remains evidence.

One120-second H100/2CPU/8GiB audit reserves .033333333333GPUh/.066666666667CPUh. Against remaining Round1 .035277777778GPUh/.156388888889CPUh this fits, leaving7GPU seconds worst case. This is one diagnostic completion attempt, not permission for automatic retry or new fitting. Fresh approved eligibility/test-only preflight, atomic reservation and one submission remain mandatory. The120-second bounded request is plausible for12saved-model sets and small replay batches after measured import/setup, with timing uncertainty retained.

Scope: saved output consistency on the producer's backend plus a complete record of cross-backend differences. No model-capacity, quantum advantage, or new scientific branch is accepted. Next review: immediate result/failure, otherwise within30minutes while active.
