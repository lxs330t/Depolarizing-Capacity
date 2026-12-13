# A21: one-root comparison budgets and the cost of external refactorization

All logarithms are base 2. Every physical input below lies in the complete singlet space \(A_n=M_{n,0}\); \(K_{n,p}\) is the actual total-Pauli depolarizing channel after its embedding. Full reference systems are retained in every instrument comparison. The actual gain tail remains OPEN.

The positive result is an exact, depth-independent comparison budget for one compatible instrument tree. A correlated soft lift allows the budget to retain quantum memory at logarithmic initial cost while its local marginal is an almost optimal external comparator. A new actual singlet construction shows why replacing that correlated comparator by the product of its optimizing marginals can nevertheless cost linearly. The construction is not a joint-nearoptimal-state counterexample.

## A21.1. One compatible instrument tree pays its comparison budget once

Let \(\rho,\beta\) be normalized states with \(D(\rho\Vert\beta)<\infty\). At a node \(h\), let the same quantum instrument \(\{\mathcal M_{z|h}\}_z\) act on both conditional states. Its sum is trace preserving; output dimensions may depend on \(z\). Ancillary quantum memory can be included by replacing the maps with \(\operatorname{id}_Q\otimes\mathcal M_{z|h}\). Define
\[
\begin{aligned}
p(z|h)&=\operatorname{Tr}\mathcal M_{z|h}(\rho_h),&
\rho_{hz}&=\mathcal M_{z|h}(\rho_h)/p(z|h),\\
r(z|h)&=\operatorname{Tr}\mathcal M_{z|h}(\beta_h),&
\beta_{hz}&=\mathcal M_{z|h}(\beta_h)/r(z|h).
\end{aligned}
\tag{A21.1}
\]
Zero-probability \(\rho\) branches contribute zero. Support compatibility guarantees that \(r(z|h)>0\) whenever \(p(z|h)>0\). Let
\[
\begin{aligned}
c_h&=D\bigl(p(\cdot|h)\Vert r(\cdot|h)\bigr)\ge0,\\
\lambda_h&=D(\rho_h\Vert\beta_h)
-c_h-\sum_zp(z|h)D(\rho_{hz}\Vert\beta_{hz})\ge0.
\end{aligned}
\tag{A21.2}
\]
The second inequality is ordinary relative-entropy data processing through the flagged channel
\[
\mathcal M_h(X)=\bigoplus_z\mathcal M_{z|h}(X).
\]
Indeed, the exact direct-sum logarithm identity gives
\[
D(\mathcal M_h\rho_h\Vert\mathcal M_h\beta_h)
=c_h+\sum_zp(z|h)D(\rho_{hz}\Vert\beta_{hz}).
\tag{A21.3}
\]
No quantum conditional-relative-entropy chain rule is assumed.

**Theorem A21.1 (whole-tree budget).** For a finite rooted tree with leaf set \(\mathscr L\), write \(P_h\) and \(R_h\) for the two root-to-node path probabilities. Then
\[
\boxed{
D(\rho\Vert\beta)
=\sum_{h\ {\rm internal}}P_h(c_h+\lambda_h)
+\sum_{\ell\in\mathscr L}P_\ell D(\rho_\ell\Vert\beta_\ell).
}
\tag{A21.4}
\]
Furthermore,
\[
\sum_{h\ {\rm internal}}P_hc_h
=D\bigl((P_\ell)_\ell\Vert(R_\ell)_\ell\bigr).
\tag{A21.5}
\]

**Proof.** Multiply (A21.2) by \(P_h\). Since \(P_{hz}=P_hp(z|h)\),
\[
P_hD(\rho_h\Vert\beta_h)
=P_h(c_h+\lambda_h)+\sum_zP_{hz}D(\rho_{hz}\Vert\beta_{hz}).
\]
Sum over all internal nodes. Every nonroot internal divergence occurs once on each side and cancels, leaving precisely (A21.4). For the classical part,
\[
\log\frac{P_\ell}{R_\ell}
=\sum_{(h,hz)\ {\rm on\ path\ }\ell}
\log\frac{p(z|h)}{r(z|h)}.
\]
Averaging over leaves proves (A21.5). All quantities in the right side of (A21.4) are nonnegative. QED.

