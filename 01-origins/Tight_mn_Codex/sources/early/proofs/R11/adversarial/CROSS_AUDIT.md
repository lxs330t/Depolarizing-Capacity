# Round 11 D independent cross-branch audit

Date: 2026-10-20. This records exact claims actually checked; it is not a blanket verification of unread material.

## A: environment erasure postprocessing

PASS on the proposed interface `delta>=E_S I(R:A_S)>=[S-L(1-2q)]_+`, q=4p/3. D independently reconstructed the nonminimal Stinespring branch argument, the minimal-to-nonminimal environment isometry, the restriction that the flag is available only to E, and the nested-subset entropy bound. Full derivation appears in D PROOFS.md Section 9.

PASS on the proposed stabilizer/inner-singlet obstruction to a strong erasure-certificate lower bound: N multiple four, N>=4096, K=floor(N/4), d=floor(N/32), inner A4 encoding. The random-Clifford normalizer probability is at most `2^(K-N+1)` for each fixed Pauli. The Hamming volume is at most `2^(Nh4(1/32))<2^(N/2)`, so the union bound is below one. Inner regions of at most one site are replacement channels. Fewer than d inner blocks with at least two copied sites cannot reveal the logical reference because the outer code corrects d-1 erasures. For q<=1/64, b<=6q²<=3/2048 and d/N>=1/64=32/2048; Hoeffding gap 29/2048 is correct. The claimed J_q upper bound is a certificate limitation, not an upper bound on actual delta.

## B: exact relative-entropy and subcode interfaces

PASS after reading B PROOFS.md Sections 0--3: complete-support handling, input S_n irreducibility, covariance of both true outputs, scalar modular expectations by Schur's lemma, and the exact identity

`t(tau)-t(Omega)=D_A-2D_B+2D_E`

are valid. Its range `[-D_A,3D_A]` and the general-reference G_sigma/zeta_sigma identity are valid with the stated support restrictions. The fully replacing Bob channel verifies the claimed sharpness of 3 for general irreducibly covariant channels; this is not an actual-small-p depolarizing counterexample.

PASS on the subcode entropy algebra: `t(P)=sum lambda t(P_j)+2chi_B-2chi_E-H(J)`, and `kappa<=2H(J|E)-H(J)`. The identity `t12-t1-t2=I_A-2I_B+2I_E<=3I_A` gives the stated low-MI loss after the inherited local flattening and exact-k expurgation budgets. The full-score negative-remainder treatment handles pure entangled rank-one input without an artificial large MI cost.

ONE QUANTIFIER CORRECTION REQUESTED: B5.7's bound on r_j requires u_j at least the explicit B4.3 marginal baseline, or replacing the supplied u_j by its maximum with that baseline. B5.6 itself is valid for arbitrary certified u_j>=0; B5.8 is valid by choosing the baseline. This correction was sent to B before integration.

CORRECTION RESOLVED: B explicitly incorporated the maximum with the marginal baseline before using B5.7. It also clarified that the nested-flat input Holevo bound, rather than the entropy of the decomposition label, pays for pointwise flattening.

PASS on the exact-k no-product-vector construction: T has codomain dimension 2d-1 and rank 2d-1. Its kernel has dimension (d-1)^2 and contains no nonzero product vector by polynomial multiplication in C[z]. First-anticlique compression preserves the no-product-vector property while imposing physical KL conditions. Its high rank then places it in the near-uniform region covered by B's separate external-reoptimization theorem.

PASS on B's state-continuity loss `14n epsilon+5h2(epsilon)`: the joint input, Bob and true environment dimensions are bounded by `2^(2n),2^(2n),2^(4n)`, respectively, and t has coefficients -1,2,-2.

## B independently reviewed D

B reported a full check of D PROOFS.md Sections 3--10. In particular it checked first-anticlique rank versus score-preserving extraction are used separately, the same global correction radius in the positive-score tensor construction, MI/defect invariance under independent quantum components, and the pure-padding local replacement giving M with r=0. It also checked the explicit N/32 score and N/(2048m) rank constants. B requested clarification that only D's base family has negative score; D's introduction was corrected accordingly.

## A additional interfaces

PASS after reading A PROOFS.md Section 5.1: the maximally mixed singlet environment entropy deficit is at most r_n; the erasure Bob deficit is at most r_n and its environment entropy is at most the uniform reference entropy. Hence `Ic_M>=n(1-2q)-r_n`, and the stated lower bound on the discarded-CMI sharing follows. Its rank-one joint test lies in every exact-error-set class, but has score zero and is not a main-M counterexample.

PASS after reading A Section 6.4: physical correction radius at least N/256 implies a correctable error fraction at least 1/1024. At p<=1/4096, Hoeffding gap 3/4096 gives `epsilon<=exp(-9N/2097152)`. The explicit startpoint ensures z=sqrt(epsilon)<=1/2. Entanglement fidelity, trace-distance continuity on the decoded D-dimensional output and coherent-information data processing give `delta<=3Kz+2h2(z)` with the stated constants.

PASS after reading A Section 9: the boundary cloner isometry has B_1 and B_2 marginal contractions 2/3 (off-diagonal coefficient 4/6 and populations 5/6,1/6), so N_(1/4) is antidegradable. The mix weight a=1-4p is correct. The flagged comparison admits independent-of-input branch probabilities and matching B/E flags. For each pattern the exact correlated-input formula `Ic=S(A_G)+Ic(tau_C,A_C)-I(A_G:B_C)` is correct; antidegradability makes its last two contributions nonpositive. The input-dependent subset-entropy leakage certificate, its exact missing terms and the coarse remaining linear gap all follow. No flag has been given to the real protocol.

## Root BKM correlation interface

PASS after reading all of root/BKM_CORRELATION_INTERFACE.md. The support inclusion `supp rho subset supp rho_1 tensor supp rho_2` holds by positivity and vanishing kernel diagonal blocks. For s<1, the input and both channel output supports are fixed and faithful after compression. H is Hermitian and traceless, with zero half marginals. All three entropy first derivatives at s=0 vanish because their reference state is a tensor product of the fixed marginals. The second derivative has the displayed signs `+g_A-2g_B+2g_E` and factor 1/ln2. Each of the three nonnegative weighted integrals separately equals its finite mutual information, so monotone convergence applies term by term as z increases to one, even if the endpoint state is rank deficient. The signed curvature integral need not be pointwise positive. Identity-channel and replacement-channel sign checks pass. The logical-reference KL zeros do not imply physical-state low-degree Fourier zeros. This is a correct exact dictionary, not a new capacity upper bound.

## Actual single-qubit shadow boundary

PASS by independent derivation, detailed in adversarial/SHADOW_AUDIT.md. D and C obtained the same all-map reduction, outer Choi spectrum and positive dual/SOS certificate before comparison, with opposite but compatible skew-coefficient conventions. Unbiasedness plus outer positivity forces unitality because the canonical environment of I/2 is faithful. Covariant averaging preserves outer CP: under matrix-unit vectorization the added covariance term has Choi `(I_A tensor T^dagger)(C_M tensor I_(E'))(I_A tensor T)`, without an input transpose. The covariant HP map has exactly three real vector coefficients. The outer Choi has eigenvalues z-v (four), z+2v (two), and zero (two). The positive dual identity proves the target depolarizing contraction is at most the actual physical clone's contraction; scaling the clone gives the converse feasibility statement. This closes a precisely defined single-qubit statistical comparison problem and does not prove M.

## Scope

None of these cross-checks proves the all-code M bridge, its uniform effective asymptotic envelope, or a new tight depolarizing capacity formula.
