# Round35 D: private and symmetric-assistance transfer, and actual Choi-price obstructions

Date: 2026-10-26. Status: full derivations, independently checked by audit35 (E) and root. The explicit actual rank-jump result is in §§1–6. The stronger private-information transfer theorem is in §7. These are necessary laws for a tight degradable-extension construction; they are **not** a proof of an extensive `Udeg−c` gap, and give no new certified endpoint for the original operational rate.

The principal full-input results are the finite comparisons (D24b), (D56) and the necessary law (D57): private information and symmetric-assisted quantum capacity survive the actual singlet restriction at explicit `O(sqrt(N ln N))` boundary cost. Thus an asymptotically tight `Udeg` construction would force both `P(N_p)=Q(N_p)` and `Qss(N_p)=Q(N_p)`. Separately, every feasible actual compression has an extensive Choi reference-information loss, quantified by (D3) and the stronger asymptotic (D44). The missing comparison remains the global input advantage `c_N−Ic(K_N,pi_N)` or an actual strict regularized capacity separation.

## 1. Main checkpoint

Keep all objects and quantifiers in `COMMON.md`. For every fixed `0<p<1/4`, put

\[
q=4p/3,\qquad a=q^4,\qquad C=4-\log_2 a,\qquad
\boxed{\delta_4(p)=2^{-[(C+1)/a+2]}>0.}
\tag{D1}
\]

Then, for every even `n≥4`, with `k=floor(n/4)`,

\[
\boxed{
\min_\rho I_c(K_n,\rho)\le-k\delta_4(p),\qquad
U_{\rm deg}(K_n)\ge P^{(1)}(K_n)
\ge I_c(K_n,\pi_n)+k\delta_4(p).
}
\tag{D2}
\]

Consequently, every actual feasible finite-dimensional anti bath compression, after the legal copied-orbit symmetrization, must satisfy

\[
\boxed{
h_J(\pi_n)=U_J-I_c(K_n,\pi_n)\ge k\delta_4(p).
}
\tag{D3}
\]

In particular, no candidate family with `h_J(pi_n)=o(n)` can be feasible for all large `n`, for any fixed strictly positive noise. This is a genuine actual-model obstruction to that explicit family of objectives. It does **not** say that all `U_J−I_c(K_n,ω_n)` are extensive: an optimizing input may gain an extensive amount over `pi_n`.

Write
\[
\alpha_n=c_n-I_c(K_n,\pi_n),\qquad
s_n=\log_2(2^n/d_n)=O(\log n),\qquad
H_4(p)=h_2(p)+p\log_2 3.
\]
We prove below
\[
|I_c(K_n,\pi_n)-n[1-H_4(p)]|\le s_n.
\tag{D4}
\]
Thus tightness `Udeg(K_n)−c_n=o(n)` necessarily implies
\[
\boxed{
\liminf_n\frac{\alpha_n}{n}\ge\frac{\delta_4(p)}4,
\qquad Q(\mathcal N_p)\ge1-H_4(p)+\frac{\delta_4(p)}4.
}
\tag{D5}
\]
The inherited limit `c_n/n→Q(N_p)` is used only at the last step. The explicit constant is extremely small; it is a structural positive constant, not a useful numerical estimate at present. Where hashing is negative, the last inequality can be weaker than the trivial `Q≥0`.

## 2. Primary-literature reconnaissance and attribution

The broad check covered degradable/additive extensions, symmetric quantum and private assistance, low-noise capacity comparison, and entropy-rank tests. I read theorem assumptions, not only abstracts. No exhaustive arXiv claim is made.

