# Independent audit of A, C, and the root orientation calculation

Auditor: D. These checks validate the stated finite-block/class results, not the open final tight-rate claim.

## A: actual K4 curvature and exact mirror gain

The Fraction certificate `variation/certify_k4_curvature.py` was rerun independently and passed. The physical singlet basis, rational similarity transformation, fixed spectral projectors, and strict rational logarithm intervals were read. The sigma-y calculation correctly compensates for its real antisymmetric representation: Bob metric factor `-3` and environment metric factor `-1/3`. The polar true-environment derivative at the flat input is `sqrt(Gamma) (sigma^T tensor I) sqrt(Gamma)`; equivalently `2 sqrt(Gamma) X sqrt(Gamma)` when `X=sigma^T/2`.

As a separately labelled nonproof diagnostic, the auditor reconstructed the actual Hermitian Gamma by undoing the `diag(I,sqrt3 I)` similarity, used NumPy square roots/eigenvalues, and evaluated central finite differences. At step `h=.001` the Z and Y second derivatives were approximately `.1369083078` and `.1540554642`; at `h=.0005`, `.1369082874` and `.1540554919`. They agree with the certificate's strict exact intervals `.13690827241757326408..09` and `.15405543169491689690..91`. This numerical check is not used as the continuum proof.

The required degeneracy of X/Z directions and absence of cross terms follow from the actual S4/D3 action on the Bloch vector; the score's quadratic form is invariant under the two-dimensional irreducible XZ action and the separate Y sign representation.

The extension in p is valid: if `K2=D K1`, take a Stinespring isometry `B1 -> B2 F`. Then

\[
t_{K1}(\rho)-t_{K2}(\rho)
=2[S(F|B2)+S(F|E1)].
\]

Both conditional entropies are concave in the input, so the difference is concave. Its Hessian is nonpositive where the score is smooth. Thus the Hessian of `t_K` at the flat input is nondecreasing under further physical degradation. The exact endpoint lower bound `1/8` therefore extends to the whole inherited interval `[.11,.12]`. It establishes a strict local minimum at a negative-score full-rank symmetry fixed point; it is not a nearoptimizer bound.

For the mirror step on a fixed support, the exact Bregman remainder is `D_A-2D_B+2D_E`. Combining the exponential-update identity for the linear term gives

\[
t(T)-t(\tau)=D(\tau\Vert T)
+2[D(T\Vert\tau)-D(KT\Vert K\tau)+D(K^cT\Vert K^c\tau)].
\]

All bracketed terms are nonnegative by data processing. The independent smoothing bound also checks: the score range is `[-3 log d,log d]`, while an unflagged binary-mixture Holevo remainder lies in `[-3h2(lambda),2h2(lambda)]`. Therefore the stated cost `4lambda log d+3h2(lambda)` is valid without a large environment-dimension factor. Neither result proves global convergence of the nonconcave score.

## C: class certificate, conditional quantum obstruction, and coverage

All formulae in `local/PROOFS.md` were read. The exact C3 and C10 identities follow by Holevo chain rules, including the additional input conditional-information term in the nonorthogonal ensemble. The comparison inputs are actual new local preparations; the entropy label is not granted to Bob. Fano's bound has the correct required error range `epsilon<=1-1/r` and treats `r=1` separately.

For C13 the actual dimensions give precisely

\[
2(2n\delta+h_2\delta)+2(4n\delta+h_2\delta)
+(2\log d_n\,\delta+h_2\delta)
\le14n\delta+5h_2\delta.
\]

The normalization of trace distance is consistently one half. The flattening argument's output bound `chi_B<=chi_A` and nonnegative `chi_E` give the stated one-copy `log H_d` loss. The symmetry concave-envelope identity is exact and correctly labelled as an unreduced optimization, rather than an evaluation.

C29's quantum-conditioning separation is valid: `I_c(sigma,K)<=Q(K)<=nQ(N_p)`, and `t<=I_c` follows from `I_c<=S`. The no-cloning line is explicitly inherited; the example's pure joint input has total score zero, so it is not a positive joint-gain counterexample.

C31–35 correctly prove only normalized `o(n)` nearoptimality. The encoded maximally entangled factor has a projector test whose expectation on every full-space separable state is at most `1/d_s`, even after local product-subspace compressions. These compressions are only a mathematical witness and do not add postselection resources to the protocol. Hence the trace-distance lower bound `1-1/d_s` is sound. It does not refute a theorem for absolute error tending to zero.

For C36–37, `S>=m-3` and `S<=1+(1-q)m` give largest Schmidt probability `q<=4/m`. For any product vector, the normalized projection back into the code satisfies `|<uv|psi>|^2=<uv|P|uv>`, yielding the separable expectation bound `4/m` and trace distance at least `1-4/m`. The inherited family is already externally paid; this is correctly treated as a coverage obstruction, not a main-converse counterexample.

## Root: full-support orientation variation

The initial version of `root/ORIENTATION_NORMAL_FORM.md` was read. With `H=M^dagger M`, `Tr H=d`, `||H||infty<=d`, `b=2^L`, and `C=db`, the fixed positive-spectrum matrix along a support rotation has floor `beta^3`, trace one, and first/second trace-norm derivatives at most `2C||Z||` and `4C||Z||^2`. These preliminary estimates are loose but valid. They avoid differentiating a logarithm on an incorrectly fixed ambient environment support. The final dimension-free improvement is separately audited in `FINAL_ROUND13_AUDIT.md`, section 6.

For a positive state path with floor `alpha`, the BKM resolvent integral gives

\[
|S''|\le\|X''\|_1\log(1/\alpha)
+\|X'\|_2^2/(\alpha\ln2).
\]

Using the Bob floor `beta` and the environment positive-spectrum floor `beta^3` yields the root's preliminary valid curvature bound

\[
8[\ell+\beta^{-1}/\ln2+3C\ell+C^2\beta^{-3}/\ln2].
\]

The constant-rank entropy derivative using the support logarithm is valid. Its orientation derivative is `Tr Z i[tau,H_tau]`, with the stated sign. Choosing the matrix sign, taking step `Gamma/Lcurv`, and applying Taylor's inequality gives gain `Gamma^2/(2Lcurv)`. Uniform positive floors hold for the whole unitary path, so there is no missing step-size domain condition.

At a global optimizer, support stationarity and zero orientation commutator give the self-consistent support Gibbs conditions. They are necessary, not sufficient: the explicit positive traps of `audit/PROOFS.md` satisfy both conditions yet have a linear global optimization gap. Thus a new global comparison mechanism is still required.
