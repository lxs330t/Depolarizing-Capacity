# Round 8 A: actual-noise type and spectral witnesses

Date: 2026-10-19. Status: all theorems below are proved research-draft reductions, subject to independent audit. They do **not** prove the all-code defect bound, improve a capacity endpoint, or identify an optimizing code.

## 1. Model and fixed code

Let
\[
\mathcal N(X)=\eta X+(1-\eta)\operatorname{Tr}(X)I_2/2,
\quad \eta=11/15,
\quad w_I=4/5,\quad w_X=w_Y=w_Z=1/15.
\]
Take any isometry \(U:\mathbb C^D\to(\mathbb C^2)^{\otimes L}\), and write \(P=UU^\dagger\), \(\pi_P=P/D\). No symmetry or stabilizer structure is assumed. A complete singlet code is a special case, obtained by imposing the genuine singlet projection constraints on the same \(P\).

The maximally entangled code purification is
\[
|\Phi_P\rangle=D^{-1/2}\sum_{a=1}^D|a\rangle_RU|a\rangle.
\]
With the actual product-Pauli Stinespring isometry, put
\[
\Omega=\Omega_{RE}=\frac1D\sum_{A,B}\sqrt{w_Aw_B}
(U^\dagger B^\dagger A U)^{\mathsf T}\otimes|A\rangle\langle B|,
\quad \Gamma=\Omega_E,
\quad \sigma=I_R/D\otimes\Gamma.
\]
All relative entropies and entropies below use logarithm base 2, except explicitly written natural logarithms. Define
\[
\delta_P=D_{\rm rel}(\Omega\Vert\sigma)=I(R:E),
\quad T_2(P)=\log_2D-2\delta_P.
\]
Every reference Gram and every test below comes from this **same** code projection. Replacing its operator blocks by unrelated scalar moments is not part of the reductions.

## 2. Coarse error-type pinching loses at most the type entropy

Let \(\mathcal T\) be any partition of the Pauli error words, such that the total probability of a cell is input-independent. In the present random-unitary implementation this holds for every partition. For a cell \(t\), let
\[
Q_t=\sum_{A\in t}|A\rangle\langle A|,
\quad p_t=\sum_{A\in t}w_A,
\quad \mathcal P(X)=\sum_tQ_tXQ_t.
\]
The normalized conditional channel has Kraus operators \(\sqrt{w_A/p_t}\,AU\), \(A\in t\). Let its reference/environment state be \(\Omega_t\), with marginal \(\Gamma_t\), and its leakage be \(\delta_t\).

**Theorem 2.1 (exact type decomposition).** For every code and every such partition,
\[
\mathcal P_E(\Omega)=\bigoplus_t p_t\Omega_t,
\qquad
\operatorname{Tr}_E\Omega_t=I_R/D,
\]
\[
\boxed{
\delta_{\rm type}:=I(R:E)_{\mathcal P\Omega}
=\sum_t p_t\delta_t,
\qquad
0\le\delta_P-\delta_{\rm type}\le H(p)\le\log_2|\mathcal T|.
}
\tag{2.1}
\]

**Proof.** Orthogonality of the cells gives the direct sum. The diagonal error blocks equal \(w_AI_R/D\), so tracing the environment in each cell gives \(p_tI_R/D\). Therefore the classical type flag is independent of \(R\), and the direct-sum entropy formula proves the weighted leakage identity.

Data processing gives the lower bound on the loss. Its exact value is
\[
\delta_P-\delta_{\rm type}
=[S(\mathcal P\Omega)-S(\Omega)]
-[S(\mathcal P\Gamma)-S(\Gamma)].
\tag{2.2}
\]
The second bracket is nonnegative. To bound the first by \(H(p)\), copy the cell label coherently into an ancilla \(J\), using \(V=\sum_tQ_t\otimes|t\rangle_J\). The joint state has entropy \(S(\Omega)\), the old-system marginal has entropy \(S(\mathcal P\Omega)\), and the ancilla marginal has entropy \(H(p)\). Subadditivity gives \(S(\mathcal P\Omega)-S(\Omega)\le H(p)\). This proves every displayed bound. \(\square\)

