# Main report mathematical audit A

Audited source: research_round11/report/round11.tex.

Audited SHA256:
4163d62b3d8a21db4813e2ff320e2e0b2e7d4c7e6630221e42e08b68114c0bd2

Result: **PASS for mathematical statements and scope in this snapshot.**
This is internal mathematical review, not external validation or peer review.

The final snapshot adds only the inspected layout controls tocdepth=1, a directory page break, and compact bibliography spacing to the mathematically reviewed 9da7bb2d419bc2f8223836f1482e643586d561d58f448b9ccb392bc5eb1cd9d8 source.

## 1. Material actually reviewed

I read the complete main TeX source, including the final antidegradable-flag certificate, actual eight-spin calibration, one-qubit complete-shadow theorem, analytic SOS and robust CP-tolerance statement. I compared it with:

- leakage/PROOFS.md, Sections 3--7 and 9;
- local_codes/PROOFS.md, especially supported reference templates, flat-code selection, score-aware partitions and the actual eight-spin construction;
- converse/PROOFS.md and converse/SHADOW_CURVE.md, including the reference-variance/outer-CP equivalence;
- adversarial/PROOFS.md, Sections 3--10, including all positive-score family constants;
- research_round10/coding/PROOFS.md, Section 4, for the certified actual A_4 interval seed.

Historical equivalence of the original one-way problem and the regularized score is explicitly labelled inherited. This review checks consistent use of that interface, rather than claiming a fresh proof of every historical reduction.

## 2. Omissions found and corrected

Two omissions in an earlier draft were reported to root and are fixed in this snapshot.

1. The reference-template paragraph originally left S_i undefined and did not restrict lambda_max(G_sigma) to supp sigma. It now states the support assumptions and restrictions needed for the logarithms and finite zeta bound.
2. The original product-block sentence omitted the parent joint-KL condition. It now explicitly requires joint KL and states local-factor inheritance before asserting a zero branch residual.

There are no outstanding mathematical corrections from this review.

## 3. Objects, parameters and rate interface

- p is total nonidentity Pauli error probability; q=4p/3 is replacement probability.
- Local n is even, n>=4; joint inputs are A_n tensor A_n, not the entire A_(2n).
- Complete references, genuine environments, all multiplicities and degenerate KL coefficients are retained.
- The known overhead follows from g(B_(2n,k_n))<=sqrt(n)/2+2log(2k_n+1)+log e and c_(d_n²)<=1+log(n+1). The convenient displayed sqrt/log bound holds also when k_n=0.
- M requires an effective normalized geometric tail. The report does not promote qualitative o(n) into a computable blocklength modulus.

## 4. Actual environmental certificates

The five-Kraus environment block is q delta_(ik) X_(jl)/2. Tracing i yields qX without a transpose. A nonminimal environment is related by an isometry to the canonical environment; it is not identified with it. Equality of linear maps retains arbitrary R.

The copied-subset label is independent of R, giving exactly the average I(R:A_S). Purity and nested Bernoulli coupling give

J_q=logD-L(1-2q)+E[|C|-S(A_C|A_S)].

The conditional entropy deficit equals a relative entropy with the stated sign and support. The equality delta=J_q+I(R:H|Z) is a chain rule after dilating the postprocessing; H is not granted as an operational resource.

The antidegradable comparison is valid even with entangled A_G and A_Gc:

Ic(id_G tensor N_(1/4) on Gc)
=S(A_G)+Ic(tau_Gc,N_(1/4) on Gc)-I(A_G:B_Gc)
<=S(A_G).

Both complementary flags are retained when averaging and their entropy cancels. Forgetting Bob's comparison flag only decreases Ic. The resulting input-dependent ell lower-bounds actual delta. Its coarse Q<=1-4p consequence is labelled known. The rank window follows from t<=min(S,4n(1-4p)-S) and may remain linearly wide.

## 5. Local reference and score-aware partition checks

Irreducible covariance makes the output cross entropies constant, giving exactly

