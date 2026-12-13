# Round 14 final independent audit

**Verdict: the stated finite reductions and the three focused route audits pass. The fixed-positive-density main comparison F and the final tight \(\sup m/n\) remain open.**

This audit checks full-reference formulas, actual singlet encodings, total-Pauli probability conventions, selection indices, filter costs, and the distinction between finite algebra certificates and all-parameter proofs. Detailed earlier derivations are in `PROOFS.md` and `SECOND_PASS_AUDIT.md`. The independent reproducible checks are in `certificates/run_audit.py`; they use exact integers and rational numbers and write `certificates/audit_certificate.json`.

## 1. Status ledger

| Claim | Status | Exact scope |
|---|---|---|
| Error-weight flag and optimized-gap conversion | PASS | Full reference, common input, costs \(2H(q)\) locally and \(4H(q)\) for the gap |
| Entropy-of-difference error transport | PASS | Arbitrary random-unitary coupling, same input embedding, arbitrary tensor spectator |
| Common center-shell selection | PASS | All inputs, explicit \(O(\sqrt n\log n)\) error and accumulated tail |
| Classical Gaussian count representation | PASS | All shell quantum kernels retained, \(O(\log n)\) conversion, effective accumulated tail |
| \(U(K)=2\chi(K)\) | PASS | Exactly the stated receiver-only cross-entropy linearization followed by global input maximization |
| \(U-a>37n/64\) at positive rate | PASS | Actual full singlet channel, every even \(n\ge64\), all \(0<p\le1/128\) |
| One-error complementary channel is PPT | PASS | Exact shell \(k=1\), not general \(k\) |
| Positive-density complementary outputs are quantitatively NPT | PASS | Full maximally mixed logical input \(\Omega_n\), actual shell complement and complete reference; explicit witness and PPT-distance lower bound |
| \(\Omega_n\) environment leakage density | PASS | \(I(R:E)_{\Omega_n}=H(w)+O(n-\log d_n)\) for the fixed physical Pauli error law |
| Canonical finite candidate residual | PASS | Exact identity for every input and every matched finite ensemble pair |
| Filtered finite selection implementation | PASS | No zero-eigenvalue test; declared mass and selection errors paid |
| Small corrected residual on all original maximizers | OPEN | This is the unproved physical comparison, not a consequence of legal representation |
| Effective fixed-density same-shell fusion residual | OPEN | No uniform quantitative upper bound yet |
| Final capacity bracket / analytic tight rate | OPEN | None of the finite reductions supplies it |

## 2. B's positive-rate relaxation obstruction

The convention is fixed throughout:
\[
\mathcal N_p=(1-p)\operatorname{id}
+\frac p3(\operatorname{Ad}_X+\operatorname{Ad}_Y+\operatorname{Ad}_Z).
\tag{V1}
\]
Thus \(p\) is total nonidentity error probability and the Bloch visibility is \(1-4p/3\). In particular, the symmetric-cloning anchor is \(p=1/4\), not a parameter imported from another depolarizing convention.

For a positive density \(\beta\), define
\[
F_\beta(\tau)=-2\operatorname{Tr}(K\tau)\log\beta
-2S(K^c\tau)-S(\tau),\qquad
U(K)=\inf_\beta\max_\tau F_\beta(\tau).
\]
Both negative entropy terms are convex, so the maximum can be taken on a pure input. For a pure \(v\), \(S(Kv)=S(K^cv)\), giving
\[
\max_\tau F_\beta(\tau)=2\max_{v\ {\rm pure}}D(Kv\Vert\beta).
\]
The finite-dimensional relative-entropy information radius therefore gives
\[
\boxed{U(K)=2\chi(K).}
\tag{V2}
\]
Here \(\chi\) is the maximum one-use Holevo information; it is not silently identified with a regularized classical capacity. B independently proves the needed radius identity by the exact average-relative-entropy formula and perturbing an optimal finite ensemble. For the actual \(p>0\) channel every receiver output is positive, so the entropy derivative at that ensemble's average is legitimate. The radius identity was also checked in Schumacher--Westmoreland, arXiv:quant-ph/0004045, equation (52).

