# ACCEPT — J4 NPZ loading efficiency delta

UTC: 2026-10-21T04:53:26.196194+00:00

Material source review only; no numerical execution or submission. Supplements j4_material_accept_20261021T044958Z.md.

Evaluator and auditor now materialize each n-specific NPZ into a plain dictionary once and close the archive before posterior loops. Existing arrays, ordering, shapes, dtypes and all comparisons are preserved; schema identity uses dictionary keys and retained-byte accounting iterates those arrays. This removes repeated NPZ member decoding from inner loops. Accepted source sizes and the 100 MiB output guard support the requested 4 GiB envelope; loading remains distinct from component compression/query timing. No scientific gate or protocol changed.

- PROTOCOL.md: `d14abda7fdf3714606bcb655bd2b31756a2df282479fbf440db4d06a6a9fd827`
- core.py: `09aedf7dec3dc53547bc5fbc7bdf3569ba9e2689a5e218412008bdb7e1949e63`
- evaluate.py: `5d3215d7d316e99640340dcf23b5a544d4bed5435daf5459b62770c8a3365bb3`
- audit.py: `14193fc4e409b71ee66f8922355404e0b6927699e477dc42f844104dfe72e592`

Next action: freeze and request exact evaluator-package review. No additional experiment recommended.
