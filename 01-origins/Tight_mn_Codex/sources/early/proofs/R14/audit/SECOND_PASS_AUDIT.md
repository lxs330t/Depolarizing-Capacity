# D independent second-pass audit

Audit date: 2026-10-20. This note checks the frozen A/B/C/root proofs against the actual complete-singlet model and records the remaining quantifier gap. Agreement of branches is not treated as a proof. The derivations below give the independently checked reasons. No final tight capacity or effective fixed-density converse has been proved.

All logarithms are base two. The tilted score is
\[
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),
\]
with a purification of the complete input and the genuine full complement. The joint domain throughout is \(A_n\otimes A_n\), except where a lawful subspace of one \(A_n\) is explicitly embedded.

## D11. Root transport and continuous-weight audit

### D11.1 Entropy of a difference, rather than total variation

For a coupling of random-unitary errors \(P,Q\), write \(D=QP^\dagger\) modulo a scalar phase. The two channels with the classical mark \(D\) retained at Bob are related by the controlled unitary \(\sum_d|d\rangle\langle d|\otimes d\). Their coherent informations are identical. Each loss on forgetting the classical mark lies in \([0,H(D)]\), since it is \(I(R:D|B)\). Their difference is bounded by the length of that interval, not twice its length. Consequently
\[
|I_c(\tau,\Phi_\mu\otimes L)-I_c(\tau,\Phi_\nu\otimes L)|\le H(D),
\quad |t_{\Phi_\mu\otimes L}-t_{\Phi_\nu\otimes L}|\le2H(D).
\tag{D31}
\]
The controlled unitary acts only on the changed receiver output and its mark. An arbitrary spectator channel, arbitrary input correlations with it, and the whole purifying reference are untouched. Independent use of the coupling for \(m\) channel uses gives mark entropy \(mH(D)\); optimization followed by the regularized coherent-information formula therefore gives
\[
|Q(\Phi_\mu)-Q(\Phi_\nu)|\le H(D).
\tag{D32}
\]
The input embedding must be the same on both sides. The two capacities in this comparison may both remain unknown.

