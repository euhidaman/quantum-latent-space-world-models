# F3: completed experiment, failed numerical gate, qualified conclusions

21 October 2026. Final independent disposition: [review034816Z](../../reviews/portfolio_f3_final_qualified_disposition_20261021T034816Z.md). This is not a passed numerical validation. Original protocol, outputs and failures are immutable; no repeat training or changed tolerance.

## Evidence and accounting

| Stage | Job | Terminal state | Allocated resources charged |
|---|---|---|---|
| Correctness/profile |24686619|COMPLETED|28CPU seconds|
| Fixed nine-fit producer |24687325|COMPLETED0:0|42GPU +84CPU seconds|
| First independent audit |24718159|FAILED1:0|13CPU seconds|
| Six-route diagnosis |24718806|COMPLETED0:0|82CPU seconds|
| Complete adjudication |24719659|FAILED1:0, allcheckscompleted|56CPU seconds|

Total42GPU seconds and263CPU seconds, including failures. The original fit was not resubmitted. Adjudication verified99checkpoints,162model-array comparisons,90curve records, all data/reference/operator/control checks, initialization/training streams, finalstep selection, summary reductions, frozenC1/C2 decisions and exact saved-score bootstrap. Original numerical gate remains failed:8KL arrays contain61elements above1e-5, maximum1.187954627e-4. Other original checks completed successfully.

Matched FP64NumPy/Torch implementations agree<=3.25e-13. Using the savedroundedbasis or roundedoperators does not remove failure; CPU32also differs fromGPU32. ImmediateKL passes, some owned-recursiveKL fails. The worstcase involves ordinary central probability mass, not only tiny tails. No further tolerance/replay search is justified. Full diagnostic report: [six-route evidence](../fourier_numerics/REPORT.md).

## Scientific observations, with the failed-gate qualification

Lower forecastKL is better. Producer means below are reproduced to much better than1e-5 in aggregate by independentFP64 replay; this does not erase elementwise failure.

| Method | Owned recurrent meanKL | Immediate reference-input meanKL |
|---|---:|---:|
| A_H reconstruction-trained amplitude |.0602014|.0426464|
| A_P prediction-trained amplitude |.0488158|.0324479|
| E_P prediction-trained exponential |.0284842|.00401132|
| Six-coefficient amplitude projection |.0610454|—|
| Twelve-coefficient amplitude projection |.0189866|—|

C1true: A_P improves over A_H by.0113857nat (~18.9%) and amplitude6projection by.0122296nat (~20.0%), with allpairedseed means and the frozencondition safeguard satisfied. This supports task-directed training for this restricted compressor, not a uniquelyquantum advantage.

C2false: A_P is worse than E_P by.0203315nat; everypairedtrainingseed mean is worse. The pairedtrajectory bootstrap interval is[.0081837,.0304585] conditional on these fittedmodels and144developmenttrajectories. It is not uncertainty over allpossibletrainingruns. The amplitude12projection is stronger still and remains in the practicalcomparison.

The following horizon and condition tables are descriptive decompositions of the frozen evaluation, not additional success criteria. The result is heterogeneous, not universal exponential dominance:

| Horizon | A_H | A_P | E_P |
|---|---:|---:|---:|
|1|.140759|.124259|.0552768|
|4|.0288387|.0158900|.0199666|
|8|.0110067|.00629831|.0102093|

A_P is better at the two longerhorizons in this fixedqueryset, while E_P wins the aggregate largely throughshort-horizon accuracy. Transition/sensor smoothing is a plausible explanation for changed query difficulty at longer horizons; its causal role was not experimentally isolated. This is not evidence of better planning. No posthoc reweighting changesC2.

| Noise, observationgap | A_P | E_P |
|---|---:|---:|
|.15,0|.0764564|.0109377|
|.15,8|.0854640|.0693537|
|.35,0|.0176558|.0160046|
|.35,8|.0156868|.0176411|

## Failure decomposition and next question

Initialamplitude ownedKL.0610454→A_P.0488158; initialexponential.106378→.0284842. A_P reference-input error is already much larger than E_P, so mismatch between reference-training and owned inputs cannot alone explain theirrelative gap. E_P has a larger absolute immediate-to-recurrent increase. A_Pcalibrationobjective approximatelyplateaus late, whereas E_Pcontinuesimproving; oneoptimizer plateau is not proof of representation limits. Reconstructionobjective and predictiveobjectives have differentunits/targets and must not be directly ranked as lossvalues.

Best-supported choice among the proposed explanations is **E: capacity, learned-map approximation and optimization are not yet separated**. There is evidence against inputshift as the sole comparative explanation, and evidence that the exponential pipeline fits these particular immediate queries better; neither is a family-wide theorem. Existing idealbandwidthbounds concern restrictions and relaxations, not attainable localoptima.

Selected new question: TRAIN-only directcoefficient optimization atK3/K6 for bothfamilies, with fixedstarts and matchedobjective, to expose constructiveheadroom without anotheramortizer fit. [Separate prospectiveprotocol](../fourier_oracle/PROTOCOL.md). A successfulK3solution demonstrates missedattainable performance; poorlocaloptimization cannot certifycapacityfailure. This diagnostic cannot retroactivelypassF3 or claim deployableworld-modelperformance.

## Actual resource comparison

Learnedmaps have8422parameters/33688FP32weightbytes and6logicalcoefficients/24bytes. Actualimplementationcaches256FP32densityvalues=1024bytes perrecurrentstate, plus3,104,768bytes ofsharedoperators. DeterministicFP64controls cache2048bytes; amplitude12 has12FP64coefficients/96logicalbytes, not96totaloperationalbytes. The strongerprojection uses no learnedNN; its timing was pooled withothercontrols, so no invented individual latencycomparison is reported. GPUproducer runner28.958s, peakCUDA194,908,160bytes; allocated42s includesoverhead. Densegridworkspace, encoder/context iflaterintegrated, and training costs remain partofthecomparison.

These are controlledforecast-compression observations, not calibrateduncertainty, visualgeneralization, planning, orSOTA. V2was an acceptedperceptioninterface dependency only, with centroid outperformingDINO; currentF3doesnot overturnthatresult. The independentjointidentitydirection is advancing through causal/resource design rather than a cosmetic scalar-to-image conversion.

## Reproduction artifacts

Producer: ../../runs/portfolio_fourier_amortization_fit_20261020T185939Z_acadf798 (scratchsamebasename). Originalaudit: ../../runs/portfolio_fourier_amortization_audit_20261021T032008Z_3e545239. Diagnostic: ../../runs/portfolio_fourier_numerics_diagnose_20261021T033633Z_a0c50aa4. Completeadjudication: ../../runs/portfolio_fourier_adjudication_adjudicate_20261021T034418Z_6f7fee14. Each containsimmutablemanifest, logs, allocation/accountingreceipts and compactreport. Rawcheckpoints/predictions stayinapprovedscratch. Allhistoricalnegativefindings preserved.
