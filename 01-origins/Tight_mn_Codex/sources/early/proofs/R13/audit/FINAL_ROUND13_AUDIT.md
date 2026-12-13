# Final Round 13 independent audit

Auditor: D branch. This is an internal mathematical audit, not external peer review. It checks the final second-pass additions and the main-report claims against their displayed proofs. It does not certify the open tight-rate conjecture.

**Overall result: PASS for the stated results and their explicit scope.** No sign, support, normalization, or resource error was found in the final derivations inspected below. Two wording/scope refinements were sent to the root: a known starting threshold is necessary for an effective conditional tail, and the extensive wrong-metric obstruction should name the particular marginal-referenced BS/maximal divergence rather than exclude RLD tools generally. Both refinements have been incorporated and the final wording was rechecked: C S6 supplies a known n0, and the overview explicitly distinguishes fixed-marginal BS/Dmax replacement from useful RLD–BKM tools. An earlier literature-row wording was also narrowed: positive curvature of t at a moderate-noise seed disproves concavity of t, not convexity of t on that same interval.

## 1. B second pass: maximal preservation and the nearoptimizer obstruction

Read: `entropy/SECOND_PASS.md`, including S1–S33.

For the actual complement, `Phi(X)=M(X tensor I_B)M^dagger`, the matrix M is injective at p>0 and `Tr_B M^dagger M=I_A`. On the support of sigma, the map

\[
V=(\Phi\sigma)^{-1/2}M(\sqrt\sigma\otimes I_B)
\]

is unitary between spaces of equal finite dimension. Thus its relative output operator is unitarily equivalent to `(sigma^{-1/2}rho sigma^{-1/2}) tensor I_B`. Functional calculus and the stated marginal identity give exact preservation of the maximal f-divergence. The proof extends with an untouched quantum reference and with a rank-deficient second state by restricting to its support. It does not require an inverse physical channel and does not prove Umegaki preservation.

The separately stated Dmax preservation also checks: an injective congruence preserves and reflects the positive order, using a left inverse for the converse implication.

For the canonical purification of tau, the sole positive relative eigenvalue against `tau^T tensor tau` is `sum_i 1/lambda_i`. Therefore the displayed BS correlation value `log(sum_i 1/lambda_i)` is correct. Jensen gives a lower bound `2S(tau)`; using `I(R:E)=(S-t)/2` yields

\[
\widehat I_{\rm marg}-I(R:E)
\ge[3S(\tau)+t(\tau)]/2\ge2t(\tau).
\]

The stated nearoptimality consequence is consequently valid whenever the feasible score baseline is supplied. The actual K6 baseline, its whole noise interval, and its product-singlet extension were checked independently earlier. This is genuinely a statement about every positive-rate nearoptimizer, not only one low-score example. It excludes a sublinear-error replacement by this fixed-marginal BS quantity; it does not exclude optimized-comparator sandwiched Rényi methods or retaining an RLD–BKM difference explicitly.

The optional heralded left-inverse interpretation is also valid: the CP trace-nonincreasing map `beta Tr_B(L_M (.) L_M^dagger)` succeeds with probability `beta d_B=(4p/3)^L`. The exponentially small success probability is retained. No deterministic recovery or free transmitted flag follows.

## 2. B S24–S33: logarithmic commutator kernel and integrated DPI defect

The natural-log RLD form has the correct convention

\[
g^{\rm RLD}_\omega(Y)=\operatorname{Tr}(Y\omega^{-1}Y).
\]

It is the second-order coefficient of the maximal quadratic divergence (not its second derivative, which would have an extra factor two). Thus S25 follows from the exact maximal-divergence preservation.

On a flat D-dimensional code, the true positive-spectrum polar model is `E_tau ~ J/D` and `E_Delta ~ sqrt J X sqrt J`, `X=Delta tensor I`. The BKM divided-log coefficient scales by D, so S27 has the correct factor. The RLD form is `D Tr(J X^2)=D Tr Delta^2` by the Choi marginal identity. Symmetrizing the RLD coefficient over i,j gives exactly

\[
k(a,b)=(a+b)/2-ab(\ln a-\ln b)/(a-b).
\]

The stated integral formula for k is correct, positive, and zero at a=b. Because the coefficients of X are squared Hilbert–Schmidt block norms, S28 is nonnegative. In S29a, `[J,X]` is anti-Hermitian, but the Hilbert–Schmidt inner product uses its adjoint; hence its contribution is positive and there is no missing minus sign. The superoperators L_J and R_J commute and have the displayed joint spectral denominators. The endpoint bounds `D/(6h_max)` and `D/(6h_min)` use exactly the integral `int_0^1 s(1-s)ds=1/6`.

