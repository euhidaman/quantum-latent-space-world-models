# Prospective positive-compression comparator: mixtures of product beliefs

21October2026. Derived design work while J5 is under material review. Not an experiment protocol or selection of another run. No new spending, fit or empirical result. The proposal addresses an explicit fairness dependency for future compressed recurrent inference.

## A stronger classical control than independent marginals

Represent q(x)=sum_m w_m product_i f_mi(x_i), w>=0,sumw=1. Independent stochastic action transitions update each f_mi exactly and leave the mixture count unchanged. The retained distribution is joint even though each component factorizes. This has no quantum-specific ingredient and is an appropriate classical alternative for J3's known dynamics.

For the count sensor, each identity has a latent category z_i: undetected, or detected in cellc. For one component,

b_i,undetected = sum_x f_i(x)(1-p_x),
f_i,undetected(x) = f_i(x)(1-p_x)/b_i,undetected;
b_i,c = f_i(c)p_c,
f_i,c(x)=1[x=c].

Enumerate category assignments whose detected-cell counts equal y. Each assignment produces a product component with unnormalized weight w_m product_i b_i,z_i. Summing branches exactly reproduces the same binomial likelihood as the J5count automaton. Zero-weight branches are omitted; normalization uses their total weight. Missing frames leave the mixture unchanged after prediction; observed zero updates all component site laws. A complete detection can erase dependence on the original component: byte-identical resulting product laws should be coalesced by summing weights before any pruning, with a deterministic exact rule rather than an adjustable similarity threshold.

For total detections d=sum(y)<=n, at most n! / ((n-d)! product_c y_c!) assignments occur per prior component (at most n! at d=n). This is a construction upper bound, not an unavoidable lower bound. It is small enough at n<=4 to provide a strong exact-expanded comparator. After every observation, retaining the M largest branch weights and renormalizing defines a positive approximate mixture. If omitted mixture weight is delta, the resulting physical-distribution TV is <=delta, even when component supports overlap; equality is not generally attained. Record omitted mass at each update, not an unjustified sum bound through later conditioning.

## What it would and would not isolate

M=4/8 gives100/200 FP64 weights+probabilities at n4, before bookkeeping and exact expanded branches. A real purification with all local auxiliary sizes2 and bondrank2 uses144 coefficients. These are different probability families and state dimensions, not automatically fair because their stored counts are close. The probability tensor of the purification has bond<=4; mixture4 has CP rank<=4, a stricter classical structure than general probability-TT rank4. If purification beats mixtures, ordinary tensor-chain structure rather than Born positivity could explain the effect. A result cannot be called a uniquely quantum advantage on this comparison alone.

A stronger nonnegative tensor-train rounding method remains a potential closest control. It needs a suitable optimization/projection procedure and disclosed cost; clipping SVD cores arbitrarily is not acceptable. Existing dense-clipped directTT can supply an accuracy reference but cannot masquerade as a compact positive implementation. The comparison set should depend on the exact intended claim: finite constructive deployment feasibility can be tested against mixtures, but a mechanism-superiority claim requires addressing this remaining family/approximation confound.

## Conditional next question, not an automatic submission

After J5 validates exact operations and exposes their actual cost, determine whether bounded canonical bond/auxiliary compression is worth testing. A single compression-error experiment could check positivity, normalization and the global discarded-weight certificate, using the mixture control for operational context. Only a later independently reviewed full owned-state recurrence can evaluate accumulated forecast error. If intermediate contraction or purification auxiliary costs dominate and no justified truncation can retain useful information, report that bottleneck rather than hiding it behind logical state size.

The scalar F3/F4 findings and J4failed primary criterion remain closed. This possible future question concerns approximation of joint recurrent updates, not another attempt to pass their old criteria. No natural-image, planning, calibrated-uncertainty or SOTA claim follows from finite count experiments.
