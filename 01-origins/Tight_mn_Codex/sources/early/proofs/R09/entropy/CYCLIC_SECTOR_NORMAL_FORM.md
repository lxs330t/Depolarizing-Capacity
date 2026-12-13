# Round 9 B: controlled covariance averaging and a single cyclic-sector normal form

Date: 2026-10-19. Status: proved finite-dimensional entropy inequalities and an adaptation of the inherited layered flat-input theorem. This is a controlled restriction of the optimization domain, NOT an all-code leakage bound and NOT a capacity endpoint improvement. No positive-capacity seed is assumed.

## 1. Objects and exact covariance hypothesis

All logarithms are base two. Let K:A→B be a finite-dimensional channel with a fixed genuine complementary channel K^c:A→E. Define

\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)=S(\rho)-2I(R:E).
\]

Suppose a finite group G has unitary representations U_g,V_g,W_g on A,B,E such that the Stinespring isometry V obeys

\[
VU_g=(V_g\otimes W_g)V. \tag{1}
\]

In particular t_K(U_gρU_g†)=t_K(ρ). Let m=|G|, and define the state average

\[
\bar\rho=m^{-1}\sum_gU_g\rho U_g^\dagger.
\]

The average is a mathematical comparison state. It is not claimed to be the original flat input, to preserve rank, or to be a free protocol operation.

## 2. Exact entropy accounting for averaging

Put ρ_g=U_gρU_g†. For X=A,B,E, let χ_X be the Holevo information of the uniform ensemble of corresponding X marginals. Then

\[
t_K(\bar\rho)-t_K(\rho)=2\chi_B-2\chi_E-\chi_A. \tag{2}
\]

Proof: expand each entropy of the mixture. All branch entropies equal their unaveraged counterparts by (1). The usual relative-entropy representation and data processing give

\[
0\le\chi_B\le\chi_A,\qquad0\le\chi_E\le\chi_A,
\qquad \chi_A\le\log m.
\]

Therefore

\[
\boxed{t_K(\rho)\le t_K(\bar\rho)+3\chi_A
=t_K(\bar\rho)+3[S(\bar\rho)-S(\rho)]
\le t_K(\bar\rho)+3\log m.} \tag{3}
\]

The 3χ_A bound is sharper than replacing all costs by the flag entropy. No monotonicity of t under averaging was assumed.

## 3. Flattening can be performed inside the invariant algebra

The inherited Round 7 layered theorem states: for input dimension d and eigenvalues λ_1≥…≥λ_d≥0, put λ_(d+1)=0,

\[
q_k=k(\lambda_k-\lambda_{k+1}),\quad P_k=\sum_{j=1}^k|j\rangle\langle j|,
\quad\rho=\sum_kq_kP_k/k.
\]

There is a k with q_k>0 such that

\[
t_K(P_k/k)\ge t_K(\rho)-c_d,
\quad c_d=\log\sum_{k=1}^dz_k\le\log(1+\ln d),
\]

where z_1=1 and z_k=(k−1)^(k−1)/k^k for k≥2. Source and full proof: `research_round7/normal_form/EXACT_LAYERED_NORMAL_FORM.md`; its classical spectral antecedent is C. T. Li, arXiv:2501.13736v3. This theorem is inherited, not a Round 9 novelty.

If ρ commutes with every U_g, every P_k with q_k>0 is a sum of entire eigenspaces of ρ, hence also commutes with G. Degenerate eigenspaces cause no difficulty: q_k=0 at a cut through a degenerate eigenvalue. Applying this fact to ρ̄ gives a G-invariant flat input π_Q satisfying

\[
\boxed{t_K(\rho)\le t_K(\pi_Q)+3\log|G|+c_d.} \tag{4}
\]

In particular arbitrary rank flat codes may be replaced by invariant flat codes with this explicit score cost. This does not assert that their Gram matrices or references agree.

## 4. An Abelian invariant flat code can be localized to one charge sector

Assume G is Abelian, with r≤|G| distinct input characters. Write

\[
A=\bigoplus_{\omega}A_\omega.
\]

An invariant projection Q decomposes as Q=⊕_ωQ_ω. If D=rank Q and D_ω=rank Q_ω, then

\[
\pi_Q=\sum_{\omega:D_\omega>0}p_\omega\pi_{Q_\omega},\qquad p_\omega=D_\omega/D.
\]

The supports are orthogonal, so χ_A=H(p). For an arbitrary input ensemble the same entropy expansion as (2), together with χ_B≤χ_A and χ_E≥0, gives

