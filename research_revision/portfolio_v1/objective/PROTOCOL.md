# F9 v1 — training-history/objective contrast before density comparison

Frozen after F8finalreview135207Z, before execution. Question: does supplying all already-available past training outputs to the same C9Adam predictor resolve the masked-development competence failure? Alternative: EM optimization/count-boundary effects or their interactions with objective remain unresolved; a failed contrast would not prove them necessary. This changes only training visibility/objective within a paired CPU experiment; it is not a quantum comparison or a causal decomposition of every F8change.

## Fixed arms, data and fitting

Two training modes, masked and full; same classical9model source, exact three F2initial state dicts, seeds17/29/43,2000updates, Adam.003(defaultbetas.9/.999,eps1e-8,no weightdecay),clipnorm1,FP64,oneCPU/thread. Identical per-seed batch32indices generated with seed+100000 and verified against F4's saved2000rows. No seed/checkpoint selection. Masked training uses originalvisibilityt8..15missing; full training sets only the visibility tensor to true. Both already receive every current training outcome as a target; model remains strictly causal and predicts before current label assimilation. No hidden state/oracle enters fitting. Evaluation remains the original128trajectory masked development set for both arms.

Run both CPU modes from the same saved initials. CPUmasked is a necessary matched control, not a duplicate queued job or a claim that short CPU/GPU checks prove2000update identity. Compare its saved finalparameters/predictions/losses to F4GPU; report maxerrors and a prospective absolute1e-8 platform-divergence flag, triggered if any maximum absolute weight, prediction or loss-trace discrepancy exceeds it. This flag restricts cross-platform historical comparisons, not the within-CPU paired contrast; do not stop/drop its seed or change thresholds if raised.

Save exact initialweights,2000batchstreams, step500andfinal checkpoints including Adam/RNGstate, all loss/gradient/time traces and finalpredictions. Evaluate finaltraining NLL under both visibility conventions for both finalmodels, labeled different conditioning problems. No adaptive fitting, earlystopping, tuning or automaticretry. Stop on nonfinite values, invalid probabilities/source/batch alignment, or runner150seconds; preserve completed/partial evidence. Producer180seconds1CPU8GiB.

## Checks, metrics and decisions

Before fitting verify sources/data/initials, identical initial masked predictions across modes, finite gradients, masked-label invariance and causal prefixes. Cross-check final probability normalizations, same masking/prefix invariance, action-neutral responses and initial/final two-history memory probe. No future observations enter evaluation rollout.

Primary: paired full-minus-masked mean oracleKL overt4..23, reported perseed and pertrajectory with conditional trajectorybootstrap500resamplesseed91003; retain all128trajectories and three seeds. Frozen full-arm competence: median≤.1,median≤.75×uniform,eachseedbelowuniform. Secondary material objective-effect screen: each pairedseed improves primaryKL by≥.01. Report masked competence too, parity/withinKL,perhorizonKL/NLL/Brier,missing/return errors,trainingcurves/runtime/RSS and parameter/state counts (unchangedC9).

Interpretation: if full training passes competence and improves allseeds, objective/history access suffices under this specified Adam contract; it does not prove EM adds nothing or establish quantum usefulness. If not, do not change rates, initialization or duration to force a pass. F8EM remains a competent practical baseline. Review the remaining optimization/boundary confound before any density comparison. No automatic optimizer sweep or newdensity scaling.

Dependent60seconds1CPU8GiB audit independently replays allsix finalcheckpoints, recalculates oracle/scores/criteria and checks exact artifactsets,initials/batches,optimizersteps/settings,finite traces,initial/final interfaces,finaltraining losses and F4CPU/GPUdifferences. Audit source is frozen before producerresults. Originalstrictlypositive softmax ensures finite probabilities mathematically; numerical nonfinite/support failure stops execution with preserved evidence, no smoothing.

## Resources and scope

Producer180s+audit60s=0GPUh/.066666667CPUh requested; inclusivecap0/.10 includingfailures/retries. F6measured≈8.34ms per C9batch32step predicts≈100seconds for12000updates; request180s includes environment,checks,serialization,evaluation. Protect globalclosure allowance. Allpreparation/modelnumerics throughSlurm; loginchecksstaticonly. Existing approved data,environment,routing,immutablepackages,atomiccoordinator and review gates. No new model/data download, protectedtest,visual/planning/SOTAclaim.
