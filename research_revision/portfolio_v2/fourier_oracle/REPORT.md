# F4-oracle: constructive coefficient headroom and capacity diagnostic

21 October 2026. Portfolio_v2 F4-oracle, distinct from historical portfolio_v1 F4. Producer24721186 and independent saved-output audit24721601 completed0:0; numerical audit passed. Final independent interpretation ACCEPT: reviews/portfolio_f4_oracle_final_result_accept_20261021T042227Z.{md,json}. F3 remains closed with a FAILED numerical gate; this new experiment does not repair it.

## Frozen question and scope

On64 fixed TRAIN reference posteriors from16 trajectories, how much predictive accuracy can direct coefficient optimization attain beyond the F3 learned compressor, and what changes from six to twelve coefficients? Four arms: amplitude-square/exponential, Fourier degrees3/6. Three fixed starts per input,1000 FP64 Adam steps, four TRAIN query KL plus0.01Hellinger². Final start selected per input by that fixed composite TRAIN objective. No intermediate checkpoint selection, recurrence, held-out trajectory evaluation, extra tuning, or global-optimum assertion.

Protocol SHA256 `bb19d19acb45b1d7d5334089b0746463568def4f8aef858ab0761768e7e03371`; unchanged F3 data `a096bcac3082f839cbe131791546b552bcc62cb669c0a99be30cb7ca1a17c8fa`. Every trajectory contributes origins4,12,20,24; four conditions with four trajectories each. Six additional query plans on these same TRAIN inputs are nonselection query checks, not new test data. Seeds101,211,307 are existing learned anchors; three optimizer starts are NOT independent training replicates.

## Audited results

Mean query KL in nats, lower is better:

| Family | Learned six-coefficient anchor | Direct six coefficients | Direct twelve coefficients | Six nonselection queries, six / twelve coefficients |
|---|---:|---:|---:|---:|
| Amplitude-square | .04895620 | .04797663 | .00755470 | .03194605 / .00501436 |
| Classical exponential | .00327027 | .0000982294 | .000000186687 | .0000920796 / .000000395920 |

Anchors are reevaluated on these TRAIN inputs, so these numbers must not be substituted for F3's recurrent development scores. Frozen material-decrease criterion=max(.001nat,20%comparator KL), with composite objective not worse: amplitude six-coefficient optimization gap FAILS (.00097957<.00979124), amplitude capacity opportunity PASSES (.04042193>.00959533), exponential optimization gap PASSES (.00317204>.001), exponential additional-capacity effect FAILS (.00009804<.001). The latter is a floor/practical-effect result, not evidence that twelve coefficients are worse. All composite guards pass.

The classical six-coefficient result is substantially better than even the twelve-coefficient amplitude result in this reference-input experiment. This is useful negative evidence about this fixed-constant real Fourier amplitude recipe on this process. It is not a theorem comparing all amplitudes/purifications, a trained recurrence comparison, or a practical efficiency result.

## Curves, starts and condition dependence

Projection and jitter starts nearly agree for amplitude: degree3 mean KL .0479766331/.0479766396, degree6 .0075647716/.0075647628. Degree3 projection is already .0479766333 at step500; its mean final gradient norm4.29e-8. Zero starts remain somewhat worse and improve late (.0482992→.0482374 from900→1000 fordegree3). Thus the tested good initializations show little additional local optimization headroom; this does not prove a global minimum or representation lower bound. Degree6 projection/jitter show tiny late numerical fluctuations; final1000 selection remains unchanged.

Exponential projection/jitter still improve from900→1000; degree3 projection KL .00011667→.00010180. Zero starts are much worse: degree3 .00467886 and degree6 .00080239 final. Optimization/initialization matters for the classical representation as well. Equal step counts alone do not establish optimal training fairness. Three-start per-input final selection is disclosed and more privileged than a deployable amortizer.

