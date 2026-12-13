# B: true entropy comparisons, parameter control, and two precise route obstructions

**Status.** The final tight rate and target (F) for fixed-density errors remain open. This branch independently verifies the error-weight flag reduction, records its exact optimizer scope, proves a finite fresh-noise conditional-information identity and a uniform parameter modulus, and identifies two rigorously scoped obstructions to otherwise natural entropy proofs. The main new obstruction is an extensive gap for a particular one-Bob-state entropy linearization, on the actual full singlet channel and a whole positive-rate noise interval. The gap does not exclude other variational methods.

No numerical observation is used to prove an all-parameter or all-length statement. Standard entropy facts used below are derived or their relevant application is shown. The local witness residual in Section 7 was independently communicated by C and algebraically checked here. The one-error singlet structure in Section 8 is A's result; this branch checks its entropy implications.

## B1. Definitions and elementary entropy bounds

All logarithms are base two; \(\ln\) denotes the natural logarithm. For an input \(\tau\) with a full purification \(\psi_{RA}\) and a channel \(K:A\to B\),
\[
t_K(\tau)=-2S(R|B)-S(\tau)
=2S(B)-2S(E)-S(\tau)
=S(\tau)-2I(R:E).
\tag{B1}
\]
The equality using \(E\) requires the actual complementary output of a Stinespring isometry. The conditional-entropy expression needs only the \(RB\) state and therefore remains valid when the receiver has a flag or an untouched spectator system.

Araki--Lieb gives \(-S(\tau)\le I_c(\tau,K)\le S(\tau)\). Consequently,
\[
-3S(\tau)\le t_K(\tau)\le S(\tau)\le\log d_A.
\tag{B2}
\]
Pure inputs have score zero. The score is continuous on the compact input state space, so its maximum is attained. No stationary condition is being used as a sufficient global-optimality condition.

## B2. Audit of the common error-weight flag

Let \(\mathcal C_{n,k}\), \(q_k\), and \(\overline K\) be as in the frozen target. The error weight has input-independent law \(q\), since every Pauli Kraus operator obeys \(F_P^\dagger F_P=w_PI\). Tracing the classical output \(Z\) from \(\overline K\) gives the original \(K\).

For the joint state \(\omega_{RBZ}=({\rm id}_R\otimes\overline K)(\psi)\),
\[
\begin{aligned}
t_{\overline K}(\tau)-t_K(\tau)
&=2[S(R|B)-S(R|BZ)]\\
&=2I(R:Z|B).
\end{aligned}
\tag{B3}
\]
Strong subadditivity gives the lower bound zero. Since \(Z\) is classical,
\(S(Z|RB)\ge0\) and \(S(Z|B)\le H(Z)\). Therefore
\[
0\le t_{\overline K}(\tau)-t_K(\tau)
\le2H(q)\le2\log(n+1).
\tag{B4}
\]
There is no physically free flag in the original protocol: (B4) pays for adding it.

The output is the classical direct sum \(\sum_kq_k|k\rangle\langle k|\otimes\omega^k_{RB}\). Applying \(S(\sum q_k|k\rangle\langle k|\otimes\rho_k)=H(q)+\sum q_kS(\rho_k)\) to both \(BZ\) and \(RBZ\) gives
\[
t_{\overline K}(\tau)=\sum_kq_kt_{\mathcal C_{n,k}}(\tau).
\tag{B5}
\]
The same input \(\tau\) occurs in all terms. In two blocks the flag law is \(q\otimes q\), even for an entangled input: the corresponding Kraus effects are \(q_kq_lI\). Thus
\[
0\le t_{\overline K^{\otimes2}}(\tau)-t_{K^{\otimes2}}(\tau)
\le4H(q).
\tag{B6}
\]
Writing \(\overline a_n\) and \(\overline b_n^{(2)}\) for the flagged maxima,
\[
0\le\overline a_n-a_n\le2H(q),\qquad
0\le\overline b_n^{(2)}-b_n^{(2)}\le4H(q).
\]
Both nonnegative errors lie in intervals of the same length after multiplying the local one by two. Hence the optimized gaps satisfy the sharper difference bound
\[
\boxed{|\overline{\mathcal G}_n-\mathcal G_n|\le4H(q),}
\tag{B7}
\]
not an unnecessarily doubled \(8H(q)\).

