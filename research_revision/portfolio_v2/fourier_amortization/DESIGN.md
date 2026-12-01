# F3 prospective amortized positive-belief compression

20October2026; selected for design investigation while V2 is queued/running. No protocol/source acceptance or spending reservation yet. This does not reopen F12 or the closed J2d32step optimizer recipe.

## One question
Can an offline-trained, bounded-cost amplitude projector preserve future observable distributions better than the same projector trained to reconstruct its input belief, and does any improvement survive a matched classical exponential-family projector and standard square-root Fourier truncation?

## Mechanism and confounds
A real trigonometric amplitude a(theta)=c0+sum_k[c_ck cos(k theta)+c_sk sin(k theta)] gives p(theta) proportional to a(theta)^2, explicitly a Born-form positive readout implemented with ordinary arithmetic. No new mathematics is claimed. The coefficient budget, trainable network and available belief are shared between reconstruction- and prediction-trained arms. A classical exp(trigonometric polynomial) density supplies a comparably parameterized positive alternative; its density family differs and this must be disclosed. Translation phase operations alone are not a quantum distinction. The proposed adaptation is amortized learning for predictive compression, not rank superiority.

A fixed small network maps the current full-grid posterior to coefficients. Inference does not run inner Adam, consult targets or receive realized future observations. Recurrence expands its owned coefficients to a grid, applies a common supplied action transition/available likelihood, then recompresses. Dense workspace, common model tables and amortizer weights count; only retained pertrajectory memory is compressed. This is not tensor-native scaling or an end-to-end learned world model. Standard Fourier projection may remain faster or more accurate.

## Task being specified
An independently defined classical controlled angular process with noisy periodic observations and missingness. A nonlinear drift makes future outcomes potentially weight belief errors differently; two noise levels and two observation-gap conditions would exercise resolution and memory. Exact discretized Bayes is the strong oracle reference, with a separately refined grid convergence check. Trajectories, actions, masks and streams paired; fresh train/calibration/development groups, no old evaluation reuse. Prediction loss uses counterfactual supplied action plans and expected outcome distributions as training supervision; compression inputs remain current ownedbelief only.

Prospective arms: same-network amplitude reconstruction, same-network amplitude prediction, same-network exponential-family prediction, untrained standard amplitude projection, plus larger-bandwidth projection and converged-grid references. Fixeddegree must be small enough to induce meaningful errors but selected using mathematical/profile fixtures before development outcomes. Effective state dimension, parameters, bytes, updates, inference cost, training cost and fullstate error all reported. Multiple independent trainingseeds and trajectory-level paired effects. No arbitrary weak recurrent baseline.

## Distinct questions and stop rules to freeze
First mathematical/interface check: positivity, unitmass, coefficient real/complex equivalence, rotation sign, future-input isolation, gradients, exact-grid agreement, own-prior recurrence. Then profile and fixed training horizon with curves retained. Competence prerequisite: ordinary fixed Fourier controls must predict better than no-update/persistence on the specified predictive task. Scientific success must require a prespecified practical held-out improvement over both same-family reconstruction and the relevant classical context; a lower training loss is insufficient. Define criteria, grid convergence, degree, datasets, optimization budgets and all stopping rules before execution.

If a fixed neural map fails to match the simple projection at all, diagnose training fit/generalization rather than attribute it to Born representations. A new fitting remedy needs its own prospective question and cannot silently extend a failed frozen run. If the practical alternative dominates, retain that finding and close this particular adaptation unless a concrete unresolved mechanism justifies another test.

## Prior work and possible contribution
Pfaff–Kurz–Hanebeck2015 already provides square-root Fourier filtering. Poupart–Boutilier2002 §3 links compressed beliefs to preservation of future reward and update structure; task-directed compression is established classical work. Neither paper demonstrates this proposed projector, but the concept is not novel merely because the readout is squared. A useful learning/integration adaptation or careful regime result could be a contribution only after stronger novelty and empirical checks.

## World-model bridge and resources
The continuous visual version would share the approved frozen encoder and a train-only observation likelihood; V2 checks only a first perception dependency. Angular/ambiguous images require their own declared calibration, not reuse of unsupported Wall labels or automatic transfer of V2 accuracy. No planning claim. A later standard benchmark remains necessary.

Provisional cost target, NOT a reservation: CPU correctness/data/profile up to.10CPUh, one small GPU fit up to.15GPUh/.30CPUh, CPU saved-output audit up to.10CPUh; total.15GPUh/.50CPUh inside existing remainingglobalbudget. Actual measured feasibility and frozen scientific adequacy govern, not fitting an arbitrary test into this target. Review before implementation/execution.