By condition (noise.15/gap0, .15/gap8, .35/gap0, .35/gap8), amplitude6 means are .0875275,.0820434,.00976193,.0125736; amplitude12 .0154565,.0131373,.00082300,.00080205. Exponential6 means .00009885,.00017199,.00006538,.00005669. The same qualitative ordering holds in all four conditions, but only four independent TRAIN trajectories per condition are present. Exact per-trajectory/per-input arrays and all starts are preserved; no significance claim or independent-window confidence interval is made.

## What this changes

F3 alone left representation, amortization and recurrent input shift entangled. F4 shows a large constructive classical optimization opportunity and a large amplitude bandwidth opportunity, yet little material amplitude6 improvement under this fixed direct optimizer. Combined with F3's immediate-reference-input deficit, recurrent input shift alone is insufficient to explain the amplitude disadvantage. Explanation D (classical exponential model better suited to this task/recipe) has the strongest practical support; B (restricted amplitude bandwidth) is plausible and constructively relevant, but not proved as an optimal limit. C remains unresolved globally. A may contribute in recurrence and has not been causally isolated.

Decision: no further scalar Fourier fitting is prioritized. F3 C1 remains a descriptive training-objective benefit and C2 a failed classical comparison, subject to its failed numerical gate. Do not claim uniquely quantum benefit. Keep amplitude/purification research open for joint correlated beliefs and genuinely different tasks; the next independent dependency is a precisely normalized multi-object belief reference with strong classical controls. There is no current evidence of useful quantum-inspired superiority, natural visual performance, planning benefit or SOTA.

## Integrity, costs and limitations

Profile24720896:61 CPU allocation seconds. Fit24721186:116seconds,97.6843 runnerseconds,peakRSS762488KiB. Audit24721601:12seconds,3.2599 runnerseconds,peakRSS573880KiB. Inclusive stage189CPU seconds=.0525CPUcorehours,zeroGPU. The prior rejected90s package never reached reservation or sbatch; it remains recorded, not silently retried. Stage cap.20CPUh was not a spending target.

Fit arm elapsedseconds: amplitude6 18.1348, amplitude12 19.9869, exponential6 23.4671, exponential12 18.1713. Shared imports/loading/postprocessing make these unsuitable for general inference-speed conclusions. Direct optimization stores per-input/start coefficients and dense256-bin beliefs/query operators; coefficient count is NOT full operational memory. The twelve-coefficient F3 projection remains a separate cheap nonlearned comparator with recurrent KL.0189866 and expanded density/storage costs. F4 direct optimization is not that projection and cannot inherit its runtime.

Independent audit reconstructs all44 checkpoint outputs, starts, learned anchors, zero-padding witnesses, selection and reductions with a separate NumPy readout. Maximum final replay discrepancy9.4369e-16, within frozen atol1e-10/rtol1e-8. It validates saved outputs and curves, not every optimizer update. Main and reviewer checked immutable source/artifact hashes; no original checkpoint was modified. Exact density normalization and six-to-twelve zero-padding equivalence passed. Exact complex arithmetic is absent from these real-amplitude arms; no quantum-computational claim is made.

Artifacts: home runs/portfolio_fourier_oracle_checks_20261021T040417Z_37ae9d09, runs/portfolio_fourier_oracle_fit_20261021T041105Z_12d1f4b9, runs/portfolio_fourier_oracle_audit_20261021T041818Z_96cff7c9; matching scratch directories hold outputs. Fit manifest6edc677609b9b47677433ae4f12ac34054e213e1cad935b307156f3e55364a4d, report2a229bc9ba74762b3065d3960d6f032beb611a78f90107b24806e83a30eba5f7. Audit manifest0f113f003dec45f48d9575bfb43d3863092cd3a622567a04053ca512be1e3924, reportdc4a52fb91e3eda1c30d78983d87550060a09016d247bc7af8746506562c0d94. Dependencies46eabc8e21d5a53cb7252fdcea6e8dbed4b8cf716c6a2a3f8c49987f02c79348. Accounting receipts and exact submission reviews live with the ledger/reviews. All outputs retained.
