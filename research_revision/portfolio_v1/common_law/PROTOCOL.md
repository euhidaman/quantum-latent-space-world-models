# F10 v1 — common-law correctness and resource profile

Question: can the proposed density and ordinary controls start from the same
complete observable law while retaining trainable directions beyond its
two-state family? This is the missing prerequisite identified by the F9 final
review. It is a correctness/resource experiment, not a predictive comparison.

## Downstream mechanism and decision value

The prospective learning hypothesis is specific: complex PSD instrument
geometry could give a useful prediction-versus-operator-size tradeoff compared
with an unrestricted real PSD filter and a competent nonnegative filter.
The alternatives are ordinary normalized recurrence, greater effective state
size, initialization and optimizer geometry. Exact realification is only a
correctness check. A complex4/real6 contrast changes the cone and state
dimension; it is not a pure phase intervention. Their raw parameter counts
are800 and900, state DOF15 and20. Classical8 has776 raw parameters/stateDOF7
and an exact process realization at its boundary.

If this prerequisite passes, a separate frozen comparison may train all
three families with the same complete-output objective, data, three seeds,
batch stream and fixed update contract, with a separately trained classical
EM control from the same initializer. The proposed *necessary* feasibility
screen would require complex4 to pass existing KL<=.1 competence and improve
by>=.01 nats on every paired seed against both the larger real6 model and
competent classical EM, with no more than1.1 times the classical8 raw model
parameters. Runtime, state storage and total tuning costs must be reported;
there is no expected dense-state memory saving. Failure would close this
generic categorical density-learning branch rather than trigger a sweep.
This is a prospective screen, not a selected training package or a SOTA claim.
Competence of that common-initializer EM control is an explicit prerequisite:
if absent, a lower density score cannot pass the proposed comparison gate.
It would still leave optimizer attribution, novel method contribution, visual
integration and independent confirmation missing.

## Fixed initializer and checks

Three families: complex4,r=2 per outcome; realPSD6,r=2; classical8. Three
seeds17,29,43. No development scoring or seed selection.

Two equal-size groups, eta=.25, B=[[.75,.25],[.25,.75]],
e columns (.4,.3,.2,.1) and (.1,.2,.3,.4), initial group masses(.5,.5).
Density K[a,y,b]=sqrt(t[b])*sqrt(E_y)*U[a,b]*S^b.
U is independently seeded block-diagonal Haar unitary/orthogonal using QR
with fixed positive-diagonal convention. rho0=.2I/d+.8vv†, uniform |v_i|,
seeded phases for complex and signs for real; initial trainable factor is
the positive Cholesky factor. Operators use the existing Gram-Cholesky
completion, starting at exact completeness.

Classical transitions use independently seeded positive lognormal weights
for each action, input column and destination group, normalized within that
group and multiplied by B[g,h]. Initial probabilities use independent
positive lognormal weights within each group, normalized to1/2. Joint
operators multiply destination-group e. Finite raw logits represent the
result. This breaks internal permutation symmetry without changing the
shared output law. No simulator/oracle parameters enter initialization.

All numerics execute in Slurm on one CPU/thread, FP64/complex128. Check:

1. Initial predictions on the first32 *training* trajectories equal an
   independently evaluated two-state HMM within1e-10, for original masking
   and fully visible histories; verify exact missing-label and causal-prefix
   invariance. Completeness, trace, positivity and probability sums within
   1e-10; density eigenvalue lower tolerance -1e-10.
2. Exact realification of the complex4 entire masked rollout agrees within
   1e-10; no claim of superiority.
3. Construct the16x16 word-probability Hankel matrix with all length-two
   prefixes/suffixes and four neutral actions, no observations omitted.
   Initially sigma3/sigma1<=1e-10 and sigma2/sigma1>1e-6, all values finite.
   For a fixed seeded unit-Frobenius raw
   operator direction (seed+900000), hold the initial state fixed and use
   centered finite differences at eps1e-4 and5e-5. Project the derivative
   on both fixed null spaces of the initial rank-two matrix, using the same
   initial SVD projectors for both epsilon values. Record both projected
   matrices' norms; an observable first-order escape requires both norms>1e-8
   and Frobenius norm of their matrix difference<=1e-8+1e-3*the smaller-eps
   projected norm. This is a prospective sufficient test, not a
   necessity theorem. Failure is retained and blocks learning with this
   initializer/direction as unverified; it does not establish that the model
   family cannot escape or has no value. No outcome-selected perturbation.
4. On the first32 fully visible training trajectories, check analytic
   directional NLL gradient against centered differences with
   abs1e-7+rel1e-4 tolerance. Then run exactly25Adam updates(lr.003,
   defaultbetas/eps1e-8,clip1), fivewarmup/twenty timed. Save losses, gradients,
   all timings, exact initial/final parameters, Adam/RNG state and predictions.
   Report final Hankel sigma3/sigma1; threshold>1e-8 is a separate empirical
   symmetry-escape flag, not predictive competence. Nonfinite values stop
   the package with failures preserved.

All families/seeds retained. Record raw real parameters, intrinsic state
DOF, dense state/operator bytes, CPU timing and peakRSS. Independent audit
recomputes word matrices and training predictions in NumPy, checks analytic
two-state law, derivative/gradient receipts,25optimizer steps/settings,
all expected artifacts and source/data/accounting hashes. Regenerate each
seeded initializer and require exact saved parameter equality; independently
recompute the initial full-history NLL and bind it to losses[0]. The audit rebuilds
plus/minus word probabilities from initial raw parameters and the saved,
seed-verified direction in NumPy, constructs full fixed null projectors and
recalculates the matrix derivative comparison. It separately recomputes
directional NLL finite differences and compares them to the producer's
autograd result; the latter is a reviewed runtime assertion, not a second
independent autodifferentiation implementation. No full fitting,
oracle loss, test access, download or visual claim.

## Resources

Producer120s1CPU8GiB, runner90s; audit60s1CPU8GiB. Requested0GPU/.05CPUh,
inclusive cap0GPU/.075CPUh. F6 measured13.5ms for complex3 and8.3ms
classical9 per update;225 small updates plus numerical checks fit this
conservative finite request. Material size change is explicitly profiled.
Static checks only on login. Exact executable review, atomic reservation,
fresh eligibility/test-only and approved base/backfill routing required.
No automatic retry. No new job until this draft and its implementation are
reviewed; final result review precedes selecting the downstream learning test.
