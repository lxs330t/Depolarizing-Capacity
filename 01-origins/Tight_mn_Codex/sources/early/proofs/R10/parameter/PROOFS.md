# Round 10 A: general-parameter continuity, uniformity, and a parameter audit of the proof interfaces

Date: 2026-10-19. All logarithms are base two unless `ln` is written. This note contains complete elementary derivations of its new-to-program statements. No priority claim is made for the underlying entropy, covariance, coding, or computable-analysis facts. No assertion below uses positive capacity at `p=1/5`, a positive seed at any other noise, or a division by an unknown capacity.

**Status.** The parameter interfaces and uniform continuity results are proved. Qualitative uniform convergence is proved, but an effective blocklength modulus and the all-code structural bridge remain OPEN. The latter distinction is essential: compactness does not close the tight-rate problem.

## 1. Objects and primary-literature check

For physical noise parameter `p`, put

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad 0\le p\le1.
\]

Its Pauli distribution is `q_p=(1-p,p/3,p/3,p/3)`, and its Bloch multiplier is `eta_p=1-4p/3`. The main nontrivial interval in this note is

\[
J=[0,1/4].
\]

For even `n`, let `A_n=M_{n,0}` be the complete total-spin-zero multiplicity space, `d_n=Cat_(n/2)`, and let `V_n:A_n -> (C^2)^tensor n` be its fixed physical isometry. Define

\[
K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]

For any channel `K`, complete reference purification `R`, and true complement `E`, write

\[
\delta_K(\tau)=I(R:E),\qquad
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2\delta_K(\tau).
\]

We use

\[
\begin{aligned}
a_n(p)&=\max_{\tau\in\mathcal D(A_n)}t_{K_{n,p}}(\tau),\\
b_n(p)&=\max_{0\ne Q=Q^2=Q^\dagger\subset A_n}t_{K_{n,p}}(\pi_Q),\\
\widetilde a_n^{(2)}(p)&=\max_{\tau\in\mathcal D(A_n^{\otimes2})}t_{K_{n,p}^{\otimes2}}(\tau),\\
T_n(p)&=\max_{0\ne P=P^2=P^\dagger\subset A_n^{\otimes2}}t_{K_{n,p}^{\otimes2}}(\pi_P),\\
\mathcal G_n(p)&=\widetilde a_n^{(2)}(p)-2a_n(p),\\
F_n(p)&=T_n(p)-2b_n(p).
\end{aligned}
\]

The joint domain is `A_n tensor A_n`, not the full `A_(2n)`. Pure inputs have `t=0`, so every maximum above is nonnegative. Product inputs show `G_n,F_n>=0`.

Primary sources checked before derivation:

1. D. Leung and G. Smith, *Continuity of quantum channel capacities*, CMP 292, 201–215 (2009), arXiv:0810.4931v2. The abstract and full PDF establish finite-output-dimensional continuity using many-copy entropy bounds linear in channel uses. This supplies the known context; our special Pauli entropy-coordinate modulus is derived independently below. https://arxiv.org/abs/0810.4931 ; https://arxiv.org/pdf/0810.4931
2. M. E. Shirokov, *Continuity bounds for information characteristics of quantum channels depending on input dimension*, arXiv:1604.00568v1, J. Phys. A 52, 014001 (2019). The abstract and PDF supply refined input-dimension and conditional-mutual-information bounds. They do not imply an effective regularization modulus. https://arxiv.org/abs/1604.00568 ; https://arxiv.org/pdf/1604.00568
3. H. Boche, Y. Bock, C. Deppe, *On Effective Convergence in Fekete's Lemma and Related Combinatorial Problems in Information Theory*, arXiv:2010.09896v5, especially Sections 3–5. This concerns the distinction between superadditive limits and effective convergence. Section 5 gives hypotheses permitting effective convergence; the paper is not a theorem of noncomputability of this depolarizing capacity. https://arxiv.org/html/2010.09896v5
4. T. Cubitt et al., *Unbounded number of channel uses may be required to detect quantum capacity*, Nat. Commun. 6, **6739** (2015), arXiv:1408.5115. The primary Nature page confirms article number 6739, although its DOI ends in `ncomms7739`; the arXiv journal-reference field conflates these. For every blocklength there exist channels whose coherent information is zero at that length but whose capacity is positive. This does NOT prove uncomputability or arbitrarily slow convergence for the fixed qubit depolarizing family. https://www.nature.com/articles/ncomms7739 ; https://arxiv.org/abs/1408.5115
5. F. Leditzky, D. Leung, G. Smith, *Quantum and private capacities of low-noise channels*, PRL 120,160503 (2018), arXiv:1705.04335v3. Low-noise leading-order results are useful endpoint context, not a uniform exact formula over the interior noise interval. https://arxiv.org/abs/1705.04335
6. C. Zhu, H. Mao, K. Fang, X. Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, Section 4.5 read in full. Their amortized coherent information is defined through an unstabilized channel divergence with two alternative input states (Definition 7, Eq.143). Remark 4 explicitly distinguishes another operational amortization involving side systems. Theorem 2's collapse follows by adding and subtracting a receiver marginal relative entropy and applying data processing (Eqs.148–151). It does not remove our two-block entropy defect or prove local-code coverage. https://arxiv.org/html/2509.15106v2

