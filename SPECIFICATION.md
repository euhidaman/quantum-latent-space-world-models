# Definition and provenance of the new experiment

## Source boundary

The four read-only files in `specs/` were extracted locally from the already available Git bundle at commit `a613f0dc8d4d668cd53c3cabb2b9fc254dee95ed`. `specs/PROVENANCE.json` records their SHA-256 values and original paths. Only research specifications were copied, not Fir implementation code, trained checkpoints, scientific result files or data. Existing registered designs and migration files were not changed to define this experiment.

## Implemented mathematics

| Component | Exact local source | Implementation boundary |
|---|---|---|
| Purification X as a contraction of local tensors; rho=XX-dagger / squared Frobenius norm | specs/05_mathematical_formulation.md:41–42 | Exactly two sites; dense X and its diagonal probability table. General local auxiliary dimension and real/complex tensors are correctness-tested. Training uses real chi=2, kappa=1 only. |
| Real PSC special case (Born chain) | specs/22_stage0_experiment_design.md:269 | PSCr-2-1, no claim that this demonstrates mixedness or complex-coherence benefit. |
| Nonnegative classical TT with raw entries squared and exact normalization | specs/22_stage0_experiment_design.md:267; Revision at :544 | Two nonnegative cores, same two slots/d=17 and bond=2 as PSCr. |
| Independent categoricals and dense joint table | specs/22_stage0_experiment_design.md:263–264 | Minimal anchored logits: 32 and 288 trainable real scalars. |
| d=17, label 16 means absent | specs/22_stage0_experiment_design.md:228; specs/05_mathematical_formulation.md:44 | Fixed identities and externally supplied categorical labels; unseen is not silently mapped to absent. |
| Exact anti-correlation fixture P(01)=P(10)=1/2 | specs/08_stage0_falsification_protocols.md:34 | Deterministic public correctness fixture. Does not define the distribution of a user dataset. |
| Toy doorway union event, loss 4 and detour 3.5 | specs/08_stage0_falsification_protocols.md:46 | Analytic fixture test only; not a real-world risk model. |
| Exact float64 mechanics and local likelihood updates | specs/22_stage0_experiment_design.md:208–211 (T0.B1–B4) | Borrowed 1e-12 tolerance for the implemented tiny mechanics, not a claim to pass all registered T0 tests. |
| Joint evaluation NLL with uniform-mixture floors 1e-6, 1e-4, 1e-8 | specs/22_stage0_experiment_design.md:183 | Report all three on development validation; no test/holdout score. |
| TV, forbidden mass, coverage | specs/22_stage0_experiment_design.md:185–187 | Analytic fixture only. Unobserved user-data label pairs are not inferred to be forbidden. |
| Mean unsmoothed training NLL, Adam, clipping 1.0, cosine to lr/1000 | specs/22_stage0_experiment_design.md:167 | Same optimizer rule for every arm; fail visibly on nonfinite loss/gradient instead of silently scoring a partial fit. |
| Product-of-training-marginals initialization, eta=1e-6, calibrated raw Gaussian noise | specs/22_stage0_experiment_design.md:171; later initialization amendment :770 | Shared data, two fresh seeds 0/1, target TV=1e-2 and the documented +/-20% calibration window. No Fir selected-LR files are imported. |

See the numbered files themselves for the literal equations. A zero-normalization input fails explicitly. No PSD repair, arbitrary likelihood floor in the model, fallback probability formula, inferred observation model or undocumented scoring statistic is inserted.

## Prospectively chosen engineering scope

The NEW experiment is deliberately not the full original programme. It has two slots, four arms, seeds 0 and 1, 4,096 training and 4,096 development-validation samples, batch 256, 2,000 steps per arm/seed, and initial learning rate 0.01. It uses the final state, with validation diagnostic logs every 250 steps and no model/hyperparameter selection. Fixed-data epochs are shuffled with the same seed for all arms; output hashes verify that each arm consumed the identical label sequence at a given seed.

The 2,000-step cap, this four-arm choice, small fixed dataset, final-state reporting and fixed learning rate are explicit engineering choices for the new validation; they are not represented as the current registered 10,000-step protocol or its LR-selection/analysis procedure. No original seed, cell, arm, design or budget was removed or changed. No new scientific pass threshold, confidence interval, statistical test or sample-efficiency claim is defined. Optimizer completion and existing mechanics tests are implementation checks only.

The model API deliberately stops at a two-slot joint table. No temporal dynamics, observation encoder, association method, continuous-to-discrete binning, long-chain stabilization, truncation algorithm, image adapter, DINO-WM checkpoint or planner for real data is implemented. Those require additional supplied specifications. CPU tests include the written local Bayes identity and a complex-purification dense reference as correctness controls, not trained arms.

## Interpretive limits

Results can show whether this code executes, preserves probability laws and fits supplied development labels at this small budget. They cannot establish superiority, asymptotic efficiency, calibration in deployment, the need for quantum structure, the original Stage 0 verdicts, or equivalence with Fir. In particular the analytic fixture is also exactly representable by the classical TT and table.
