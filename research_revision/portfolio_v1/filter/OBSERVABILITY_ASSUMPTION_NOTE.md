# Why a recent quantum-RL guarantee does not apply to F10/F12

Status: derivation for the frozen initialization,20October2026; not a new theorem or empirical result. No computation requested.

Primary prior: Lumbreras et al., [arXiv2603.25138v1](https://arxiv.org/html/2603.25138v1),Assumption3.1/Eq24 requires a linear R with R Tr_S P = P for every input operator. This requires ker(Tr_S P) contained in ker(P), equivalently rank(P)<=rank(Tr_S P). R need not be completely positive; an argument assuming that would be invalid.

For each action at our exact F10 complex4 initialization, each outcome block is

P_y(X)=D_y[.75 U_0 X U_0†+.25 U_1 X U_1†]D_y,

where D_y has strictly positive diagonal entries sqrt(e_y) and both U_b are unitary (U_1 includes the group swap). The channel in brackets is invertible as a linear map: compose by conjugation U_0† to obtain .75[I+(1/3)Ad_(U_0†U_1)]. Unitary conjugation has Hilbert–Schmidt operator norm1, so the inverse Neumann series converges. Congruence by invertible D_y is also invertible. Therefore even one outcome block, and hence the full quantum/classical output map P, has rank16 on Hermitian4x4 matrices. The classical marginal contains four outcome scalars and has rank at most4. No linear R can satisfy Eq24. On trace-one differences the same obstruction is15versus at most3.

This obstruction belongs to this initialized representation, not to its observable process: the same two-state HMM law can admit a smaller representation with a recoverable post-state. It must not be presented as a process-level impossibility.

This is an exact initialization statement derived from source common_law/common_models.py, not an observation about learned final operators. The operator normalization leaves the already complete initial instrument unchanged in exact arithmetic. It does not prove final instruments fail the assumption or that our prediction problem is unlearnable. It prevents transferring that particular single-step recovery guarantee to the proposed experiment. Sequential identifiability is a different question.

Our inference: action-conditioned CP instruments alone are established prior work, and their learning guarantees require actual assumptions. A favorable local prediction result would need its own evidence; finite rank or normalized probabilities do not import regret bounds. No quantum computational advantage is claimed.

Independent mathematical review ACCEPT: ../../reviews/portfolio_observability_scope_correction_accept_20261020T145521Z.md; primary proof review145511Z.
