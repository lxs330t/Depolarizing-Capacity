# Independent audit: the error-correcting subcode normal form and its exact interface to the deficit

Date: 2026-10-19. This note independently checks Round10 B's `geometry/PROOFS.md`, Sections 2–4, and derives the optimized-deficit consequences. The scalar-compression existence theorem is known (Knill–Laflamme–Viola and Weaver); its entropy-controlled score application is reconstructed in B and independently verified here. No all-code final converse is claimed.

All logarithms are base two. Physical noise `p in [0,1]` is arbitrary throughout. In particular no single-point numerical result enters this theorem or its proof.

## 1. Independent proof of scalar compression and its low-entropy partition

An operator system `S` on `C^D` contains identity and is closed under adjoint. Write `s>=1` for an integer upper bound on its complex dimension, equivalently on the real dimension of its Hermitian part.

Choose a Hermitian spanning family `H_1=I,H_2,...,H_s`, padding if necessary. Greedily choose unit vectors `v_i` orthogonal to all previously generated `H_a v_j`. At stage `i`, the forbidden dimension is at most `s(i-1)`, so at least

\[
q=\lceil D/s\rceil
\]

vectors can be chosen. Hermiticity gives

\[
\langle v_i,H_a v_j\rangle=0\quad(i\ne j).
\]

The expectation vectors `x_i=(<v_i,H_a v_i>)_(a=2)^s` lie in `R^(s-1)`. Set `r=ceil(q/s)`. Since `s(r-1)+1<=q`, classical Tverberg gives `r` disjoint convex combinations of the `x_i` with one common value. Taking the square roots of their convex weights gives orthonormal vectors `u_1,...,u_r` with scalar compression of every `H_a`. Therefore a projection `Q` exists with

\[
\operatorname{rank}Q\ge\left\lceil\frac D{s^2}\right\rceil,
\quad QXQ=c_XQ\quad(X\in S).
\tag{N1}
\]

This proof is valid also when `s>D` and only guarantees rank one. It is an existence proof, not an efficient construction claim. For `s=1`, the whole input is already a scalar compression.

Apply (N1) repeatedly to each current remainder of a given projection `P`, whose initial rank is `D`. Compression cannot increase the operator-system dimension. At each stage remove at least `ceil(d/s²)` dimensions from the current rank `d`. The resulting orthogonal projections satisfy

\[
P=\sum_jQ_j,\quad Q_jXQ_j=c_{j,X}Q_j.
\]

Let `lambda_j=rankQ_j/D` and `q_0=1/s²`. Its survival probabilities satisfy

\[
\Pr(J\ge j)\le(1-q_0)^{j-1},\quad \mathbb EJ\le1/q_0.
\]

Classical relative entropy to the geometric distribution `gamma_j=q_0(1-q_0)^(j-1)` yields

\[
\begin{aligned}
H(\lambda)
&\le-\sum_j\lambda_j\log\gamma_j\\
&=-\log q_0-(\mathbb EJ-1)\log(1-q_0)\\
&\le q_0^{-1}h_2(q_0)=:g(s).
\end{aligned}
\tag{N2}
\]

For `s>=2`,

\[
g(s)=s^2h_2(1/s^2)\le2\log s+\log e.
\tag{N3}
\]

For `s=1`, define `g(1)=0`. It is harmless for the upper bound `s` to exceed the actual dimension. The resulting partition depends on the input code and the chosen operator system, but not on any channel or noise parameter.

## 2. The exact score loss and its quantifiers

For a channel family `K_p` on one common input space, define

\[
t_p(P)=2S(K_p\pi_P)-2S(K_p^c\pi_P)-\log\operatorname{rank}P.
\]

Because the subcodes are orthogonal,

\[
\pi_P=\sum_j\lambda_j\pi_{Q_j},\quad
\chi_A=S(\pi_P)-\sum_j\lambda_j S(\pi_{Q_j})=H(\lambda).
\]

Using the true complementary output in the same entropy mixture identity,

\[
t_p(P)=\sum_j\lambda_jt_p(Q_j)
+2\chi_B(p)-2\chi_E(p)-H(\lambda).
\tag{N4}
\]

Since `0<=chi_B<=H(lambda)` and `chi_E>=0`,

\[
\boxed{\forall p,\quad\max_j t_p(Q_j)\ge t_p(P)-g(s).}
\tag{N5}
\]

