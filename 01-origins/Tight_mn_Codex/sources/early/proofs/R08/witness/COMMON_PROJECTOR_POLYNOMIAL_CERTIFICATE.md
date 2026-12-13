# Round 8 A: a common-projector polynomial interface for full entropy tests

Status: exact finite-dimensional reformulation and a compact certificate interface. No all-block geometric lower bound, useful hierarchy level, or rate improvement is proved here. The uniform threshold approximation is imported from the independently proved Round 8 B note `entropy/FULL_SPECTRAL_TEST_CERTIFICATE.md`.

All logarithms in information quantities are base two.

## 1. Use a physical reference to avoid a variable code basis

Fix physical block length \(L\), rank \(D\), and an arbitrary physical projection \(P=P^\dagger=P^2\), \(\operatorname{Tr}P=D\). Use
\[
|\Phi_P\rangle=\frac1{\sqrt D}\sum_{x=1}^{2^L}|x\rangle_R\otimes P|x\rangle_B.
\tag{1.1}
\]
It is normalized because \(\operatorname{Tr}P^2=D\); its reference state is \(P^{\mathsf T}/D\), with exactly \(D\) nonzero equal eigenvalues. It differs from the logical-reference purification only by an isometry on its reference support.

The actual Pauli environment therefore has blocks
\[
\boxed{
\Omega_{AB}(P)=\frac{\sqrt{w_Aw_B}}D(PB^\dagger A P)^{\mathsf T},
\quad
\Gamma_{AB}(P)=\frac{\sqrt{w_Aw_B}}D\operatorname{Tr}(PB^\dagger A),
}
\tag{1.2}
\]
\[
\boxed{
\sigma_{AB}(P)=\frac{\sqrt{w_Aw_B}}{D^2}
\operatorname{Tr}(PB^\dagger A)P^{\mathsf T}.
}
\tag{1.3}
\]
The simplification in \(\Gamma\) uses \(P^2=P\). Its omission would change both normalization and the optimization. The genuine leakage remains
\[
\delta_P=D_{\rm rel}(\Omega(P)\Vert\sigma(P)).
\]

For a complete singlet code impose
\[
J_aP=0,\qquad J_a=\tfrac12\sum_i\sigma_i^a,\quad a=x,y,z.
\tag{1.4}
\]
For the two-block problem, impose the two separate collective-spin annihilation conditions. None of these constraints requires the code projection itself to be permutation invariant.

## 2. The signed Gram tests are quadratic in this same projection

For every rational \(\gamma\ge1\), define the unweighted Hermitian block matrices
\[
G_\gamma(P)_{AB}
=(PB^\dagger A P)^{\mathsf T}
-\frac\gamma D\operatorname{Tr}(PB^\dagger A)P^{\mathsf T},
\tag{2.1}
\]
\[
\widetilde G_\gamma(P)_{AB}
=\frac1D\operatorname{Tr}(PB^\dagger A)P^{\mathsf T}
-\gamma(PB^\dagger A P)^{\mathsf T}.
\tag{2.2}
\]
Let \(W=I_R\otimes\operatorname{diag}(w_A)\). Up to the fixed ordering of reference/error indices,
\[
\Omega-\gamma\sigma=\frac1D\sqrt W\,G_\gamma(P)\sqrt W,
\quad
\sigma-\gamma\Omega=\frac1D\sqrt W\,\widetilde G_\gamma(P)\sqrt W.
\tag{2.3}
\]
Every entry is quadratic in the entries of \(P\). The operator-valued compression and the scalar overlap are coupled by the same projection at every threshold.

## 3. A rational positive-part certificate with all actual weights retained

The standard positive-part identity is
\[
\operatorname{Tr}X_+
=\min\{\operatorname{Tr}Z:Z\succeq X,\ Z\succeq0\}.
\tag{3.1}
\]
To verify the lower bound, take the trace against the positive spectral projector of \(X\); the choice \(Z=X_+\) attains equality.

All actual weights are positive. Make the invertible congruence
\[
Z=D^{-1}\sqrt W\,Y\sqrt W.
\]
Equations (2.3) and (3.1) give
\[
\boxed{
E_\gamma(\Omega\Vert\sigma)
=\min_{Y\succeq0,\ Y\succeq G_\gamma(P)}
\frac1D\sum_Aw_A\operatorname{Tr}Y_{AA}.
}
\tag{3.2}
\]
Replace \(G\) by \(\widetilde G\) for the reverse test. The factors \(\sqrt{w_Aw_B}\) have disappeared from the constraints. The actual noise enters as the rational weights
\[
w_A=(4/5)^{L-|A|}(1/15)^{|A|}
\]
in the objective. Pauli matrices have entries in \(\mathbb Q(i)\); realifying a Hermitian complex matrix gives real polynomial semidefinite constraints with rational coefficients.

### 3.1 Explicit compactness