### B2.1 A complement description, without changing its entropy

In the original Pauli environment, let \(\Pi_k\) project onto the span of labels of weight \(k\). A Stinespring realization of the flagged channel copies only the weight to \(Z\). Its complementary state is
\[
\overline K^c(X)=\sum_k\Pi_kK^c(X)\Pi_k.
\tag{B8}
\]
All coherences between Pauli errors of the same weight are retained. Equation (B3) equivalently says that pinching the genuine environment in these \(n+1\) blocks reduces \(I(R:E)\) by at most \(H(q)\). It does not justify deleting within-weight coherence or permutation multiplicities.

### B2.2 Uniform score proximity does not transfer derivatives or spectral floors

For \(k=0\), \(\mathcal C_{n,0}=\operatorname{Ad}_{V_n}\) is an isometry. If two logical pure states are orthogonal, their Bob outputs under this channel are orthogonal, so their relative entropy is infinite. For every \(p>0\), however, the original Bob outputs satisfy \(K_{n,p}(\sigma)\succeq(2p/3)^nI\) and the same Bob relative entropy is finite. Thus a finite bound such as (B4), or the shell-score bounds below, does not imply a comparable BKM kernel, support, or derivative bound. Original-channel stationary equations must not be assigned to flagged or shell maximizers.

## B3. Shell continuity and the exact size of optimizer transfer

The adjacent-shell coupling was independently found by D/root; the following entropy proof checks the constant and its full-reference scope. Draw a uniform Pauli string \(P\) of weight \(k<n\), a uniform position \(i\) outside its support, and a uniform \(a\in\{x,y,z\}\). Put \(Q=\sigma_a^{(i)}P\) and mark \(C=(i,a)\). Then \(Q\) is uniform at weight \(k+1\): each weight-\(k+1\) string has exactly \(k+1\) preimages, and
\[
N_{n,k}(n-k)3=N_{n,k+1}(k+1).
\tag{B9}
\]
The marginal mark law is uniform on \(3n\) values. The two marked output channels, before and after replacing \(P\) by \(Q\), are related by the receiver-controlled unitary \(\sum_{i,a}|i,a\rangle\langle i,a|\otimes\sigma_a^{(i)}\). Their scores are equal. Forgetting the mark costs a score in \([0,2\log(3n)]\) on either side, by (B3). Subtracting the two costs gives
\[
\boxed{|t_{\mathcal C_{n,k+1}\otimes L}(\tau)
-t_{\mathcal C_{n,k}\otimes L}(\tau)|\le2\log(3n),}
\tag{B10}
\]
for any additional channel \(L\), any correlated input, and a complete purification of that entire input. In particular the constant is independent of the spectator dimension.

Let \(k_0\) be a nearest integer to \(np\), and set
\[
\varepsilon_n(p)=2\log(3n)\left[\sqrt{np(1-p)}+\tfrac12\right].
\tag{B11}
\]
Telescoping (B10), then using \(\mathbb E|K-k_0|\le\sqrt{\operatorname{Var}K}+|np-k_0|\), gives the uniform fixed-input estimates
\[
|t_{\overline K}(\sigma)-t_{\mathcal C_{n,k_0}}(\sigma)|
\le\varepsilon_n(p),
\tag{B12}
\]
\[
|t_{\overline K^{\otimes2}}(\tau)
-t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau)|
\le2\varepsilon_n(p).
\tag{B13}
\]
These bounds are uniform over all inputs before optimization. Consequently local optima differ by at most \(\varepsilon_n\), joint optima by at most \(2\varepsilon_n\), and the two optimized gaps by at most \(4\varepsilon_n\).

There is also a noncircular bound on optimizing separately at each weight. If \(a_{n,k}=\max_\sigma t_{\mathcal C_{n,k}}(\sigma)\), then
\[
0\le\sum_kq_ka_{n,k}-\overline a_n\le2\varepsilon_n(p).
\tag{B14}
\]
Indeed (B10) implies \(a_{n,k}\le a_{n,k_0}+2\log(3n)|k-k_0|\), while a single central-shell optimizer gives \(\overline a_n\ge a_{n,k_0}-\varepsilon_n\). This proves a paid relaxation; without (B10), interchanging the maximization and weighted sum would be unjustified.

