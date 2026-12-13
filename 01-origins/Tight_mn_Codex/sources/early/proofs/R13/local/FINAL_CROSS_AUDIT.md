# Final independent C cross-audit

Scope: entropy/SECOND_PASS.md S24–S33; root/BRIDGE_AND_TAIL.md I4; root/CROSS_FIELD_SCOPE.md X1–X2. No new tasks or claims are added by this audit. Verdict: PASS with the scope restrictions already stated in the audited text.

## 1. RLD–BKM logarithmic kernel and curvature

PASS. At the flat input τ=I_D/D, polar decomposition of the injective Kraus reshape gives E equivalent to J/D and the perturbation equivalent to Y=√J X√J, X=Δ⊗I_B. The BKM divided difference scales by D, producing precisely the factor Dh_ih_j in S27. Directly,

\[
g_E^{\rm RLD}(Y)=D\operatorname{Tr}(JX^2)
=D\operatorname{Tr}\Delta^2=g_A(\Delta),
\]

using Tr_B J=I_D. Symmetrizing the RLD eigenvalue coefficient gives D(h_i+h_j)/2, so its difference from BKM is exactly the k(h_i,h_j) of S28–S29, without a missing factor of two.

The pointwise scalar identity behind the integral is

\[
[(1-s)a+sb]-\frac{ab}{(1-s)b+sa}
=\frac{s(1-s)(a-b)^2}{(1-s)b+sa}.
\]

Integrating its arithmetic term and reciprocal term gives (a+b)/2−ab(ln a−ln b)/(a−b); substituting s↦1−s yields the denominator in S29. Thus k≥0 and k(a,a)=0. The matrix factors Tr(Π_iXΠ_jX)=||Π_iXΠ_j||_2² are nonnegative because X is Hermitian. The commutator form S29a correctly uses the Hilbert–Schmidt inner product on an anti-Hermitian commutator, so its eigenbasis terms contain squared absolute entries, not an incorrectly signed square.

S30 follows from h_min≤(1−s)h_i+sh_j≤h_max and integral s(1−s)=1/6. The score Hessian is (g_A−2g_B+2g_E)/ln2. Substituting g_E=g_A−Q_E gives exactly 3g_A−2g_B−2Q_E, with both signs as in S31. At a flat local maximum, Hessian nonpositivity yields Q_E≥3g_A/2−g_B≥g_A/2 by BKM data processing. The nonflat correction +2Q_A is also correct and cannot be omitted.

## 2. Integrated flat-to-state contraction defect

PASS. Along τ_s=π+s(ρ−π), π=I_D/D, τ_s commutes with Δ=ρ−π. Hence Q_A=0 for every s<1. RLD preservation then gives Q_E(s)=g_A(s)−g_E(s). Subtracting the two exact BKM integral formulas gives S33 with the factor 1/ln2 and weight 1−s.

The endpoint justification is sound: 0≤Q_E(s)≤g_A(s). The latter weighted integral is ln2 D(ρ∥π), which is finite even for singular ρ. Consequently dominated integrability of the nonnegative difference is sufficient; no invalid cancellation of divergent integrals is used. The kernel at general s has the actual varying output spectrum, as the text explicitly requires. This remains an exact entropy-level dictionary and necessary optimizer condition, not the missing effective gain bound.

## 3. Accumulated technical-error constant

PASS. The lower child bound m(L)≥L/2 implies e_{m(L)}/L≤4/L³. Reversing a fusion path whose children satisfy L_{i+1}≤3L_i/4 gives L_i≥(4/3)^{q−i}N. Therefore

\[
\sum_{i<q}\frac{e_{m(L_i)}}{L_i}
\le\frac4{N^3}\sum_{j\ge1}(3/4)^{3j}
=\frac4{N^3}\frac{27}{37}
=\frac{108}{37N^3}<\frac3{N^3}.
\]

This is uniform in path length and retains one parameter p along the path. It pays the stipulated technical precision e_n; it does not construct or bound the physical residual r_n. The conditional status of the capacity bracket is correctly retained.

## 4. Permutation twirl and replacement-model error

PASS. Irreducibility of the singlet multiplicity Specht representation gives T_A(X)=Tr(X)Ω_n. Physical permutation covariance gives T_B K=K T_A, so the composed channel is exactly the replacement channel Tr(·)K(Ω_n). A subsequent conversion that factors through T_B is likewise input independent. This applies to the specified loss of multiplicity information, not every possible CV encoding.

The collective-spin claim is consistent: total-spin polynomials commute with every physical permutation, so their output statistics are determined by the same twirl and cannot distinguish these singlet inputs. The argument does not replace the full multiplicity space by its polynomial-dimensional representation carrier.

For a D-dimensional replacement model followed by any deterministic decoder, the reference/output state on a maximally entangled test input is I_R/D⊗σ. Its overlap with Φ_D is exactly 1/D². Testing the projector Φ_D therefore gives trace distance at least 1−1/D², and the same test lower-bounds half the diamond distance. The dimensions, normalization and inequality directions in X2 are correct.

Overall: all audited formulas and constants pass. The text correctly excludes the specified shortcuts while leaving open actual weighted Umegaki/BKM comparison, controlled external reencoding, and the physical accumulated tail.
