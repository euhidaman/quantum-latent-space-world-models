# F3 producer audit-readiness review

UTC: 2026-10-21T03:25:01.547649+00:00

**Verdict: ACCEPT — producer integrity and readiness for independent audit only.** C1/C2 scientific acceptance remains pending the independent audit.

## Bound evidence

- Producer: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_fourier_amortization_fit_20261020T185939Z_acadf798`; manifest SHA256 `0ca532b0ba508cac2c55ce66dff0983340c6ef726d77ae7b83b362baecd31432`.
- Report SHA256 `0d4604892740dd21817e3c3db984ec02726f46d1c60cb66134db9b045e92d539`.
- Job 24687325: archived sacct COMPLETED, exit 0:0, 42 allocated seconds, owner euhid, rrg-lajoiepy_gpu/gpubase_bygpu_b1, one H100, two CPUs, 16 GiB, one node. Allocation receipt binds the exact job and manifest. Accounting charges 42 GPU-seconds and 84 CPU-seconds, with no retained reservation.
- Independently checked all 22 source hashes and all 102 declared output hashes. There are exactly 99 tensor checkpoints: three arms × three seeds × (initial plus ten checkpoints at steps 100–1000). The nine model identities and 90 finite recorded training/calibration/gradient entries match the frozen contract; paired batch-stream hashes agree across arms per seed. Logs record normal completion.

## Evidence boundary

The producer reports 28.958 s runtime, 224,609,467 output bytes, 8,422 parameters per arm and all nine fixed 1,000-update fits. I inspected files, metadata, compact records and hashes; I did not execute inference or deserialize/recompute tensor metrics. Hash identity establishes preservation, not numerical correctness. The independent NumPy audit is required to verify saved states, forecasts, immediate and recurrent metrics, initializations and C1/C2 reductions.

Producer means A_H 0.0602014, A_P 0.0488158 and E_P 0.0284842, with provisional C1 true/C2 false, are recorded assertions at this gate. No quantum, superiority, broad representation or input-shift causal conclusion is accepted here.

Global accounting is 0.431111111 GPU-hours and 2.040555556 CPU-hours spent; unreserved balance 3.568888889 / 9.959444444, respectively. Next action: the exact independent audit below. Next substantive review: its terminal result, or 30 minutes after submission if active.