An original joint maximizer \(\tau_*\) is not necessarily a central-shell maximizer. Let \(b_{n,k_0}^{(2)}\) denote the latter optimum. Equations (B6) and (B13) give
\[
\begin{aligned}
b_{n,k_0}^{(2)}&\le b_n^{(2)}+4H(q)+2\varepsilon_n,\\
t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau_*)&\ge b_n^{(2)}-2\varepsilon_n.
\end{aligned}
\]
Therefore
\[
\boxed{b_{n,k_0}^{(2)}
-t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau_*)
\le4H(q)+4\varepsilon_n(p).}
\tag{B15}
\]
The right side grows as \(\sqrt n\log n\). It is a small *rate* deficit, not a vanishing absolute deficit. The proof cannot use exact central-shell stationarity on \(\tau_*\), and a theorem requiring absolute \(\epsilon\to0\) nearoptimality would not automatically apply.

## B4. Fresh noise: exact conditional-information loss and a parameter modulus

Write \(\eta_p=1-4p/3\). If \(0\le p<q\le1/4\), set
\[
r=\frac{q-p}{\eta_p}.
\tag{B16}
\]
The visibility identity \(\eta_q=\eta_p(1-4r/3)\) proves
\(\mathcal N_q=\mathcal N_r\circ\mathcal N_p\). Apply an isometry for the fresh \(L\)-qubit channel \(\mathcal N_r^{\otimes L}\) to the receiver's output at \(p\), and call its environment \(F\) and final receiver \(B_q\). Isometric invariance and the conditional entropy chain rule yield
\[
\boxed{t_{K_{L,p}}(\tau)-t_{K_{L,q}}(\tau)
=2I(R:F|B_q)\ge0.}
\tag{B17}
\]
This is an exact finite-increment identity. No differentiability, original input floor, or moving-support derivative is needed.

The sharp elementary upper bound comes from a *classical* full fresh-error flag. Let \(W\) denote the Pauli string of the fresh error, with entropy
\[
H(W)=Lh_4(r),\qquad h_4(r)=h_2(r)+r\log3.
\]
The receiver-controlled inverse Pauli maps the flagged \(RB_qW\) state to the pre-noise \(RB_p\) state tensored with the independent law of \(W\). Hence the flagged score equals the pre-noise score, and
\[
\boxed{0\le t_{K_{L,p}}(\tau)-t_{K_{L,q}}(\tau)
=2I(R:W|B_q)\le2Lh_4(r).}
\tag{B18}
\]
The quantum \(F\) and classical \(W\) extensions need not be identical states; the two conditional informations have the same displayed value because both compute this coherent-information difference. Bounding the quantum quantity merely by \(2S(F)\) would lose an unnecessary factor two.

Maximizing preserves the one-sided bounds. For the local and actual two-block optima,
\[
0\le a_n(p)-a_n(q)\le2nh_4(r),\quad
0\le b_n^{(2)}(p)-b_n^{(2)}(q)\le4nh_4(r).
\tag{B19}
\]
Thus
\[
\boxed{\left|\frac{\mathcal G_n(p)}n-
\frac{\mathcal G_n(q)}n\right|\le4h_4(r).}
\tag{B20}
\]
Again the factor is four rather than eight because both terms subtracted in the gap lie in \([0,4nh_4(r)]\).

For a fixed compact \(I\subset(0,1/4)\), put \(\eta_-=1-4\max I/3\). An explicit modulus is
\[
\omega_I(\delta)=4h_4(\delta/\eta_-),
\tag{B21}
\]
on the relevant parameter range. Here \(\delta/\eta_-<3/4\), where \(h_4\) is increasing. Equation (B21) applies uniformly in block length.

As a qualitative consequence, the inherited pointwise convergence \(\mathcal G_n(p)/n\to0\) is uniform on every such \(I\). To prove this, fix \(\epsilon>0\), choose a finite \(\delta\)-net with \(\omega_I(\delta)<\epsilon/2\), choose a sufficiently large block length for each of the finitely many net points using pointwise convergence, and take their maximum. This argument supplies no known block threshold: the pointwise thresholds are precisely what is missing. It does not give an effective fusion tail or prove computability of the capacity.

## B5. A rigorous obstruction to a direct antidegradable noise anchor