All checked arXiv records above had the versions stated and no withdrawal notice in the retrieved record. This is a bibliographic status check, not a validity guarantee.

## 2. Exact all-input parameter slope

### Theorem A1: Pauli orbit convolution

Let `G=F_2^(2L)` be the `L`-qubit Pauli group modulo phases, let `U_x` be Hermitian representatives, and let `sigma_(RA^L)` be arbitrary, with finite but otherwise unrestricted `R`. For a distribution `q` on `G`, put

\[
\rho(q)=\sum_xq_xU_x\sigma U_x^\dagger,
\qquad
\Omega(q)=\sum_xq_x|x\rangle\langle x|\otimes U_x\sigma U_x^\dagger.
\]

Define the conditional entropy

\[
C(q)=S(X|RB)_{\Omega(q)}=H(q)+S(\sigma)-S(\rho(q)).
\]

The map `q -> Omega(q)` is affine, and conditional entropy is concave. Translation `q^(z)_x=q_(x-z)` is implemented by translating `X` and conjugating `RB` by `U_z`; Pauli scalar phases cancel. Thus `C(q^(z))=C(q)`. For every probability vector `r`,

\[
C(r*q)=C\Bigl(\sum_zr_zq^{(z)}\Bigr)
\ge\sum_zr_zC(q^{(z)})=C(q).
\]

Consequently

\[
\boxed{S(\rho(r*q))-S(\rho(q))\le H(r*q)-H(q).}\tag{A1}
\]

This uses a classical error label as a proof device. It does not measure, dephase, or grant access to the true coherent environment.

### Theorem A2: coherent information and score slope

Set

\[
h(p)=h_4(p)=h_2(p)+p\log3.
\]

For `0<=p_1<=p_2<3/4`, define

\[
r=\frac{p_2-p_1}{1-4p_1/3}\in[0,3/4].
\]

Bloch multipliers multiply, hence

\[
\mathcal N_{p_2}=\mathcal N_r\circ\mathcal N_{p_1},
\quad
q_{p_2}^{\otimes L}=q_r^{\otimes L}*q_{p_1}^{\otimes L}.
\]

Take `sigma` pure, purifying an arbitrary physical input `tau`. Let `B_p,E_p` be the actual channel and true complementary outputs. Purity gives `S(E_p)=S(RB_p)`. The `L`-fold product Pauli distribution has entropy `Lh(p)`, so (A1) gives

\[
S(E_{p_2})-S(E_{p_1})\le L[h(p_2)-h(p_1)].
\]

Further depolarization is random unitary, so `S(B_p2)>=S(B_p1)`. Coherent information cannot increase under receiver postprocessing. Therefore, with `Delta h=h(p_2)-h(p_1)>=0`,