\[
t_K(\sum_\omega p_\omega\rho_\omega)
\le\sum_\omega p_\omega t_K(\rho_\omega)+\chi_A.
\]

Consequently some nonzero Q_ω obeys

\[
t_K(\pi_Q)\le t_K(\pi_{Q_\omega})+H(p)
\le t_K(\pi_{Q_\omega})+\log r.
\]

Combining with (4),

\[
\boxed{\forall\rho\ \exists Q_\omega\subseteq A_\omega:\quad
 t_K(\rho)\le t_K(\pi_{Q_\omega})+3\log|G|+\log r+c_d.} \tag{5}
\]

The selected sector and projector may depend on ρ. The statement retains arbitrary ranks and arbitrary correlations inside that sector.

## 5. Application to the actual complete-singlet channels

For even n, let A_n=M_(n,0), d_n=Cat_(n/2). The physical cycle c=(1…n) preserves the complete singlet subspace. Its logical action U_c satisfies (1) for the actual product depolarizer because the Bob and genuine Pauli-environment tensor factors are permuted simultaneously. The exact-k error channel has the same covariance: the environment permutation simply relabels the equal-weight Pauli strings and preserves their weight. No environment dephasing is performed.

Let A_(n,q) be the eigenvalue exp(2πiq/n) sector of U_c. Define

\[
b_n^{\rm cyc}=\max_{q,Q\subseteq A_{n,q}}t_{K_n}(\pi_Q),
\]

and let J_n=max_(P⊂A_n²)t_(K_n²)(π_P), while J_n^cyc is the same maximum restricted to P⊂A_(n,q)⊗A_(n,r) for one pair (q,r). Apply (5) with G=C_n locally and G=C_n×C_n jointly. Then

\[
0\le b_n-b_n^{\rm cyc}\le 4\log n+c_{d_n}=:\epsilon_n, \tag{6}
\]

\[
0\le J_n-J_n^{\rm cyc}\le 8\log n+c_{d_n^2}=:e_n. \tag{7}
\]

For F_n=J_n−2b_n and F_n^cyc=J_n^cyc−2b_n^cyc,

\[
\boxed{F_n^{\rm cyc}-2\epsilon_n\le F_n\le F_n^{\rm cyc}+e_n.} \tag{8}
\]

All statements, with identical costs, hold for the central shell K_n^0. Thus a Dini-summable or O(sqrt(n log n)) upper bound on the central one-pair-sector deficit implies the desired original bound after adding the inherited Round 8 transport cost. This is a domain restriction; it does not supply the bound on F_n^cyc.

A selected original input can be reconnected to the common-target format without a false same-P claim: if t(π_P)≤t(π_Q)+e_n and a valid local comparison has budget≥t(π_Q)−h, then

\[
L_P=\max\{0,[\log\operatorname{rank}P-t(\pi_Q)-e_n]/2\}
\le I(R:E)_{\pi_P}
\]

and 2L_P+budget≥logrankP−(h+e_n). Here L_P is an algebraic lower certificate transferred by the proved score comparison, not an arbitrary physically implementable measurement.

## 6. Exact dimensions: the momentum restriction retains exponential multiplicity

For c^r, let g=gcd(n,r) and ℓ=n/g; its cycle structure is ℓ^g. In the n-qubit computational basis, the trace on weight m equals the number of invariant strings of that weight,

\[
\operatorname{Tr}_{\text{weight }m}(c^r)=[x^m](1+x^\ell)^g.
\]

Schur-Weyl spin decomposition implies that each integer-spin j≥0 sector contributes one copy of its multiplicity representation to weight n/2, while exactly the j≥1 sectors contribute to weight n/2−1. Subtraction isolates j=0. Therefore

\[
\chi_0(c^r)=\mathbf1_{\ell\mid n/2}\binom{n/\ell}{n/(2\ell)}
-\mathbf1_{\ell\mid n/2-1}\binom{n/\ell}{(n/2-1)/\ell}. \tag{9}
\]

Let c_ℓ(q)=Σ_(1≤a≤ℓ,gcd(a,ℓ)=1)exp(2πiqa/ℓ) be the integer Ramanujan sum. Fourier inversion gives

\[
\boxed{d_{n,q}=\frac1n\sum_{\ell\mid n}c_\ell(q)
\left[\mathbf1_{\ell\mid n/2}\binom{n/\ell}{n/(2\ell)}
-\mathbf1_{\ell\mid n/2-1}\binom{n/\ell}{(n/2-1)/\ell}\right].} \tag{10}
\]

The sign convention of the Fourier character is immaterial because the Ramanujan sums are real and even. The identity element gives d_n/n. For every nonidentity c^r, g≤n/2; each coefficient in (9) is a nonnegative binomial coefficient at most 2^g, and the absolute difference is at most their maximum. Hence

