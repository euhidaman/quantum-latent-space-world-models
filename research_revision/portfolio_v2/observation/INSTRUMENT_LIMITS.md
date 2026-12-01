# Observation-instrument limits and a practical design fork

Derived20October2026 from established channel/instrument mathematics; not a new theorem claim or an experimental result. Algebra reviewed independently; revised practical caveats await final recorded review.

## 1. Fixed diagonal emissions impose a coherence-retention bound

Assume a finite hidden basis and measurable diagonal Kraus densities
M_{z,alpha}=diag(m_{1,alpha}(z),...,m_{d,alpha}(z)), with
f_i(z)=sum_alpha |m_{i,alpha}(z)|² and integral f_i(z) dz=1.
There is no hidden basis-changing action inside this emission map. Each f_i is a fixed conditional emission density for basis state i.

After marginalizing an unavailable emission, the channel is
E(rho)_{ij}=c_{ij} rho_{ij},
c_{ij}=integral sum_alpha m_{i,alpha}(z) conjugate(m_{j,alpha}(z)) dz.
Pointwise Cauchy–Schwarz and the triangle inequality give
|c_{ij}| <= integral sqrt(f_i(z) f_j(z)) dz = B(f_i,f_j).
The matrix C is a Gram matrix and positive semidefinite, with diagonal1, so this Schur map is completely positive and trace preserving. For a single positive Kraus density m_i=sqrt(f_i), equality holds simultaneously for all pairs: c_ij=B_ij.

For two equal-variance Gaussian emissions with mean separation delta and variance sigma², completing the square gives B=exp[-delta²/(8sigma²)]. The F2a update is therefore maximally retaining for a chosen off-diagonal entry within this fixed diagonal-instrument class; changing Kraus phases/multiplicity cannot improve that magnitude bound. It is not an arbitrary poor choice of square-root phases.

For L repetitions of this SAME emission map with no interleaved noncommuting action, |rho_ij(L)| <= B_ij^L |rho_ij(0)|. This is not a bound on all useful memory: diagonal populations remain unchanged, and interleaved actions can transfer information between populations and coherences. Other instruments, changing bases, larger memories, restricted reachable states and nonphysical inference updates need separate analysis. This does not reject density-matrix beliefs.

## 2. Informative instruments cannot average to identity on every quantum state

Finite-outcome derivation: suppose CP maps I_z sum to the identity channel on the full matrix algebra. Their positive Choi matrices sum to |I>><<I|, rank1. Positivity forces each summand to have support in that same one-dimensional subspace, hence J(I_z)=c_z|I>><<I|, c_z>=0, sum c_z=1. Consequently I_z(rho)=c_z rho and outcome probability c_z is state-independent. A measurable continuous instrument satisfies the analogous statement for every measurable outcome set; no point-density assertion is needed.

This concerns identity on ALL operators/states. Classical diagonal states are a restricted set: an informative diagonal instrument can preserve all diagonal states while dephasing off-diagonals. Thus it does not prohibit passive classical sensors, or an algorithm that retains a classical belief when a sensor is unavailable.

## 3. World-model consequence and design fork

If the density state is a generative physical-memory surrogate, missing observations require marginalizing the emission instrument; silently skipping it changes the joint law. If the density is an inference representation of a passive classical world, it need not obey a physical measurement update. A positive normalized observation-conditioned update may be designed as a causal approximate filter, with a separately defined predictive likelihood and missingness behavior. That is quantum-inspired architecture, not a claim to simulate a physical quantum instrument. Its generative consistency, learning and calibration must be tested; positivity alone proves none of them. A normalized causal output law exists when every conditional head is normalized, but this does not ensure that skipping a missing update equals marginalizing the hypothetical unobserved outcomes. Moreover, skipping observation correction assumes ignorable/exogenous availability: state-dependent missingness is itself evidence and must be modeled. Action-conditioned dynamics still propagate during a gap.

Before further F2 fitting, choose and explicitly disclose which interpretation is being tested. Do not require a passive classical task to satisfy unnecessary full-state quantum measurement constraints. A shared-emission classical comparator and a meaningful hidden-history task remain required. This is a concrete adaptation opportunity, not evidence that decoupling helps.

## Prior-work anchors

Watrous, *The Theory of Quantum Information*, chapter2, Theorem2.22 and Eqs2.258–2.262: CP/Choi and instrument formalism. [Author text](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

D’Ariano, Perinotti and Tosini, *Information and disturbance in operational probabilistic theories*, arXiv1907.07043v3,12November2020, §3.1/Theorem1: identity atomicity and no-information-without-disturbance; §4 treats restricted input/output sets. [Primary](https://arxiv.org/html/1907.07043v3). Our finite-dimensional argument above is a standard special-case derivation, not a new representation restriction.
