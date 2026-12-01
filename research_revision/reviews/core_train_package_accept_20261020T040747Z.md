# Independent exact core training package review

UTC: 2026-10-20T04:07:47.719949+00:00

Verdict: **ACCEPT — exact authorized first-stage training package**, subject to fresh scheduler eligibility/test-only, concurrency check and durable core_train_v1 plus global budget reservation before one submission. The later single follow-up remains unselected and cannot be submitted on this verdict.

Package `runs/core_train_20261020T040604Z_0ec03226`; manifest SHA256 `016796813d49966774dde457af1ce4f815f3897a0c076a75a78e2ece4cd2b665`. All17manifest-listed files independently checked, along with both passed core prerequisite reports, full existing feature-cache hash, unchanged split-manifest/core-source hashes, root-owned installed-client hashes and current authorization/ledger. Output directory is unique, owned, resolved within approved scratch and empty. No model execution, training/test run or scheduler operation was performed by this reviewer.

## Scope and data boundary

I read the complete protocol/config, training/evaluation/sanitizer, interface checks, packaging/submission/allocation code and the recorded new two-stage authorization. The isolated package uses the already accepted latent core unchanged. The active constraints now recognize the specific .10GPUh/.20CPUh training scope and exactly one result-justified later follow-up. Historical profile-only records remain historical.

The sanitizer hashes the approved existing cache, verifies its embedded split-manifest hash, asserts exact ordered episode/start/split metadata against the pinned12/4manifest, enforces disjoint splits and48/36/12window counts and expected tensor shapes, and checks finiteness. It copies only initial features/proprio/actions to inference. Future feature/raw-proprio labels are separate normalized targets; poisoned target/host fields leave whitelist inputs unchanged. Cached host predictions are read solely for contextual factual-feature MSE over the same48rows/H3/patch-feature units, then discarded. No host checkpoint or encoder/predictor forward is imported. Host context cannot influence training inputs or optimizer loss in the inspected call path.

The existing cache has already passed alignment/hash/deduplication audits. This package reuses those assets/splits without pretending that the four previously inspected validation trajectories are an untouched holdout. Full sanitization, CPU interface checks and all training/evaluation occur inside the one allocated GPU job, accounting associated CPU time.

## Pairing, optimization and evaluation

Each seed17/29/43 receives a saved500x4stream generated from train-only permutations using10000+seed. The same in-memory stream is used for both arms; per-pair initial parameter digests must match. Arm order alternates across seeds. The graph has no dropout or mutable normalization state, so its saved matched initialization plus the accepted common-core identity tests support matched initial memory. Initial predictions for all48rows are retained for postrun paired verification.

Exactly500Adam updates per arm are required; all optimizer step counters must be500 and six completed runs must exist before report success. The initial/final gradient diagnostics perform backward only on the first training batch, clear gradients and take no optimizer step. Full preclip gradient tensors are saved to avoid equating numerical exactzeros with mathematical null directions. Train steps reject nonfinite loss/gradients and clip at1. No validation target enters optimization or gradient diagnostics; no intermediate validation checkpoint selection occurs.

Initial/final recorded-action predictions cover all48rows; final physical-zero, full15x2time-reversal and static predictions cover only the12validation rows with corresponding metadata. Physical-zero applies the pinned affine action transform to rawzero, reversal changes only elementary time order, and static output repeats the initial decoded state. These definitions match the prospectively reviewed controls. Factual targets remain fixed: action interventions are sensitivity diagnostics, not measured counterfactual outcomes. Static is an ablation of the trained model, not a separately optimized baseline.

Feature errors average patches/features; proprio errors average two normalized coordinates. Per-window/horizon values and per-trajectory equal-window summaries are saved. Three equal horizons and three windows make the stated within-trajectory averaging equivalent in either order. Cross-arm/seed paired effects must be derived from these saved values without score-dependent selection. Strict checkpoint reload, repeated outputs and last-action causal-prefix equality are enforced after each final model; action delta is measured without a posthoc minimum improvement gate.

Interface checks before training exercise whitelist separation, elementary-time reversal/endpoints, inverse-normalized physicalzero, static/identity output equivalence across both cores and metric scale4/9on a constructed fixture. They have not yet executed in this new package. Failure stops the shell before training and retains its log. These support the unchanged previously validated core rather than claiming a full new mathematical proof.

## Artifacts, boundaries and cost

Twelve initial/final checkpoints preserve model, optimizer, RNG, full gradient diagnostics and predictions; six metrics files plus sanitized data/audit/batch streams/runtime dependencies/report are declared outputs. Network connections and unapproved tensor files are blocked; permitted tensor reads are the pinned source cache and this run's own files. Large output remains scratch (planned below1.5GiB); the reported quota leaves ample headroom. Source/target files and completed prior artifacts are preserved. New files use exclusive creation except the dependency-list shell redirect into this unique empty run directory; duplicate submissions are blocked.

The previously successful pinned-client allocation guard is retained with the exact240second time and new milestone binding. It requires client startup/own-job query, complete captured errors, all exact resource/owner/account/routing checks and manifest hashes before tests/models. No shared software, authentication, environment startup or network setting is changed.

Exact request **1fullH100,2CPU,16GiB,4minutes** reserves **.0666666667GPUh/.1333333333CPUh**, within the new .10/.20campaign and current global remaining3.9355555556GPUh/11.5963888889CPUh. Existing15jobs are fully accounted, zero reservations. The budget helper handles both existing core-profile and new core-train scopes, charging only explicitly tagged new jobs while preserving global spending. Submission remains locked, fail-closed on unresolved accounting, single-shot and duplicate/concurrency protected, with fresh approved-base estimate receipt and no-requeue. Both automatic matching routes remain previously approved.

The four-minute request is a reasonable bounded estimate from the measured profile, not a completion guarantee. It includes full-cache preparation, all diagnostics/evaluation and roughly1GiBartifact writes. A timeout is an incomplete six-arm comparison, not permission to shorten500updates or hide failed arms. Two full four-minute attempts would exceed this campaign cap. Any failure must be reconciled and diagnosed before a separately reviewed costed retry.

## Hypothesis, limitations and next review

The sole current hypothesis is useful action-conditioned prediction beyond the same trained static readout under the matched-memory orthogonal control. Ordinary recurrence, decoder learning, spatial bias, action correlations and unequal reachable-family/gradient geometry remain explanations. Absent static benefit or inconsistent action-intervention deterioration weakens that hypothesis. Three seeds/four reused validation trajectories support descriptive engineering evidence only, not broad significance, calibration, generalization or quantum advantage.

Next review: prompt failure/state/complete result and reconciled accounting, otherwise within30minutes of this verdict while queued/running under parent coordination. Only after all first-stage results are independently reviewed may the user-authorized single follow-up be chosen, costed, frozen and submitted under its own exact-package ACCEPT. No follow-up is inferred from this submission review.
