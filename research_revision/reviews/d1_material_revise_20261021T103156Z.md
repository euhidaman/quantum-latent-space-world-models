# REVISE — D1 material implementation before registration/freeze

UTC: 2026-10-21T10:31:56.120948+00:00
Scope: source inspection only, all13Python modules plus accepted protocol; no imports, numerical execution or job. Design acceptance remains valid. The corrections below concern the promised evidence and guards, not additional arms or scientific settings.

## Core implementation assessment

The realified signed-Pauli update matches exp(-i thetaP), the39observables match the declared singles/nearest-neighbor products, and the independent complex NumPy rollout constructs the same operators separately. The Cayley sign/order and NumPy GRU gate equations agree with the Torch paths. Encoder/decoder construction occurs before core-specific initialization; Q-local rows share the Q-edge prefix. Action-window indices use global held-action blocks correctly. Own-prediction ridge and physical constant-velocity equations follow the design. These are static findings, not numerical validation.

## Required corrections

### 1. Audit the exact experiment, not just counts

`auditor.audit` accepts any20unique tags with arm membership and a final-dependent step count. Freeze and enforce the exact8pilot tuples (arm,81101,lr,1024,final=false) and12final tuples (arm,81901..03,selectedlr,4096,final=true), canonical tags, all curves/records/prediction/file keysets, and strict types. Verify all244checkpoint identities with exact model/buffer keys, shapes and dtypes; all11data.npz fields and prediction schemas must be checked before arithmetic. Validate mean/scale, ridge spectrum, finite scalar JSON values and positive scales. Tensor finiteness alone does not cover Python/NumPy values in optimizer/RNG/metadata.

Step0 currently contains a `pass`, followed only by cross-arm equality for one pilotLR. Regenerate each declared seed and validate complete initial state, both pilotLR initializations, shared buffers and Q-local rows. Verify final and intermediate optimizer parameter mapping, moment shapes/finiteness, Adam step counters and frozen hyperparameters. Reconstruct paired sample streams from seed/update counts and compare saved RNG progression or saved indices/digests; currently sample pairing is implemented but not audited. Verify the20final checkpoint LRs actually match selection. These checks need no optimizer-trajectory reproduction.

### 2. Retain and independently verify the promised metrics

`fit.run` discards returned training loss/gradient norm; curves only contain calibration. Save finite training loss/gradient evidence for each declared reporting interval (and exact step provenance), with explicit initialization semantics. Add the promised native q/p errors, safe ratio summaries or explicit undefined flags, and independently verify them. Auditor must verify all summary fields, including primary_by_arm, contrast means and seed differences, full H0 keyset and selection.pilots values, not only bootstrap endpoints/gate booleans.

Selection was performed on saved FP32 calibration scores, whereas the auditor currently selects from NumPy FP64 replay scores. Verify the prescribed selection from validated saved scores/inputs and retain independent replay parity separately; do not silently redefine the tie rule using a different arithmetic route. The same distinction applies to threshold decisions. Any genuine unresolved parity/decision conflict must remain a failed or explicitly qualified audit, not be hidden by aggregate agreement.

### 3. Persist diagnostics before failing

`auditor.compare` records maxima in memory and calls `diagnostic(result)` only at the very end. A later schema/selection/decision assertion can lose earlier parity failures; most correctness checks also assert before writing diagnostics. Use bounded flush/fsync progress records per numerical comparison and major checkpoint/correctness stage, including shape, maximum error, thresholds, failing coordinates and context. Preserve original failure even if diagnostic capture or storage fails. Runtime currently calls storage() in finally, which can mask the original exception and prevent any report when over budget. Reserve failure-report space and make the failure path robust. Do not repeat the prior first-failure-without-component-evidence pattern.

### 4. Complete workload and storage admission

The profile formulas have the correct14336updates/arm and61checkpoints/arm, but do not measure the full declared paths. Missing measured components include prediction NPZ writes/reads, data NPZ writes, all calibration metric reductions, records/selection/curve/summary serialization and parsing, complete audit metric reductions/metadata validation, and the audit's extra16initial-checkpoint reloads. `checks.py` saves a checkpoint labeledstep32 after only one optimizer step; give it truthful metadata and profile the exact validators on valid fixtures. NumPy zero-action replay is costed, but fit zero-trajectory generation/cheap-control postprocessing and source/output posthash passes also require explicit counts.

