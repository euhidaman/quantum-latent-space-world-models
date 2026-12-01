> Historical completed diagnostic report. The original failed gates and costs below are preserved. Latest adaptive authorization supersedes its stop/separate-permission wording; subsequent head diagnosis and Round1 are recorded in RESULTS.md and STATUS.md. This does not retroactively pass any gate or reset spending.

# Main-track failure diagnostic — verified execution; competence gates failed

GPU job **24643953** completed successfully,147allocatedseconds on1H100/2CPUs. CPU correctness24643511 passed; saved-tensor verification job24644263 passed and is accounted(66seconds). Frozen protocol/config/source hashes: [GPU manifest](runs/maintrack_gpu_20261020T060751Z_3ce7131d/manifest.json). No new purified training occurred. All old results/checkpoints remain unchanged.

## Frozen gate outcomes

|Gate|Observed result|Prespecified requirement|Verdict|
|---|---|---|---|
|Old H0 reconstruction,2000updates/seed|Feature error/target energy0.18372,0.18269; proprio0.000632,0.000126|Both endpoints≤0.01, both seeds|FAIL(feature)|
|Tiny residual future fit,1000updates/seed|Feature/persistence H1=0.2212,0.2073; H3=0.1463,0.1502. Proprio passes|Both endpoints≤0.10 atH1/H3, both seeds|FAIL(feature)|
|Development residual competence,500updates/seed|Feature/persistence H1≈0.9710; H3=0.8317,0.8400. Proprio passes|Feature≤0.90/proprio≤1 atH1/H3, both seeds|FAIL(H1feature)|
|Development action information|Recorded actions improve proprio; blind has lower feature MSE atH1/H3, both seeds|Recorded<blind atboth endpoints/H1/H3, both seeds|FAIL(feature)|

These separate failures are not equivalent. There is substantial partial progress against persistence and the absolute predictor, but the promised criterion was not met. No threshold changes or extra fitting. The conservative scaling gate remains closed.

## Development measurements (reused data; four trajectories)

|Model|Seed|Feature MSE H1|Feature MSE H3|Proprio MSE H1|Proprio MSE H3|
|---|---:|---:|---:|---:|---:|
|Persistence|—|0.291607|0.643119|0.022633|0.142728|
|absolute|17|1.349819|1.383136|0.945908|0.947942|
|residual|17|0.283208|0.534909|0.009165|0.053390|
|residual_blind|17|0.278193|0.518157|0.026534|0.151037|
|absolute|29|1.441008|1.477965|0.974424|0.972218|
|residual|29|0.283139|0.540217|0.007478|0.048720|
|residual_blind|29|0.270494|0.521945|0.025475|0.147030|

Detailed per-window, per-trajectory, per-horizon errors, paired effects and all14fits are preserved in [report](runs/maintrack_gpu_20261020T060751Z_3ce7131d/report.json) and [gates](runs/maintrack_gpu_20261020T060751Z_3ce7131d/gates.json). Two seeds and four reused trajectories do not justify significance or generalization claims. Three windows per trajectory are correlated. Original host scores are contextual, not matched comparisons.

## What failed and what is still unknown

Alignment/normalization/causality checks passed at runtime; saved-tensor audit passed. Fresh old-model predictions agree with the pinned earlier metrics, and weights remain unchanged. Old H0 feature MSE is1.895–1.930, comparable to its future error. Decomposition retains substantial negative cross terms; no percentage of failure is causally attributed to reconstruction.

The matched absolute/residual PatchGRU contrast supports the importance of residual information retention/optimization in this bounded setup. It does not isolate pooling, prove a compression floor, or demonstrate that a quantum mechanism is useful. The action-blind control is better on feature error while worse on proprio error; action information is endpoint-dependent. The original shared H0 bridge/readout still cannot meet the frozen fit gate in2000updates; capacity and optimization remain alternatives.

## Cost and memory

|Phase / model|Updates per fit|Training step milliseconds (range)|Peak allocated MiB (range)|Parameters|
|---|---:|---:|---:|---:|
|h0|2000|3.258–4.223|148.30–149.05|72482|
|tiny|1000|3.852–3.950|168.60–176.23|30050|
|development|500|3.848–3.924|192.25–198.13|30050|

13,000updates across14fits; total runner114.625seconds, totalallocation147seconds. Training timing includes synchronized optimizer/update work, logging and finite checks, but excludes setup/serialization/evaluation. Allocator peaks include resident data and retained tensors; they are not whole-device/process VRAM or isolated-model memory. Raw timing is oneH100 run, not a repeatable latency benchmark.

