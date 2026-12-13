# Function / representation / CV subproblem: rigorous results and remaining obstruction

Date: 2026-10-16. This note reports exact statements proved below. It does **not** prove a new depolarizing-capacity upper bound or close the capacity gap.

We use the Pauli error convention
\[
\mathcal D_q(X)=(1-q)X+\frac q3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad \eta=1-\frac{4q}{3},\quad 0\le q\le\frac14.
\]
The one-copy error distribution is \(w_q=(1-q,q/3,q/3,q/3)\), and
\(H_4(q)=h_2(q)+q\log_2 3\). Throughout, \(I_c=S(B)-S(E)\).
The main project writes \(I_c(\omega,\mathcal D_q^{\otimes n})=n(1-4q)-\mathcal L_n(\omega)\).

## 1. An exact all-input CV dictionary exists, with zero limiting error

Let \(d=2^n\), \(\tau_n(A)=\operatorname{Tr}(A)/d\), and expand any operator in Pauli strings:
\[
A=\sum_{\alpha\in\{0,x,y,z\}^n}a_\alpha\sigma_\alpha,
\qquad a_\alpha=\tau_n(\sigma_\alpha A).
\]
For independent uniform unit vectors \(r_i\in S^2\), put
\[
\xi_0(r)=1,\qquad \xi_a(r)=\sqrt3\,r_a,
\qquad W_n(A)(r_1,\ldots,r_n)=\sum_\alpha a_\alpha\prod_i\xi_{\alpha_i}(r_i).
\]
Then, exactly,
\[
\int\overline{W_n(A)}W_n(B)=\tau_n(A^\dagger B),
\qquad
W_n\mathcal D_q^{\otimes n}
=\exp\!\left[-\frac{\ln\eta}{2}\sum_i\Delta_{S^2,i}\right]W_n.
\]
Here \(\Delta_{S^2}\xi_a=-2\xi_a\); because \(-\ln\eta\ge0\), the exponent is the usual positive-time heat semigroup. The map also intertwines local \(SU(2)^n\) conjugation with rotations of the spheres, and copy permutations with permutations of the sphere factors. The degree-\(k\) eigenvalue is \(\eta^k\), with multiplicity \(\binom nk3^k\). Integrating over the last sphere implements normalized partial trace. The dictionary keeps **all** \(4^n\) operator coefficients and all coherence/multiplicity information. There is no low-excitation hypothesis or Gaussian limit.

The price is a noncommutative product. On one sphere define
\[
\xi_a\star\xi_b=\delta_{ab}+i\sum_c\epsilon_{abc}\xi_c,
\quad 1\star f=f\star1=f,
\]
and tensor the product over sites. Then \(W_n(AB)=W_n(A)\star W_n(B)\). Associativity and positivity are inherited from matrices, not from pointwise functions.

For \(h=W_n(d\rho)\), the entropy is
\[
S(\rho)=n-\frac1{\ln2}\int h\star\log_\star h,
\qquad
\log_\star h=W_n\bigl(\ln(d\rho)\bigr),
\]
with the zero-eigenvalue convention in the spectral calculus. This is a re-expression of the quantum entropy, rather than ordinary differential entropy. A pure qubit already has \(h(r)=1+\sqrt3\,r_z\), whose minimum is \(1-\sqrt3<0\); the ordinary expression \(h\ln h\) is not even defined everywhere.

**Consequence.** The obstacle to exact CV-ization is not the existence of an embedding or a heat generator. Both are explicit. The open part is a tensor-stable **noncommutative conditional entropy / order-cone inequality** in that embedding.

## 2. Making the symbol pointwise positive loses complete order

The product Husimi symbol
\[
Q_n(A)(r)=\sum_\alpha a_\alpha\prod_{i:\alpha_i\ne0}r_{i,\alpha_i}
\]
is positive on density operators after density scaling. It also intertwines the same heat semigroup. Its Gram eigenvalues, however, are \(3^{-|\alpha|}\), so inverse-Gram conditioning grows as \(3^n\).