\[
\boxed{
0\le I_c(\tau,\mathcal N_{p_1}^{\otimes L})
-I_c(\tau,\mathcal N_{p_2}^{\otimes L})
\le L\Delta h-[S(B_{p_2})-S(B_{p_1})]
\le L\Delta h.
}\tag{A2}
\]

Since input entropy is unchanged,

\[
\boxed{0\le t_{p_1}(\tau)-t_{p_2}(\tau)\le2L\Delta h.}\tag{A3}
\]

Endpoints at `p_2=3/4` follow by finite-dimensional entropy continuity. Thus (A2)–(A3) hold throughout `0<=p_1<=p_2<=3/4`. They allow any fixed input subspace, arbitrary rank, arbitrary complete reference, and arbitrary correlations among physical sites.

### Theorem A3: optimizing does not enlarge the same-input modulus

Suppose `M(p)=max_(x in X) f(p,x)` over a common compact admissible set and

\[
0\le f(p_1,x)-f(p_2,x)\le c\Delta h
\quad\text{for every }x.
\]

Then `M(p_1)>=M(p_2)` pointwise. If `x_1` maximizes the first parameter,

\[
M(p_1)=f(p_1,x_1)\le f(p_2,x_1)+c\Delta h\le M(p_2)+c\Delta h.
\]

Hence, on `0<=p_1<=p_2<=3/4`,

\[
\begin{aligned}
0&\le a_n(p_1)-a_n(p_2)\le2n\Delta h,\\
0&\le b_n(p_1)-b_n(p_2)\le2n\Delta h,\\
0&\le\widetilde a_n^{(2)}(p_1)-\widetilde a_n^{(2)}(p_2)\le4n\Delta h,\\
0&\le T_n(p_1)-T_n(p_2)\le4n\Delta h.
\end{aligned}\tag{A4}
\]

Compactness for flat codes holds because the projection set is a finite union of compact Grassmannians, one for each possible nonzero rank.

Write `x=T_n(p_1)-T_n(p_2)` and `y=b_n(p_1)-b_n(p_2)`. Then

\[
F_n(p_2)-F_n(p_1)=-x+2y,
\quad 0\le x\le4n\Delta h,
\quad0\le2y\le4n\Delta h.
\]

Therefore

\[
\boxed{
|F_n(p_2)-F_n(p_1)|\le4n\Delta h,
\qquad
|\mathcal G_n(p_2)-\mathcal G_n(p_1)|\le4n\Delta h.
}\tag{A5}
\]

The constant is `4n`, not the `8n` obtained by discarding the common direction of the two monotone changes. This proves continuity, not monotonicity of either defect.

**Optimizer reuse.** If `x_1` is a maximizer at `p_1`, its regret at `p_2` is bounded by

\[
0\le M(p_2)-f(p_2,x_1)
\le M(p_1)-f(p_2,x_1)\le c\Delta h.
\tag{A6}
\]

The same bound holds when reusing an optimizer from `p_2` at `p_1`. Thus a locally optimal code can be reused over a certified parameter cell with an explicit score loss, even if the exact optimizer changes discontinuously. This alone says nothing about its legal comparison cost.

## 3. Capacity modulus and exact endpoints

Let

\[
C_L(p)=\max_\tau I_c(\tau,\mathcal N_p^{\otimes L}),
\qquad R(p)=Q(\mathcal N_p).
\]

Applying (A2) and optimizing,

\[
0\le C_L(p_1)-C_L(p_2)\le L\Delta h.
\]

The regularized coherent-information theorem gives `C_L(p)/L -> R(p)`. Taking limits preserves both inequalities:

\[
\boxed{0\le R(p_1)-R(p_2)\le h(p_2)-h(p_1),
\quad0\le p_1\le p_2\le3/4.}\tag{A7}
\]

No positivity is assumed. In the entropy coordinate `s=h(p)`, the capacity is nonincreasing and 1-Lipschitz. The physical parameter derivative

\[
h'(p)=\log\frac{3(1-p)}p
\]

is finite on every compact interval away from zero. Therefore, on `I=[p_-,p_+] subset (0,3/4)`,

\[
|R(p)-R(q)|\le\log\frac{3(1-p_-)}{p_-}\,|p-q|.
\tag{A8}
\]

