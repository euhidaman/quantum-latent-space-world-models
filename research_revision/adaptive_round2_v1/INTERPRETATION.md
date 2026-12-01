# What this diagnostic can establish

The causal computation is:

```mermaid
flowchart LR
    O[Approved initial visual features and proprio] --> R[Frozen recurrent predictor]
    A[Supplied action sequence] --> R
    R --> S[Predicted future proprio]
    S --> K[Fixed train-only anchored kernel readout]
    O --> K
    K --> Z[Predicted visual features]
    T[Recorded future proprio] -. Oracle diagnostic only .-> K
```

The dashed oracle query is a separate analysis path. It never enters a causal forecast, action choice, training of the recurrent model, or a claim of control performance. Every kernel coefficient is fitted on the declared training subset before any development evaluation. No hyperparameter is selected from development errors.

The comparison asks whether a particular shared readout makes frozen causal forecasts more useful under the existing feature metric. It cannot isolate a universal decoder limitation, infer a unique cause from an oracle gap, or demonstrate an intrinsically quantum effect. A state-conditioned visual map uses a strong prior suited to the present single geometry, and can store millions of coefficients. Its parameter/memory cost must be reported rather than hidden behind the small two-dimensional query.

An oracle can be worse than a causal query if the fitted renderer is biased or poorly covered. Neither oracle score nor query distance alone proves sufficiency of proprioception for all images. Repeated physical states with different features provide one direct check of this limitation. These are observations under the available data, not an assertion of simulator semantics that have not been verified.

The old failed models remain failed. A new pipeline meeting its prospective competence criteria would justify only a subsequent carefully matched feasibility question. It would not turn reused development trajectories into a protected test or make this readout a main-track contribution.

## Capacity and computational comparison

The full kernel expansion has 108 coefficient rows, each spanning 256×384 visual values: 10,616,832 FP64 coefficients (84,934,656 bytes before centers and other state). The tiny fit has nine rows. Its matrix rank is at most the number of training differences; this is not the same output subspace as the original shared rank-32 patch head. The coefficient entries are derived jointly from training targets rather than independently tuned neural parameters, but they still count as stored model capacity and inference memory. A favorable score can therefore be explained by a different basis, output capacity, scene-specific prior or regularization; equal recurrent weights do not isolate a quantum mechanism.

With N training differences and PF visual values, the dense kernel solve costs O(N³+N²PF), and a query costs O(NPF) after kernel evaluation. Stored coefficients cost O(NPF). The RKHS kernel and normal equation are established classical mathematics; this diagnostic does not claim novelty for them.