Set \(d=d_n=\operatorname{Cat}_{n/2}\), and
\(h_4(p)=h_2(p)+p\log3\). A uniform orthonormal logical ensemble has average input \(\Omega_n\), and random-unitary entropy concavity gives average output entropy at least \(\log d\). Each pure member's output entropy equals its environment entropy, which is at most the entropy of the physical Pauli label, \(nh_4(p)\). Consequently
\[
\chi(K_{n,p})\ge\log d-nh_4(p),\qquad a_n(p)\le\log d.
\]
The input \(\Omega_n\) gives the same known elementary lower bound for the tilted optimum. Hence
\[
U(K_{n,p})-a_n(p)\ge\log d-2nh_4(p),
\quad a_n(p)\ge\log d-2nh_4(p).
\tag{V3}
\]
For every even \(n\ge64\), \(\log d_n\ge3n/4\). This can be checked by an exact Catalan induction: \(\operatorname{Cat}_{32}^2>2^{96}\), and the squared successive Catalan ratio is at least eight because
\[
\left[\frac{2(2m+1)}{m+2}\right]^2\ge8
\quad\Longleftrightarrow\quad 2m^2-4m-7\ge0.
\]
At \(m=32+x\) that polynomial is \(2x^2+124x+1913>0\) for every \(x\ge0\).

For \(0<p\le1/128\),
\[
h_4(p)\le p\log(3e/p)<11/128.
\]
The first inequality is \(-(1-p)\ln(1-p)\le p\); monotonicity of \(p\ln(3e/p)\), \(e<3\), and \(9\cdot128=1152<2^{11}\) prove the second. Substitution into (V3) proves the strict uniform inequalities
\[
\boxed{a_n(p)>\frac{37}{64}n,\qquad
U(K_{n,p})-a_n(p)>\frac{37}{64}n.}
\tag{V4}
\]
This is an extensive relaxation gap on actual positive-rate instances, for example on the whole compact interval \([1/256,1/128]\). It is not evidence against every variational method: the order and the isolated receiver reference in \(U\) are essential to the obstruction.

## 3. A's actual high-rank central-shell NPT theorem

### 3.1 The four-qubit physical seed

For four physical spins and exactly two errors, the total-spin-two sector probability is
\(\gamma=10/27\). To see this on a product of two singlets: same-pair supports have probability \(1/3\) and cannot reach total spin two; cross-pair supports have probability \(2/3\), produce two uniform triplets, and have spin-two fraction \(5/9\). Thus \(\gamma=(2/3)(5/9)\). Permutation covariance and the irreducible \((2,2)\) logical input make the sector effect scalar, so this probability holds for every logical input. The audit script independently checks the physical seed by averaging all 54 two-error Pauli words against the exact rational fully symmetric projector.

Bob's spin-two multiplicity is one-dimensional. The full Stinespring map in that sector is consequently a five-dimensional singlet carrier times an isometry of the entire logical qubit into the environment multiplicity. For input \(\Omega_4=I_2/2\), the reference/complement state in the sector is, up to an environment isometry,
\[
\gamma\frac{I_5}{5}\otimes|\Phi_2\rangle\langle\Phi_2|.
\tag{V5}
\]
Its reference partial transpose has five negative eigenvalues \(-\gamma/10=-1/27\), hence negative trace mass \(\gamma/2=5/27\).

A bounded decomposable witness is
\[
W_0=I_5\otimes
\bigl(|\psi^-\rangle\langle\psi^-|\bigr)^{T_R},
\]
extended by zero on the other environment sectors. It satisfies
\(\|W_0\|_\infty=1/2\), is nonnegative on all PPT states, and has expectation \(-\gamma/2\) on the full seed output. The exact checks use \(W^2=I_4/4\), \(W^{T_R}=|\psi^-\rangle\langle\psi^-|\), and \(\operatorname{Tr}W|\Phi_2\rangle\langle\Phi_2|=-1/2\).

### 3.2 Actual shell filter, not an altered noise law