The entropy-coordinate formulation remains uniformly continuous at zero and is preferable for endpoint certificates.

At `p=0`, the channel is the identity. Thus

\[
R(0)=1,\quad a_n(0)=b_n(0)=\log d_n,
\quad T_n(0)=\widetilde a_n^{(2)}(0)=2\log d_n,
\quad F_n(0)=\mathcal G_n(0)=0.
\tag{A9}
\]

At `p=1/4`, the complementary Bell identification gives a marginal equal to `N_(1/4)` itself. Thus the channel is antidegradable. Data processing and purity imply `I_c<=0` for every input of every tensor power. Hence `t=2I_c-S<=0`; pure inputs attain zero:

\[
R(1/4)=a_n(1/4)=b_n(1/4)=T_n(1/4)
=\widetilde a_n^{(2)}(1/4)=F_n(1/4)=\mathcal G_n(1/4)=0.
\tag{A10}
\]

The clone marginal assertion is the identity proved in Round9, valid for all `p`, with

\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4,\quad f(1/4)=1/4.
\]

As elementary analytic endpoint bounds, (A7), the maximally mixed input, and the clone estimate imply on `J`

\[
[1-h(p)]_+\le R(p)\le
\min\left\{1,\ h(1/4)-h(p),\ \frac{h(f(p))-h(p)}2\right\}.
\tag{A11}
\]

These bounds approach the exact values at both endpoints. They are not tight throughout the interior. In particular a pointwise positive seed is unnecessary for controlling endpoint approximation layers.

## 4. Parameter-independent audit of the inherited proof interfaces

### 4.1 Singlet covariance and image projections

For every `p in [0,1]` use the padded four-dimensional Pauli environment and isometry

\[
W_p|\psi\rangle
=\sqrt{1-p}|\psi\rangle|0\rangle
+\sqrt{p/3}\sum_a\sigma_a|\psi\rangle|a\rangle.
\]

It obeys `W_p^dagger W_p=I`, including endpoints. If `r(U)` is the real spin-one adjoint representation of `U in SU(2)`, equal triplet coefficients give the exact intertwiner

\[
W_pU=[U\otimes(1\oplus r(U))]W_p.\tag{A12}
\]

No lower bound on `p`, `1-p`, the Bloch multiplier, or a Kraus eigenvalue enters (A12).

The local image projection `Pi_i(p)=W_pW_p^dagger` has rank two for every `p`, even when the minimal environment dimension drops. Its padded local dimensions are always `dim B=2`, `dim E=4`. Let

\[
G_n=\int_{SU(2)}U^{\otimes n}\otimes(1\oplus r(U))^{\otimes n}\,dU.
\]

Then `G_n` is an orthogonal projection of `B^n E^n`,

\[
\|G_n\|_\pi\le1,\quad
\Pi_n^0(p)=G_n\prod_i\Pi_i(p)=\Bigl(\prod_i\Pi_i(p)\Bigr)G_n.
\tag{A13}
\]

The projective norm uses local operator-infinity norms across `B:E`. The norm-one bound follows by expressing the Haar average as a limit of convex combinations of product unitaries. It is independent of `p`. Products of singlet sectors use independent group averages and have the same norm-one conclusion.

### 4.2 Polynomial image approximation and amplification

The projections `Delta_i(p)=I-Pi_i(p)` commute because they act on distinct sites. Thus `sum_i Delta_i(p)` has integer spectrum in `{0,...,n}`, uniformly in `p`. Any polynomial `q` with `q(0)=1`, integer-grid error at most `epsilon`, and degree `v<=n` yields

\[
Z=q\Bigl(\sum_i\Delta_i(p)\Bigr),\quad
\|Z-\Pi_n^{\mathrm{phys}}(p)\|_\infty\le\epsilon.
\]

The Newton coefficients obey `|Delta^j q(0)|<=2^j` whenever the grid values through `j` have modulus at most one. A norm-one operator on `j` site pairs has projective norm at most `4^j` by expansion in receiver matrix units. Consequently, for `v<=n/2`,