The precise order is

\[
\forall P\ \exists\{Q_j\}_j\ \forall p\ \exists j=j(P,p).
\]

It is NOT `exists one j for all p`. The partition is independent of noise, but the best subcode may change with noise. Likewise the initial maximizing code `P_p` may depend on noise. This is sufficient for a parameter-uniform OPTIMIZED score inequality because every selected subcode belongs to the same channel-independent constrained family.

Every `Q_j` is itself a projection. No further spectral flattening cost is needed. The theorem changes the legal input preparation; it does not condition a fixed transmitted reference state on a free postselection event.

## 3. Exact physical k-error-correcting classes

For a physical `L`-qubit embedding `V:A->(C²)^tensor L`, define the error family

\[
\mathcal E_{L,k}=\{U_\mu:\ |\mu|\le\min(k,L)\},
\]

and its compressed error-product operator system

\[
\mathsf S_{L,k}=\operatorname{span}\{
V^\dagger E^\dagger FV:E,F\in\mathcal E_{L,k}\}.
\]

It contains identity, is closed under adjoint, and has dimension at most

\[
s_{L,k}\le M(L,2k):=
\sum_{w=0}^{\min(2k,L)}3^w\binom Lw.
\tag{N6}
\]

Indeed every product has Pauli weight at most `2k` up to a scalar phase. A projection `Q` is a scalar compression of this system exactly when

\[
Q V^\dagger E^\dagger FVQ=c_{EF}Q\quad(E,F\in\mathcal E_{L,k}),
\tag{N7}
\]

the Knill–Laflamme condition for exact correction of the whole linear span of those physical errors. The definition is independent of their probabilities, and degeneracy is retained.

Apply this to local singlet embedding `V_n`, and to the actual joint embedding `V_n tensor V_n` on `2n` physical qubits. Define

\[
\begin{aligned}
b_n^{[k]}(p)
&=\max_{Q\subseteq A_n\ \mathrm{corrects}\ \mathcal E_{n,k}}
t_{K_{n,p}}(\pi_Q),\\
T_n^{[k]}(p)
&=\max_{P\subseteq A_n^{\otimes2}\ \mathrm{corrects}\ \mathcal E_{2n,k}}
t_{K_{n,p}^{\otimes2}}(\pi_P),\\
F_n^{[k]}(p)&=T_n^{[k]}(p)-2b_n^{[k]}(p).
\end{aligned}
\tag{N8}
\]

The same integer `k` is used on the local and joint physical domains; the joint condition is correction of TOTAL weight at most `k`, not merely one error in each half. Rank-one projections always qualify. Each rank-constrained class is closed, and the finite union over ranks is compact, so the maxima exist.

If `Q_1,Q_2` are local `k`-correcting codes, their product is a joint total-weight-`k` correcting code. For joint errors `E=E_1 tensor E_2`, `F=F_1 tensor F_2` of total weights at most `k`, each local factor has weight at most `k`, so (N7) factors into scalar compressions on each side. Product-input scores add. Hence

\[
\boxed{F_n^{[k]}(p)\ge0.}\tag{N9}
\]

## 4. Exact approximation of the full optimized deficit

Let `s_l(n,k)` and `s_j(n,k)` be any integer dimension bounds for the local and joint error-product systems. Set

\[
g_l=g(s_l(n,k)),\qquad g_j=g(s_j(n,k)).
\]

Equations (N1)–(N5) give, uniformly for all physical `p`,

\[
0\le b_n(p)-b_n^{[k]}(p)\le g_l,
\qquad
0\le T_n(p)-T_n^{[k]}(p)\le g_j.
\tag{N10}
\]

Put `delta_b=b_n-b_n^[k]`, `delta_T=T_n-T_n^[k]`. Exact subtraction gives

\[
F_n-F_n^{[k]}=\delta_T-2\delta_b,
\]

so

\[
\boxed{
-2g_l\le F_n(p)-F_n^{[k]}(p)\le g_j.
}\tag{N11}
\]

Using the inherited exact flat normal form,

\[
F_n-2c_{d_n}\le\mathcal G_n\le F_n+c_{d_n^2},
\]

we obtain the complete bridge

