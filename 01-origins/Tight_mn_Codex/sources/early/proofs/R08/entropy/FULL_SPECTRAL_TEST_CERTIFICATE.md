# Round 8 B: a finite spectral-test certificate for genuine leakage

Status: proved finite-dimensional certification lemma and literature applicability audit. This note does not prove H or improve a capacity endpoint.

All information quantities use base-two logarithms. Natural-log relative entropy is denoted by D_e. Every pair of matrices below must come from the SAME code projector. No receiver or environment marginal is optimized independently.

## 1. Frozen object

For a D-dimensional flat code with purified noisy output, write

\[
 \Omega=\Omega_{RE},\qquad
 \Gamma=\Omega_E,\qquad
 \sigma=I_R/D\otimes\Gamma.
\]

Then the actual leakage is

\[
 \delta=I(R:E)_\Omega=D_2(\Omega\Vert\sigma).
\]

This applies to the genuine Pauli environment, to a weight-pinched environment, or to a conditional weight branch. In a branch the condition that the weight flag is input independent ensures that the reference marginal remains exactly I_R/D.

The following universal order bound is important:

\[
 \boxed{\Omega\le D^2\sigma.}\tag{1.1}
\]

Indeed, pinch R in an arbitrary orthonormal basis. The pinching inequality with D projections gives

\[
 \Omega\le D\sum_a |a\rangle\langle a|\otimes\Omega_{aa}.
\]

Each positive diagonal block obeys \(\Omega_{aa}\le\sum_b\Omega_{bb}=\Gamma\). Therefore

\[
 \Omega\le D I_R\otimes\Gamma=D^2\sigma.
\]

The same proof gives support containment, including singular Gamma. No lower eigenvalue of Gamma is needed. The constant D^2 is sharp for a maximally entangled state, although a particular noisy code may admit a smaller order constant.

## 2. Exact hypothesis-testing integral: imported theorem and normalization

For states rho,sigma define the hockey-stick quantity

\[
 E_\gamma(\rho\Vert\sigma)=\operatorname{Tr}(\rho-\gamma\sigma)_+,
 \qquad \gamma\ge1.
\]

Frenkel's integral formula, in the equivalent form developed by Hirche and Tomamichel, reads

\[
 \boxed{
 D_e(\rho\Vert\sigma)
 =\int_1^\infty\left[
 \frac{E_\gamma(\rho\Vert\sigma)}\gamma
 +\frac{E_\gamma(\sigma\Vert\rho)}{\gamma^2}
 \right]d\gamma.
 }\tag{2.1}
\]

This is the Umegaki relative entropy, not a measured or maximal relative entropy. It holds for noncommuting states and singular rho provided supp(rho) is contained in supp(sigma).

For completeness, start with Frenkel's Theorem 6 / introduction Eq. (1):

\[
 D_e(\rho\Vert\sigma)
 =\int_{-\infty}^{\infty}
 \frac{\operatorname{Tr}^-[(1-t)\rho+t\sigma]}
 {|t|(t-1)^2}\,dt.
\]

The integrand vanishes for 0<=t<=1. On t>1 set gamma=t/(t-1), obtaining the first term of (2.1). On t<0 set gamma=(t-1)/t, obtaining the second term. These substitutions retain every normalization and require no commutation.

Primary sources:
- P. E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7, 1102 (2023), arXiv:2208.12194v4, https://arxiv.org/html/2208.12194v4 .
- C. Hirche and M. Tomamichel, *Quantum Renyi and f-divergences from integral representations*, Commun. Math. Phys. (2024), arXiv:2306.12343, https://arxiv.org/abs/2306.12343 .

The imported result is (2.1). The finite uniform grid bounds below are elementary consequences proved here; no originality claim about quadrature as a general technique is intended.

## 3. A geometric grid whose error does not grow with the spectral range

Assume rho<=C sigma for some finite C>=1. Choose r>1 and an integer M>=1 with T=r^M>=C. Put

\[
 e_j=E_{r^j}(\rho\Vert\sigma),\qquad
 f_j=E_{r^j}(\sigma\Vert\rho),\qquad j=0,\ldots,M.
\]

Define the right-endpoint lower sum