\[
\|G_nZ\|_\pi\le\sum_{j=0}^v\binom nj8^j
\le2^{3v+nh_2(v/n)}.\tag{A14}
\]

For the exact fallback, the full image projection has projective norm at most `4^n`. All quantities in the Round9 discrete polynomial budget `B_n^*(z)` are therefore independent of physical noise `p`. Here `z in (0,1]` is a success threshold and MUST NOT be confused with physical noise.

The imported one-shot image-projector amplification only uses the approximation error, projective norm, and legal decoder normalization. The inherited substate conversion and the one-shot generation theorem apply to arbitrary finite channels. Entropy return to `t`, reference-dimension shortening, and the layered flat decomposition are dimension-only. Thus the complete inherited sufficient bound is uniform for every `p in [0,1]`:

\[
t_{K_{n,p}^{\otimes2}}(\pi_P)
\le2b_n(p)+\Phi_n(u),\tag{A15}
\]

**provided** the precise legal product-preimage comparison hypothesis at cost `u` holds for the chosen generation/decoder scheme. Its explicit budget can be chosen

\[
\begin{aligned}
f_0&=15/128,\quad v_0=(u+1)/f_0,\
\Phi_n(u)&=35+v_0+4B_n^*(2^{-v_0})
+8\log(2n)+2c_{d_n}.
\end{aligned}\tag{A16}
\]

Neither (A15) nor (A16) proves coverage. No positive-score seed is needed; if the target logarithmic dimension lower bound is negative, the dimension-one generation scheme is used. The integer polynomial, dimensions, and `f_0` do not change when capacity vanishes.

### 4.3 Layered flat normal form

For any finite channel with input dimension `d`, the inherited exact nested-flat decomposition gives

\[
0\le a(K)-b(K)\le c_d,
\quad c_d=\log\sum_{k=1}^dz_k,
\quad z_1=1,\quad z_k=(k-1)^{k-1}/k^k,
\]

\[
c_d\le\log(1+\ln d).
\]

Its proof uses only the entropy mixture identity and Holevo data processing. Therefore

\[
F_n(p)-2c_{d_n}\le\mathcal G_n(p)\le F_n(p)+c_{d_n^2}
\tag{A17}
\]

for every `p in [0,1]`, with the SAME constants. The underlying proof is inherited, not reproved or newly claimed here.

### 4.4 Rate faithfulness and fusion

The inherited singlet completion uses Pauli covariance, collective SU(2) covariance, representation dimensions, physical permutations, and universal qubit-extension entropy bounds. Each holds for all `p in [0,1]`. It proves

\[
\lim_{n\to\infty,\ n\mathrm{\ even}}
\frac1n\max_{\tau\in\mathcal D(A_n)}I_c(\tau,K_{n,p})=Q(\mathcal N_p).
\]

To audit the tilted score limit without a positive seed, note first `t<=I_c`, because `I_c<=S`. Hence `limsup a_n/n<=Q`. If `Q=0`, nonnegativity gives the opposite inequality immediately. If `Q>0`, choose any `r<Q` and a finite singlet block `m` with coherent information exceeding `mr`. Standard vanishing-error generation coding on tensor powers of this fixed `K_(m,p)` gives a legal input in `A_m^tensor k subset A_(mk)` and target size of logarithm `kmr-o(k)`. With trace error `epsilon_k ->0`, conditional-entropy continuity gives

\[
t\ge(1-4\epsilon_k)\log M_k-2g(\epsilon_k),
\quad g(\epsilon)=(1+\epsilon)h_2(\epsilon/(1+\epsilon)).
\]

Thus `limsup a_n/n>=r`. Even-length superadditivity gives an actual limit, and `r -> Q` closes

\[
\boxed{\lim a_n(p)/n=\lim b_n(p)/n=R(p).}\tag{A18}
\]

This proof does not bound the starting block `m` effectively or uniformly. It is a pointwise rate identity, not the desired error modulus.

The fusion isometries, low-spin rank tail, single-permutation selection, and pure-singlet padding are also parameter-independent. In particular the inherited shifted fusion inequality holds pointwise for every `p` with identical known terms. For a fixed even `n`, put