PatchGRU uses8192evolving state scalars/example versus128in the original dense core. Residual arms additionally retain98306unique initial feature/proprio scalars; absolute retains2fixedproprio scalars outside its hidden state. Thus30,050PatchGRU parameters versus72,482oldcore parameters does not establish a resource-matched advantage. Fixed positions and decoder/optimizer memory are also counted in detailed records.

## Interpretation and next decision

This tests competence prerequisites, not purification advantage. It provides no useful calibrated belief, planning, SOTA or main-track readiness evidence. Stop scaling. Saved-tensor audit and independent result review are complete: reviews/maintrack_diagnostic_result_accept_20261020T062554Z.md. Specify one bounded failure-resolving next-stage proposal after the final no-fit analysis. The final no-fit analysis was separately frozen and reviewed; its result appears below. No additional experiment is active.

Large artifacts: `/scratch/euhid/qiwm_nibi/runs/maintrack_gpu_20261020T060751Z_3ce7131d` (~1.4GiB, all21tensor files, optimizer/RNG/state, predictions/variants and data manifest). Compact JSON archive receipt retained in the home run directory. No protected test was accessed.

## Paired trajectory variation

Seed-averaged persistence-minus-residual visualMSE atH1: mean0.008434, fourtrajectoryrange[−0.027231,0.039094], sampleSD0.028792. AtH3: mean0.105555,range[0.069459,0.144974],sampleSD0.031943. Positive values favor residual. This makes the uneven short-horizon improvement visible. These are descriptive values from fourreusedtrajectories, not a confidenceinterval or eightindependentsamples. Complete72rowCSV and12paired-effect summaries: runs/maintrack_gpu_20261020T060751Z_3ce7131d/development_per_trajectory.csv and descriptive_effects.json; summarizer code/hash retained.

## Final affine-readout analysis — verified, no training

Job **24644613** completed in 12 allocated CPU seconds (1.143 seconds in the analysis). Independent final review: [ACCEPT evidence](reviews/maintrack_final_bound_result_accept_20261020T063306Z.md). All seven predeclared cases were retained. The target-only calculation allows arbitrary hidden rows, so it is a lower bound and not a realizable causal predictor.

|Readout / target|Horizon|Optimal affine-rank MSE lower bound|Fixed threshold|Bound / threshold|
|---|---|---:|---:|---:|
|residual (rank 32)|H1|0.008123|0.018902|0.430|
|residual (rank 32)|H3|0.010308|0.034193|0.301|
|residual (rank 32)|H1_H3_joint|0.011732|0.026547|0.442|
|absolute (rank 32)|H1|0.059962|0.018902|3.172|
|absolute (rank 32)|H3|0.050766|0.034193|1.485|
|absolute (rank 32)|H1_H3_joint|0.059031|0.026547|2.224|
|old_h0 (rank 64)|H0|0.021118|0.066413|0.318|

**Observed/derived conclusion:** the residual rank-32 and old H0 rank-64 bounds are below their thresholds. Readout rank alone therefore does not rule out those fits; optimization, earlier compression and restrictions on the causal hidden states remain unresolved. The absolute rank-32 head exceeds the contextual residual threshold even under the oracle relaxation, highlighting that the absolute/residual treatment also changes representational demands. That contextual comparison does not retroactively assign a new acceptance gate to the absolute arm.

These are numerically checked FP64 calculations of exact-arithmetic bounds, not an IEEE-exact impossibility certificate. Future-target information is used only for this training-subset oracle analysis, never supplied to an inference path. No protected or development target was analyzed in this step. The original four failed gates remain unchanged.

Full spectrum, projection check, target/report/source hashes and accounting: [bound report](runs/maintrack_bound_20261020T062422Z_fd756cf3/report.json), [verification receipt](runs/maintrack_bound_20261020T062422Z_fd756cf3/postrun_verification.json). The programme is closed. No fitting or scaling follows automatically. The single prospective next-stage request is [NEXT_STAGE_PROPOSAL.md](NEXT_STAGE_PROPOSAL.md): conditional visual-head least squares with all learned hidden-state parameters frozen, capped at 0 GPU-hours / 0.066666667 CPU core-hours, requiring a separate approval.

## Final accounting

This diagnostic programme used **0.040833333 H100 GPU-hours and 0.114444444 CPU core-hours**, including CPU preparation, saved-output audit and GPU-associated CPUs. Global cumulative usage is **0.168611111 / 0.644722222**; remaining global budget is **3.831388889 / 11.355277778**. All 21 recorded jobs are accounted; no active jobs or reservations. Unused diagnostic allowance is not silently converted into more experiments.
