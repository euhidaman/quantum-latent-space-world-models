# Standalone latent-core correctness/profile v1

Frozen before implementation and execution; independent design acceptance required.
This milestone is authorized up to **0.25 H100 GPU-hours / 0.55 CPU core-hours**
inside the existing cumulative4GPUh/12CPUh ledger, concurrency one. Completed
auxiliary results are read-only references, not rerun. No full training campaign,
sweep, new asset, environment change or hidden host execution is included.

## Narrow architecture and input boundary

Use the approved frozen DINOv2-S/14 representations already verified in feature
cache5152a7fb9aa61e283824d62afc9fdeaca6df8030d694f0fb6ebd8a0d00d6e0b4.
CPU preparation copies only four training windows (row indices0,1,2,3): initial
visual features[B,256,384], normalized initial raw proprio[B,2], actions[B,3,10],
and separate target features/normalized raw proprio for the profiling loss.
No host prediction fields or future inputs are copied into the inference bundle.
Existing frozen encoder weights/source provenance remain unchanged. Measured
recurrent costs exclude encoder work; this is an audited cached-encoder boundary,
not an end-to-end encoder or renderer performance measurement.

Inference signature is exactly rollout(initial_features,initial_proprio,actions).
Neither original host predictor classes/checkpoints, target tensors, future
images/proprio, predicted-host features, nor residual host shortcuts enter it.
Initial context is one observed frame/proprio. The decoder cannot feed a second
recurrent state. Both models evolve only the new state; generators depend on the
current grouped action alone, and readouts depend only on that recurrent state.

Bridge: concatenate mean-pooled384visual features with2proprio coordinates,
Linear386→64,Tanh,Linear64→128. Normalize this128real-vector to unitL2;
zero/underflow fails instead of inventing a state. Reshape to H:[B,32,4].
Both arms receive exactly the same initial bridge weights and H.

**Purified arm:** A=H[:,:16]+iH[:,16:] is[B,16,4],rho=AA† with trace1.
The16physical states represent the existing4×4 coordinate-bin joint support.
This is a bounded dense joint purification with full joint interactions; it is
not the larger tensor-train/compression architecture. Rank stays≤4 under unitary
steps; no Kraus-rank growth, compression, evidence head or uncertainty claim.
Actions pass through Linear10→32,Tanh,Linear32→256. The final linear weights and
bias start exactly zero. Coefficients times0.05 combine an orthonormal real basis
of skew-Hermitian16×16 matrices:16 imaginary diagonal entries,120 real
antisymmetric pairs/√2,120 imaginary symmetric pairs/√2. Apply U=exp(G),A'=UA.
Each basis has complex Frobenius norm1 and realification norm√2. Normalize trace
for numerical drift, with finite/nonzero checks. The action-only map is unitary
before numerical normalization; no state-dependent CPTP assertion is made.

**Classical recurrent control:** H is a real32×4 state. Use the identical action
MLP and256coefficients, combined into a real skew-symmetric32×32 generator.
Its256basis edges are the unique unordered pairs {i,(i+d)mod32},i=0..31,d=1..8,
each with ±1 at its two entries (Frobenius norm√2). Apply O=exp(G),H'=OH,
then the same finite/unit-norm guard. This is a real orthogonal recurrent model,
not a nonnegative Markov TT and not a quantum device. It has the same128real
state scalars,256independent generator coefficients and same trainable count.
It is a different constrained dynamics family; capacity/phase attribution remains
unresolved. Ring edges and basis order are deterministic, not selected by scores.

**Memory control:** both action heads start exactly zero, so both transitions are
identity for every action. With identical H, their initial state/readout predictions
match;50successive initial transitions preserve state and perturbation distances.
Thus there is no near-identity-versus-uniform-mixing initial retention confound.
The common coefficient basis normalization also matches ambient generator scale.
This does not equate later optimization, all reachable state classes or effective
capacity. Initial upstream action-hidden gradients may be zero because the last
head is zero; report this and require transition-head/bridge/decoder flow, then
finite gradients and nonzero transition responses after the bounded updates.

**Common decoder:** p[j]=sum_k(real(A[j,k])²+imag(A[j,k])²), or the identical
H[:16]/H[16:] grouping for the real control. Normalize to16probabilities. Map
p through Linear16→64,Tanh. Concatenate this64-vector at each patch with the
fixed4coordinate features(x,y,x²,y²),x/y evenly spaced−1..1 over16×16grid.
Linear68→64,Tanh,Linear64→384 produces all predicted patch features. A separate
Linear64→2 produces normalized raw proprio. Both outputs come solely from the
latent readout; there is no frozen-predictor residual. Both models have exactly
72,482 real trainable parameters by prospective arithmetic, checked in code.
Both decoders have identical architecture and initial weights.