\[
J_n=\min\left\{n/2,
\left\lceil\sqrt{\frac n4\ln[2(n+1)^5]}\right\rceil\right\},
\quad m_n=n+2J_n.
\]

For the present `t=T_2`,

\[
a_{2n}(p)\le\widetilde a_{m_n}^{(2)}(p)
+3\log\binom{n+3}3+\log(n/2+1)
+2n\beta_{n,J_n}+8J_n,
\tag{A19}
\]

where `beta_(n,J_n)<=(n+1)^(-2)`. Therefore, if the OPEN hypothesis

\[
\mathcal G_n(p)\le G_I\sqrt{n\log(n+1)}
\quad\forall p\in I,\ \forall n\mathrm{\ even}
\tag{A20 OPEN}
\]

were proved with an explicit capacity-independent `G_I`, the audited inherited window theorem gives, uniformly on `I`,

\[
R_N(p)\le R(p)\le R_N(p)
+(235+10G_I)\sqrt{\frac{\log(N+1)}N},
\quad
R_N(p)=\max_{N\le r\le2N,\ r\mathrm{\ even}}a_r(p)/r.
\tag{A21 CONDITIONAL}
\]

The constant is `70 lambda+95+10G_I` with `lambda=2`. No step divides by `R(p)`. Wider explicit summable envelopes may instead be inserted through the inherited general fusion-tail argument, with its length offsets retained.

## 5. Qualitative uniform convergence is automatic; it is not the missing theorem

### Theorem A4: full closed-interval uniform convergence

By (A4), each `a_n(p)/n` and `b_n(p)/n` has the common continuity modulus

\[
2|h(p)-h(q)|.
\]

By (A7), the limit `R(p)` has modulus `|h(p)-h(q)|`. Fix `epsilon>0`, and choose a finite grid `p_0,...,p_M` covering `J` in entropy coordinate with radius `epsilon/6`. Pointwise convergence (A18) supplies, for EACH of the finitely many grid points, a blocklength after which the normalized score error is below `epsilon/2`. Take the maximum of those finitely many blocklengths. For every parameter and all later blocks, its nearest grid point then gives

\[
\left|a_n(p)/n-R(p)\right|
\le2(\epsilon/6)+\epsilon/2+\epsilon/6=\epsilon.
\]

The same proof applies to `b_n/n`. Thus

\[
\boxed{
\sup_{p\in J}|a_n(p)/n-R(p)|\to0,
\qquad
\sup_{p\in J}|b_n(p)/n-R(p)|\to0.
}\tag{A22}
\]

Equivalently, along dyadic lengths the normalized functions increase by superadditivity and one can invoke Dini's theorem. The finite-cover proof above works for all even lengths and makes the hidden unknown pointwise starting blocks explicit.

Since `A_n tensor A_n subset A_(2n)`,

\[
0\le\mathcal G_n(p)\le a_{2n}(p)-2a_n(p),
\quad
0\le F_n(p)\le b_{2n}(p)-2b_n(p).
\]

Hence

\[
\boxed{
\sup_{p\in J}\mathcal G_n(p)/n\to0,
\qquad
\sup_{p\in J}F_n(p)/n\to0.
}\tag{A23}
\]

There is even a qualitative uniform summable dyadic tail. Summing nonnegative terms telescopically gives

\[
\boxed{
\sum_{j\ge0}\frac{\mathcal G_{2^jn}(p)}{2^jn}
\le2[R(p)-a_n(p)/n],
\quad
\sum_{j\ge0}\frac{F_{2^jn}(p)}{2^jn}
\le2[R(p)-b_n(p)/n].
}\tag{A24}
\]

To check the factor, write `r_m=a_m/m`. The summand bound is
`[a_(2m)-2a_m]/m=2(r_(2m)-r_m)`. Sum through any finite stage and take the limit. Uniform vanishing of both tails follows from (A22).

The uniform statement is `sup_p sum_j`, not `sum_j sup_p`. Taking the supremum over noise separately at each scale need not preserve the telescoping cancellation; the latter stronger sum is not proved by (A24).

