# Round 8 B: conditional contraction is not product-reference contraction

Status: primary-literature audit and exact retained-slack formulas. No improved conditional-CMI coefficient, H, or capacity bound is claimed.

## 1. Two new primary sources and their distinct functionals

1. C. Hirche, I. George, T. Nuradha, M. M. Wilde, *Conditional contraction coefficients and their applications to quantum networks*, arXiv:2608.27171v1, 84 pages, https://arxiv.org/abs/2608.27171 . Full primary PDF was downloaded and Sections 1, 3.1--3.4, 4, 6.1 were read. Their Theorem 1 and Corollary 1 identify the conditional relative-entropy coefficient with the contraction coefficient of conditional mutual information, with arbitrary quantum conditioning memory. Section 3.3 explicitly leaves separation and exact computation of several depolarizing coefficients open. Section 6.1 uses the valid Doeblin bound eta_CMI(N_eta)<=eta, not eta^2.

2. L. Gao and L. Zhao, *Tight Entropy Contraction of Generalized Quantum Depolarization*, arXiv:2608.19685v1, https://arxiv.org/html/2608.19685v1 . Their Eq. (57) gives a tensor-stable product-reference estimate for qubit depolarization. The distinction is explicitly noted in Hirche et al., Section 4.1, last paragraph: those complete-index estimates correspond to their product-reference SDPI constant, not their conditional coefficient.

Write

\[
 \mathcal N_\eta=\eta\,\mathrm{id}+(1-\eta)\mathcal R_2,
 \quad\eta=11/15,
 \quad\phi(x)=x\ln x-x+1.
\]

For arbitrary finite reference M, Gao--Zhao gives

\[
 D((\mathrm{id}_M\otimes\mathcal N_\eta)\rho_{MA}
 \Vert\rho_M\otimes I/2)
 \le c\,D(\rho_{MA}\Vert\rho_M\otimes I/2),
 \quad c=\frac{\phi(1+3\eta)}{\phi(4)}=0.5980261198\ldots<\eta.
 \tag{1.1}
\]

The same constant works under product dynamics with arbitrary passive ancilla. It controls 1-S(A|M), not a difference of two such quantities with a changing quantum memory.

The coefficient relevant to a physical site in our genuine environment chain is instead

\[
 \sup_{\rho_{RMA}:I(R:A|M)>0}
 \frac{I(R:B|M)}{I(R:A|M)},\qquad B=\mathcal N_\eta(A).
 \tag{1.2}
\]

There is no valid inference from (1.1) to (1.2)<=c by subtraction of two upper bounds.

Indeed the already proved rare-prior GHZ family in Round 7 has

\[
 \lim_{p\downarrow0}
 \frac{I(R:B|M)}{I(R:A|M)}
 =\frac{2\eta^2}{1+\eta}=\frac{121}{195}
 >\frac35>c.
 \tag{1.3}
\]

Thus this misuse of the new complete-index result would give an actually false conditional statement. A Pauli flag in the conditioning memory can preserve the ratio while imposing rho_RA=rho_R tensor I/2. This is not claimed to be a full physical singlet prefix; its role is to prohibit substituting a coefficient on the basis of one-site privacy alone.

## 2. The valid local surplus keeps a nonnegative memory slack

For one site of the physical hybrid, with the exact Bob-side memory M_i=B_<i A_>i and the fixed global reference R, define

\[
 v_i=I(R:A_i|M_i),\qquad v'_i=I(R:B_i|M_i),
\]

\[
 \nu_i=1-S(A_i|M_i),\quad\nu'_i=1-S(B_i|M_i),
\]

\[
 \chi_i=1-S(A_i|RM_i)=\nu_i+v_i,
 \quad\chi'_i=1-S(B_i|RM_i)=\nu'_i+v'_i.
\]

By (1.1), the two quantities

\[
 d_i=c\nu_i-\nu'_i\ge0,\qquad
 k_i=c\chi_i-\chi'_i\ge0
 \tag{2.1}
\]

are nonnegative. Subtract their definitions; no inequality is needed:

\[
 v'_i=cv_i+d_i-k_i.
\]

The actual coherent surplus from the identity/replacement decomposition is zeta_i=eta v_i-v'_i. Consequently

\[
 \boxed{
 \zeta_i=(\eta-c)v_i-d_i+k_i
 \ge(\eta-c)v_i-d_i.
 }\tag{2.2}
\]

The new coefficient therefore can be used, but its memory slack d_i must be paid. Dropping d_i would assert the false coefficient in (1.3).

For the actual singlet hybrid every single physical qubit remains maximally mixed, so

\[
 \nu_i=I(A_i:M_i),\qquad\chi_i=I(A_i:RM_i).
\]