\[
\boxed{
F_n^{[k]}(p)-2g_l-2c_{d_n}
\le\mathcal G_n(p)
\le F_n^{[k]}(p)+g_j+c_{d_n^2}.
}\tag{N12}
\]

This is the correct optimized-deficit reduction. It does not bound the right-hand constrained deficit itself, and it does not assert that the constrained class has low legal product-preimage cost.

### 4.1 Exact one-error singlet specialization

The actual singlet identities in B give

\[
s_l(n,1)\le\frac{(n-1)(n-2)}2,
\qquad s_j(n,1)\le n^2-3n+1.
\tag{N13}
\]

They follow from `P_0 sigma_i^a P_0=0`, scalar reduction of two Cartesian indices, the swap identity `sigma_i dot sigma_j=2S_ij-I`, and the `n` independent row-sum relations

\[
\sum_{j\ne i}S_{ij}=\frac{n-4}{2}I.
\]

Across two singlet halves, cross-half weight-two operators vanish and the identity is shared. Substitution in (N12) gives an explicit `O(log n)` error while restricting ALL near-optimal flat competitors to exactly one-error-correcting codes. No numerical point is used.

### 4.2 Growing k and an explicit geometrically summable loss

For any `0<alpha<1`, choose `k_n=floor(n^alpha)`. Then `k_n<=n`; for the joint system,

\[
M(2n,2k_n)\le(2k_n+1)(6n)^{2k_n},
\]

and hence

\[
g_j\le4k_n\log(6n)+2\log(2k_n+1)+\log e.
\tag{N14}
\]

For the local system, either use `M(n,2k_n)` with the exact `min(2k_n,n)` cutoff, or the same convenient upper bound as (N14). Thus the two sides of (N12) have a fully explicit `O(n^alpha log n)` normal-form cost, uniformly in `p`.

For a direct all-even-`n>=4` envelope, put `ell_n=log(n+1)`. Since `k_n<=n^alpha`, `log(6n)<=3ell_n`, `2k_n+1<=3n`, and `log e<2`,

\[
g_j\le16n^\alpha\ell_n.\tag{N15}
\]

Indeed the leading term is at most `12n^alpha ell_n`, while the remaining `2log(3n)+log e` is at most `4n^alpha ell_n` for `n>=4`. The same envelope works for `g_l`.

With `q=2^{-(1-alpha)}<1`, the normalized dyadic tail is explicitly bounded by

\[
\boxed{
\sum_{j\ge0}\frac{g_j(2^jN,k_{2^jN})}{2^jN}
\le16N^{\alpha-1}
\left[\frac{\log(N+1)}{1-q}+\frac q{(1-q)^2}\right].
}\tag{N16}
\]

Here `g_j(m,k)` means the JOINT-system normal-form cost, not a scale index. The analogous bound holds for the local cost. This tail is effective and does not contain the unknown capacity. Fixed-ratio fusion tails can be controlled by the same elementary geometric series, retaining the inherited length shifts.

For the local bound in (N14), the exact `M(n,2k_n)` is always well-defined even at small blocks where `2k_n>n`; the coarse `(2k_n+1)(3n)^(2k_n)` remains a valid upper bound by adding harmless terms beyond the physical cutoff. There is no undefined asymptotic starting block.

## 5. Reconciliation with low-cost coverage

There are two different meanings of "covered class" and they MUST NOT be identified.

1. The new constrained class is `KL_k`: exact scalar compression of a specified low-weight physical error-product system. The theorem above proves near-optimal coverage by this class with loss `g_j`.
2. The earlier legal comparison class requires a success-preserving comparison to a convex hull with explicit legal local product preimages, at relative-entropy cost `u`. Theorem (N5) does not construct such a comparator.

Suppose a FUTURE theorem proves the legal comparison hypothesis for every joint `KL_k` code at a cost `u_I(n)`, uniformly on `p in I`. The already audited cost conversion then yields

\[
T_n^{[k]}(p)\le2b_n(p)+\Phi_n(u_I(n)).
\]

The comparison on the right is to unrestricted local codes; it need not preserve exact `k` correction. Combining with (N10),

\[
\boxed{
F_n(p)\le\Phi_n(u_I(n))+g_j,
\qquad
\mathcal G_n(p)\le\Phi_n(u_I(n))+g_j+c_{d_n^2}.
}\tag{N17 CONDITIONAL}
\]

