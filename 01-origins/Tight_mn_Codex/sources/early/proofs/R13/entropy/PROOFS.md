# B: lossless spectral pruning and the true mixed-state entropy geometry

**Status.** This branch proves a constructive, score-preserving restriction of the mixed-state optimization to states with an explicit positive spectral floor on their own support. It also supplies the actual complement factorization and the full-reference mixed-state Pauli dictionary needed to differentiate the score. The floor is exponentially small in physical block length. Flat hard codes already satisfy a much stronger floor. No effective sublinear bound on the optimized joint advantage is established, and the final tight rate remains open.

All logarithms in information quantities are base two. The notation \(\ln\) denotes the natural logarithm. The arguments below apply to any physical isometry \(W:A\to (\mathbb C^2)^{\otimes L}\), hence in particular to the complete local singlet isometry \(V_n\) with \(L=n\), and to \(V_n\otimes V_n\) with \(L=2n\). The joint input remains \(A_n\otimes A_n\); we never enlarge it to the full singlet space on \(2n\) sites.

## 1. Literature first and exact scope

The primary-source search covered quantum less-noisy orders, entropy contraction, nonconvex wiretap optimization, and quantum mirror/Arimoto--Blahut methods. Its usable conclusion is a separation of hypotheses, not an imported additivity theorem.

* Hirche--Rouze--Franca, *On contraction coefficients, partial orders and approximation of capacities for quantum channels*, arXiv:2011.05949v4, Sections 2--4 and 6.2: ordinary, complete and fully quantum information orders are distinct; a reference-sensitive order cannot be inferred from a scalar contraction coefficient. URL: https://arxiv.org/html/2011.05949v4 .
* Gao--Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1, Section 3.4, Corollary 3.10: complete reset-relative entropy is controlled by the complete conditional-expectation index. Its reference is a conditional expectation of the same state. It does not give the signed Bob/environment comparison required here. URL: https://arxiv.org/html/2608.19685v1 .
* Salek--Hayashi, *Relative-Entropy Geometry and Convergence in Nonconvex Wiretap Optimization*, arXiv:2610.18785v1, Theorem 2.3, Example 2.5 and Sections 3--4: relative-entropy descent can be monotone and converge to support-face stationarity; global convergence requires additional structure. URL: https://arxiv.org/html/2610.18785v1 .
* Liu--Hayashi, *Conditions for Global Optimality in Quantum Arimoto--Blahut Algorithms*, arXiv:2609.09731v1, Theorems 12, 15--16: the stated global-optimality/error certificates assume a convex differentiable objective. Applying them to the negative of our generally nonconcave score would require an additional theorem. URL: https://arxiv.org/html/2609.09731v1 .

The matrix identities and pruning theorem below are derived in full. We make no priority claim for basic channel/Choi or entropy-mixture identities. The contribution to this project is their combined, lossless optimizer normal form for the actual channel, together with its precise limitations.

## 2. Physical channel, positive output floor, and actual complement

Write \(d_B=2^L\), \(d_A=\dim A\). Let \(P\) range over all Hermitian phase-free Pauli words and put

\[
w_P=(1-p)^{L-|P|}(p/3)^{|P|},\qquad
F_P=\sqrt{w_P}\,PW,
\qquad 0<p\le1/4.
\tag{B1}
\]

Thus \(K(X)=\sum_P F_PXF_P^\dagger\). Fix the genuine Pauli Stinespring isometry

\[
U_K|a\rangle=\sum_{P,b}F_P(b,a)|b\rangle_B|P\rangle_E,
\qquad
K^c(X)_{PQ}=\operatorname{Tr}(F_PXF_Q^\dagger).
\tag{B2}
\]

No error label is supplied to Bob. An environment processing below is used only for data processing inequalities.

Set

\[
q=4p/3,\qquad \eta=1-q,\qquad
\beta=\beta_{L,p}=(2p/3)^L=q^L/d_B.
\tag{B3}
\]

Since \(\mathcal N_p=\eta\operatorname{id}+q\mathcal R\), where \(\mathcal R(X)=\operatorname{Tr}(X)I_2/2\), the all-reset term in the tensor expansion gives the CP inequality

\[
K\succeq_{\rm CP}q^L\bigl[X\mapsto\operatorname{Tr}(X)I_B/d_B\bigr].
\tag{B4}
\]

Consequently every state \(\tau\) obeys

