# Round 25 · actual weighted kernel and complementary testing geometry

Status: the effective tail of $G_n$ is **open**. The results below are exact helper theorems and actual-model obstructions. They do not establish $\Xi\le\delta_1+\delta_2+o(n)$.

All logarithms are base 2 except $\ln$. The physical noise convention is
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad p\in I=[p_-,p_+]\Subset(0,1/4).
\]
For even $n$, $A=A_n$ is the **complete** singlet, $d=\dim A_n=C_{n/2}$, $B=(\mathbb C^2)^{\otimes n}$ and $b=2^n$. A fixed real orthonormal singlet embedding is $V:A\to B$. Set $K=\mathcal N_p^{\otimes n}\operatorname{Ad}_V$.

The score and unresolved target are
\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\quad a_n=\max_\rho t_K(\rho),\quad
G_n=\max_\tau t_{K\otimes K}(\tau)-2a_n.
\]
For a two-block input $\tau$, put $\tau_i=\operatorname{Tr}_{\bar i}\tau$, $\beta=\tau_1\otimes\tau_2$, $X=\tau-\beta$, $\rho_s=\beta+sX$, $F=K\otimes K$ and $\delta_i=a_n-t_K(\tau_i)$. The interaction is
\[
\Xi=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2),\qquad
G_n=\sup_\tau(\Xi-\delta_1-\delta_2).
\]
A useful bound must control this compensated quantity uniformly with an explicit dyadically sufficient remainder. The BKM metric used throughout, in bits, is
\[
J_\omega(Y)=\frac1{\ln2}\int_0^\infty\operatorname{Tr}[Y(\omega+uI)^{-1}Y(\omega+uI)^{-1}]du
\]
on the support of $\omega$, for Hermitian $Y$ supported there. All support inverses below are on their indicated supports.

## 1. Coordinate-exact Gram dictionary

For $P\in\{I,X,Y,Z\}^{\otimes n}$, define
\[
w_P=(1-p)^{n-|P|}(p/3)^{|P|},\qquad A_P=\sqrt{w_P}\,PV.
\]
Use physical bath basis $|P\rangle$ and the fixed Kraus complement
\[
K^c(H)_{P,Q}=\operatorname{Tr}(A_P H A_Q^\dagger).
\]
Choose computational basis $|b\rangle$ of $B$ and the chosen logical basis $|i\rangle$ of $A$. Define the rectangular matrix
\[
R_{P,(b,i)}=(A_P)_{bi},\qquad R:B\otimes A\longrightarrow E.
\]
Direct expansion, with **no unspecified vectorization convention**, gives
\[
\begin{split}
[R(I_B\otimes H)R^\dagger]_{P,Q}
&=\sum_{b,i,j}(A_P)_{bi}H_{ij}\overline{(A_Q)_{bj}}\\
&=\operatorname{Tr}(A_PH A_Q^\dagger).
\end{split}
\]
Consequently
\[
\boxed{K^c(H)=R(I_B\otimes H)R^\dagger.}\tag{1.1}
\]
Let
\[
C=R^\dagger R=\sum_P w_P\,|\overline{PV}\rangle\!\rangle\langle\!\langle\overline{PV}|,
\quad
|M\rangle\!\rangle=\sum_{b,i}M_{bi}|b\rangle|i\rangle.
\tag{1.2}
\]
Thus $C$ is the transpose of the usual unnormalized Choi matrix after exchanging the input and output factors. In particular it has the same eigenvalues. Trace preservation says
\[
\operatorname{Tr}_B C=I_A,\qquad \operatorname{Tr}C=d.
\tag{1.3}
\]
The complete Pauli frame obeys
\[
\sum_P|\overline{PV}\rangle\!\rangle\langle\!\langle\overline{PV}|=bI_{B\otimes A}.
\tag{1.4}
\]
Indeed Pauli vectorizations form an orthogonal basis of $B\otimes B$, of squared norm $b$, and right multiplication by $V$ compresses this tight frame through an isometry.

For $0<p<1/4$, $\min_Pw_P=(p/3)^n$ and $\max_Pw_P=(1-p)^n$. Therefore
\[
\boxed{(2p/3)^n I\le C\le 2^n(1-p)^n I.}\tag{1.5}
\]
In particular $R$ has full column rank $bd$. Write its polar decomposition $R=UC^{1/2}$, where $U:B\otimes A\to E$ is an isometry. Every output of $K^c$ lies in $\operatorname{ran}U$; compressing by $U^\dagger$ gives the minimal complement
\[
\boxed{\widetilde K^c(H)=C^{1/2}(I_B\otimes H)C^{1/2}.}\tag{1.6}
\]
All subsequent environment statements are invariant under this fixed isometry. No bath information is discarded.

**Scope.** Equations (1.1), (1.3), (1.6) and the results in Section 2 hold for any channel with strictly positive Choi matrix. The actual Pauli weights establish (1.4)–(1.5); the complete singlet is used substantively in Sections 4–6.

## 2. Exact preservation of generalized likelihood thresholds