**Limit.** The right-hand sides contain the unknown capacity gap. Neither (A22) nor (A24) supplies a stopping rule for a requested precision. Consequently claiming qualitative compact-uniform `o(n)` or qualitative uniform dyadic summability as a new closure would be incorrect.

### Explicit abstract obstruction to deriving effectivity from these properties alone

This is an abstract countermodel, NOT a depolarizing-channel example. Let `H=h(1/4)`, so `1<H<3`, and take a computable increasing rational sequence `c_n in [0,1]` with noncomputable limit `c`. One construction is the increasing partial sum of base-four halting digits, with a finite time cutoff at stage `n`.

Put

\[
\varepsilon_0=\frac{H-1}{2H^2},\quad
f_n(s)=1-\frac sH+\varepsilon_0 c_n s(H-s),
\quad0\le s\le H.
\]

It satisfies the exact endpoint values `f_n(0)=1`, `f_n(H)=0`, increases pointwise in `n`, and has derivative

\[
f_n'(s)=-1/H+\varepsilon_0 c_n(H-2s).
\]

Therefore

\[
-\frac{H+1}{2H}\le f_n'(s)
\le-\frac{3-H}{2H}<0.
\]

Each `f_n` is nonincreasing, takes values in `[0,1]`, and is 1-Lipschitz. The sequence `A_n(s)=n f_n(s)` is superadditive, since `f_(n+m)>=f_n,f_m`. Yet at `s=H/2` its limit is

\[
1/2+(H-1)c/8,
\]

which is noncomputable. There cannot be a computable convergence modulus. Thus even known endpoints, a common parameter modulus, superadditivity, and monotone compact-uniform convergence do not by themselves imply an effective regularization bound. The actual depolarizing structure must supply additional content.

## 6. Exact finite-grid certificates and what they do not prove

### Theorem A5: one-sided capacity envelopes

Let `p_0<...<p_M` be any parameter grid in `J`, with rigorous capacity intervals

\[
\ell_j\le R(p_j)\le u_j.
\]

Write `s=h(p)`, `s_j=h(p_j)`, and `x_+=max(x,0)`. From monotonicity and (A7), for every `j`,

\[
\ell_j-(s-s_j)_+\le R(p)
\le u_j+(s_j-s)_+.
\]

Thus valid global envelopes are

\[
\boxed{
L(p)=\max\left\{0,\max_j[\ell_j-(s-s_j)_+]\right\},
\quad
U(p)=\min\left\{1,\min_j[u_j+(s_j-s)_+]\right\}.
}\tag{A25}
\]

For the bracket `p_j<=p<=p_(j+1)`, the explicit local version is

\[
\begin{aligned}
L(p)&\ge\max\{\ell_{j+1},\ \ell_j-(s-s_j)\},\\
U(p)&\le\min\{u_j,\ u_{j+1}+(s_{j+1}-s)\}.
\end{aligned}\tag{A26}
\]

If each grid interval has width at most `epsilon_0` and each entropy-coordinate grid gap is at most `Delta`, then

\[
\sup_{p\in J}[U(p)-L(p)]\le\epsilon_0+\Delta.
\tag{A27}
\]

Indeed for any bracket one may use the same left grid point for both bounds, giving gap at most `(u_j-ell_j)+(s-s_j)<=epsilon_0+Delta`. The right grid point gives the alternative gap `(u_(j+1)-ell_(j+1))+(s_(j+1)-s)`. If the mesh includes both endpoints, one may use the nearest endpoint in entropy coordinate to improve the last `Delta` to `Delta/2`.

This is a rigorous continuum certificate when the grid-point capacity intervals are themselves rigorous. Raw coherent-information lower bounds, floating-point optimizers, and unproved finite-block upper extrapolations do not supply the required `u_j`.

### Theorem A6: transferring defect certificates

If a rigorous certificate gives `G_n(p_j)<=e_j(n)` at a set of grid points, then (A5) gives

\[
\boxed{
\mathcal G_n(p)\le\min_j[e_j(n)+4n|h(p)-h(p_j)|].
}\tag{A28}
\]

