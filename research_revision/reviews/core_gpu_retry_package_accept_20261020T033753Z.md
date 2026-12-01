# Independent corrected GPU profile package review

UTC: 2026-10-20T03:37:53.042122+00:00

Verdict: **ACCEPT — this exact single costed profile retry**, subject to fresh scheduler preflight and durable dual-budget reservation. The earlier retry block is resolved for this package by the concrete client/plugin diagnosis and retained fail-closed checks. No additional retry loop or training campaign is accepted.

Package `runs/core_gpu_20261020T033643Z_a1976332`; manifest SHA256 `b62467961f0068ee53ab6f3cb1d92b9768257c61322e9d69d16ad958e5b672c4`. All17manifest-listed files independently hash-verified; actual CPU gate/artifact hashes and root ownership/current hashes of the three installed software files also checked. Companion JSON lists the precise evidence and unchanged sources. Scratch output is a unique empty owned directory. No installed client or model was executed by the reviewer.

## Correction reviewed

The GPU allocation validator pins `/opt/software/slurm/25.11.8/bin/scontrol` and verifies the recorded hashes of that executable, its installed libslurmfull and auth_munge plugin. Root-owned ELF evidence shows the intended library path and compiled25.11.9library/plugin correspondence despite the25.11.8directory label. This directly addresses the diagnostic's default25.11.7pclient/plugin mismatch. It changes no shared software, SLURM_CONF, plugin/authentication settings, library environment or permissions. There is no alternate-client scan or fallback.

Before model execution, the validator verifies every manifest source hash, binds the running job ID to this exact ledger run/request/milestone, requires the pinned client's --version and own-job query both to succeed, then validates owner/account, approved actual route, exactCPU count, fullH100subtype/count, node count, memory, walltime and command/workdir. Captured stdout/stderr/returncodes/timeouts and pass/failure status are written to an exclusive allocation receipt in finally. A client or allocation error raises and the shell stops before the profiler. Runtime compatibility and query permission remain genuinely tested; successful startup is not presumed from path names.

The builder's only functional addition is copying the pinned installed-client evidence into the GPU snapshot. The submission wrapper is the already-reviewed diagnostic-capable version; ordinary GPU requests remain fixed1H100/2CPU/16GiB/five minutes. Its dual-budget, unresolved-accounting, lock, duplicate/concurrency, eligibility/test-only and durable single-submission guards are unchanged. Accounting remains fail-closed on unavailable or mismatched actual allocations.

## Scientific scope unchanged

`latent_core.py`, `check_core.py`, `profile_core.py`, config and frozen protocol are byte-identical to the original accepted GPU package. Approved sanitized input bundle and nonzero CPU references are unchanged. There is no host model, feature-cache input, new training target, extra arm, changed threshold or altered result selection. The profile remains13updates per arm (3warmup+10timed), five timed forwards per arm plus correctness forwards, matching initial parameterization/memory and full saved checkpoint checks. All previously recorded interpretation limits apply: instrumented synchronized timing, both-model residency, gauge/initial-gradient geometry confounds and no learned-quality/advantage claim.

## Cost and execution decision

Both unsuccessful attempts are preserved and charged. Current remaining milestone **0.2486111111GPUh/0.5397222222CPUh**; global **3.9463888889GPUh/11.6180555556CPUh**; reservations zero. This request reserves **.0833333333GPUh/.1666666667CPUh**, covered by both budgets. The corrected validation adds only bounded hash/local-version/own-job queries inside the same five-minute limit; no inflated runtime or account change is needed.

Run fresh approved-base eligibility/test-only, reserve both budgets and submit this package once. If another failure occurs, preserve the captured evidence, reconcile all spending and stop for diagnosis/review; do not infer further retries from remaining budget. A permission/policy error is a blocker, not authorization to weaken validation.

The sole next hypothesis remains the authorized host-free recurrent correctness/profile with a memory-matched orthogonal control. Ordinary classical recurrent dynamics remains its explanatory baseline. Next review is prompt failure/state/terminal output and accounting, otherwise within30minutes while queued/running under parent coordination. Full training and expanded experiments remain separately unapproved.