Let $\rho,\beta$ be input states with $\operatorname{supp}\rho\subseteq\operatorname{supp}\beta$. Restrict to that input support, of dimension $r$. The map $R$ is injective on $B\otimes\operatorname{supp}\beta$. Hence
\[
\boxed{\operatorname{rank}K^c(\rho)=b\operatorname{rank}\rho.}\tag{2.1}
\]
Let $\beta_E=K^c(\beta)$, with inverse square root on its support, and define
\[
W=\beta_E^{-1/2}R(I_B\otimes\beta^{1/2}).
\]
On the relevant spaces, $WW^\dagger=I_{\operatorname{supp}\beta_E}$ and $W^\dagger W=I_{B\otimes\operatorname{supp}\beta}$, since both spaces have dimension $br$. Thus $W$ is unitary between them and
\[
\boxed{
\beta_E^{-1/2}K^c(\rho)\beta_E^{-1/2}
=W(I_B\otimes\beta^{-1/2}\rho\beta^{-1/2})W^\dagger.
}\tag{2.2}
\]
Every generalized eigenvalue is repeated exactly $b$ times. In particular, for every real $\gamma$, the positive, zero and negative inertia of $K^c(\rho)-\gamma K^c(\beta)$ are $b$ times those of $\rho-\gamma\beta$, on the common support. Writing $D_{\max}(\rho\|\beta)=\log_2\inf\{\gamma:\rho\le\gamma\beta\}$, it follows that
\[
\boxed{D_{\max}(K^c\rho\|K^c\beta)=D_{\max}(\rho\|\beta).}\tag{2.3}
\]
This is also **complete**: for arbitrary untouched quantum memory $M$ and arbitrary pairs $\rho_{MA},\beta_{MA}$ with the same support condition, replace $R$ by $I_M\otimes R$ and reorder factors. The generalized eigenvalues are again repeated $b$ times.

This does not assert equality of relative entropy, BKM metric or hypothesis-testing mass. Congruence preserves thresholds and inertia, while the actual Gram matrix changes their weights. Write $E_\gamma(\rho\|\beta)=\operatorname{Tr}(\rho-\gamma\beta)_+$ and use superscripts $A,B,E$ for the input, receiver and environment pairs. The exact mass formula, for $H_\gamma=\rho-\gamma\beta$, is
\[
\begin{split}
E_\gamma^E
&=\operatorname{Tr}\big[C^{1/2}(I_B\otimes H_\gamma)C^{1/2}\big]_+\\
&=\max_{0\le M\le C}\operatorname{Tr}[M(I_B\otimes H_\gamma)].
\end{split}\tag{2.4}
\]
The substitution is $M=C^{1/2}QC^{1/2}$, $0\le Q\le I$. Thus the actual environment's effective input tests form
\[
\mathfrak E_C=\{\operatorname{Tr}_B M:0\le M\le C\}\subseteq[0,I_A].
\tag{2.5}
\]
For the receiver,
\[
E_\gamma^B=\max_{0\le Q\le I_B}\operatorname{Tr}[K^\dagger(Q)H_\gamma],
\quad
\mathfrak B_K=\{K^\dagger(Q):0\le Q\le I_B\}.
\tag{2.6}
\]
These are two constrained test sets from the **same** weighted channel. For two blocks use $C\otimes C$, with the appropriate factor order, and the arbitrary common $H_\gamma=\tau-\gamma(\tau_1\otimes\tau_2)$. Averaging $\tau$ or discarding multiplicity spaces is not justified by the covariance of $C$.

## 2a. Maximal perspective divergences and RLD are preserved; BKM loss is a commutator increase

This is an instance of the known distinction between maximal divergences and recoverability, not a claim of a new general theory. See Matsumoto (Theorem 6.1, Section 6.4), Hiai–Mosonyi (Theorem 3.34, Example 4.8), and Gao–Li–Marvian–Rouzé (Remark 4.8).

For any scalar function $f$ finite on the spectrum in question, define its trace perspective on the common support by
\[
\widehat D_f(\rho\|\beta)=\operatorname{Tr}[\beta f(\beta^{-1/2}\rho\beta^{-1/2})].
\]
For operator-convex $f$ with the usual normalization this is the standard maximal quantum $f$-divergence. With the unitary $W$ from (2.2),
\[
W^\dagger\beta_EW=(I_B\otimes\beta^{1/2})C(I_B\otimes\beta^{1/2}).
\]
Functional calculus, cyclicity of trace and $\operatorname{Tr}_BC=I_A$ give
\[
\begin{split}
\widehat D_f(K^c\rho\|K^c\beta)
&=\operatorname{Tr}[(I_B\otimes\beta^{1/2})C(I_B\otimes\beta^{1/2})
(I_B\otimes f(\beta^{-1/2}\rho\beta^{-1/2}))]\\
&=\operatorname{Tr}[\beta f(\beta^{-1/2}\rho\beta^{-1/2})].
\end{split}
\]
Thus
\[
\boxed{\widehat D_f(K^c\rho\|K^c\beta)=\widehat D_f(\rho\|\beta).}\tag{2a.1}
\]
If $\beta$ has rank $r<d$, compress the input to its support first. Then $R$ is injective on $B\otimes\operatorname{supp}\beta$, its compressed Gram has partial trace $I_{\operatorname{supp}\beta}$, and exactly the same proof applies. A singular $\rho$ is allowed by continuous functional calculus if $f(0)$ is finite, and by extended-value limits otherwise. For arbitrary quantum memory $M$, the Gram is $I_M\otimes C$, after reordering, with partial trace over $B$ equal to $I_{MA}$. Consequently the equality is complete.

In particular $f(t)=t\log_2t$ gives the Belavkin–Staszewski divergence $\widehat D$, and $f(t)=(t-1)^2/\ln2$ gives exact preservation of the RLD metric in bits:
\[
\mathsf R_\omega(Y)=\frac1{\ln2}\operatorname{Tr}(Y\omega^{-1}Y),
\qquad
\boxed{\mathsf R_{K^c\omega}(K^cY)=\mathsf R_\omega(Y).}\tag{2a.2}
\]
One may also verify (2a.2) directly by inserting (1.6) and its inverse on the common support.

