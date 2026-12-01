# Finite predictive queries and recurrent closure

Derived analysis,20October2026. No new experiment, result threshold or claim of novel mathematics. The role is to interpret the frozen F3 comparison accurately. Classical predictive-state representations already address sufficient predictive information; see Hefny18 and Sun16 in literature/source_notes.md.

## 1. Immediate query agreement does not identify a full belief

Fix one F3 condition. Let p be a256-state probability vector and Q_i its four TRAIN future-query stochastic matrices, each17×256. Stack R=(Q_1;…;Q_4). Each block's rows sum to the same all-ones row, so rank(R)≤4(17−1)+1=65 and dim ker(R)≥191. This is an algebraic upper bound, not a measured numerical rank. The normalization functional lies in the row span; hence every v in ker(R) has sum(v)=0. For any strictly interior p and sufficiently small nonzero α, p+αv is another probability distribution with exactly the same four predicted distributions.

Thus zero TRAIN-query discrepancy alone cannot identify the full256-state belief. This does not prove poor prediction, nonidentifiability within a particular six-parameter family, or failure on the reachable subset of actual histories. The large ambient nullspace is also not a lower bound on useful predictive memory: many hidden directions may remain irrelevant forever.

## 2. Exact linear closure under an ideal finite-state instrument

For action a and observed symbol y, define the nonnegative unnormalized update M_ay=diag(ell_y)T_a. Suppose R includes the normalization functional through its row span. A linear predictive update A_ay satisfying R M_ay=A_ay R on all vectors exists iff ker(R)⊆ker(R M_ay).

Proof: necessity follows by applying the equality to any vector in ker(R). Conversely, define A_ay(Rv)=R M_ay v on im(R); kernel inclusion makes this well-defined, and extend linearly off im(R). For normalized p with positive outcome probability, Rp'=A_ay Rp/(1^T M_ay p). The denominator is also recoverable from A_ay Rp because normalization lies in the row span of R. Coefficients of A need not be nonnegative; correctness only on the valid image of probability states is claimed.

This is a standard linear quotient condition, not a quantum separation theorem. Restricted reachable beliefs can admit closure even if ambient closure fails. Actual failure of F3's condition has NOT been numerically established. F3 also applies a coordinate floor before normalization; that nonlinear stabilization is outside this ideal linear statement. Exact closure for the implemented map Phi instead requires R Phi(p)=R Phi(q) whenever Rp=Rq on the relevant domain. Do not silently transfer the ideal result to floating-point floored recurrence.

## 3. Why correction can amplify state approximation error

For probability p,q, let delta=TV(p,q). A stochastic transition is TV-nonexpansive. For a strictly positive likelihood m≤ell_j≤M, normalized Bayes correction satisfies

TV(B_ell(p),B_ell(q)) ≤ M delta/[m(1−delta)+M delta] ≤ (M/m)delta.

Derivation: c_j=min(p_j,q_j) has mass1−delta and weighted mass C≥m(1−delta). Both normalized corrected distributions share at least C/max(Z_p,Z_q) mass. Each normalization Z is at most C+M delta. Therefore their TV is at most M delta/(C+M delta). If m=0 the useful uniform bound disappears; zero-probability outcomes require separate treatment. This is an exact ideal-probability inequality, not a numerical guarantee for our clipped implementation. Gaussian bin probabilities may be extremely small or underflow, so no benign task-specific ratio is assumed.

For future query Q, TV(Qp,Qq)≤TV(p,q), but its converse generally fails. This explains why a reconstruction lower bound and a future-query lower bound can differ sharply without inconsistency. It does not explain the particular F3 learned errors before observing them.

## 4. Prospective interpretation and one possible discriminating test

F3 already saves immediate teacher-input errors and errors under owned recurrence, plus curves and the exponential control. If immediate prediction improves while owned recurrence deteriorates, distinguish three explanations: unobserved query directions relevant after correction, training/deployment input shift, and ordinary optimization error. Do not infer one from the aggregate score alone.

A future test could alter TRAIN input distribution to learner-induced beliefs while holding architecture, objective, data access, seeds and budget fixed, compared against the same alteration for the classical map. It would test distribution-shift mitigation, not prove sufficient-state closure. Adding more queries simultaneously would confound that test. This is prospective only; do not change F3 or launch it before independent result review.

Independent algebra review accepted19:28:37UTC: ../../reviews/portfolio_query_closure_math_accept_20261020T192837Z.md. With wR=1^T, the ideal update denominator is w A_ay Rp. Nonlinear fiber consistency guarantees only a well-defined induced map on the valid image, not linearity or easy learning. No run selected.
