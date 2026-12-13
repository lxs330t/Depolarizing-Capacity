# Agent A — finite score comparison, rank barriers, and crossed physical boundaries

Date: 2026-10-24. This report concerns the actual depolarizing/singlet model unless a section explicitly names a different channel. All logarithms and entropies are base 2. None of the statements below proves an effective tail for G_n. The finite identities are independently reconstructed from entropy and relative entropy; no claim of literature priority is made.

## A1. Literature examined and the usable distinction

1. [Wu–Ma–Fullwood, On small perturbations of coherent information, 2507.16920v2](https://arxiv.org/html/2507.16920v2): read Section III, Criteria 1–3, and Appendix A's support/eigenvalue expansion. Their framework distinguishes regular perturbations from logarithmic entropy singularities. Our objective is 2I_c−S(input), rather than I_c; the input entropy singularity is indispensable. The rank-barrier theorem below is proved directly and does not import a coherent-information criterion unchanged.
2. [Dong–Leng, Quantum score matching with applications to learning thermal states, 2609.28391v1](https://arxiv.org/html/2609.28391v1): read Section 3 and Appendix C.4's uniform high-temperature Hessian argument, especially Lemma 28 and its row/column summability. Their dimension-uniform conclusion uses bounded interaction degree, locality and high temperature. No corresponding regularity of the optimized input or modular Hamiltonian has been proved here. Thus the useful operation is to prove summability of the actual score responses, not to assume that any physical noise makes those responses local.
3. [Hirche, Quantum estimation, channel orders, and private capacity, 2610.03706v1](https://arxiv.org/html/2610.03706v1): read Section 3's channel-order/tensorization definitions and the BKM comparison route. Standard complete order compares the same two channels under the same memory at every replacement. Our mixed-sign score creates different receiver/environment conditioning systems; the erasure calculation below explicitly isolates this distinction.
4. [Stengele et al., Modified logarithmic Sobolev inequalities for CSS codes, 2510.03090v2](https://arxiv.org/html/2510.03090v2): read the stated Dobrushin–Shlosman assumptions, Sections 2.2 and 5's comparison setup. Their conditional expectations are tied to a Gibbs model with a verified correlation-decay condition. Complete singlet covariance alone is not this assumption, so their approximate tensorization does not directly settle our signed score.

The research direction retained is a finite, optimizer-calibrated comparison that keeps the actual crossed quantum boundaries. A generic local-gradient theorem or an ordinary common-memory comparison is insufficient.

## A2. Exact finite score identity and what local optimality actually gives

For a finite-dimensional channel F:A→B, complementary E=F^c, and a state ρ faithful on a face Q, define on the relevant supports

\[
A_F(\rho)=\log_2\rho-2F^\dagger(\log_2F\rho)
 +2E^\dagger(\log_2E\rho).
\tag{A1}
\]

All comparison states σ in this subsection are supported in Q. The output reference states are faithful on F(Q) and E(Q), so all finite relative entropies below exist. The scalar identity is

\[
\operatorname{Tr}\rho A_F(\rho)=t_F(\rho).
\tag{A2}
\]

Expanding each entropy through
S(σ)−S(ρ)=−Tr(σ−ρ)log₂ρ−D(σ||ρ), one obtains

\[
\boxed{
t_F(\sigma)-t_F(\rho)
=\operatorname{Tr}(\sigma-\rho)A_F(\rho)
 +D(\sigma\|\rho)+2D(E\sigma\|E\rho)
 -2D(F\sigma\|F\rho).
}
\tag{A3}
\]

This is a finite identity, not a Taylor approximation. The input relative entropy has a positive sign. In particular, it is not legitimate to replace the last three terms by a one-sided metric comparison that ignores their common direction.

By data processing D(Fσ||Fρ)≤D(σ||ρ) and nonnegativity of D(Eσ||Eρ),

\[
t_F(\sigma)-t_F(\rho)
\ge\operatorname{Tr}(\sigma-\rho)A_F(\rho)-D(\sigma\|\rho).
\tag{A4}
\]

This gives the explicit Gibbs/mirror comparison used independently by Agent C. Namely, put

\[
Z_\rho=\operatorname{Tr}_Q\exp[\ln\rho+(\ln2)A_F(\rho)],
\qquad
\sigma_\rho=Z_\rho^{-1}\exp[\ln\rho+(\ln2)A_F(\rho)].
\]

Then D(σρ||ρ)=Trσρ A_F(ρ)−log₂Zρ, and (A4) yields

\[
t_F(\sigma_\rho)-t_F(\rho)
\ge\log_2 Z_\rho-t_F(\rho)\ge0.
\tag{A5}
\]

The last inequality follows from the Gibbs variational formula evaluated at ρ. No uniform lower eigenvalue is needed. But the construction stays in Q and can have zero credit at a suboptimal local maximum; A3–A5 are not global optimizer certificates.

At a local maximum in the relative interior of Q, variations H=H† with TrH=0 supported on Q give

\[
Q A_F(\rho)Q=t_F(\rho)Q.
\tag{A6}
\]

The second-order necessary condition is

\[
Q_\rho(H)+2Q_{E\rho}(EH)-2Q_{F\rho}(FH)\le0,
\tag{A7}
\]

where Q denotes the natural-log BKM quadratic form from COMMON.md. If ρ is a global maximum **on that face**, A3 and A6 give the stronger finite condition

\[
\boxed{D(\sigma\|\rho)+2D(E\sigma\|E\rho)
\le2D(F\sigma\|F\rho)\quad(\operatorname{supp}\sigma\subseteq Q).}
\tag{A8}
\]

For a faithful optimizer on the entire input, A8 holds for all input states. This is an exact characterization of its optimizer calibration; it supplies no optimizer-independent tensorization by itself.

One may combine the input and environment quadratic forms in the actual flagged channel

\[
M(\xi)=\tfrac13\xi\oplus\tfrac23E(\xi).
\]

Then Q_M=(Q_A+2Q_E)/3, so A7 is Q_F≥(3/2)Q_M. This correctly shows why an isolated optimal environment-observable lift does not match the score. Tensor powers of M contain crossed flags and are not the same channel as (1/3)id⊕(2/3)E^{⊗n}; A5's complete-memory counterexample below makes the resulting obstruction explicit.

## A3. Actual depolarizing score has rank barriers and extensive nonglobal local maxima

Let

\[
h_4(p)=h_2(p)+p\log_2 3,
\quad\beta_n=(2p/3)^n,
\quad d_n=\dim A_n.
\]

Two physical facts hold for every input ρ on A_n:

\[
K_n(\rho)\succeq\beta_n I_{2^n},
\qquad S(K_n^c\rho)\le n h_4(p).
\tag{A9}
\]

The first follows by writing N_p=λ id+(1−λ)R with λ=1−4p/3 and R(X)=Tr(X)I₂/2; the term in which every site is replaced equals β_n I. For the second, use the actual Pauli Stinespring bath. Its diagonal is the input-independent product error distribution w_P. Dephasing increases entropy, so the bath entropy is at most H(w)=n h_4(p). A minimal complementary representation is related by a fixed isometry and has the same entropy.

Fix 1≤r<d_n. Given any input ρ, let ε be its spectral mass beyond its r largest eigenvalues and write

\[
\rho=(1-\varepsilon)\rho_r+\varepsilon\sigma,
\qquad\rho_r\sigma=0,
\qquad\operatorname{rank}\rho_r\le r.
\tag{A10}
\]

For ε=0 the desired bound is equality. For 0<ε<1, entropy concavity at the faithful Bob state Kρ_r gives its supporting-hyperplane upper bound

\[
S(K\rho)-S(K\rho_r)
\le-\varepsilon\operatorname{Tr}[K(\sigma-\rho_r)\log_2K\rho_r]
\le\varepsilon\log_2\beta_n^{-1}.
\tag{A11}
\]

The last step bounds the difference of two state expectations by the oscillation of log₂Kρ_r, at most log₂β_n^{-1}. Environment concavity and (A9) give

\[
S(E\rho)-S(E\rho_r)
\ge\varepsilon[S(E\sigma)-S(E\rho_r)]
\ge-\varepsilon n h_4(p).
\tag{A12}
\]

The orthogonal spectral splitting gives exactly

\[
S(\rho)-S(\rho_r)
=h_2(\varepsilon)+\varepsilon[S(\sigma)-S(\rho_r)]
\ge h_2(\varepsilon)-\varepsilon\log_2r.
\tag{A13}
\]

Combining A11–A13 proves

\[
\boxed{
t_K(\rho)\le t_K(\rho_r)
 +C_{n,r}(p)\varepsilon-h_2(\varepsilon),
\quad
C_{n,r}(p)=2n\log_2\frac3{2p}+2nh_4(p)+\log_2r.
}
\tag{A14}
\]

This is a uniform, finite state inequality for actual K_n. It uses no numerical envelope, derivatives at a singular input or hidden spectral floor.

Define the compact rank-constrained optimization

\[
M_r(n,p)=\max_{\operatorname{rank}\rho\le r}t_{K_n}(\rho).
\tag{A15}
\]

Every maximizer ρ* of A15 is a **nonstrict local maximum in the full state space**. Indeed, set δ₀=2^{−C_{n,r}(p)−1}. If a state ρ has spectral tail 0<ε<δ₀, then h₂(ε)≥εlog₂(1/ε)>(C_{n,r}+1)ε, so A14 gives t_Kρ<M_r. If ε=0, the definition gives t_Kρ≤M_r. For any state at trace distance δ<δ₀ from ρ*, Ky Fan's principle gives

\[
\varepsilon=1-\sum_{j=1}^r\lambda_j(\rho)
\le1-\operatorname{Tr}(\operatorname{supp}\rho^*\,\rho)
\le\tfrac12\|\rho-\rho^*\|_1=\delta.
\]

Thus no state in that neighborhood has score above M_r. Flat directions inside rank≤r are allowed, hence “nonstrict” is essential.

This is not limited to pure-state traps. Physical unitality gives S(Kρ)≥Sρ, while A9 bounds the environment. For any flat rank-r input,

\[
t_K(\rho)\ge\log_2r-2nh_4(p).
\]

Also t_Kρ=Sρ−2I(R:E)≤Sρ≤log₂r. Therefore

\[
\boxed{\log_2r-2nh_4(p)\le M_r(n,p)\le\log_2r,}
\tag{A16}
\]

and

\[
a_n\ge\log_2d_n-2nh_4(p).
\tag{A17}
\]

For **fixed** p>0 satisfying h_4(p)<1/4, take r_n=⌊2^{n/2}⌋. Since d_n=binom(n,n/2)/(n/2+1) and log₂d_n=n−O(log n), large even n give

\[
M_{r_n}\ge n(1/2-2h_4(p))-O(1)>0,
\]

\[
a_n-M_{r_n}\ge n(1/2-2h_4(p))-O(\log n)>0.
\tag{A18}
\]

The local maximizers have positive extensive score and exponential rank, because log₂rankρ*≥t_Kρ*=M_r. Yet they remain separated from the global maximum by an extensive deficit. Their proved local neighborhood is exponentially thin in n, which is sufficient to disprove any claim that local stationarity or local maximality itself certifies global near optimality.

**Interpretation and limits.** Finite support-changing comparisons are necessary for a global argument; mirror updates restricted to a face can miss a much better face. This is a general actual-model local-search obstruction, not a positive-G_n counterexample and not evidence against an effective G_n tail. Actual joint competitors may already exclude some of these trapped states through explicit local credit; that is the precise extra comparison still required. Constants in A14 are deliberately not optimized.

## A4. Exact physical crossed-boundary increment

Take any two actual channels K:A₁→B₁ and L:A₂→B₂, with their actual environments E₁,E₂. After the first isometry the state is on M A₂ with M=B₁E₁ isometric to A₁. The second channel acts on A₂ and leaves M intact. Define

\[
\theta_L
=2S(B_2\mid B_1)-2S(E_2\mid E_1)-S(A_2\mid B_1E_1).
\tag{A19}
\]

The score chain rule is exactly

\[
t_{K\otimes L}(\tau)=t_K(\tau_1)+\theta_L.
\tag{A20}
\]

Here S(A₂|B₁E₁)=S(A₂|A₁) by the first isometry. Thus there is no free reference, duplicate input or removal of either block's noise.

For a common memory M, let

\[
T_L(A_2\mid M)
=2S(B_2\mid M)-2S(E_2\mid M)-S(A_2\mid M).
\tag{A21}
\]

Using S(X|C)−S(X|CD)=I(X:D|C) twice in A19 gives

\[
\boxed{
\theta_L=T_L(A_2\mid M)+\mathcal X_{K\to L},
\quad
\mathcal X_{K\to L}
=2I(B_2:E_1\mid B_1)-2I(E_2:B_1\mid E_1).
}
\tag{A22}
\]

This separates a common-memory score from the genuinely **crossed physical boundary**. It identifies exactly what a complete same-memory estimate leaves unpaid. The two conditional mutual informations in X must not be separately maximized or replaced by absolute values.

For known local comparison inputs ζ₁,ζ₂, the following identity contains no unknown optimum:

\[
\begin{aligned}
t_{K\otimes L}(\tau)-t_K(\zeta_1)-t_L(\zeta_2)
={}&\mathcal X_{K\to L}
-[t_K(\zeta_1)-t_K(\tau_1)]\\
&-[t_L(\zeta_2)-T_L(A_2\mid M)].
\end{aligned}
\tag{A23}
\]

A new converse based on this representation must compare X with the two **same-state** bracketed credits, with an explicit remainder. Bounding T_L alone leaves X unconstrained. A23 is an exact diagnostic interface, not such a new bound.

## A5. Complete anchored reverse SDPI still does not tensorize this score

This section uses a **different channel**, the qudit erasure channel, solely to test the scope of a proposed method. It does not refute an actual K_n inequality. The three-qutrit code and the basic erasure-score nonadditivity mechanism were already used in R28; the purpose here is to test the specific proposed complete anchored comparison and to isolate its crossed-boundary remainder, not to count the old nonadditivity example as a new discovery.

Let B_u(ρ)=(1−u)ρ⊕u|e⟩⟨e| and E_u(ρ)=uρ⊕(1−u)|e⟩⟨e|. For every memory C, every state ω_CA, and every faithful ρ_A, put

\[
D_A=D(\omega_{CA}\|\omega_C\otimes\rho_A).
\]

Because the retained/erased flags are orthogonal and have the same state-independent probabilities in the two hypotheses,

\[
D_B=(1-u)D_A,
\qquad D_E=uD_A.
\tag{A24}
\]

Thus for all u≤1/4,

\[
\boxed{D_A+2D_E\le2D_B,}
\tag{A25}
\]

for arbitrary input–memory correlations, not only near a local optimizer. The memory reference here is the actual ω_C; this is an anchored same-memory statement. It is not the usual complete relative-entropy order between two channels on arbitrary pairs, and should not be named as that order.

Single use has

\[
t_{B_u}(\rho)=(1-4u)S(\rho),
\quad a_1=(1-4u)\log_2d\quad(u<1/4),
\tag{A26}
\]

whose optimizer I_d/d is faithful.

For d=3, use the explicit three-qutrit encoding

\[
|s_L\rangle=3^{-1/2}\sum_{r\in\mathbb F_3}|r,r+s,r+2s\rangle,
\quad s\in\mathbb F_3,
\quad\pi=\tfrac13\sum_s|s_L\rangle\langle s_L|.
\tag{A27}
\]

It corrects any single known erasure: tracing any one output kills off-diagonal r,r' terms in a fixed codeword, and tracing the remaining coordinate in a cross-codeword block forces s=s'. Equivalently, for every one-qutrit O, V†O_iV=(TrO/3)I_L. The full reference is consequently independent of any single output. Every two-qutrit output recovers the logical qutrit by purity/complementarity, or by inverting the two displayed affine coordinates.

For the maximally mixed logical input, input entropy is log₂3. Zero or one physical erasure yields coherent information +log₂3; two or three erasures yield −log₂3 because the complementary surviving subset recovers the input while the receiver is decoupled. Hence

\[
t_{B_u^{\otimes3}}(\pi)
=[1-12u^2+8u^3]\log_2 3.
\tag{A28}
\]

Take the exact rational u=2/9. Then

\[
t_{B_u^{\otimes3}}(\pi)=\frac{361}{729}\log_2 3,
\qquad3a_1=\frac{243}{729}\log_2 3,
\tag{A29}
\]

so the excess is 118 log₂3/729>0 although A25 holds with arbitrary quantum memory and a faithful single-use optimizer. This is a direct counterexample to inferring score tensorization from that complete anchored comparison.

The crossed-boundary calculation identifies the missing term explicitly. Split the first **two** erasure channels as K and the third as L. For π, all one-qutrit marginals are I₃/3, all two-qutrit marginals are I₉/9, and S(π)=log₂3. Therefore

\[
t_K(\pi_{12})=2(1-4u)\log_2 3,
\quad
T_L(A_3\mid B_{12}E_{12})=-(1-4u)\log_2 3.
\tag{A30}
\]

To compute X, average over the erasure patterns of the first pair. If both are received, probability (1−u)², E₁ is trivial and the contribution to X is −4u log₂3. If both are erased, probability u², B₁ is trivial and the contribution is +4(1−u)log₂3. If one is received and one erased, each conditional mutual information before the third channel equals I(A₃:A_j|A_i)=2log₂3; the difference after the third erasure is 4(1−2u)log₂3. The total mixed-pattern probability is 2u(1−u). Thus

\[
\begin{aligned}
\mathcal X_{K\to L}
={}&-4u(1-u)^2\log_2 3+4u^2(1-u)\log_2 3\\
&+8u(1-u)(1-2u)\log_2 3\\
={}&4u(1-u)(1-2u)\log_2 3.
\end{aligned}
\tag{A31}
\]

At u=2/9, X=280 log₂3/729. A20–A22 give

\[
\frac{162}{729}\log_2 3
-\frac{81}{729}\log_2 3
+\frac{280}{729}\log_2 3
=\frac{361}{729}\log_2 3.
\]

The common-memory conditional score is below the local optimum by 162 log₂3/729; the crossed physical term exceeds that deficit by exactly the superadditive excess. Thus the failure is not a missing quantum-reference qualification in A25: it is the change from common to different physical conditioning systems.

## A6. Consequence for the actual main target

1. The finite score identity A3 and explicit Gibbs comparison are valid building blocks for local credit. They must be supplemented by finite support-changing comparisons; A14–A18 show that local stationarity has extensive false positives in the actual model.
2. A same-memory BKM/relative-entropy inequality, even with arbitrary quantum reference, is not enough for this mixed-sign objective. A19–A23 isolate the actual crossed-boundary quantity that remains.
3. The main unproved comparison is now concrete: exploit actual Pauli weights and complete singlet compression to compare X (or its branch/history version) with constructible conditional/local score credits, while keeping both noisy boundaries. No upper bound sufficient for a G_n tail has been proved here.
4. The rank theorem does not force a switch to exhaustive coding. It instead explains why a finite operator/entropy comparison must cross input faces or bound their advantage at once. The actual weighted-kernel proof still needs this global ingredient.

Independent checks: Agent E audited A14's constants, Ky Fan tail bound and the nonstrict local-maximum quantifier. The root checked the fixed-p extensive-rank specialization. These are mathematical cross-checks within this team, not external peer review or a formal proof assistant certificate. No numerical scan was used.

## A7. Balanced actual probes: exact finite credit and the correctly centered quadratic price

This section uses Agent B's balanced actual instrument, with its algebra reproduced here to specify the entropy calculation. Let X=X† preserve A_n, with an actual k-site bath intertwiner T satisfying (I_B⊗T)W=WX. Choose M>||T|| and |ε| small enough that I±εX are positive. Set

\[
c=(1+\varepsilon^2M^2)^{-1/2},\quad
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon T),\quad
Y=(M^2I-T^\dagger T)^{1/2},\quad A_f=\varepsilon cY.
\tag{A32}
\]

For negative ε the sign of A_f is irrelevant. Directly,
Σ_z A_z†A_z=c²[I+ε²T†T+ε²(M²I−T†T)]=I. The success branches have canonical channel K and input filters I±εX. The failure input effect is ε²c²V with V=M²I−X²>0.

Fix any input ρ, its complete purifier ψ_RA, and put

\[
\sigma^{RB}=({\rm id}_R\otimes K)(\psi),\quad
m=\operatorname{Tr}\rho X,\quad s=\operatorname{Tr}\rho X^2,\quad v=M^2-s>0.
\tag{A33}
\]

Define unnormalized response matrices

\[
\Gamma_1^{RB}=({\rm id}\otimes K)
 [(I\otimes X)\psi+\psi(I\otimes X)],
\quad
\Gamma_2^{RB}=({\rm id}\otimes K)
 [(I\otimes X)\psi(I\otimes X)].
\tag{A34}
\]

For Q=R,B,RB use the corresponding partial traces. The exact success probabilities and posterior states are

\[
q_\pm=\frac{c^2}2z_\pm,\quad
z_\pm=1\pm2\varepsilon m+\varepsilon^2s,
\quad
\sigma_{Q,\pm}=\frac{\sigma_Q\pm\varepsilon\Gamma_{1,Q}
 +\varepsilon^2\Gamma_{2,Q}}{z_\pm}.
\tag{A35}
\]

The failure probability is η=ε²c²v. A nonselective environment operation leaves RB unchanged, so its normalized failure posterior is exactly

\[
\boxed{f_Q=\frac{M^2\sigma_Q-\Gamma_{2,Q}}v,}
\tag{A36}
\]

which is independent of ε. Positivity follows alternatively from its physical expression using Y. The normalized failure input is ρ_f=V^{1/2}ρV^{1/2}/v and its canonical channel is

\[
W_f=(I\otimes Y)WV^{-1/2},
\tag{A37}
\]

also independent of ε. Thus one can choose a fixed legal completion ζ_f for this actual failure input/channel, rather than hiding an ε-dependent change in the comparison.

The correctly centered first-order variation is

\[
\Delta_Q=\Gamma_{1,Q}-2m\sigma_Q,
\quad \operatorname{Tr}\Delta_Q=0,
\tag{A38}
\]

and σ_Q,±=σ_Q±εΔ_Q+O(ε²). In particular,

\[
\Delta_B=K(\{X,\rho\}-2m\rho),
\quad
\Delta_R=2[\sqrt\rho(X-mI)\sqrt\rho]^T.
\]

The success ensemble is **not** centered at the original input:

\[
q_+\rho_++q_-\rho_-=c^2(\rho+\varepsilon^2X\rho X).
\tag{A39}
\]

Ignoring the order-ε² drift in A39 changes the finite score calculation at the same order as the desired gain.

For actual p>0, σ_B is faithful by A9. On the reference face suppρ_R, σ_R is faithful by definition; σ_RB is faithful on suppρ_R⊗B because the Choi matrix of K_n is a compression of the strictly positive Choi matrix of N_p^{⊗n}. Congruence by the purification's invertible Schmidt matrix preserves strict positivity. Hence all relative entropies and the BKM forms in the next formula are finite, including for a rank-deficient original input when restricted to its reference face.

The record identity I(Q:Z)=Σ_z q_zD(σ_Q,z||σ_Q), together with the fixed-state second-order expansion of relative entropy, yields

\[
\boxed{
\lim_{\varepsilon\to0}\frac{I(Q:Z)}{\varepsilon^2}
=\frac{Q_{\sigma_Q}(\Delta_Q)}{2\ln2}
 +vD(f_Q\|\sigma_Q).
}
\tag{A40}
\]

Proof: each success divergence equals ε²Qσ(Δ)/(2ln2)+o(ε²), q_±→1/2, and q_f/ε²→v while f_Q is fixed. The exact reference marginal σ_Q is unchanged because the bath operation is trace preserving. This proof has no ε²logε term. It is pointwise in n,ρ,X,M; no uniform Taylor remainder over spectra or n is asserted.

For the actual score price P=I(R:Z)+2I(R:Z|B), and I(R:Z|B)=I(RB:Z)−I(B:Z), A40 gives

\[
\boxed{
p_X(\rho):=\lim_{\varepsilon\to0}\frac{\mathcal P_\varepsilon}{\varepsilon^2}
=\frac{Q_{\sigma_R}(\Delta_R)+2Q_{\sigma_{RB}}(\Delta_{RB})
 -2Q_{\sigma_B}(\Delta_B)}{2\ln2}
 +v\left[D(f_R\|\sigma_R)+2D(f_{RB}\|\sigma_{RB})
 -2D(f_B\|\sigma_B)\right].
}
\tag{A41}
\]

Both displayed groups are nonnegative: BKM monotonicity under Tr_R gives Q_RB≥Q_B, while relative-entropy DPI gives D(f_RB||σ_RB)≥D(f_B||σ_B). This is a coupled physical-price calculation with the actual failure state. It does not replace the failure channel by an ideal erasure, nor the score by an unrelated lift defect.

Now choose any explicit legal failure completion ζ_f and define its **actual** completion loss

\[
\ell_f=t_{F_f}(\rho_f)-t_K(\zeta_f)\le\mathfrak C_k.
\tag{A42}
\]

Set ζ_±=ρ_±. The exact matched score identity gives

\[
\boxed{
\sum_{z=+, -,f}q_z[t_K(\zeta_z)-t_K(\rho)]
=\mathcal P_\varepsilon-\eta\ell_f.
}
\tag{A43}
\]

Consequently a finite selector among {ρ,ζ_+,ζ_−,ζ_f} has certified credit at least

\[
\left[\mathcal P_\varepsilon-\eta\ell_f\right]_+,
\tag{A44}
\]

and its small-ε credit divided by ε² has liminf at least [p_X(ρ)−vℓ_f]_+. This supplies a concrete direction test: use the same balanced physical probe and its actual completion loss to test whether its quadratic price becomes positive local credit. The coarse sufficient criterion p_X>vC_k can be replaced by the sharper p_X>vℓ_f once the explicit completion is evaluated. No unknown a_n appears.

If ρ is an exact global optimizer, all the candidate root scores are at most t_Kρ, so A43 implies P_ε≤ηℓ_f≤ηC_k, and

\[
p_X(\rho)\le v\mathfrak C_k.
\tag{A45}
\]

For a near optimizer with fixed deficit δ>0, one only has P_ε≤δ+ηC_k; dividing by ε² is not useful. A45 must not be asserted after silently discarding δ. For a joint optimizer, the analogous conclusion requires Agent D's independently proved spectator-stable branch comparison, with the actual joint reference and unchanged physical second block.

The balanced probe is genuine progress in matching the quadratic cost and signal scales. A43 remains a local-credit selection rule; no argument here shows that such selected probes cover every positive terminal U_T. That same-probe coverage remains the new global theorem needed for the G_n tail.

Agent E independently checked A32–A45: reference-face faithfulness, fixed failure posterior and its positivity, centered success quadratic term, the signs and factor 1/(2ln2), actual finite selector identity, and the restriction of A45 to exact optimizers. In particular the failure relative-entropy term cannot be dropped and the expansion is not a uniform spectral/n estimate.