\[
 \mathcal H_{r,M}(\rho,\sigma)
 =\frac1{\ln2}\left[
 (\ln r)\sum_{j=0}^{M-1}e_{j+1}
 +(1-r^{-1})\sum_{j=0}^{M-1}r^{-j}f_{j+1}
 \right].\tag{3.1}
\]

Then

\[
 \boxed{
 0\le D_2(\rho\Vert\sigma)-\mathcal H_{r,M}(\rho,\sigma)
 \le \frac{\ln r+1-r^{-1}+T^{-1}}{\ln2}.
 }\tag{3.2}
\]

A sharper version replaces the first two terms in the numerator by
\((\ln r)e_0+(1-r^{-1})f_0\). For normalized states, e_0=f_0=||rho-sigma||_1/2.

### Proof

Both E_gamma quantities are nonincreasing in gamma: the variational formula

\[
 E_\gamma(\rho\Vert\sigma)
 =\max_{0\le Q\le I}\operatorname{Tr}Q(\rho-\gamma\sigma)
\]

shows this immediately, since Tr(Q sigma)>=0. On interval [r^j,r^{j+1}], the first integral in (2.1) lies between (ln r)e_{j+1} and (ln r)e_j. Summing the gaps gives a telescoping bound

\[
 \sum_j(\ln r)(e_j-e_{j+1})
 =(\ln r)(e_0-e_M)\le\ln r.
\]

Its tail vanishes because gamma>=T>=C implies rho-gamma sigma<=0.

For the second integral the exact interval weight is

\[
 \int_{r^j}^{r^{j+1}}\gamma^{-2}d\gamma
 =(1-r^{-1})r^{-j}=:w_j.
\]

The lower and upper interval estimates are w_j f_{j+1} and w_j f_j. Since w_j<=1-r^{-1}, their total gap is at most

\[
 \sum_jw_j(f_j-f_{j+1})
 \le(1-r^{-1})(f_0-f_M)\le1-r^{-1}.
\]

Unlike the first tail, the reverse tail need not vanish when rho is singular. It nevertheless obeys the uniform bound

\[
 \int_T^\infty E_\gamma(\sigma\Vert\rho)\gamma^{-2}d\gamma
 \le\int_T^\infty\gamma^{-2}d\gamma=T^{-1},
\]

because E_gamma<=Tr sigma=1. Divide by ln2. This proves (3.2).

### Uniform complexity for actual code Grams

Given an absolute bit tolerance 0<epsilon<=1, choose

\[
 m=\left\lceil\frac3{\epsilon\ln2}\right\rceil,\qquad
 r=1+\frac1m,
\]

and choose the least M such that

\[
 T=r^M\ge\max\left\{D^2,\frac3{\epsilon\ln2}\right\}.
\]

Then ln r<=1/m, 1-r^{-1}<=1/m, T^{-1}<=epsilon ln2/3, and (3.2) gives

\[
 \boxed{
 0\le\delta-\mathcal H_{r,M}(\Omega,\sigma)\le\epsilon.
 }\tag{3.3}
\]

Since ln(1+1/m)>=1/(m+1), the number M of thresholds obeys

\[
 M\le(m+1)\ln\max\{D^2,3/(\epsilon\ln2)\}+1
 =O\!\left(\frac{\log D+\log(1/\epsilon)}\epsilon\right).\tag{3.4}
\]

For a joint code on 2n physical qubits, D<=2^{2n}. Thus a fixed absolute entropy error needs only O(n) thresholds. This does NOT make the full matrices small, nor prove that the threshold tests have a simple form. Their dimension and their dependence on the common code can still be exponential.

## 4. Explicit lower witnesses: no diagonalization is required for validity

Choose arbitrary effects Q_j and R_j with 0<=Q_j,R_j<=I, all on the support space of the SAME Omega,sigma, and define

\[
 q_j=\operatorname{Tr}Q_j(\Omega-r^{j+1}\sigma),\qquad
 u_j=\operatorname{Tr}R_j(\sigma-r^{j+1}\Omega).
\]

Replacing e_{j+1},f_{j+1} in (3.1) by q_j,u_j gives a valid lower bound on delta, even if some displayed test value is negative. One can include the zero effect or replace each negative value by zero to improve the bound.

Optimal Neyman-Pearson effects

\[
 Q_j=\mathbf1_{(0,\infty)}(\Omega-r^{j+1}\sigma),\qquad
 R_j=\mathbf1_{(0,\infty)}(\sigma-r^{j+1}\Omega)
\]

