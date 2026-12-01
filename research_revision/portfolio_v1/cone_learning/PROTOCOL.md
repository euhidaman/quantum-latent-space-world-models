# F12 v1: cone-geometry feasibility comparison

Frozen prospective protocol, 20 October 2026. Original draft preceded F11 results.
F11 audited competence is accepted in review portfolio_common_em_final_result_accept_20261020T144936Z.
No F12 results exist at freeze; exact executable acceptance and reservation remain required.

## Hypothesis and alternatives

At approximately the same raw operator budget as a nonnegative filter,
complex4 positive instruments might learn a more useful predictive model
than a larger real-PSD instrument and a competent classical EM filter.
This tests a practical constrained-family tradeoff. It does not isolate
complex phase independently of state dimension, Kraus geometry or optimization.
Ordinary recurrence, additional state coordinates and optimization conditioning
remain plausible explanations for any benefit.

Use the exact F10 initial complex4, real6 and classical8 states. Their complete
initial observable laws match; their hidden trajectories and gradients do not.
Frozen F10 code gives raw counts800/900/776 and state DOF15/20/7. The real
model is a structured real-valued control with more state coordinates and
parameters, not a physically non-quantum oracle. The classical EM comparator
from F11 uses the exact same classical initial states and available data.
Its optimizer, batching, boundary access and update count differ; report them.
Classical8 Adam is a matched gradient-training control, never a substitute
for the competent EM reference.

## Fixed proposed contract

Three families × seeds17,29,43; 2,000 Adam updates each, learning rate.003,
clip1, defaultbetas/eps1e-8, no decay or schedule, FP64/complex128,
one CPU/thread. Same per-seed batch32 streams generated with seed+100000,
already used in F4/F9. Train with all observable past training outcomes.
No hidden-state/oracle fitting. Same256 training trajectories, length24.
No selection from intermediate checkpoints or learning curves.

Evaluate only the existing128 reused development trajectories with the
original missing-observation interval. Primary mean oracleKL over t4..23.
Report NLL/Brier, parity/within-class decomposition, missing/return errors,
per-horizon/per-trajectory scores, action responses and causal invariants.
Save all initial/final parameters,500-step recovery states, Adam/RNG states,
predictions, losses/gradient/timing traces and batch indices. The500-step
states have no development metrics and cannot be selected.

Primary paired contrasts: complex4 minus real6 and complex4 minus F11 EM,
each per seed and trajectory. Report seed SD and a conditional trajectory
bootstrap on seed-averaged effects (500resamples, fixedseed121009).
Classical8 Adam contrast is secondary. Do not count windows as independent.

## Necessary screen and closure

Require: F11's unchanged classical competence gate passes; complex4 passes
the original medianKL<=.1, median<=.75uniform and everyseed<uniform gate;
complex4 improves both primary comparators by>=.01 nats in every paired
seed; raw parameters<=1.1 times classical8's776. All conditions are required
for this narrow feasibility screen. It is not a statistical significance,
test-generalization, SOTA or novelty criterion.

If any condition fails, close this generic common-initializer categorical
learning candidate. Preserve all arms and do not extend training, change
seeds, tune initialization or weaken the threshold to obtain a pass.
A pass would motivate separately justified data/benchmark integration and
optimization ablations, not establish a new method or authorize assets.

## Costs and validity

F10 measured roughly18/20/8ms per small CPU step for complex/real/classical.
The18,000 planned updates suggest about276seconds plus evaluation/setup.
Proposed producer420s1CPU8GiB, runner390s; audit60s1CPU8GiB.
Planned0GPU/.133333333CPUh, inclusivecap0GPU/.20CPUh counting failure/retry.
No automatic retries. If actual workload is materially different, revise
the estimate prospectively before freezing, not after inspecting outcomes.
The independent audit must reconstruct final predictions/scores, initial and
batch provenance, optimizer states, support validity, causal invariants and
all comparison gates from saved outputs, with code frozen before fitting.

Costs include parameters, state/operator bytes, timings, peakRSS and the
historical shared-control preparation. No classical hardware quantum speedup,
state-memory saving, planning or visual-generalization claim is permitted.