Prefer profiling the same complete work helpers used by fit/audit, with truthful reduced-size metadata and fixed extrapolation, rather than separate surrogates that omit work. Preserve 2x margins and declared ceilings; measure full unique-output/metadata bytes, file counts and hash costs. The30MiB storage slack is not a documented derivation for all data/predictions/JSON; derive a conservative bound before admission. Add pre-write/exclusive path and storage checks for torch.save/np.savez, not only storage() after writing a checkpoint. Every failed/profile output counts.

### 5. Restore full target provenance and protected-resource guards

`runtime.target` hashes allocation/accounting files but does not parse their terminal owner/account/route/elapsed/CPU/GPU/memory/node/exit semantics or allocation job/manifest binding. Builder likewise accepts terminal ledger status without those checks. Reuse the previously reviewed target-binding pattern: owned resolved home/scratch roots, task/milestone/job/run identity, exact manifest and request, accounted terminal receipt plus allocation status, then all source/output hashes. Recheck target output hashes after work, not only the four reference files in verify(). Check ROOT ownership as well as OUT. Preserve source/protocol equality across stages.

`build.py`'s combined fit+audit affordability check omits the explicitly protected global closure allowance, and registration does not bind the source review beyond an ACCEPT heading. Ensure full remaining programme plus closure is covered using the existing budget helpers and exact stage/source/protocol review bindings. Coordinator checks at each submission are necessary but do not replace reserving/protecting the future audit envelope at fit admission. No code should bypass the standing coordinator/preflight pathway.

### 6. Align correctness evidence and reporting scope

Add explicit Pauli/gate-unitarity checks and native-to-normalized target consistency as promised; current four-step NumPy forward agreement does not independently enumerate every gate invariant. Preserve finite/zero-latent checks before readout arithmetic. Initial operator/retention diagnostics are useful, but single-seed profile evidence must be labeled as such. No claimed phase/locality/physical-energy advantage follows from passing these engineering checks.

## Next action

Correct the above evidence/guard omissions, refresh a stable source manifest and request material re-review before registration or an exact CPU-check package. Keep the accepted scientific recipe and all four learned arms unchanged; no extra experiment or outcome-based tolerance revision is requested.

## Reviewed hashes

- audit.py: `095c79484c6cf418deeb72b36586eaaae9ce972dbf5f016e069096e77b11d742`
- auditor.py: `60e72a0c8bfd49aa1a5efe8185ffe7a9304552a340961632cbc76404ff62d64b`
- build.py: `ac05f168dd666ba9457badf6114f816600eb253ca6e3ae7e1761f6c729b5faf8`
- checks.py: `110ae480345c11f0f5724b8ae2f0c5a2287241390366a0c2afb3abe5e98515ed`
- data.py: `068b3cd719c3b354a185d7eade4c4df184de4065c674b02c407a5ffdf350f869`
- fit.py: `92662c8f98f6609754d866ca4ee08a75ae533e4f696fbaffdaea6a30e3e2f6a0`
- independent.py: `5666d6eb2df623cdb63db48e3c1095b5bbb886c8d3936fb313fee3573c9bb761`
- learning.py: `bd434b8e84f0bb71cb966d18b8fd7bc416a463f2968d852664cef206dc76f9c7`
- metrics.py: `c9d363aee51090890b925906ed88ac1f0f52fe5d03090889b1140948ab80fae6`
- model.py: `adc72be47de8c0a27888287a20c04db49cfeabbba60a207d33e84c2df32f078e`
- profile.py: `b0baebb776b9ffc6aedeb4ff287b89452d73a81daf8c8d351479c56fec0c191c`
- register.py: `3842ecb4d985df1d03ff09cd2053ab5aeb7aff62d91e941811af521eaf89bfec`
- runtime.py: `8d1ffb0eba078d5296c73a60f5ef984c1f19839f7a80c21a96109590f2537ba2`
- PROTOCOL.md: `12f4e65e4a5b54ae83127854f32663a8cb8a798d56782c2862ebb67d172fdd6c`
