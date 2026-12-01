# Prospective numerical diagnosis hypothesis

Written2026-10-20 ~17:15UTC while diagnosis24680214 is submitted, before inspecting its output. This is a hypothesis, not the diagnosed cause.

For n4 with every internal TT rank at most2, only the middle matrix unfolding constrains a generic amplitude: outer2-by8 and8-by2 cuts already have maximal rank2. Thus truncated SVD at the middle cut gives a globally best rank2 Frobenius approximation A2 to A=sqrt(p). If its reconstructed entries are positive, H²(p,A2²/||A2||²)=1-<A,A2>/||A2||=1-||A2||, using ||A||=1 and SVD orthogonality. Maximizing normalized overlap over rank2 amplitudes is achieved by this direction. Therefore the normalized Hellinger objective is stationary at that initializer, provided the positive-entry differentiability condition holds.

A prospective explanation for inconsistent *unselected optimization trajectories* is Adam amplifying roundoff gradients near this exact stationary point, while selected best states remain the identical initializer. This predicts near-zero analytic generic gradients, beststep0, and larger generic curve errors than selected-density errors. Predictive refinement need not be stationary there. If gradients or selected densities instead differ materially, this explanation is weakened; investigate data/batch/update code rather than attributing it to roundoff.

No tolerance, update rule or test has been changed on this reasoning. Diagnose first. Any numerical stabilization is a separately recorded implementation/protocol revision before research fitting, preserving the failed package and unchanged correctness tolerances.