Thus, if \(\rho\preceq q^{-1}\beta\), all predictive classical divergences and input-instrument DPI losses, over an arbitrarily deep compatible tree, satisfy
\[
\boxed{
\sum_hP_h(c_h+\lambda_h)
+\sum_\ell P_\ell D(\rho_\ell\Vert\beta_\ell)
\le\log(1/q).
}
\tag{A21.6}
\]
The cost has no factor equal to the number of deletion levels.

### Countable stopped histories and a chosen terminal readout

For any countable terminal instrument \(\{\mathcal M_\ell\}\) which is trace preserving on the two states, the flagged output identity and DPI directly imply
\[
\boxed{
D(P\Vert R)+\sum_\ell P_\ell D(\rho_\ell\Vert\beta_\ell)
\le D(\rho\Vert\beta).
}
\tag{A21.7}
\]
This follows by finite coarse graining of the flag, lower semicontinuity, and monotone refinement. The actual stopped pair-deletion procedure has probability one of termination for both states: at every retained singlet length, its coarse success probability is the state-independent
\[
\pi_k=\frac{k+2}{4(k-1)}\ge\frac14.
\]
Finite truncations retain the unresolved branch; it cannot be dropped by postselection. Formula (A21.7), and the inequality for nonnegative cumulative losses along finite truncations, therefore apply. An exact infinite-tree equality is not needed or asserted without checking the limiting remainder.

For arbitrary leaf-dependent channels \(\mathcal L_\ell\), including the actual complete physical \(K_{k(\ell),p}\) or its full complement, one also has
\[
D(P\Vert R)+\sum_\ell P_\ell
D(\mathcal L_\ell\rho_\ell\Vert\mathcal L_\ell\beta_\ell)
\le D(\rho\Vert\beta).
\tag{A21.8}
\]
The channel may act with the identity on an untouched full reference.

**Important scope.** This bounds one compatible input tree and any chosen terminal readout. It does not allow summing the actual \(K_{k,p}\) divergence losses at every intermediate cut. In general
\[
K_{k-2,p}\circ\mathcal M_h
\]
is not known to be a postprocessing of \(K_{k,p}\). The previous polar-isometry/noise-covariance obstruction therefore remains. Also, the transported center \(\beta_h\) is not automatically a local optimizer on its new length.

### Uniform control of every rare history, without a depth factor

There is a stronger domination statement than the averaged relative-entropy budget. Suppose
\(\rho\preceq2^L\beta\). Complete positivity of the root-to-prefix map gives
\[
P_h\rho_h\preceq2^LR_h\beta_h,
\qquad
D_{\max}(\rho_h\Vert\beta_h)
\le L+\log(R_h/P_h).
\tag{A21.8a}
\]
Define the largest conditional domination cost encountered along a trajectory,
\[
Z=\sup_{h\ {\rm visited}}D_{\max}(\rho_h\Vert\beta_h).
\]
For every \(t>0\),
\[
\boxed{
\Pr_\rho\{Z>L+t\}\le2^{-t},
\qquad
\mathbb E_\rho Z\le L+\log_2e.
}
\tag{A21.8b}
\]
The bounds are independent of the number of tree levels.

**Proof.** Consider the first prefixes at which
\(D_{\max}(\rho_h\Vert\beta_h)>L+t\). They form a prefix-free antichain \(\mathscr A_t\). By (A21.8a), every such node satisfies \(P_h<2^{-t}R_h\). The probability of hitting this antichain is therefore
\[
\sum_{h\in\mathscr A_t}P_h
\le2^{-t}\sum_{h\in\mathscr A_t}R_h
\le2^{-t}.
\]
This argument works directly for a countable antichain, or by monotone limits of finite truncations; it does not assume a commutative quantum likelihood-ratio operator. Integrating the tail,
\[
\mathbb E(Z-L)_+
=\int_0^\infty\Pr\{Z>L+t\}\,dt
\le\int_0^\infty2^{-t}\,dt=\frac1{\ln2}.
\]
QED.

