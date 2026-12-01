# Resource-note correction addendum

UTC: 2026-10-20T11:02:05.253000+00:00
Verdict: **ACCEPT** revised RESOURCE_FAIRNESS_NOTE.md at SHA256 `c80391ef1d6c7fd7b0ce35d6bfac1df0ca8cac196c6e6f90f41fc394c93d8f12`.

Direct reread confirms the previous review's finite-softmax correction: exact quotient existence belongs to the nonnegative family allowing zeros; the implemented finite-logit family only approaches the sparse boundary and cannot reproduce persistent neutral-action parity correlations exactly. F4's finite-horizon competence question remains unchanged.

The added dense-state storage paragraph is also correct as scoped: a generic Hermitian complex4 matrix has16 real coordinates (15 after trace normalization;32 naive real storage entries), versus8 stored classical probabilities (7 normalized coordinates) in the explicit quotient. This excludes a dense-state storage advantage of that representation over this known classical quotient. It is not a universal statement about every possible structured/low-rank representation, approximation or other task. No special low-rank exact realization has been established here.

Prior realification algebra acceptance and periodic F4 review remain valid. This addendum changes no experiment or gate. Next reviewer deadline stays11:31:48UTC or prompt substantive state/result/failure change; no repeated unchanged review needed.