The identical statement holds for `F_n`. If the entropy-coordinate covering radius is `Delta_n` and every grid bound is `e_0(n)`, the interval bound is

\[
\mathcal G_n(p),F_n(p)\le e_0(n)+4n\Delta_n.
\tag{A29}
\]

Therefore to retain target scale `e(n)`, it suffices to prove grid bounds at scale `e_0(n)` and use

\[
\Delta_n\le[e(n)-e_0(n)]/(4n).
\]

A fixed grid, even with perfect single-point bounds, leaves a linear-in-`n` error. In particular `p=1/5` alone cannot establish an interior parameter theorem. A finite or growing grid becomes a proof method only together with rigorous pointwise certificates and the explicit analytic cell remainder above.

The number of entropy-coordinate cells needed at radius `Delta_n` is at most `ceil(H/(2Delta_n))+1` for a regular mesh. The grid points are defined by the unique inverse `p=h^(-1)(s)` on `J`; they are computable by monotone bisection. Rational interval cells are also sufficient if their rigorous entropy widths are used in place of exact inverse points.

## 7. Connection to the OPEN near-optimal coverage theorem

Let `C_(n,p)(u)` be the legal covered family from (A15), and let

\[
T_{n,p}^{\mathrm{cov}}(u)
=\sup_{P\in C_{n,p}(u)}t_{K_{n,p}^{\otimes2}}(\pi_P).
\]

Suppose one proves, on `I subset J`, with explicit capacity-independent constants,

\[
T_n(p)\le T_{n,p}^{\mathrm{cov}}(C_In^{\alpha_I})
+C'_In^{\beta_I},
\quad\alpha_I,\beta_I<1,
\quad\forall p\in I,\ \forall n\ge n_I.
\tag{A30 OPEN}
\]

The parameter-independent interface (A15) then gives

\[
F_n(p)\le\Phi_n(C_In^{\alpha_I})+C'_In^{\beta_I},
\quad
\mathcal G_n(p)\le\Phi_n(C_In^{\alpha_I})
+C'_In^{\beta_I}+c_{d_n^2}.
\tag{A31 CONDITIONAL}
\]

All terms in `Phi_n` are explicit and physically parameter-independent. The remaining dependence is entirely in the structural coverage constants and cutoff. No theorem in Sections 2–6 proves (A30).

For a full tight curve one may combine interior compact intervals with the endpoint analytic bounds (A11). If a two-sided precision `epsilon` is required, choose the left endpoint layer using `h(p)<=epsilon` and the right layer using `h(1/4)-h(p)<=epsilon`; these choices are effective and use no seed. On the remaining compact interval an effective theorem such as (A30), or a compensated converse, remains necessary.

## 8. Deliverable classification

**Known/inherited and audited for all physical p:** complete singlet rate faithfulness; exact flat normal form; substate and legal generation conversion; decoder-overlap SDP; local image-polynomial amplification; fusion costs and length offsets. The current proof audit finds their explicit interface budgets independent of `p in [0,1]`, using a padded environment.

**Proved here as general-parameter consequences:** (A2)–(A8), optimizer regret (A6), exact endpoint finite-block defects, qualitative full-interval uniformity and dyadic tails, finite-grid one-sided envelopes (A25)–(A29), and the exact conditional all-p interface (A31).

**Not proved:** all-code coverage; compensated converse for the remaining high-cost class; an effective convergence rate for the actual depolarizing capacity; a new tight numerical capacity endpoint; a closed analytic tight-rate formula; any noncomputability theorem for this family.

The supplementary certificate checks exact Pauli convolution, the sharp difference-of-monotone-drops constant, grid-envelope logic on rational test functions, and a finite rational instance of the abstract uniformity countermodel. Finite checks do not prove the all-blocklength entropy theorems, which are established analytically above.

**Independent internal check.** Round10 Agent E separately checked (A2)–(A8), (A22)–(A29), and the parameter-audit logic, with PASS. This is internal mathematical cross-review, not external peer review or proof-assistant certification.
