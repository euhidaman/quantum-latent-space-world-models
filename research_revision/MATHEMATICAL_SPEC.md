# Prospective mathematical specification v0.1

**Implementation follow-up (2026-10-19):** [belief.py](../src/qiwm_nibi/belief.py) implements M2 contractions, local M3/M4 updates, bounded adjacent unitaries and explicit SVD bond truncation. [classical_belief.py](../src/qiwm_nibi/classical_belief.py) implements nonnegative TT contractions, local/adjacent stochastic maps and Bayes updates. [25 CPU tests passed](runs/stage_a_adjacent_20261019T102508Z_6f7ccb5f/record.json). A bounded learned auxiliary bridge/action/filter/readout now exists in auxiliary.py with7CPU tests passed; the fixed real-data auxiliary integration has now passed and been independently accepted (job24630416; PILOT_REPORT.md). See pilot_v1/PROTOCOL.md and MATH_MAPPING.md. Core replacement and closed-loop planning remain proposed. This is partial Stage A engineering validation, not the complete Stage 0 programme.

**Derived implementation choices:** TT joint weights contract nonnegative cores C[left,mode,right]; column-stochastic transitions preserve nonnegativity and total weight. Product likelihood conditioning multiplies TT cores directly and LPS amplitudes by square roots. Adjacent LPS gates split a local unfolded tensor by SVD; rank reduction requires explicit opt-in and records local discarded squared Frobenius fraction plus pre/post normalizers. This gauge-dependent local fraction is not an event-probability bound. A known two-site fixture independently measures a 0.2 event-probability error after discarding 0.2 Schmidt weight; this is a fixture result, not a general theorem. TT adjacent maps use an exact nonnegative identity-core split, conservatively capped; nonnegative compression is unimplemented. Equal bond caps do not imply equal real parameter counts or capacity. No global exponential matrix is used outside guarded tiny test oracles.

The new helper `kraus_from_generator(G,d)` is an explicitly **PROPOSED** local construction: for `G:[Jd,Jd]`, let `U=exp(G−G†)` and reshape the first `d` columns of U into `[J,d,d]`. **DERIVED:** `G−G†` is skew-Hermitian, hence U is unitary and `Σ_j K_j†K_j=I`. It is smooth in the generator and can be conditioned on an external action; it is not yet a trained neural transition. The implementation caps local dilation at 64, keeps exact local channels without truncation, and rejects purification growth beyond the configured cap. Likelihood tables are normalized over outcomes for every local state. Tuple NLL should use `log_probability` directly to avoid exponential underflow. Current marginal queries repeat contractions over each requested local mode; optimized prefix/suffix reuse is not implemented.