Embed \(A_4\otimes A_{n-4}\) lawfully into one complete \(A_n\), and input \(\Omega_4\otimes\Omega_{n-4}\), with all mixedness purified. In the genuine Pauli-word environment project onto the event that exactly two of the \(k\) erroneous sites occur in the first four positions. The success probability is the exact input-independent hypergeometric weight
\[
\theta_{n,k}=\frac{6\binom{n-4}{k-2}}{\binom nk}
=\frac{6k(k-1)(n-k)(n-k-1)}{n(n-1)(n-2)(n-3)}.
\tag{V6}
\]
It is positive for \(2\le k\le n-2\). Conditional on success, the normalized Stinespring map is precisely the product of the actual four-qubit two-error channel and the actual rest \((k-2)\)-error channel. This follows by factoring its uniform shell amplitudes; no error-axis coherence inside either factor is discarded.

For the full maximally mixed logical input \(\Omega_n\), first project only its purifying reference onto the conjugate of that lawful subcode. The success probability is
\[
\lambda_n=\frac{2d_{n-4}}{d_n}
=\frac{m(m+1)}{2(2m-1)(2m-3)},\qquad n=2m,
\tag{V7}
\]
which tends to \(1/8\). Its conditioned input is exactly the preceding product input. The reference filter and the environment filter are local across \(R:E\), and the complete success map, including tracing the rest, is CP, trace nonincreasing, and PPT preserving.

Pull \(W_0\) back through that success map. Its adjoint is subunital, so the pulled-back Hermitian witness has operator norm at most \(1/2\). Its expectation on the genuine full-reference \(\Omega_n\) output is \(-\lambda_n\theta_{n,k}\gamma/2\), while every PPT comparison state has nonnegative expectation. Hölder's inequality proves
\[
\boxed{\inf_{\sigma\ {\rm PPT}}
\|\rho_{RE,\Omega_n}-\sigma\|_1
\ge\lambda_n\theta_{n,k}\gamma.}
\tag{V8}
\]
Here distance means the trace norm, without a factor \(1/2\). The same quantity with a factor \(1/2\) is the lower bound for half trace distance.

Complete the two filters to local instruments and retain their outcome flags. Partial transpose of such an instrument is again a CP trace-preserving instrument, so it contracts the trace norm of the Hermitian partial transpose. Its success block has norm at least \(\lambda_n\theta_{n,k}(1+\gamma)\), because the rest has partial-transpose norm at least its trace. The total failure trace is \(1-\lambda_n\theta_{n,k}\). Thus
\[
\boxed{\mathcal N(\rho_{RE,\Omega_n})
:=(\|\rho_{RE,\Omega_n}^{T_R}\|_1-1)/2
\ge\lambda_n\theta_{n,k}\gamma/2.}
\tag{V9}
\]
If \(k/n\to p\in(0,1/4)\), the two lower bounds have limits at least
\[
\frac5{18}p^2(1-p)^2\quad\text{and}\quad
\frac5{36}p^2(1-p)^2,
\tag{V10}
\]
respectively. This uses the original full-rank \(\Omega_n\), full reference, actual shell distribution, and complete complement. It rules out an exact PPT-complement theorem or a uniform vanishing trace-norm PPT approximation in the central shells. It does not prove a positive optimized tilted gap, and does not refute F.

## 4. Root's stronger entropy-deficit calibration