The score Hessian sign checks:

\[
\ln2\,t''=g_A-2g_B+2g_E
=3g_A-2g_B-2Q_E
\]

at a flat input. Thus a local maximum requires `Q_E>=3g_A/2-g_B>=g_A/2`, using BKM DPI. This is a necessary condition, not an all-input inequality; the report labels it correctly. For a nonflat input the extra `+2Q_A` is retained.

For S33, the line `tau_s=pi+s(rho-pi)` commutes with its derivative. Its input RLD and BKM forms agree, while output RLD is preserved. Subtracting the two standard BKM integral identities gives exactly

\[
D(\rho\Vert\pi)-D(\Phi\rho\Vert\Phi\pi)
=\frac1{\ln2}\int_0^1(1-s)Q_{\Phi\tau_s}(\Phi\Delta)\,ds.
\]

For s<1 all relevant positive supports are fixed. The output Q is nonnegative and at most the input BKM form, so its weighted integral is finite even for singular rho at s=1. This justifies the endpoint without subtracting two undefined divergent integrals. The kernel is an exact entropy-level dictionary; no final compensation estimate is established by computing it.

## 3. C second pass: pure and mixed quantum core comparison

Read: `local/SECOND_PASS.md`, S1–S28.

The finite local lists are lawful preparations and their reference R_i purifies each entire list input because the chosen core component is pure. Conditional-entropy concavity gives the exact gain `c_i=I(J_i:R_i|B_i)`, with the sign in S6 correct. The label is proof-only; the actual scores are unflagged and retain their correct purification.

The expansion

\[
-S(R_1R_2|B_1B_2)+S(R_1|B_1)+S(R_2|B_2)
=I(R_1B_1:R_2B_2)-I(B_1:B_2)
\]

gives the pure-core residual with sign `2(Lambda-c1-c2)`. The three conditional-mutual-information expansion of Lambda is correct. Data processing bounds its first mutual information by the core input mutual information, giving `4S(core marginal)<=4log chi` for a pure core.

For a mixed core, chain rule for the full reference R0R1R2 introduces precisely `J0=-2S(R0|R1R2B1B2)-S(omega)`. It is not dropped. Araki–Lieb gives `J0<=S(omega)`, proving the coarser mixed budget. A factorized pure spectator has Lambda=ci=0, as stated. In the universal trivial mixed-core representation, J0 equals the original joint score, so no spurious reduction is obtained.

The rank obstruction to an exact pure-core normal form is correct: `rank(tau)=rank(sigma1)rank(sigma2)<=d_n^2/chi^2`, and a full-rank input therefore forces chi=1 and product form. This is explicitly distinguished from a theorem about approximate absolute nearoptimizers. Approximation and inherited flat/exact-KL extraction costs have the same normalization as the earlier audited C13.

## 4. C S5: exact outside-model erasure benchmark

Reran `local/certify_erasure_core.py`; it passed with exact Fraction arithmetic. Read the script and checked independently the channel interpretation, not only the output status.

For an arbitrary two-qubit state, the one-survivor erasure branches cancel in coherent information, giving `(1-2e)S(input)` and hence tilted score `(1-4e)S(input)`. Its optimized local value is zero for e>=1/4. The displayed four-use state has a pure fourth padding input, so its joint score is exactly that of the three active qubits.

The rational state is the equal mixture of two GHZ-type vectors. All eight marginal flat-spectrum identities, the pair entropy list `[1,2,2]`, and total entropy one check. The erasure branch sum gives the score polynomial `1-2e-6e^2+4e^3`. Its derivative is `-2-12e(1-e)<0` on [0,1], and its exact value at 13/50 is 2261/15625. Therefore the whole-interval strict joint/local separation is valid. The degrading map retains an unerased qubit with probability `e/(1-e)` and creates the complementary erasure channel, so degradability on the stated interval is also correctly established.

This benchmark is outside the depolarizing/singlet model, as explicitly stated. It disproves zero residual based only on degradability and entropy identities. It does not yield an actual-K_n counterexample or an asymptotic fixed positive normalized gain after reoptimizing larger local blocks. The report preserves both qualifications.

## 5. Effective tails: I3–I4 and C S6

For the technical budget `e_n<=(n+1)^-2`, child length `m(L)>=L/2` implies `e_m/L<=4/L^3`. Reverse growth on the actual descent gives `L_i>=(4/3)^{q-i}N`, and

\[
\sum_{i<q}\frac{e_{m(L_i)}}{L_i}
\le\frac4{N^3}\sum_{j\ge1}(3/4)^{3j}
=\frac{108}{37N^3}<\frac3{N^3}.
\]