For Pauli weight \(k\),
\[
m_{L,k}=3^k\binom Lk,
\quad p_{L,k}=\binom Lk(1/5)^k(4/5)^{L-k},
\]
and each conditional channel is the **uniform exactly-\(k\)** Pauli channel
\[
\mathcal N_{L,k}(X)=\frac1{m_{L,k}}\sum_{|A|=k}AXA^\dagger.
\tag{2.3}
\]
Thus only \(L+1\) types are needed. This operation retains every within-weight off-diagonal Gram block; complete Pauli-label dephasing would instead erase all leakage.

### 2.1 Bob's legitimate type side information

The channel
\[
\widehat{\mathcal N}(X)=\sum_t p_t\mathcal N_t(X)\otimes|t\rangle\langle t|_J
\tag{2.4}
\]
has the pinched reference/environment state as a true complement. One dilation is obtained by coherently copying the type from the Pauli error basis to Bob's new register. Tracing Bob's flag removes precisely the cross-type Gram coherences. Forgetting \(J\) recovers the original Bob channel.

Consequently
\[
I_c(\pi_P,\widehat{\mathcal N})-I_c(\pi_P,\mathcal N)
=I(R:J|B)\in[0,H(p)].
\tag{2.5}
\]
The encoder has not learned or adapted to the type. The statement concerns decoder side information.

### 2.2 Effect on the optimized two-block defect

For a single physical block of length \(n\), set
\[
\bar f_n(Q)=\sum_kp_{n,k}T_2(\pi_Q,\mathcal N_{n,k}),
\quad \bar b_n=\max_Q\bar f_n(Q),
\]
where the maximization uses the same legal complete-singlet local projections as \(b_n\). Then
\[
0\le\bar f_n(Q)-T_2(\pi_Q,K_n)\le2H(p_n),
\quad 0\le\bar b_n-b_n\le2H(p_n).
\tag{2.6}
\]
For a joint projection on two blocks, pinch the two weights separately. Their laws are independent and input-independent, so
\[
0\le\bar f_n^{(2)}(P)-T_2(\pi_P,K_n^{\otimes2})\le4H(p_n).
\]
Writing
\[
\bar F_n=\max_P\bar f_n^{(2)}(P)-2\bar b_n,
\quad F_n=\max_PT_2(\pi_P,K_n^{\otimes2})-2b_n,
\]
we obtain the uniform all-code comparison
\[
\boxed{|F_n-\bar F_n|\le4H(p_n)\le4\log_2(n+1).}
\tag{2.7}
\]
Here the two error terms are not added: \(F_n-\bar F_n=-u+2v\), with \(0\le u\le4H\), \(0\le v\le2H\), so it lies in \([-4H,4H]\).

## 3. Type witnesses pull back to the actual unpinched environment

For any finite Hermitian \(H\), define
\[
Z_\sigma(H)=\operatorname{Tr}\exp(\ln\sigma+(\ln2)H),
\quad W_{\Omega,\sigma}(H)=\operatorname{Tr}\Omega H-\log_2Z_\sigma(H).
\]
The logarithm on a singular support is interpreted by restriction or positive regularization. The Gibbs variational principle gives \(W(H)\le D_{\rm rel}(\Omega\Vert\sigma)\).

**Theorem 3.1 (pinching-safe witness pullback).** If \(H\) is block diagonal in the type partition, then
\[
\boxed{Z_\sigma(H)\le Z_{\mathcal P\sigma}(H),
\quad W_{\Omega,\sigma}(H)\ge W_{\mathcal P\Omega,\mathcal P\sigma}(H).}
\tag{3.1}
\]

**Proof.** The natural-log Gibbs variational formula and relative-entropy data processing give
\[
\begin{aligned}
\ln Z_\sigma(H)
&=\sup_\rho\{(\ln2)\operatorname{Tr}\rho H-D_{\ln}(\rho\Vert\sigma)\}\\
&\le\sup_\rho\{(\ln2)\operatorname{Tr}(\mathcal P\rho)H
-D_{\ln}(\mathcal P\rho\Vert\mathcal P\sigma)\}\\
&\le\sup_\theta\{(\ln2)\operatorname{Tr}\theta H-D_{\ln}(\theta\Vert\mathcal P\sigma)\}
=\ln Z_{\mathcal P\sigma}(H).
\end{aligned}
\]
Moreover \(\operatorname{Tr}\Omega H=\operatorname{Tr}(\mathcal P\Omega)H\). This proves (3.1), including singular cases by regularization and limits. \(\square\)