t(tau)-t(Omega)=D_A-2D_B+2D_E,

with bounds [-D_A,3D_A] by data processing. The corrected support restrictions make the arbitrary-sigma expansion and zeta bound legitimate. Product-reference relative entropy necessarily retains I(A_1:A_2), which the report does not discard.

For the partition theorem, one first chooses an input partition and one actual local pair per branch. A branch whose local pair score is at least its weighted average then exists. This is not a single pair asserted to work for every branch or p. The exact mixture term is 2chi_B-2chi_E-H(J).

Selecting the better of the pure baseline and the marginal-derived baseline proves

r_j<=min(t_j,3v_j+2c_d+2g_l).

Negative residuals are preserved. Pure entangled rank-one branches are correctly handled at zero cost. Product-block zero residuals now have the requisite parent joint-KL hypothesis. The random erasure-position flag is not confused with the input subcode label.

## 6. Public-correlation and positive-score construction

The worst-case label error is uniform in p. Complementary Uhlmann fidelity bounds each one-half off-diagonal map by 2sqrt(delta_g). Two halves multiply this to 4delta_g. Positivity gives sum_(x!=y)|sigma_xy|<=D_g-1, yielding the stated uniform half trace distance 2D_g delta_g for all subcodes.

The local marginals are exactly diagonal. The rank lower bound belongs to the first scalar-compression extraction, not a near-score partition piece. q_x<=1/r gives H(q)>=logr; the sublinear difference H(q)-logr gives I_B/I_A->1.

In the positive-score family both components use the global k_N. The common component uses first extraction; the quantum component uses near-score selection. Tensor products of their scalar compressions yield the global exact-k_N code.

The A_4 seed really is a full A_4 flat input and its score exceeds 1/5 uniformly on p<=1/20, by the inherited interval certificate and physical noise degradation.

At g>=2^24 m, N=8mg>=2^27m². The claimed positive-score estimate follows from

(1/20-1/(1024m))N-6sqrt(N)-2>=N/32,

using 1/20-1/1024-1/32=91/5120. The rank lower bound N/(2048m) follows from sqrt(N)>=5120m. The common component is strictly negative at this starting point, so its replacement by a pure singlet proves the zero-remainder M certificate.

These constants are conservative but valid. The report does not claim the family is near-optimal or improves a capacity lower bound.

## 7. Other finite-block and symmetry obstructions

- The convolution-kernel construction has dimension (d-1)² and no nonzero product vector; scalar-compression subcodes retain that property. External local reoptimization remains allowed.
- The full-singlet score formula has the correct +c_n input term and -2D_B+2D_E output terms. Hashing and rate faithfulness give only a non-effective asymptotic averaging-loss statement, as labelled.
- The rank-deficit exclusion follows from t12<=2t(Omega)+3Delta. Near-full-rank coverage is not promoted to capacity-scale coverage.
- For the five-qubit erasure example, the environment mutual information is zero for at most two erased sites and 2 bits otherwise. Thus t5=1-4Pr(Bin(5,epsilon)>=3); at epsilon=1/3 the tail is 17/81, giving 13/81. This is labelled a different-channel method obstruction.
- For the actual eight-spin example, P=(I+Y tensor Y)/2 anticommutes with the four nonidentity compressed generators, while local A_4 exact-one-error codes have rank one. epsilon<=28p², entropy concavity and quantum Fano give the stated score. At p<=1/128, epsilon<=7/4096; h2(epsilon)<(7/4096)(10+3/2) and log3<2 yield the conservative 3893/4096 constant. k=1 is correctly distinguished from k_4=0.

## 8. Complete-shadow theorem: independent analytic checks

### Complete-reference meaning and unitality

I checked the auxiliary source's variance identity by expanding the reference blocks:

Tr[(id tensor N)(rho)Y²]
=sum_(ijk)Tr[N(rho_ij)Y_jk Y_ki].