## Frozen correctness checks

Run meaningful CPU checks before GPU profiling. Use deterministic small double
fixtures for dense oracle/gradient checks and float32 real-data interfaces.

1. Basis cardinality/linear independence and skew constraints; random-coefficient
unitarity/orthogonality. Dense rho update U rho U† equals evolved-factor density;
trace, positivity and decoded probabilities meet the fixed tolerances.
2. Initial same-input/same-weight equality, identity transitions and50step memory
retention for both arms; state and normalized perturbation distances preserved.
3. Random nonzero fixed test coefficients create action sensitivity above1e-8;
repeat/last-action-prefix checks atol1e-6, no response requirement at identity init.
4. Target/host extra-key rejection by the inference API; sanitize exact input keys;
poison discarded host predictions and future targets without changing prediction.
AST/import inspection excludes original predictor/source classes. Future labels
only enter the loss. Reference the frozen encoder/cache/source hashes.
5. Dense double finite-difference gradients for selected real transition parameters
(atol1e-5,rtol1e-3); finite gradients and nonzero relevant bridge/head/decoder norms.
Report initial zero-hidden-head gradient exception, do not hide null directions.
6. Exact real parameter count and matching parameter initialization; checkpoint
round trip; source/input hashes. Save nonzero-operator CPU reference outputs for
both models to compare on GPU(atol/rtol5e-4), rather than identity-only fixtures.
7. Output shapes[B,3,256,384],proprio[B,3,2],probability[B,3,4,4], finite values,
normalization atol1e-5. Do not fit acceptance thresholds after observing results.

## Bounded GPU profile, not a training campaign

One seed17, both arms, batch2,H3. Shared frozen4training-window order alternates
rows[0,1] and[2,3]. Adam lr.001,weight_decay0,clipnorm1; featureMSE+.1normalized
raw-proprioMSE only. No categorical target fitting, validation selection or sweep.
Three optimizer warmups per arm, then10timed updates per arm. Alternate arm order
between steps; synchronize CUDA before/after timing each complete forward/backward/
optimizer step. Measure five no-grad forward repetitions per arm after updates.
Save every timing, median/range, peak CUDA allocated/reserved and parameter/state
memory. Both models may be resident; label total versus incremental allocator
usage and common input memory. Do not call it isolated end-to-end planner cost.
Record dependencies, actualdevice, configuration, seeds, input/source/code hashes,
initial/final states and optimizer/RNG checkpoints, finite gradients, state changes,
action response, repeat/prefix and checkpoint reload. No loss-decrease criterion or
claim of convergence/accuracy is used. Preserve failures; stop to diagnose, no
automatic retry. The measured cost informs a separate smallest-training proposal.

## Costed plan and gates

First CPU job:1CPU,8GiB,3min =0.05CPUh,0GPUh; correctness, sanitized4-window
bundle and nonzero CPU references. Expected bounded tensors/32×32operations;
prior auxiliary tests took16s, but allow3min for new checks and imports.
Only after passed/accounted outputs and reviewer acceptance, one GPU profile:
1fullH100,2CPU,16GiB,5min =0.083333GPUh/0.166667CPUh.26total optimizer updates
and10forwards are substantially less than the previous800update47s job, while
larger dense generators/patch decoder justify bounded5min for first integration.

Planned requested totals0.083333GPUh/0.216667CPUh, below milestone caps0.25/0.55.
Remaining cap is contingency, not a scheduled retry. Every failed/retried job is
tagged core_profile_v1 and counts against both cap and global budget. Reject
submission unless both remaining balances cover its full requested resources.
Only original CPU/GPU Lajoie base submissions and approved automatic matching
backfill routes. Fresh eligibility/test-only, exact package review, durable
reservation, then one submission. No duplicate, array or concurrent job.

## Interpretation and next deliverable

Report a working host-free recurrent graph, correctness evidence, retained
limitations, measured step/forward/memory costs and a concrete separately costed
smallest training comparison. Profile outputs are not a trained world-model
baseline, ambiguity or quantum-advantage result. Larger tensor compression,
evidence updates, spatial decoder expressivity and scientific data remain open.
The orthogonal classical control explicitly addresses the prior memory confound;
a later full training comparison needs its own approved campaign and evaluation.
