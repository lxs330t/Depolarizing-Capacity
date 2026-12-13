# B23 independent cross-audit

Checked against the current A23/C23 files on 2026-10-22. An agent cross-check is an internal proof check, not outside peer review. No effective actual `T_G` bound is claimed.

## C23.1–2: modular score transport — PASS

Expanding `S(rho)-S(beta)=-D(rho||beta)-Tr(rho-beta)log beta` with coefficients `2,-2,-1` gives exactly `D_A+2D_E-2D_B`, so the interval `[-D_A,3D_A]` has the correct signs. For an untouched quantum boundary, subtracting `D_C` from each divergence gives the same constants with `D_CA-D_C`. Keeping `C` in both output maps is essential. The affine modular term cannot be removed without stationarity on the declared support face.

## C23.3: common-instrument transport — PASS with the stated composition scope

For the single ROOT-to-leaf input instrument, relative-entropy data processing gives `sum_h q_h D(eta_h||beta_h)<=D(rho||beta)-D(q||r)`. Hence the nonlinear remainders can be paid once. Applying this bound separately to every prefix would repeat a remaining budget rather than telescope DPI decrements. The unbounded affine operator and branch-ceiling inflation remain unpaid; small root divergence is not a gain converse. The same caution applies if endpoint conditionings do not form a genuinely composed experiment.

## C23.9: concavity and the positive price gradient — PASS

For the complete copied-cut isometry `U:A->BJE'`, purity gives

\[
 I(R:J|B)=S(J|B)+S(J|E'),\qquad
 I(R:J)=S(J)+S(J|BE').
\]

All right-side output states depend linearly on the input, so conditional-entropy concavity proves input concavity of `P`. The expression is nonnegative. Its degree-one perspective has gradient `L_beta` that majorizes it, and Euler's identity yields `Tr(beta L_beta)=P(beta)`. Since `Tr(X L_beta)>=P_hat(X)>=0` for every positive input in the declared face, `L_beta>=0`. For general efficient nonprojective filters, one must keep an additional outcome copy in `E'` to make `JRB` genuinely classical; B13a makes this explicit. Orthogonal projectors already encode the copy in orthogonal residual bath sectors, as in C23.47.

The exact Bregman remainder in C23.55 has been independently re-expanded:

\[
 B_P=D_A+D_J-D_{BE'}+2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'}).
\]

Every displayed difference has the claimed DPI sign. Comparing with the score remainders gives `B_P=d_root-sum q d_branch`, and the safe upper bound `4D_A-D(q||r)` follows from their already checked intervals. There is no output-dimension factor.

## C23.58–61: one actual tree ledger — PASS

For a genuine efficient matched tree, telescoping the weighted node score identities gives `P_tree(rho)=sum_h q_h P_h(eta_h)`. Taking the derivative of the degree-one perspectives at the ROOT gives exactly `L_tree,beta=sum_h K_h^dagger L_h,beta_h K_h>=0`, without a depth factor. If `beta>=q rho`, operator positivity gives `Tr(rho L_tree,beta)<=P_tree(beta)/q`. This is a real payment ONLY if the numerator and domination constant are independently controlled. An unknown joint regret or unknown leakage modulus cannot be called known by this identity.

The leakage relation is also correct:

\[
 P(\rho)=2I(R:E)-I(R:J)-2\sum_jq_jI(R_j:E_j)\le2I(R:E).
\]

The input entropy decrease is precisely `I(R:J)`, and each conditional environment is the matched true bath. Full Pauli disclosure attains equality. This supplies a physical majorant but does not give an effective leakage speed at near-optimal roots.

## C23.62–68 and B23.2a: signed tensorization — PASS

At a product reference all modular logarithms split, so the affine gradient cancels against the marginals for arbitrary joint variations. The signed Bregman difference equals `P1(tau1)+P2(tau2)-P12(tau)`. B independently derived its three-term nonnegative decomposition for ALL product matched cuts, and C independently checked it; the formula is now unified as B13c / C23.64. Scalar Pauli flags reduce it to `2(U_B+C_E)`.

For full Pauli disclosure `P=2ell`, and its exact Bregman remainder is `2D_A+2D_E-2D_B`. At a product exact optimizer, stationarity on its support face gives `t(tau)-2a=B_(2ell)(tau||alpha tensor alpha)-D(tau||alpha tensor alpha)`. The proposed curvature estimate is still OPEN and only covers that face. The support-safe comparator `tau1 tensor tau2` correctly restores the local deficits and covers all joint inputs; its resulting identity is equivalent to the known interaction-minus-deficits formula, not an additional upper bound.

## A23.3–4 / B23.3: low-information Pauli flags — PASS

The sequential coupling preserves the unconditional product Pauli marginal. Bits-to-natural-log Pinsker yields the factor `ln(2)/2`. The saturated four-letter entropy `phi` is necessary above `3/4`. The displacement-controlled-unitary identity holds with the ENTIRE reference retained, and gives score cost `2H(displacement)`; the quantum helper needs `4H(displacement)`. Averaging BEFORE maximizing controls branch ceiling inflation, and the matched identity makes local regret plus logical price nonnegative and jointly paid. The two-block physical dimension and flag information both double, yielding cost `2 epsilon`; thus `|G-bar G|<=2epsilon`, with no missing factor two or repeated tree-depth payment.

## Independent checks received for B's main obstruction

Root independently derived a negative-coherent-information four-spin witness via newborn bath support. B's simpler replacement-mixture bath proof was then independently checked by D: the actual complementary channel can be represented with a coherent mixture flag and then locally dephased for a lower bound; this does not give a free flag to Bob. D also checked the Markov-chain direction in the quantum-flag CMI upper bound and the Winter continuity estimate on the rank-`2^m` tiled reference. D reports PASS for B28–B48. Its proof notes are in `../audit/PROOFS.md`, D23.8. The theorem's classical-error-controlled extension scope is essential.

The finite B verifier additionally checks scalar and nonscalar actual product bath cuts, the three-term signed price formula, nonorthogonal pure/mixed quantum flags, and the physical replacement component. Maximum algebraic residual in its four noise cases is `3.81e-14`; this is diagnostic evidence only.
