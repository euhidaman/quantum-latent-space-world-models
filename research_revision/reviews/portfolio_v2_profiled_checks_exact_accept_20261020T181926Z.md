# V2 instrumented CPU checks retry — exact ACCEPT

UTC: 2026-10-20T18:19:26.880995+00:00
Run: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_visual_interface_checks_profiled_20261020T181832Z_b4456af4`
Manifest SHA256: `c6f3ac3a1f8bda719b253dbf2f0161541391f01ee632c879cc63c272298a2192`
Protocol SHA256: `12b9b687b2cd06d2ac4a3a3c4d81d47983920e3f9fcf808805415f05f3863a1d`

ACCEPT one120s1CPU4GiB checks_profiled submission (0.033333333CPUh, zeroGPU), subject to ordinary fresh preflight, reservation and single submission. This is the one bounded retry following accounted TIMEOUT24684459; no dependent GPU execution is accepted. All21 source hashes and reference/prerequisite records matched, owned scratch output is empty, and live registry task/protocol bindings agree. Failed60CPU seconds remain charged. The complete proposed stage including failure is780CPU seconds under900CPU seconds, and0.066666667GPUh under0.10; future jobs still need actual accounting and independent gates.

Compared with the accepted original snapshot, numerical core/check fixture changes are logging only; thresholds, splits, data, precision, encoder and profile formula remain unchanged. Pre-import entry timestamp and one30-second faulthandler dump now precede numerical imports. Named flushed progress covers imports, data/render, loading/hash/conversion/model construction/strict load, individual forwards, Gram, and external posthash. The100-second runner guard starts after module imports; the120-second scheduler allocation remains the whole-process hard bound. This limitation is observable through the new pre-import diagnostic and is not a scientific relaxation.

No research workload was run by this reviewer. Any second failure blocks dependent execution for diagnosis; an incomplete check cannot become admission merely because diagnostics were emitted. Review actual passed checks/profile and measured runtime before the separate producer package.

One known later-package correction: produce.py currently accepts only report task checks, while this retry will emit checks_profiled. Change that explicit prerequisite assertion before producer freeze and review; it does not execute in this CPU package.

Failure binding inspected: original manifest `c91b86a5eb9eb304642d188b48fd01b38f0e2fddc31102ac507b6474b59b9bb3`; accounting receipt `5fb31434c4aa64686a5ac5e82ba8d823b97e23f60e3005558182d5764c4a71dc`. No old snapshot/result was changed.

Next review: terminal evidence or30minutes after submission while active, parent-triggered; no automatic background monitoring.

Exact source bindings:

- `DESIGN.md`: `f218a0a473ea050541cda2dbad4e16ff515ca08b319f3fe5e24465f28a28c298`
- `PROTOCOL.md`: `12b9b687b2cd06d2ac4a3a3c4d81d47983920e3f9fcf808805415f05f3863a1d`
- `STORAGE.md`: `c8eb80051571b687f9ed5c87beef270f13872657d50ed0ccfa892a38170925ea`
- `adaptive_coordinator.py`: `90647dae34ce23bcaafbb6b089d04b1cf63a7e5c6f9b3fae4676fe6c9406cc70`
- `adaptive_round_contract.py`: `f9df353c045ce61e121db82836f0379cb598ae1f9df40d64e7535e859e9f7bad`
- `approved_routing.py`: `99a321a67ae7445b08e6f515058da40eb3107ec2807950b53bea4e278d8a0833`
- `audit.py`: `942a664564034f412c84959ffacb1bae6c922d4539ae3ae807c68589b992e300`
- `audit_math.py`: `1f2ee63fbd6db63448682d7f99eb998840a959999a4dc8282bfd8b440f6dccc7`
- `budget_scopes.py`: `0f6bb9be33fc874792af77033d8786e00ba102042512cf12244f107c8cb9ecfb`
- `build.py`: `0616b0eccf7d9434845884b4d45b07da9c341c6e621daa8e5881dfbb814dbfd0`
- `checks.py`: `a2e4773dc674797fc1561d537e060fd833e47e433d1b0ac5d3039a5bf8a98e44`
- `core.py`: `e31da56fd5ff804cb86d40c3eaa48c6d9392b600fb65be85bb2243379de8f716`
- `installed_client_evidence.json`: `eb148cee0252ec45b383c6ae504327c3a78051c955599a29db862be9843d3523`
- `job.sh`: `cbcab1e4e1279af8ea69a1d6c4afef7a27d48905e229c1161cc9545a2800ed13`
- `official_wall_source.py`: `b7e1ae48a5d3c63497605d4dd7ed63f1f19dcbdbb44574d227b9e268a39ba463`
- `offline_wall.py`: `f43afe9329e533b5696e23b0c1ebaa61e05937411c669a0db78427c58870aeba`
- `portfolio_contract.py`: `90e10fcdea9ef68d01a6e399e150d0d0647653d654fec8fcf7dec4794fd308f3`
- `produce.py`: `e7d317ffa963d6ee42b7385a5ed1b289362a6ba74b9e983542725c667bcc5840`
- `runtime.py`: `6c0052e2b846d3fc83aad178b2a1f092ad2d22d4ea989f44e36b579b89ac9d08`
- `scheduler_preflight.py`: `1399078929cc583845929eddbc90b51d36f3fb152e1ea56f7edcd76bcabf7446`
- `verify_allocation.py`: `7cdde7707386581cacfd687c1e4cb2d2989564e3aad4ff4f5170b608cf1d3f49`
