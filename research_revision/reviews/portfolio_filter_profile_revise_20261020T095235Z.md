# F1 exact correctness/profile — REVISE

UTC:2026-10-20T09:52:35.510472+00:00

Run `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_filter_profile_20261020T095128Z_b40c8ee8`; manifest `26e288901f91fef6cf0d580cd57328c0e8faa548cb428b46e09c91bbd88629b3`. All15 source hashes matched. models `8db9eb1cb8992bc0f9f124050c8e6123ec6fbed75d98dff72c271617f1d438bd`, profile `d7e1fe5e4fa3636244233005dfe40d7c9bc68dfb9a7b202af2b12c20862b7492`, audit `4e6e0c8fb1a973ad0a2d39263f646c8ecae68534101468bc23bcf7ec664d3d9c`.

Blocking execution issue: local `profile.py` shadows Python's standard `profile` module via script-directory/PYTHONPATH precedence. `cProfile` expects that module's run/runctx/_Utils; PyTorch optimizer/dynamo import paths can encounter this collision. Rename to `profile_filter.py`, update audit import/job/build/manifest, preserve this unsubmitted snapshot. Do not spend a GPU diagnostic on avoidable import ambiguity.

## Scientific/code findings

The Gram-Cholesky completeness parameterization and initial normalized factor state are mathematically valid for full rank. Generator/action/emission order,8-state quotient and uniform initial law agree. Classical9joint instrument is capable expanded control; Classical4is smaller; GRU8uses the same visible history but a different parameterization. Predict-before-update, missing-outcome marginalization, exact real block half-trace likelihood check, causal/masked perturbations, finite-difference gradient and classical Kraus lift are meaningful gates. All-target masked-history predictive NLL is correctly distinguished from observed-sequence likelihood. No jitter or hidden floor modifies probabilities.

CPU algebra runs before GPU profiling in the same costed allocation; this is a justified combined correctness/profile, not permission for scientific training before correctness. Fourarms×25updates,20timedafter5warmup,one seed,3×3density/9state/GRU8,request180s1H1002CPU8GiB=.05GPUh/.10CPUh fits inclusive.10/.25cap.110sloop stop is a bounded safety check, not a precise total-runtime guarantee. Saved initial/final weights and predictions permit later replay. No external data or model needed; hidden generator state enters oracle/audit only.

Dependent audit draft independently enumerates quotient oracle and replays shared model definitions. Before its own acceptance, enforce exact fourarm/artifact sets, shapes/seeds/mask and generator reproducibility,25loss/gradient counts/20timings, matching recorded first loss and saved outcomes, and all target allocation bindings. Current loops would accept missing arms if a report omitted them, so producerstatus alone cannot establish allarmcompletion. Strengthen this before final dependent audit; it need not change scientific profiling code. Model replay is integrity, not independent HQMM implementation. Retain original1e-9crossbackend tolerance failures if any.

No correctness/performance measurements claimed yet. Supporting synthetic profile does not establish filtering efficacy, visual competence or quantum novelty. Highest next action is the minimal filename correction then exact re-review; no GPU submission sidecar issued.
