# F5 prospective: exact predictive-information capacity diagnostic

Question: can the current three-dimensional density instrument exactly represent the declared controlled ring process? The earlier Hankel rank-eight argument only gives d >= 3 as a necessary condition. It does not construct a positive realization. A stronger information bound may expose a capacity confound before another learned comparison.

## Derivation and assumptions

Fix all actions to neutral (index 1), with stationary uniform state over the eight phase/velocity quotient states. Let H = Y[0:L] and F = Y[L:2L], disjoint adjacent fully observed blocks. A causal exact d-dimensional density instrument encodes each history in rho_H. With no additional history-dependent memory, future words form one POVM on rho_H, obtained by composing the instrument. Therefore I(H;F) <= chi({p(H),rho_H}) <= S(sum_H p(H)rho_H) <= ln d. This follows from the established Holevo bound; it is not a novel theorem. Mixed history-conditioned states are allowed. External persistent classical memory or history-dependent operators would change the bound and must be counted. The fixed action policy carries no history information.

The current F model is such an instrument. Fully observed blocks differ from F2's masked-history marginal-score task: failure of exact process realization supplies neither a numerical lower bound on that finite score nor an explanation of a particular fitted error. A nonlinear GRU is not subject to this dimension bound. Classical finite-state instruments obey I <= ln n too. This tests feasibility, not quantum benefit.

## Frozen calculation, before numerical inspection

Evaluate L = 1,2,3,4; primary L = 4. No longer-block search or parameter sweep. Flip probability 1/10, emission noise 1/20 replaced uniformly among four symbols, exactly matching the declared process. Enumerate all 4^(2L) word probabilities, using integer forward vectors. Initial vector is eight ones with denominator 8. Each transition/emission step has denominator 800 and integer weights 693,9,77,1. Thus probabilities have common denominator D = 8 * 800^(2L). Preserve exact integer numerators and matrices.

Compute H(p) = ln D - sum_n n*ln(n)/D. Use Python Decimal at precision 80, correctly rounded ln bracketed by next_minus/next_plus and directed rounding for each subsequent sum/product/division/subtraction. I = H(row sums) + H(column sums) - H(joint). Report interval endpoints, width, and intervals for ln2, ln3, ln4, ln8. Primary conclusion: exact d=3 excluded only if lower(I_L4) > upper(ln3). Otherwise this bound is inconclusive; no positive realization claimed. Every L is reported, not selected after inspection. Finite-dimensional lower bound is the largest tested threshold exceeded plus one, explicitly only a lower bound.

Checks: exact nonnegative integer mass sum D, equal stationary row/column marginals, positive probabilities, agreement of small-word hand fixtures, mutual information nonnegative/nondecreasing within arithmetic tolerance, upper bound ln8. The noise-free L2 fixture is derived analytically as ln8 - 2*h(1/10), with zero terms handled as zero. This fixture is a correctness check, not a second experimental setting.

Independent audit reconstructs a 16-state physical-ring model using separate NumPy float64 matrix operations (rather than quotient integer loops), enumerates identical words, checks all probabilities at absolute 1e-13, recomputes direct KL-form MI at 1e-11, and independently checks exact numerator sums and directed interval arithmetic from saved integers. Recompute at precision100 and require overlapping intervals and unchanged primary verdict. Audit math separately: tighter precision agreement alone does not certify rounding correctness.

## Resources, dependencies and stopping

No fitting, datasets, model downloads or protected data. The simulator is already declared; this calculation reads no learned checkpoint or F4 result. F4 remains the primary learning diagnostic and is neither changed nor duplicated. Run CPU-only producer60s and dependent audit60s, each one CPU and4GiB: planned0GPUh / .033333333CPUh, inclusive cap0GPUh / .066666667CPUh. Keep global closure allowance. Integer enumeration has <=87381 prefix nodes and16 sparse multiply-adds per symbol prefix, with at most65536 final probabilities; cache repeated logarithms. Expected numerical work under30s; allocation includes environment and IO. Stop on any invariant failure or50s runner deadline. No automatic retry or expanding L. Exact package and result reviews required. All snapshots, dependencies, integer outputs, hashes, allocation and accounting receipts are retained in unique directories.

Sources: Gu et al., Nature Communications3,762(2012), doi:10.1038/ncomms1761, introductory excess-entropy memory bound and quantum epsilon-machine construction; Python3.11 decimal documentation, ln and directed rounding operations. The finite-block application above is our derivation.