For two count distributions and a coupling of their counts \(K,J\), the nested-support Pauli coupling has difference weight \(M=|K-J|\). Its entropy obeys
\[
H(D)\le H(M)+\mathbb E\log\left[\binom nM3^M\right].
\]
If \(\mu=\mathbb E M\), comparison with the geometric distribution of mean \(\mu\) and concavity yield
\[
H(D)\le F_n(\mu):=(\mu+1)\log(\mu+1)-\mu\log\mu
+\mu\log(3en/\mu).
\tag{D33}
\]
At zero take the continuous value. The derivative is
\(F_n'(\mu)=\log[3n(\mu+1)/\mu^2]>0\) for \(0<\mu\le n\). Minimizing the mean count displacement is thus valid. This proves the root's R6, including its spectator and regularized-capacity scopes.

### D11.2 Exact Stein constant and the Gaussian count approximation

The imported classical statement is the solution bound \(\|f_h''\|_\infty\le2\) for a 1-Lipschitz normal Stein test function, as stated in Ross, arXiv:1109.1880, Lemma 2.5(2), printed page 9. That source was independently opened and the exact lemma inspected. Its separate fourth-moment theorem is not used as the following third-moment bound.

Put \(\sigma^2=np(1-p)\), \(\xi_i=(X_i-p)/\sigma\), \(W=\sum_i\xi_i\), and \(W_i=W-\xi_i\), for independent Bernoulli variables. Independence, centering, and the Taylor bound with \(\|f''\|\le2\) give
\[
\left|\mathbb EWf(W)-\sum_i\mathbb E\xi_i^2\,\mathbb Ef'(W_i)\right|
\le\sum_i\mathbb E|\xi_i|^3.
\]
Since \(\sum_i\mathbb E\xi_i^2=1\),
\[
\left|\mathbb Ef'(W)-\sum_i\mathbb E\xi_i^2\,\mathbb Ef'(W_i)\right|
\le2\sum_i(\mathbb E\xi_i^2)(\mathbb E|\xi_i|)
\le2\sum_i\mathbb E|\xi_i|^3.
\]
The last inequality follows from the two moment bounds
\((\mathbb E|X|^2)\le(\mathbb E|X|^3)^{2/3}\) and
\(\mathbb E|X|\le(\mathbb E|X|^3)^{1/3}\). Thus
\[
W_1(W,Z)\le3\sum_i\mathbb E|\xi_i|^3.
\]
For Bernoulli variables,
\[
\sigma\sum_i\mathbb E|\xi_i|^3=p^2+(1-p)^2.
\]
Therefore, with \(K\sim\mathrm{Bin}(n,p)\),
\[
W_1\bigl(K,np+\sqrt{np(1-p)}Z\bigr)
\le3[p^2+(1-p)^2]\le3.
\tag{D34}
\]
Degenerate endpoints are dealt with directly. Smooth approximation of a Lipschitz test function, or the absolutely-continuous form of the Stein lemma, removes any differentiability issue.

For each fixed full-reference input, shell scores are \(L_n=2\log(3n)\)-Lipschitz on the integer count coordinate. Linear interpolation with constant extension outside \([0,n]\) remains \(L_n\)-Lipschitz. Applying (D34) gives a local flagged-score conversion cost \(3L_n\) and a two-block cost \(6L_n\). These bounds are uniform before optimization, so the optimized gap changes by at most \(12L_n\). Including the original-to-flagged cost gives exactly
\[
|\mathcal G_n-\mathcal G_n^G|\le4H(q)+12L_n
\le28\log(3n).
\tag{D35}
\]
There is a single legal flagged channel behind this Gaussian objective: its finite weights are \(g_j=\mathbb E b_j(Y)\), where \(b_j\) are the endpoint-clipped interpolation hats. In two blocks their product weights give the same local channel tensor squared. This is a continuous representation of the classical error count; no bosonic quantum channel or Gaussian-input extremality theorem has been established.

For the unflagged construction, first clip \(Y\) to \([0,n]\), then round to \(J\). The correct pointwise inequality is
\[
|K-J|\le|K-\operatorname{clip}Y|+1/2\le|K-Y|+1/2.
\]
It would be false to assert \(|J-Y|\le1/2\) outside the interval. The corrected argument proves \(W_1(K,J)\le7/2\) and hence, for \(n\ge4\), the root's R10 with \(2F_n(7/2)\) and \(F_n(7/2)\) respectively. The parent has incorporated this clarification.

### D11.3 Effective tail for Gaussian conversion

The Gaussian gap conversion itself has a smaller accumulated tail than the central-shell conversion. On an actual fusion descent with parent lengths \(L_i\), terminal length in \([N,2N]\), and \(L/2\le m(L)\le3L/4\),
\[
\frac{28\log[3m(L_i)]}{L_i}\le\frac{28\log(3L_i)}{L_i}.
\]
The right side decreases at these lengths. Reverse growth gives \(L_i\ge(4/3)^jN\), \(j\ge1\). Consequently
\[
\boxed{
\sum_i\frac{28\log[3m(L_i)]}{L_i}
\le E_G(N):=\frac{28}{N}
\left[3\log(3N)+12\log(4/3)\right].}
\tag{D36}
\]
Here \(\sum_{j\ge1}(3/4)^j=3\) and \(\sum_{j\ge1}j(3/4)^j=12\). This pays only the conversion. The Gaussian-weighted cross-block optimization is still open.

## D12. Canonical-purification finite candidates: exact coefficients and computation

Let \(|\Psi\rangle=|\sqrt\tau\rangle\rangle\) on \(A_1A_2R_1R_2\), in fixed bases. For a finite pure ensemble of the local state on \(A_iR_i\), write \(J_i\) for its proof-only label, \(v_i\) for the average legal local-input score, and
\[
c_i=I(J_i:R_i|B_i),\qquad h_i=I(J_i:R_i).
\]
Each ensemble component is a full purification of its actual local input. The conditional-entropy chain rules give
\[
S(R_i|B_iJ_i)=S(R_i|B_i)-c_i,
\quad S(R_i|J_i)=S(R_i)-h_i,
\]
and therefore
\[
v_i=-2S(R_i|B_i)-S(R_i)+2c_i+h_i.
\tag{D37}
\]
Writing
\(\Lambda=I(R_1B_1:R_2B_2)-I(B_1:B_2)\), direct expansion gives
\[
S(R_1|B_1)+S(R_2|B_2)-S(R_1R_2|B_1B_2)=\Lambda.
\]
Subtracting (D37) from the full joint score proves the exact identity
\[
\boxed{t_{12}(\tau)-v_1-v_2
=2\Lambda+I(R_1:R_2)-2(c_1+c_2)-h_1-h_2.}
\tag{D38}
\]
The canonical reference marginal is \(\tau^T\), so \(I(R_1:R_2)=I(A_1:A_2)_\tau\). Best actual finite-list members dominate their ensemble averages; the residual inequality has precisely the signs and coefficients in C29. In particular, the coefficient of each \(c_i\) is minus two, not minus one.

Let \(S_{\rm ref}=S(A_1R_1)_\Psi\). Local channel data processing gives
\(\Lambda\le I(A_1R_1:A_2R_2)_\Psi=2S_{\rm ref}\). Moreover
\[
I(A_1:A_2)_\tau
\le I(A_1R_1:A_2)_\Psi
=S(A_1R_1)+S(A_2)-S(R_2)=S_{\rm ref}.
\]
The last equality uses \(S(A_2)=S(R_2)\). Dropping the nonpositive terms in (D38) therefore proves C34 with budget \(4S_{\rm ref}+I(A_1:A_2)\le5S_{\rm ref}\). No assertion makes \(S_{\rm ref}=o(n)\) on all original maximizers.

### Effective columns without rank or eigenvalue decisions

For a local density \(\omega\) of dimension \(D=d_n^2\), a fixed computable unitary \(U\) gives subnormalized columns \(v_j=\sqrt\omega Ue_j\). Their squared norms \(w_j\) sum to one and their outer products sum to \(\omega\). Matrix square root is computable on all positive semidefinite matrices by uniform continuous functional calculus; it does not require choosing eigenvectors.

Given \(\epsilon>0\), approximate every \(w_j\) within \(\epsilon/(4D)\), retaining a column when its rational approximation exceeds \(\epsilon/(2D)\). Every retained column has true weight greater than \(\epsilon/(4D)\); every omitted one has true weight at most \(3\epsilon/(4D)\), so omitted total mass is less than \(\epsilon\). Strict comparisons of the rational approximations are decidable, even if a true weight is zero or on a threshold. The resulting positive lower bound makes every retained normalization effective.

Include one pure legal input in each list, so its maximum score \(u_i\ge0\). Every legal local score is at most \(\log d_n\). If the omitted mass is \(s<\epsilon\),
\[
v_i\le(1-s)u_i+s\log d_n\le u_i+\epsilon\log d_n.
\tag{D39}
\]
Finite interval selection adds only its declared score tolerance. This verifies C35--C37 with no zero-eigenvalue oracle. Exact nearest-integer selection for a general computable real \(np\) is different: it can ask an undecidable equality question. The robust shell choice is to approximate \(np\) rationally within \(1/4\), round that rational, and use \(|k_0-np|\le1\). All effective central-shell bounds should use that version, rather than silently assuming an exact real tie test.

### Why all-ensemble optimization would be circular

If \(\omega>0\), every pure state \(\phi\) can occur in a pure decomposition of \(\omega\). More precisely,
\[
\omega-w|\phi\rangle\langle\phi|\succeq0
\quad\Longleftrightarrow\quad
0\le w\le\frac1{\langle\phi|\omega^{-1}|\phi\rangle}.
\tag{D40}
\]
Conjugate by \(\omega^{-1/2}\) to prove this rank-one criterion, and decompose the remaining positive state. Any local input can be purified in \(A_iR_i\). Thus maximizing over all ensemble components for full-rank \(\omega\) can simply reproduce the unknown local optimizer. The fixed column/Fourier registry avoids that circularity. It does not, by itself, prove that its residual is effectively small.

### C's actual high-rank spectral failure and its exact Fourier repair

For \(\tau=\sum_jp_j|jj\rangle\langle jj|\), choose distinct \(p_j=(d+j)/[(3d^2+d)/2]\). Its canonical local state is \(\sum_jp_j|jj\rangle\langle jj|\); its nonzero eigenvalues are distinct, so its spectral pure ensemble gives only pure local inputs and score zero. A dimension-\(d^2\) Fourier column instead gives, after normalization and partial trace, the local input \(\operatorname{diag}(p_j)\) for every column. The weights are all \(1/d^2\).

Here \(\max p_j<2/d\), so \(H(p)>\log d-1\). Random-unitary entropy concavity and the full error-label entropy yield
\[
t_{K^{\otimes2}}(\tau)\ge H(p)-4nh_4(p_{\rm noise}),
\quad t_K(\operatorname{diag}p)\ge H(p)-2nh_4(p_{\rm noise}).
\]
These are actual complete-singlet inputs. At low positive noise the first is extensive, proving failure of the spectral-only list. When \(H(p)\ge4nh_4(p_{\rm noise})\), the two Fourier local scores sum to at least \(H(p)\), which already dominates the joint score. This validates the repair and its precise scope. It is not a counterexample to F and does not assert that this input is an original joint maximizer.

## D13. Entropy route obstructions in B

### D13.1 One receiver reference loses an extensive amount

For a positive receiver density \(\beta\), define
\[
F_\beta(\tau)=-2\operatorname{Tr}(K\tau)\log\beta
-2S(K^c\tau)-S(\tau).
\]
Its entropy terms have negative coefficients, so it is convex. A pure decomposition shows its maximum is attained on a pure input. For such inputs \(S(Kv)=S(K^cv)\), hence
\[
\max_\tau F_\beta(\tau)=2\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\]
The information-radius identity, also inspected in Schumacher--Westmoreland, arXiv:quant-ph/0004045, equation (52), gives
\[
U(K):=\inf_\beta\max_\tau F_\beta(\tau)=2\chi(K).
\tag{D41}
\]
B's reconstruction of that identity by perturbing an optimal finite ensemble is valid: in the actual \(p>0\) model every receiver output is strictly positive, so the entropy derivative at its average is well defined.

An orthonormal logical ensemble of mean \(\Omega_n\) has average output entropy at least \(\log d_n\) and each pure member has output entropy at most the physical error entropy \(nh_4(p)\). Thus
\[
\chi(K_{n,p})\ge\log d_n-nh_4(p),
\quad U(K_{n,p})-a_n(p)\ge\log d_n-2nh_4(p).
\tag{D42}
\]
The same right side lower-bounds \(a_n(p)\), by testing \(\Omega_n\). For even \(n\ge64\), \(d_n\ge2^n/(n+1)^2\) gives \(\log d_n\ge3n/4\). For \(0<p\le1/128\),
\[
h_4(p)\le p\log(3e/p)<11/128,
\]
using \(e<3\) and \(1152<2^{11}\). Consequently
\[
a_n(p)>37n/64,
\qquad U(K_{n,p})-a_n(p)>37n/64.
\tag{D43}
\]
All inequalities hold uniformly on \([1/256,1/128]\), an actual positive-rate interval. This excludes the particular order of receiver-only linearization and subsequent global maximization as a tight converse. It does not exclude coupled variational certificates preserving the signed entropy structure.

### D13.2 A direct antidegradable anchor cannot pay local reoptimization

At \(q_*=1/4\), the CP map \(X\mapsto(2/3)P_{\rm sym}(X\otimes I)P_{\rm sym}\) is trace preserving and has both marginals \((2/3)X+I\operatorname{Tr}X/6=\mathcal N_{q_*}(X)\). The environment of one marginal retains the other clone, proving antidegradability. The formula is the \(d=2,N=1,M=2\) case of Werner's arXiv:quant-ph/9804001 equation (3.3), but B's direct normalization and marginal calculations suffice.

Antidegradability gives \(I_c\le0\) and therefore \(t\le-S(\tau)\); pure inputs attain zero. If two local anchor inputs are optimal up to total deficit \(\epsilon\), then their input entropies sum to at most \(\epsilon\). For the monotone fresh-noise losses from \(p\) to \(q_*\), the elementary score range \(-3S\le t\le S\) gives local total loss at most \(4\epsilon\). An original joint maximizer of score \(b\) has entropy at least \(b\), so its loss is at least \(b+S(\tau)\ge2b\). The uncorrected excess-loss residual is consequently at least \(2b-4\epsilon\), extensive whenever a positive-rate baseline is available. This proves B28 for this mechanism, not a failure of shorter increments with a valid local reoptimization theorem.

## D14. Actual singlet structure: sharp leakage and the boundary of one-error PPT

### D14.1 Sharp erased-subsystem leakage

For a physical subset of \(k\) qubits, the singlet decomposition gives
\[
A_n\cong\bigoplus_j M_{k,j}\otimes M_{n-k,j}.
\]
After discarding its complement, the retained spin carrier is maximally mixed independently of the reference, conditional on \(j\). Thus
\[
I(R:B_S)\le H(q)+2\sum_jq_j\log m_{k,j}
\le\log\sum_jm_{k,j}^2=\log\operatorname{Cat}_k.
\tag{D44}
\]
The middle bound is exactly the relative-entropy comparison to probabilities proportional to \(m_{k,j}^2\). When \(n\ge2k\), choosing those probabilities, maximally mixed left multiplicities, and pure right multiplicities saturates it. The input rank is \(\sum_jm_{k,j}=\binom{k}{\lfloor k/2\rfloor}\). Therefore linear-size erased subsets can have \(2k-O(\log k)\) leakage on actual exponentially high-rank singlet inputs. A universal sublinear replacement of this particular leakage bound is false.

Erasing the known \(k\) noisy sites and paying the location-label entropy gives
\[
S(\tau)-2\log[\binom nk\operatorname{Cat}_k]
\le t_{\mathcal C_{n,k}}(\tau)\le S(\tau).
\]
The legal local witness \(\Omega_n\) consequently gives residual
\(4\log[\binom nk\operatorname{Cat}_k]\). It is \(O(\log n)\) at \(k=1\), but its normalized limit at \(k/n\to p>0\) is \(4[h_2(p)+2p]\), not zero.

### D14.2 Exact one-error complementary channel

Writing \(U_{ij}=V_n^\dagger\operatorname{SWAP}_{ij}V_n\), rotation invariance gives
\[
V_n^\dagger\sigma_a^{(i)}\sigma_b^{(j)}V_n
=\delta_{ab}(2U_{ij}-I)/3\quad(i\ne j),
\]
and \(\delta_{ab}I\) at \(i=j\). The full complement is \(I_3/3\otimes e_n\), with
\[
(e_nX)_{ii}=\operatorname{Tr}X/n,
\quad(e_nX)_{ij}=[2\operatorname{Tr}(XU_{ij})-\operatorname{Tr}X]/(3n).
\]
The entries are symmetric as linear functionals, even for non-Hermitian \(X\). Thus \(T\circ e_n=e_n\), completely with a reference. Complete positivity of \(e_n\) implies complete copositivity, so every reference/complement output is PPT. Applying the CP map \(\mathcal R\circ T\), whose Choi matrix is \(I-F\), to a PPT state gives \(\rho_{RE}\preceq I_R\otimes\rho_E\). Operator monotonicity of logarithm then gives \(S(R|E)\ge0\), hence \(I_c(\tau,\mathcal C_{n,1})\ge0\). Singular states follow by regularization. The reduction-map implication is consistent with Horodecki--Horodecki, arXiv:quant-ph/9708015, Appendix A.

At \(\Omega_n\), covariance gives the active environment state uniform on the standard site representation and Bob uniform on the total-spin-one sector. Therefore
\[
\max_\tau I(R:E_1)=I(R:E_1)_{\Omega_n}
=\log\frac{(n-1)(n+4)}{3n}.
\tag{D45}
\]
The maximum statement follows because channel mutual information is concave in its input: its Jensen difference is \(\chi_A+\chi_E-\chi_B\ge0\), by \(\chi_B\le\chi_A\); irreducible permutation twirling maps every input to \(\Omega_n\). This independently verifies A35--A38. At \(n=4\), uniqueness of the \((2,2)\) copy inside \(\operatorname{Sym}^2(3,1)\) makes the multiplicity isometry swap-symmetric, so the channel is self-complementary and has \(t=-S\), even across its tensor powers. None of these properties has been proved for positive-density error shells.

### D14.3 A quantitative high-rank NPT obstruction in central shells

This result audits A's second-pass extension and supplies an explicit trace-norm witness. For four qubits and exactly two errors, the total-spin-two sector has input-independent probability
\[
\gamma=10/27.
\tag{D46}
\]
To compute it, test the product of two singlets. A same-pair support occurs with probability \(1/3\), and cannot give total spin two. A cross-pair support occurs with probability \(2/3\), producing two independent uniform triplets. Their spin-two fraction is \(5/9\), giving \(\gamma=(2/3)(5/9)\). The sector effect is scalar because it commutes with the irreducible \((2,2)\) input representation of \(S_4\), so this test computes its probability for every input.

The four-qubit spin-two multiplicity at Bob has dimension one. In this sector the full Stinespring map therefore has the form \(|\Omega_2\rangle\otimes T\), where \(|\Omega_2\rangle\) pairs the two five-dimensional spin carriers and \(T\) embeds the logical qubit entirely in the environment multiplicity. For the logical input \(\Omega_4=I_2/2\), the reference/environment state in that sector is
\[
\gamma\frac{I_5}{5}\otimes|\Phi_2\rangle\langle\Phi_2|
\]
up to an environment isometry. Its reference partial transpose has five negative eigenvalues \(-\gamma/10=-1/27\). Its negative trace mass is \(\gamma/2=5/27\). Distinct total-spin sectors are orthogonal in the complement, so the full four-qubit complementary output has negativity at least that large.

Embed \(A_4\otimes A_{n-4}\) lawfully inside \(A_n\), using the product of the two complete singlet embeddings, and take the high-rank input \(\Omega_4\otimes\Omega_{n-4}\). Purify all of it by \(R_4R_{n-4}\). Project only the genuine error-word environment onto the event \(H\) that exactly two of the \(k\) error sites occur in the first four positions. Its input-independent probability is
\[
\theta_{n,k}=\frac{6\binom{n-4}{k-2}}{\binom nk}.
\tag{D47}
\]
For \(2\le k\le n-2\) it is positive. Conditioned on that event, the complete complementary state factors as the four-qubit two-error output and the \((n-4)\)-qubit \((k-2)\)-error output; all Pauli amplitudes have the same shell weight and factor after normalization.

Let \(\rho\) denote the full reference/environment output and \(\mathcal P\) pinch its environment into success and failure. Pinching contracts the trace norm of a Hermitian matrix, and commutes with reference transpose. The success output has trace \(\theta\), while the failure output has trace \(1-\theta\). For the normalized rest output \(\rho_{\rm rest}\), \(\|\rho_{\rm rest}^{T_R}\|_1\ge1\), regardless of whether it is itself PPT. Thus
\[
\begin{aligned}
\|\rho^{T_R}\|_1
&\ge\|\mathcal P(\rho^{T_R})\|_1\\
&\ge\theta\|\rho_{4}^{T_{R_4}}\|_1
\|\rho_{\rm rest}^{T_{R_{n-4}}}\|_1+(1-\theta)\\
&\ge\theta(1+\gamma)+(1-\theta)=1+\theta\gamma.
\end{aligned}
\]
Consequently its negativity satisfies the rigorous bound
\[
\boxed{\mathcal N(\rho):=\frac{\|\rho^{T_R}\|_1-1}{2}
\ge\frac{5}{27}\theta_{n,k}.}
\tag{D48}
\]
Along \(k/n\to p\in(0,1/4)\), \(\theta_{n,k}\to6p^2(1-p)^2\), so the lower bound tends to \((10/9)p^2(1-p)^2>0\). The lawful input rank is \(2d_{n-4}\), exponential in \(n\); no rank-one or omitted-reference artifact is involved. This rules out extrapolating the one-error PPT-complement theorem to the central shells. It does not refute F, since these states have not been shown to be unpaid original maximizers and NPT is not itself a lower bound on the optimized tilted gap.

## D15. Final audited boundary

The conversion layer is closed with explicit uniform costs, including common-input selection, a fixed-center-shell representation, a classical Gaussian representation, and their accumulated tails. Actual singlet small-shell statements and several route obstructions are now rigorous. Canonical finite local candidates are universal legal constructions and have an exact signed residual identity; the identity is not a useful upper bound until its positive terms are compensated on the relevant maximum class.

The missing fixed-density statement remains an effective bound on that signed residual, or on the equivalent same-shell cross-block optimization, with actual legal local witnesses and an explicit accumulated tail. Neither approximate score equivalence, a fixed-list counterexample, one-error self-complementarity, finite-dimensional certificates, nor uniform qualitative convergence resolves that step.