**Status:** PROPOSED learned integration; the static reference and the 25 newer belief/control primitive checks above have CPU correctness evidence. Equations below are architectural choices, not quotations from a JEPA paper. Source anchors are [JEPA-WM Equations 1–5](https://arxiv.org/html/2512.24497), [DINO-WM §3](https://arxiv.org/html/2411.04983), [local formulation §1–3](../specs/05_mathematical_formulation.md), [Glasser et al. §§2–4](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf), and [Adhikary et al. Definition 6](https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf). The reviewer must check the eventual code/config against each equation.

## Variables and semantic contract

At time (t), RGB observation (o_t\in[0,1]^{H_o\times W_o\times3}), action (a_t\in\mathbb R^{D_a}), optional proprioception (u_t\in\mathbb R^{D_u}), and history (h_t=(o_{0:t},a_{0:t-1},u_{0:t})) are recorded with physical timestamps. The frozen host encoder (E(o_t)=f_t\in\mathbb R^{P\times D}); for the released JEPA-WM Wall configuration (H_o=W_o=224), DINOv2-S/14 gives (P=16^2=256), and (D=384) is confirmed by the pinned source and checkpoint shapes. A frozen host predictor (F(f_{t-w:t},a_{t-w:t})\to\hat f_{t+1}^{host}) supplies a baseline and optional exogenous context. It is **not** a belief distribution. [JEPA-WM §§3–4](https://arxiv.org/html/2512.24497) uses action-conditioned feature prediction; local checkpoint tensor shapes are recorded in the approved-asset audit; runtime baseline evidence belongs in STATUS.md.

Define (N) ordered, persistent task slots, local hidden mode (z_{l,t}\in\{0,\ldots,d_l-1\}), and (z_t=(z_{1,t},\ldots,z_{N,t})). These are *specific event/trajectory modes*, not embedding coordinates. Their label map, absent/occluded convention, association rule and evaluation target must be fixed in a dataset manifest. For Wall engineering only, two slots mean binned (x) and (y) position from its recorded state; this is a deterministic diagnostic, not an obstacle-intention task. The scientific data must define joint mode outcomes, observation evidence, future trajectory/event (Y_{t:t+K}), and action space before training. A density operator over this finite mode space represents **model uncertainty about those modes**, not a physical quantum state.

## Belief state and normalization

For tiny (N\le2), a dense reference uses (A_t\in\mathbb C^{D_z\times r}), (D_z=\prod_l d_l), (A_t\ne0), and

\[
\rho_t=A_tA_t^\dagger/\|A_t\|_F^2,\qquad p_t(z)=\langle z|\rho_t|z\rangle=\sum_{k=1}^{r}|A_t[z,k]|^2/\|A_t\|_F^2. \tag{M1}
\]

**DERIVED:** (v^\dagger\rho v=\|A^\dagger v\|^2/\|A\|_F^2\ge0), (\rho=\rho^\dagger), and (\operatorname{Tr}\rho=1). No zero-norm repair is silent; reject or reinitialize with an explicit logged event. The density is invariant under (A\mapsto AU) for unitary (U\) on the purification index. Rank is at most (r). The existing [Nibi `PSC.density()`](../src/qiwm_nibi/models.py) is a two-slot dense correctness reference for this identity, not the scalable path.

The scalable state is an open-chain local purification, with local tensor (B^{[l]}_t\in\mathbb C^{\chi_{l-1}\times d_l\times\kappa_l\times\chi_l}), (\chi_0=\chi_N=1):

\[
X_t(z,k)=\sum_{b_1\ldots b_{N-1}}\prod_{l=1}^N B^{[l]}_t[b_{l-1},z_l,k_l,b_l],\quad
p_t(z)=\frac{\sum_k|X_t(z,k)|^2}{Z_t},\quad Z_t=\sum_{z,k}|X_t(z,k)|^2>0. \tag{M2}
\]

This is an LPS/LPDO-style representation adapted to task slots; the local object/slot bond \(\chi\) is **not** a temporal memory horizon. History resides in (h_t) and/or a separately budgeted recurrent bridge. Slot order changes the low-rank approximation and must be fixed or sensitivity-tested. (\kappa_l=1) may still yield a nontrivial Born distribution, but cannot claim mixed-state benefit. Complex parameters count as **two real scalars**, with complex64 taking 8 bytes and complex128 16 bytes per entry.

M2 is a **pointwise definition**, not an instruction to enumerate all \(\prod_l d_l\) tuples. The scalable code contracts a norm, the probability of one observed tuple, and bounded-size marginals exactly. An arbitrary event subset can require exponential representation; planner events must have a documented low-bond indicator or a sampled approximation with an error estimate. Full-support joint Brier/calibration is used only when the declared slot alphabet is small enough to enumerate and profile.

## Observation inference and action evolution

The shared trainable bridge (G_\eta(f_{t-w:t},a_{t-w:t-1},u_{t-w:t})) produces initial local tensors (B^{[l]}_{t|t}) or an initial classical joint distribution, with the **same inputs, parameter budget and slot ordering across compared arms**. Its exact network width is chosen and frozen after local profiling, counted in all models. A direct lift (f\mapsto A(f)A(f)^\dagger) is deterministic and cannot recover variables absent from (f); testing recoverability needs a frozen-feature probe against observed mode labels and a raw-frame/longer-history control.

For fixed external context (c_t=(a_t,f_{t-w:t},u_{t-w:t})), let (K_j(c_t)\in\mathbb C^{D_z\times D_z}) satisfy (\sum_jK_j^\dagger K_j=I). Then

\[
\rho_{t+1|t}=\mathcal E_{c_t}(\rho_{t|t})=\sum_jK_j(c_t)\rho_{t|t}K_j(c_t)^\dagger. \tag{M3}
\]

For **fixed (c_t)** this is linear, completely positive and trace preserving (CPTP). A local tensor implementation must use normalized one-site Kraus maps and optional nearest-neighbor unitaries/isometries, with truncation followed by logged renormalization. A general state-dependent neural map (K_j(\rho_t)), or a context computed from the current \(\rho_t\), is a nonlinear recurrent update and must **not** be called a linear quantum channel. A practical first version may instead use diagonal stochastic transitions (T_a(z'|z)); that is an explicitly classical CPTP channel and gives a critical mechanism control. Any phase-sensitive version requires a non-diagonal map and readout test below.

The dense \(D_z\times D_z\) operators in M3 define the **tiny reference only**. The scalable implementation parameterizes each local channel on \(\mathbb C^{d_l}\), plus bounded adjacent-slot gates; it never instantiates a global \(K_j\). For a multi-step candidate rollout, future visual context must come only from the frozen host's *predicted* features or a fixed observed-history summary, never from future ground-truth images. If predicted host features are fed back, that closed-loop convention and its computation enter every arm and the manifest.

To condition on a new observation, an observed evidence symbol (r_{t+1}=S_\xi(o_{t+1},f_{t+1},u_{t+1})\) must have a documented extraction rule fixed across arms. A discrete generative likelihood (\ell_\psi(r|z,c)\ge0), (\sum_r\ell_\psi(r|z,c)=1), defines (M_r=\operatorname{diag}_z\sqrt{\ell_\psi(r|z,c)}\). Then

\[
\tilde\rho=M_r\rho_{t+1|t}M_r^\dagger,\quad q(r)=\operatorname{Tr}\tilde\rho>0,\quad \rho_{t+1|t+1}=\tilde\rho/q(r). \tag{M4}
\]

Because \(\sum_r M_r^\dagger M_r=I\), this is an instrument for fixed context; for a continuous evidence vector replace the sum with an integral and use a normalized density. A discriminative `softmax(z|o)` is **not** a normalized likelihood over observations and cannot be called an instrument without a separate generative construction. If (q(r)=0), the observation is impossible under the model: flag it and stop or use a preregistered, explicitly reported smoothing model. A learned evidence extractor may itself lose hidden information; measure that separately. The pilot may use task metadata to verify (M4), then visual evidence in its end-to-end tier, clearly labeled.

## Prediction, loss and planner

At a fixed target time, the joint categorical readout is (p_\theta(z|h_t,a_{t:t+K-1})=\langle z|\rho_{t+K|t}|z\rangle\) after repeated (M3) with **no future observation**. This is a normalized probability distribution by M1–M3. An event (C\subseteq\mathcal Z) has (P(C)=\sum_{z\in C}p(z)\), computed by a low-bond diagonal operator contraction when scalable. For trajectory prediction, each mode must map to a declared trajectory/event distribution; a latent mode label alone is not a real-world path. The host-compatible feature readout is an explicitly trainable *shared* low-rank/prototype residual (R_\omega(p_t)), evaluated from one- and adjacent-pair marginals, added to (F)'s feature prediction: \(\hat f_{t+1}=\hat f_{t+1}^{host}+R_\omega(p_{t+1|t})\). It is a deterministic feature estimator, **not** a Born probability model. Count (R_\omega\) and its capacity control.

For labeled modes and evidence, a proposed training objective is

\[
L=\lambda_z[-\log p_\theta(z_{t+K}|h_t,a_{t:t+K-1})]
 +\lambda_r[-\log q_\theta(r_{t+1}|h_t,a_t)]
 +\lambda_f\|\hat f_{t+K}-\operatorname{sg}E(o_{t+K})\|_1
 +\lambda_v L_{valid}. \tag{M5}
\]

Use a loss term only when its target is genuinely observed and semantics are defined. (L_{valid}) may penalize numerical constraint residuals but cannot substitute for valid parameterization. (E,F) are frozen in the primary augmentation; gradients flow through bridge (G), transitions (K/T), likelihood (\ell), optional feature residual (R), and any planner cost calibration trained on training/validation only. Stop-gradient target mirrors the host's fixed target representation, but this is a new supervised auxiliary objective. Check `requires_grad` and parameter changes explicitly. If no normalized joint target exists, omit NLL and do not make calibration claims. Feature L1/MSE alone does not test uncertainty.

For candidate action sequence (a_{t:t+H-1}), roll (M3) without observation updates. Use the host cost (C_{host}=\|\hat f_{t+H}-E(o_g)\|_2^2) and a prespecified event cost (c(z,a)\), yielding

\[
C(a)=C_{host}(a)+\beta\sum_z p_{t+H|t}(z\mid a)c(z,a). \tag{M6}
\]

The same candidate sequences, CEM population, horizon, random-number schedule, stopping rule and \(\beta\) selection procedure apply to all arms. A generic decoder of matrix entries is not a Born measurement; if used, label its output as a neural score and evaluate it separately. A collision event needs a physical geometry rule and trajectory support; Wall position bins are insufficient for a safety claim.

The sum in M6 is symbolic. Scalable evaluation requires a cost tensor with a bounded-bond decomposition or a specified Monte Carlo estimator whose bias/error and sample count are included in planner cost. Never materialize all \(z\) at scale merely to compute M6.

## Correctness, operational phase and controls

Use float64 tiny dense references: compare M2 with full enumeration; check Hermiticity, PSD eigenvalues, trace 1, (p\ge0), \(\sum p=1\), CPTP (\sum K^\dagger K=I\), instrument \(\sum M_r^\dagger M_r=I\), conditional Bayes identity and nonzero denominators. Compare analytic/autograd gradients by finite differences away from zeros. Check one-step and multi-step normalization, zero-evidence failure, same-state gauge transform (A\mapsto AU), global phase, and site rescaling invariance. Validate exact dense two-site updates before tensor truncation. After truncation record discarded Frobenius weight and *actual* event-probability error against a small dense oracle; discarded weight alone does not certify risk.

Phase can affect a diagonal readout only if dynamics mix basis states before that readout. For a qubit example, (\rho=|+\rangle\langle+|\) and its dephased state have equal diagonals. Applying a Hadamard then measuring \(|0\rangle\langle0|\) gives probabilities 1 and 1/2 respectively (**DERIVED** by matrix multiplication). Identity/diagonal dynamics give equal predictions. Test this exact fixture, then compare learned complex, real, dephased and equal-real-parameter classical recurrent controls with gauge-invariant outputs. If dephasing has no effect, do not attribute any gain to coherence. A complex vector lift has global-phase redundancy; a pure density has rank one and no additional input information. A real representation can store the real and imaginary parts with double coordinates, so any benefit is an inductive bias/cost claim, not inherently new information.

## Storage and contraction accounting

M2 stores \(\sum_l\chi_{l-1}d_l\kappa_l\chi_l\) complex entries, not \(\prod_l d_l\). For (N=8,d=4,\kappa=2,\chi=8\) the loose interior upper bound is 4096 complex entries = 8192 real scalar parameters = 32 KiB in complex64. Gradients plus two Adam moment buffers can take roughly four such arrays (128 KiB) before framework overhead; this is an **arithmetic estimate, not a measurement**. An (N=16,d=4\) dense complex64 state vector alone is (4^{16}\times8\) bytes ≈32 GiB and is forbidden in the scalable design. Exact transfer contraction of norm and local marginals with dense \(\chi\times\chi\) intermediates costs roughly (O(Nd\kappa\chi^3)) operations and (O(\chi^2)\) working memory per sample, subject to implementation and boundary ranks. A two-site gate can temporarily inflate \(\chi\) by up to (d\kappa\); SVD/truncation and backward activations must be profiled. At batch (B\), rollout (H\), memory includes at least (O(BHN d\kappa\chi^2)\) stored tensor activations if not checkpointed. Report actual train/inference GPU memory, p50/p99 contraction and full planner time separately from parameter count. Compare with TT, mixtures and host encoder costs under identical preprocessing.

The Glasser separation is about **particular finite discrete distributions** and representation rank. The stationary equivalences in [Srinivasan et al. 2020, Theorems 4.1–4.2](https://arxiv.org/html/2010.10653) require uniform non-terminating processes and channel-like normalization; neither transfers to this nonuniform, action-conditioned, neural bridge by name. Review these assumptions before citing any efficiency theorem for M2–M6.

## Equation-to-implementation audit map

| Equation | Tensor shapes and preconditions | Source versus adaptation | Code interface to build | Decisive test |
|---|---|---|---|---|
| M1 | `A:[D_z,r]` complex, `D_z=∏d_l`, `||A||>0`; `rho:[D_z,D_z]` | Positivity factor algebra; existing [two-site PSC](../src/qiwm_nibi/models.py) is local reference. Dynamic belief semantics are **PROPOSED**. | `dense_reference.factor_to_density(A)` | PSD, Hermitian, trace 1, diagonal sum, gauge/global phase. |
| M2 | `B_l:[χ_(l-1),d_l,κ_l,χ_l]`, boundary χ=1, `Z>0`; output finite joint probabilities | Local purification form follows [Glasser §2](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf); task-slot semantics and learned factors are **PROPOSED**. | `lps.norm`, `lps.marginal`, `lps.event_prob` by contractions | Exact tiny enumeration, bond/order sensitivity, log-normalizer stability. |
| M3 | Tiny `K_j:[D_z,D_z]`, `ΣK†K=I`; scalable local `K_(l,j):[d_l,d_l]` with bounded adjacent gates | Kraus completeness in [Adhikary Def. 6](https://proceedings.mlr.press/v108/adhikary20a/adhikary20a.pdf); action/context conditioning and truncation are **PROPOSED**. | `belief.predict(action, observed_or_predicted_context)` | Completeness, trace/PSD after steps, dense agreement, truncation error and no future-image leakage. |
| M4 | `ell:[R,D_z]`, `ell≥0`, each latent-state column sums to 1; observed `q(r)>0` | Instrument condition from HQMM; evidence extraction and learned likelihood are **PROPOSED**. | `belief.condition(evidence)` | Outcome probabilities sum 1, Bayes identity, zero-evidence explicit failure. |
| M5 | Scalar losses on observed joint label, evidence and feature target `f:[P,D]`; only available labels used | Host feature target from [JEPA-WM](https://arxiv.org/html/2512.24497); combined probabilistic objective is **PROPOSED**. | `training.loss(batch, model)` | Hand-calculated toy NLL, finite gradients, frozen-host no-gradient check, label availability mask. |
| M6 | Candidate actions `[M,H,D_a]`, normalized belief per candidate, event costs compatible with support | Host goal-feature planner from [JEPA-WM Eqs. 4–5](https://arxiv.org/html/2512.24497); joint expected-cost addition is **PROPOSED**. | `planner.score_candidates(actions, belief, host)` | Identical candidates/random stream across arms, exact tiny expected cost, full latency. |
