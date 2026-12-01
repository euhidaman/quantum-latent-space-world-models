# F10 common-law correctness/profile protocol review

UTC: 2026-10-20T14:21:44.247231+00:00

Verdict: **REVISE the numerical certification details; the bounded question and algebra are acceptable.** This is not submission acceptance. Draft SHA256: `1fc175b92c5a407cc19aeadad7b1487bfaba38ddb662ed4f57995a9c80b32103`.

## Valid scope and mathematics

The construction supplies exactly the same two-state HMM observable law for complex4, real PSD6 and classical8 at initialization: eta=.25, strictly positive common e, and equal initial group masses. Independent positive within-group classical column weights and nonsymmetric within-group initial probabilities remove the specific permutation-invariant counterexample in the previous review, although usable escape remains to be checked. Normalize v explicitly to norm one (uniform magnitude 1/sqrt(d)); fix QR sign/phase conventions. Completeness normalization must preserve the complete initialized operators within the declared numerical tolerance.

The parameter counts are correct for the proposed raw factors: complex4 3*4*2*4^2*2+4^2*2=800 real parameters; real6 3*4*2*6^2+6^2=900; classical8 3*4*8^2+8=776. Thus 800<=1.1*776. These are redundant raw model coordinates, not independent degrees of freedom or a memory advantage. State DOF15/20/7 and different cone/channel families remain explicit confounds. Exact realification is a correctness control only.

For a rank-two initial word matrix H0, the projected derivative P_left H'(0) P_right is the component normal to the rank-two matrix manifold. A nonzero component certifies first-order departure from that rank bound along this direction. The implication is one-way: zero projected derivative can coexist with second-order escape or an escape under another fixed direction. Strong lumpability does not itself force the component to vanish when internal conditional distributions differ, so this is not automatically vacuous. The separate fixed 25-update sigma3/sigma1 flag is useful and is not a competence test.

## Corrections required before exact implementation acceptance

1. Construct both null projectors once from H0's leading two singular spaces; retain the singular spectrum and a numerical rank-gap check. Use those same projectors for both centered differences. Check finiteness, initial rank and both norm thresholds explicitly. Compare **the projected derivative matrices** across eps values in Frobenius norm, not only their scalar norms, since equal norms can conceal inconsistent directions. The audit should reconstruct this comparison.
2. Specify the independent audit implementation for word probabilities and the derivative. Recompute H0 and both plus/minus matrices from saved initial raw parameters and the fixed direction, using the independent NumPy recurrence/completion, then replay the projected criterion. Merely checking that a producer gradient/derivative receipt says passed would not be independent evidence. The NLL directional finite difference can likewise be independently recomputed, while the producer's autograd gradient remains an explicitly attributed runtime assertion unless independently differentiated. No training rerun is necessary.
3. If either sufficient escape criterion fails, block the downstream comparison **with this fixed initializer/check configuration** and preserve all outcomes. Do not infer that the model family cannot escape or that quantum-inspired geometry was empirically disproved. No perturbation or direction selection follows from failure. For a later predictive comparison, distinguish a missing competent common-initializer EM reference (an invalid comparison prerequisite) from a valid comparison in which the density hypothesis fails.

## Value and limits

This small profile answers a concrete dependency raised by F9: can the proposed controls share an entire initial law without structurally disabling their learnable internal distinctions? Its fixed 225 updates use training rows only and are an engineering fixture. The 120-second one-CPU producer plus 60-second one-CPU audit request is 0.05 CPU-hours, within the proposed 0.075 inclusive cap; actual timing at d4/d6 remains unmeasured and failure must be accounted without an automatic retry.

The downstream per-seed competence and 0.01-nat improvement screen is a falsifiable, ambitious feasibility condition, but does not establish novel mechanism, pure complex-phase benefit, exact d4 sufficiency, state-storage efficiency, or general superiority. A competent ordinary EM reference must remain visible. No further classical tuning sweep is needed to justify this correctness question. **One priority:** resolve the three certification details above in a frozen executable; then review that exact package before its one bounded profile. No later training package is accepted here.

No numerical workloads were executed for this review. Next review: corrected exact F10 executable or a material protocol change.