More sharply, pointwise positivity is insufficient for operator positivity as soon as two qubits are present. Let \(F\) be the swap on two qubits and \(\sigma=F/2\). Then \(\operatorname{Tr}\sigma=1\), while its eigenvalues are \((-1/2,1/2,1/2,1/2)\). Nevertheless its normalized Husimi density is
\[
Q_2(4\sigma)(r,s)=1+r\cdot s\ge0.
\]
This is the familiar distinction between positivity on product vectors and positivity on all vectors, exhibited directly in a continuous function model.

A physical measurement followed by preparation cannot repair this loss. Such a composite channel is entanglement-breaking. For every such \(\mathcal E\) on dimension \(d\),
\[
\tfrac12\|\operatorname{id}_d-\mathcal E\|_\diamond\ge1-1/d,
\]
because its output on half of \(\Phi_d\) is separable and has Bell overlap at most \(1/d\). Thus a faithful quantum reduction cannot replace all operator order by commutative probability order and retain a physical inverse.

These statements do not exclude useful positive symbols with an additional, explicitly retained quantum feasible cone.

## 3. A rigorous extensive-order obstruction at the actual research point q=0.2

**Proposition (no uniform low-order coherent-information surrogate).** Fix any \(\delta>0\) with
\[
h_2(\delta)+\delta\log_2 3<1.
\]
For all sufficiently large \(n\), there is a pure stabilizer state \(\psi_n\) whose nonidentity Pauli coefficients vanish at every weight \(\le\lfloor\delta n\rfloor\). Therefore \(\psi_n\) and \(\pi_n=I/2^n\) have identical Pauli / product-sphere harmonic data through that order. Nevertheless
\[
I_c(\psi_n,\mathcal D_q^{\otimes n})=0,
\qquad
I_c(\pi_n,\mathcal D_q^{\otimes n})=n[1-H_4(q)].
\]
Whenever \(H_4(q)\ne1\), a scalar surrogate determined solely by these retained input data has worst-case error at least \(\frac n2|1-H_4(q)|\) on this pair.

**Proof of existence.** A uniformly random stabilizer Lagrangian contains a fixed nonzero projective Pauli vector with probability
\[
\frac{2^n-1}{4^n-1}=\frac1{2^n+1}.
\]
Thus the expected number of nonidentity stabilizers of weight at most \(k\) is
\[
\frac{\sum_{w=1}^k\binom nw3^w}{2^n+1}.
\]
For \(k=\lfloor\delta n\rfloor\), its exponential rate is at most \(h_2(\delta)+\delta\log_2 3-1<0\). The expectation is eventually less than one, so a stabilizer with none exists. Its pure state has the stated vanishing coefficients. Pure channel inputs have pure joint \(BE\) output and hence zero coherent information. For \(\pi_n\), Bob's output has entropy \(n\), and the complementary output is diagonal in the Pauli Kraus index with entropy \(nH_4(q)\). This proves the assertion.

Take the concrete value \(\delta=0.1\). Then
\[
h_2(0.1)+0.1\log_2 3=0.6274918436613969<1.
\]
At the main test point,
\[
H_4(0.2)=1.0389205950315936.
\]
The coherent-information values differ by \(0.0389205950315936n\), so no common low-order surrogate can have uniform error below \(0.0194602975157968n\). In the project's loss formulation,
\[
\mathcal L_n(\psi_n)=0.2n,\qquad
\mathcal L_n(\pi_n)=0.2389205950315936n.
\]

Even noise smoothing does not turn this into a uniform entropy closure. Writing \(\sigma_n=\mathcal D_q^{\otimes n}(\psi_n)\), stabilizer orthogonality gives
\[
\|\sigma_n-I/d\|_2^2
=\frac1d\sum_{P\in\mathcal S_n\setminus\{I\}}\eta^{2\operatorname{wt}P}
\le\eta^{2\lfloor\delta n\rfloor}.
\]
This is exponential smallness in the **ordinary, unnormalized Schatten 2 norm**. For the density-scaled symbol, however,
\[
\|W_n(d\sigma_n)-1\|_{L^2}^2
=d\|\sigma_n-I/d\|_2^2,
\]
so no dimension-free entropy conclusion follows. At \(q=0.2,\delta=0.1\), even the displayed upper bound for this scaled quantity grows exponentially.

