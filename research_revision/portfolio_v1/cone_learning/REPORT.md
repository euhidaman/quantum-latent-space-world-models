# F12 common-law cone comparison — independently accepted negative result

All nine fixed 2,000-update fits completed. Independent audit confirms the **complex model passes basic competence but fails the practical-improvement screen**. No training extension, seed selection or replacement of the competent EM baseline follows.

## Primary outcome: oracle KL on reused masked development

Lower is better; each entry averages 128 independent generated trajectories over t=4..23. Three seeds share the same trajectories. Trajectory bootstraps condition on these fitted seeds and reused data; they are not confirmatory tests.

| Model | Seed 17 | Seed 29 | Seed 43 | Mean |
|---|---:|---:|---:|---:|
| Complex density d=4 | 0.09813592 | 0.10130577 | 0.09919157 | 0.09954442 |
| Real PSD d=6 | 0.04474466 | 0.04564006 | 0.10981079 | 0.06673184 |
| Classical 8, Adam | 0.25289639 | 0.24964680 | 0.18647776 | 0.22967365 |
| Classical 8, EM (accepted F11) | 0.02025876 | 0.02116049 | 0.02117432 | 0.02086452 |

Uniform KL is 0.8086553604. The frozen median-based competence gate passes for complex4 and real6, fails for classical8 Adam; F11 EM passes. Seed29 complex KL exceeding .1 does not itself fail the median-based gate. The stronger screen requires complex4 to improve both real6 and EM by at least .01 nats in every paired seed. It fails: EM wins all three seeds; real6 wins two. Improving over the weak Adam comparator cannot establish superiority over classical alternatives.

## Paired effects: complex minus comparator

Positive favors the comparator. Uncertainty below is descriptive.

- **real6**: seed means [0.053391264233721356, 0.055665705459974166, -0.010619213418804223]; mean 0.0328125854; seed SD 0.0376302290; conditional trajectory bootstrap95 [0.024198691222414637, 0.040020080840506206].
- **classical8**: seed means [-0.15476046151850065, -0.1483410293682314, -0.08728618587393179]; mean -0.1301292256; seed SD 0.0372417349; conditional trajectory bootstrap95 [-0.14019141319445205, -0.12300496848702035].
- **em**: seed means [0.07787716903784708, 0.08014528260939877, 0.07801725571145023]; mean 0.0786799025; seed SD 0.0012709879; conditional trajectory bootstrap95 [0.07445659869976277, 0.08370397527432316].

## Interpretation and fairness

The complete initial observable law and paired minibatches are matched. Hidden states, dimensions, gradient geometry and state capacity differ. Raw real parameters are 800/900/776 and state degrees of freedom 15/20/7 for complex/real/classical. EM uses full batches, 500 updates and permits boundary zeros; Adam uses minibatches, 2,000 updates and finite logits/Gram-normalized factors. This is a fixed pipeline tradeoff, not an isolated phase intervention. No claimed quantum hardware acceleration, dense memory saving, novel method, visual generalization, planning benefit or SOTA follows.

The failure closes this **generic common-initializer categorical learning candidate** as prespecified. It does not refute every quantum-inspired structure. F12 is a controlled hidden-state prediction experiment; the earlier untouched Wall baseline remains separate and preserved. No future hidden state or oracle enters training.

## Verification and measured cost

Independent replay max error 1.9498e-14; independent metric max error 1.0081e-13. Audit checks all 31 artifacts, exact F10 initial tensors, batch streams, 500/2000-step Adam states, train/dev scores, causal/missing invariance, action response, parity decomposition, positivity/completeness and complex-to-real equivalence. No intermediate checkpoint was selected.

- complex4: mean training-step milliseconds by seed [15.818, 15.436, 15.62]; parameter bytes 6400, optimizer bytes 12808, state bytes 256, operator bytes 6144.
- real6: mean training-step milliseconds by seed [17.993, 18.184, 18.11]; parameter bytes 7200, optimizer bytes 14408, state bytes 288, operator bytes 6912.
- classical8: mean training-step milliseconds by seed [6.417, 6.816, 6.788]; parameter bytes 6208, optimizer bytes 12424, state bytes 64, operator bytes 6144.

Producer24669851: COMPLETED0:0,263 allocated CPU seconds, 253.949407 runner seconds, 598448 KiB peak RSS. Audit24670149: COMPLETED0:0,23 allocated CPU seconds, 6.767304 runner seconds, 488284 KiB peak RSS. Each requested one CPU/8GiB, zero GPU, approved route. Total **286 CPU seconds = .079444444 CPU core-hours**, no failure/retry. Timing describes these hosts and workloads, not a universal speed comparison. F10+F11 preparation adds93 CPU seconds; the global ledger also retains all earlier work.

[Producer](../../runs/portfolio_cone_learning_produce_20261020T145128Z_6cbabe22/report.json), [audit](../../runs/portfolio_cone_learning_audit_20261020T145743Z_ff050d8b/report.json), [frozen protocol](PROTOCOL.md). Producer manifest1b2bdd69f2f104177b3d62e01e2d385339064f62912e7b8310dbbe227c28f5f1; audit manifest20ddd8a2a1dcd0033ae22836a0eb28489ae66dd56f305d9993c8ebd8a7f77732. Source/reference/output hashes and accounting receipts remain bound in manifests and ledger.

Final interpretation [ACCEPT](../../reviews/portfolio_cone_learning_final_result_accept_20261020T151034Z.md) at15:10:34UTC closes this fixed candidate. No next numerical experiment is selected; see [task/mechanism contract](../../TASK_MECHANISM_CONTRACT.md) and [portfolio reassessment](../REASSESSMENT.md). Remaining authorization persists for justified work.
