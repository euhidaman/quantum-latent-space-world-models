# Independent scheduler diagnostic result and proposed remedy review

UTC: 2026-10-20T03:35:39.606444+00:00

Verdict: **ACCEPT diagnostic evidence/accounting; ACCEPT preparation of a corrected profile package using the installed client corresponding to the node's configured plugin installation.** Execution remains gated on review of that exact package; no new submission is accepted here. A second diagnostic allocation is not required merely to prepare this remedy.

Job24633954; diagnostic package `runs/core_gpu_diagnostic_20261020T032747Z_494742ea`. All8immutable file hashes and actual phase/log/verification/accounting evidence were independently checked. Companion JSON binds those files and read-only hashes/ownership/resolved paths of the installed client/plugin candidates. No model computation or scheduler query was executed by the reviewer.

## Observed cause and its precise scope

The default client resolved to `/opt/software/slurm/25.11.7p/bin/scontrol`. Its **local --version command** returned1 while attempting to initialize `/opt/software/slurm/25.11.8/lib/slurm/auth_munge.so`; stderr explicitly reports incompatible plugin version25.11.9 and failure to initialize the authentication context. The diagnostic stopped there: no own-job controller query, after-module phase or model execution occurred. This is direct evidence of a client/plugin incompatibility on that allocation, before project module setup. It is **not evidence of a scheduler permission denial**.

The earlier profile's stderr was not captured. This diagnostic provides a concrete mechanism consistent with that failure, not a recovered proof of the exact unlogged earlier error. Avoid presenting that attribution as independently observed.

I inspected the candidate `/opt/software/slurm/25.11.8/bin/scontrol`: it and the corresponding plugin are root-owned installed software, and readelf identifies its RPATH as `/opt/software/slurm/25.11.8/lib/slurm`. The path/version-directory labels alone do not prove compatibility (the plugin itself reports25.11.9). Compatibility must be established by successful startup and the full own-allocation query inside the next job. Selecting an existing standard client from the matching installation while retaining the node's authentication/configuration is a software compatibility correction; it does not waive authorization checks.

## Minimal corrected-package conditions

- Pin the intended installed executable path/provenance and record resolved client/version plus captured stdout/stderr/returncode/timeout. Do not copy, rebuild or modify installed software.
- Keep SLURM_CONF, plugin/auth settings, permissions and networking unchanged. No alternate-config fallback, plugin substitution, authentication disabling or client scan.
- Require successful client initialization and own recorded-job query **before** any model execution. Retain all owner/account, allowed routing, exactCPU/GPU subtype/count, memory,node,walltime,command/workdir and immutable-source gates. Fail closed and preserve evidence if any check fails.
- Use a new unique profile package/output directory; preserve both prior failed attempts. Scientific code/config/data/profile update counts and measurement endpoints remain identical. Only validated diagnostic/allocation handling changes.
- Re-review that exact package, then fresh scheduler eligibility/test-only, dual-budget reservation and single submission. An incompatible or policy-denied client stops work; it does not trigger another automatic attempt.

## Accounting and next step

Terminal receipt records FAILED/1:0,1allocated second,2CPU,1fullH100,16GiB,1node on the approved GPU account/base partition. Correct cost **.0002777778GPUh/.0005555556CPUh** is charged in both ledgers. All reservations are zero. Current core remaining **0.2486111111GPUh/0.5397222222CPUh**; global remaining **3.9463888889GPUh/11.6180555556CPUh**. The unchanged proposed1H100/2CPU/16GiB/five-minute profile (.0833333333GPUh/.1666666667CPUh) fits but awaits its exact-package review.

The sole research dependency remains the previously authorized host-free correctness/profile milestone with orthogonal control. No scientific outcome follows from this infrastructure diagnostic, and no full training campaign is inferred. Next review is the corrected immutable package or new diagnostic evidence; no task job is currently active.
