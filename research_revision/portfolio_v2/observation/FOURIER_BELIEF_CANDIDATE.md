# F2/U2 candidate: structured continuous predictive memory

Prospective20October2026; design investigation, not a frozen execution package.

## Capability and hypothesis
A periodic controlled process with ambiguous observations could exercise action-composition generalization and multimodal belief retention. A finite Fourier amplitude or PSD Fourier readout is a concrete quantum-inspired representation; its unitary phase shifts implement translations. The useful hypothesis would be a measured predictive-error/storage/training tradeoff under observation gaps, not a claim that complex numbers intrinsically add information.

## Exact representation and a necessary control
Let v(theta)=(1,e^(i theta),...,e^(i m theta)). With rho PSD and trace1, p(theta)=v†rho v/(2pi) is a normalized nonnegative density. Its Fourier coefficients are sums along rho diagonals, so many matrices have identical readout. Current-outcome equivalence need not imply equivalence under an arbitrary learned future transition; the whole predictive contract must be checked.

**Established source:** Dritschel and Rovnyak, *The operator Fejer–Riesz theorem*, arXiv0903.3639v1(21March2009), §1,p2, states that every nonnegative univariate Laurent polynomial of degree m on the unit circle is a squared modulus of an analytic polynomial of degree m. [Author manuscript](https://uva.theopenscholar.com/files/james-rovnyak/files/p71.pdf). The result is exact representation/factorization, not a learning/generalization guarantee.

**Derived implication:** in this univariate readout, increasing purification rank cannot enlarge the family of static outcome densities at fixed degree: a single complex amplitude already represents every such nonnegative polynomial. This does not prove equal optimization, equal recurrent state capacity or equal future predictions. Therefore a rank-based expressiveness experiment using only one fixed-time circular density would miss the proposed mechanism. This is a task-design correction, not a family veto.

For deterministic theta_next=theta+u, let D(u)_kk=e^(iku); rho_next=D(u)rho D(u)† gives p_next(theta)=p(theta−u). Angle noise averaged over this unitary family gives a positive trace-preserving channel. These operations are exactly classical Fourier operations. Missing-observation treatment must follow the declared generative/conditional contract. Likelihood multiplication generally raises bandwidth; compression is a real approximation, not free closure.

## Strong comparisons and what could be new
Existing square-root Fourier filtering already covers much of this mechanism (Pfaff etal2015, in source_notes.md). Include an accurate classical grid filter, square-root Fourier filter and suitably trained recurrent mixture; an unconstrained RNN alone is not a strong mechanism control. Any contribution needs a useful learned observation/compression/transition integration or a carefully established regime result. Generic phase shifts or density normalization alone are known ingredients.

## Smallest informative next task, not yet selected
Use an independently specified controlled circular process with periodic ambiguous sensor and known observation gaps; vary two noise/correlation regimes and two gap lengths with paired trajectories. Compare future-outcome log score and actual memory/runtime, against converged grid and Fourier controls. A true learned visual version requires common frozen perception, train-only likelihood calibration and causal action histories. Count retained feature context. One-dimensional static fitting is inadequate; correlated multivariate outcomes or genuinely different predictive histories may be needed if the contribution is representational compression. Verify multivariate degree/rank assumptions separately, without extrapolating the scalar theorem.

Continuation requires an exact task-specific advantage hypothesis and realistic implementation cost; no numerical run is justified solely by this algebra. Keep as a candidate alongside J2 compressed beliefs and learned F2 instruments, and choose after V2 and independent design review.
