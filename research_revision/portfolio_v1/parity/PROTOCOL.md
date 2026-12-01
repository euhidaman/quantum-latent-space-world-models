# F3 v1: no-fit parity explanation audit

Prospective, following F2's failed classical-competence gate. Reuse its development data explicitly as development. No fitting, new trajectories, new assets or protected evaluation. The unused earlier draft's two-parameter privileged physics fit is deferred, not executed.

## Question

How much of the saved HQMM-versus-classical prediction gap is attributable to predicting the ordinary action-controlled parity of the observed symbol, rather than distinguishing symbols within the same parity? This is a predictive decomposition, not causal identification of an internal representation or proof of hidden-velocity inference.

Derived from the declared classical process: parity toggles exactly when action index=1 because velocity is ±1. A two-state parity filter propagates this invariant and conditions on available outcomes only. Its four-symbol emission is uniform among matching-parity symbols before the known .05 uniform observation corruption. Initial parity is uniform. Known invariant/noise are privileged structural knowledge; this is an explanation oracle, not a fair learned baseline or a substitute for a competent generic control.

For every saved prediction q(y) and exact oracle p(y), let z=y mod2. Compute
D(p||q)=D(p(z)||q(z))+sum_z p(z)D(p(y|z)||q(y|z)).
Report both terms and numerical chain residual, every trajectory/horizon/seed/arm, with the original F2 primary range t4..23 plus visible, missing8..15, return16, late17..23 and initial0..3 bins. No change to historical metrics or thresholds. Pairwise HQMM-minus-Classical9/4/GRU differences decompose the same way. The parity fraction of the aggregate gap is descriptive and may be negative or exceed1; report undefined when |totalgap|<1e-8. Do not claim causal attribution from that fraction.

Compare the parity-only filter's full predictions against each saved model: total oracle KL, parity/within-parity KL and mean TV. Prospective screen for parity-only accounting for this level of HQMM prediction: for EACH seed, |primaryKLdifference|≤.02nat AND meanTV≤.10 over t4..23. Report continuous quantities and conjunction even if it fails. Similar scores without similar distributions are insufficient. Conditional trajectory bootstrap500 resamples seed41002 for paired KL differences; it conditions on the three trained seeds and does not measure run-level uncertainty.

## Exact checks and outputs

Load only the pinned F1 dataset and all12 F2 final prediction/checkpoint files via the accepted report. Verify exact arms×seeds, all hashes and probability positivity/sum1. Producer uses a two-state NumPy parity filter and direct conditional KL. Independent numerical audit implements a four-state phase Markov model that uniformly resets position within the required parity, followed by observation likelihood; compute KL components through entropy/cross-entropy reductions. Compare all saved arrays/scalars at atol1e-9,rtol1e-9 and chain identity≤1e-12. Check mask/causal prefix with synthetic changed masked/future labels and hand-derived firststep/knownparity fixtures before analysis. Save parity predictions, per-trajectory/per-horizon components and all paired quantities; audit binds producer manifest, allocation and terminal accounting.

## Resources and stop rule

CPU producer1core/8GiB/60s and dependent CPU audit1core/8GiB/60s,0GPU/.033333333CPUh planned. Inclusive0GPU/.05CPUh cap, counting failures/retries. Prior F2CPUaudit took31allocatedseconds with12modelreplays; this analysis only loads saved predictions and smallNumPyreductions, so60s is conservative. No automatic retry; any diagnosed retry needs a unique task and remaining reservation. Use the existing coordinator, exact reviewer acceptance and scheduler preflight. All outputs remain personal project/scratch, under5MiB. Close after audited result; choose any next scientific experiment from that evidence under standing portfolio authority.
