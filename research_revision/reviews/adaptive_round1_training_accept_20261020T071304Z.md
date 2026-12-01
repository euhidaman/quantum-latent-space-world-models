# Round1 paired training packages and parallel guard — ACCEPT

UTC: 2026-10-20T07:13:04.079236+00:00

ACCEPT exactly the two immutable training submissions below, conditional on the coordinator's fresh eligibility/test-only preflight and atomic reservations. No dependent audit submission, scientific success, later round, or quantum comparison is accepted here.

- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_recorded_20261020T071141Z_16de3135`
  Manifest SHA256 `a8f1f667d457dc4ea39c5efceb3a5de6ac02d171f7bede14944f50725ebdd286`.
- `/home/euhid/qiwm_nibi/research_revision/runs/adaptive_r1_blind_20261020T071142Z_2f7ae164`
  Manifest SHA256 `346652bad6a05ee2db91c73c3855a7d351b209e28945b94d4a8c21a22af2df51`.

## Verified package and control scope

All16 file hashes in each manifest match; both packages have identical code except their path-specific job scripts. Scratch destinations are currently empty and resolved within authorized roots. The original PatchGRU models.py is byte-identical to the completed diagnostic. Gate report hashes/status, the original report reference, and the registered protocol/head acceptance match. Manifest assets select original pre-LS checkpoints, never fitted LS heads. This is a source and interface review, not an inference rerun.

The same causal model/inputs, optimizer hyperparameters, loss, clipping and batch size are retained. Seeds17/29 restore model+Adam+RNG and regenerate the original500-step development stream prefix. Continuation ends at fixed4000 tiny/3000 development updates. Seed43 starts fresh with paired initialization and streams; its1000/500 checkpoints now deep-copy predictions, model, Adam, RNG and digest. There is no score-dependent selection. Six fits/18000 new updates per arm;36000 total. The standalone two-update Adam resume fixture records bit-exact restoration but does not replace checks on actual source states.

Each job requests180seconds, one H100, two CPUs,16GiB. Together they reserve .10GPUh/.20CPUh; the proposed later180-second CPU audit adds .05CPUh. Round cap .15GPUh/.40CPUh includes failures/retries and remains inside the unchanged global budget. Two concurrently running packages use2GPUs/4CPUs/32GiB and two jobs, within the approved concurrency ceilings. No active/reserved job was present in the inspected ledger. Scheduler eligibility, estimates, quota evidence and reservations must be current at actual submission.

## Parallel admission and provenance

Reviewed coordinator SHA256 `dbeeb00ef07e7b6d7f85b4ca501baec824b6492c4eeca12e2b63d0fc6c020533`; round contract `f9df353c045ce61e121db82836f0379cb598ae1f9df40d64e7535e859e9f7bad`. The coordinator verifies exact package acceptance/source hashes, executing helper hashes, head/prior acceptance receipts and report hashes, and round/task/protocol registration. Under the shared flock it checks aggregate reserved concurrency/resources and global/nested caps, protects closure allowance, checks own-user queue, records fresh preflight, durably reserves before one sbatch call, and retains ambiguous submissions. Task/round are stored to reject duplicates. Current eight-process test receipt matches these coordinator/contract hashes. Actual scheduler behavior remains a runtime gate.

Allocation verification uses the already inspected installed matching Slurm client, pinned binaries/libraries, no configuration changes or fallback, own-job ledger/command/workdir/resource checks. Offline paths and tensor-open guard bound inputs/outputs; exclusive output creation protects prior work.

## Audit corrections and interpretation

The earlier required audit changes are substantively present: initial source-model replay, exact variant/artifact keys, final-model restoration before variant replay, per-window/trajectory/mean reductions, reconstructed paired streams, finite final optimizer/model state, positive persistence denominators, target allocation hash and post-analysis source hashes. The dependent audit still needs its own immutable output-bound manifest and review after both jobs finish/account. At that review, verify exact saved row/trajectory metadata and fresh seed43 source=cold initialization explicitly; the current scientific producer computes them correctly, but independent audit should not merely trust labels.

Frozen gates remain all-three-seed tiny competence, development competence atH1/H3, and recorded-vs-blind improvement at both endpoints/H1/H3. Failed old gates remain failed. Positive duration effects would support this particular optimization explanation; failed continuation would not prove a model-capacity floor. Reused development and one training episode are not protected generalization evidence. No quantum benefit is presumed.

One prioritized hypothesis: the fixed additional optimization duration repairs classical competence without architecture changes. No additional experiment is recommended before this round and its dependent audit are complete.

Next review: prompt state/result/failure change, otherwise within30minutes after this review while jobs are active; parent coordinates cadence.
