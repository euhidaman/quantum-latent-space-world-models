# F4 material corrections: final provenance delta

UTC: 2026-10-21T04:00:07.315175+00:00

**Verdict: REVISE one remaining provenance guard before binding material acceptance.**

The five prior material requirements are now satisfied: complete independent schema and exactNPZ sets; actual100-step postprocessing plus independent audit profiling with scaled full-work admission; guarded no-overwrite checkpoint writes; end-of-checks anchor/data rehash; and tie/paired-row/embedding correctness exercises. Profile uses real two-stage outputs rather than fabricated1000-step results. The scientific contract remains unchanged.

Remaining narrow correction: `core.load` reads the nested F3checks manifest without checking its recorded digest/path. Verify resolved authorized-home path and SHA against `am['target']['manifest']` before JSON parsing, and require the resulting data path inside authorized scratch before hashing/opening it. Existing exact data SHA remains required. This closes provenance and authorized-path validation; no extra experiment or numerical test is requested.

Also correct audit's returned scope string to4*count checkpoints: profilechecks8, fullaudit44. Its numeric checkpoint_count already reflects actual work.

Bound current hashes: core `4655b4fde2399217b1c0f922f688dc506df94861e5065c19400c340644d700ab`, checks `b28d5a4b5d0f34515f70ceb6b058a8ff52533fa56fc016d9d1769e96d2431264`, audit `2988b417fe10476320a6565f77d106ae7ebaedd874765cab49501295266440c4`, fit `5af6a1ab91ec30888768795033869a32009b38cd9923a8b070d2fa63609ffe61`. Next: inspect this delta, bind material acceptance, then exact profile package review.