The exact noise-loss identity suggests comparing joint and local losses between \(p\) and a more noisy point \(q\). The following statement shows why the antidegradable endpoint cannot close this particular comparison by itself.

First prove that \(q_*=1/4\) is antidegradable in the convention used here. Let \(F\) be the swap on two qubits and \(P_{\rm sym}=(I+F)/2\). The universal symmetric cloner
\[
\mathcal V(X)=\frac23P_{\rm sym}(X\otimes I)P_{\rm sym}
\tag{B22}
\]
is CP and trace preserving because \(\operatorname{Tr}P_{\rm sym}(X\otimes I)=3\operatorname{Tr}X/2\). Each marginal is
\[
\operatorname{Tr}_2\mathcal V(X)
=\frac23X+\frac16\operatorname{Tr}(X)I
=\mathcal N_{1/4}(X).
\tag{B23}
\]
For example, expand the two symmetrizers and use the four partial traces \(2X,X,X,(\operatorname{Tr}X)I\). Symmetry gives the other marginal. A Stinespring environment retaining the second clone can simulate the first by tracing its remaining system. This proves antidegradability, including after tensor powers and the singlet embedding.

For an antidegradable channel, data processing gives \(I_c(B)\le I_c(E)=-I_c(B)\), so
\[
t_{K_{n,q_*}}(\sigma)\le-S(\sigma),\qquad a_n(q_*)=0.
\tag{B24}
\]
Every exact local score maximizer at \(q_*\) is therefore pure.

For arbitrary local witnesses \(\sigma_1,\sigma_2\), let their total deficit at \(q\) be
\[
\epsilon_q=2a_n(q)-t_{K_{n,q}}(\sigma_1)
-t_{K_{n,q}}(\sigma_2)\ge0.
\]
Define the fresh-noise losses \(L_n(\sigma)=t_{K_{n,p}}(\sigma)-t_{K_{n,q}}(\sigma)\). If \(\tau_p\) is an original joint maximizer at \(p\), then
\[
\boxed{\mathcal G_n(p)\le\mathcal G_n(q)
+L_{2n}(\tau_p)-L_n(\sigma_1)-L_n(\sigma_2)+\epsilon_q.}
\tag{B25}
\]
Indeed the joint optimum at \(q\) upper-bounds \(t_{K_q^{\otimes2}}(\tau_p)\), while the two scores at \(p\) lower-bound \(2a_n(p)\). Subtracting proves (B25). All losses can be written as twice the true fresh-environment conditional information by (B17).

Now take \(q=q_*\). Equation (B24) gives
\(S(\sigma_1)+S(\sigma_2)\le\epsilon_{q_*}\). By (B2), each loss is at most \(4S(\sigma_i)\), so
\[
L_n(\sigma_1)+L_n(\sigma_2)\le4\epsilon_{q_*}.
\tag{B26}
\]
Writing \(b=b_n^{(2)}(p)=t_{K_p^{\otimes2}}(\tau_p)\), (B24) and (B2) also give
\[
L_{2n}(\tau_p)
\ge b+S(\tau_p)\ge2b.
\tag{B27}
\]
Therefore the raw excess-loss term in (B25) obeys
\[
\boxed{L_{2n}(\tau_p)-L_n(\sigma_1)-L_n(\sigma_2)
\ge2b_n^{(2)}(p)-4\epsilon_{q_*}.}
\tag{B28}
\]
On any interval with a certified local baseline \(a_n(p)\ge cn\), one has \(b_n^{(2)}\ge2cn\); the right side is at least \(4cn-4\epsilon_{q_*}\). Thus forcing the local comparison to be optimal at the antidegradable endpoint leaves an extensive residual on actual positive-rate original maximizers. This disproves a small-residual claim for that particular direct anchor mechanism. It does not exclude shorter noise increments with a new reoptimization theorem, a different signed potential, or comparisons that explicitly pay for the local entropy emerging as the noise decreases.

## B6. A particular variational relaxation equals twice Holevo information

This is the branch's main independently derived route obstruction. It concerns the *order of one precise relaxation*, not every variational or Brascamp--Lieb method.