1. **Smith–Smolin**, *Additive Extensions of a Quantum Channel*, arXiv:0712.2471v1, §§II and V. Theorem 3 gives `P(N)≤Q(T)` for every degradable extension `T`; §V relates additive extensions to symmetric assistance. URL: <https://arxiv.org/html/0712.2471v1>. Search/open refs: `turn1608search0`, `turn1611view0`, `turn1612view0`, `turn1615view0`.
2. **Smith–Smolin–Winter**, *The quantum capacity with symmetric side channels*, quant-ph/0607039. Theorem 6 says `Qss(M)=Q(M)` for degradable `M`; additivity and postprocessing then give `Qss(K)≤Udeg(K)`. URL: <https://arxiv.org/pdf/quant-ph/0607039>. Refs: `turn1608search1`, `turn1612view1`, `turn1615view1`.
3. **Smith**, *The private classical capacity with a symmetric side channel and its application to quantum cryptography*, arXiv:0705.3838v1. Degradable channels have `P=Q`; Theorem 5 characterizes the symmetric-assisted private capacity. URL: <https://arxiv.org/html/0705.3838v1>. Refs: `turn1611view2`, `turn1612view2`, `turn1615view3`.
4. **Leung–Watrous**, *On the complementary quantum capacity of the depolarizing channel*, Quantum 1, 28 (2017), Theorem 1 and its near-pure-input proof; Theorem 2 extends to qubit Pauli channels with at least three nonzero Pauli weights. URL: <https://quantum-journal.org/papers/q-2017-09-19-28/pdf/>. Refs: `turn1608search5`, `turn1612view4`, `turn1615view4`.
5. **Singh–Datta**, *Detecting positive quantum capacities of quantum channels*, npj Quantum Information 8 (2022). Theorem II.7 and Corollary II.8 give general kernel-mass/rank-jump positivity tests for a channel or its complement. URL: <https://www.nature.com/articles/s41534-022-00550-2>. Ref: `turn1623search0`; the theorem text also returned at `turn1623search32` from the Cambridge author manuscript <https://api.repository.cam.ac.uk/server/api/core/bitstreams/1c89143a-2bb2-4d85-ba2c-bca48cd368e7/content>.
6. **Leditzky–Leung–Smith**, *Quantum and private capacities of low-noise channels*, arXiv:1705.04335 / PRL 120, 160503 (2018). Theorems 12 and 14 were read in full: general low-noise corrections are `O(ε^(3/2)|log ε|)` and the qubit depolarizing corrections improve to `O(p²|log p|)`. They do not assert exact equality at every fixed nonzero noise. URL: <https://arxiv.org/pdf/1705.04335>. Refs: `turn1629view0`, `turn1638view2`, `turn1638view3`.
7. **Watanabe**, *Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels*, arXiv:1110.5746v3 / PRA 85, 012326 (2012). Theorems 1–2 require zero complementary quantum/private capacity. Proposition 2 gives strict one-shot private advantage from a negative-Ic state supported inside a full-rank optimizing state; Proposition 3 connects global Ic concavity with the absence of private information in the reverse comparison. These hypotheses cannot simply be assigned to depolarizing channels. URL: <https://arxiv.org/pdf/1110.5746>. Refs: `turn1656view1`, `turn1660view1`, `turn1664view2`.
8. **Wu–Ma–Fullwood**, *On small perturbations of coherent information*, arXiv:2507.16920v2 / PRA 113, 012431 (2026). Section V, Proposition 4 and Example 2, recover a strict **one-shot** private/quantum gap for depolarizing channels in the range where the completely mixed state is a coherent-information optimizer. Their parameter is the replacer probability `q`, with reported range `0<q≤0.2524`; it is not our Pauli error probability `p`. This is not a theorem `P>Q` after regularization. URL: <https://arxiv.org/html/2507.16920v2>. Refs: `turn1660view0`, `turn1664view0`, `turn1664view1`.

The rank-jump principle is established literature. The proof below is a quantitative elementary specialization to the **actual singlet channel**, and the all-`n` product-embedding/orbit consequence is the useful project-specific connection. No literature priority is claimed.

The global Jensen test is therefore not new in itself: private information is exactly the difference between Ic of the mean and mean Ic. The new issue in this model is to preserve a general private witness through the full singlet restriction with effective cost, or to compare its global value to `c_n`. Section 7 supplies the former; a strict regularized physical capacity separation remains unproved.

## 3. Elementary negative-Ic witness inside the actual `A4`

Write `R_b(X)=Tr(X)I_b/b`. Since
\[
\mathcal N_p=(1-q)\operatorname{id}+q\mathcal R_2,
\]
the all-replacer term in the fourfold tensor product gives the CP-order inequality
\[
K_4\succeq a\mathcal R_{16},\qquad
C_{K_4}\succeq\frac a{16}I_{B_4}\otimes I_{A_4}.
\tag{D6}
\]
Here `C_K` is the unnormalized Choi operator. Since `dim A4=2`, choose any orthonormal singlets `u,v`. Put `β=a/16`, `σ_u=K4(u)`, `σ_v=K4(v)`. In particular `σ_u≥βI`, and
\[
D(\sigma_v\Vert\sigma_u)\le\log_2(1/\beta)=C.
\tag{D7}
\]