No `2g_l` penalty is needed in this direction. Local `KL_k` losses enter only if the target comparison is intentionally restricted to local `k`-correcting codes, or for the reverse reduction (N12).

Alternatively, suppose only near-optimal `KL_k` codes admit comparison, with additional score loss `ell_I(n)`. Then simply add `ell_I(n)` on the right in (N17). A proof of `u_I(n)<=C_In^beta`, `beta<1`, plus an explicit summable `ell_I(n)`, would be enough through the parameter-independent `Phi_n`; neither is established here.

The actual typical error weight is linear at fixed interior `p`, while `k_n=o(n)`. Consequently the exact correction event guaranteed by the present theorem is exponentially rare uniformly on `I subset (0,1/4)`. This does not mean other errors are uncorrectable. It means one cannot infer actual-noise decoupling, small true leakage, or low legal product cost from low-weight exact KL alone.

## 6. Combining with typical-spin channel truncation

Keep the same physical KL-constrained input class when replacing the actual output channel by B's normalized good-spin comparison channel. If the per-half omitted probability is `epsilon`, its input-independent flag law gives a same-input score error at most `4epsilon S(tau)`. Thus, even after optimizing over the fixed KL class,

\[
|b_n^{[k]}-b_{n,\mathrm{good}}^{[k]}|\le4n\epsilon,
\quad
|T_n^{[k]}-T_{n,\mathrm{good}}^{[k]}|\le16n\epsilon,
\]

\[
\boxed{|F_n^{[k]}-F_{n,\mathrm{good}}^{[k]}|\le24n\epsilon.}\tag{N18}
\]

The input class is unchanged, so (N12) becomes

\[
\boxed{
F_{n,\mathrm{good}}^{[k]}-24n\epsilon-2g_l-2c_{d_n}
\le\mathcal G_n
\le F_{n,\mathrm{good}}^{[k]}+24n\epsilon+g_j+c_{d_n^2}.
}\tag{N19}
\]

This combines two rigorous reductions without deleting reference systems or multiplicities. B supplies an explicit uniform `epsilon<=(n+1)^(-r)`; for example `r=4` gives an effective normalized error tail.

The normalized good-spin channel is a mathematical comparison channel. Equation (N19) is an entropy/objective comparison; it does not grant deterministic postselection in the original operational model. The inherited actual-channel image-projector amplification must not automatically be applied to this comparison channel without separately checking its image-projector hypotheses. A converse directly proved for the good-spin constrained objective transfers by (N19) without that operational issue.

## 7. Parameter continuity of the constrained problem

For each fixed `n,k`, the admissible KL class is independent of noise. Therefore every all-input parameter-slope argument from `parameter/PROOFS.md` applies unchanged:

\[
\begin{aligned}
0&\le b_n^{[k]}(p_1)-b_n^{[k]}(p_2)\le2n\Delta h_4,\\
0&\le T_n^{[k]}(p_1)-T_n^{[k]}(p_2)\le4n\Delta h_4,\\
|F_n^{[k]}(p_1)-F_n^{[k]}(p_2)|&\le4n\Delta h_4.
\end{aligned}\tag{N20}
\]

The exact `k_n` may change with blocklength, but it is fixed independently of `p` at each blocklength. If `g_l(n,k_n)=o(n)`, the proven unrestricted rate identity implies

\[
\sup_{p\in[0,1/4]}\left|b_n^{[k_n]}(p)/n-R(p)\right|\to0.
\tag{N21}
\]

This last convergence is still qualitative in its unrestricted-capacity part. Its newly introduced normal-form error is explicit and effective by (N14)–(N16). Numerical tests at `p=1/5` are unnecessary for any of these statements.

## 8. Exact high-distance Gram support and local reference privacy

The low-weight correction event being rare is not the whole content of the KL normal form. It also constrains pairs of typical errors.

Let `W:C^D -> A` be a code isometry for a `k`-correcting code on `L` physical sites, and put `J=VW`. For arbitrary physical Pauli labels `mu,nu`, set

\[
M_{\nu\mu}=J^\dagger U_\nu^\dagger U_\mu J.
\]

Every Pauli word of weight at most `2k` can be split, up to a phase, as `E^dagger F` with both errors of weight at most `k`. Thus (N7) implies

