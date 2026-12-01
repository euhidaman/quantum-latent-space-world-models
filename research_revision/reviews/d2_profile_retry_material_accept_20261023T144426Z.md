# ACCEPT — D2 CUDA RNG correction and retry task material

UTC: 2026-10-23T14:44:26.949937+00:00. Acceptance is limited to the exact corrected source map below and preparation of one profile_retry1 package under the existing accepted correction plan. No numerical result, full-fit admission or executable submission is accepted here.

I compared current sources with `archive/d2_profile_schema_correction_20261023T143831Z/portfolio_v2/multiscale_memory/`. Exactly three Python files changed: checkpoint_validation.py,build.py,runtime.py. All17 modules parse; all19 current source-manifest entries rehash correctly. SOURCE_MANIFEST SHA256 is `cb4ee47fafc9181936723a98ad9dc495d615c57fc7253548046afcb4e2f84846`. Frozen protocol remains `09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d`. Model, data, independent numerics, learning, metrics, fit, profile workload and audit algorithms are unchanged. Manifest metadata correctly preserves the original material acceptance and exact correction-plan binding.

The CUDA schema now requires exactly one CPU uint8 vector of shape(16,), exact little-endian seed bytes and offset0, appropriate for this pinned deterministic recipe. Existing CPU/NumPy/optimizer/initial-state equality guards remain intact. When CUDA is available inside the allocated retry, an isolated freshly seeded CUDA Generator confirms the representation against the installed implementation; this does not consume or replace the model's default RNG. It is additional provenance validation, not a relaxed numerical tolerance or altered scientific threshold.

I executed only the lightweight saved-checkpoint metadata regression with CUDA hidden, one CPU thread and bytecode writes disabled. All three tests passed (0.094s test body): valid saved state and initial equality; eight malformed CUDA cases covering count,length,rank,dtype,seed,offset; and preserved NumPy/CPU/optimizer/initial guards. No model replay, data generation or training ran, and CUDA remained uninitialized. Test SHA256 is `af237e38fb8878d2147e2fc10d4b58fd2baef392d038f760f4206a61f3c800ec`. The GPU-specific fresh-generator assertion remains an allocated-run check; this CPU test does not claim to have executed it.

The builder uses distinct manifest task=profile_retry1, preserving ledger/report identity while selecting the unchanged profile entrypoint and profile resource/target semantics. It requires the exact accepted plan registered in the same milestone, permitted task, original job24851617 accounted FAILED1:0, correct failed-report hash, no existing retry task, all original failure evidence hashes and the same request as the accepted plan. Runtime verifies retry evidence at start/end within owned roots. A later fit may take a passed profile_retry1 predecessor through normalized phase validation while preserving its full manifest/report/allocation/accounting bindings and retry lineage. No original failed job is relabeled or reused.

Shared adaptive_coordinator.py and portfolio_contract.py hashes remain90647dae34ce23bcaafbb6b089d04b1cf63a7e5c6f9b3fae4676fe6c9406cc70 and90e10fcdea9ef68d01a6e399e150d0d0647653d654fec8fcf7dec4794fd308f3. Their duplicate-task, uncertainty, reservation, concurrency and exact-review guards remain unchanged. Stage registration has not yet added the retry task; this is an explicit preparation prerequisite, not a submission permission. Parent may add exactly profile_retry1 to the existing frozen milestone under the existing locked workflow, retain previous failure/costs and accepted checks, bind this material review, then build a fresh package for separate exact review. Do not rerun register.py, add an open-ended retry branch or reset any budget.

The accepted plan remains one300s1H100/2CPU16GiB retry, within existing scoped/global budgets and closure allowance. All scientific counts, tolerances, admission margins and stage ceilings remain fixed. Original partials do not admit fitting or establish benefit. No additional retry or numerical job is accepted by this material review. D1 remains closed. Reviewer writes are confined to reviews/.

## Exact source map

- `AUTHORIZATION_ADDENDUM.md`: `63779f1272480f8eea523893085d1a8bb37cc5a898520025fbb2333017eee620`
- `PROTOCOL.md`: `09ef7392d3fab74a9adf335300c1e0c49ddaed8ff95ef245751bae0ba301ec4d`
- `audit.py`: `3095d28fb716158226abfc4d4f3a5d18e2d44c9e429be0ed8aaea94c599408dd`
- `audit_schema.py`: `b2f52503c870a226d4f6aec2aaa3095e6db0528e1efef8333ce6faea513f883a`
- `build.py`: `07fefa6b240a6affb939327b416f41fe183e33ef056ad44d669ad9bdf1d2681b`
- `check_evidence.py`: `f0e10a2c5814aba420b3bd73a398df415ef17a01ae7e731e38004bb6750a8e45`
- `checkpoint_validation.py`: `ef66f963d842d49d0289c16b89fbd60091e0857dfeb8a4b187e3b12a6c5ac344`
- `checks.py`: `4601a5f510b8304dd85a4b026e937896cb3b19ac5682a87d4f833fe63ea9e89e`
- `data.py`: `0b3069d38609766be1727f3a43c002814cecad6eeb23a145709bba3323364d40`
- `fit.py`: `f2c5f8b2c605882f3ac4a995ce228c0b3b16af6168c6dea08e8738d209aa3001`
- `independent.py`: `e3c917468d48bb29e4a1d80271fc081a10f6e9e25f1967e10c526aa53b9b56cd`
- `learning.py`: `7135672e25f78d67e4f91f7ab90c6c71a4d0571de1a376f8da0bc1c62283b190`
- `metrics.py`: `1aa9aec2e558d316aef33e178aae18cce24c93a54cef910d0382b4aee8deca08`
- `model.py`: `bc98862e4d0db151e363597ff89bec5e4b0dcbc47df5a646ca41190148d0f071`
- `profile_study.py`: `e88f25808bef682bcdc805c36a468184cb25797e72d0ea1566d4726b526a782d`
- `profile_worker.py`: `9e1fb25f72552fc79cf93d5cff30ac90adf8b05ae42d9956bab28b58cd288763`
- `register.py`: `12b14d87e9c4af6d556d853a0282d90b0f05565d84e235ce4b96791a85f8f676`
- `runtime.py`: `1ae05bccc4792d542e31281aa540e3c5e3589a6f6e67c791a1c3364f7cfaa709`
- `workload_profile.py`: `3dfb80ed91295a8eca709fd7c1f6a1d202090e17eb7c58d6b1feb296d3e90eea`