Use a minimal actual complement in the inherited Gram form
\[
E_4(\rho)=L(I_{16}\otimes\rho^T)L^\dagger,
\qquad L^\dagger L=C_{K_4}^T\succeq\beta I.
\tag{D8}
\]
Output isometries into the complete actual Pauli bath do not change any entropy or measurement probability. Let `L_u,L_v` be its two input columns of size 16, and let `P` project onto the kernel of `E4(u)=L_u L_u†`. The probability with which the state `E4(v)` reaches that kernel is
\[
\begin{aligned}
\alpha&=\operatorname{Tr}[P L_vL_v^\dagger]\\
&=\operatorname{Tr}[C_{vv}-C_{vu}C_{uu}^{-1}C_{uv}]
\ge16\beta=a.
\end{aligned}
\tag{D9}
\]
For the last inequality, the Schur complement has quadratic form
\[
y^\dagger(C_{vv}-C_{vu}C_{uu}^{-1}C_{uv})y
=\min_x (x,y)^\dagger C(x,y)\ge\beta\|y\|^2.
\]
This also makes explicit why invertibility of the actual Gram matrix matters; it is not an assumed abstract environment.

For `0<ε<1`, let `ρ_ε=(1−ε)u+εv`. Pure input states have equal Bob and bath entropy, hence
\[
I_c(K_4,\rho_\epsilon)=\chi_B-\chi_E
\tag{D10}
\]
for the binary ensemble `{(1−ε,u),(ε,v)}`. The relative-entropy decomposition at the anchor `σ_u` gives
\[
\chi_B\le\epsilon D(\sigma_v\Vert\sigma_u)\le\epsilon C.
\tag{D11}
\]
Measuring `{P,I−P}` at the actual bath yields a classical Z-channel, so data processing gives
\[
\chi_E\ge h_2(\epsilon\alpha)-\epsilon h_2(\alpha)
\ge\epsilon\alpha[\log_2(1/\epsilon)-\log_2 e].
\tag{D12}
\]
The last elementary bound uses `h2(x)≥x log(1/x)` and
`−(1−x)log2(1−x)≤x log2 e`.

Take `ε=δ4(p)` from (D1). Its logarithm exceeds `log2 e`; therefore `α≥a` can be substituted in (D12), obtaining
\[
\chi_E\ge\epsilon[C+1+a(2-\log_2 e)],\qquad
I_c(K_4,\rho_\epsilon)
\le-\epsilon[1+a(2-\log_2 e)]\le-\delta_4(p).
\tag{D13}
\]
Every step is analytic; no eigenvalue scan, entropy fit, numerical envelope, or code enumeration enters.

## 4. Tensor embedding and the actual irreducible orbit

Let `k=floor(n/4)`. The tensor product of `k` four-qubit singlet spaces, and for `n=4k+2` one fixed two-qubit singlet, is an isometric subspace of the **full** `A_n`. The physical channel on that subspace is exactly a product of the corresponding physical channels. The leftover two-qubit input is pure and contributes zero Ic. Thus
\[
I_c\!\left(K_n,\rho_{\delta_4}^{\otimes k}\otimes s_2\right)
=k I_c(K_4,\rho_{\delta_4})\le-k\delta_4.
\tag{D14}
\]
This is a legal lower witness for the negative of the minimum. It does not replace the complete `A_n` by the product domain for any converse.

For any channel and ensemble, exactly
\[
I(X:B)-I(X:E)=I_c(K,\bar\rho)-\sum_xp_x I_c(K,\rho_x).
\tag{D15}
\]
Now take the finite `S_n` orbit of the input in (D14). Covariance gives the same Ic on every orbit point, and irreducibility of the Specht representation `(n/2,n/2)` gives mean `pi_n`. Therefore
\[
P^{(1)}(K_n)\ge I_c(K_n,\pi_n)-I_c(K_n,\rho_{\delta_4}^{\otimes k}\otimes s_2)
\ge I_c(K_n,\pi_n)+k\delta_4.
\tag{D16}
\]
Monotonicity of private capacity under Bob postprocessing and `P(M)=Q(M)` for a degradable extension imply (D2), and (D3) follows from the inherited `U_J=Ic(M_J,pi_n)`.

## 5. Choi hashing baseline has only a logarithmic singlet cost

On the full physical input space put `b=2^n`, `ζ=V_n pi_n V_n†`, `ν=I_b/b`. Then `D(ζ||ν)=s_n`. Since `N_p^n` is unital, Bob DPI yields
\[
0\le\Delta_B:=n-S(K_n\pi_n)
=D(K_n\pi_n\Vert I_b/b)\le s_n.
\tag{D17}
\]
Use the full actual Pauli complement with labels `P` and weights `w_P`. At input `ν`, Pauli orthogonality gives `E_phys(ν)=diag(w)`. Every input has the same Pauli-label diagonal `w`. Hence
\[
\begin{aligned}
0\le\Delta_E&:=nH_4(p)-S(E_n\pi_n)\\
&=D(E_{\rm phys}(\zeta)\Vert\operatorname{diag}w)\le D(\zeta\Vert\nu)=s_n.
\end{aligned}
\tag{D18}
\]
Subtracting gives
\[
I_c(K_n,\pi_n)=n[1-H_4(p)]+\Delta_E-\Delta_B,
\tag{D19}
\]
and therefore (D4), with the correct `s_n`, rather than `2s_n`, absolute bound.

