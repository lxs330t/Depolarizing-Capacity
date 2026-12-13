# Exact operator interface for the remaining correlation-versus-local-slack problem

Status: a rigorous dictionary and sign/support audit, not a new upper bound on the main residual. All information logarithms are base 2; BKM derivatives use natural logarithms and carry 1/ln(2).

## 1. Objects and the exact entropy identity

Let K:A->B have a fixed Stinespring complement Kc:A->E. For an arbitrary joint input rho on A1 tensor A2, set rho_i=Tr_(other)rho and sigma=rho_1 tensor rho_2. Let B1B2 and E1E2 be the outputs of K tensor K and Kc tensor Kc. Write

 t_K(tau)=2S(Ktau)-2S(Kc tau)-S(tau).

No rank, error-correction, covariance or noise assumption is needed for this section. Expanding mutual information gives

 t_(K tensor K)(rho)-t_K(rho_1)-t_K(rho_2)
 = I(A1:A2)_rho-2I(B1:B2)+2I(E1:E2).                 (1)

If a=max_tau t_K(tau), the nonnegative local slacks s_i=a-t_K(rho_i) yield

 t_(K tensor K)(rho)-2a
 = I_A-2I_B+2I_E-s_1-s_2.                           (2)

Thus a correlation-only contraction theorem would discard exactly the terms which pay for public classical correlations. The Round 11 actual singlet counterfamilies retain those correlations and are resolved by legal local reoptimization; they do not violate (2) or the target M.

## 2. Support control along a correlation segment

Let H=rho-sigma and omega_s=sigma+sH for 0<=s<1. The partial traces of H vanish. First,

 supp rho subset supp rho_1 tensor supp rho_2 = supp sigma.

To prove this, if v belongs to ker rho_1, then the positive operator (|v><v| tensor I)rho(|v><v| tensor I) has zero trace, hence vanishes. Positivity also eliminates its cross terms with the orthogonal block. Do this for both marginals. On the support S=supp sigma, sigma is faithful and omega_s >=(1-s)sigma>0. The output supports are fixed for s<1 because omega_s and sigma dominate each other up to positive finite constants. Therefore all logarithms and BKM maps below are defined on these fixed input/output supports. No assumption of a faithful rho at s=1 is needed.

## 3. Exact BKM curvature integral

For a positive definite X on its support, define

 T_X(Y)=integral_0^infty (X+uI)^(-1)Y(X+uI)^(-1)du,
 g_X(Y)=Tr[Y T_X(Y)].

This is the Frechet derivative of ln X: diagonalize X, differentiate the scalar resolvent identity for ln X, and integrate entrywise. Consequently

 d^2/ds^2 S(X+sY) = -g_(X+sY)(Y)/ln 2

when Tr Y=0 and the segment stays faithful. Set K2=K tensor K, C2=Kc tensor Kc. Differentiating t along omega_s gives

 d^2/ds^2 t_(K2)(omega_s)
 = [g_(omega_s)(H)-2g_(K2 omega_s)(K2 H)
                         +2g_(C2 omega_s)(C2 H)]/ln 2.             (3)

The derivative at s=0 vanishes. For example log sigma=log rho_1 tensor I+I tensor log rho_2, and Tr H times either summand is zero. The same argument applies to K2 sigma=(K rho_1) tensor (K rho_2) and C2 sigma, because their segment marginals are fixed.

Taylor's integral formula for 0<z<1 gives

 t_(K2)(omega_z)-t_(K2)(sigma)
 = integral_0^z (z-s) [g_(omega_s)(H)
          -2g_(K2 omega_s)(K2H)+2g_(C2 omega_s)(C2H)] ds/ln 2.

Each positive term has a finite weighted integral to 1: applying the same formula to -S and using the zero first derivative shows its integral is the corresponding mutual information. Continuity of entropy and positivity permit monotone convergence term by term. Hence

 I_A-2I_B+2I_E
 = integral_0^1 (1-s)[g_(omega_s)(H)-2g_(K2 omega_s)(K2H)
                                      +2g_(C2 omega_s)(C2H)] ds/ln 2.       (4)

Equations (2) and (4) identify the exact remaining requirement:

 integral_0^1 (1-s) curvature_defect(omega_s,H) ds/ln 2
 <= s_1+s_2+e(n).                                            (5)

A proof of (5) for the actual constrained inputs would close the mixed-state residual. At present this inequality is UNPROVED. Replacing its right side by zero, or proving an ordinary one-system norm estimate, is not justified.

## 4. Sign and failure checks

For K=id with constant complement, (3) reduces to -g_(omega_s)(H)/ln 2; (1) is -I_A, as expected from t=S. For K the complete replacement channel, the complement is the identity up to a constant ancilla, so the curvature is +3g/ln 2 and (1) is +3I_A, as expected from t=-3S. These tests fix the signs and coefficients.

Even exact degradability does not generally make this tilted score additive. Round 11 converse/PROOFS.md proves an explicit five-qubit erasure-code activation on the entire parameter interval [1/4,1/3]. Thus the usual coherent-information additivity theorem cannot replace the local-slack analysis in (5).

## 5. What the actual KL zeros do and do not say

For a flat code rho=P/D and an encoding W, exact-k KL gives centered logical compressed blocks

 Xi_(mu,nu)=(W^dagger V^dagger U_nu^dagger U_mu VW)^T
                 -Tr(W^dagger V^dagger U_nu^dagger U_mu VW) I_D/D =0

when weight(U_nu^dagger U_mu)<=2k. This is a statement about dependence on the COMPLETE logical reference. It does not say that the physical density matrix has vanishing low-weight Pauli coefficients. Scalar compressions can have nonzero scalar c_X.

A minimal check: a one-dimensional physical singlet code satisfies every KL scalar condition, while for its first two spins Tr[rho sigma_1^a sigma_2^a]=-1 for a singlet pair. Thus a low-Fourier-degree cutoff on the physical rho cannot be inferred from the centered-Gram zeros. Likewise H=rho-rho_1 tensor rho_2 has zero half marginals, but its cross-half low-weight physical correlations need not vanish. Any Boolean/CV/hypercontractive transfer must first preserve the correct logical-reference object, and then establish the complete weighted BKM estimate actually used in (5).

## 6. Primary-source applicability

Zhu and Wang, arXiv:2607.24693v3, *Quantum incapacity from observable shadows* (2026-10-05), Eqs.(1)-(5), Proposition S4 and Theorem S5, supply a known complete observable-variance -> outer-CP-defect -> BKM -> relative-entropy route. This is the closest inspected literature architecture to (3)-(5). The paper proves a qutrit zero-capacity theorem; no claim that its shadow map or zero-capacity premise applies to the positive-capacity depolarizing interval is made here.

Hirche, Rouze and Stilck Franca's complete less-noisy framework, cited and explicitly reconstructed in that paper Section S2.1, explains why arbitrary quantum references are needed for tensorization. Ordinary no-reference comparisons do not control the required cross terms. Beigi, arXiv:2105.00462v2, proves improved depolarizing hypercontractivity, but a Schatten/ordinary entropy estimate does not alone establish (5). Cao and Lu, arXiv:1904.06562v2, prove specified quantum chi-square tensorization, not an automatic Umegaki bound with local optimization slacks.

The integral dictionary above is derived directly; it should be catalogued as an exact interface rather than a new entropy inequality or a completed capacity converse.