The coefficient and inequality are correct. The inherited path constraints hold at the declared N>=4096. The same p is retained throughout a path, and the supremum is not moved inside a sum. I5 remains explicitly conditional on the physical residual's effective accumulated tail; no new capacity interval is being asserted.

C S6's three geometric sums are correct: sqrt-ratio sum `3+2sqrt3`, ratio sum 3, weighted-index sum 12. Its g(n) and O(N^-1/2) path bound follow if the specified coverage hypotheses hold. Initially the hypothesis said only “sufficiently large n”; the auditor requested an explicit known threshold. The final text now supplies a computable n0 and requires `N>=max(4096,n0)`. With that clarification the effective-scope claim passes. This is a conditional payoff, not proof of optimizer coverage.

## 6. Root's final dimension-free orientation constant

The revised trace-preserving argument improves the earlier valid dimension-dependent bound. For `Y=H^1/2(U W sqrt s tensor I_B)`, `Tr_B H=I` gives

\[
\|Y\|_2=1,\quad \|Y'\|_2^2=\operatorname{Tr}\tau_\theta Z^2,
\quad\|Y''\|_2^2=\operatorname{Tr}\tau_\theta Z^4.
\]

Hence the positive-spectrum environment path has first/second trace-norm derivatives bounded by `2||Z||` and `4||Z||^2`, without an input or output dimension factor. Its floor remains beta^3. The revised curvature constant

\[
8[4\ell+(\beta^{-1}+\beta^{-3})/\ln2]
\]

and the buffered-floor version with `4ell+2` and `4beta^-3` are therefore correct. Constant-rank support logarithms and the continuous regularized sign construction preserve the valid finite orientation gain. These are finite-block effective estimates, not a vanishing physical converse residual.

## 7. Cross-field scope X1–X2 and source check

Reopened the primary texts at arXiv:2502.01611v2, 1909.02383v3, 2105.05627v2, and 1604.03089v4. The claimed scope is consistent with the sources: multi-index CB results keep their arbitrary conditioning system and specified linear restriction; general quantum Brascamp–Lieb tensorization is not automatic; the cited bosonic theorem has nonnegative weights and a quadrature-datum scaling condition; maximal preservation does not imply physical recoverability. No one of these results has been imported as an unproved additivity theorem for the tilted score.

For X2, S_n acts irreducibly on the complete singlet multiplicity space. Covariance and Schur twirling give exactly `T_B K(tau)=K(Omega_n)`, independent of tau. Any postprocessing that sees only this twirled output is a replacement channel. Collective spin polynomial statistics commute with all permutations and therefore cannot distinguish the input multiplicity state in this model. The statement deliberately does not exclude CV embeddings that retain multiplicity information.

For a D-dimensional replacement channel, the maximally entangled test has overlap `1/D^2`, so the effect Phi_D certifies half trace distance and half diamond distance at least `1-1/D^2`. Both normalization factors are correct. The bound applies after any deterministic decoder too because its input remains constant.

## 8. Overview and final claim boundary

Read all of `report/OVERVIEW.zh.md`. Its main mathematical claims agree with the audited branch results: lossless mathematical spectral cleanup plus a buffered computable version; finite mirror/orientation gains; actual positive stationary counterfamilies; the nearoptimizer BS discrepancy; exact BKM/logarithmic kernels; lawful local core comparisons; the carefully outside-model erasure benchmark; and conditional effective tails.

The overview explicitly states that the all-unpaid-nearoptimizer compensation, physical accumulated residual, new optimized capacity bracket, and final analytic tight rate are still open. It preserves the true input domain, total-Pauli convention, complete reference and actual environment. It does not use p=1/5 as a criterion. The historical operational reductions remain inherited premises rather than being claimed newly reverified here.

The requested wording refinement is present in the final overview: the extensive obstruction names the **fixed-marginal BS quantity and the Dmax quantity with the same value**, while separately retaining the RLD–BKM discrepancy as a useful exact object. The finite extensive gap has been proved for that marginal-referenced BS quantity, not for every method that uses an RLD metric somewhere. The final root complex-matrix diagnostic script was also read: it correctly labels all NumPy checks as diagnostics, uses noncommuting complex input pairs and the complete reference, and does not claim that sampled parameters prove the all-p theorems.

**Conclusion of this audit:** the round supplies rigorously scoped normal forms, finite gain mechanisms, class comparisons, correct entropy kernels and route obstructions. It has not supplied the still-required all-nearoptimizer structural compensation or its effective fusion tail. Internal agreement between branches is not a substitute for those missing proofs.