For any \(\gamma\in(0,1)\) this also gives the fractional exponential-moment bound
\[
\mathbb E_\rho\,2^{\gamma(Z-L)_+}
\le\frac1{1-\gamma}.
\tag{A21.8c}
\]
Indeed, integrate the tail against
\(\gamma\ln2\,2^{\gamma t}\).
Thus a whole-trajectory logarithmic support bound can replace a union bound over independently treated rare histories. This controls domination, not score optimality or repeated noisy-channel defects.

If \(\rho\) and \(\beta\) have exactly the same marginal on the subsystem acted on by every instrument, then \(P_h=R_h\) at every prefix. In that special case (A21.8a) gives the deterministic \(Z\le L\). Arbitrary untouched quantum memory may still differ.

## A21.2. A correlated soft lift retains full quantum memory

Let \(\rho_{QA}\) be arbitrary, with marginal \(\rho_A\), and let \(\alpha_A\) be an exact local optimizer for \(t_K\). Define
\[
\widehat\beta_{QA}
=(1-q)\rho_Q\otimes\alpha_A+q\rho_{QA},
\qquad 0<q<1.
\tag{A21.9}
\]
Its marginals are \(\widehat\beta_Q=\rho_Q\) and
\(\widehat\beta_A=(1-q)\alpha_A+q\rho_A\).

**Theorem A21.2 (low-correlation dominating lift).**
\[
\boxed{
\begin{aligned}
D_{\max}(\rho_{QA}\Vert\widehat\beta_{QA})&\le\log(1/q),\\
\delta_K(\widehat\beta_A)&\le q\delta_K(\rho_A)+3h_2(q),\\
I(Q:A)_{\widehat\beta}&\le qI(Q:A)_\rho\le2q\log\dim A.
\end{aligned}}
\tag{A21.10}
\]

**Proof.** The first inequality follows from positivity of the first summand in (A21.9) and operator monotonicity of logarithm. The second is the previously proved binary Holevo mixing identity applied to the marginal. For the third, joint convexity of relative entropy and the common \(Q\) marginal give
\[
\begin{aligned}
I(Q:A)_{\widehat\beta}
&=D\bigl(\widehat\beta_{QA}\Vert
\rho_Q\otimes[(1-q)\alpha+q\rho_A]\bigr)\\
&\le(1-q)D(\rho_Q\otimes\alpha\Vert\rho_Q\otimes\alpha)
+qD(\rho_{QA}\Vert\rho_Q\otimes\rho_A)\\
&=qI(Q:A)_\rho.
\end{aligned}
\]
Finally \(I(Q:A)\le2S(A)\le2\log\dim A\). QED.

For \(A=A_N\), \(q=(N+1)^{-3}\), this gives logarithmic domination of the complete quantum-memory state, an \(O(N^{-2})\) local marginal deficit, and \(I(Q:A)_{\widehat\beta}=O(N^{-2})\). Unlike a product center \(\rho_Q\otimes\widehat\beta_A\), it does not charge an extensive initial \(I(Q:A)_\rho\) to (A21.6).

This is a lawful analytical comparison state, not an allowed free creation of correlation in the operational protocol. Its small correlation does not justify replacing it by a product under relative entropy tested on \(\rho\). The next theorem proves the obstruction in the actual singlet setting.

## A21.3. Exact optimizing marginals do not make product refactorization cheap

Let \(\alpha_n=\sum_i\lambda_i|i\rangle\langle i|\) be any exact local optimizer at physical noise \(p\). Copy this same eigenbasis into the second, identically embedded copy of \(A_n\), and choose the Schmidt purification
\[
|\psi_{\alpha}\rangle
=\sum_i\sqrt{\lambda_i}|i\rangle_{A_1}|i\rangle_{A_2},
\qquad
\tau=|\psi_{\alpha}\rangle\langle\psi_{\alpha}|.
\tag{A21.11}
\]
Both physical marginals are exactly \(\alpha_n\); no conjugate-state covariance or noise covariance is needed. Both factors are embedded in their actual complete singlet spaces. Put
\[
\beta=(1-q)\alpha_n\otimes\alpha_n+q\tau,
\qquad q=(n+1)^{-3}.
\tag{A21.12}
\]
Thus \(\tau_1=\tau_2=\alpha_n\) on the two actual copies.

