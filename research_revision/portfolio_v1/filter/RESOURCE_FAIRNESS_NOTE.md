# Predictive capacity and resource matching after F5

Status: derivations and prospective design guidance; independent mathematical review accepted; see [correction acceptance](../../reviews/portfolio_resource_note_correction_accept_20261020T110205Z.md) and [algebra review](../../reviews/portfolio_realification_and_f4_cadence_20261020T110148Z.md). No new numerical experiment, model or data.

## Exact realification preserves the experiment

For a complex matrix A=X+iY, define R(A)=[[X,-Y],[Y,X]]. This map preserves multiplication and adjoints (transpose on the real side). Given density rho on C^d, use real symmetric density sigma=R(rho)/2 on R^(2d). It is PSD and trace one. For every complete instrument K_yk, use L_yk=R(K_yk). Completeness holds because sum L^T L=R(I)=I_(2d). Outcome probability is tr(sum L sigma L^T)=Re tr(sum K rho K†), equal to the original real probability. Conditional and marginalized updates commute with this mapping. Thus all finite sequence predictions coincide, not merely one-step outputs.

Every eigenvalue lambda_i of rho appears twice as lambda_i/2 in sigma, so S(sigma)=S(rho)+ln2, including rank-deficient states with0log0=0. For a history ensemble this extra ln2 cancels between average-state entropy and average conditional entropy: Holevo chi is identical. Generic real symmetric dimension2d has a larger family than this constrained image. Therefore its maximal ln(2d) bound does not describe the effective information of an exactly realified complex model. Do not interpret its doubled matrix dimension as extra predictive memory or a superiority comparison. This is established linear algebra applied here, not quantum computational advantage.

## Several resource measures answer different questions

| Family | Intrinsic normalized state coordinates | Dense real storage | Exact capacity fact for the ring process |
|---|---:|---:|---|
| Complex density d3 | 8 | 18 | F5 excludes exact realization |
| Real symmetric PSD d3 | 5 | 9 | Hankel rank8 exceeds symmetric linear dimension6 |
| Real symmetric PSD d4 | 9 | 16 | Neither rank nor F5 excludes it; no construction proves sufficiency |
| Complex density d4 | 15 | 32 | Neither rank nor F5 excludes it; no construction proves sufficiency |
| Classical simplex n8 | 7 | 8 | Explicit exact quotient in the nonnegative family allowing zeros |
| Classical simplex n9 | 8 | 9 | Nonnegative family can embed the quotient; finite softmax logits cannot reach its zero transitions |
| Realification of complex d3 | 8 constrained | 36 if stored naively | Same excluded exact family as complex d3 |

The classical n8/n9 nonnegative family permits the sparse exact representation, but the implemented joint softmax has strictly positive entries at finite logits. Its summed neutral transition is then primitive and mixing, whereas the true process preserves alternating parity. The sparse quotient is a boundary limit of that parameterization, not an attained finite-logit exact model. This does not preclude finite-horizon competence, nor imply that random initialization and the chosen optimization reach it. Dense count includes redundant storage; packed formats can change storage without changing expressivity. Operator parameters, optimizer states, history access, initialization contraction, decoder, temporary tensors and latency must be counted separately. A GRU with arbitrary nonlinear transitions/readout is not a linear instrument and has no analogous ln(hidden-width) information limit.

## Consequences for the next learned comparison

F4 first isolates additional optimization duration in the current classical controls. It is not a new matched quantum comparison. After its audit, choose a new mechanism comparison only if classical competence is established or a concrete remaining confound can be resolved. A new d4 filter would be a capacity change, not a clean phase intervention. Complex4 versus real4 differs in15versus9 state degrees of freedom and parameter count; complex4 versus real5 nearly matches those degrees but changes Hilbert dimension and channel family. These differences cannot be erased by equal parameter counts. A defensible comparison reports a measured accuracy/cost tradeoff and includes a sufficiently capable classical positive filter and recurrent control.

Any initialization matching must be defined using training-independent probes before outcomes are inspected. Matching one memory-response scalar does not equate all dynamical spectra or information retention. Spectral/sufficient-statistic initialization for classical models is a relevant alternative, not an unfair enhancement simply because the quantum implementation uses random initialization.

No new run is authorized by this note itself. Existing portfolio scope and remaining global budget govern a separately frozen reviewed package. No change is made to F2/F4 metrics, F5 bounds, or historical negative results.

## What this task can and cannot test

Even a hypothetical exact complex4 realization would use16 real Hermitian coordinates (32 naively stored real entries), compared with8 probabilities for the known classical quotient. Thus this small ring process cannot establish an exact dense-state storage advantage over that classical model. It can diagnose learning, initialization, missing-observation marginalization and cost, with their limitations made explicit. A claimed tensor-memory efficiency advantage needs a different, justified correlation structure and strong compact classical alternatives; it cannot be inferred by renaming matrix coordinates as quantum memory.

## Missing-observation interface

Complete density and classical instruments both exactly marginalize an unobserved outcome. A generic GRU missing-token update need not equal the mixture of hypothetical conditioned forecasts. This distinction is ordinary model structure, not quantum benefit. Availability schedules can be a separate model input, so discrepancies on alternate masks would not alone prove a bug or explain measured error. See MARGINAL_CONSISTENCY_NOTE.md. The proposed numerical screen was retired before implementation because neither possible result changes the present requirement for a competent classical positive filter. No compute spent.
