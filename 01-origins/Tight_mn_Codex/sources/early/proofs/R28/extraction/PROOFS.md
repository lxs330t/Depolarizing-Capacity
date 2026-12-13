# A28: Input correlation destruction and physically realizable bath curvature

Date: 2026-10-24. Agent A. All entropies use bits. This file proves finite-dimensional structural lemmas, not an effective upper bound on the complete optimized gain tail. The full singlet space and the actual complete depolarizing complement are retained.

## 1. Fixed objects and provenance

For even n let A_n be the complete n-spin SU(2) singlet space, V_n its physical isometric embedding, and

\[
K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},\qquad
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\quad 0<p<1/4.
\tag{A28.1}
\]

The score is t_K(rho)=S(rho)-2 I(R:E), with R completely purifying the particular input. Let a_n=max t_K. For a joint input tau on A_1 tensor A_2, with A_i copies of A_n, write beta=tau_1 tensor tau_2, c=I(A_1:A_2)_tau, delta_i=a_n-t_K(tau_i), and

\[
g_n(\tau)=t_{K\otimes K}(\tau)-2a_n
=2\Delta\ell(\tau)-c-\delta_1-\delta_2.
\tag{A28.2}
\]

The earlier exact full-input heralded recovery coefficient alpha_*(K), its SDP, multiplicativity, and its exponential limitation for K_n are already proved in Round 25, kernel/PROOFS.md Section 3. They are inherited here and not claimed as new. Round 27 proves that a physical k-site efficient bath cut obeys

\[
\overline\delta^{\rm br}+\mathcal W(\rho)
\le\delta_K(\rho)+\widehat C_k,\qquad
\widehat C_k\le4k+11\log_2(k+1),
\tag{A28.3}
\]

where P=I(R:J)+2I(R:J|B), W=P+I(R:J). Its product-reference curvature is B_W=W_1(tau_1)+W_2(tau_2)-W_12(tau). The conditional-price component I(R:J|B) is separately concave with additive product tangent, by the pure dilation identity