For a fixed positive density \(\beta_B\), relative entropy nonnegativity gives
\(S(K\tau)\le-\operatorname{Tr}(K\tau)\log\beta\). Define
\[
F_\beta(\tau)
=-2\operatorname{Tr}(K\tau)\log\beta
-2S(K^c\tau)-S(\tau),
\quad
U(K)=\inf_{\beta>0,\operatorname{Tr}\beta=1}\max_\tau F_\beta(\tau).
\tag{B29}
\]
Then \(t_K(\tau)\le F_\beta(\tau)\), so \(a(K)\le U(K)\). Moreover,
\[
F_\beta(\tau)=t_K(\tau)+2D(K\tau\Vert\beta).
\tag{B30}
\]
For fixed \(\beta\), the first term of (B29) is linear in \(\tau\), while the two negative entropy terms are convex. Hence \(F_\beta\) is convex. Decompose any input into pure states; convexity shows its score is no larger than the largest pure-component value. For pure \(v\), Bob and environment have equal entropy and the input entropy vanishes, giving
\[
\max_\tau F_\beta(\tau)=2\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\tag{B31}
\]

Let \(\chi(K)\) be the maximum Holevo information over finite input ensembles. Refining mixed ensemble members into pure states cannot decrease the Holevo quantity, by entropy concavity, so pure ensembles suffice. The information-radius formula is
\[
\chi(K)=\inf_\beta\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\tag{B32}
\]
For completeness, one direction follows from the exact identity
\[
\sum_xp_xD(\omega_x\Vert\beta)
=\chi(\{p_x,\omega_x\})+D(\overline\omega\Vert\beta).
\tag{B33}
\]
For the reverse direction, choose an optimal finite ensemble and its average \(\beta_*\). In our physical model every output is positive, so \(\beta_*>0\). Adding any pure output \(\omega\) with weight \(s\) changes its Holevo quantity by
\[
s[D(\omega\Vert\beta_*)-\chi(K)]+o(s).
\]
Optimality forces \(D(\omega\Vert\beta_*)\le\chi(K)\) for every pure output, proving (B32). Existence of an optimal finite ensemble follows from compactness and finite-dimensional Caratheodory reduction of the pair consisting of its average output and average output entropy. For a general channel whose outputs do not fill \(B\), the same argument first works on their joint support; smoothing the reference by an arbitrarily small maximally mixed component then gives the infimum over strictly positive references in (B29).

Combining (B29)--(B32),
\[
\boxed{U(K)=2\chi(K).}
\tag{B34}
\]
Thus optimizing a single Bob cross-entropy reference after globally maximizing the remaining negative entropies produces a classical Holevo-radius bound. It does not preserve the optimized quantum tilted objective.

### B6.1 An extensive gap on the actual full singlet channel, at positive rate

Set \(d=d_n\), \(\Omega_n=I_d/d\), and \(h_4(p)=h_2(p)+p\log3\). The full physical Pauli error law has entropy \(nh_4(p)\).

For each pure input, the Stinespring environment has diagonal equal to that error law. Pinching it in the Pauli basis can only increase entropy, so its entropy, and hence the pure-input Bob entropy, is at most \(nh_4(p)\).

For any orthonormal pure input basis with uniform prior and mean \(\Omega_n\), the average Bob entropy obeys
\[
S(K\Omega_n)\ge S(V_n\Omega_nV_n^\dagger)=\log d_n.
\tag{B35}
\]
This follows directly from entropy concavity and the random-unitary form of the physical noise. The ensemble therefore gives
\[
\chi(K_{n,p})\ge\log d_n-nh_4(p).
\tag{B36}
\]
On the other hand, (B2) gives \(a_n\le\log d_n\). Equations (B34) and (B36) imply
\[
\boxed{U(K_{n,p})-a_n(p)\ge\log d_n-2nh_4(p).}
\tag{B37}
\]
The same expression is a known elementary score lower bound: using (B35) and \(S(K^c\Omega_n)\le nh_4(p)\) in (B1) gives
\[
a_n(p)\ge t_K(\Omega_n)\ge\log d_n-2nh_4(p).
\tag{B38}
\]
We do not claim (B38) as a new capacity lower bound; its use here quantifies the relaxation gap precisely in a positive-rate region.

For all even \(n\ge64\),
\[
\log d_n\ge3n/4.
\tag{B39}
\]
One proof uses \(d_n\ge2^n/(n+1)^2\) and \(\log(n+1)\le n/8\) for \(n\ge64\). At \(64\), \(65<2^8\); the difference \(n/8-\log(n+1)\) is increasing thereafter since \(\ln2>1/2\). An alternative exact-integer Catalan induction is checked in the certificate.

