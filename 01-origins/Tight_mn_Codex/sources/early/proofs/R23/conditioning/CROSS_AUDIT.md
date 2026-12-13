# A23 independent cross-audit

Performed on 2026-10-22. These are mathematical cross-checks within the collaboration, not external peer review. No actual gain-tail or capacity certificate is inferred.

## Root R23.1--18: average class randomization with quantum memory — PASS

Read `root/CLASS_RANDOMIZATION_WITH_QUANTUM_MEMORY.md` in full. The following checks are independent derivations.

1. **Diamond/Choi convention.** For unnormalized Hermitian `J`, irreducible input covariance gives `Tr_out |J|=(||J||_1/d)I`. Pure reference-input states have output `(M tensor I)J(M^dagger tensor I)`, `Tr M^dagger M=1`. Order by the positive congruence of `|J|` bounds its trace norm by `||J||_1/d`; the maximally entangled state attains this. Hermitian block dilation and Jordan decomposition extend the bound to the full diamond norm. Thus no extra factor `d` is missing in R23.7.

2. **HS spectrum and averaging.** The complete singlet conjugation representation is the inherited multiplicity-free rectangular Kronecker square. A class channel acts with scalar `chi_Lambda(g)/f^Lambda` on a rank-`f^Lambda` operator block. Hence its squared superoperator HS norm is `sum |chi|^2/f`. Uniform PERMUTATION averaging, not uniform partition averaging, gives `E|chi|^2=1`. Jensen yields the stated `sqrt(Q_n)` bound, including a supremum over class-selected inputs through the diamond norm.

3. **Reciprocal-degree tail.** For `2<=k<=11`, the first-row hook correction has logarithm at least `-k/(n-2k+1)>=-1`, since `sum mu'_j=k`. For `k>=12`, four-row Frobenius has six shifted-factorial factors bounded by `n+3`, so `f>=multinomial/(n+3)^6`. At `n>=48`, `12<=k<=3n/4<=n-12`, so binomial unimodality gives `binom(n,k)>=binom(n,12)`. The number of shapes is at most `(n+1)^3`. The resulting tail is `O(n^-3)`; the leading small-`k` terms are `O(n^-2)`. Small-`n` sign exceptions are left in the exact finite sum, as required.

4. **Actual law and entropy.** Half the diamond distance lies in `[0,1]`, so transferring its expectation to the actual endpoint law costs exactly at most total variation. Entropy continuity uses the true `A/B/E` dimensions; the no-helper coefficient is `7n`, the helper coefficient `14n`, and both have correction `5u`. The latter does not depend on the dimension of `C`. The fresh-input score and composed-channel score are correctly distinguished.

5. **What is open.** R23.18 correctly observes that endpoint flattening recovers `W=G+small` rather than bounding the initial `G`. A full-group endpoint estimate is separately necessary. A independently supplied and proved A67--72, which root audited: at `t=3(n-1) ln n`, full-group TV is explicitly `O(n^-2)`, so the actual endpoint helper-score cost is `O(1)`.

## C23.1--14 and C23.47--66: modular/Bregman structure — PASS

Read `regret/PROOFS.md` through the indicated formulas; independently expand the entropies.

For a fixed faithful reference `beta`, the modular remainder is exactly

\[
t_F(\rho)-\operatorname{Tr}\rho Z_{F,\beta}
=D_A+2D_E-2D_B\in[-D_A,3D_A].
\]

Here `Tr beta Z=t(beta)`. With quantum boundary `C`, the remainder becomes `D_CA+2D_CE-2D_CB-D_C`. Both `D_CE-D_C` and `D_CB-D_C` lie in `[0,D_CA-D_C]`, so the same `[-1,3]` constants apply to the conditional surplus. No assertion of automatic complementary channels on `CA` is needed.