Fix one physical random-Pauli Stinespring isometry
\[
W=\sum_P\sqrt{w_P}\,P\otimes|P\rangle_E.
\]
The actual embedded channel uses \(WV_n\), so its complement is the restriction of this same map. Compare the physical input \(\rho=V_n\Omega_nV_n^\dagger\) with \(\upsilon=I/2^n\). Their relative entropy is
\(c_n=n-\log d_n\). Orthogonality of distinct physical Pauli words gives
\(E(\upsilon)=\operatorname{diag}w\), while the diagonal of \(E(\rho)\) is also \(w\). Therefore
\[
D_E:=D(E\rho\Vert E\upsilon)=H(w)-S(E\rho)\in[0,c_n]
\]
by data processing. Unitality gives \(B(\upsilon)=\upsilon\), and likewise
\[
D_B:=D(B\rho\Vert\upsilon)=n-S(B\rho)\in[0,c_n].
\]
No complementary-isometry change is made; the external physical comparison input is used only for this valid relative-entropy data-processing inequality. Thus
\[
\boxed{I(R:E)_{\Omega_n}
=H(w)-c_n-D_E+D_B
\in[\max\{0,H(w)-2c_n\},H(w)].}
\tag{V11}
\]
Equivalently
\[
t_K(\Omega_n)=n-2H(w)+c_n+2D_E-2D_B,
\quad|t_K(\Omega_n)-(n-2H(w))|\le3c_n.
\tag{V12}
\]
Since \(c_n\le2\log(n+1)\), the leakage density is \(h_4(p)\) for iid Pauli noise and for the central shell \(k=np+O(1)\). The corresponding score density is \(1-2h_4(p)\). In the shell case use \(H(w)=\log[\binom nk3^k]\); in the iid case \(H(w)=nh_4(p)\). This supersedes the weaker four-block extensive-leakage lower bound, but does not supersede the NPT obstruction.

For a general physical input replace \(c_n\) with \(c=n-S(\rho)\). Combining nonnegative leakage with the lower bound \(H(w)-2c\) yields only
\[
t(\rho)\le\min\{n-c,n-2H(w)+3c\}\le n-H(w)/2.
\tag{V13}
\]
The last bound follows by intersecting the decreasing and increasing affine terms at \(c=H(w)/2\). It is the familiar loose entanglement-assisted upper bound, not the desired tight quantum converse.

## 5. C's exact finite-list bonus and filtered errors

Let \(v_i^{U_i}\) be an actual finite ensemble average score obtained from the canonical local purification state, and let
\(u_i\) be the best score in the complete fixed finite registry union together with a pure baseline. Then \(u_i\ge0\) and
\(\beta_i^{U_i}=u_i-v_i^{U_i}\ge0\). The full-reference entropy expansion gives
\[
\Phi_{U_1,U_2}=2\Lambda+I(A_1:A_2)-2c_1-2c_2-h_1-h_2
=t_{12}-v_1^{U_1}-v_2^{U_2}.
\]
Therefore
\[
\boxed{t_{12}-u_1-u_2
=\Phi_{U_1,U_2}-\beta_1^{U_1}-\beta_2^{U_2}.}
\tag{V14}
\]
This equality holds for every **matched** pair of registry indices. The corrected expression is independent of that choice. One cannot minimize \(\Phi\) at one pair and independently maximize the bonus at another. The updated C30a/C42 state that constraint correctly.

For filtered columns, write \(s_i<\epsilon_i\) for omitted mass, \(v_{{\rm kept},i}\) and \(v_{{\rm omit},i}\) for unnormalized contributions, and \(\widetilde u_i\ge0\) for the best retained-union score. The nonnegative bonus is now
\[
B_i=(1-s_i)\widetilde u_i-v_{{\rm kept},i}\ge0.
\]
The exact identity, with no omitted normalization factor, is
\[
\boxed{t_{12}-\widetilde u_1-\widetilde u_2
=\Phi-B_1-B_2+
\sum_i(v_{{\rm omit},i}-s_i\widetilde u_i).}
\tag{V15}
\]
Every local score is at most \(\log d_n\); hence each last correction is at most \(\epsilon_i\log d_n\). A certified finite approximate winner adds \(\zeta_1+\zeta_2\). These are one-sided upper bounds; no false absolute-value bound on negative omitted scores is required.

The filtered implementation is effective: for \(D=d_n^2\) columns, approximate \(w_j\) within \(\epsilon/(4D)\), retain those rational approximations exceeding \(\epsilon/(2D)\). Retained true weights exceed \(\epsilon/(4D)\), and omitted total mass is less than \(\epsilon\). This avoids testing whether an eigenvalue or a column weight is exactly zero. The input matrix square root is computable even at a rank change. All ensemble components, errors, references and normalization factors in (V14)--(V15) are accounted for.