**Theorem A21.3.** The comparator has EXACT locally optimizing marginals and
\[
\boxed{
\begin{aligned}
\beta_1=\beta_2&=\alpha_n,\\
I(A_1:A_2)_\beta&\le2qS(\alpha_n)\le2qn,\\
D_{\max}(\tau\Vert\beta)&\le3\log(n+1),\\
|t_{K\otimes K}(\beta)-2a_n|&\le6qn.
\end{aligned}}
\tag{A21.13}
\]
Nevertheless its product-refactorization cross term is bounded below by
\[
\boxed{
\operatorname{Tr}\tau
\left[\log\beta-\log(\alpha_n\otimes\alpha_n)\right]
\ge2S(\alpha_n)-3\log(n+1).
}
\tag{A21.14}
\]

**Proof.** Both mixture components have the same marginals \(\alpha_n\). Therefore
\[
\begin{aligned}
I(A_1:A_2)_\beta
&=D(\beta\Vert\alpha_n\otimes\alpha_n)\\
&\le qD(\tau\Vert\alpha_n\otimes\alpha_n)
=2qS(\alpha_n),
\end{aligned}
\]
by convexity in the first relative-entropy argument. Domination gives the third line in (A21.13). At the actual product channel,
\[
t_{12}(\beta)-2a_n
=I(A_1:A_2)_\beta-2I(B_1:B_2)_\beta+2I(E_1:E_2)_\beta.
\]
Both output mutual informations are between zero and the input mutual information, by local data processing, so this signed quantity lies between \(-I(A_1:A_2)_\beta\) and \(3I(A_1:A_2)_\beta\). This proves the fourth line. All \(E_i\) are whole true complements.

On the containing positive support,
\[
\begin{aligned}
&\operatorname{Tr}\tau
[\log\beta-\log(\alpha_n\otimes\alpha_n)]\\
&\qquad=D(\tau\Vert\alpha_n\otimes\alpha_n)-D(\tau\Vert\beta)\\
&\qquad=2S(\alpha_n)-D(\tau\Vert\beta)
\ge2S(\alpha_n)-\log(1/q).
\end{aligned}
\]
No triangle inequality for relative entropy has been used. QED.

### Explicit linear actual-noise range

For every fixed \(0<p\le1/1024\) and \(n=4m\), the inherited elementary four-spin construction gives
\[
a_n(p)\ge\frac{57n}{256}.
\tag{A21.15}
\]
For completeness: the uniform state \(\omega_4=I_{A_4}/2\) has \(S(\omega_4)=1\); random-unitary noise implies \(S(B)\ge1\), and dephasing the full actual Pauli environment implies
\[
S(E)\le4[h_2(p)+p\log3].
\]
Hence \(t(\omega_4)\ge1-8[h_2(p)+p\log3]>57/64\) for the stated range, because
\[
h_2(p)+p\log3\le
\frac{\log_2(3072)+\log_2e}{1024}<\frac{14}{1024}.
\]
Tensor \(m\) such physical singlet inputs to obtain (A21.15).

Since \(t_K(\alpha_n)\le S(\alpha_n)\), (A21.14) is at least
\[
\frac{57n}{128}-3\log(n+1).
\]
For \(n\ge256\), \(\log(n+1)/n\) is decreasing and \(\log257<9\). Thus
\[
3\log(n+1)\le\frac{27n}{256},
\]
and therefore
\[
\boxed{
\operatorname{Tr}\tau
[\log\beta-\log(\alpha_n\otimes\alpha_n)]
\ge\frac{87n}{256}\ge\frac n4
}
\tag{A21.16}
\]
for all \(n\ge256\), \(4\mid n\), and every fixed \(0<p\le1/1024\).

At the same time \(I(A_1:A_2)_\beta\le2n/(n+1)^3\) and
\(|t_{12}(\beta)-2a_n|\le6n/(n+1)^3\). This is an all-block actual-domain obstruction, not a numerical optimizer guess.

**Quantifier boundary.** The TEST \(\tau\) is a pure jointly entangled input, whose joint score is zero. Since \(b_n\ge2a_n\), its joint deficit is extensive in this range. The comparator \(\beta\) is within \(O(n^{-2})\) of the PRODUCT benchmark \(2a_n\), but its gap to \(b_n\) can still contain the unknown \(G_n\). Thus the theorem refutes cheap refactorization on arbitrary dominated tests, even with exact optimizing marginals; it does not refute a theorem restricted to actual joint near optimizers.