For \(0<p\le1/128\),
\[
h_4(p)\le p\log(3e/p)<11/128.
\tag{B40}
\]
To see the first inequality, use \(-(1-p)\ln(1-p)\le p\). The function \(p\ln(3e/p)\) increases for \(p<3\). At \(p=1/128\), \(e<3\) and \(9\cdot128=1152<2^{11}\) give the strict second bound. Thus
\[
\boxed{
a_n(p)>\frac{37}{64}n,
\qquad
U(K_{n,p})-a_n(p)>\frac{37}{64}n>\frac n2,
\quad n\ge64\ {\rm even},\ 0<p\le1/128.
}
\tag{B41}
\]
In particular, this holds uniformly on the compact interval \([1/256,1/128]\). The comparison involves the actual complete singlet channel, all its physical Pauli weights and multiplicities, and its true maximum. The obstacle is not caused by a low-score trial state, a wrong auxiliary capacity, or one special numerical noise point.

The theorem rules out using the particular \(U\) as an asymptotically tight converse. It does not rule out a variational proof with coupled Bob/environment references, an input-dependent certificate whose validity is checked uniformly, or a trace inequality retaining the original signed structure.

## B7. The exact signed correlation that still has to be paid

For any two channels and any joint input, expanding the three entropies gives
\[
\boxed{
t_{K_1\otimes K_2}(\tau)-t_{K_1}(\tau_1)-t_{K_2}(\tau_2)
=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
}
\tag{B42}
\]
The input mutual information is not a free classical label. The environment mutual information retains all true quantum correlations.

For shell flags, independence and input-independence of their law imply
\[
I(B_1Z_1:B_2Z_2)
=\sum_{k,l}q_kq_l I(B_1:B_2)_{k,l},
\tag{B43}
\]
and the same for the block-diagonal complementary outputs. For example, \(Z_1\) is independent of \(B_2Z_2\), and the \(Z_2\) distribution is unchanged even conditionally on \(B_1Z_1\); conditional mutual-information chain rules then yield (B43). This does not assert that Bob or the environment independently carry all input correlations.

If explicit local reoptimizations give gains \(g_i=t_{K_i}(\sigma_i)-t_{K_i}(\tau_i)\), then the finite comparison is exactly (B42) minus \(g_1+g_2\). This is a useful bookkeeping identity, not a proved small upper bound.

C has a stronger universal finite-list construction. Let \(|\sqrt\tau\rangle\rangle\) be the canonical purification on \(A_1A_2R_1R_2\), split between \(A_1R_1\) and \(A_2R_2\). Choose explicit finite pure ensembles of its two local marginals, pass \(A_i\) through \(K_i\), and select the best actual local input from each list. If \(J_i\) is the proof-only ensemble label, define
\[
c_i=I(J_i:R_i|B_i),\quad h_i=I(J_i:R_i),\quad
\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2).
\tag{B44}
\]
Each list component is purified by its actual \(R_i\). Conditional-entropy expansion gives its average score as
\[
-2S(R_i|B_i)-S(R_i)+2c_i+h_i.
\tag{B45}
\]
The two best members dominate these averages. Subtract (B45) from the joint score and use
\(-S(R_1R_2|B_1B_2)+S(R_1|B_1)+S(R_2|B_2)=\Lambda\). This proves
\[
\boxed{t_{12}(\tau)-u
\le2\Lambda+I(R_1:R_2)-2(c_1+c_2)-h_1-h_2.}
\tag{B46}
\]
Here \(I(R_1:R_2)=I(A_1:A_2)_\tau\), since the reference state is \(\tau^T\). The canonical purification exists universally. What remains open is an effective upper bound on its signed residual for the relevant original maximizers, using a specified explicit ensemble family. Optimizing over all decompositions merely to reproduce the unknown local optimum would not establish a new mechanism.

The quantity \(S(A_1R_1)\) of this canonical purification is reflected entropy. That identification is exact, but no holographic assumption, small reflected-entropy gap, Markov property, or tensor-network typicality is available for arbitrary code inputs here.

## B8. Entropy audit of A's one-error singlet channel