The corrected residual remains the actual finite-list performance gap. Its smallness on all original maximizers is not established by the identity or by the existence of the list. The Fourier repair of the explicit nondegenerate classical-correlated family passes, but only refutes a spectral-only candidate list; it is neither an F counterexample nor an original-maximizer theorem.

## 6. Additional support and optimizer checks

B52--B58 pass on their stated support. If \(P=\operatorname{supp}\tau_*\) and \(\sigma\) is supported in \(P\), then \(\sigma\preceq c\tau_*\), and positivity keeps both channel outputs inside fixed supports. Two-sided feasible variations on \(P\) make the true first derivative vanish at an original maximum. The exact identity is
\[
t_T(\tau_*)-t_T(\sigma)
=2D(B_\sigma\Vert B_*)-2D(E_\sigma\Vert E_*)-D(\sigma\Vert\tau_*)\ge0.
\tag{V16}
\]
Its BKM integral has weight \(1-s\), as the integral Taylor remainder requires. This sign is supplied by global maximality; it is not an upper bound. C's products need not be supported in \(P\), which can even have no product vectors. Thus the support qualification cannot be removed without a new paid argument.

Original maximizers transferred to a shell or Gaussian objective have growing absolute deficits, \(O(\sqrt n\log n)\) or \(O(\log n)\). They do not inherit exact stationarity of those auxiliary objectives. Original positive-Choi floors do not transfer to shells, including the isometric zero-error shell. The complete reference is retained in every validated transport statement.

## 7. What the exact certificate proves

Run:

```bash
python research_round14/audit/certificates/run_audit.py
```

The audited run reports `PASS`. Its exact checks cover the Catalan induction constants and Pauli convention; an independent rational physical calculation of \(\gamma=10/27\); the seed partial-transpose eigenspaces, bounded witness and limiting rational constants; finite hypergeometric and subcode-ratio identities; and formal entropy-polynomial and selection-bonus equalities. All-length claims use the analytic proofs above, not a finite sample of \(n,k,p\). No floating-point diagnostic is used as a theorem.

**NOT IMPLIED:** a new effective capacity interval; a closed same-shell converse; universal sufficiency of the fixed \(\{I,F\}\) registry; a small-reflected-entropy normal form for maximizers; degradability or tilted additivity from a small flag; exact branchwise error correction from shell-average error; or failure of F from the NPT examples.

## 8. Final root spotchecks: original-maximizer bridge and entropy window

### 8.1 I20a--I20b need only the original maximum class

Let \(\tau_*\) maximize the original joint score. Assume a specified finite local list proves the center-shell comparison at this same input, with residual \(r_n+e_n\). The actual score inequalities, before maximizing anything else, give
\[
\begin{aligned}
b_n^{(2)}
&\le t_{\overline K^{\otimes2}}(\tau_*)
\le t_{\mathcal C_c^{\otimes2}}(\tau_*)+2\eta_n\\
&\le t_{\mathcal C_c}(\sigma_1)+t_{\mathcal C_c}(\sigma_2)
+r_n+e_n+2\eta_n\\
&\le t_K(\sigma_1)+t_K(\sigma_2)
+r_n+e_n+4\eta_n+4H(q)\\
&\le2a_n+r_n+e_n+4\eta_n+4H(q).
\end{aligned}
\tag{V17}
\]
The flag insertion at the joint upper comparison is one-sided, so no extra \(4H(q)\) is paid there. This proves I20a. It requires only the original maximizers to satisfy the assumed performance bound. It does not bound all center-shell maxima.

For the Gaussian flagged representation, replace \(2\eta_n\) by the joint \(6L_n\), and each local \(\eta_n\) by \(3L_n\). Exactly the same argument proves
\[
\boxed{\mathcal G_n\le r_n+e_n+4H(q)+12L_n
\le r_n+e_n+28\log(3n).}
\tag{V18}
\]
This verifies I20b without asserting that all Gaussian maximizers satisfy the comparison. The established conversion tails apply once the missing performance residual has its own effective accumulated tail.

