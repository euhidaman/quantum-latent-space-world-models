# F3c: bandwidth bounds for predictive belief compression

20 October 2026. Numerical producer and independent audit passed; final interpretation independently accepted19:24:01UTC ([review](../../reviews/portfolio_f3c_final_result_accept_20261020T192401Z.md)).

## Question and scope

Does finite squared-Fourier amplitude bandwidth force errors in future-outcome prediction, or mainly restrict full-belief reconstruction? The frozen [protocol](PROTOCOL.md) used only the existing TRAIN posteriors and known stochastic transition/emission operators. It did not read F3 learned outputs, calibration or development arrays, change F3 thresholds, or fit a model.

For degree K=3 or6, normalized amplitudes on the N=256 periodic grid with the fixed uniform floor obey a pointwise mass cap. The capped-simplex relaxation supplies a state-TV lower bound. For each predefined future-query event, a linear optimization supplies a predictive-TV lower bound; Pinsker gives a KL lower bound. These are necessary restrictions, not a characterization of all representable densities. FP64 evaluation with a downward margin is not interval certification or a certificate for arbitrary FP32 executions.

## Observed results

Each condition has64 independent TRAIN trajectories; means aggregate origins4–24 and the four frozen future queries. The same trajectories are paired across K within each condition; different conditions use distinct seeded trajectories. These are descriptive condition means, not independent-window confidence intervals. Condition0/1 uses observation noise .15;2/3 uses .35. Even conditions have no observation gap; odd conditions have gap8. KL uses natural logarithms.

|K|Condition|State TV lower bound|Future TV lower bound|Future KL lower bound|Pointwise projection KL|
|---:|---:|---:|---:|---:|---:|
|3|0|0.56811|0.0212752|0.00128984|0.110379|
|3|1|0.448621|0.0114939|0.000544112|0.0926759|
|3|2|0.415959|0.00193398|2.20659e-05|0.0224343|
|3|3|0.301224|0.000574115|5.45789e-06|0.019762|
|6|0|0.338232|0.000513132|3.09947e-06|0.0332383|
|6|1|0.220728|0.00017786|8.59198e-07|0.0225016|
|6|2|0.192524|1.84906e-05|2.15912e-08|0.00451419|
|6|3|0.0979699|1.04355e-06|9.5916e-10|0.00288183|

## Interpretation

The tested amplitude families cannot reconstruct many sharp reference beliefs closely. Some predefined future queries also have strictly positive lower bounds. However, the predictive bounds are much smaller than the observed projection errors. A loose lower bound does not show that concentration accounts for the whole error, or that a small predictive optimum is attainable. Pointwise projection supplies a feasible upper witness for each reference posterior separately; it is not an owned recurrent filter. No conclusion about learned performance, generalization, calibration, planning or superiority over classical filters follows.

The appropriate next evidence is the unchanged, queued F3 learned compression comparison, including its classical exponential control and independent audit. These results neither reopen F12/J2d nor justify increasing bandwidth automatically. Any subsequent optimization or capacity experiment needs a new frozen question and controls.

## Independent verification

The audit regenerated TRAIN data exactly; independently formed dual bounds, closest feasible box distributions and direct Fourier readouts; and checked every saved schema, finite value, event identity, grouped reduction, target hash and witness inequality. Maximum saved-array discrepancy1.7382e-15. The pinned process generator is shared and this dependence is explicit. The audit is an independently implemented numerical replay; the separate reviewer inspects its validity and interpretation.

## Reproducibility and cost

- Producer job24688931: COMPLETED0:0;8 allocated CPU-seconds; runner1.15683s; peakRSS297708KiB.
- Audit job24689233: COMPLETED0:0;14 allocated CPU-seconds; runner2.35952s; peakRSS247992KiB.
- Total22 allocated CPU-seconds = .006111111CPUh;0GPUh. Both requested120s1CPU4GiB and used approved Lajoie CPU/base routing. Failures:none. Stage cap .10CPUh; no further jobs needed for this stage.
- Source, protocol, dependency, input and output hashes, exact submissions, scheduler preflight, allocation checks and accounting receipts are preserved in the immutable run directories. Original producer outputs/checkpoints were not modified.

Producer: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_fourier_capacity_produce_20261020T191512Z_b6779dc8`; report SHA256 `13175e9638898ff8d10db433e747c6225c425b643897063dde67b441cdeb091c`.

Audit: `/home/euhid/qiwm_nibi/research_revision/runs/portfolio_fourier_capacity_audit_20261020T191738Z_3de62102`; report SHA256 `515b07d61b216f8dfca461fe6084d08f26c23031b21992e4e34797a10435341b`.
