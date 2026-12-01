# Prospective head audit and disabled adaptive-round guard review

UTC: 2026-10-20T06:53:13.746387+00:00
Verdict: **REVISE audit replay assumptions; round guard remains prospective and disabled.** Existing fit acceptance/job24645699 is unchanged. No audit/round sidecar issued.

The audit now verifies source manifest/files, report gate, original allocation/accounted job, exact two seeds/artifact names and pinned assets; checks coefficient-to-FP32-head/oracle bindings; recomputes feature/proprio/persistence aggregates and fractional improvement; preserves a failure report. Builder pins source allocation hash. These close the substantive prior missing-evidence issues.

Required before exact audit submission: distinguish same-execution bit equality from replay on another CPU allocation. Cluster CPU types/BLAS dispatch can differ even with deterministic algorithms and one thread. Fresh cross-allocation prediction and captured-hidden comparison should use a frozen justified numerical tolerance and record max errors, rather than unconditionally asserting equality. Keep same-execution original-versus-refit proprio equality and parameter equality exact. Recompute reported metrics/normal/projection diagnostics from the saved tensors at strict arithmetic tolerance; independently replay only to verify the saved computation within the declared replay tolerance. Do not recompute saved metrics from a tolerance-different replay and then demand1e-12 agreement. If retaining bit-exact cross-node expectation, its actual supported homogeneous-environment assumption must be established, not presumed. The fit's CPU/GPU comparison already correctly has a separate tolerance.

The pure round_contract helper has useful≤3 consecutive-round ordering, audited-head/prior-round conditions, frozen-protocol/prerequisite/task comparisons and duplicate checks. It cannot yet be accepted as enabled authorization enforcement. Integration must record task and round identity in every ledger job (current head coordinator stores neither); bind audited statuses to exact verified result and independent acceptance artifacts; validate unique milestone IDs, nonempty unique permitted-task lists and prerequisite records; and apply guard under the same submission lock before reservation. Test missing/duplicate/out-of-order/fourth rounds, absent accepted head/prior evidence, wrong protocol/task, failed/uncertain earlier attempts and duplicate task admission. Retries must be explicit costed registered tasks, not bypasses of duplicate checks. Resource admission remains separate and must retain existing atomic limits.

No scientific branch is selected before the head fit and audit are reviewed. Conditional head suboptimality is the sole current hypothesis; UWM/QSWM novelty limits and failed classical competence gates remain. Next review: corrected exact audit package after accounted fit completion; later round guard only if enabled for a frozen justified round. No reviewer jobs, compute, downloads, code/results/ledger modifications or agents were used.

## SHA-256

- `adaptive_head_v1/audit.py`: `d11b8bb2c80101d92403a27b0023e60d697be4bce7210c291f54c5f81b655891`
- `adaptive_head_v1/build.py`: `810b5cb3885b04af022014636da9b97ad0fff9bd2315e59a18e6d852a31fb0f5`
- `adaptive_feasibility_v1/round_contract.py`: `e0488089f0aab1865b17dd8d4e150c7298bcc71f49dc5de63fc5fa39a35da7d3`
