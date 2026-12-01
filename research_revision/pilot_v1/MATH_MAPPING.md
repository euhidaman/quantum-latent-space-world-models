# Stage C1 implementation mapping (not replacement)

This explains the frozen PROTOCOL.md/config.json, without changing its rules.
Code: src/qiwm_nibi/auxiliary.py, CPU run24587334 (7tests). The tensor-network
and HQMM source boundaries are in ../literature/source_notes.md. Formulas below
are derived for this specific proposed neural parameterization.

Let x,y each have4 symbols. LPS cores X[b,x,k,r],Y[b,r,y,l], with k,l,r=2,
define A[x,y,k,l]=sum_r X[x,k,r]Y[r,y,l]. Thus p(x,y)=sum_kl|A|²/Z>=0.
joint() contracts the adjacent pair without building rho; normalize() scales X
by sqrt(Z). Tiny CPU references build rho=A A†/Z (16x16) only for oracle checks.
TT cores C[b,x,r],D[b,r,y],r=8 yield p(x,y)=sum_r C D/Z; softplus+1e-5
initialization makes them positive. Normalize C by Z. Invalid denominators fail.

Both heads emit64 real numbers; PSC uses32complex components, TT64positive
components. Context c=tanh(W[mean_p f0,u0]+b),32dimensions; transitions depend
on c and grouped action a[10]. PSC reshapes64outputs into two complex4x4 G,
sets U=exp(0.05*(G-G†)), then applies Ux and Uy to physical indices. U†U=I
for exact arithmetic. TT uses64outputs for two4x4 column-softmax factors per
site; their product is column stochastic since 1ᵀAB=1ᵀB=1ᵀ. Both support
action-dependent open-loop evolution. PSC local product conjugation preserves
rho's eigenvalues; TT has a different, potentially dissipative dynamics class.

Likelihood ell_s(r|x)=(1-4e-4)softmax_r(L_s)[r,x]+1e-4, so sum_r ell=1.
PSC conditioning multiplies X,Y physical indices by sqrt(ell), TT by ell,
then normalizes. Evidence probability is sum_xy p(x,y)ell_x(rx|x)ell_y(ry|y).
Its loss branch receives observed future bins only after that step's prediction;
the open-loop branch receives no future evidence/features. Learned observation
likelihood is not a calibrated visual-uncertainty claim: evidence is raw proprio.

Readout statistics concatenate both4-entry marginals and16pair entries (24),
then MLP24→32→384 predicts a broadcast patch residual. All feature targets and
host predictions are fixed cached tensors. The objective is joint bin NLL
(floor1e-8, raw zeros separately), patch feature MSE and0.1observation NLL.
Only auxiliary weights receive gradients. The host remains the predictor.

Analytic real parameter count: bridge12384+initial2112+transition3488+
readout13472+likelihood32=31488 each arm. Float32 weights125952bytes; weights,
gradients and two Adam moments total503808bytes, excluding activations, tensor
temporaries, allocator overhead and runtime libraries. Report measured timing
and memory separately. Identical count is not matched effective capacity: PSC
skew generators have gauge/null directions; TT softmax has column shifts and
factor-composition redundancy. Observed zero gradient coordinates alone do not
prove all analytic null directions. No complexity advantage follows at N=2.

Candidate cost is terminal corrected-feature MSE plus0.1 times expected squared
grid distance to the goal bin divided by18 (max2*3²). This is a finite score
interface, not executed planning or a probability of goal attainment.
