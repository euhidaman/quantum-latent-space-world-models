# J2c — adaptive classical correlation-tree control

Prospective20October2026. Prerequisite: J2b producer/audit and final independent ACCEPT. New seeds, no extension or threshold change to J2a/J2b/F12. No fitted optimizer or external assets.

## Question

Does an ordinary adaptive pairwise correlation tree account for the useful predictive retention observed for squared-root tensor beliefs under nonlocal contacts? Hypothesis under investigation: positive tensor factors retain distributed dependencies beyond what a compact tree retains. Strong classical explanation: retaining ordinary pairwise correlations with adaptive topology is sufficient. This is a known-dynamics belief-compression test, not a learned-world-model or novelty result. Chow–Liu projection is established prior work.

## Process and causal information

Use J2b complete-contact classical process without changes: n8/12, coupling.8, independent bitflip.03, nonuniform product prior, alternating control-bit/parity observation with error.1,24steps,28supplied actions, gap0/8 at steps8..15, all unordered pairs at horizons1/4 from origins8..19. New seeds2707/4903/6101,4episodes each:48maskcases,24underlying trajectories,12per size. Masks paired, seed/episode independent across within-size units. Fixed24steps remains an exposure confound acrossn. No future observations or hidden state used in filtering; each arm starts with the same prior and recurs from its OWN projected belief. Oracle evaluation only.

## Arms and tree definition

Retain root2/root4/direct2/direct4/product/PF128/PF512 and exact Bayes unchanged. Add `tree`: given its own updated normalized dense belief p, compute binary marginals p_i and pair tables p_ij, mutual information I_ij=sum p_ij log[p_ij/(p_i p_j)], and choose the maximum-weight spanning tree. Producer Kruskal edges sorted by(-I,i,j), root0, deterministic breadth-first traversal with ascending neighbors. All probabilities strictly positive under process noise; assert minima>0. No MI rounding or score clipping; ties use exact stored FP64 values.

Store root marginal (2FP64), each nonroot conditional table p(child|parent) (4FP64 each), and parent array n int16 entries(root=-1). Reconstruct q(x)=p_0(x0) product_{j>0}p(xj|x_parent[j]); assert normalization and positivity. No additive smoothing in recurrence. Each step reselects topology using ONLY its own preprojection belief; not an oracle graph or data-selected ordering.

At n12 the tree has23 independent continuous Bernoulli parameters,46 stored probabilities plus12int16parents; root2 has88 stored FP64 coefficients and root4has296. These are different families and capacities; TT gauge freedoms and discrete tree topology prevent a naive free-parameter equality claim. Adaptive tree topology versus fixed TT order is an explicit practical-control difference. All methods currently also store dense2^n beliefs and share exact dense forecasting; report that workspace and all fitting/reconstruction time. No tensor-native or memory-efficiency claim from factor counts alone.

## Metrics and analysis

Primary: all-pair oracle predictive KL with the same scoring-only1e-10uniform mixture for both distributions. Report every arm by n,gap and paired root2-minus-tree differences, all12trajectory differences and3seed blockmeans. No post-hoc selected cell or significance claim. Secondary: root4/direct comparisons, per-horizon and local/endpoint/current-contact queries; full-state TV,Hellinger,KL; marginal/parity errors; tree projection KL, MI-weight sum and selected-edge marginal discrepancy; coefficients/topology/nativebytes, actualdenseworkspace, timing/RSS. Correlated windows/masks are not independent units.

No numerical performance pass/fail threshold is invented. If the tree matches/beats root with smaller stored state, ordinary pairwise structure is a strong explanation in this process; that does not refute other tensor tasks. If root retains meaningful predictive benefit across seeds, that justifies a separately specified common-objective or richer-classical-capacity test, not a family superiority claim. If neither handles the task adequately, diagnose projection/recurrence rather than enlarge a sweep. Report mixed or negligible effects without relabeling prior gates.

## Mathematical and numerical checks

Derived identity for a positive p and a tree T using p's marginals: KL(p||q_T)=sum_i H(p_i)-H(p)-sum_(ij in T)I_p(i;j). Thus a maximum-weight tree is the KL-best tree approximation of this input p. This is a per-projection optimum, not a guarantee for repeated filtering, future-query KL, runtime or learning.

Producer: all inherited transition/fullrank/masked-outcome/action-prefix checks; exact reconstruction of a declared4-variable tree law; exhaustive16labeled spanning trees at n4 for generic positive and uniform fixtures; tree normalization, selected-edge marginal equality and KLidentity tolerance1e-10. This exhaustive fixture is correctness, not research evidence.

Independent audit imports no producer numerical code. Recompute all own-prior updates, marginals and MI, verify tree via independent maximum-Prim algorithm; tied trees need only achieve same optimal total weight1e-12, not identical topology. Replay saved parents/tables/dense states; check KLidentity, edges/marginals/normalization; enumerate n4Prufer trees independently. Regenerate trajectories and PFstreams, all forecasts and metrics, report/file hashes and resources. Replay1e-9,metrics1e-8; tree fixture1e-10. Check artifact schema and full48cases. No tolerance changes after results.

## World-model integration decision

This experiment evaluates action-conditioned predictive belief compression under known causal dynamics and intermittent observations. It does not train a visual dynamics model. A credible integration would replace the belief component behind a shared frozen visual encoder and shared observation likelihood/action model, counting retained visual context. Existing Wall assets do not yet establish the hidden-variable/sensor semantics needed for this claim. Do not relabel Wall variables or launch visual training on that assumption. The immediate decision is whether a stronger ordinary structured control explains the mechanism result before spending on a learning/integration procedure.

## Cost and stop

Producer180seconds1CPU8GiB; audit180seconds1CPU8GiB. Totalrequested.10CPUh,0GPU;inclusive stagecap.15CPUh with no automatic retries. Prior J2b144cases used46+66seconds; this has48cases and one additional O(n²2^n) marginal/tree projection per step, so180s each is a conservative bounded request. Runtimeguards165s, totaloutputs<300MiB. Closure allowance remains protected. All substantial computation Slurm, immutable packages, exact independent review, full reservation, fresh schedulerpreflight, one submission each. Failure preserved/diagnosed before any separately costed retry.
