# F3 material source review — ACCEPT

UTC: 2026-10-20T18:50:41.582929+00:00
Scope: corrected source and prospective protocol only; no frozen package or submission acceptance. No numerical workload executed by reviewer.

## Resolved corrections

The corrected auditor explicitly checks operator/query/reference shapes and FP64 dtypes before arithmetic, checks uniform-result shapes and dtypes, and prevents the remaining broadcasting acceptance gap. Every saved model/control density, forecast, TV, Hellinger and immediate-input metric is replayed within the frozen tolerances. Saved score arrays must equal their detailed saved KL reductions before the paired bootstrap is used. Independently reduced C1/C2 comparisons include condition safeguards and model-seed effects, with Boolean agreement required.

Seed-defined initial tensors, paired1000x128 streams, all9models/99checkpoints/90curve records, parameter and recurrent-array counts are checked. Nested checks-manifest and owned scratch data bindings are verified before use. Pre-write300MiB guards and actual-size checks preserve bounded artifacts. Named diagnostic phases precede correctness assertions.

The CPU admission fixture now measures complete producer evaluation including immediate reference-input outputs, a distinct NumPy audit path, calibration/checkpoint events, serialization and bootstrap. Fixed event counts, separate2x margins and overhead allowances support a conditional resource gate; actual measured admission must pass before any fit is submitted. It is a CPU surrogate, not evidence of H100 throughput or guaranteed allocation completion.

## Scientific interpretation and limits

Own-prior recurrence, t0 assimilation, exogenous masks and causal query construction remain consistent. Teacher-input compression and accumulated recurrent errors are separately retained. A_H/A_P provide the intended objective comparison; E_P remains a different density and optimization geometry. C2 can support only the frozen pipeline comparison. The actual cached density is1024bytes per learned trajectory, distinct from24logical coefficient bytes, with shared operators/network storage additional.

FP64 NumPy reconstruction uses regenerated mathematical basis values while the trained model stores FP32 basis values. Frozen state/forecast1e-4, KL1e-5 and deterministic-control/reference1e-10 tolerances remain mandatory; decision-boundary disagreement blocks interpretation. Bootstrap recomputation uses the same bootstrap routine on independently verified saved scores, not an independent bootstrap implementation. No optimizer replay or visual-world-model result is implied.

Primary Pfaff–Li–Hanebeck2021 author manuscript already describes neural image likelihoods and square-root Fourier filtering (https://isas.iar.kit.edu/pdf/Fusion21_Pfaff.pdf). This limits first-integration claims, but does not veto the proposed future-supervised belief-compression adaptation. No family-level conclusion follows from one recipe.

## Next gate

Freeze an immutable CPU checks package and obtain exact manifest acceptance. Only passed checks/profile and a separately accepted dependent fit package may admit fitting. No scientific threshold, spending ceiling or download authority is enlarged by this review.

## Stable source hashes

- `PROTOCOL.md`: `b247a8c367e7d9ec69df3927ce7f945ef98ac447b6b0840e4282793beeb32ae5`
- `process.py`: `1a3d7b36cdc06ebdf4c71142e51b9043d295a4baa4421dbe37d96142bd37570c`
- `models.py`: `0300a201ff70bb434508c6550e5bb4c11aafedb395cf6320caf25d1cee6ba6b7`
- `checks.py`: `641e452ee2547e5d924081f49e53a42cc3947e257ffa2df4d2b3ee60bc925fbe`
- `fit.py`: `ce405da90fb6ad4f5b39c2c9bfaab2e9c917a6fbdebeda94a70be4815725a9f7`
- `audit.py`: `ef59bab421142c4aec54d053e9a47ff0cfe722b6f5b87c28b574190cf85a87a9`
- `runtime.py`: `ed26632493f57187c9a4c6a2600dc2ca9a4f30b92b7450cf806685b4af96bb6f`
- `build.py`: `717fa7b86d29eb81115461ccee84790bf4400bba2465167fc19345aa0a6ed9ac`
