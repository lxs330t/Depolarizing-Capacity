# Round23: matched conditional channels, logical leakage, and external local regret

Date: 2026-10-22. User explicitly authorizes sustained autonomous four-agent
work, broad PRIMARY literature first, detailed rigorous derivations,
parameter-uniform statements and independent certificates. Seek actual G
tail closure; do not present a new identity as an upper bound.

## Frozen physical model

N_p=(1-p)id+(p/3)sum_(x,y,z)Ad_sigma; p is TOTAL nonidentity Pauli
probability. Even n; A_n=M_(n,0) is the COMPLETE physical singlet;
K_(n,p)=N_p^tensor n Ad_Vn. Work on declared compact I inside (0,1/4),
with any restricted interval explicitly labeled. Full purifier R and
ENTIRE true bath E; minimal-bath coordinates preserve both by one fixed
support isometry. A_n tensor A_n != A_(2n).

t_K(rho)=2S(B)-2S(E)-S(rho)=S(rho)-2I(R:E).
a_n=max single block; b_n=max K_n tensor K_n over A_n tensor A_n;
G_n=b_n-2a_n>=0; f_n=a_(2n)-b_n>=0.
Inherited R=lim a_n/n and exact R-a_n/n=T_G+T_f,
T_G=sum_j G_(2^j n)/(2^(j+1)n). T_f already explicitly controlled;
qualitative T_G->0 known. Actual effective vanishing T_G envelope OPEN.

## New exact interface to audit and USE

For any actual channel F with isometry W:A->BE and an ANALYSIS projective
environment cut {Pi_j}, set E_j=Wdag(I_B tensor Pi_j)W;
W_j=(I_B tensor Pi_j)W E_j^(-1/2), on supp E_j;
q_j=Tr E_j rho; eta_j=sqrt(E_j)rho sqrt(E_j)/q_j.
The SAME W_j gives matched receiver F_j and complement F_j^c.
With post-cut cq state JRB and R purifying rho:

t_F(rho)=sum_j q_j t_(F_j)(eta_j)-P_R,
P_Z=I(J:Z)+2I(J:Z|B), 0<=P_R<=3H(J).

Self-contained proof: entropy changes from conditioning are respectively
chi_R, chi_B, chi_RB for input, B, E. Substitution yields
sum q t_j-t=chi_R+2(chi_RB-chi_B)=P_R.

With untouched quantum boundary C, R purifies CA, and helper score
t_(F|C)=2S(B|C)-2S(E|C)-S(A|C), the correction is P_R-P_C,
which has no automatic sign. Do not reuse unconditioned positivity.
Root checked actual K4 complete bath at 6 no-memory and 2 memory cases;
the analytic identity is the proof, not those finite checks.

These cuts are bookkeeping, NOT free environment access in the protocol.
Conditioned F_j generally is NOT the original K or a tensor product.
Full sequential conditioning must retain residual channel and composition.

## Prior exact interfaces and failure tests

Physical rate-one swap walk P_(n,t)=exp[t(T_n-id)] with uniform unordered
pairs. Exact local alpha and joint tau, sigma=alpha tensor alpha external:
W_n(t)=[t(tau)-t(tau_t)]-[t(sigma)-t(sigma_t)].
|G_n-W_n(t)|<=8n exp[-t/(n-1)]. Common birth filtration aligns tau and
sigma; its representation residual can be O(log n/n^2) at a longer
endpoint, but signed central sum remains unbounded.

Actual rare event mixed kernel is FIRST order at singular support:
lim Gamma_ef(q)/q=Omega_A+2Omega_E-2Omega_B,
Omega(C,D)=H(C)+H(D)-H(C+D)=m H(event|newborn support).
Bob faithful at p>0 -> newborn Bob term zero.

