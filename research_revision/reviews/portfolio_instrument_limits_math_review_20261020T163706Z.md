# Continuous-instrument limits — ACCEPT mathematics; clarify modeling assumptions

UTC: 2026-10-20T16:37:06.835876+00:00
Source SHA256: `a50fe11abc895a1355ec0783f67f156befca442d71843d7fb678000766c0d7eb`

For the fixed diagonal Kraus-density class, pointwise Cauchy–Schwarz bounds the absolute cross coefficient by sqrt(f_i f_j), and integration/triangle inequality yields the stated Bhattacharyya overlap bound. C is a Gram matrix with unit diagonal, hence its Schur product is CPTP. A single positive square-root Kraus density saturates all pair bounds simultaneously. The equal-variance Gaussian integral is exp[-delta²/(8sigma²)]. Repetition multiplies a fixed off-diagonal by c_ij^L; diagonal information and interleaved basis-changing actions are outside that decay claim. The note states these restrictions correctly and does not justify rejecting density beliefs generally.

The finite-outcome identity argument is also correct: positive Choi summands dominated by a rank-one identity-channel Choi matrix must lie on its support, so each outcome map is a nonnegative scalar multiple of identity. Applying this to measurable outcome events gives the continuous statement without assuming a point density. The primary anchors match: Watrous Theorem2.22 relates CP maps and positive Choi matrices, and Eqs2.258–262 define instruments and their summed channel. [Author chapter2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf). D'Ariano–Perinotti–Tosini Theorem1 connects identity atomicity to no-information-without-disturbance, while §4 explicitly allows restricted-state/effect equivalence. [Primary v3](https://arxiv.org/html/1907.07043v3). This is a standard special-case derivation, not new theory.

## Required interpretation precision

The modeling fork is useful and should be retained, with two small qualifications before it becomes a downstream design contract:

1. In passive classical inference, an unavailable sensor permits skipping the observation correction only when missingness is exogenous/ignorable conditional on the available history. State-dependent sensor availability can itself carry evidence. Transition dynamics still propagate during a missing observation. This does not invalidate the present F2a fixture, whose observation mechanism is explicitly declared.
2. A normalized predictive density and causal hidden update can define a normalized autoregressive joint law. That alone does not make a separately chosen missing-data update equal to marginalization of that joint law, or make its latent matrix an exact posterior. Specify which consistency claim will be tested; positivity alone proves neither posterior semantics nor calibration.

These clarifications prevent overly broad negative conclusions or treating a physical backaction restriction as a compulsory constraint on every quantum-inspired recurrent architecture. An ordinary classical or real-block implementation remains a legitimate control, not an automatic novelty veto. No empirical benefit from decoupling is established.

No new numerical experiment is required by this algebraic review. Next action is the explicit observation/missingness contract for any later integrated task, followed by ordinary source/package review if an experiment is justified. Current J2c job24677941 was reported submitted16:34:42UTC; parent monitors, with result review on completion or next periodic review17:04:42UTC if still active. No jobs, numerical workloads or builder edits were performed by this reviewer.