\[
\boxed{
|U_\nu^\dagger U_\mu|\le2k
\quad\Longrightarrow\quad
M_{\nu\mu}=\frac{\operatorname{Tr}M_{\nu\mu}}D I_D.
}\tag{N22}
\]

There is no requirement that either error individually have small weight.

For the maximally entangled code purification, write the full true-environment state and its environment marginal as `Omega_RE(p)` and `Omega_E(p)`. The exact centered correlation operator is

\[
\begin{aligned}
\Delta_{RE}(p)
&:=\Omega_{RE}(p)-\pi_R\otimes\Omega_E(p)\\
&=\frac1D\sum_{\mu,\nu}\sqrt{w_\mu(p)w_\nu(p)}
\left[M_{\nu\mu}^T-\frac{\operatorname{Tr}M_{\nu\mu}}D I_R\right]
\otimes|\mu\rangle\langle\nu|.
\end{aligned}\tag{N23}
\]

Consequently every operator-valued block with error-label Hamming distance at most `2k` is exactly zero. The state has no reference-dependent blocks in that band, at every physical `p`. The surviving high-distance blocks still come from the same code `J` and a positive full Gram matrix; they must not be optimized independently.

There is an equivalent local-privacy statement. Let `S` be any subset of at most `2k` physical sites and let `P_a` range over its Hermitian Pauli basis. Direct Pauli expansion of the reduced pure code state gives

\[
\rho_{RA_S}
=\frac1{D2^{|S|}}\sum_a
(J^\dagger(P_a\otimes I)J)^T\otimes P_a.
\]

By (N22) every compressed coefficient is scalar. Its scalar is fixed by the physical marginal coefficient, so

\[
\boxed{\rho_{RA_S}=\pi_R\otimes\rho_{A_S}.}\tag{N24}
\]

In fact the region channel itself is a replacement map. Let `T_S=Tr_(S^c) circ Ad_J`. Its adjoint sends every Pauli basis element to a scalar multiple of identity by (N22), so

\[
T_S(X)=\operatorname{Tr}(X)\,\sigma_S
\quad\text{for one fixed state }\sigma_S.
\tag{N24a}
\]

Consequently `(id_R tensor T_S)(xi_RC)=xi_R tensor sigma_S` for every logical input state with every reference, including nonflat logical spectra and arbitrary reference marginals. Thus the exact local privacy is preserved for inputs supported in this code after the legitimate one-shot generation preparation; it is not tied to a flat reference convention.

Applying any local physical Stinespring channel on `S` preserves this product relation. Therefore, for the ACTUAL depolarizing noise at every `p`,

\[
\boxed{
I(R:B_S)=I(R:E_S)=I(R:B_SE_S)=0
\quad (|S|\le2k).
}\tag{N25}
\]

Here `B_SE_S` means both receiver and true-environment output factors at the same selected physical sites; no access to them is granted operationally. The rest of the sites are traced out. Alternatively, (N25) for `E_S` follows directly from (N23): tracing `E_(S^c)` forces equal error labels outside `S`, so every surviving centered block has difference weight at most `|S|` and vanishes.

This identifies a precise remaining problem. After the explicit `O(k log n)` score loss, reference leakage can be confined entirely to global correlations invisible to all regions of size at most `2k`. Exact local privacy does not imply small global leakage; quantum secret-sharing structures are an immediate conceptual countercheck. Conversely it does not imply enough global leakage for the desired lower bound either. A useful converse must control the full high-distance weighted Gram spectrum, or compensate its possible advantage by optimized local scores. This is a structural reduction, not a low-order estimator or a proof of the final bound.

## Audit result

**PASS:** scalar-compression rank; greedy entropy budget; exact flat score mixture; all-p quantifier order; product-code closure for the same `k`; asymmetric deficit remainder; parameter-independent correction classes; effective sublinear normal-form tails; conditional interface to actual legal comparison; exact centered-Gram distance support; and local reference privacy.

**OPEN:** weighted typical-error/common-code Gram entropy or decoder-aware product comparison for the constrained class. The new normal form narrows this class rigorously but does not estimate its remaining optimized deficit.

**Independent cross-review.** Round10 Agent E checked (N11)–(N12), the explicit geometric tail (N16), and (N22)–(N25) independently and returned PASS. The replacement-map reformulation (N24a) follows directly from the same scalar adjoint identity. This is internal cross-review, not external peer review or proof-assistant verification.