## 6. Exact boundary test and what remains open

Let a proposed construction claim both exact actual feasibility and
\[
U_n\le I_c(K_n,\pi_n)+r_n,\qquad r_n=o(n).
\]
Equations (D2)–(D3) reject it for all sufficiently large even `n`: necessarily `r_n≥floor(n/4)δ4`. This is an actual method-family no-go, valid for arbitrary finite auxiliary dimensions and collective bath processing. The same test applies to a claimed retained-information formula:
\[
I(R:G)\le I(R:E)-\lfloor n/4\rfloor\delta_4(p)
\tag{D20}
\]
for every feasible Choi bath compression. The relevant loss is the actual `pi` reference information, not a low-order spin tail.

At `p=0`, `a=0` and the proof cannot be applied. Indeed `K_n` is isometric, `Ic(K_n,ρ)=S(ρ)≥0`, and `Udeg=log d_n=Ic(pi_n)`; (D3) must disappear. As `p↓0`, the explicit `δ4(p)` tends to zero faster than any fixed power. This is consistent with the low-noise theorem rather than conflicting with it.

The remaining quantity is the genuine global input advantage `α_n`. The rigorous comparison is
\[
\boxed{
U_{\rm deg}(K_n)-c_n\ge
\lfloor n/4\rfloor\delta_4(p)-\alpha_n.
}
\tag{D21}
\]
To turn it into an extensive obstruction requires a certified all-input upper bound
`limsup α_n/n<δ4(p)/4`, or a stronger actual negative-Ic/private witness that overtakes such an upper bound. Neither is proved here. Generic channels with `P>Q`, two-way/Rains gaps, or low-`n` scans cannot fill that missing comparison. Conversely, proving equality `P=Q` alone would not prove a tight degradable extension: `Udeg` can still exceed both.

## 7. Effective private-information transfer to the actual full singlet

This strengthens the fixed-block obstruction. It connects the actual singlet model to the physical depolarizing channel:
\[
\boxed{
\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{P^{(1)}(K_N)}N
=\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{P(K_N)}N
=P(\mathcal N_p).
}
\tag{D22}
\]
There is no input-rank or ensemble-alphabet restriction. Every extra physical spin undergoes the same actual noise. The proof makes a low-spin comparison through a **deterministic product-Pauli gauge**, rather than assuming an arbitrary input already has a typical spin distribution.

The basic transfer argument is D's; root improved the initial `J²` Markov gauge to a direct high-spin projector gauge, strengthened the maximally mixed spin tail, and supplied the final same-length stopping step. E independently checked the information identities, carrier completion, and finite-label twirl. These provenance notes distinguish new-to-this-round work from the inherited `Ic` fusion and the older spin law.

### 7.1 Effective finite statement

For even `N≥256`, define
\[
J=\left\lceil\sqrt{3N\ln(N+1)}\right\rceil,\qquad m=N-2J,
\]
so `m` is a positive even integer. Put
\[
\begin{aligned}
B_N={}&6\log_2(m+1)+\log_2(m/2+1)\\
&+\frac{m}{(N+1)^5}+2\log_2(2J+1),\\
F_N^{\rm priv}={}&4J+B_N=O(\sqrt{N\ln N}).
\end{aligned}
\tag{D23}
\]
Then
\[
\boxed{
P^{(1)}(K_N)\ge
P^{(1)}(\mathcal N_p^{\otimes m})-B_N,
}
\tag{D24a}
\]
and the same-length version is
\[
\boxed{
0\le P^{(1)}(\mathcal N_p^{\otimes N})-P^{(1)}(K_N)
\le F_N^{\rm priv}.
}
\tag{D24b}
\]
The finite comparison is effective and does not contain an unknown capacity or an unknown regularization modulus. The passage from either single-letter sequence to capacity still uses its ordinary asymptotic coding theorem.

### 7.2 Deterministic product-Pauli gauge controls the tail itself

Take any finite mixed-state ensemble `{p_x,ρ_x}` on the full `m` physical qubits, with mean `barρ`, and private objective
\[
V=I(X:B)-I(X:E).
\]
Let `Π_(>J)` be the total-input-spin projector. Averaging all product Pauli conjugations gives the completely mixed input:
\[
\mathbb E_U U\bar\rho U^\dagger=I_{2^m}/2^m.
\]
Hence one deterministic product Pauli `U=⊗_iU_i` obeys
\[
\operatorname{Tr}[\Pi_{>J}U\bar\rho U^\dagger]
\le2^{-m}\operatorname{Tr}\Pi_{>J}.
\tag{D25}
\]
Apply this same `U` to every ensemble state. Product covariance of `N_p^m` preserves both Bob and complete-bath Holevo informations. No averaging or entropy cost enters this gauge choice.