At the optimum of (3.1), \(Z=(\Omega-\gamma\sigma)_+\). Since \(\Omega-\gamma\sigma\preceq\Omega\preceq I\), its positive part has operator norm at most one. Thus
\[
0\preceq Z\preceq I,
\quad
0\preceq Y\preceq D W^{-1}\preceq D15^L I.
\tag{3.3}
\]
The same argument applies to the reverse test because \(\sigma-\gamma\Omega\preceq\sigma\preceq I\). Adding the explicit upper bound in (3.3) therefore changes no optimum. The projection conditions already imply \(0\preceq P\preceq I\). At fixed \(L,D\), all variables can consequently be placed in an explicit compact matrix-polynomial feasible set.

For exactly-weight channels, use the support containing \(m_{L,k}\) errors and uniform weights \(1/m_{L,k}\). The corresponding bound is \(Y\preceq Dm_{L,k}I\). This does not assume a positive lower eigenvalue of the environment output.

## 4. Insert the finite entropy grid without changing the code

Round 8 B proves: for any prescribed absolute bit tolerance \(\epsilon>0\), an explicit rational geometric threshold grid gives a finite lower sum \(\mathcal H(P)\) satisfying
\[
0\le\delta_P-\mathcal H(P)\le\epsilon
\tag{4.1}
\]
uniformly over all codes of rank \(D\). The order bound \(\Omega\preceq D^2\sigma\) is sufficient, so no uncontrolled inverse of a Gram matrix is required. The number of thresholds is
\[
O\!\left(\frac{\log D+\log(1/\epsilon)}\epsilon\right).
\]
At each threshold use a separate \(Y_j\) in (3.2), but keep **one common \(P\)** in all their constraints. Minimizing the resulting weighted linear objective jointly over \(P\) and the \(Y_j\) gives exactly \(\inf_P\mathcal H(P)\). The objective coefficients involving a natural logarithm of the rational grid ratio may be enclosed by rigorous rational intervals; this is a coefficient-certification detail, not a code relaxation.

Therefore, writing
\[
\ell_L(D)=\inf_{\substack{P=P^2=P^\dagger,\ \operatorname{Tr}P=D\\\text{required singlet constraints}}}\delta_P,
\quad \ell^{\rm grid}_L(D)=\inf_P\mathcal H(P),
\]
we have the explicit finite-block relation
\[
\boxed{\ell^{\rm grid}_L(D)\le\ell_L(D)\le\ell^{\rm grid}_L(D)+\epsilon.}
\tag{4.2}
\]
The compact matrix-polynomial problem is still nonconvex in \(P\). Ordinary convex relative-entropy SDP results cannot be applied by forgetting this fact. A certified polynomial relaxation gives a valid lower bound on \(\ell^{\rm grid}\), but its tightness or useful degree must itself be established.

## 5. Direct meaning for the desired defect bound

For the two-block singlet space set \(L=2n\), with the separate spin constraints. If a uniform common-projector certificate could prove for every rank \(D\)
\[
\ell^{\rm grid}_{n\otimes n}(D)
\ge\frac{\log_2D-2b_n-h_0(n)}2,
\tag{5.1}
\]
then \(\mathcal H(P)\le\delta_P\) immediately proves the target. Conversely, if the true target is valid, the complete grid achieves (5.1) with \(h_0(n)\) enlarged by \(2\epsilon\).

Equation (5.1) specifies what a useful geometric certificate must do: retain simultaneous Pauli products, singlet annihilation, and projector idempotency while proving a rank-dependent lower bound on the positive parts of these signed Gram pencils. The unproved task is to identify a certificate or structural inequality whose error remains Dini-summable uniformly in \(n\). The existence of a finite formulation at each \(n\) does not give such a uniform estimate.

## 6. Literature scope

- The full entropy-to-threshold identity is Frenkel, Quantum 7, 1102 (2023), in the Hirche--Tomamichel hockey-stick form, arXiv:2306.12343v3. The finite uniform grid theorem is proved in Round 8 B; this note derives the explicit common-projector and rational-weight interface.
- G. Koßmann and R. Schwonnek, *Optimising the relative entropy under semidefinite constraints*, npj Quantum Information 12, 23 (2026), official primary text: https://www.nature.com/articles/s41534-026-01184-4 . Their discretization provides rigorous relative-entropy optimization under affine semidefinite constraints. Our exact code set is a nonconvex projection variety, so their convex program alone does not solve (4.2). It is useful as an entropy subroutine inside a geometric relaxation.
- General exact-code polynomial SDP hierarchies, including arXiv:2408.10323, are relevant precedents for retaining code-projector constraints. Neither that completeness statement nor the finite entropy grid gives an explicit effective hierarchy level for the all-\(n\) capacity bound.

The actual common-code special structure is encoded exactly here. No claim is made that it has yet been converted into the needed uniform entropy inequality.
