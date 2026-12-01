# Independent review correction — initial predictions

UTC: 2026-10-19T16:59:27.931463+00:00. Reviewer: /root/pilot_reviewer.
**Verdict: ACCEPT / CLEAR the initial-prediction-retention issue only** for train_auxiliary.py SHA256 `106499487cca447f9c51c38e2a942d9d83c1aabfcc9fffbe1625270a0d741d19`. This is not acceptance of a training submission.

My training_prospective_review_20261019T165404Z.md incorrectly attached an earlier missing-prediction finding to the already-corrected runner hash. The file was being edited between inspection and later hash capture. Direct reread and hashing of the same byte buffer now confirms line70 retains initial_p/initial_res and line121 saves initial_probabilities/initial_residuals in every checkpoint. The earlier finding does not apply to the hash printed in that review and is explicitly withdrawn. The immutable earlier review is preserved; this addendum corrects its scope. Future exact run snapshot reviews avoid mutable-code read/hash races.

All other interpretation limits remain: auxiliary rather than core replacement, within-layout engineering only, scoring timings rather than full planner latency, no exact training-resume claim. No new hypothesis or cost is introduced; the single prioritized matched-input auxiliary plumbing hypothesis, classical supervised/bridge explanations and leakage/invariant falsifiers remain unchanged. No extra approval is required for this bookkeeping correction.

Next review remains the exact immutable training package after the feature-cache result and accounting, or an earlier substantive feature-job state change; no background monitoring is claimed.