Define the nonnegative modular correction
\[
\mathsf C_\omega(Y)=\mathsf R_\omega(Y)-J_\omega(Y).
\]
For Hermitian $Y$ on the support of $\omega$, diagonalizing $\omega$ proves
\[
\boxed{\mathsf C_\omega(Y)=\frac1{2\ln2}\int_0^\infty
\|[(\omega+uI)^{-1},Y]\|_2^2\,du\ge0.}\tag{2a.3}
\]
Indeed the coefficient of $|Y_{ab}|^2$ is
\[
\frac12(\lambda_a^{-1}+\lambda_b^{-1})
-\frac{\ln\lambda_a-\ln\lambda_b}{\lambda_a-\lambda_b}
=\frac12\int_0^\infty[(\lambda_a+u)^{-1}-(\lambda_b+u)^{-1}]^2du.
\]
At repeated eigenvalues the coefficient is zero by continuity. This is valid on every support face and with untouched quantum memory.

Combining the RLD equality and BKM DPI gives the exact positive physical information loss
\[
\boxed{J_\omega(Y)-J_{K^c\omega}(K^cY)
=\mathsf C_{K^c\omega}(K^cY)-\mathsf C_\omega(Y)\ge0.}\tag{2a.4}
\]
For the two-block common correlation path of the target, put $\omega=\rho_s$, $Y=X$ and $F=K\otimes K$. Its actual signed kernel is exactly
\[
\boxed{q_s=3J_{\rho_s}(X)-2J_{F\rho_s}(FX)
-2[\mathsf C_{F^c\rho_s}(F^cX)-\mathsf C_{\rho_s}(X)].}\tag{2a.5}
\]
Thus the usual information loss is a **growth of resolvent commutators**, with the true Pauli weights in $F^c\rho_s$; RLD alone sees no loss at all. Equation (2a.5) identifies a possible useful physical mechanism, but it supplies no upper bound on its integrated excess without a new comparison to local deficits.

There is a support-safe integrated version. Let $\rho_s=\beta+s(\rho-\beta)$ and $X=\rho-\beta$. Write $T=\beta^{-1/2}X\beta^{-1/2}$. Differentiating $\operatorname{Tr}\beta(I+sT)\log_2(I+sT)$ gives second derivative $\mathsf R_{\rho_s}(X)$, because $T$ commutes with $I+sT$. Its initial value and first derivative vanish. Therefore
\[
\widehat D(\rho\|\beta)-D(\rho\|\beta)
=\int_0^1(1-s)\mathsf C_{\rho_s}(X)\,ds.\tag{2a.6}
\]
At singular endpoints the identity follows by first integrating to $s<1$ and taking the finite relative-entropy limit; both component Bregman integrals are nonnegative and finite on the common finite-dimensional support. Combining (2a.1) and (2a.6) gives
\[
D(\rho\|\beta)-D(K^c\rho\|K^c\beta)
=[\widehat D-D](K^c\rho\|K^c\beta)-[\widehat D-D](\rho\|\beta).
\tag{2a.7}
\]
These exact identities illustrate why replacing the actual BKM kernel by the maximal/RLD kernel can remove the physical loss which the converse needs.

There is an exact true-weight kernel using only the $bd$-dimensional Gram space. For $\omega>0$ on the input face, set $W_\omega=I_B\otimes\omega$ and $Z=I_B\otimes Y$. The inverse on the minimal output support is
\[
(\widetilde K^c\omega+uI)^{-1}
=C^{-1/2}(W_\omega+uC^{-1})^{-1}C^{-1/2}.
\]
Cyclic cancellation in the BKM integrand gives
\[
\boxed{J_{K^c\omega}(K^cY)=\frac1{\ln2}\int_0^\infty
\operatorname{Tr}\big[Z(W_\omega+uC^{-1})^{-1}Z(W_\omega+uC^{-1})^{-1}\big]du.}\tag{2a.8}
\]
For a proper input face use its compressed Gram, which remains strictly positive. The actual Pauli/singlet blocks determine $C^{-1}$, but arbitrary $\omega$ need not respect those blocks. Controlling only the eigenvalues of $C$ therefore loses the relative operator geometry with the same common input $\omega$.


## 2b. A positive actual testing penalty from cross-likelihood coherence

The next bound is a genuine quantitative actual-noise statement. Its global coefficient is exponentially weak, so it does not give the required $G_n$ tail.

