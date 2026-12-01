# J squared-TT mapping and F4 execution review

UTC: 2026-10-20T11:28:45.415384+00:00
Verdict: **ACCEPT algebra and retirement of the current generic Born-versus-NMF proposal.** This retires a formulation, not J generally; no new experiment is accepted.

Inspected SQUARED_TT_MAPPING.md SHA256 `ce50f919f52ebdf64c88b99f6ebfbeee9f15a68f42f36f65adb87bfb91bcf0b5`. No numerical experiment performed.

## Mathematical mapping

The two-site real amplitude B_ij=sum_a U_ia V_ja is exactly a TT amplitude of bond r; P=B²/Z is a squared-TT probability. Row/column square-root likelihood scaling gives the same normalized Bayesian posterior. Labels alone change neither representation nor update cost.

For X(x,z) expressed as local-purification cores, summing |X|² over auxiliary indices yields a marginal squared-amplitude TT. Pairing virtual indices gives double-layer B_i[x]=sum_z A_i[x,z]⊗conj(A_i[x,z]), with bond at mostchi². Individual B entries need not be nonnegative. The listed fixed-rank storage/contraction counts are correct: O(nqkchi²) amplitude scalars, O(nkchi³) fixed-configuration contraction, O(nqkchi³) total normalization, and O(nqchi⁴) explicit double-layer storage. Rank growth, transition access and compression can dominate these costs and are not bounded merely by these formulas.

Y_a(x',x,z)=sqrt(T_a(x'|x))X(x,z) exactly yields classical predicted diagonal probabilities after summing x,z. Its norm is preserved by column stochasticity. The proposed coherent-column Kraus family K_x=|sqrt(T(:,x))><x| is complete because each column vector has unit norm. It discards input offdiagonals but produces output sum_x rho_xx|sqrt(T(:,x))><sqrt(T(:,x))|, generally with nonzero offdiagonals. Conversely K_(x',x) gives a diagonal output. Therefore both channels agree on probability diagonals but are distinct density maps. Repeating diagonal-insensitive transitions preserves the classical predictive law; inserting arbitrary coherent dynamics changes the model. The note makes this distinction accurately.

## Scope of the equivalence and research decision

The mapping establishes probability-family and contraction identities, not equality of every optimization algorithm. Zhao/Cui's positive-square-root approximation objective and a possible signed/complex amplitude objective can choose different solutions and have different solver costs. A future sign/phase-specific algorithm would still need a concrete discriminator and prior-art/control analysis; none is specified by the current proposal. The note should not be read as proof that all locally purified algorithms are identical to every squared-TT implementation.

For the formulation actually present, no distinct dynamic-update/resource mechanism survives the translation. Retiring that generic two-object Born-versus-NMF numerical proposal is justified. Reopening J requires one explicit update/compression or learned-observation mechanism with a demonstrable difference after translation, evaluated at common probability/event error and counted resource costs. Lack of reproduction is not evidence of poor prior-method performance. No additional static fitting campaign recommended.

## Independent periodic F4 check

Read-only supported-environment scontrol query of job24655284 around11:28UTC confirms PENDING/Reason=Priority, zero runtime, no allocation, Requeue0/Restarts0. Account rrg-lajoiepy_gpu, approved base plus automaticbackfill route, request1fullH100/2CPU/8GiB/5minutes, command/workdir unchanged. Estimated12:50local=16:50UTC is uncertain, not an execution guarantee. No slurm.out exists and scratch output directory is empty. This supplies no new runtime/scientific evidence.

Manifest still `cfa537a7e27821cc1ca882ea226abc8c0dd8ecb702477678c22ec68e8992cb74`; all19 source hashes independently verified unchanged. Ledger's only nonaccounted job is24655284. After the accepted historical import, spent0.346111111GPUh/1.488333333CPUh, reservation0.083333333GPUh/0.166666667CPUh, unreserved3.570555556GPUh/10.345CPUh. Preserve the reservation; no duplicate, cancel/resubmit or active-code change.

One prioritized execution remains F4 completion and independent audit. Next reviewer deadline **2026-10-20 11:58:45 UTC**, or prompt state/failure/result/material change. Parent retains5–10minute monitoring cadence. This reviewer launched no job, numerical experiment or agent and modified only this review.