**Scope.** The proposition rules out a *uniform evaluation* of coherent information or \(\mathcal L_n\) from only these low-order input data. It does **not** rule out an inequality certified by low-order operators together with a full positivity cone, a valid optimization over the discarded variables, or additional global information. It also does not criticize the Sept. 30 low-excitation Gaussian method as an achievable-code construction.

## 4. Exact deletion spectrum in the actual noise-weighted function space

For \(0<q<1\), the Bell-test reduction from the main discussion is
\[
(T_qf)(w)=(1-q)f(w)+qf(w+1),
\qquad \mu_{n,q}=\operatorname{Bin}(n,q).
\]
Here \(w\) is Bell-error count. It is a different variable from the Pauli-support weight used above.

Let \(X_i\) be independent Bernoulli-\(q\) bits and \(\chi_i=(X_i-q)/\sqrt{q(1-q)}\). The normalized symmetric Bernoulli chaos is
\[
\phi_{n,k}(W)=\binom nk^{-1/2}\sum_{|S|=k}\prod_{i\in S}\chi_i,
\qquad W=\sum_iX_i.
\]
These are orthonormal Krawtchouk functions for \(\mu_{n,q}\). Conditioning away the last bit deletes exactly the terms containing it, so
\[
\boxed{T_q\phi_{n,k}=\sqrt{\frac{n-k}{n}}\,\phi_{n-1,k}.}
\]
The last expression is zero for \(k=n\). The adjoint is
\[
(T_q^*g)(w)=\frac{n-w}{n}g(w)+\frac wn g(w-1),
\]
with missing endpoint terms omitted. Hence \(T_q^*T_q\) has eigenvalues \(1-k/n\). Equivalently,
\[
\boxed{
\|f\|_{L^2(\mu_{n,q})}^2-\|T_qf\|_{L^2(\mu_{n-1,q})}^2
=q(1-q)\,\mathbb E_{\mu_{n-1,q}}|f(w+1)-f(w)|^2
=\frac1n\sum_{k=0}^n k|\widehat f_k|^2.}
\]
This gives a precise answer to the linear part of the proposed copy-by-copy reduction: removal of one resource deletes a fraction \(k/n\) of the squared norm of degree \(k\). The corresponding birth-death kernel has up probability \(q(n-w)/n\) and down probability \((1-q)w/n\).

The singular values are independent of \(q\) after the correct measure is used. Consequently, a spectral-gap calculation alone cannot contain the full noise-dependent capacity information. That information must also enter through the operational cone, its embedding/Gram, and the constraints linking the effect to \(K\).

In particular, \(T_q\) is not a physical operation that converts every one-way test on \(n\) copies into a same-\(K\) one-way test on \(n-1\) copies: the contraction consumes the entangled state \(\rho_q\) as a resource. The exact functional lowering relation therefore does not close the one-way feasible cone.

## 5. Secondary question: why a one-copy flag-entropy theorem does not automatically tensorize

The KFG-type pure-flag family used in the root search has amplitude matrix \(M\),
\[
M_{xy}=\chi(x,y)M_{yx},\qquad
\operatorname{diag}(MM^\dagger)=w_q^{\otimes k},
\]
where \(\chi(x,y)=(-1)^{[x,y]}\) is the Pauli symplectic commutation sign. Let
\[
\widetilde S|x,y\rangle=\chi(x,y)|y,x\rangle.
\]
For a single copy, \(\widetilde S\) has plus dimension \(10\) and minus dimension \(6\). For \(k\) copies, the constraint is **global parity plus**,
\[
\widetilde S^{\otimes k}|\Psi_M\rangle=|\Psi_M\rangle,
\]
not plus in each individual copy. Its dimension is
\[
\sum_{j\ \mathrm{even}}\binom kj10^{k-j}6^j
=\frac{16^k+4^k}{2}.
\]
Already at \(k=2\), the admissible dimension is \(10^2+6^2=136\), not \(100\). Minus\(\otimes\)minus sectors are retained in the root's full search. A supporting-line entropy inequality proved only in the one-copy plus sector therefore cannot simply be added over copies.