Let $H=H_+-H_-$ be a nonzero Hermitian input operator, with orthogonal positive and negative parts, and put $a_+=\operatorname{Tr}H_+$, $a_-=\operatorname{Tr}H_-$. Define
\[
L_C(H)=\operatorname{Tr}H_+-\operatorname{Tr}[K^c(H)]_+\ge0.
\]
By (2.4), for an optimizing $0\le M\le C$,
\[
L_C(H)=u+v,
\quad u=\operatorname{Tr}[(I_B\otimes H_+)(C-M)],
\quad v=\operatorname{Tr}[(I_B\otimes H_-)M].
\]
Let $S=I_B\otimes\sqrt{H_+}$, $T=I_B\otimes\sqrt{H_-}$. The Schatten Cauchy–Schwarz inequality for a positive matrix gives
\[
\begin{split}
\|SCT\|_1
&\le\|SMT\|_1+\|S(C-M)T\|_1\\
&\le\sqrt{(a_+-u)v}+\sqrt{u(a_--v)}\\
&\le\sqrt{a_+v}+\sqrt{a_-u}
\le\sqrt{(a_++a_-)(u+v)}.
\end{split}
\]
Therefore
\[
\boxed{L_C(H)\ge\frac{\|(I_B\otimes\sqrt{H_+})C(I_B\otimes\sqrt{H_-})\|_1^2}{a_++a_-}.}\tag{2b.1}
\]
This retains the true Gram operator and the same two input likelihood subspaces. In a basis diagonalizing $H$, its Hilbert–Schmidt numerator obeys the exact identity
\[
\|SCT\|_2^2=
\sum_{i\in+,\,j\in-}h_i^+h_j^-
\|K(|i\rangle\langle j|)\|_2^2.\tag{2b.2}
\]
This follows directly from the block formula $C_{(b,i),(b',j)}=[K(|j\rangle\langle i|)]_{b',b}$ in the corresponding input basis.

Set $\lambda_p=1-4p/3\in(0,1)$. Pauli diagonalization of the actual physical noise gives, for each orthogonal logical pair,
\[
\begin{split}
\|K(|i\rangle\langle j|)\|_2^2
&=2^{-n}\sum_Q\lambda_p^{2|Q|}
|\langle j|V^\dagger QV|i\rangle|^2\\
&\ge\lambda_p^{2n}\|V|i\rangle\langle j|V^\dagger\|_2^2
=\lambda_p^{2n}.
\end{split}\tag{2b.3}
\]
The generic embedding bound (2b.3) is improved by the actual singlet structure. For any singlet-supported operator $A=\Pi_0A\Pi_0$, the four global Pauli left multiplications $I$, $X^{\otimes n}$, $Y^{\otimes n}$, $Z^{\otimes n}$ act on $A$ by scalar phases. Hence Pauli expansion coefficients have equal modulus along each four-element orbit. If a word has letter counts $(c_I,c_X,c_Y,c_Z)$, the four orbit weights are $n-c_I,n-c_X,n-c_Y,n-c_Z$, with sum $3n$. Convexity therefore gives
\[
\frac14\sum_{a\in\{I,X,Y,Z\}}\lambda_p^{2(n-c_a)}\ge\lambda_p^{3n/2}.
\]
Applying Parseval orbit by orbit proves
\[
\boxed{\|\mathcal N_p^{\otimes n}(A)\|_2^2\ge\lambda_p^{3n/2}\|A\|_2^2
\quad(A=\Pi_0A\Pi_0).}\tag{2b.4}
\]
Combining this genuinely singlet-weighted improvement with (2b.1)–(2b.2) yields
\[
\boxed{L_C(H)\ge\lambda_p^{3n/2}\frac{a_+a_-}{a_++a_-}.}\tag{2b.5}
\]
For $H=\rho-\gamma\beta$, $\gamma\ge1$, we have $a_-\ge a_+$. Hence
\[
E_\gamma(K^c\rho\|K^c\beta)
\le (1-\lambda_p^{3n/2}/2)E_\gamma(\rho\|\beta).
\tag{2b.6}
\]
If $a_+=0$ both sides vanish. Thus the actual hypothesis-testing mass strictly contracts whenever the input difference is indefinite, while the generalized threshold and RLD metric remain unchanged. Uniformly on $I$, $\lambda_p^{3n/2}\ge(1-4p_+/3)^{3n/2}$, which remains exponentially weak. The strict coefficient concerns the channel input without an additional untouched memory; arbitrary untouched memory can preserve its own information exactly and cannot satisfy this same coefficient.

As an exact check of the physical weight mechanism, the certificate verifies that $V_4YV_4^\dagger$ has Pauli weight energy $(0,0,0,2,0)$ at weights $0,\ldots,4$. Tensoring $k$ copies gives a singlet-supported operator in $A_{4k}$ with squared Hilbert–Schmidt contraction ratio exactly $\lambda_p^{6k}$. This checks the scalar Hilbert–Schmidt exponent along that subsequence. It asserts no optimality for the testing-loss bound, BKM comparison or $G_n$ tail.

The complete singlet gives additional identities inside the exact weighted expression (2b.3): $V^\dagger QV=0$ for all weight-one Pauli $Q$, and the weight-zero term vanishes for $i\ne j$. Replacing the full sum by a worst-weight or orbit-average scalar still loses most of this common weighted structure. A useful next result would estimate the sum of the actual cross-likelihood coherences on relevant near-optimal inputs, retaining the entire weight distribution and comparing it to external local deficits. The exponential scalar estimate alone is insufficient.

## 2c. Exact best scalar Hilbert–Schmidt coefficient (auxiliary refinement)

This refinement was developed jointly with the independent audit role. It concerns only the Hilbert–Schmidt ingredient in (2b.2), not the optimum BKM/testing penalty or $G_n$.

For $0<\lambda<1$ define
\[
\kappa_2(\lambda)=\frac{1+3\lambda^4}{4},\qquad
\kappa_{4k}(\lambda)=\lambda^{6k}\ (k\ge1),\qquad
\kappa_{4k+2}(\lambda)=\frac{\lambda^{6k+2}(3+\lambda^4)}4\ (k\ge1).
\tag{2c.1}
\]
Then the exact best scalar constant for all operators supported on the complete even-$n$ singlet is
\[
\boxed{\inf_{0\ne A=\Pi_0A\Pi_0}
\frac{\|\mathcal N_p^{\otimes n}(A)\|_2^2}{\|A\|_2^2}
=\kappa_n(\lambda_p).}\tag{2c.2}
\]
Here is a proof using only small exact witnesses and all-$n$ Pauli orbit constraints.

**Lower bound.** Invariance of $A$ under conjugation by each global $\pi$ rotation implies that a nonzero Pauli coefficient has $c_X,c_Y,c_Z$ of the same parity. Since $n$ is even, $c_I$ has that parity too. Within each parity sector, the convex sum $\sum_a\lambda^{2(n-c_a)}$ is minimized when the four counts differ by at most two: otherwise replacing a pair $(c_i,c_j)$ with $(c_i-2,c_j+2)$ decreases the convex sum whenever $c_i-c_j>2$.

For $n=4k$ the balanced orbit $(k,k,k,k)$ yields the lower envelope $\lambda^{6k}$. For $n=4k+2$, $k\ge1$, the two parity candidates are
\[
(k+2,k,k,k),\qquad(k-1,k+1,k+1,k+1).
\]
Their average weighted costs are respectively
\[
\frac{\lambda^{6k}(1+3\lambda^4)}4,
\qquad\frac{\lambda^{6k+2}(3+\lambda^4)}4.
\]
The first minus the second is $\lambda^{6k}(1-\lambda^2)^3/4\ge0$. For $n=2$ only the even-count orbit $(2,0,0,0)$ is possible. Parseval proves the lower bound (2c.1).

**Four-spin witness.** $A_4=V_4YV_4^\dagger$ is nonzero, Hermitian and purely imaginary in a real singlet basis. Its nonzero Pauli coefficients therefore have odd $c_Y$; global $\pi$ invariance makes all four counts odd. For $n=4$ they must equal $(1,1,1,1)$, so all its Pauli weight is three. Its exact squared contraction ratio is $\lambda^6$. The symbolic certificate verifies this independently. Tensor products of this witness realize equality for every $n=4k$.

**Six-spin witness without a numerical search.** The complete $A_6$ has real dimension five, so its real symmetric logical operators have dimension 15. Let
\[
C_{ij}=V_6^\dagger(\sigma_i\cdot\sigma_j)V_6,\qquad1\le i<j\le6.
\]
All weight-two compressed Paulis lie in their span, by global rotation invariance. Total spin zero yields six relations
\[
3I+\sum_{j\ne i}C_{ij}=0,\qquad i=1,\ldots,6.
\]
These are independent as coefficient relations among the formal list $(I,\{C_{ij}\})$: a linear combination with coefficients $a_i$ has edge coefficient $a_i+a_j$; vanishing for all pairs forces all $a_i=0$. Hence $\operatorname{span}(I,\{C_{ij}\})$ has dimension at most $16-6=10$. There exists a nonzero real symmetric $H$ orthogonal to this span.

The physical $A_6=V_6HV_6^\dagger$ is real symmetric, singlet-supported and has no Pauli coefficients at weights zero or two. Reality forces even $c_Y$; global rotation selection then makes all four letter counts even. The possible count patterns, up to permutation, are $(6,0,0,0)$, $(4,2,0,0)$ and $(2,2,2,0)$. The first two Klein orbits contain weight zero and weight two respectively, so all their coefficients vanish. Only $(2,2,2,0)$ remains. Each orbit has weights $(4,4,4,6)$ and equal coefficient moduli. Thus the exact squared contraction ratio is $(3\lambda^8+\lambda^{12})/4=\kappa_6(\lambda)$.

Tensoring this six-spin witness with $k-1$ four-spin witnesses realizes equality for $n=4k+2$, $k\ge1$. The two-spin singlet projector realizes the $n=2$ case. All witnesses lie in legal product subspaces of the **complete** $A_n$, so no smaller optimization domain is substituted in the lower bound.

One may replace $\lambda_p^{3n/2}$ by $\kappa_n(\lambda_p)$ in (2b.5)–(2b.6). This certifies the best coefficient available from a scalar lower bound on the receiver's Hilbert–Schmidt action. It remains exponentially small for fixed positive $p$; further progress requires the actual weighted common-input geometry or deficit compensation rather than optimizing this scalar ingredient.

## 3. Optimal input-independent heralded exact recovery from the complement

Define
\[
\alpha_*(K)=\max\{\alpha:\exists\text{ CP trace-nonincreasing }\mathcal L:E\to A,
\ \mathcal L K^c=\alpha\operatorname{id}_A\}.
\tag{3.1}
\]
The success probability is exactly $\alpha$, independent of the input. This is a diagnostic physical parameter, not a proposed capacity formula.

### 3.1 Exact primal and dual SDP

The minimal complement in (1.6) has Kraus operators
\[
B_b=C^{1/2}(|b\rangle\otimes I_A):A\to B\otimes A.
\]
Let $L_\ell$ be Kraus operators of $\mathcal L$. Since the Choi matrix of $\alpha\operatorname{id}$ has rank one, every composed Kraus operator must be a scalar multiple of $I_A$:
\[
L_\ell B_b=c_{\ell b}I_A.
\tag{3.2}
\]
Conversely these identities are sufficient. Invertibility of $C^{1/2}$ now forces
\[
L_\ell=(r_\ell\otimes I_A)C^{-1/2},\quad r_\ell=(c_{\ell b})_b,
\qquad
G=\sum_\ell r_\ell^\dagger r_\ell\ge0,
\tag{3.3}
\]
with the rows $r_\ell$ defined in the displayed formula. The trace-nonincreasing condition becomes
\[
\sum_\ell L_\ell^\dagger L_\ell\le I
\iff G\otimes I_A\le C.
\]
Moreover $\alpha=\sum_{\ell,b}|c_{\ell b}|^2=\operatorname{Tr}G$. Thus **all** exact success instruments, not only a single filter, are included in
\[
\boxed{\alpha_*(K)=\max_{G\ge0,\ G\otimes I_A\le C}\operatorname{Tr}G.}\tag{3.4}
\]
The dual is
\[
\boxed{\alpha_*(K)=\min_{Y\ge0,\ \operatorname{Tr}_A Y\ge I_B}\operatorname{Tr}(CY).}\tag{3.5}
\]
Indeed the Lagrangian is $\operatorname{Tr}CY+\operatorname{Tr}G(I_B-\operatorname{Tr}_AY)$. Strict primal feasibility follows from $G=\varepsilon I_B$, $0<\varepsilon<\lambda_{\min}C$; strict dual feasibility follows from $Y=tI$, $td>1$. Strong duality and attainment follow in finite dimension. Also $d\operatorname{Tr}G\le\operatorname{Tr}C=d$, so $0<\alpha_*\le1$.

### 3.2 Multiplicativity and restriction monotonicity

For two channels with positive Choi matrices, the Gram matrix of the product is $C_1\otimes C_2$ after factor permutation. If $G_i$ are primal feasible, so is $G_1\otimes G_2$, yielding $\alpha_{12}\ge\alpha_1\alpha_2$. If $Y_i$ are dual feasible, so is $Y_1\otimes Y_2$, because
\[
\operatorname{Tr}_{A_1A_2}(Y_1\otimes Y_2)
=(\operatorname{Tr}_{A_1}Y_1)\otimes(\operatorname{Tr}_{A_2}Y_2)\ge I.
\]
Its objective is $\operatorname{Tr}C_1Y_1\operatorname{Tr}C_2Y_2$. Strong duality gives
\[
\boxed{\alpha_*(K_1\otimes K_2)=\alpha_*(K_1)\alpha_*(K_2).}\tag{3.6}
\]
This short primal/dual proof is the positive SDP product mechanism; no general multiplicativity assertion is assumed.

If $J:A'\to A$ is an isometry and $K'=K\operatorname{Ad}_J$, then
\[
\boxed{\alpha_*(K)\le\alpha_*(K').}\tag{3.7}
\]
A full-input success map followed by $H\mapsto J^\dagger HJ$ exactly recovers the restricted input with the same probability. A complement of $K'$ is $K^c\operatorname{Ad}_J$; complementary isometries do not change the feasible recovery probability.

### 3.3 Complete reverse bounds and their limitation

Taking $G=\lambda_{\min}C\,I_B$ gives
\[
\alpha_*(K)\ge b\lambda_{\min}C\ge(4p/3)^n.
\tag{3.8}
\]
Complete the success operation by a failure flag. Applying hockey-stick DPI or relative-entropy DPI to this instrument proves, also with arbitrary quantum memory,
\[
E_\gamma(K^c\rho\|K^c\beta)\ge\alpha_* E_\gamma(\rho\|\beta),
\quad D(K^c\rho\|K^c\beta)\ge\alpha_*D(\rho\|\beta).
\tag{3.9}
\]
The latter differentiates on common supports to
\[
J_{K^c\beta}(K^cX)\ge\alpha_*J_\beta(X).
\tag{3.10}
\]
These lower bounds quantify a rare exact input-copy branch implemented by a CP instrument on the full quantum environment. There is no assertion of a freely available classical Pauli/erasure flag. They do **not** yield the desired signed upper bound, and Section 6 proves that their best input-independent exact recovery probability is exponentially small for the complete singlet family.

## 4. Complete singlet and actual Pauli weight blocks

Choose the real Specht model of $A_n=M_{\lambda_0}$, $\lambda_0=(n/2,n/2)$. The physical output decomposes by Schur–Weyl duality as
\[
B=\bigoplus_{j=0}^{n/2} V_j\otimes M_{\lambda_j},
\qquad\lambda_j=(n/2+j,n/2-j).
\]
The Gram matrix commutes with $\overline{U}^{\otimes n}\otimes I_A$ for $U\in SU(2)$ and with $U_B(\pi)\otimes U_A(\pi)$ for $\pi\in S_n$; in our chosen real permutation/Specht bases the second formula contains no conjugation. This follows from physical rotation covariance and simultaneous permutation covariance of $K$, or directly by relabeling the complete weighted Pauli frame.

Decompose every tensor product $M_{\lambda_j}\otimes M_{\lambda_0}$ into Specht irreducibles with **all** Kronecker multiplicities retained:
\[
M_{\lambda_j}\otimes M_{\lambda_0}
=\bigoplus_{\Lambda\vdash n}M_\Lambda\otimes\mathbb C^{g_{\lambda_j,\lambda_0}^{\Lambda}}.
\]
Schur's lemma gives the exact all-$n$ structure
\[
\boxed{C=\bigoplus_{j,\Lambda} I_{2j+1}\otimes I_{f^\Lambda}\otimes C_{j,\Lambda}(p).}\tag{4.1}
\]
No multiplicity-free assumption is made. Define weight-$k$ Gram operators
\[
C^{(k)}=\sum_{|P|=k}|\overline{PV}\rangle\!\rangle\langle\!\langle\overline{PV}|.
\]
They possess the same block structure, with positive matrices $D_{j,\Lambda}^{(k)}$. Therefore
\[
\boxed{C_{j,\Lambda}(p)=\sum_{k=0}^n(1-p)^{n-k}(p/3)^kD_{j,\Lambda}^{(k)},
\quad D_{j,\Lambda}^{(k)}\ge0,
\quad\sum_kD_{j,\Lambda}^{(k)}=2^nI.}\tag{4.2}
\]
The joint constraints in (4.2) are physical, weighted constraints on all modes. Replacing every $D^{(k)}$ by an arbitrary positive matrix, or optimizing each block's input independently, enlarges the true problem and can destroy the desired cancellation.

Two nontrivial low-weight identities are explicit for every even $n\ge4$:
\[
C^{(0)}=d\Pi_{j=0,\Lambda=(n)},
\qquad
C^{(1)}=\frac{dn}{n-1}\Pi_{j=1,\Lambda=(n-1,1)}.
\tag{4.3}
\]
For the second identity use the error vectors $|\overline{\sigma_i^a V}\rangle\!\rangle$. Their Gram matrix is
\[
\operatorname{Tr}(V^\dagger\sigma_i^a\sigma_j^bV)
=d\delta_{ab}\begin{cases}1&i=j,\\-1/(n-1)&i\ne j.\end{cases}
\tag{4.4}
\]
Global rotation invariance gives $\delta_{ab}$, permutation invariance of the normalized complete singlet projector makes off-diagonal pairs equal, and $\sum_i\sigma_i^a V=0$ determines the value. Thus each of three spin components has the position-space Gram matrix $dn(I-J/n)/(n-1)$, of rank $n-1$. The associated physical image is exactly spin 1 times the standard permutation representation, giving (4.3). This is a property of the complete singlet, not of an arbitrarily chosen code.

Twirl an optimizer $G$ in (3.4) over physical $SU(2)$ and permutations. Since the accompanying input action leaves $I_A$ invariant, feasibility and objective are retained. The two commuting full actions force
\[
G=\sum_jg_j\Pi_j^B,\qquad g_j\ge0.
\]
The constraint is then $g_j\le\min_\Lambda\lambda_{\min}C_{j,\Lambda}(p)$ independently for each $j$. Hence the all-$n$ exact recovery formula is
\[
\boxed{\alpha_*(K_{n,p})=\sum_{j=0}^{n/2}(2j+1)f^{\lambda_j}
\min_{\Lambda:g_{\lambda_j,\lambda_0}^{\Lambda}>0}
\lambda_{\min}C_{j,\Lambda}(p).}\tag{4.5}
\]
This is useful for exact recovery and Gram spectra. It does not allow twirling an arbitrary correlated optimizing state in $\Xi$: the entropy functional and fixed common root are different objects.

## 5. Exact $K_4$ polynomial certificate on the whole parameter interval

For $n=4$, use the orthonormal real basis
\[
\begin{split}
|0\rangle&=(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle)/2,\\
|1\rangle&=(|0011\rangle+|1100\rangle
-(|0101\rangle+|0110\rangle+|1001\rangle+|1010\rangle)/2)/\sqrt3.
\end{split}
\tag{5.1}
\]
Every multiplicity in (4.1) is one. Let $x=1-p$, $y=p/3$. The table gives the eigenvalue of each unweighted weight Gram $C^{(k)}$, its total multiplicity $m$, and thus the exact actual eigenvalue $c=\sum_kd_kx^{4-k}y^k$.

| $(j,\Lambda)$ | $m$ | $(d_0,d_1,d_2,d_3,d_4)$ |
|---|---:|---|
| $(0,(4))$ | 1 | $(2,0,4,0,10)$ |
| $(0,(2,2))$ | 2 | $(0,0,8,0,8)$ |
| $(0,(1,1,1,1))$ | 1 | $(0,0,0,16,0)$ |
| $(1,(3,1))$ | 9 | $(0,8/3,4/3,16/3,20/3)$ |
| $(1,(2,1,1))$ | 9 | $(0,0,4,8,4)$ |
| $(2,(2,2))$ | 10 | $(0,0,4,8,4)$ |

`derive_k4_gram.py` constructs the matrices over exact rational numbers and $\sqrt3$ using SymPy. For **each** $k=0,\ldots,4$ it verifies the entire $32\times32$ identity $C^{(k)}=\sum_\mu d_{\mu,k}\Pi_\mu$ and $\sum_kC^{(k)}=16I$. The projectors are explicit: total-spin spectral projectors on $B$, the normalized vectorized identity on spin 0, the antisymmetric vector in its two logical factors, and $3C^{(1)}/8$ on spin 1. It also verifies all projector identities $\Pi_\mu^2=\Pi_\mu$, pairwise orthogonality and their sum $I_{32}$. This is an algebraic certificate, not a floating-point fit or a test at $p=1/5$.

For $0<p<1/4$, the minimum spin-0 eigenvalue is
\[
c_{0,(1^4)}=16(1-p)p^3/27,
\]
and the minimum spin-1 and spin-2 eigenvalues are both
\[
c_{1,(2,1,1)}=c_{2,(2,2)}=4p^2(2p-3)^2/81.
\]
The exact positive difference factorizations are
\[
\begin{split}
c_{0,(4)}-c_{0,(1^4)}&=2(4p-3)^2(8p^2-12p+9)/81,\\
c_{0,(2,2)}-c_{0,(1^4)}&=8p^2(4p-3)^2/81,\\
c_{1,(3,1)}-c_{1,(2,1,1)}&=-8p(2p-3)(4p-3)^2/243.
\end{split}
\]
All are strictly positive on $0<p<1/4$; the first quadratic has negative discriminant and positive leading coefficient. For example $c_{0,(2,2)}\ge p^2/2> (16/27)p^3\ge c_{0,(1^4)}$ and $c_{0,(4)}\ge2(3/4)^4>c_{0,(1^4)}$. Also $c_{1,(3,1)}\ge3p/8>4p^2/9\ge c_{1,(2,1,1)}$. Inserting physical spin dimensions $2,9,5$ in (4.5) proves
\[
\boxed{\alpha_*(K_{4,p})=\frac{8p^2(16p^2-72p+63)}{81},\quad0<p<1/4.}\tag{5.2}
\]
An explicit dual certificate is $Y_*=2\Pi_{0,(1^4)}+\Pi_{1,(2,1,1)}+\tfrac12\Pi_{2,(2,2)}$. The script verifies $\operatorname{Tr}_AY_*=I_B$ and $\operatorname{Tr}CY_*=\alpha_*$ exactly. The feasible primal is $G_*=c_{0,(1^4)}\Pi_0^B+c_{1,(2,1,1)}(\Pi_1^B+\Pi_2^B)$, certified by the three positive differences above. Thus the same symbolic certificate provides both sides of the SDP optimum.

It is strictly increasing on this interval, tends to zero quadratically, and has supremum $23/81$ at $p=1/4$. The elementary lower bound $(4p/3)^4$ is therefore not sharp even in power of $p$ for this block.

## 6. All-$n$ exponential obstruction to uniform exact environment recovery

For even $n$, let $k=\lfloor n/4\rfloor$ and $r=n-4k\in\{0,2\}$. The product of $k$ complete four-spin singlets and, if $r=2$, a fixed two-spin singlet is a legal subspace of the **complete** $A_n$.

Restricting $K_{n,p}$ to this subspace gives $K_{4,p}^{\otimes k}$ tensored with a channel with one-dimensional input. A one-dimensional input has $\alpha_*=1$, since it can always be prepared on success probability one. Thus (3.6) and (3.7) give
\[
\boxed{
(4p/3)^n\le\alpha_*(K_{n,p})
\le\left[\frac{8p^2(16p^2-72p+63)}{81}\right]^{\lfloor n/4\rfloor}.
}\tag{6.1}
\]
Uniformly on a declared compact interval $I$,
\[
\boxed{\alpha_*(K_{n,p})\le a_I^{\lfloor n/4\rfloor},
\quad a_I=\frac{8p_+^2(16p_+^2-72p_++63)}{81}<23/81<1.}\tag{6.2}
\]
This is a genuine all-$n$ limitation. It rules out constant- or inverse-polynomial-probability exact reconstruction of the **entire** logical input from the environment as a shortcut. It does not rule out state-dependent or approximate recovery, and it does not bound $G_n$. Together with (2.3), it separates two facts: the largest generalized likelihood threshold is preserved exactly, but an input-independent branch which recovers all its mass is exponentially rare.

## 7. Actual-model endpoint positive curvature

Write $r_p=4p/3$. The all-replacement branch of the true depolarizing channel gives, for any $m$-spin input,
\[
\mathcal N_p^{\otimes m}(\rho)\ge\nu_m I_{2^m},\qquad\nu_m=(2p/3)^m.
\tag{7.1}
\]
For $F=K_{n,p}\otimes K_{n,p}$, take a maximally entangled logical pure state $\tau=|\Phi_d\rangle\langle\Phi_d|$, $\beta=I_D/D$, $D=d^2$ and $X=\tau-\beta$. Along $\rho_s=\beta+sX$,
\[
J_{\rho_s}(X)=\frac1{\ln2}\left[
\frac{(D-1)^2}{D(1+(D-1)s)}+\frac{D-1}{D(1-s)}\right].
\tag{7.2}
\]
For every faithful $\omega\ge\nu I$, spectral divided differences give $J_\omega(Y)\le\|Y\|_2^2/(\nu\ln2)$. Trace-norm contraction and $\|X\|_1\le2$ give
\[
J_{F\rho_s}(FX)\le\frac4{\nu_{2n}\ln2}.
\]
The environment term is nonnegative, so the actual signed kernel satisfies
\[
\boxed{q_s\ge\frac1{\ln2}\left[\frac{D-1}{D(1-s)}-\frac8{\nu_{2n}}\right]\longrightarrow+\infty.}\tag{7.3}
\]
This applies to every fixed $p>0$ and every even $n\ge4$, on the complete actual singlet model. Hence a universal pointwise inequality $q_s\le0$, or any finite state-uniform bound on $q_s$, is false. The weighted integral $(1-s)q_s$ can remain finite; no counterexample to the deficit-compensated master follows.

## 8. Explicit extensive positive interaction that is paid by local deficits

The following gives a uniform analytic witness without numerics. On $A_4$, choose any orthogonal logical pure states $|0\rangle,|1\rangle$ and
\[
\rho_q=(1-q)|0\rangle\langle0|+q|1\rangle\langle1|.
\]
Let $B_i=K_{4,p}(|i\rangle\langle i|)$ and $E_i=K^c_{4,p}(|i\rangle\langle i|)$. For pure inputs $S(B_i)=S(E_i)$; therefore
\[
t_K(\rho_q)=2\chi_B(q)-2\chi_E(q)-h_2(q)\le2\chi_B(q)-h_2(q).
\]
The exact relative-entropy identity
\[
\chi_B(q)=qD(B_1\|B_0)-D((1-q)B_0+qB_1\|B_0)
\]
shows $\chi_B(q)\le qD(B_1\|B_0)$. By (7.1), $B_0\ge(2p_-/3)^4I$ and
\[
D(B_1\|B_0)\le C_I=4\log_2\frac3{2p_-}.
\]
Choose
\[
\boxed{q_I=2^{-(2C_I+1)}=\tfrac12(2p_-/3)^8>0.}\tag{8.1}
\]
Since $h_2(q)\ge q\log_2(1/q)$, uniformly for every $p\in I$,
\[
\boxed{t_{K_{4,p}}(\rho_{q_I})\le-q_I.}\tag{8.2}
\]
Place $k=\lfloor n/4\rfloor$ such states in the legal product singlet subspace, with a pure two-spin singlet if needed. The resulting local input $\rho^{(n)}$ has $t_K(\rho^{(n)})\le-kq_I$. Purify each two-eigenvalue factor across the two macroscopic input blocks by
\[
|\Psi_q\rangle=\sqrt{1-q}|00\rangle+\sqrt q|11\rangle,
\]
and tensor these purifications. The joint $\tau$ is pure, so $t_F(\tau)=0$. Consequently
\[
\boxed{\Xi(\tau)=-2t_K(\rho^{(n)})\ge2kq_I=\Omega_I(n).}\tag{8.3}
\]
But its exact compensated value is
\[
\Xi-\delta_1-\delta_2=-2a_n\le0.
\tag{8.4}
\]
Thus positive interaction can be extensive in the actual all-$n$ model. Removing the local-deficit payment is not a viable simplification. This witness also proves $t_{K_4}$ is not concave for any positive $p$, since its pure endpoints both have score zero while a mixture has negative score.

## 9. The first remaining physical comparison

The results locate a sharper problem but do not solve it. At high likelihood threshold $\gamma$, the actual complement has exactly the input's threshold set, and its mass is governed by the constrained matrix interval $0\le M\le C\otimes C$. The receiver tests belong to $(K\otimes K)^\dagger[0,I]$. The missing input is a comparison of the **signed integrated** advantage of these two test families against legal, externally reoptimized local comparisons, retaining the same $\tau$ and product marginal reference throughout.

Neither covariance alone, the scalar bound $\lambda_{\min}C$, the exact-recovery probability $\alpha_*$, nor separate positive bounds on the three BKM terms provide this compensation. A successful proof must use how all weight-$k$ Gram blocks in (4.2) act on the same input likelihood subspaces, or establish a weaker state-dependent approximate recovery/entropy inequality with an explicit dyadically sufficient cost. No such bound is claimed here.