\[
I(R:J\mid B)=S(J\mid B)+S(J\mid E').
\tag{A28.4}
\]

Thus its product-reference curvature is nonnegative. This follows with the same support-face convention as Round 27; it does not require stationary marginals.

## 2. Exact information-gain identity for a fixed efficient input instrument

Let M={M_j:A_1 to A_1'} be an efficient input instrument, so sum_j M_j^dagger M_j=I. Let D_j=M_j^dagger M_j. For any state rho, put p_j=Tr D_j rho and rho_j=M_j rho M_j^dagger/p_j. Define the entropy reduction

\[
\mathcal J_M(\rho)=S(\rho)-\sum_jp_jS(\rho_j).
\tag{A28.5}
\]

For a full purification psi_RA of rho, the normalized postmeasurement R A' state is pure for every retained record j. Therefore the R and A' posterior spectra agree, and

\[
I(R:J)=S(\rho_R)-\sum_jp_jS(\rho_{R|j})
=\mathcal J_M(\rho).
\tag{A28.6}
\]

This is the standard entropy-reduction/purifying-reference identity for efficient measurements, not a new definition of measurement information. The complete reference is essential. An instrument with discarded multiple Kraus outcomes is not automatically covered unless refined or its residual quantum output is explicitly retained.

Let omega_{A_1' J A_2}=(M tensor id)(tau). Its A_2 marginal remains tau_2. Applying (A28.5) to the first marginal and to the joint input gives

\[
\begin{aligned}
\mathcal J_M(\tau_1)-\mathcal J_{M\otimes\mathrm{id}}(\tau)
&=S(\tau_1)-S(\tau)
 +\sum_jp_j[S(\tau_{A_1'A_2|j})-S(\tau_{A_1'|j})]\\
&=-S(A_2\mid A_1)_\tau
 +\sum_jp_j S(A_2\mid A_1')_{\omega_j}\\
&=I(A_1:A_2)_\tau-I(A_1'J:A_2)_\omega.
\end{aligned}
\tag{A28.7}
\]

Define the last quantity as d_M(tau). It is nonnegative by DPI for the instrument channel A_1 to A_1'J. It depends on the complete input correlation and its disturbance, not just the marginal outcome probabilities. It is a measurement-dependent mutual-information loss; minimizing over measurements gives discord-related notions, whereas we will sometimes maximize disturbance, so it must not be identified with the usual minimized discord.

For ideal product instruments M_1 tensor M_2, the corresponding exact identity is

\[
B_{I(R:J)}
=c-I(A_1'J_1:A_2'J_2)_\omega+I(J_1:J_2)_\omega.
\tag{A28.8}
\]

Indeed the entropy of each flagged output is H(J_i)+sum_j p_ij S(omega_{i|j}), and the joint flagged entropy is H(J_1J_2)+sum_jk p_jk S(omega_{12|jk}). Substituting these three cq entropy formulas into (A28.5) gives (A28.8), with the stated positive sign of I(J_1:J_2). Thus bath outcome correlation alone is not the relevant input curvature either.

## 3. Actual heralded implementation needs measurement effects, not full quantum recovery

Let E be the actual full environment of K. Suppose there are positive operators E_j on E with

\[
\sum_j E_j\preceq I_E,\qquad
K^{c\dagger}(E_j)=sD_j,\qquad 0<s\le1.
\tag{A28.9}
\]

Use the efficient bath instrument L_j=sqrt(E_j), together with L_f=sqrt(I-sum_j E_j). This is a physical instrument on the true environment; no free Pauli pinching or input access has been introduced. Its input effects are sD_j and (1-s)I. Its record H consists of a failure outcome f or a success outcome j.

The success flag S has probability s independent of the input and of every purifying reference: its effect is sI. On failure the canonical posterior input is exactly rho; on success j it has the same nonzero spectrum as M_j rho M_j^dagger/p_j. The latter statement follows from the polar decomposition of M_j and from the canonical input effect sqrt(D_j). Consequently

\[
I(R:H)_\rho=s\mathcal J_M(\rho).
\tag{A28.10}
\]

Equivalently, expand the average posterior entropy:

\[
S(\rho)-(1-s)S(\rho)-s\sum_jp_jS(\rho_j)
=s\mathcal J_M(\rho).
\]

Apply the same fixed actual instrument to tau_1 and to tau, keeping the respective complete purifiers. If block 2 has the identity instrument, then (A28.7) implies

\[
\boxed{B_{I(R:H)}=s d_M(\tau).}
\tag{A28.11}
\]

Using W=2 I(R:H)+2 I(R:H|B), P=I(R:H)+2 I(R:H|B), and (A28.4), we obtain

\[
\boxed{B_P\ge s d_M(\tau),\qquad B_W\ge2s d_M(\tau).}
\tag{A28.12}
\]

This is a positive extraction theorem for the same actual bath cut and the same product-reference input pair. It distinguishes input-correlation disturbance from ordinary record discrimination. It does not assert that d_M is a sufficiently large fraction of the gain for a low-cost M.

When the bath effects in (A28.9) act only on a fixed physical subset C of k spins, the same actual operation is covered by Round 27. Since block 2 has no cut, B_W=W_1-W_12. Combining (A28.3) and (A28.12), without dropping negative terms first, gives

\[
\boxed{
2s d_M(\tau)+\overline\delta_1^{\rm br}+\mathcal W_{12}(\tau)
\le\delta_1+\widehat C_k.
}
\tag{A28.13}
\]

Thus the extraction, branch reoptimization, and joint price in this formula really belong to the same experiment. Neither tau_1 nor tau_2 is assumed near-optimal.

## 4. Exact task-specific semidefinite certificate

For the actual K_n the positive Gram/Choi congruence, already established in Round 25, permits a fixed bath coordinate identification

\[
K^c(H)=C^{1/2}(I_B\otimes H)C^{1/2},\qquad
C\succ0,\quad\operatorname{Tr}_B C=I_A.
\tag{A28.14}
\]

For a fixed input POVM D={D_j}, define s_D(K) as the largest s for which (A28.9) holds. Write X_j=C^{1/2}E_j C^{1/2}. Taking the adjoint in (A28.14) shows exactly, without relaxation,

\[
\boxed{
s_D(K)=\max\left\{s:\ X_j\succeq0,
\ \sum_jX_j\preceq C,
\ \operatorname{Tr}_B X_j=sD_j\ \forall j,\ s\ge0\right\}.
}
\tag{A28.15}
\]

Conversely a feasible solution yields E_j=C^{-1/2}X_j C^{-1/2} and the actual bath instrument above. Summing the partial trace constraints gives sI<=I, hence s<=1. The feasible set is compact after allowing zero operators; therefore the maximum is attained. It is strictly positive: if b=dim B and g>0 is small enough that g I_B tensor I_A <=C, then X_j=g I_B tensor D_j is feasible with s=bg.

A dual, useful for upper certificates, is

\[
\boxed{
s_D(K)=\inf\left\{\operatorname{Tr}CY:\ Y\succeq0,\quad
Y\succeq I_B\otimes Z_j\ \forall j,\quad
\sum_j\operatorname{Tr}Z_jD_j\ge1\right\},
}
\tag{A28.16}
\]

where Z_j are Hermitian. To see the signs, the primal Lagrangian is

\[
\begin{aligned}
L&=s+\operatorname{Tr}Y(C-\sum_jX_j)
 +\sum_j\operatorname{Tr}Z_j(\operatorname{Tr}_B X_j-sD_j)\\
&=\operatorname{Tr}CY
 +\sum_j\operatorname{Tr}X_j(I_B\otimes Z_j-Y)
 +s[1-\sum_j\operatorname{Tr}Z_jD_j].
\end{aligned}
\tag{A28.17}
\]

The supremum over X_j>=0 and s>=0 is finite under precisely the dual conditions. Strict dual feasibility follows by taking every Z_j=zI_A with z>1/dim A and Y=(z+epsilon)I. Primal feasibility and boundedness then give strong duality by finite-dimensional SDP duality. No numerical solution is asserted here.

If D_j=d_j |v_j><v_j| has rank one, positivity and its rank-one partial trace force

\[
X_j=G_j\otimes |v_j\rangle\langle v_j|,\qquad
G_j\succeq0,\quad\operatorname{Tr}G_j=sd_j.
\tag{A28.18}
\]

Proof: X_j has zero expectation on every vector in B tensor v_j^perp; positivity then makes that entire subspace its kernel. On B tensor span(v_j), X_j has exactly the displayed form.

The full-input recovery SDP uses one common G with G tensor I_A<=C. It gives a feasible point X_j=G tensor D_j in (A28.15), so

\[
s_D(K)\ge\alpha_*(K).
\tag{A28.19}
\]

The converse inequality need not hold. Measurement simulation only needs the chosen effects, not preservation of all quantum coherence. This is the task-specific distinction relevant to the extraction problem.

Physical support can be imposed directly before the Gram transformation:

\[
E_j=E_{j,C}\otimes I_{E_{C^c}},\qquad
V_n^\dagger[I_{C^c}\otimes(\mathcal N_p^c)^{\otimes k\dagger}(E_{j,C})]V_n=sD_j.
\tag{A28.20}
\]

Together with E_j,C>=0 and sum E_j,C<=I, this is again an exact finite SDP. A global feasible certificate does not automatically satisfy (A28.20), and a small number of outcomes is not a substitute for physical support.

## 5. A strict distinction within the actual full-singlet family

Put q=4p/3. The exact physical decomposition

\[
\mathcal N_p=(1-q)\operatorname{id}+q\mathcal R_2,
\qquad\mathcal R_2(H)=\operatorname{Tr}(H)I_2/2
\tag{A28.21}
\]

has a Stinespring realization in which, on the replacement branch, Bob has one half of a fixed maximally entangled state and the environment has the original input as a separate tensor factor. A minimal actual Stinespring dilation can be transformed to this nonminimal dilation by a fixed environment isometry. Projecting onto that branch is therefore an actual environment instrument, not a classical flag assumed free at Bob. Its success probability q is scalar on the input. Across k fixed physical spins the all-replacement event heralds the entire input on those spins with probability q^k, independent of the full reference. It therefore realizes any efficient input POVM on those k spins with s=q^k.

For n>=4, fix a physical pair (u,v). Its singlet/triplet projectors preserve the full n-spin singlet space, because they commute with collective SU(2). Hence

\[
D_0=V_n^\dagger P_{uv,0}V_n,\qquad D_1=I-D_0
\tag{A28.22}
\]

are nontrivial orthogonal logical projectors. Both sectors occur: the pair-singlet sector is completed by an (n-2)-spin singlet; the pair-triplet sector couples to an (n-2)-spin spin-1 carrier into total spin zero. The complete multiplicities are retained. Applying (A28.21) only to this pair gives

\[
\boxed{s_{\{D_0,D_1\}}(K_n;\ \text{physical support }\{u,v\})\ge q^2,}
\tag{A28.23}
\]

uniformly in n. In contrast, Round 25 proves that alpha_*(K_n) is exponentially small for fixed p in the interior. Thus full-input recovery being exponentially rare does not preclude constant-success implementation of a nontrivial exact logical measurement in the actual K_n family.

Let U_uv be the logical action of the physical swap. Since D_0=(I-U_uv)/2 and D_1=(I+U_uv)/2, the associated unrecorded Lüders channel is

\[
\Delta_{uv}(H)=D_0HD_0+D_1HD_1
=\tfrac12(H+U_{uv}HU_{uv}^\dagger).
\tag{A28.24}
\]

Its retained outcome is readable from the orthogonal output sectors, so the flagged instrument is isometrically equivalent to Delta_uv for purposes of mutual information. The actual bath cut therefore obeys

\[
\boxed{
B_W\ge2q^2\left[c-I(A_1:A_2)_{(\Delta_{uv}\otimes\mathrm{id})\tau}\right].
}
\tag{A28.25}
\]

This connects a genuine two-site physical operation, the singlet permutation representation, and reference-sensitive input correlation loss. It is not a claim that one such pair necessarily captures a fixed fraction of positive g_n. For example, correlations protected against erasure of the chosen pair may give zero loss. Sequentially reusing overlapping pairs also cannot assume a fresh success probability q^2 after arbitrary conditioning; a physical realization of the whole history must be proved separately.

## 6. Existence of a strongly destructive measurement is easy globally; affordable realization is the issue

For any tau_A1A2, restrict A_1 to the support of tau_1 of dimension d. Choose a spectral basis Z of tau_1 and a Fourier-conjugate basis X. Let Delta_Z be the projective pinching and let M_X be the X measurement. Define rho=tau and sigma=Delta_Z(tau). The pinching identity and DPI give

\[
\begin{aligned}
D(\tau\Vert\Delta_Z\tau)
&=S(\Delta_Z\tau)-S(\tau)
=H(Z\mid A_2)-S(A_1\mid A_2),\\
D(M_X\tau\Vert M_X\Delta_Z\tau)
&=D(\tau_{XA_2}\Vert I_X/d\otimes\tau_2)
=\log_2d-H(X\mid A_2),\\
\log_2d-H(X\mid A_2)
&\le H(Z\mid A_2)-S(A_1\mid A_2).
\end{aligned}
\tag{A28.26}
\]

The second line uses M_X Delta_Z(tau)=I_X/d tensor tau_2. Because Z diagonalizes tau_1 and X is Fourier-conjugate, H(Z)=S(tau_1) and H(X)=log d. Therefore

\[
I(Z:A_2)+I(X:A_2)\le I(A_1:A_2)=c.
\tag{A28.27}
\]

At least one of these rank-one projective measurements M satisfies

\[
\boxed{d_M(\tau)=c-I(J_M:A_2)\ge c/2.}
\tag{A28.28}
\]

Rank-one postmeasurement A_1' adds no information beyond J_M. The entropic uncertainty / one-way unlocalizable-entanglement mechanism behind this bound is established literature; the short proof above makes all conditions explicit rather than importing a complete-memory extension.

The choice between Z and X may depend on the root tau. Once chosen, that same measurement and that same implementing bath instrument must be frozen when evaluating tau, its marginal tau_1, and the product reference beta. Optimizing the instrument separately in these evaluations would invalidate the curvature argument.

Combining it with the actual implementation SDP gives

\[
B_W\ge s_M(K_n)c
\tag{A28.29}
\]

for one selected actual global bath instrument. The lower bound s_M>=alpha_* is exponentially small in the generic full-block construction. The SDP may allow more, but no uniform improvement is established. Also no corresponding half-loss theorem for an arbitrary physical subset with the rest of the input as a quantum boundary has been proved here. One must not subtract two unrelated uncertainty inequalities to obtain that conditional claim.

## 7. Scalar-success stopping and the variable-support flag

Consider r disjoint physical modules of size m. At each untouched module use an actual scalar-success instrument with success probability s, and stop at first success or after r failures. Suppose the coarse success/failure effects are sI and (1-s)I on the module. These statements are operator identities, so they remain valid conditionally on the full earlier history on disjoint modules. If T is the number of modules touched, then

\[
\Pr(T\ge t)=(1-s)^{t-1}\quad(1\le t\le r),\qquad
\mathbb E T=\frac{1-(1-s)^r}{s}\le\frac1s.
\tag{A28.30}
\]

For every coarse stopping support S, its total input effect is a scalar multiple of I. Hence its probability is independent of the complete purifying reference, not merely of the reduced input distribution:

\[
\rho_{RS}=\rho_R\otimes\rho_S,\qquad I(R:S)=0.
\tag{A28.31}
\]

Using the actual same-experiment history theorem of Round 27, the variable-support W budget therefore has no additional H(S) penalty. If k_h=mT_h, then

\[
\begin{aligned}
\mathbb E\widehat C_{k_h}
&\le4m\mathbb E T+11\mathbb E\log_2(1+mT)\\
&\le\frac{4m}{s}+11\log_2(1+m/s).
\end{aligned}
\tag{A28.32}
\]

This bound applies to one original physical experiment, including truncated rare all-failure branches. It does not identify independent optimizers at different block lengths, and it is not a G_n tail bound.

The flat repeated-module parity example and its actual B_W asymptotics are independently handled by Agent D in audit/PROOFS.md. Its lesson is that all low-support bath record distributions can be blind while an actual coherent cut still extracts nonzero reference-sensitive curvature. Therefore ordinary data-hiding or marginal trace-norm estimates alone cannot disprove the extraction route.

## 8. What has and has not been obtained

### 8.1 A necessary physical obstruction for complete rank-one measurements

This observation was independently identified by Agent C during the cross-check. For every actual implementation in (A28.9), measurement data processing and (A28.10) give, for every input rho,

\[
\boxed{s_D(K)\mathcal J_M(\rho)\le\ell_K(\rho).}
\tag{A28.33}
\]

If every nonzero D_j has rank one, every efficient posterior input is pure. Thus J_M(rho)=S(rho), without a flatness assumption, and

\[
\boxed{s_D(K)\le\frac{\ell_K(\rho)}{S(\rho)}\quad\text{for every mixed }\rho.}
\tag{A28.34}
\]

The instrument coefficient is input independent, so any single mixed input gives a valid upper certificate for its success probability. In particular, if an inherited capacity-approaching sequence has ell_K(rho_n)=o(n) and S(rho_n)=Theta(n), no uniformly positive success probability can simulate a complete rank-one logical measurement on that sequence. This barrier concerns all complete rank-one POVMs, not just full quantum-copy recovery. It is consistent with the constant-success pair-sector POVM in (A28.23): that logical POVM has high-rank effects and generally extracts much less than S(rho).

Thus (A28.28) does not by itself close the extraction problem. A globally destructive measurement exists, but its actual environment success probability is constrained by the same leakage we are trying to understand. The promising task-specific question concerns selected low-information measurements or actual signed gain modes, not wholesale logical purification.

### 8.2 A complementary Bob-side characterization for sharp measurements

For a projective input POVM D={D_j}, write Delta_D(H)=sum_j D_j H D_j. The task-specific success coefficient has the equivalent CP-decomposition description

\[
\boxed{
s_D(K)=\max\{s:\ K=sF_D+(1-s)F_f,\quad
F_D,F_f\text{ CPTP},\quad F_D=F_D\circ\Delta_D\}.
}
\tag{A28.35}
\]

For s=1 the failure term is omitted. To prove the forward direction, let T_j be Bob's actual subchannel after the bath outcome j. Its effect is T_j^dagger(I)=sD_j. If {A_ja} are Kraus operators, positivity gives A_ja=A_ja D_j: a vector in ker D_j has sum_a||A_ja v||^2=0. Therefore T_j(H)=T_j(D_j H D_j). The channel F_D=sum_j T_j/s is CPTP and equals F_D Delta_D; the failure channel normalized by 1-s is also CPTP.

Conversely, a decomposition on the right of (A28.35) gives CP subchannels T_j=s F_D Ad_Dj and T_f=(1-s)F_f with sum K. Every CP decomposition of a channel is implemented by an instrument on its actual Stinespring environment. In the current invertible Gram coordinates this can be checked directly: take the positive Choi/Gram matrices X_j of T_j in the convention of (A28.14); they sum below C and satisfy Tr_B X_j=sD_j, so E_j=C^(-1/2)X_j C^(-1/2) is a feasible actual bath instrument. Thus no independent physical input measurement has been assumed in the converse direction.

For a complete rank-one projective basis, F_D is a measure-and-prepare channel with precisely that input basis; full quantum-copy recovery is the stricter case in which its prepared Bob state is independent of the basis outcome.

One consequence follows without optimization. For every nonzero Hermitian X with Delta_D(X)=0, (A28.35) gives K(X)=(1-s)F_f(X). Trace-norm contraction yields

\[
\boxed{
s_D(K)\le1-\sup_{\substack{X=X^\dagger\ne0\\\Delta_D(X)=0}}
\frac{\|K(X)\|_1}{\|X\|_1}.
}
\tag{A28.36}
\]

In particular, for rank-one basis projectors and distinct j,k, the same bound with the off-diagonal matrix |j><k| is valid (CPTP maps contract the trace norm on all matrices), giving

\[
s_D(K)\le1-\max_{j\ne k}\|K(|j\rangle\langle k|)\|_1.
\tag{A28.37}
\]

Thus a task measurement that would erase a coherence very well transmitted to Bob cannot be implemented by the true bath with large heralded success. This is an exact physical constraint on the same desired input measurement, rather than a generic dimension cost. For an isometric Bob channel the right side is zero; for a replacer Bob channel it is one and the environment can indeed perform every input measurement. These counterfactuals verify the direction of the inequality. No assertion is made that the upper bound is always saturated.

There is also an elementary actual-channel consistency check. For a single physical qubit and any rank-one projective basis, N_p(|j><k|)=lambda_p |j><k| when j differs from k. Thus (A28.37) gives s_D(N_p)<=1-lambda_p=q. The replacement construction in (A28.21) attains q, hence

\[
s_D(\mathcal N_p)=4p/3\quad\text{for every complete qubit projective basis.}
\tag{A28.38}
\]

This is a sanity check of the exact task coefficient; it is not used to infer the optimized multi-spin gain.

### 8.3 An explicit normalized-Gram certificate for a chosen pinched success channel

The following certificate was proposed by the root agent and independently audited here. Let D be a projective POVM and set P_j=I_B tensor D_j. Define

\[
C_D=\sum_jP_jCP_j,\qquad
s_{\rm pin}(D;K)=\lambda_{\min}(C_D^{-1/2}CC_D^{-1/2}).
\tag{A28.39}
\]

Since C>0 and the projectors sum to I, C_D>0. Its partial trace is I_A. The normalized matrix has identity diagonal blocks on every B tensor supp D_j, so its trace equals its dimension. Hence 0<s_pin<=1. Its defining eigenvalue relation is precisely C>=s_pin C_D. The explicit operators

\[
X_j=s_{\rm pin}P_jCP_j
\tag{A28.40}
\]

are feasible for (A28.15), because sum_j X_j=s_pin C_D<=C and Tr_B X_j=s_pin D_j. Therefore

\[
\boxed{s_D(K)\ge s_{\rm pin}(D;K)>0.}
\tag{A28.41}
\]

This successful total Bob subchannel is exactly s_pin K Delta_D. It is the largest feasible coefficient when that successful channel is prescribed to be K Delta_D: feasibility is equivalent to C>=s C_D. It is not necessarily optimal in the full task-specific SDP, which may choose another block-dephased F_D in (A28.35). Also the implementing bath effects C^(-1/2) X_j C^(-1/2) are generally global; input-projector support is not by itself proof of low physical bath support.

For two projectors, write C in their two orthogonal input blocks as

\[
C=\begin{pmatrix}A&X\\X^\dagger&B\end{pmatrix},\qquad
R=A^{-1/2}XB^{-1/2}.
\]

The normalized matrix is [[I,R],[R^dagger,I]]. Its eigenvalues are 1 plus/minus the singular values of R, with any unmatched dimensions contributing 1. The Schur complement of C>0 implies ||R||<1. Thus

\[
\boxed{s_{\rm pin}=1-\|A^{-1/2}XB^{-1/2}\|_\infty.}
\tag{A28.42}
\]

This is a normalized cross-block Gram angle for the particular actual input measurement. Its value has not been bounded uniformly on gain-relevant measurements. As a check of its optimization scope, for a physical qubit depolarizing channel in any projective basis, the two diagonal Gram entries participating in X are a=1-2p/3 and the off-diagonal entry is lambda_p. Hence

\[
s_{\rm pin}=1-\frac{\lambda_p}{1-2p/3}
=\frac{2p}{3-2p}
<\frac{4p}{3}=s_D(\mathcal N_p),\qquad0<p<1/4.
\tag{A28.43}
\]

The distinction between a fixed successful pinched channel and the optimized task coefficient is therefore already strict in the simplest actual channel. No large numerical search is required to establish it.

### 8.4 Status

Proved here: an exact relation between input correlation disturbance and actual bath curvature; a task-specific exact SDP and dual for physically implementing the needed POVM; constant-success nontrivial pair-sector measurement in the actual complete-singlet family despite exponentially rare full recovery; a general two-basis destructive-measurement guarantee; and correct same-experiment stopping/support accounting under scalar success flags.

Not proved: that a positive net gain input must possess sufficiently destructive measurements with affordable physical realization; that the remaining signed branch quantity in Round 27 decreases sufficiently; or that any resulting budget can be shared across independently optimized scales. None of (A28.11)--(A28.32) alone gives an effective vanishing T_G.

The concrete remaining mechanism question is now: for actual gain-relevant correlations, how do the destructive power d_M(tau), the actual POVM implementation certificate s_M (with physical support or another rigorously paid cost), and the remaining Bob/environment information jointly constrain the local reoptimization advantage? A full quantum-copy recovery coefficient or a marginal measurement-distinguishability norm is too coarse to answer that question.