Taking v_k=sum_i |i> tensor |Y_ik>> reproduces the outer-map quadratic form because the Hilbert--Schmidt inner product has the cyclic order Tr(omega F_j F_i^dagger). Conversely, adding one unused reference basis state realizes arbitrary Hilbert--Schmidt test vectors as off-diagonal blocks of a Hermitian observable. This proves the stated variance/outer-CP equivalence rather than merely an unextended variance test.

At p>0 the reference environment state is faithful. Unbiasedness gives Tr(MY)=1 and defect positivity gives Tr(MY²)<=1; hence Tr(M(Y-I)²)<=0 forces J(I)=I without assuming positivity of J.

### Twirling and Choi spectrum

The Choi matrix of tau -> L_(M tau) is PSD because left multiplication is a matrix amplification of M. The report's congruence-Jensen formula therefore preserves the entire outer CP condition. Scalar Jensen alone would not establish this.

After unitality, the covariant adjoint-preserving lift has exactly three real vector coefficients. The unbiasedness equation eta=2abc+2b²d has the correct sign and normalization.

The HS order matters: <F_i,L_omega F_j>=Tr(omega F_j F_i^dagger). With that order, the reduced Choi block is zI_6+vQ, Q=sum_i sigma_i^T tensor T_i. Pauli multiplication and spin-one commutators give Q²=2I+Q and TrQ=0. Its eigenvalues are -1 fourfold and 2 twofold. Therefore F1=2(z-v), F2=2(z+2v), as stated.

### SOS identity

With x=c-1 and y=d-1, the two SOS brackets simplify to

B1=-2a²x+(2ab-4b²)y,
B2=-2x-4(b²+ab)y.

The multipliers obey

lambda a²+mu=ab,
lambda(ab-2b²)-2mu(b²+ab)=-b².

Thus lambda B1+mu B2=-2abx-2b²y=eta_star-eta. Both multipliers are positive on 0<p<=1/4. This proves the necessary bound for the entire parameter interval.

At c=d=1,e=0 both F_i vanish. The lift J_i=A_i+T_i satisfies J_iJ_j=delta_ij I+i epsilon_ijk J_k and is a unital *-homomorphism. Its adjoint is CPTP and attains the physical clone. Additional physical depolarization covers all smaller nonnegative eta.

### Robust tolerance

For the explicitly unnormalized input Choi convention, C_Delta>=-epsilon I gives F_i>=-2epsilon. The same SOS yields eta<=eta_star+2(lambda+mu)epsilon. Writing t=b/a in (0,1/3],

lambda+mu=t(1+t)/(1+t+2t²)<=2/7.

Its derivative numerator is 1+2t-t²>0. Hence the 4epsilon/7 bound is valid. Exact unitality and unbiasedness are retained; the report does not apply it to arbitrary approximately unital lifts.

The theorem is restricted to one unrestricted physical input qubit. The report explicitly does not extend it to block-restricted K_n or claim a new tight capacity bound.

## 9. BKM and finite-block computability

The interpolation fixes both marginals, so all first derivatives at the product reference vanish. The score Hessian coefficients are +1,-2,+2 for input, Bob and environment BKM forms, matching the report. Supports are controlled for s<1. Each nonnegative weighted term integrates separately to a finite relative entropy/mutual information, so the signed endpoint limit is justified.

The KL equations define compact semialgebraic rank strata over algebraic coefficients. The uniform entropy polynomial approximation remains valid at eigenvalue zero. Quantifier elimination can optimize approximants and sample exact feasible algebraic projectors, without a spectral gap. The report does not assert efficiency, arbitrary entropy-equality decision, or an asymptotic stopping blocklength.

## 10. Final scope check

The abstract and final table consistently distinguish proved finite-block theorems, class-specific compensation, failures of shortcuts, the solved single-qubit shadow subproblem, and the still-open effective all-code M. No new final numerical capacity interval, analytic tight formula, all-code coverage theorem, or external proof verification is claimed. Finite certificate checks are not substituted for all-blocklength proofs.