### 8.2 T16--T17 are valid necessary entropy scales

For the iid physical channel write \(h=h_4(p)\) and \(c_n(\tau)=n-S(\tau)\). The general envelope (V13), before optimizing over \(c\), says
\[
\frac{t(\tau)}n\le1-\frac{c_n(\tau)}n,
\qquad
\frac{t(\tau)}n\le1-2h+3\frac{c_n(\tau)}n.
\]
For an exact or \(o(n)\)-nearoptimal sequence, the explicitly inherited \(a_n/n\to R(p)\) gives \(t(\tau_n)/n\to R(p)\). Rearranging the two displayed inequalities proves
\[
\boxed{
\liminf_n\frac{c_n(\tau_n)}n\ge\frac{R(p)-1+2h_4(p)}3,
\qquad
\limsup_n\frac{c_n(\tau_n)}n\le1-R(p).}
\tag{V19}
\]
The standard coherent-information coding theorem gives
\(R(p)=Q(\mathcal N_p)\ge\max\{0,1-h_4(p)\}\). The cited primary source was independently opened: Devetak, arXiv:quant-ph/0304127, Theorem 5's direct coding proof and Proposition 7. For \(0<h_4(p)<1\), (V19) consequently has lower bound \(h_4(p)/3>0\), as in T17.

For original two-block maxima, the domain distinction is handled lawfully:
\(2a_n\le b_n^{(2)}\le a_{2n}\). The upper inequality embeds \(A_n\otimes A_n\) as a subcode of the complete \(A_{2n}\), rather than equating the domains. Squeezing proves \(b_n^{(2)}/(2n)\to R(p)\), so the same entropy window holds with physical length \(2n\). These are asymptotic necessary conditions. Neither the inherited singlet-rate limit nor the cited direct coding theorem supplies the effective block threshold needed for the final fusion residual.

### 8.3 Explicit calibration errors and high-entropy comparisons

A71 uses the binomial probability at parameter \(u=k/n\): it is a mode and lies between \(1/(n+1)\) and one. Thus
\(nh_2(u)-\log(n+1)\le\log\binom nk\le nh_2(u)\), including \(k=0,n\) by deterministic endpoint distributions. This verifies the final constants
\[
0\le h_4(k/n)-\delta_{\Omega_n,k}/n\le5\log(n+1)/n,
\]
\[
|t_{\mathcal C_{n,k}}(\Omega_n)/n-(1-2h_4(k/n))|
\le8\log(n+1)/n.
\tag{V20}
\]
For iid noise the corresponding bounds are \(2c_n/n\) and \(3c_n/n\), uniformly in \(p\). At \(|k/n-p|\le1/n\), \(p\in[p_-,p_+]\Subset(0,1/4)\), and \(n\ge2/p_-\), the additional derivative error is at most \(\log(6/p_-)/n\), and twice that for the score. These checks validate A72--A75 including their parameter range.

The same entropy-deficit identity also yields a valid explicit high-entropy-class comparison. Put \(\epsilon=2\log d_n-S(\tau)\). For any two shells \(k,\ell\), their product physical error entropy is \(H_k+H_\ell\); the envelope gives
\[
t_{k\ell}(\tau)\le2n+6c_n+3\epsilon-2(H_k+H_\ell),
\]
whereas the two fixed local \(\Omega_n\) scores sum to at least
\(2n-2c_n-2(H_k+H_\ell)\). Therefore
\[
t_{k\ell}(\tau)\le t_k(\Omega_n)+t_\ell(\Omega_n)+8c_n+3\epsilon.
\tag{V21}
\]
It also holds for iid channels and common-input flagged averages. It supplies an effective comparison only when \(\epsilon\) has a suitable explicit sublinear scale. The necessary window (V19) instead forces an extensive entropy deficit on positive-rate nearoptimizers. Thus (V21) is a proved paid class, not an unproved coverage theorem.

**Final freeze:** all focused audit items above are PASS with the stated scopes; F, its effective fixed-density physical residual, and final tight rate are OPEN. No numerical diagnostic is promoted to an all-input theorem.