For the maximally mixed physical input, the spin weight is
\[
q_j^{\rm mix}
=\frac{(2j+1)\,\dim M_{m,j}}{2^m},\qquad
\dim M_{m,j}
=\binom m{m/2-j}-\binom m{m/2-j-1}.
\]
Since `2j+1≤m+1` and `dim M_(m,j)≤binom(m,m/2−j)`, summing **before** applying Hoeffding gives
\[
\begin{aligned}
q_{>J}^{\rm mix}
&\le(m+1)\Pr\{\operatorname{Bin}(m,1/2)\le m/2-J-1\}\\
&\le(m+1)\exp[-2(J+1)^2/m].
\end{aligned}
\tag{D26}
\]
If `J≥m/2`, the tail is zero. For the parameters in (D23), the upper bound is at most `(N+1)^(−5)`, because `m≤N` and `J²≥3N ln(N+1)`.

This is a distribution of the deliberately gauged **input** used in a private ensemble comparison. It is distinct from the inherited input-independent **Bob output** spin law of the actual singlet channel.

### 7.3 Exact finite collective twirl and its one-label cost

Write
\[
(\mathbb C^2)^{\otimes m}
=\bigoplus_{j=0}^{m/2}V_j\otimes M_{m,j},\qquad
r_m=\sum_{j=0}^{m/2}(2j+1)^2\le(m+1)^3.
\]
All vectorized collective unitaries `|g^⊗m⟩⟩` lie in a complex `r_m`-dimensional subspace. Their rank-one Choi operators lie in a real Hermitian space of dimension `r_m²`, and have the same trace. The Haar average therefore lies in a convex hull of affine dimension at most `r_m²−1`. Carathéodory gives an **exact** collective twirl with at most `r_m²` rotations. A label `G`, independent of `X`, suffices with
\[
H(G)\le2\log_2r_m\le6\log_2(m+1).
\tag{D27}
\]
One may add one bit to every bound here if instead using the looser cardinality `r_m²+1`; the stated stronger count uses the fixed-trace hyperplane explicitly.

Each conditional ensemble at fixed `G` is unitarily equivalent through the physical channel to the original one, both at Bob and at the actual bath. Therefore
\[
\begin{aligned}
I(X:B)_{\rm tw}&=I(X:B)_{\rm old}-I(X:G\mid B),\\
I(X:E)_{\rm tw}&=I(X:E)_{\rm old}-I(X:G\mid E),
\end{aligned}
\]
and hence
\[
V_{\rm tw}\ge V-H(G).
\tag{D28}
\]
Only **one** label entropy is required. The group label is not given freely in the constructed witness; the equation accounts for discarding it.

The twirled ensemble is
\[
\rho_x^{\rm tw}=\bigoplus_jq(j\mid x)
\xi_{xj}^{M_{m,j}}\otimes\pi_{V_j}.
\tag{D29}
\]
The collective twirl preserves every total-spin projector, so its mean tail `q(j>J)` satisfies (D25)–(D26), hence is at most `(N+1)^(−5)`.

### 7.4 Resolve the mathematical spin mixture without a free physical flag

For `q_j>0`, let `v_j` be the **actual physical-channel** private objective of the conditional ensemble
\[
\{p(x\mid j),\ \xi_{xj}\otimes\pi_{V_j}\}.
\]
The carrier purification has not been added and is not given to Eve. Temporarily attaching the mathematical branch label `j` to both output states yields
\[
\begin{aligned}
V_{\rm tw}
&\le I(X:BJ)-I(X:EJ)+H(J)\\
&=\sum_jq_jv_j+H(J),\qquad
H(J)\le\log_2(m/2+1).
\end{aligned}
\tag{D30}
\]
This is an entropy inequality, not a physical free-flag operation. Each `v_j≤m`, because Bob's Holevo information is at most `m`. Thus
\[
\sum_{j\le J}q_jv_j
\ge V-H(G)-H(J)-m\,q(j>J).
\tag{D31}
\]
If the right side is nonnegative, some `j≤J` attains at least that right side, since the head probability is at most one. If it is negative, the final claimed lower bound follows from the trivial zero-information ensemble. There is no assumption that every sector's private objective has the same sign.

### 7.5 Complete the selected carrier with actual noisy spins