\[
\boxed{|d_{n,q}-d_n/n|\le\frac{n-1}{n}2^{n/2}.} \tag{11}
\]

Using d_n≥2^n/(n+1)^2 gives relative error at most (n−1)(n+1)^2 2^(−n/2). It is exponentially small. Each fixed momentum sector remains asymptotically d_n/n-dimensional; a pair remains d_n²/n²-dimensional. This normal form removes polynomially many labels, not the exponential code geometry.

More generally a finite group acting irreducibly on a d-dimensional input requires |G|≥d², by Σ_irrep(dim irrep)²=|G|. Thus invoking a full irreducible finite-group twirl together with (3) does not produce a sublinear entropy budget for d exponential in n. The actual global SU(2) action is already trivial on the singlet input and cannot remove its multiplicity space.

## 7. Strict certificate and scope

`certify_cyclic_entropy.py` uses integer/Fraction arithmetic to validate (9)–(10), exact sector integrality/nonnegativity and dimension sums for even n≤256; compares with direct binary-necklace orbit counts for n≤16; checks the algebraic coefficients in (2), the one-sector cost, and a strict separable/degradable-channel counterexample in the companion note. The analytic arguments above prove the all-n bounds; finite checks do not replace them.

This branch has not proved any bound on the residual cyclic-sector F_n, nor positivity of the actual capacity. The cyclic normal form is a new adaptation within this research sequence, without a literature-priority claim.

## 8. A fixed input charge creates exact matched output-charge blocks

This section is an additional exact structural consequence, not a code-localization theorem.

For the local cyclic action use Bob charge projections B_b and environment charge projections E_e. If the input code lies in A_(n,q), covariance implies for every vector in its Stinespring image

\[
(U_B(c)\otimes U_E(c))|\psi\rangle=e^{2\pi iq/n}|\psi\rangle.
\]

Thus

\[
(B_b\otimes E_e)|\psi\rangle=0\quad\text{unless }b+e=q\pmod n.
\tag{12}
\]

For an arbitrary reference and pure input, write the normalized projected branches as

\[
|\Psi\rangle_{RBE}=\sum_e\sqrt{p_e}|\psi_e\rangle_{R B_{q-e} E_e}.
\]

Tracing E or B kills cross-charge coherences because the charge subspaces are orthogonal. In particular Bob and RE are exactly block diagonal in their respective matched charges; no environment dephasing approximation is needed. Let R_e be the reference marginal of branch e. Then

\[
S(B)=H(p)+\sum_ep_eS(B_e),\qquad
S(E)=H(p)+\sum_ep_eS(E_e),
\]

\[
S(R)=\sum_ep_eS(R_e)+\chi(\{p_e,R_e\}).
\]

Therefore

\[
\boxed{t_K(\tau)=\sum_ep_e[2S(B_e)-2S(E_e)-S(R_e)]
-\chi(\{p_e,R_e\})\le\max_e t(\psi_e).} \tag{13}
\]

There are at most n branches locally and at most n² branches for a pair of independent cyclic charges. All full code and reference dependence is retained in the branch states.

Two cautions are essential. First, R_e generally is not maximally mixed, even when the original input is flat. Second, the branch is a trace-decreasing channel instrument and its normalized output need not lie in the original Stinespring image. One cannot declare it an independently preparable input or a legal high-fidelity code for K without paying the actual, unconditional branch success and verifying a decoding construction. The positivity of a branch's entropy score is not sufficient by itself. This is precisely a potential interface with, rather than a substitute for, the operational half-block work.

## 9. Input-adaptive charge entropy budget

For an Abelian group one may first select a charge block of the averaged state, then flatten inside that block. Let p_ω=Tr(P_(Aω)ρ) be the original charge probabilities. Pinching by these orthogonal sectors obeys S(ρ̄)−S(ρ)≤H(p), while (3) pays exactly3[S(ρ̄)−S(ρ)]. Selecting a charge of ρ̄ costs at most H(p), by the mixture inequality. Flattening the selected mixed block costs at most c_(dim Aω). Thus there is a one-sector flat Q such that

\[
\boxed{t_K(\rho)\le t_K(\pi_Q)+3[S(\bar\rho)-S(\rho)]+H(p)+c_d
\le t_K(\pi_Q)+4H(p)+c_d.} \tag{14}
\]

This proves the same uniform bounds as (5) but retains the actual input's charge entropy when it is smaller. The order of selection and flattening matters for this refined estimate because flattening first may change the charge probabilities.