A proves the actual representation identity for \(k=1\): the environment is a spin-one maximally mixed carrier tensored with a site channel \(e\), whose matrix entries obey \(e_{ij}=e_{ji}\) as linear functionals, completely with reference systems. Therefore \(T\circ e=e\), where \(T\) is transpose, and the complementary channel is PPT.

The entropy consequence is elementary and does not assume degradability. For a PPT state \(\rho_{RE}\), the reduction criterion gives
\[
\rho_{RE}\preceq I_R\otimes\rho_E.
\tag{B47}
\]
Indeed the reduction map \(\mathcal R(X)=\operatorname{Tr}(X)I-X\) satisfies that \(\mathcal R\circ T\) is CP: its Choi matrix is \(I-F\succeq0\). Apply this CP map after the positive partial transpose of \(\rho\). Operator monotonicity of logarithm in (B47) gives
\[
\operatorname{Tr}\rho[\log\rho-\log(I_R\otimes\rho_E)]\le0,
\quad S(R|E)\ge0.
\tag{B48}
\]
Singular supports follow by a positive regularization and a limit. For a pure Stinespring extension, \(I_c(R\rangle B)=S(R|E)\), so
\[
I_c(\tau,\mathcal C_{n,1})\ge0
\quad\text{for every input.}
\tag{B49}
\]

Let \(\delta(\tau)=I(R:E)\) be the channel mutual information of this complement. It is concave in the input. One direct proof is to purify an ensemble average as \(\sum_x\sqrt{p_x}|x\rangle_X|x\rangle_Y|\psi_x\rangle_{R_0A}\). Dephasing \(X\) and dropping \(Y\) is a processing of its purifying reference, after which \(I(XR_0:E)=I(X:E)+\sum_xp_xI(R_0:E)_x\ge\sum_xp_xI(R_0:E)_x\). Reference data processing proves concavity. Permutation covariance and irreducibility on \(A_n\) then give \(\delta(\tau)\le\delta(\Omega_n)\).

A's exact multiplicity calculation yields
\[
\delta(\Omega_n)=\log\frac{(n-1)(n+4)}{3n}.
\tag{B50}
\]
This follows from \(m_{n,1}/d_n=3n/(n+4)\), \(S(E_{\Omega})=\log[3(n-1)]\), and \(S(B_{\Omega})=\log[3m_{n,1}]\). Therefore the fixed local witness \(\Omega_n\) gives an all-input two-block comparison
\[
\boxed{t_{\mathcal C_{n,1}^{\otimes2}}(\tau)
\le2t_{\mathcal C_{n,1}}(\Omega_n)
+4\log\frac{(n-1)(n+4)}{3n}.}
\tag{B51}
\]
Proof: the joint score is at most \(S(\tau)\le2\log d_n\), whereas each local witness has score \(\log d_n-2\delta(\Omega_n)\). This is a nontrivial genuine all-block-length comparison with \(O(\log n)\) residual, but it applies to exactly one physical error per block. At fixed positive \(p\), the typical weight is \(k\simeq np\), so (B51) does not close (F).

## B9. What exact nearoptimality gives without an inf--sup swap

There is a useful exact finite identity at an original maximum. It also identifies why stationary equations alone have not bounded C's residual.

Let \(T=K_{n,p}^{\otimes2}\), let \(\tau_*\) be an exact original maximum, and put \(P=\operatorname{supp}\tau_*\). The state \(\tau_*\) is positive on \(P\). For any \(\sigma\) supported in \(P\), its two channel outputs are supported in those of \(\tau_*\): indeed \(\sigma\preceq c\tau_*\) for a finite \(c\), and positivity preserves this inequality. Thus all relative entropies below are finite on the relevant supports.