attain (3.1). Hence the finite threshold family is complete to the explicit epsilon error in (3.3). It does not suffer the wrong-direction problem of bounding Umegaki relative entropy by a collision divergence.

For a lower certificate with approximate test values, if all 2M test values have certified additive errors <=nu, the lower sum's total error is at most

\[
 \nu\frac{M\ln r+1-T^{-1}}{\ln2}
 =\nu\frac{\ln T+1-T^{-1}}{\ln2}.
\]

Thus O(epsilon/n) accuracy per test is sufficient when ln T=O(n). This statement concerns certified test expectation values. An uncontrolled additive perturbation of raw Gram entries can be amplified by the large threshold r^j and is not covered.

## 5. Precise consequence for the Round 8 all-code target

Let delta_P be genuine leakage for a joint flat code P. If for each P one can produce local legal flat codes Q_1,Q_2 and effects in Section 4 with lower sum L_P such that

\[
 2L_P+T_2(\pi_{Q_1},K_n)+T_2(\pi_{Q_2},K_n)
 \ge\log_2\operatorname{rank}P-h_0(n),\tag{5.1}
\]

then L_P<=delta_P proves the required all-code inequality. Conversely, if the desired inequality in delta_P holds, optimal threshold effects give (5.1) with h_0(n) replaced by h_0(n)+2epsilon.

This makes the entropy part equivalent, up to a constant chosen error, to a finite COMMON-CODE spectral-test problem. It removes dependence on a lower eigenvalue of Gamma from certification. It does not bound the test sum using the simultaneous Pauli/singlet/projector constraints, and it does not construct Q_1,Q_2. Those are exactly the remaining analytic issues; it is not an effective all-n converse by itself.

## 6. Scope relative to microcanonical coarse pinching

Apply the lemma independently to each branch t=(k,l) of the separately weight-pinched channel. Each branch has the same reference dimension D and input-independent branch probability. The same grid r,M therefore applies to every branch. Averaging (3.3) incurs epsilon, not the number of branches times epsilon:

\[
 0\le\sum_t p_t\delta_t-\sum_t p_t\mathcal H_{r,M}(\Omega_t,\sigma_t)\le\epsilon.
\]

The O(log n) loss from pinching and any local-comparison stitching error must be added separately. No within-weight off-diagonal entry has been removed.

## 7. What the lemma does not say

1. It does not replace all thresholds by a single second moment or a single support test.
2. It does not allow one to choose inconsistent Gram marginals at different thresholds.
3. It does not imply polynomial computational time: matrix dimension and code optimization remain exponential or worse.
4. It does not turn a numerical maximizer into a certified upper bound on b_n.
5. It does not establish H. It provides a full-spectrum, finite-error interface through which an actual geometric converse could establish H.

## 8. Strict checks

`certify_spectral_grid.py` uses only Python standard-library integers, rational arithmetic, integer square roots, and rational logarithm bounds. It checks a singular classical state and a noncommuting singular actual one-qubit Pauli Gram with the physical parameter eta=11/15. Both are included to check support and normalization; the one-qubit test is NOT a replacement of the full singlet problem by a low-block optimization.

## 9. Relation to existing rigorous SDP discretization (important provenance)

G. Kossmann and R. Schwonnek, *Optimising the relative entropy under semidefinite constraints*, npj Quantum Information **12**, 23 (2026), https://www.nature.com/articles/s41534-026-01184-4 , already develops Frenkel/Jencova integral discretization as convergent semidefinite lower and upper bounds. Proposition 1 treats an arbitrary grid, and Corollary 1 gives a standard adaptive-grid bound O(sqrt(lambda/epsilon)) under rho<=lambda sigma; mu=0 is treated by an explicit small-interval cutoff. Thus neither integral discretization nor an SDP entropy certificate is new here.

Sections 3--6 instead give the particular two-tail geometric-grid proof that is convenient when lambda=D^2 is exponential in physical length. The estimate O((log lambda+log(1/epsilon))/epsilon) has weaker epsilon dependence but logarithmic lambda dependence, and the normalized monotone integrands make its error telescope. This distinction compares displayed sufficient grid counts, not all possible grids or all possible improvements of the published method. A claim of broad algorithmic novelty would require a separate literature audit. Our use is the actual-code normalization, absence of a minimum-eigenvalue assumption, strict replay, and a direct common-code interface for the current target.