\[
\boxed{K(\tau)\succeq\beta I_B.}
\tag{B5}
\]

This is uniform over all legal input orientations, all ranks and all references. On a compact \(I=[p_-,p_+]\subset(0,1/4)\), use the smaller common constant \(\beta_I=(2p_-/3)^L\).

Define a rectangular matrix \(M:A\otimes B\to E\) by

\[
M_{P,(a,b)}=F_P(b,a).
\tag{B6}
\]

Direct entrywise multiplication yields

\[
\boxed{K^c(\tau)=M(\tau\otimes I_B)M^\dagger.}
\tag{B7}
\]

Indeed its \((P,Q)\) entry is
\(\sum_{a,c,b}F_P(b,a)\tau_{ac}\overline{F_Q(b,c)}
=\operatorname{Tr}(F_P\tau F_Q^\dagger)\).
There is **no transpose on \(\tau\)** in convention (B6). With a different vectorization one may move transposes to \(M\), but they must move consistently. Let \(J_K\) denote the unnormalized Choi matrix in the basis \(|a\rangle_A|b\rangle_B\). Then

\[
M^\dagger M=J_K^T\succeq\beta I_{A\otimes B}.
\tag{B8}
\]

Trace preservation also gives the exact Choi marginal

\[
\operatorname{Tr}_B(M^\dagger M)=I_A.
\tag{B8a}
\]

This identity is useful when rotating the support: it avoids spurious input/output dimension factors in the trace-norm derivatives of the nonzero environment Gram matrix. For example, if \(\tau_\theta=U_\theta W_0sW_0^\dagger U_\theta^\dagger\), \(U_\theta=e^{i\theta Z}\), set \(A_\theta=(U_\theta W_0\sqrt s)\otimes I_B\) and \(Y_\theta=(M^\dagger M)^{1/2}A_\theta\). Then

\[
\|Y_\theta\|_2^2=1,\quad
\|Y_\theta'\|_2^2=\operatorname{Tr}(\tau_\theta Z^2)\le\|Z\|_\infty^2,
\quad
\|Y_\theta''\|_2^2=\operatorname{Tr}(\tau_\theta Z^4)\le\|Z\|_\infty^4.
\tag{B8b}
\]