For the selected `j`, add `T≅V_j`, realized as the fully symmetric spin-`j` subspace of `2j` new physical qubits. Replace `pi_Vj` by the fixed spin singlet on `V_j⊗T`:
\[
\widehat\rho_{xj}=
\xi_{xj}^{M_{m,j}}\otimes|s_j\rangle\!\langle s_j|^{V_jT}.
\tag{D32}
\]
These are inputs of the actual full `A_(m+2j)`. Tracing `T` restores the old physical `m`-spin state. Subject all new spins to the actual channel, with outputs `B_T,E_T`. Bob can discard `B_T`, so his Holevo information cannot decrease. For the actual bath,
\[
\begin{aligned}
I(X:EE_T)-I(X:E)
&=I(X:E_T\mid E)\\
&\le I(X:T\mid E)\le2\log_2(2j+1).
\end{aligned}
\tag{D33}
\]
The first inequality is conditional mutual information data processing under the actual complementary channel on `T`; the last uses the **input carrier support** dimension, not the physical bath dimension. Hence the new singlet ensemble has objective at least
\[
v_j-2\log_2(2j+1).
\tag{D34}
\]
Append `J−j` pure physical singlet pairs. Their actual Bob and bath states are independent of the private label, so neither Holevo information changes. The resulting ensemble belongs to the full `A_N`, since `N=m+2J` exactly. Taking the supremum over the original ensemble proves (D24a).

### 7.6 Same-length private stopping law

Take any ensemble on `N` physical inputs and reduce it to its first `m` inputs. Let `B_t,E_t` denote the outputs of the remaining `N−m` positions. The old and reduced physical marginal ensembles match exactly, so
\[
\begin{aligned}
V_N-V_m
&=I(X:B_t\mid B_m)-I(X:E_t\mid E_m)\\
&\le2\log_2\dim B_t=2(N-m)=4J.
\end{aligned}
\tag{D35}
\]
After taking suprema,
\[
0\le P^{(1)}(\mathcal N_p^{\otimes N})
-P^{(1)}(\mathcal N_p^{\otimes m})\le4J.
\tag{D36}
\]
The first inequality follows by padding the reduced ensemble with a fixed pure input. Combining with (D24a) proves (D24b). The opposite bound `P1(K_N)≤P1(N_p^N)` is just restriction of the encoder domain. This stopping law is for the private objective itself; it does not reuse the old `t` stopping constants.

### 7.7 Capacity regularization and the actual necessary law

The private-capacity theorem and superadditivity imply
\[
\frac1N P^{(1)}(\mathcal N_p^{\otimes N})\longrightarrow P(\mathcal N_p)
\]
also along even integers. Equation (D24b) therefore proves the first limit in (D22). The sandwich
\[
P^{(1)}(K_N)\le P(K_N)
\le P(\mathcal N_p^{\otimes N})=N P(\mathcal N_p)
\tag{D37}
\]
proves the second limit. Here `V_N` is only a restricted encoder; no communication assistance was added.

Using `Udeg(K_N)≥P(K_N)` and the inherited `c_N/N→Q(N_p)` gives
\[
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge P(\mathcal N_p)-Q(\mathcal N_p).
}
\tag{D38}
\]
In particular,
\[
\boxed{
U_{\rm deg}(K_N)-c_N=o(N)
\ \Longrightarrow\ 
P(\mathcal N_p)=Q(\mathcal N_p).
}
\tag{D39}
\]
This is a necessary law for the **complete actual singlet model**. A proof of strict `P>Q` for this physical depolarizing channel would now transfer to an extensive obstruction for every degradable extension, with arbitrary finite bath auxiliaries. No such strict separation is proved here. Equality of the capacities would remain insufficient to prove that `Udeg` is tight.

## 8. Stronger asymptotic Choi-price obstruction from one physical qubit