## 10. Same-code polynomial semidefinite program at a fixed block length

The test family can be kept compatible with the full physical code. This section is a finite-n certification construction, not a claim of a useful uniform all-n hierarchy level.

Fix a complete singlet isometry V:C^d -> (C^2)^{tensor L}, a rank D<=d, and write U=VZ with Z^*Z=I_D. For physical Pauli words P,Q, define

\[
 [\Omega(Z)]_{P Q}
 =\frac{\sqrt{w_Pw_Q}}D(Z^*V^*Q^*PVZ)^T,
\qquad
 [\Gamma(Z)]_{P Q}
 =\frac{\sqrt{w_Pw_Q}}D\operatorname{Tr}(Z^*V^*Q^*PVZ).
\tag{10.1}
\]

The block transpose acts on the D-dimensional reference. A choice of conventions may transpose the error labels as well; use one convention consistently. Both matrices are Hermitian PSD and have trace one because they are actual reductions of the same Stinespring state. Put sigma(Z)=I_D/D tensor Gamma(Z). In real and imaginary coordinates, all their entries are quadratic polynomials in Z, with known algebraic coefficients. The complete singlet isometry may be chosen algebraic by Gram orthogonalization of pair-singlet vectors.

For each threshold gamma_j=r^{j+1}, introduce matrices X_j,Y_j satisfying

\[
 X_j\succeq0,\quad X_j\succeq\Omega(Z)-\gamma_j\sigma(Z),
\qquad
 Y_j\succeq0,\quad Y_j\succeq\sigma(Z)-\gamma_j\Omega(Z),
\tag{10.2}
\]

and impose Tr X_j<=1 and Tr Y_j<=1. These trace caps preserve the optimum: the positive part is feasible for its own minimization and has trace E_gamma<=1. All variables are therefore bounded, while Z lies on a compact Stiefel manifold. The identity

\[
 \operatorname{Tr}A_+
 =\min\{\operatorname{Tr}X:X\succeq0,\ X\succeq A\}
\tag{10.3}
\]

implies that minimizing the weighted sum of Tr X_j and Tr Y_j over them, for fixed Z, yields exactly the finite lower sum in (3.1).

The positive weights are a=log_2 r and b_j=(r^{-j}-r^{-j-1})/ln2. Choose nonnegative rational lower approximants a^-,b_j^- with

\[
 M(a-a^-)+\sum_j(b_j-b_j^-)\le\epsilon_1.
\]

Using Tr X_j,Tr Y_j<=1, this introduces a uniform error at most epsilon_1. Denote the resulting joint minimization over Z,X_j,Y_j by p_D. Then

\[
 \boxed{
 p_D\le\min_{\operatorname{rank}P=D}\delta_P
 \le p_D+\epsilon+\epsilon_1.
 }\tag{10.4}
\]

The lower inequality follows because the grid lower sum is <=delta pointwise; the upper follows from the uniform gap (3.3), followed by minimization over the compact code set. Crucially, every constraint at every threshold uses the SAME Z.

Equations (10.1)--(10.2) are a compact polynomial semidefinite optimization problem. For example one can convert a Hermitian PSD constraint to real symmetric PSD, then to all its principal-minor inequalities; this is finite although prohibitively large. Add a redundant ball bound to make an Archimedean polynomial description. Complete real polynomial SOS hierarchies, or direct real quantifier elimination over the algebraic coefficient field, then provide a fixed-n certification route. This invocation concerns ordinary compact polynomial optimization, not an assertion that a low-level quantum-code SDP is complete for capacity.

A certified lower bound p_D^-<=p_D gives the local flat-score upper bound

\[
 b_L\le\max_{1\le D\le d}\{\log_2D-2p_D^-\}.
\tag{10.5}
\]

Use certified upper logarithm bounds in a rational implementation. Feasible actual codes give lower bounds on b_L independently. The same construction applies to the joint singlet isometry V_n tensor V_n and provides fixed-n converse checks.

What remains difficult is quantitatively essential: obtain uniform levels or, preferably, analytic same-code identities that lower-bound these threshold sums with the desired h_0(n). A hierarchy whose required level is unknown as n grows is not H and does not furnish the final capacity modulus.