## A21.4. A whole deletion tree retains one endpoint reoptimization deficit

The existing one-step formula can be applied without reoptimizing independently at every length. Start from one exact optimizer \(\alpha_N\), run the actual compatible stopped-deletion procedure down to length \(n\), and let \(\rho_{k,H}\) be its legal conditional input at length \(k\). Write
\[
\begin{aligned}
C_k^L&=\mathbb E\bigl[t_k(\rho_{k,H})
-\mathbb E(t_{k-2}(\rho_{k-2,H'})\mid H)\bigr],\\
D_{n|N}^L&=a_n-\mathbb E\,t_n(\rho_{n,H})\ge0.
\end{aligned}
\]
Scalar conditional expectation telescoping, not any noise covariance, gives
\[
\boxed{
a_N-a_n=\sum_{\substack{k=n+2\\k\ {\rm even}}}^{N}C_k^L-D_{n|N}^L.
}
\tag{A21.17}
\]
Start separately from one exact joint optimizer on \(A_N\otimes A_N\), with the actual two-block deletion tree. Define \(C_k^J\) and \(D_{n|N}^J\) in the same way. Then
\[
b_N-b_n=\sum_kC_k^J-D_{n|N}^J.
\]
The local and joint averaged actual costs have respectively one and two copies of the state-independent background:
\[
C_k^L=\kappa_{k,p}-\mathcal F^L_{k|N},\qquad
C_k^J=2\kappa_{k,p}-\mathcal F^J_{k|N}.
\]
Their scalar backgrounds therefore cancel in \(C_k^J-2C_k^L\). Thus
\[
\boxed{
G_N-G_n
=\sum_k\bigl[2\mathcal F^L_{k|N}-\mathcal F^J_{k|N}\bigr]
+2D_{n|N}^L-D_{n|N}^J.
}
\tag{A21.18}
\]
The credits here are evaluated on the ONE-root conditional families and need not equal the credits of separately reoptimized inputs at length \(k\).

This avoids paying a separately introduced reoptimization error at every intermediate length. It does not bound the remaining endpoint deficit \(D_{n|N}^L\), which can be extensive under the current hypotheses. The one-root input-relative-entropy budget (A21.6) and transported correlated lift do not automatically control this endpoint SCORE deficit.

Consequently, a sufficient new physical bridge would control
\[
\sum_{k=n+2}^{2n}
[2\mathcal F^L_{k|2n}-\mathcal F^J_{k|2n}]
+2D_{n|2n}^L-D_{n|2n}^J
\]
by a dyadically summable \(r_n\), using the actual kernel and a lawful external local reoptimization comparison. Equations (A21.17)-(A21.18) are exact bookkeeping, not such a bound.

## A21.5. External score deficits transfer in the comparator's own path measure

This lemma addresses external reoptimization directly and avoids requiring nearoptimality on every history. Let one compatible stopped input tree act on rho and beta, with root rho<=q^{-1}beta, 0<q<=1. At each terminal history h let P_h,R_h be the two path probabilities and rho_h,beta_h the normalized states. Let K_h be any declared legal terminal actual channel and a_h its maximum score on that legal domain. Set
\[
 d_h(x)=a_h-t_{K_h}(x)\ge0.
\]
The two terminal families may have arbitrarily nonuniform pathwise deficits. Root domination implies
\[
 \beta_h\ge q_h\rho_h,\qquad q_h=qP_h/R_h\le1
\]
whenever P_h>0. Write beta_h=q_h rho_h+(1-q_h)eta_h. For any binary mixture, the exact score correction is
\[
 t_K(\beta)-q_h t_K(\rho)-(1-q_h)t_K(\eta)
 =2\chi_B-2\chi_E-\chi_A\le\chi_A\le h_2(q_h),
\]
because input-to-output data processing gives chi_B<=chi_A and chi_E>=0. Since t_K(eta)<=a_h, this yields
\[
 q_h d_h(\rho_h)\le d_h(\beta_h)+h_2(q_h).
\tag{A21.19}
\]
Multiply by P_h/q_h=R_h/q and sum. Include histories with P_h=0 by setting q_h=0; their nonnegative comparator deficits only enlarge the right side. Both terminal probability measures have total mass one, and sum_h R_h q_h=q. Jensen's inequality for binary entropy therefore proves
\[
 \boxed{
 \mathbb E_P d_h(\rho_h)
 \le q^{-1}\mathbb E_R d_h(\beta_h)+q^{-1}h_2(q)
 \le q^{-1}\mathbb E_R d_h(\beta_h)+\log_2(1/q)+\log_2e.
 }
\tag{A21.20}
\]
The final scalar bound follows from -(1-q)ln(1-q)<=q. Finite unresolved branches can be retained; for almost surely stopped countable histories the nonnegative sums and entropy concavity pass by finite coarse graining. The bound is independent of the tree depth and of the number of possible histories. It retains the full reference and applies to the actual terminal channels. No marginal nearoptimality assumption is made.

For comparison, if every terminal beta_h is an EXACT optimizer and rho_h is supported on its support, face stationarity improves the bound to the Umegaki budget itself. Indeed exact entropy expansion gives
\[
 d_h(\rho_h)=2D(K_h\rho_h\|K_h\beta_h)
 -D(\rho_h\|\beta_h)-2D(K_h^c\rho_h\|K_h^c\beta_h)
 \le D(\rho_h\|\beta_h),
\tag{A21.21}
\]
where data processing supplies the last inequality. Hence the average terminal deficit is at most D(rho||beta). This statement requires exact optimality only at the terminal cut, not on every intermediate branch. It uses ordinary DPI once for the actual terminal readout, not a false changing-length channel-prefix telescope.

### The precise remaining physical bridge

Equation (A21.20) shows what is still needed for the local terminal term in (A21.18). One must construct a SINGLE compatible comparator beta for the actual root optimizer/deletion tree such that
\[
 \rho_N\le q_n^{-1}\beta_N,\qquad
 q_n^{-1}\mathbb E_{R}\bigl[a_n-t_n(\beta_{n,H})\bigr]
 +\log_2(1/q_n)=o(n)
\tag{A21.22}
\]
with an explicit dyadically summable rate. A polynomial q_n is sufficient only if the comparator's own weighted terminal deficit is correspondingly smaller than q_n n. Root nearoptimality and a small whole-tree divergence budget do not establish (A21.22). If this comparator bridge holds, the remaining physical gain estimate is precisely the signed local/joint actual-credit comparison in (A21.18), with the terminal local regret now quantitatively paid. It cannot be replaced by bounds on arbitrary unconditioned marginal leakage.

The factor q^{-1} cannot in general be removed. On the actual low-noise complete singlets with a_n>=57n/256, choose an eigenvector state rho of an exact optimizer alpha_n. Then t(rho)=0 and beta=(1-q)alpha_n+q rho obeys
\[
 q a_n-h_2(q)\le a_n-t(\beta)\le q a_n+3h_2(q),\qquad
 \rho\le q^{-1}\beta.
\tag{A21.23}
\]
Thus q=(n+1)^{-3} gives a summably nearoptimal comparator, logarithmic domination cost, but an extensive test deficit. Multiplying the comparator deficit by q^{-1} is of the correct order. As in A21.3, this TEST is far from an optimizer. The example does not disprove (A21.22) for the actual conditional descendants of a globally nearoptimal root. It does disprove a generic attempt to infer that bridge merely from nearoptimality of soft centers, support domination, and exact first/second variation at the original optimizer.

## A21.6. Final status and the precise surviving burden

Positive: a compatible entire input tree can amortize support/comparison divergences once, even while retaining full quantum memory through a correlated soft lift; its local marginal remains almost optimal. Independent recentering at every deletion level is unnecessary for this purpose. A one-root score ledger keeps only a terminal optimization deficit.

Negative: almost product comparators with exact optimizing local marginals may have a linear refactorization cross term on dominated tests. The actual singlet theorem (A21.16) rules out removing that term from an individual-test comparison.

OPEN: establish the weighted compatible-comparator bridge (A21.22) and control the signed actual noise credits on the joint-nearoptimal reachable family. The new regret-transfer lemma pays the external local deficit if that physical bridge is supplied, without assuming nearoptimality of every history. Neither the generic tree budget nor low comparator correlation supplies it automatically.
