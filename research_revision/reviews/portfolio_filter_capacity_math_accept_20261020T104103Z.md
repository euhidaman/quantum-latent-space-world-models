# Independent review: ring-process predictive rank

UTC: 2026-10-20T10:41:03.704657+00:00
Verdict: **ACCEPT** the exact algebraic rank derivation, with the interpretation limitations below. No experiment or new comparator submission is accepted.

Inspected CAPACITY_DERIVATION.md SHA256 `5ff5ddb0a229d02346402c7f51b02edb4ed70ffc89ffebfce82d5479a4901c52` and process.py SHA256 `d1c4c6119249309654834104723ab4fc4ae18f7219af0558df79b40c3dbe558b`. Read source directly; no numerical model computation performed.

## Independent derivation

For neutral action, quotient state s=(x mod4,v) has8 values. The transition T is movement permutation times block-diagonal velocity-flip matrices with determinant0.9²−0.1²=0.8 each. Therefore T is invertible. Its uniform distribution is stationary; neither aperiodicity nor convergence-to-stationarity is needed for this algebraic argument.

Let R be the8×16 matrix whose column h is the unnormalized forward state after a length-two history. In the noiseless process, the8 possible ordered position pairs identify the final velocity and position, and all have positive probability. Those columns are positive multiples of distinct coordinate vectors, so rank(R)=8. Independent emission corruption acts by an invertible16×16 history mixing matrix built from E⊗E, where E=.95I+.0125·11ᵀ has eigenvalues1,.95,.95,.95. Hence the noisy R also has rank8. Normalizing individual positive-probability history columns cannot change their span.

For observability, let G give joint current/next noiseless position probabilities for each current hidden state. Its four position blocks have two velocity columns whose .9/.1 next-position weights form invertible2×2 blocks, so G has full column rank8. Applying the pair-noise matrix preserves that rank. The matrix O of two strictly future symbols is GT (with the noise mixing included in G), because the first future symbol follows the next hidden transition. T invertibility preserves rank8 and avoids accidentally sharing an observation across past/future.

The finite two-past/two-future Hankel block is H=OR. Since O has full column rank8 and R full row rank8, their product has rank8. The explicit8-state quotient supplies the upper bound for all action sequences. The neutral-action subfamily supplies the matching lower bound for any model required to reproduce the full controlled process.

## Dimension conclusions

Any exact finite classical linear probability realization has n≥8. Vectorizing unnormalized Hermitian d×d states gives at most d² real coordinates; hence complex density instruments require d≥3. Real symmetric states span d(d+1)/2 coordinates; hence real symmetric density instruments require d≥4. Using unnormalized spaces here is essential; subtracting one for normalization would incorrectly alter the Hankel factorization bound. These results do not constrain arbitrary nonlinear recurrent state representations in the same way.

These are exact-representation necessities, not positive-realization existence proofs at d=3 or d=4. A generic realPSD4 control removes the demonstrated realPSD3 rank obstruction, but does not establish equal expressive capacity, equal learnability, matching initial retention, or matching runtime. The dense storage counts and intrinsic normalized state degrees of freedom in the note are consistent; packed real-symmetric storage could differ and must be stated if implemented.

**Important qualification:** rank alone supplies no quantitative lower bound on the finite masked-history oracle KL used in F2/F4. C4 or realPSD3 might approximate the tested predictions well despite inability to reproduce the complete process exactly. Nor does the bound prove that observed C9 training failure is optimization alone. Fixed early visible subsequences can witness the theoretical block, but the sampled score and competence threshold are separate empirical questions. No quantum advantage or novelty theorem follows.

## Primary-source context

The standard HMM Hankel factorization and its limitations from omitted positivity constraints are explicitly discussed in *Hidden Quantum Markov Models and non-adaptive read-out of many-body states*, arXiv:1002.2337v2, §6 Eqs85–86 ([primary text](https://arxiv.org/html/1002.2337)). The process-specific rank8 proof above is our derivation, not a quoted result from that paper.

Srinivasan, Gordon and Boots, *Learning Hidden Quantum Markov Models*, AISTATS2018, §5.2 uses a Hankel-rank lower bound and calls it weak; §5.3 notes optimization/local-optimum and parameter-count limitations ([published paper](https://proceedings.mlr.press/v84/srinivasan18a/srinivasan18a.pdf)). These precedents support treating realization rank, positive realization, and empirical fitting as separate questions. No broader novelty claim is warranted.

## Next step

Retain the already accepted F4 duration diagnostic as the sole prioritized execution; it is queued and this note changes none of its gates. Add the finite-score caveat to future control rationale before proposing a realPSD comparator. No additional experiment recommended until F4's audited result. Next execution review on state/result/failure change or at the existing30-minute deadline.