There is a quantitative local restriction. The local reduced state \(\tau_i\) commutes with \(\widetilde S_i\): this follows by replacing the action of \(\widetilde S_i\) on the globally plus vector by the action of the swaps on all other copies, which disappears under partial trace. Put \(P_-=(I-\widetilde S)/2\) and \(D_0=|0\rangle\langle0|_C\otimes I_F\). Directly,
\[
P_-D_0P_-\le\tfrac12P_-.
\]
Since the prescribed row distribution has \(\Pr(C_i\ne0)=q\),
\[
\boxed{p_i^-:=\operatorname{Tr}(P_-\tau_i)\le2q,
\qquad \operatorname{Tr}(\widetilde S_i\tau_i)\ge1-4q.}
\]
Thus the same no-cloning coefficient appears as a lower bound on the local signed-swap expectation. This may be useful when designing a valid local semigroup witness that controls **both** parity sectors. It does not establish flag-entropy additivity: an extensive minus-sector weight remains allowed.

A second mismatch is dimensional. The single-copy matrix \(M\) is \(4\times4\), with a \(4\times4\) pure-state entanglement cut; the new exact entanglement-cost theorem for two-qubit Bell-diagonal states is not a direct instance of this problem. For example, the root's optimized star ansatz at \(q\approx0.1372283904\) has Schmidt rank four. A product-qubit invariant reference state does not automatically match its Schmidt spectrum. Symmetrizing over the three nonidentity Pauli labels is also not an optimization proof, because entropy is concave.

Primary source investigated: Kun Fang, *Entanglement cost of quantum depolarization*, arXiv:2610.00187v1, https://arxiv.org/html/2610.00187v1 . Its general matrix entropy lower bound and tuned log-Sobolev supporting-line strategy are relevant. The exact tensorization it invokes is Dong et al., arXiv:2606.17729, Theorem 3.14. These results have not been shown here to imply a capacity converse or the desired flag additivity.

## 6. Exact conditional entropy production and one explicit all-block certificate

The root proposed the following entropy bridge, independently checked here. Write \(t=-\ln\eta\), \(q(t)=\frac34(1-e^{-t})\), and
\[
\sigma_{RB^n}(t)=(\operatorname{id}_R\otimes\mathcal D_{q(t)}^{\otimes n})(\psi_\omega).
\]
Let \(R_i\) replace \(B_i\) by \(I/2\), keeping its complement. With relative entropies measured in nats, define the symmetric relative entropy
\[
J(\sigma,\tau)=D(\sigma\|\tau)+D(\tau\|\sigma).
\]
The exact entropy-production identity is
\[
\frac{d}{dt}S(\sigma(t))=\frac1{\ln2}\sum_i J(\sigma(t),R_i\sigma(t)).
\]
Indeed, \(\dot\sigma=\sum_i(R_i\sigma-\sigma)\), and
\(\operatorname{Tr}(\sigma-R_i\sigma)\ln(R_i\sigma)=0\), because \(\ln(R_i\sigma)\) belongs to the fixed-point algebra of \(R_i\).
For \(q>0\), all operators are full rank on \(\operatorname{supp}(\omega_R)\otimes B^n\); the endpoint \(q=0\) is obtained as an improper limit.

Set
\[
J_i^{\mathrm{cond}}(t)=J(\sigma_{RB^n},R_i\sigma_{RB^n})
-J(\sigma_{B^n},R_i\sigma_{B^n})\ge0.
\]
The inequality is relative-entropy data processing under \(\operatorname{Tr}_R\), separately in both directions. Therefore
\[
-\frac d{dt}I_c(\omega,\mathcal D_{q(t)}^{\otimes n})
=\frac1{\ln2}\sum_iJ_i^{\mathrm{cond}}(t).
\]
This is an all-input, all-copy **complete conditional entropy-production** formulation of the exact sphere/star-algebra CV dictionary.

