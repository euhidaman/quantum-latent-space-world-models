# Predictive-state semantics and passive observations

Derived20October2026; pending independent mathematical review. This clarifies F2 interpretation, not its unchanged measured coherence law.

## A sufficient classical-compatible construction

Let a finite classical hidden configuration have probability q_i, column-stochastic transition T_ij=P(next=i|current=j,a), and normalized emission densities l_i(y). Embed q as the diagonal of a density matrix rho. Kraus operators K_ij=sqrt(T_ij)|i><j| obey sum K†K=I and yield diag(Tq), destroying offdiagonals. Alternatively, a mixture of permutation unitaries realizes the appropriate doubly stochastic T and propagates diagonals independently of coherences. A diagonal observation operator M_y=diag(sqrt(l_i(y))) gives posterior diagonal l_i(y)(Tq)_i / sum_j l_j(y)(Tq)_j. The unobserved-emission map multiplies rho_ij by integral sqrt(l_i l_j), yet leaves every diagonal unchanged.

Therefore, for transitions whose diagonal output depends only on the input diagonal and these emissions, induction shows identical observable future laws for states with the same diagonal. Informative observations need not preserve the full matrix to leave this classical predictive subalgebra undisturbed. This does not contradict the accepted full-algebra identity-channel restriction. In this particular construction coherence carries no additional predictive information; it does not prove uselessness of compressed/noncommutative predictive representations. A permutation mixture is a sufficient restricted construction, not a representation of every stochastic matrix.

## Generic latent instruments need not be physical measurements

A model can instead use rho solely as a learned sufficient-statistic candidate for the conditional law of future observations. Normalized instruments then define a classical sequence law by trace products. The instrument is a generative factorization in a hidden representation; it does not assert that a camera physically disturbs a scene. A noncommuting latent transition can convert internal coherence into observable probabilities. Whether this compactly models a given passive classical process is a representation/learning question, not decided by quantum-mechanical terminology.

Missing-observation marginalization remains sum/integral over the instrument when the output was generated but unavailable. Skipping that update generally defines a different model. For a separately designed discriminative conditional predictor with an explicit availability input, a skip rule may be legitimate, but its probability contract, causal inputs and calibration must be evaluated on its own terms. Availability is assumed exogenous only when the task actually makes it so.

## Implication for research

F2a establishes the Gaussian overlap factor in its chosen basis; it does not establish a physical inconsistency for every classical-world use of an HQMM. The practical question is whether that factorization and training procedure preserve useful predictive distinctions under the actual observed sequence distribution, compared with competent classical filters. No further numerical fixture is needed merely to restate the algebra. Visual integration requires a verified observation likelihood and action path; neither a PSD matrix nor normalized output weights supplies that evidence.