For \(\Delta=\sigma-\tau_*\), write \(B_*=T(\tau_*)\), \(E_*=T^c(\tau_*)\), \(B_\sigma=T(\sigma)\), and \(E_\sigma=T^c(\sigma)\). Entropy's exact Bregman identity is
\[
S(\rho')-S(\rho)
=-\operatorname{Tr}(\rho'-\rho)\log\rho-D(\rho'\Vert\rho).
\tag{B52}
\]
Apply it to each of the three entropies in \(t=2S(B)-2S(E)-S(A)\). It gives
\[
t_T(\sigma)-t_T(\tau_*)
=\ell_{\tau_*}(\Delta)-2D(B_\sigma\Vert B_*)
+2D(E_\sigma\Vert E_*)+D(\sigma\Vert\tau_*),
\tag{B53}
\]
where the full, true-complement derivative is
\[
\ell_{\tau_*}(\Delta)
=-2\operatorname{Tr}T(\Delta)\log B_*
+2\operatorname{Tr}T^c(\Delta)\log E_*
+\operatorname{Tr}\Delta\log\tau_*.
\tag{B54}
\]
The maximum is an interior point of the state space on \(P\). Both signs of every traceless Hermitian direction on \(P\) are feasible for a sufficiently small step, so \(\ell_{\tau_*}(\Delta)=0\). Consequently
\[
\boxed{
t_T(\tau_*)-t_T(\sigma)
=2D(B_\sigma\Vert B_*)-2D(E_\sigma\Vert E_*)
-D(\sigma\Vert\tau_*)\ge0.
}
\tag{B55}
\]
This retains Umegaki relative entropy and its actual environment. Global maximality proves the nonnegative sign, while the desired comparison needs a small *upper* bound on this same signed defect for a specified lawful product witness \(\sigma=\sigma_1\otimes\sigma_2\).

If such a product witness lies in \(P\), the flagged comparison follows with
\[
t_{\overline K^{\otimes2}}(\tau_*)
-t_{\overline K}(\sigma_1)-t_{\overline K}(\sigma_2)
\le 2D(B_\sigma\Vert B_*)-2D(E_\sigma\Vert E_*)
-D(\sigma\Vert\tau_*)+4H(q).
\tag{B56}
\]
This uses (B4) and (B6), and product additivity of the local scores. C's universal candidate products need not be supported in \(P\). Therefore (B55)--(B56) cannot be imposed on arbitrary members of that list. Rank-deficient maxima cannot be made full rank without paying an explicit score and derivative regularization cost.

The exact defect can also be kept in its finite BKM form. Define
\[
\mathcal T_\rho(X)=\int_0^\infty
(\rho+uI)^{-1}X(\rho+uI)^{-1}\,du,\qquad
\rho_s=(1-s)\tau_*+s\sigma.
\]
Twice differentiating \(\operatorname{Tr}\rho_s\log_2\rho_s\), or integrating its first derivative, gives
\[
D(\sigma\Vert\tau_*)
=\frac1{\ln2}\int_0^1(1-s)
\operatorname{Tr}\Delta\,\mathcal T_{\rho_s}(\Delta)\,ds.
\tag{B57}
\]
The formula extends to a singular endpoint \(\sigma\) by continuity from \(s<1\). Applying it also to the two channel outputs rewrites the right side of (B55) as
\[
\frac1{\ln2}\int_0^1(1-s)\left[
2\operatorname{Tr}\Delta_B\mathcal T_{B_s}(\Delta_B)
-2\operatorname{Tr}\Delta_E\mathcal T_{E_s}(\Delta_E)
-\operatorname{Tr}\Delta\mathcal T_{\rho_s}(\Delta)
\right]ds.
\tag{B58}
\]
No noncommutative defect has been omitted. The integral is nonnegative at an exact global maximum, but its integrand is not asserted to be nonnegative along the whole path, and neither stationarity nor BKM positivity supplies the needed small upper bound.

Equations (B55)--(B58) are a finite certificate interface, not a solution obtained by renaming an optimized gap. To use it one still needs an explicit product witness of controlled support and a new physical inequality that upper-bounds the signed true-channel defect. Alternatively C's universally valid list identity (B46) avoids the support restriction, but still requires a physical upper bound on its actual signed residual. A shell point with the growing absolute deficit in (B15) does not inherit the exact derivative condition (B54).

## B10. Exact boundary of the progress

The positive results are the paid all-input shell reductions, a uniform normalized parameter modulus, the universal explicit-list entropy interface, and genuine small-shell singlet comparisons. The two new negative results are the extensive one-Bob-state dual gap and the direct antidegradable-anchor excess-loss obstruction.

No inequality of the required effectively summable scale has been proved for the signed universal residual (B46), or for a fixed-density central shell at original maximum inputs. The original full-singlet constraints, full reference, and actual weighted quantum errors remain essential in that missing finite comparison. Internal agreement between A/B/C/D is not a replacement for its proof.