Given conditional witnesses \(H_t\), put
\[
z_t=\operatorname{Tr}\exp(\ln\sigma_t+(\ln2)H_t),
\quad \sigma_t=I_R/D\otimes\Gamma_t,
\quad H=\bigoplus_t(H_t-\log_2z_t I).
\tag{3.2}
\]
Then
\[
Z_{\mathcal P\sigma}(H)=\sum_tp_t=1,
\quad
\boxed{W_{\Omega,\sigma}(H)\ge\sum_tp_tW_{\Omega_t,\sigma_t}(H_t).}
\tag{3.3}
\]
Thus a valid conditional witness certificate is a valid actual-noise certificate without an additional pinching penalty. Pinching loss matters when comparing optimal objectives, not when pulling back a lower witness.

## 4. An explicit typical-weight, linear-degree reduction

Let \(\mathcal A_t=\{k:|k-L/5|\le t\}\), \(\epsilon_t=\Pr\{K\notin\mathcal A_t\}\), and
\[
\delta_{\rm ret}=\sum_{k\in\mathcal A_t}p_{L,k}\delta_k.
\]
Since \(0\le\delta_k\le2\log_2D\), Theorem 2.1 gives
\[
\boxed{
0\le\delta_P-\delta_{\rm ret}
\le H(p_L)+2\epsilon_t\log_2D.
}
\tag{4.1}
\]
For completeness, a Chernoff proof gives the concentration bound used here. If \(X\in[0,1]\), differentiation of \(g(s)=\ln\mathbb E e^{sX}\) shows \(g''(s)=\operatorname{Var}_s(X)\le1/4\). Since \(g(0)=0\), \(g'(0)=\mathbb EX\), integration yields \(\mathbb Ee^{s(X-\mathbb EX)}\le e^{s^2/8}\). Independence, Markov's inequality, and minimization at \(s=4t/L\) imply
\[
\Pr\{K-L/5\ge t\}\le e^{-2t^2/L}.
\]
Apply the same argument to \(-K\), and sum the tails:
\[
\epsilon_t\le2e^{-2t^2/L}.
\tag{4.2}
\]
Taking \(t=\sqrt{L\ln(L+1)}\),
\[
\epsilon_t\le\frac2{(L+1)^2},
\quad
\delta_P-\delta_{\rm ret}\le\log_2(L+1)+\frac{4\log_2D}{(L+1)^2}.
\tag{4.3}
\]
Every retained Gram block uses \(U^\dagger B^\dagger A U\) with \(|A|=|B|=k\le L/5+t\). Thus its product has physical Pauli weight at most
\[
\boxed{\min\{L,\,2L/5+2\sqrt{L\ln(L+1)}\}.}
\tag{4.4}
\]
This is a **linear-order**, exponentially large dictionary. It is not a bounded-degree truncation, an efficient classical algorithm, or a Gaussian-channel approximation. It does give an all-input, reference-safe \(O(\log L)\) objective reduction to the stated range of complete compressed Pauli products.

## 5. Support and threshold tests give genuine entropy witnesses

For any projector \(Q\) on the full reference/environment space, let
\(p=\operatorname{Tr}\Omega Q\), \(q=\operatorname{Tr}\sigma Q\). Measurement data processing gives
\[
\boxed{\delta_P\ge d_2(p\Vert q)
=p\log_2\frac pq+(1-p)\log_2\frac{1-p}{1-q}.}
\tag{5.1}
\]
The same holds for every effect \(0\le Q\le I\). For the support projector \(Q=\operatorname{supp}\Omega\), \(p=1\), hence
\[
\boxed{\delta_P\ge-\log_2\operatorname{Tr}(\sigma\operatorname{supp}\Omega).}
\tag{5.2}
\]
For a projection, the Golden--Thompson inequality gives the explicit scalar-witness bound
\[
Z_\sigma(sQ)\le\operatorname{Tr}\sigma2^{sQ}=1-q+q2^s,
\quad W(sQ)\ge sp-\log_2(1-q+q2^s).
\tag{5.3}
\]
The supremum of the right hand side over \(s\in\mathbb R\) is \(d_2(p\Vert q)\). This does **not** assert equality between the binary measurement divergence and the optimal full Gibbs witness in a noncommuting problem. The latter can be larger.

For actual fixed-weight states, use their \(\Omega_k,\Gamma_k\) in (5.1)--(5.3), normalize each conditional witness as in (3.2), and pull it back by Theorem 3.1. The open step is still to estimate the code-dependent type-II probabilities from the complete common-code geometry. Rank bounds alone do not supply the desired estimate.

## 6. Actual depolarizing noise gives a uniform reference spectral floor

The independent replacement expansion contains the all-replacement branch with probability \((1-\eta)^L=(4/15)^L\). Therefore the Bob/reference output obeys the operator inequality
\[
\rho_{RB}=(\operatorname{id}\otimes\mathcal N^{\otimes L})(\Phi_P)
\succeq (4/15)^L\frac{I_R}{D}\otimes\frac{I_B}{2^L}
=\frac{(2/15)^L}{D}I_{RB}.
\tag{6.1}
\]
It is full rank on \(R\otimes B\), dimension \(D2^L\). The genuine dilation is pure, so \(\Gamma\) has exactly the same nonzero spectrum and rank. Consequently
\[
\boxed{
\lambda_{\min}^+(\Gamma)\ge\mu_\Gamma:=\frac{(2/15)^L}{D},
\quad\operatorname{rank}\Gamma=D2^L,
\quad\lambda_{\min}^+(\sigma)\ge\frac{(2/15)^L}{D^2}.
}
\tag{6.2}
\]
The support of \(\sigma\) has dimension \(d=D^22^L\). This floor is a property of the actual product channel; an exactly-\(k\) conditional channel need not have an analogous uniform floor.

## 7. Linear-outcome spectral tests approximate the entire leakage

This theorem removes an extensive *measurement/noncommutativity* loss at a fixed known code. It does not estimate the resulting probabilities uniformly over codes. The likelihood-ratio grouping improvement below was supplied and independently audited by agent D.

Let
\[
J=\left\lceil\log_2D+L\log_2(15/2)\right\rceil+1,
\quad A=2\log_2D.
\tag{7.1}
\]

**Theorem 7.1 (constructive bounded spectral witness).** For every code \(P\), there is an explicitly specified projective measurement \(\{Q_i\}_{i=1}^m\) on \(\operatorname{supp}\sigma\), and a finite Hermitian witness \(H_P\), such that
\[
m\le\lceil A\rceil+2,\qquad
-I\preceq H_P\preceq AI,
\]
\[
\boxed{
\delta_P-\log_2J-4
\le W_{\Omega,\sigma}(H_P)\le\delta_P.
}
\tag{7.2}
\]
In particular there are \(O(L)\) measurement outcomes and an explicit \(O(\log L)\) approximation error, uniformly for every physical code rank and reference.

**Construction and proof.**

1. Partition the positive spectrum of \(\Gamma\) into binary intervals
\((2^{-j-1},2^{-j}]\), using any consistent assignment at endpoints. Equation (6.2) implies at most \(J\) nonempty bins. Write their projections as \(E_j\), and pinch only the environment:
\[
\widehat\Omega=\sum_j(I_R\otimes E_j)\Omega(I_R\otimes E_j).
\]
This pinching fixes \(\sigma\). Hence
\[
D_{\rm rel}(\Omega\Vert\sigma)-D_{\rm rel}(\widehat\Omega\Vert\sigma)
=S(\widehat\Omega)-S(\Omega)\in[0,\log_2J].
\tag{7.3}
\]

2. In each environment-bin block, choose an orthonormal eigenbasis \(v_a\) of \(\widehat\Omega\). Put
\[
p_a=\langle v_a,\widehat\Omega v_a\rangle,
\quad q_a=\langle v_a,\sigma v_a\rangle>0.
\]
These are also the measurement probabilities of \(\Omega\) and \(\sigma\), because all the eigenvectors stay inside the pinching blocks. Within one block, the ratio of the largest and smallest eigenvalues of \(\sigma\) is at most two. Jensen's inequality for \(\ln\) and this ratio give
\[
0\le\log_2q_a-\langle v_a,\log_2\sigma\,v_a\rangle\le1.
\]
Multiplication by \(p_a\), followed by summation, proves
\[
D_{\rm KL}(p_a\Vert q_a)\ge D_{\rm rel}(\widehat\Omega\Vert\sigma)-1.
\tag{7.4}
\]

3. The universal dimension order bound is
\[
\Omega\preceq D I_R\otimes\Gamma=D^2\sigma.
\tag{7.4a}
\]
Indeed, pinch the \(R\) system in any basis, obtaining \(\Omega\preceq D\sum_a|a\rangle\langle a|\otimes\Omega_{aa}\), and use \(\Omega_{aa}\preceq\sum_b\Omega_{bb}=\Gamma\). The environment spectral pinching fixes \(\sigma\), so it preserves \(\widehat\Omega\preceq D^2\sigma\). Every fine likelihood ratio therefore obeys \(r_a=p_a/q_a\le D^2=2^A\). This improvement of the outcome bound was supplied by root. Group the fine basis outcomes by their likelihood ratio: one group contains all \(0\le r_a<1\), and the remaining groups are the factor-two intervals \([2^h,2^{h+1})\), with the upper endpoint convention adjusted only in the last bin. At most \(\lceil A\rceil+2\) groups suffice. Every coarse projection \(Q_i\) is a sum of the fine orthogonal eigenprojections, possibly across different \(j\) blocks. It is still block diagonal under the original pinching, so its probabilities on \(\Omega\) equal those on \(\widehat\Omega\).

The exact classical chain rule under grouping is
\[
D_{\rm KL}(p_a\Vert q_a)-D_{\rm KL}(p_i\Vert q_i)
=\sum_i p_iD_{\rm KL}(p_{a|i}\Vert q_{a|i}).
\tag{7.5}
\]
In a group with \(r_a\ge1\), the fine likelihood ratios vary by at most two. Their \(q\)-weighted average is \(p_i/q_i\), so every conditional likelihood ratio is at most two. Its conditional divergence is at most one bit; all such groups together contribute at most one bit.

For the single low-ratio group \(G\), write \(p_G=\sum_Gp_a\), \(q_G=\sum_Gq_a\). Since every \(r_a<1\),
\[
\begin{aligned}
0&\le\sum_{a\in G}p_a\log_2r_a-p_G\log_2(p_G/q_G)\\
&\le-p_G\log_2(p_G/q_G)
\le\frac{q_G}{e\ln2}\le\frac1{e\ln2}<1.
\end{aligned}
\tag{7.6}
\]
The middle inequality uses \(\max_{0\le x\le1}-x\log_2x=1/(e\ln2)\). If the group is empty or has zero \(p\)-mass, its loss is zero by continuity. Therefore the total grouping loss is less than two bits, and
\[
\boxed{D_{\rm KL}(p_i\Vert q_i)\ge\delta_P-\log_2J-3.}
\tag{7.7}
\]
This grouping does not need a lower bound on the positive eigenvalues of \(\widehat\Omega\), and does not truncate small eigenvalues.

4. Every nonzero coarse projector has \(q_i>0\). Define the finite witness
\[
H_P=\sum_i\log_2\frac{p_i+q_i}{2q_i}\,Q_i.
\tag{7.8}
\]
The measurement is complete on \(\operatorname{supp}\sigma\), so
\[
\operatorname{Tr}\sigma2^{H_P}=\sum_i\frac{p_i+q_i}{2}=1.
\]
Golden--Thompson yields \(Z_\sigma(H_P)\le1\), and
\[
\operatorname{Tr}\Omega H_P
=\sum_i p_i\log_2\frac{p_i+q_i}{2q_i}
\ge D_{\rm KL}(p_i\Vert q_i)-1.
\tag{7.9}
\]
This proves the lower bound in (7.2); the upper bound is the Gibbs variational inequality. Each coefficient in (7.8) is at least \(-1\). Also \(p_i/q_i\le D^2=2^A\), so every coefficient is at most \(\log_2[(2^A+1)/2]\le A\). This proves the operator bounds. \(\square\)

The construction diagonalizes exponentially large, code-dependent operators. A linear number of outcomes is **not** a polynomial-time algorithm, nor a code-independent measurement. The theorem shows that extensive noncommutativity loss is avoidable; it does not solve the code-geometry minimization.

### 7.1 General low-environment-mass extension: no actual-noise floor is essential

It is important not to attribute the whole theorem to a special property of depolarization. Let the actual environment dimension be at most \(d_E\), and let \(0<\epsilon<1\). The same construction works for **any** state with \(\Omega_R=I_R/D\), with an explicit additional tail cost. Collect all eigenvalues of \(\Gamma\) below \(\epsilon/d_E\) into one projection \(E_{\rm tail}\). Its probability is
\[
p_{\rm tail}=\operatorname{Tr}\Gamma E_{\rm tail}\le\epsilon.
\]
Partition the remaining spectrum into binary bins. With the tail as one more block, at most
\[
J_\epsilon=\left\lceil\log_2(d_E/\epsilon)\right\rceil+2
\]
blocks suffice. Pinching has entropy cost at most \(\log_2J_\epsilon\) and fixes \(\sigma\).

For every normalized conditional tail state \(\rho_t\), with environment marginal \(\Gamma_t\),
\[
D_{\rm rel}(\rho_t\Vert I_R/D\otimes\Gamma_t)
=\log_2D-S(R|E)_{\rho_t}\le2\log_2D.
\]
This remains true even when its reference marginal is not \(I_R/D\). Consequently the full tail contribution to relative entropy is at most \(2\epsilon\log_2D\). Keep the tail as one coarse measurement outcome, whose probabilities agree under \(\Omega\) and \(\sigma\), and diagonalize only the bulk pinched blocks as in Theorem 7.1. The fine-measurement loss is at most \(1+2\epsilon\log_2D\). The subsequent likelihood-ratio grouping and smoothing proof is unchanged. Thus
\[
\boxed{
\delta-\log_2J_\epsilon-4-2\epsilon\log_2D
\le W(H)\le\delta,
\qquad m\le\lceil2\log_2D\rceil+2.
}
\tag{7.10}
\]
For the present Kraus environment, \(d_E\le4^L\). Choose \(\epsilon=1/(L+1)\), and use \(D\le2^L\). The error is at most
\[
\log_2\!\left(\left\lceil2L+\log_2(L+1)\right\rceil+2\right)+6.
\]
This direct extension applies to exactly-weight channels, without perturbing the physical channel. It confirms that spectral-test completeness is a **generic entropy-certification tool**. The actual Pauli/singlet geometry must still provide the nontrivial likelihood-ratio or local-comparison bound.

## 8. Exact connection to the all-code defect target

For each legal joint code \(P\subseteq M_{n,0}\otimes M_{n,0}\), apply Theorem 7.1 at \(L=2n\). To use a rank-independent bound, define
\[
J_L^{\max}=\left\lceil L[1+\log_2(15/2)]\right\rceil+1,
\quad e_L=\log_2J_L^{\max}+4,
\]
\[
f_{\rm spec}(P)=\log_2D-2W_{\Omega_P,\sigma_P}(H_P),
\quad F_n^{\rm spec}=\sup_P f_{\rm spec}(P)-2b_n.
\]
Theorem 7.1 gives, uniformly in \(P\),
\[
T_2(P)\le f_{\rm spec}(P)\le T_2(P)+2e_{2n},
\]
hence
\[
\boxed{0\le F_n^{\rm spec}-F_n\le2e_{2n}=O(\log n).}
\tag{8.1}
\]
Thus the all-code target is equivalent, up to this explicit harmless overhead, to bounding the constructive spectral-witness score. In the shared witness formulation it remains to show that the test likelihood ratios and legal local comparison codes compensate so that
\[
2W(H_P)+T_2(Q_1)+T_2(Q_2)\ge\log_2D-h_0(n).
\]
No inequality established here controls the worst-code value of this expression. That remains the central open bridge.

### 8.1 Frozen next interface: central-shell full spectrum

Round 8 C has independently supplied a sharper transport theorem: the actual optimized defect can be compared, with an explicit \(O(\sqrt n)+O(\log n)\) budget, to the exactly-weight channel at \(k_0=\lfloor n/5+1/2\rfloor\). Its proof uses predecessor multiplicities in the uniform Pauli-shell coupling. It does not follow merely from concentration or from Section 2.

Apply Section 7.1 to the **central-shell two-use channel**. Its environment dimension is at most \(m_{n,k_0}^2\le4^{2n}\), and the joint code reference rank satisfies \(D\le2^{2n}\). Hence, with \(\epsilon=1/(2n+1)\), an explicit score certificate still has \(O(\log n)\) error and at most \(\lceil2\log_2D\rceil+2\) outcomes. No positive floor on the central-shell environment spectrum has been assumed.

The remaining target is therefore the **arbitrary-code, central-shell, full-spectrum** comparison. It is not necessary to continue refining a low-degree or central-limit representation before attempting that entropy bound. Root's final frozen target and C's transport note carry the optimized constants; the present A theorem supplies valid full spectral tests on the same code at that interface.

Agent D has separately proved two relevant limitations. First, knowing a global error-type flag and using only low-locality within-type observables can remain completely blind on high-distance high-rank singlet codes, including after positive-score padding. Second, a single support-projector Gibbs witness can lose leakage linearly even on an actual singlet tensor code. Neither limitation applies to the global, multiple-spectral-layer tests in Section 7, or to the complete threshold tests of Round 8 B. They do apply to any proposed replacement of those tests by the stated restricted classes.

## 9. Literature provenance and limitations

- M. Berta, O. Fawzi, M. Tomamichel, *On Variational Expressions for Quantum Relative Entropies*, Lett. Math. Phys. 107, 2239--2265 (2017), arXiv:1512.02615v2. The measured/Gibbs variational distinction and the general variational machinery are existing results. The present work proves its explicit actual-noise, finite-code spectral-floor consequence rather than claiming a new relative-entropy formula. Primary PDF: https://arxiv.org/pdf/1512.02615 .
- M. Berta, F. G. S. L. Brandao, C. Hirche, *On Composite Quantum Hypothesis Testing*, CMP 385, 55--77 (2021), arXiv:1709.07268. Its spectral pinching is an important precedent, but polynomial spectral multiplicity in iid/symmetric settings must not be assumed for an arbitrary code. The geometric bins in Section 7 prove the needed finite-code bound directly. Primary PDF: https://arxiv.org/pdf/1709.07268 .
- Z. Huang and M. M. Wilde, *Accelerated optimization of measured relative entropies*, arXiv:2511.17976. Abstract screened: numerical optimization of measured relative entropy is relevant after fixing a code, but is not a uniform all-code converse. Primary page: https://arxiv.org/abs/2511.17976 .
- Classical bounded-variable concentration and microcanonical/canonical ensemble comparisons motivate Section 4. Its reference-safe entropy claim is established directly above; no local statistical-mechanics ensemble-equivalence theorem is imported as a uniform channel approximation.

No novelty priority is claimed for geometric spectral binning, classical grouping, support tests, or the Gibbs variational principle. The mathematical deliverable is their explicitly quantified use in this actual-noise all-code problem and the exact score comparison (8.1).

## 10. Reproducibility and assumptions

Run `python research_round8/witness/certify_witness_grouping.py`. The standard-library certificate uses exact rational logarithm intervals for 96 classical grouping/smoothing instances, and exact complex-rational Pauli Gram polynomial identities in a one-qubit normalization example. It writes `witness_grouping_certificate.json`. The one-qubit example is a convention/support check, not a singlet-capacity surrogate. The all-block assertions rely on the analytic proofs above.

Precise assumptions:

1. Sections 2--5 require the stated finite random-unitary dilation and a fixed code purification; type probabilities are independent of the input.
2. Section 6 and Theorem 7.1 use the actual product depolarizer with \(\eta=11/15\); any rank \(1\le D\le2^L\) and any code orientation are permitted.
3. Section 7.1 needs only a finite environment of dimension at most \(d_E\), a flat reference of rank \(D\), and the stated tail tolerance. It is generic and must not be presented as a new special singlet entropy inequality.
4. Section 8 specializes only the legal code sets and maxima. It gives no bound on those maxima beyond the explicit approximation error.
5. Every construction is code-dependent. No polynomial computational time, low locality, permutation-invariant optimizer, or independent optimization of different threshold Grams is assumed.