Actual full-Choi T dictionary Kc(X)=Tdag(I_B tensor X)T,
H=TTdag=bar J>0, Tr_B H=I. Shorted-Choi on new input support Q:
S_Q=H_QQ-H_QP H_PP^-1 H_PQ. Actual birth maps CP TNI;
probability weights must remain. Effect may be superpolynomially small.

Full-rank repair epsilon=n^-3 of exact alpha,tau changes their gap by
at most 2n epsilon+7h2(epsilon)=O(n^-2), yet leaves only one birth block.
Thus birth count/adjacency alone cannot be the converse.

Actual parity destroys naked absolute subset expansions while signed sum
stays bounded. Actual local-root cat has birth effect <=(sqrt65/9)^k.
Individual exact-optimizer shuffle losses are extensive already at t~n;
keep joint-minus-external-local cancellation from the outset.

Soft beta_q=(1-q)sigma+q tau has root D<=log(1/q), but exact joint regret
b_n-t(beta_q)=(1-q)G_n-Delta_q, Delta in [-3h2(q),h2(q)]. No circular
payment of this joint regret. Root divergence does not automatically pay
desired physical per-cut comparison/recovery errors.

Read Round22 TARGET, RESUME, root/COMMON_BOUNDARY_AND_REMAINING_GAP.md,
history/PROOFS.md A22.9, scale/CROSS_AUDIT.md CA22.17-25 as needed.

## Main proof objective

Prove a quantitative, composable SIGNED comparison for actual reachable
matched conditional channels and external local optimizers. A possible
form w_l<=V_l-V_(l+1)+r_l, V>=0, V_0+sum r_l<=C_I n^beta (log n)^k,
beta<1. V must be independently specified physical information, not the
unknown future G or W renamed. Explicit slower dyadic-summable envelopes
or actual annulus estimates also acceptable; mere o(n) without an
effective summable modulus is insufficient.

Known conditional scale theorem: if actual per-WHOLE-slab defects obey
E_l<=A E_(l-1)+C1 n^beta, E0<=C0 n^beta, beta<1 and A finite, optimized
stopping c(n-1)lnn with c=(1-beta)/(1+ln(max(2,A))/theta),theta=1/(8e),
gives explicit polynomial T_G. Actual forcing hypothesis is unproved.
No main compute allocation to redoing scalar series or code enumeration.

## Roles and deliverables

A conditioning/: actual matched branch class and quantum-boundary closure;
exact composition, reachable structure, physical complexity/cost.
B compensation/: main weighted operator/information inequality linking
conditional joint advantage to P_R-P_C and true leakage. Derive new all-n
bound or sharp actual obstruction, then continue beyond first obstruction.
C regret/: construct legal external local comparisons, support-face
optimality, expected regret transport without hidden G. Amortized potential.
D audit/: adversarial actual high-rank states and independent proof checks;
matched pair, full rank, singular rare roots, parity, cat, selected-vs-Poisson
weight, all-parameter certificate scope.
Root: broad literature, independent proof routes, integration and stopping
decisions; final PDF+source archive saved persistently.

Each owned folder: PROOFS.md, LITERATURE.md, STATUS.json, meaningful
verifier/certificates where necessary. No Library uploads by agents.
Literature first: actual original full text, hypotheses and resource
conventions. New lead arXiv:2610.04831v1 has EOF potentials and one-step
amortization for DIFFERENT classical-feedback/randomness tasks; do not
replace quantum capacity with one-way net randomness. Also flagged
extensions arXiv:2008.02461 and environment observer quant-ph/9702049.
Broaden by mechanism to entropic amortization, quantum filtering/Doob,
operator Schur complements, approximate tensorization; keep at most two
physical inequality candidates active. No priority claims from absence of
search hits; 2504.02235v2 general CMI expansion failure is Conjecture3.

All-n results require analytic proof. Independent agent agreement is not
external peer review. If actual T_G stays open, state it plainly and give
the exact first remaining inequality. A rigorous negative result narrows
the allowed interface; it does not itself prove or disprove the tail.
