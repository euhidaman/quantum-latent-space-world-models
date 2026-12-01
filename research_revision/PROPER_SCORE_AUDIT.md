# Capped NLL interpretation audit

Prospective interpretation note, 20261020T021439Z. No feature/training result inspected. The frozen StageC1 configuration, objective, output metrics and acceptance gates are unchanged.

## Source and distinction

Gneiting & Raftery2007, DOI10.1198/016214506000001437, §3 Example3 and §4.1 Eq19 establish strict propriety for the unmodified logarithmic score in the stated probability classes. [Author-hosted final journal PDF](https://sites.stat.washington.edu/people/raftery/Research/PDF/Gneiting2007jasa.pdf). Our derived observation concerns a numerical modification, not a correction to that source.

## Derived counterexample

Let epsilon=1e-8 and the true binary distribution q=(1-delta,delta), with0<delta<epsilon. Define the loss L(p,y)=-log(max(p_y,epsilon)), as in the pilot's jointNLL. Reporting q yields expected loss

`R(q)=-(1-delta)*log(1-delta)-delta*log(epsilon)`.

Reporting p=(1,0) yields

`R(p)=-delta*log(epsilon)`.

Thus `R(q)-R(p)=-(1-delta)*log(1-delta)>0`: the truthful distribution is not optimal. This disproves global propriety for the capped score. It does not say the pilot actually reaches this regime or that its bounded engineering comparison is invalid. If all scored observed-event probabilities exceed the floor, the recorded NLL equals the uncapped NLL on those observations only.

The frozen runner retains full initial/final probabilities and exactzero counts, allowing floor activation to be inspected without rerunning a model. Any such extra diagnostic must be labeled descriptive and cannot redefine the frozen primary comparison or acceptance. Positive likelihood smoothing in the separate observation branch is a different normalized model construction; it is not the same operation as clipping the score.

## Implication for the fixed goal

The current run checks differentiable action-conditioned auxiliary plumbing. Lower loss alone proves neither calibration, ambiguity representation, planning utility nor latent-core replacement. The later replacement protocol should specify proper distributional scores and calibration diagnostics before outcomes are seen, with its own data and compute approval. No extra arm, replacement run, threshold tuning or change to this pilot follows here.