For one actually shared instrument, the relative entropy of its flagged output is `D(q||r)+sum q D(eta_j||beta_j)<=D(root||beta)`. Inserting the preceding remainder into each branch yields C23.12--14 with the exact affine witness retained. It would be false to omit that witness just because the root is optimal for a different channel.

For the actual full-purifier cut price, the isometry copying its outcome gives

\[
\mathcal P=I(R:J)+2I(R:J\mid B)
=S(J)+S(J\mid BE')+2S(J\mid B)+2S(J\mid E').
\]

Every state in these four terms is a fixed linear image of the same input, proving concavity. Its homogeneous extension is concave and nonnegative. The support-face gradient therefore majorizes it and is a positive operator. The derivative constants cancel exactly in the perspective of `t`, so

\[
\mathcal L_{\mathcal I,\beta}
=\sum_j L_j^\dagger Z_{F_j,\beta_j}L_j-Z_{F,\beta}
\]

is the correct gradient, without an omitted identity term. The corresponding Bregman remainder is

\[
\mathcal B_{\mathcal P}
=D_A+D_J-D_{BE'}
+2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'})\ge0.
\]

Each sign follows from actual DPI: `A -> BE'` is CPTP, and each of the last two differences is a partial-trace deficit. Expanding the matched score identity also gives `B_P=d_parent-sum q d_branch`, so the stated `4D_root-D(q||r)` upper bound follows. One genuine composed efficient tree has one leaf instrument; differentiating its degree-one identities produces a depth-free sum of positive pulled-back gradients. Root dominance `beta>=q rho` then legitimately bounds the total expectation by `P_tree(beta)/q`. The numerator still needs an independent quantitative bound.

Full Pauli disclosure has `P=2 I(R:E)` and branch score `S(rho)`, so its Bregman remainder is `2D_A+2D_E-2D_B`. On the product support of an exact local optimizer, support-face stationarity gives `Z_(K tensor K,sigma)=2a_n I` there. Consequently C23.66,

\[
t_{K\otimes K}(\tau)-2a_n
=\mathcal B_{2\ell}(\tau\Vert\sigma)-D(\tau\Vert\sigma),
\]

has the correct sign and domain. Extending this face statement to arbitrary joint inputs or bounding its positive curvature remains an unproved extra step, explicitly retained in C's text.

## B23.2a: product-cut price and signed Bregman tensorization — PASS

Read the current general efficient-product-cut extension in `compensation/PROOFS.md`. Let `L_i=B_iE_i'` be the complement of the actual outcome-only channel. Expanding the price difference gives exactly

\[
\begin{aligned}
\mathcal P_1+\mathcal P_2-\mathcal P_{12}
={}&I(A_1:A_2)+I(J_1:J_2)-I(L_1:L_2)\\
&+2[I(B_1J_1:B_2J_2)-I(B_1:B_2)]\\
&+2[I(J_1E_1':J_2E_2')-I(E_1':E_2')].
\end{aligned}
\]

The first line is nonnegative by local CPTP processing, the next two by local partial trace. At a product faithful reference the homogeneous logarithmic gradients split. Therefore the signed Bregman remainder equals this same nonnegative price difference. This is a positive source of joint advantage, not a negative gain payment. The proof does not apply to a nonfactorizing global coherent cut or give a sign to the helper difference `P_R-P_C`.

## Shared low-information theorem and finite diagnostics

C23.28--39 agrees exactly with A31--39, including saturation of `phi`, the mutual-information budget `I(P:J)` rather than raw transcript entropy, whole-transcript charging without a depth factor, and retention of external local marginal regrets. A's verifier independently tests matched quantum-boundary identities, generic helper factor four, scalar Pauli flags, actual noncommuting polar updates, subnormalized cut stability, full-bath permutation covariance, and actual full-`S_4` Poisson mixing. It passes. These are floating diagnostics and finite-mesh maxima, not all-input optimizer certificates.

B23.5--7's new degradability obstruction is NOT audited by A in this file; root and D own that separate check. The claimed audit scope is deliberately narrower than all team results.