These identities do not make d_i small. They identify it as a contraction slack for a quantum correlation with the rest of the physical block.

## 3. Exact telescoping exposes why direct summation is insufficient

Let input entropy be S, final Bob entropy S_B, final environment entropy S_E, and let the full initial reference/input state be pure. Before/after each physical-site map have the same M_i. Therefore

\[
 \sum_i(\nu_i-\nu'_i)=S_B-S,
 \qquad
 \sum_i(\chi_i-\chi'_i)=S_E.
 \tag{3.1}
\]

The first equality telescopes the entropy of all current physical sites B_<i A_i...A_L. The second telescopes the same entropy with R appended; its initial value is zero and its final value is S_E by Stinespring purity.

Thus

\[
 \sum_i d_i=S_B-S-(1-c)\sum_i\nu_i,
\]

\[
 \sum_i k_i=S_E-(1-c)\sum_i\chi_i.
 \tag{3.2}
\]

Subtracting gives

\[
 \sum_i(k_i-d_i)=S+S_E-S_B-(1-c)\sum_i v_i
 =\delta-(1-c)\sum_i v_i.
\]

Substitution into (2.2) returns the exact environmental chain identity. Hence the complete-index bound is not, by itself, the missing all-code comparison. A useful application must exploit simultaneous actual-code constraints to compare the d_i and k_i contributions, especially after the local reoptimization subtraction.

## 4. Even full singlet inputs can have extensive d_i

A particularly simple actual family rules out an all-input o(L) bound on the retained memory slack. Consider one pure two-qubit singlet, apply the noise to its first site, and take M to be the second site. R is trivial. The input conditional entropy is -1, giving nu=2. The once-noisy two-qubit state has Bell eigenvalues (4/5,1/15,1/15,1/15), so if h_P is their entropy,

\[
 \nu'=2-h_P,\qquad
 d=2c-2+h_P>0.2349.
 \tag{4.1}
\]

For ell independent pure singlet pairs, order sites pair by pair. Every pair's first-site contribution is the same d, and every other contribution is nonnegative by (2.1). Hence

\[
 \sum_i d_i\ge(2c-2+h_P)\ell>0.2349\ell.
 \tag{4.2}
\]

These are exact complete-singlet inputs. This family has T_2=0, since its reference is trivial, so it does not challenge H. It shows precisely why a coefficient improvement cannot be combined with a blanket sublinear-slack assertion.

More generally, tensor such pure singlet pairs with any positive-score flat singlet code. The resulting code remains a legitimate flat subspace of the complete global singlet. Its T_2 equals the good block's T_2, its physical length grows by 2ell, and the displayed slack remains extensive in the added part. Along an appropriate fixed positive fraction of padding, the score per total physical length remains positive. Thus positive T_2 alone does not exclude extensive memory slack either. Cross-block subtraction may cancel this padding contribution, which is why local reoptimization remains essential.

## 5. Other broad literature checked and precise limits

- M. Berta, D. Sutter, M. Walter, *Quantum Brascamp--Lieb Dualities*, CMP **401** (2023), arXiv:1909.02383, https://arxiv.org/abs/1909.02383 . Entropic/analytic duality is relevant to a variational partition-function proof. Its standard positive coefficients do not automatically tensorize the mixed-sign D_input+2D_environment-2D_Bob functional.
- D. Sutter, M. Berta, M. Tomamichel, *Multivariate Trace Inequalities*, CMP **352**, 37 (2017), arXiv:1604.03023, https://arxiv.org/abs/1604.03023 . Multivariate Golden--Thompson and recoverability remainders can bound a specified noncommutative partition function. They do not supply a code-independent candidate H or an all-code bound on its partition function.
- G. Kossmann, R. Schwonnek, *Optimising the relative entropy under semidefinite constraints*, npj QI **12**,23 (2026), https://www.nature.com/articles/s41534-026-01184-4 . Already gives convergent rigorous Frenkel-based SDP discretization. The finite test lemma in the companion note adapts this broad method to the actual same-code Gram with a separate simple geometric-grid estimate; it is not an originality claim for entropy discretization.
- J. B. Lasserre, *Global Optimization with Polynomials and the Problem of Moments*, SIAM J. Optim. **11**,796 (2001), Theorem4.2 and Assumption4.1, https://epubs.siam.org/doi/10.1137/S1052623400366802 . Supplies convergence for the compact polynomial program described in the companion note after an explicit redundant ball constraint. This is finite-n completeness with no claimed uniform level or efficient runtime.

The next actual analytic task remains to estimate full same-code threshold sums or partition functions while retaining the local comparison terms. None of the primary sources above already gives that estimate.