There is also an elementary all-block upper certificate. For each fixed \(t,i\), the pair
\((\sigma_{RB^n},R_i\sigma_{RB^n})\) is obtained by one common CPTP map from
\((\rho_{q(t)},I/4)\): prepare the other inputs/noise and use the usual Pauli-teleportation simulation of the channel at site \(i\). Hence data processing gives
\[
0\le J_i^{\mathrm{cond}}(t)
\le J(\rho_{q(t)},I/4)
=\frac{3\eta}{4}\ln\frac{1+3\eta}{1-\eta}.
\]
At \(t_*=\ln(3/2)\), the depolarizing channel is antidegradable, so every block input has \(I_c(t_*)\le0\). Integrating yields the rigorous bound
\[
\boxed{C_n(q)\le n[H_4(1/4)-H_4(q)],\quad
Q(\mathcal D_q)\le H_4(1/4)-H_4(q).}
\]
Trivial upper bounds may be intersected with it. At \(q=0.2\), the displayed bound is
\(0.1685981546078284\), strictly below \(1-4q=0.2\), but weaker than the root's audited flagged-extension bound. Equivalently it supplies the explicit, boundary-free loss certificate
\[
\mathcal L_n(\omega)\ge n\{1-4q-H_4(1/4)+H_4(q)\}.
\]
At \(q=0.2\), its coefficient is \(0.0314018453921716\). This note makes no novelty claim for this elementary capacity bound; its purpose is to show precisely what the exact CV entropy-production route already proves, and where it loses tightness.

The pointwise production bound is itself sharp: the maximally mixed input with a maximally entangled reference saturates it at every site. The remaining loss is the negative antidegradable endpoint. In exact terms, put
\[
E_n(\omega)=-I_c(\omega,\mathcal D_{1/4}^{\otimes n})\ge0,
\qquad
A_n(q,\omega)=\frac1{\ln2}\int_{t_q}^{t_*}\sum_iJ_i^{\mathrm{cond}}(t)\,dt.
\]
Then \(I_c(q)=A_n-E_n\). The maximally mixed input has maximal \(A_n\) but \(E_n=n[H_4(1/4)-1]\). Thus pursuing only a smaller universal entropy-production constant cannot close the gap; a successful improvement must prove a joint tradeoff between endpoint penalty and accumulated production.

A concrete next inequality can be stated with relative-entropy deficits. The environment's diagonal in the Pauli Kraus basis is always \(w_q^{\otimes n}\), so
\[
I_c(q)=n[1-H_4(q)]+\delta_q(\omega),
\qquad
\delta_q=D(E_q\|w_q^{\otimes n})-D(B_q\|I/d),
\]
where these relative entropies are in bits. Degradation implies \(\delta_q\le\delta_{1/4}\): the noisier Bob output is degraded from the less noisy one, and its complementary output contains a degradable copy of the earlier environment. A **strict**, all-block comparison
\[
\delta_q(\omega)\le s(q)\,\delta_{1/4}(\omega),\qquad 0\le s(q)<1,
\]
would imply
\[
Q(\mathcal D_q)\le1-H_4(q)+s(q)[H_4(1/4)-1].
\]
The displayed strict comparison is a research target, not a proved assertion. At \(s=1\) it reproduces the elementary bound above. Its all-copy quantifier is essential: one-copy testing cannot establish it, and choosing \(s\) below the pure-input endpoint ratio is immediately impossible.

## 7. What this contributes to the main proposition

1. The full-input function/heat dictionary can be made exact now; that is not the missing theorem.
2. Any successful CV reduction must retain a noncommutative order cone and extensive correlation information, or replace the discarded information by a rigorously valid variational bound.
3. The resource-deletion spectrum is exactly computable in the correctly tilted binomial metric. The remaining question is operational-cone stability with an explicit memory/potential, rather than the linear intertwiner.
4. A single-copy flag witness must account for global parity plus and the allowed local-minus sectors before tensorization is claimed.

The remaining capacity target is unchanged: exhibit an explicit \(g(q)\) and a uniform, sublinear boundary term in
\[
\mathcal L_n(\omega)\ge ng(q)-o(n)
\]
for all \(n\) and all inputs, and match it with an achievable sequence. None of the exact identities above alone supplies such a \(g\).

## 8. Verification

`function_cv_verify.py` verifies the sphere Gram and heat intertwining, signed-swap sectors and local-minus inequality, and the Krawtchouk lowering/Dirichlet identities. It also performs 2,184 rational exact checks of the unnormalized deletion identity; no floating point tolerance is involved in those checks. `function_cv_verification.txt` records the output. The analytic proofs above, rather than finite numerical checks, establish the all-\(n\) statements.