The elementary rank-jump proof in §3 also applies to the unrestricted one-qubit physical channel. Put
\[
q=4p/3,\qquad C_1=\log_2(2/q),\qquad
\boxed{\epsilon_1(p)=2^{-[(C_1+1)/q+2]}>0.}
\tag{D40}
\]
Since `N_p≥q R_2`, its unnormalized Choi satisfies `C_(N_p)≥(q/2)I`. For any orthogonal pure physical qubit states `u,v`, the same Schur-complement argument gives kernel measurement probability `α≥q`, and the Bob relative-entropy anchor costs at most `C1`. Thus
\[
I_c(\mathcal N_p,(1-\epsilon_1)u+\epsilon_1v)\le-\epsilon_1.
\tag{D41}
\]
The physical Pauli orbit has mean `I_2/2`. The private-information ensemble identity therefore gives
\[
P^{(1)}(\mathcal N_p)\ge1-H_4(p)+\epsilon_1(p).
\tag{D42}
\]
Taking tensor-product ensembles gives
`P1(N_p^N)≥N[1−H4(p)+ε1(p)]`, even if the displayed lower bound happens to be negative. Combine with the same-length finite transfer (D24b) and the Choi comparison (D4): every exact actual degradable extension satisfies
\[
\boxed{
U_J\ge N[1-H_4(p)+\epsilon_1(p)]-F_N^{\rm priv},
}
\tag{D43}
\]
\[
\boxed{
h_J(\pi_N)=U_J-I_c(K_N,\pi_N)
\ge N\epsilon_1(p)-F_N^{\rm priv}-s_N.
}
\tag{D44}
\]
This strengthens (D3) asymptotically, while (D3) is the direct finite-`n` singlet proof and needs no boundary conversion. In information-retention form,
\[
I(R:G)\le I(R:E)-N\epsilon_1(p)+F_N^{\rm priv}+s_N.
\tag{D45}
\]
Thus, for every fixed positive `p`, a feasible actual bath compression must delete an extensive amount of Choi reference information. The optimizing-input advantage can still absorb that cost:
\[
U_{\rm deg}(K_N)-c_N
\ge N\epsilon_1(p)-F_N^{\rm priv}-s_N-\alpha_N.
\tag{D46}
\]
In particular, any exactly feasible family with `h_J(pi_N)=o(N)` is ruled out. Tightness against a general high-rank input is not ruled out.

The stronger necessary hashing test is consequently
\[
U_{\rm deg}(K_N)-c_N=o(N)
\quad\Longrightarrow\quad
Q(\mathcal N_p)\ge1-H_4(p)+\epsilon_1(p).
\tag{D47}
\]
This does not contradict the low-noise primary theorem: `ε1(p)` tends to zero faster than every power of `p`, whereas the known upper uncertainty is `O(p²|log p|)`. The boundary `p=0` again has no rank jump and no positive price tax. The one-qubit positivity mechanism is existing Leung–Watrous/Singh–Datta theory; (D43)–(D46) are its effective transfer to this actual full-singlet extension problem.

In particular, the qualitative physical `P1>Q1` effect in the low-noise range is already in Watanabe's criterion and Wu–Ma–Fullwood's depolarizing Example 2. The explicit elementary `ε1` and its actual full-singlet implication here should not be described as discovery of that physical one-shot separation.

A useful counterfactual test follows. If, at a fixed `p>0` with nonnegative hashing value, the exact physical quantum capacity were equal to hashing, then
\[
\boxed{
Q(\mathcal N_p)=1-H_4(p)
\quad\Longrightarrow\quad
\liminf_{N\ {\rm even}}\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge\epsilon_1(p)>0.
}
\tag{D47b}
\]
More generally a certified global upper bound
`Q(N_p)≤1−H4(p)+ε1(p)−δ` would prove an actual extension-family gap of at least `δ`. Such an upper bound is not supplied here. In the low-noise range where single-use coherent information equals hashing, a successful tight `Udeg` construction would therefore also imply strictly positive superadditivity beyond the hashing rate, at every fixed nonzero `p` in that range. This implication is a barrier test, not a proof that the physical superadditivity occurs.

## 9. Symmetric quantum assistance also transfers, uniformly in its dimension

The broad-source check leaves another necessary equality, with an effective finite boundary cost:
\[
\boxed{
\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{Q_{ss}(K_N)}N=Q_{ss}(\mathcal N_p).
}
\tag{D48}
\]
The known capacity formula and additivity here are **not new**: Smith–Smolin–Winter, Theorem 2, Lemma 3, and Eq. (25), quant-ph/0607039; see <https://arxiv.org/pdf/quant-ph/0607039>, refs `turn1645view0`, `turn1645view1`, `turn1645view3`. They permit
\[
Q_{ss}(L)=\sup_{\mathcal A\ {\rm finite\ symmetric}}
\max_\rho I_c(L\otimes\mathcal A,\rho),
\tag{D49}
\]
and `Qss(L1⊗L2)=Qss(L1)+Qss(L2)`. The new-to-this-round point is the physical-input-to-full-singlet comparison below. It uses the inherited complete-reference carrier completion lemma, with its hypotheses explicitly checked.

### 9.1 The quantum-memory issue in the tail bound

Fix an arbitrary finite symmetric assistant `A:S→F`, with complementary output `G`. Its Stinespring isometry has swap-invariant range on `F⊗G`; thus **every** input, including one entangled with the physical input, gives identical reduced states on `F` and `G`. This remains true after conditioning on a physical input-spin sector.