Consequently, for \(F_\theta=Y_\theta^\dagger Y_\theta\),
\(\|F_\theta'\|_1\le2\|Z\|_\infty\) and
\(\|F_\theta''\|_1\le4\|Z\|_\infty^2\).
The root's orientation-improvement theorem uses this bound; its score curvature remains exponential through the spectral floor \(\beta^3\).

One may derive (B8) either from (B4), or directly from the Pauli frame. Since \(w_P\ge(p/3)^L\),

\[
\begin{aligned}
\sum_Pw_P\left|\sum_{a,b}F_P(b,a)z_{ab}/\sqrt{w_P}\right|^2
&\ge(p/3)^L
\sum_P\left|\sum_{a,b}(PW)_{ba}z_{ab}\right|^2\\
&=(p/3)^Ld_B\sum_{a,b}|z_{ab}|^2
=\beta\|z\|_2^2.
\end{aligned}
\tag{B9}
\]

The frame identity follows from
\(\sum_P\overline{P_{bj}}P_{d\ell}=d_B\delta_{bd}\delta_{j\ell}\)
and \(W^\dagger W=I_A\).

**Support and spectral lemma.** If \(S=\operatorname{supp}\tau\) has rank \(r\), then

\[
\operatorname{supp}K^c(\tau)=M(S\otimes B),\qquad
\operatorname{rank}K^c(\tau)=d_Br,
\tag{B10}
\]

\[
\boxed{\lambda_{\min}^{+}(K^c\tau)
\ge\beta\lambda_{\min}^{+}(\tau).}
\tag{B11}
\]

To prove this, \(M\) is injective by (B8). The nonzero eigenvalues of
\(M(\tau\otimes I)M^\dagger\) equal those of
\((\sqrt\tau\otimes I)M^\dagger M(\sqrt\tau\otimes I)\), restricted to \(S\otimes B\). The latter is bounded below by \(\beta(\tau\otimes I)\). This proves rank and the stated floor. In particular all true-environment logarithms on a fixed input face have a fixed, explicitly identified support.

## 3. Lossless spectral pruning of arbitrary mixed inputs

Define

\[
t(\tau)=2S(K\tau)-2S(K^c\tau)-S(\tau).
\tag{B12}
\]

For a pure input \(v=|v\rangle\langle v|\), the outputs \(K(v)\) and \(K^c(v)\) have equal entropy, hence \(t(v)=0\).

**Theorem B1 (constructive lossless pruning).** For every input state \(\tau\), there is an explicitly defined input \(\tau^\#\) in the same legal Hilbert space such that

\[
\boxed{t(\tau^\#)\ge\max\{t(\tau),0\},\qquad
\lambda_{\min}^+(\tau^\#)>\beta^2.}
\tag{B13}
\]

The construction makes at most \(d_A-1\) one-eigenvector removals after a possible replacement of a negative-score input by a pure state. It uses no maximization oracle, no smoothing and no mixture flag. Its dependence on \(p\) is explicit. The same theorem holds uniformly over \(p\in I\) with \(\beta_I\).

**Proof.** If \(t(\tau)<0\), choose a pure state. Otherwise let \(\lambda\in(0,1)\) be a positive eigenvalue with eigenvector \(v\), and put

\[
\sigma=\frac{\tau-\lambda v}{1-\lambda},\qquad
\tau=(1-\lambda)\sigma+\lambda v,
\qquad \sigma v=0.
\tag{B14}
\]

For \(X=A,B,E\), let \(\chi_X\) be the Holevo information of this two-element, **unflagged** mixture after the indicated channel. The entropy identity gives exactly

\[
t(\tau)=(1-\lambda)t(\sigma)+\lambda t(v)
 +2\chi_B-2\chi_E-\chi_A.
\tag{B15}
\]

Since the input summands have orthogonal supports, \(\chi_A=h_2(\lambda)\). Also \(\chi_E\ge0\). Write \(B_v=K(v)\), \(B_\sigma=K(\sigma)\), \(B_\tau=(1-\lambda)B_\sigma+\lambda B_v\). Expanding relative entropies yields

\[
\chi_B=\lambda D(B_v\Vert B_\sigma)
 -D(B_\tau\Vert B_\sigma)
\le\lambda D(B_v\Vert B_\sigma)
\le\lambda\log(1/\beta).
\tag{B16}
\]

The last step uses \(B_\sigma\succeq\beta I\),
\(\operatorname{Tr}B_v\log B_v\le0\), and
\(-\operatorname{Tr}B_v\log B_\sigma\le\log(1/\beta)\).
Substituting \(t(v)=0\) into (B15) therefore proves the quantitative improvement

\[
\boxed{(1-\lambda)[t(\sigma)-t(\tau)]
\ge h_2(\lambda)+\lambda t(\tau)
 -2\lambda\log(1/\beta).}
\tag{B17}
\]

For \(0<\lambda<1\),
\(h_2(\lambda)>\lambda\log(1/\lambda)\). Thus whenever

\[
\lambda\le 2^{t(\tau)}\beta^2,
\tag{B18}
\]

the right side of (B17) is strictly positive. In particular, \(t(\tau)\ge0\) and \(\lambda\le\beta^2\) suffice. Remove a smallest eigenvalue whenever it violates the final strict floor. Every removal decreases rank by one, preserves the legal Hilbert space and strictly increases score. After finitely many steps, every remaining positive eigenvalue exceeds \(\beta^2\). This proves (B13). QED.

It follows immediately from (B5), (B11) and (B13) that the pruned state has

\[
K(\tau^\#)\succeq\beta I_B,\qquad
\lambda_{\min}^+(K^c\tau^\#)>\beta^3.
\tag{B19}
\]

The construction changes the support; it does not make the state full rank on the entire input space. In particular it does not evade the support-expansion barrier established by branch A.

**Effective implementation caveat and buffered variant.** The exact spectral rule in Theorem B1 is a mathematical construction. Exact sign or eigenvalue-equality decisions for arbitrary computable-real matrices are not uniformly decidable. Thus the lossless theorem is not a claim of an exactly branching, uniformly terminating numerical algorithm on such input descriptions.

There is a uniformly computable version with arbitrarily small declared loss. Fix a computable \(0<\zeta\le1/2\) and computable \(p,W,\tau\). Compute \(t(\tau)\) within additive \(\zeta\), and select either \(\tau\) or a fixed pure state according to which has the higher approximate score. The selected \(\rho\) satisfies

\[
t(\rho)\ge\max\{t(\tau),0\}-\zeta,
\qquad t(\rho)\ge-\zeta.
\tag{B19a}
\]

Choose a rational \(c\) strictly between \(\beta^2/4\) and \(\beta^2/2\), certified to be separated from the spectrum of \(\rho\). Such a choice is effective: enumerate rational candidates and eigenvalue-approximation precisions until a positive separation from all finitely many eigenvalues is certified. Some rational candidate is separated, so the search terminates. The spectral projection \(Q=1_{(c,1]}(\rho)\) is then computable without deciding whether any eigenvalue below \(c\) is exactly zero. Define

\[
\rho^\flat=\frac{Q\rho Q}{\operatorname{Tr}(Q\rho)}.
\tag{B19b}
\]

It has positive eigenvalues strictly above \(\beta^2/4\). We claim that the simultaneous removal does not decrease score. Let \(\alpha\) be the original mass below \(c\). Since \(d_A\le2^L\) and \(\beta^2\le36^{-L}\),

\[
\alpha\le d_Ac<\frac12(1/18)^L\le1/36.
\tag{B19c}
\]

In a mathematical sequence removing those eigencomponents one at a time, each current normalized removed eigenvalue is bounded by

\[
\frac{\beta^2/2}{1-\alpha}
\le\frac{18}{35}\beta^2
<2^{-1/2}\beta^2\le2^{-\zeta}\beta^2.
\tag{B19d}
\]

The strict scalar comparison follows by squaring: \(2\cdot18^2<35^2\). Starting with \(t(\rho)\ge-\zeta\), (B17)--(B18) therefore show that every removal increases score; the score lower bound persists. The final state is precisely (B19b), independently of a basis choice in degenerate eigenspaces. The eigenvectors in this proof need not be computed. The largest original eigenvalue is at least \(1/d_A>c\), so normalization is nonzero. Consequently

\[
\boxed{t(\rho^\flat)\ge\max\{t(\tau),0\}-\zeta,
\quad \lambda_{\min}^+(\rho^\flat)>\beta^2/4,
\quad\lambda_{\min}^+(K^c\rho^\flat)>\beta^3/4.}
\tag{B19e}
\]

There is no claim of efficient runtime. The exact optimizer normal form below remains lossless and uses the mathematical theorem; a numerical implementation must retain its declared \(\zeta\) and the buffered floors.

### 3.1 Exact global optimizers satisfy a slightly stronger floor

An exact global maximizer exists by finite-dimensional compactness and entropy continuity. Its score is nonnegative because pure states have score zero. If \(\tau_*\) had a positive eigenvalue satisfying (B18), its removal would strictly improve score, a contradiction. Hence

\[
\boxed{\lambda_{\min}^+(\tau_*)>
2^{t(\tau_*)}\beta^2,\qquad
\lambda_{\min}^+(K^c\tau_*)>
2^{t(\tau_*)}\beta^3.}
\tag{B20}
\]

A weaker non-strict version follows independently from face stationarity. All logarithms are compressed to \(S=\operatorname{supp}\tau_*\) and \(M(S\otimes B)\). With

\[
G_{\tau_*}=\log\tau_*-2K^*(\log K\tau_*)
 +2(K^c)^*(\log K^c\tau_*),
\tag{B21}
\]

stationarity on trace-zero perturbations in \(S\) gives
\(\Pi_SG_{\tau_*}\Pi_S=t(\tau_*)\Pi_S\). For a positive eigenpair \((\lambda,v)\),

\[
\begin{aligned}
t(\tau_*)&=\log\lambda-2\operatorname{Tr}K(v)\log K\tau_*
 +2\operatorname{Tr}K^c(v)\log K^c\tau_*\\
&\le\log\lambda+2\log(1/\beta),
\end{aligned}
\tag{B22}
\]

because \(\log K^c\tau_*\preceq0\). The environment support of \(K^c(v)\) is contained in that of \(K^c\tau_*\), by (B10). Thus no undefined log-null term occurs. The scalar stationarity multiplier is exactly \(t(\tau_*)\), since \(\operatorname{Tr}\tau_*G_{\tau_*}=t(\tau_*)\).

### 3.2 A nonvacuous actual positive-score family, on a whole interval

Take the actual six-site singlet channel \(K_{6,p}\); its input dimension is \(\mathrm{Cat}_3=5\). Choose any three orthonormal singlet basis vectors \(v_1,v_2,v_3\), set

\[
\lambda=2^{-200},\qquad
\sigma=(v_1+v_2)/2,\qquad
\tau=(1-\lambda)\sigma+\lambda v_3,
\qquad I=[1/8192,1/4096].
\tag{B23}
\]

Here \(v_i\) denotes its rank-one projection. For every physical input, random-unitary entropy concavity gives \(S(B)\ge S(\tau)\). The diagonal of the true Pauli environment state is the error law \(w\), so environment dephasing gives \(S(E)\le H(w)=6h_4(p)\), where \(h_4(p)=h_2(p)+p\log3\). Thus

\[
t(\tau)\ge S(\tau)-12h_4(p).
\tag{B24}
\]

For \(p\le1/4096\), using \(e<3\),

\[
h_4(p)\le p\log(3e/p)
\le\frac1{4096}\log(9\cdot4096)
<\frac1{256}.
\tag{B25}
\]

The monotonicity of \(p\log(3e/p)\) on this interval follows by differentiation. Also \(S(\tau)=h_2(\lambda)+(1-\lambda)>1-\lambda\). Therefore \(t(\tau)>15/16\). At the lower endpoint,

\[
\beta_I=(1/12288)^6,\qquad
\beta_I^2>2^{-168}>\lambda,
\qquad 2\log(1/\beta_I)<168.
\tag{B26}
\]

Since \(h_2(\lambda)>200\lambda\), (B17) proves

\[
\boxed{t(\sigma)-t(\tau)>32\lambda,\quad p\in I.}
\tag{B27}
\]

The gain is deliberately tiny, but the example shows the pruning theorem is not restricted to inputs already paid by the pure-state zero baseline. It is not asserted to be close to capacity optimal and supplies no new optimized capacity interval.

## 4. Genuine environmental support expansion, with an explicit coefficient

Let \(\rho\) have support \(S\), and let \(\sigma\) be any other input. Put

\[
a=\operatorname{Tr}(\Pi_{S^\perp}\sigma),\qquad
e=\operatorname{Tr}\bigl(\Pi_{M(S\otimes B)^\perp}K^c\sigma\bigr).
\tag{B28}
\]

Then

\[
\boxed{e\ge q^L a.}
\tag{B29}
\]

To prove this, for every \(x\in A\otimes B\), (B8) gives

\[
\begin{aligned}
\|\Pi_{M(S\otimes B)^\perp}Mx\|_2^2
&=\inf_{y\in S\otimes B}\|M(x-y)\|_2^2\\
&\ge\beta\inf_{y\in S\otimes B}\|x-y\|_2^2
=\beta\|\Pi_{S^\perp\otimes B}x\|_2^2.
\end{aligned}
\tag{B30}
\]

Take the trace against \(\sigma\otimes I_B\), use (B7), and obtain \(e\ge\beta d_Ba=q^La\).

This identifies the true environment's rank change in the support-expansion entropy formula used by branch A. For \(\rho_s=(1-s)\rho+s\sigma\), finite-dimensional spectral perturbation gives

\[
S(\rho_s)=S(\rho)+a s\log(1/s)+O(s),
\quad
S(K^c\rho_s)=S(K^c\rho)+e s\log(1/s)+O(s).
\tag{B31}
\]

Bob has full support by (B5), so \(S(K\rho_s)=S(K\rho)+O(s)\). Therefore

\[
t(\rho_s)-t(\rho)=-(a+2e)s\log(1/s)+O(s),
\quad a+2e\ge(1+2q^L)a.
\tag{B32}
\]

For completeness, the logarithmic coefficient in (B31) is the sum of first-order eigenvalues emerging from the zero eigenspace. If \(P_0\) projects onto the kernel, those eigenvalues are \(s\mu_j+O(s^2)\), where \(\mu_j\) are the eigenvalues of \(P_0\sigma P_0\). Their entropy sum is \(s\operatorname{Tr}(P_0\sigma)\log(1/s)+O(s)\). The initially positive eigenvalues contribute \(O(s)\), since their logarithms are finite. The same argument applies to the actual environment support identified in (B10). This is a fixed-direction asymptotic, not a uniform step-size theorem.

Thus local support addition is initially unfavorable, while removing an extremely small eigencomponent can provably improve the same score. The two statements are compatible.

## 5. The full-reference mixed-state Pauli dictionary

This section extends the flat-code formulas without replacing the full purification by an ensemble label. Let

\[
|\psi_\tau\rangle_{RA}
=\sum_a |a\rangle_R\sqrt\tau|a\rangle_A,
\qquad \rho_R=\tau^T.
\tag{B33}
\]

For Pauli words \(P,Q\), write \(L_{QP}=W^\dagger Q^\dagger PW\). The actual reference-environment output is

\[
\boxed{\rho_{RE}
=\sum_{P,Q}\sqrt{w_Pw_Q}
 (\sqrt\tau L_{QP}\sqrt\tau)^T
 \otimes |P\rangle\langle Q|.}
\tag{B34}
\]

Its product of marginals is \(\tau^T\otimes K^c\tau\). Thus the centered \((P,Q)\) block is

\[
\sqrt{w_Pw_Q}\left[
 (\sqrt\tau L_{QP}\sqrt\tau)^T
 -\tau^T\operatorname{Tr}(\tau L_{QP})\right].
\tag{B35}
\]

For a Hermitian Pauli word \(U\), define the centered matrix and nonnegative weight

\[
H_U(\tau)=\sqrt\tau W^\dagger UW\sqrt\tau
-\tau\operatorname{Tr}(\tau W^\dagger UW),\qquad
C_U(\tau)=\|H_U(\tau)\|_2^2.
\tag{B36}
\]

Here all Hilbert--Schmidt norms are unnormalized. Put \(C_w(\tau)=\sum_{|U|=w}C_U(\tau)\), and
\(s_p=2p-4p^2/3\). If
\(Z_B=\rho_{RB}-\tau^T\otimes K\tau\) and
\(Z_E=\rho_{RE}-\tau^T\otimes K^c\tau\), then exactly

\[
\boxed{\|Z_B\|_2^2
=\frac1{d_B}\sum_{w=0}^L\eta^{2w}C_w(\tau),}
\tag{B37}
\]

\[
\boxed{\|Z_E\|_2^2
=\sum_{w=0}^L(1-s_p)^{L-w}(s_p/3)^wC_w(\tau).}
\tag{B38}
\]

**Derivation.** Expanding the physical operator in the Pauli basis, the reference coefficient before the channel is \(H_U(\tau)^T/d_B\); Bob multiplies it by \(\eta^{|U|}\). Pauli orthogonality proves (B37). For (B38), square and sum the centered environment blocks (B35). The difference word \(Q^\dagger P\) contributes \(H_U\) up to an irrelevant unit phase. Two independent one-site Pauli errors have identical difference with probability
\((1-p)^2+p^2/3=1-s_p\), and each specified nonidentity difference with probability
\(2p(1-p)/3+2p^2/9=s_p/3\). Products over sites give (B38).

The all-order normalization is

\[
\boxed{\sum_U C_U(\tau)
=d_B\left[1-2\operatorname{Tr}\tau^3
 +(\operatorname{Tr}\tau^2)^2\right].}
\tag{B39}
\]

Indeed the squared first term in (B36) sums to \(d_B\); the two cross terms sum to \(-2d_B\operatorname{Tr}\tau^3\); the last term sums to \(d_B(\operatorname{Tr}\tau^2)^2\), using Pauli twirling and Parseval. This also equals \(d_B\|\psi_\tau-\tau^T\otimes\tau\|_2^2\), where \(\psi_\tau=|\psi_\tau\rangle\langle\psi_\tau|\).

If \(\tau\) is supported on an exact-\(k\) code, \(W^\dagger UW\) is scalar after compression to its support whenever \(|U|\le2k\). Then \(H_U(\tau)=0\) for those words. If \(\tau=I_D/D\) on a code of dimension \(D\), \(C_U(\tau)=D^{-2}C_U(P)\), exactly recovering Round12. These are exact all-order **second-moment** formulas. They do not determine Umegaki mutual information and do not supply an entropy contraction exponent.

## 6. Actual entropy weights and the residual comparison

For a positive matrix \(X\) on a fixed support and a Hermitian perturbation \(H\), define the natural-log BKM form

\[
g_X(H)=\int_0^\infty\operatorname{Tr}
 [H(X+uI)^{-1}H(X+uI)^{-1}]\,du.
\tag{B40}
\]

For states \(\rho,\sigma\), with \(\sigma\) positive on their common containing support, let \(Z=\rho-\sigma\). Differentiating \(D_{\rm nat}(\sigma+sZ\Vert\sigma)\) twice gives

\[
\boxed{D(\rho\Vert\sigma)
=\frac1{\ln2}\int_0^1(1-s)g_{\sigma+sZ}(Z)\,ds.}
\tag{B41}
\]

At a singular endpoint use a limit from \(s<1\); the integral is finite precisely when the usual support condition holds. Applying (B41) with
\(\rho=\rho_{RE}\), \(\sigma=\tau^T\otimes K^c\tau\) retains every reference/environment block in (B34), as well as every noncommuting logarithmic weight. The product reference has support \(S^T\otimes M(S\otimes B)\), which contains the support of \(\rho_{RE}\).

For a pruned state, \(\lambda_{\min}^+(\sigma)>\beta^5\). The elementary integral bound
\(\sigma+sZ\succeq(1-s)\sigma\) and the order/homogeneity properties of \(g\) imply

\[
D(\rho_{RE}\Vert\tau^T\otimes K^c\tau)
\le\frac{g_\sigma(Z_E)}{\ln2}
\le\frac{\beta^{-5}}{\ln2}\|Z_E\|_2^2.
\tag{B42}
\]

This makes a finite entropy comparison explicit, but the coefficient is exponential and the inequality is an **upper** bound on leakage. It cannot be used as the desired leakage lower bound, nor as the effective compensation theorem. This is exactly where replacing logarithmic weights by an unweighted norm can lose the required scale.

For an input line \(\tau_s=\tau_0+sH\) inside a fixed support, (B10) identifies a fixed true-environment support and differentiation gives

\[
\boxed{\frac{d^2}{ds^2}t(\tau_s)
=\frac{g_{\tau_s}(H)-2g_{K\tau_s}(KH)
 +2g_{K^c\tau_s}(K^cH)}{\ln2}.}
\tag{B43}
\]

By data processing, each output BKM form is at most the input form. One may prove this directly by applying relative-entropy DPI to \(\tau_s+\varepsilon H\) and \(\tau_s\), dividing by \(\varepsilon^2\), and taking \(\varepsilon\to0\). Hence

\[
-g_{\tau_s}(H)\le\ln2\,t''(\tau_s)\le3g_{\tau_s}(H).
\tag{B44}
\]

Integrating yields the exact relative-entropy remainder used by branch A and its elementary bounds:

\[
\begin{aligned}
t(\sigma)-t(\tau)-\operatorname{Tr}G_\tau(\sigma-\tau)
&=D(\sigma\Vert\tau)-2D(K\sigma\Vert K\tau)
 +2D(K^c\sigma\Vert K^c\tau),\\
-D(\sigma\Vert\tau)&\le\text{remainder}\le3D(\sigma\Vert\tau).
\end{aligned}
\tag{B45}
\]

No sign is asserted for (B43). In particular the actual strictly positive curvature established independently by branch A on the whole interval \([11/100,3/25]\) excludes treating \(t\) as generally concave. Ordinary less-noisy or reset contraction results do not give the missing comparison of its three signed terms.

## 7. Consequence for the shared near-optimality mechanism, and remaining gap

For the actual local or joint channel, the score maximum can now be taken over the union of faces with \(\lambda_{\min}^+(\tau)>\beta^2\), without score loss. The face's true-environment support and every logarithm are explicit. Branch A's mirror step is therefore well-defined there, and a support-reducing purge can be interleaved with it without decreasing score.

This does **not** establish

\[
t_{12}(\tau)-[t_K(\sigma_1)+t_K(\sigma_2)]
\le C_nD(\tau\Vert\mathfrak T\tau)+r_n
\tag{B46}
\]

with an effectively summable residual. A face-stationary state can have zero mirror residual without being a global optimum. The pruning theorem controls tiny positive eigenvalues, but neither the orientation of the surviving support nor its joint coding advantage. For a flat code of rank at most \(d_A\), the positive eigenvalue is at least \(1/d_A\ge2^{-L}\), whereas \(\beta^2\le(1/36)^L\) on \(p\le1/4\). Such hard flat codes are not removed or altered by the new floor.

Thus the branch closes the spectral regularity/support bookkeeping needed to formulate the remaining signed entropy comparison. It does not close that comparison or the final fusion-path tail. The next useful theorem must connect the complete weighted geometry in (B34), (B41), (B43) to actual external local comparators, and must pay a possible stationary joint advantage with an explicit residual of the required scale.