For any state of `m` physical inputs jointly with `S`, and complete physical environment `E_m` of dimension at most `4^m`, therefore
\[
\begin{aligned}
I_c(\mathcal N_p^{\otimes m}\otimes\mathcal A,\rho)
&=S(B_mF)-S(E_mG)\\
&\le S(F)+m-[S(G)-2m]=3m.
\end{aligned}
\tag{D50}
\]
This upper bound is independent of `dim S,F,G` and holds in every conditional spin branch. No assertion that spin labels are independent of the assistant is used.

### 9.2 Gauge, exact mixtures, and carrier completion

For any joint input `ρ_(physical,S)`, apply the deterministic product-Pauli tail gauge to its **physical marginal**. Its total coherent information through `N_p^m⊗A` is unchanged by covariance. Collective twirling on the physical subsystem has the same finite label (D27). The exact coherent-information mixture identity gives
\[
f_{\rm tw}=f_{\rm old}+\chi_{B_mF}(G)-\chi_{E_mG}(G)
\ge f_{\rm old}-H(G_{\rm label}).
\tag{D51}
\]
Here `G_label` denotes the classical twirl label and is distinct from the assistant's environment `G`. The branches have identical `f_old`, and both Holevo quantities are bounded by the label entropy.

After the twirl, the conditional input of spin `j` is
`ξ_j^(M_(m,j) S)⊗pi_(V_j)`. Let its coherent information through the **same** physical channel and assistant be `f_j`. A second exact mixture identity yields
\[
f_{\rm tw}=\sum_jq_jf_j+\chi_{B_mF}(J)-\chi_{E_mG}(J),
\]
so
\[
\sum_jq_jf_j\ge f_{\rm old}-H(G_{\rm label})-H(J).
\tag{D52}
\]
Equation (D50) bounds the tail by `3m q_(>J)`. As in the private proof, one can choose a head branch whenever the resulting lower bound is positive; otherwise the zero-rate input suffices.

Complete its carrier with `T≅V_j` using actual noisy spins, as in (D32). The complete-reference carrier lemma gives
\[
f_{\rm new}-f_j
=-\log_2 r+I(T:E_{\rm old})+
\bigl[I(R:E_{\rm old}T)-I(R:E_{\rm old}E_T)\bigr]
\ge-\log_2 r,\quad r=2j+1.
\tag{D53}
\]
For clarity, purify `ξ_j^(M S)` by `R`. In the new input, `V_jT` is a fixed pure singlet, so `ρ_(RT)=ρ_R⊗pi_T`. In the old input, the full reference is `RT`; in the new input it is `R`. `E_old` includes **both** the physical old bath and the assistant's environment. The bracket is nonnegative under the actual complementary channel on `T`. These are exactly the hypotheses of the inherited arbitrary-spectator completion lemma; the assistant is included without dropping any reference system.

Append the remaining pure physical singlet pairs and take the supremum over joint inputs and over all finite symmetric assistants. With `N,J,m` as in (D23), put
\[
B_N^{ss}=6\log_2(m+1)+\log_2(m/2+1)
+\frac{3m}{(N+1)^5}+\log_2(2J+1).
\tag{D54}
\]
Then
\[
Q_{ss}(K_N)\ge Q_{ss}(\mathcal N_p^{\otimes m})-B_N^{ss}
=mQ_{ss}(\mathcal N_p)-B_N^{ss}.
\tag{D55}
\]
The opposite bound follows by encoder restriction and additivity. Also `Qss(N_p)≤Qss(id_2)=1`, since `N_p` is a Bob postprocessing of a degradable identity channel. Thus the effective finite comparison is
\[
\boxed{
0\le NQ_{ss}(\mathcal N_p)-Q_{ss}(K_N)
\le2J+B_N^{ss}.
}
\tag{D56}
\]
This proves (D48), with a dimension-uniform normalized error `O(sqrt(ln N/N))`.

### 9.3 What it rules out

Every degradable extension `M` of `K_N` satisfies
`Qss(K_N)≤Qss(M)=Q(M)`. Combining (D38) and (D56),
\[
\boxed{
\liminf_{N\ {\rm even}}\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge\max\{P(\mathcal N_p),Q_{ss}(\mathcal N_p)\}
-Q(\mathcal N_p).
}
\tag{D57}
\]
Consequently, `Udeg(K_N)−c_N=o(N)` forces both
\[
\boxed{
P(\mathcal N_p)=Q(\mathcal N_p),\qquad
Q_{ss}(\mathcal N_p)=Q(\mathcal N_p).
}
\tag{D58}
\]
No strict capacity separation for this actual physical channel is established in this report. Neither equality, separately or together, proves the existence of an asymptotically tight degradable extension. They are necessary tests which a proposed construction must pass.



