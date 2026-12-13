# D25 cross-audit notes

## A: mixture/hard-testing bridge

Checked `../path/PROOFS.md` against the original Hirche–Tomamichel and Frenkel formulae. Both fractional-linear substitutions are correct. The reverse positive term must be included in the upper-envelope proof; its mass cancels the omitted low end of the forward kernel. The resulting one-channel bounds are `[-c_-,c_+]`, where `c_±=1±1/(2 ln2)`, and the signed absolute envelope is `5+1/(2 ln2)<6`. D's verification independently integrates eigenvalue hockey-stick functions to check the noncommutative chi-square coefficient two and these constants. Support claims hold on the product-marginal face, including singular endpoint states.

The conditional-memory metric statement also passes: subtracting the same untouched-memory metric from the input and each output preserves the two DPI comparisons, and partial trace gives nonnegativity. No complementary-channel claim on the enlarged input is needed.

## Root: finite band and dyadic constants

Checked `../root/TESTING_BAND.md`, Sections 1–6. The support argument, Umegaki integral, rank budget, finite band `[Gamma,Gamma d_n²]`, continuity of the finite-band optimum, dyadic remainder constants, and exact information-density change of variable all pass. One harmless simplification was communicated: the optimized finite-band `Z` is automatically nonnegative. A product of any exact `a_n` optimizer has `tau=beta`, zero testing integral, and zero deficits. Thus clipping `Z` at zero does not change it.

## C: preparation, Gibbs map, and flat transfer

Checked `../regret/PROOFS.md` through its finite-band flat-state transfer. The ensemble entropy signs, the `[-3 chi_A,+chi_A]` regret interval, whole-root signed transfer, Gibbs/Bregman signs, and symmetry-stationarity argument all pass. The global spectral-shell preparation is root compatible; local marginal-shell decompositions are correctly kept separate. The dimension costs `14 n epsilon+5 g2(epsilon)`, the rare-branch charge `2n eta`, and the explicit dyadic transfer errors are consistent. These transfer theorems do not yet estimate the physical flat-state high-band value.

## B: actual cross-likelihood testing loss

Independently checked `../kernel/PROOFS.md`, Section 2b. For `H=H_+-H_-`, `a_±=Tr H_±`, the optimizing interval test `0<=M<=C` gives

\[
 L_C(H)=u+v,\quad
 u=\operatorname{Tr}[(I\otimes H_+)(C-M)],\quad
 v=\operatorname{Tr}[(I\otimes H_-)M].
\]

Schatten Cauchy–Schwarz gives the exact numerator lower bound

\[
 L_C(H)\ge
 \frac{\|(I\otimes\sqrt{H_+})C(I\otimes\sqrt{H_-})\|_1^2}{a_++a_-}.
\]

The block dictionary for its Hilbert–Schmidt norm is correct after choosing the input eigenbasis of `H`. The original coefficient `lambda_p^(2n)` is a valid bound, but the complete-singlet constraint improves it as follows. The strict bound is not asserted with arbitrary untouched quantum memory.

### A sharp singlet Hilbert–Schmidt coefficient supplied by D

Let \(\lambda=1-4p/3\in(0,1)\). For any operator \(A=V_n H V_n^\dagger\), expand in physical Pauli words. Write \(c_0,c_x,c_y,c_z\) for a word's counts, summing to \(n\). Global \(X^{\otimes n},Y^{\otimes n},Z^{\otimes n}\) act as the same scalar on the spin-zero space. Consequently the absolute Pauli coefficient is the same at all four words in its global-Pauli Klein-four orbit. Their weights are

\[
 n-c_0,\quad n-c_x,\quad n-c_y,\quad n-c_z,
\]

whose sum is \(3n\). Jensen immediately gives

\[
 \boxed{\|N_p^{\otimes n}(A)\|_2^2\ge
 \lambda^{3n/2}\|A\|_2^2.}
\]

The exponent is attainable when \(n=4k\). In a real orthonormal four-spin singlet basis, take logical \(H=\sigma_y\). Its physical embedding is imaginary antisymmetric. A nonzero Pauli coefficient must then have an odd number of `Y` factors. Invariance under global pi rotations requires the three nonidentity counts to have the same parity; for four spins they must all be one. Thus only weight-three Pauli words occur, and \(N_p^{\otimes4}(A)=\lambda^3A\). Tensoring \(k\) copies gives a lawful complete-singlet-supported operator attaining \(\lambda^{6k}\).

There is an exact even-length refinement. Global pi rotations require **all four** counts to have the same parity. For \(n=4k+2\ge6\), minimizing the convex orbit weight over these integer counts gives

\[
 \kappa_n(\lambda)=\frac{3\lambda^{6k+2}+\lambda^{6k+6}}4.
\]

The two closest parity patterns are permutations of `(k-1,k+1,k+1,k+1)` and `(k+2,k,k,k)`. Their cost difference, second minus first, is
\(\lambda^{6k}(1-\lambda^2)^3/4\ge0\). More uneven same-parity counts can only increase the convex cost. At `n=2`, the unique singlet operator instead has coefficient `(1+3 lambda^4)/4`.

The refined bound is attained already at six spins. Here the logical dimension is five, and real symmetric logical operators have dimension 15. Let
\(C_{ij}=V_6^\dagger(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)V_6\).
The operators `I` and the 15 `C_ij` satisfy six independent coefficient relations

\[
 \sum_{j\ne i}C_{ij}=-3I\qquad(i=1,\ldots,6).
\]

Independence follows because a combination with coefficients `a_i` has pair coefficient `a_i+a_j`; vanishing for every pair in `K6` forces all `a_i=0`. Hence their span has dimension at most `16-6=10`, leaving a nonzero real symmetric logical `H` orthogonal to it. Rotational invariance makes every weight-two Pauli compression proportional to one of these `C_ij`; weight zero also vanishes by orthogonality. Real symmetry makes the `Y` count even, and the pi-rotation selection rule makes all counts even. Excluding the weight-zero and weight-two orbits leaves precisely counts `(2,2,2,0)`, whose orbit weights are `(4,4,4,6)`. Equal coefficient moduli then give the exact norm ratio `(3 lambda^8+lambda^12)/4`. Tensoring this six-spin witness with `k-1` four-spin chirality witnesses attains the displayed coefficient for every `n=4k+2>=6`.

Thus the minimum Hilbert–Schmidt squared contraction on **all** complete-singlet-supported operators is known exactly from these orbit constraints. This is optimality of this norm coefficient. Extra Schatten/Cauchy inequalities in a testing-loss estimate need not be sharp, and no optimal `G_n` claim follows.

B independently checked the coarse orbit improvement and its four-spin sharpness; the refined six-spin construction was communicated for independent inclusion. D's direct actual-Pauli diagnostics check the four-spin saturation. The resulting coefficient remains exponentially small at fixed positive noise, so the principal finite-band deficit payment remains open.

### Optional square-root improvement of the scalar testing coefficient

The same cross block is the root fidelity of the two unnormalized environment outputs:
\[
 \|\sqrt{K^cH_+}\sqrt{K^cH_-}\|_1
 =\|(I\otimes\sqrt{H_+})C(I\otimes\sqrt{H_-})\|_1.
\]
One can verify the equality from the two rectangular purification factors `R(I tensor sqrt(H_±))` and the polar decomposition/Uhlmann identity. The Hilbert–Schmidt estimate just proved gives its square at least \(\kappa_n a_+a_-\), where \(\kappa_n\) is the sharp norm coefficient above. Choose purifications with this overlap and use contractivity of trace norm under partial trace. The difference of two unnormalized pure states of squared norms `a_±` and overlap `f` has trace norm \(\sqrt{(a_++a_-)^2-4f^2}\). Thus
\[
 L_C(H)\ge\frac{a_++a_--\sqrt{(a_++a_-)^2-4\kappa_n a_+a_-}}2.
\]
For `a_- >= a_+`, put `z=a_-/a_+>=1` and `c=sqrt(1-kappa_n)`. The inequality
\[
 (z-1+2c)^2-[(z+1)^2-4\kappa_n z]
 =4c(1-c)(z-1)\ge0
\]
gives the slightly stronger uniform bound
\[
 E_\gamma(K^c\rho\|K^c\beta)
 \le\sqrt{1-\kappa_n}\,E_\gamma(\rho\|\beta),\qquad\gamma\ge1.
\]
Apply the same estimate after swapping the endpoints and integrate the two Frenkel kernels to get the corresponding unassisted relative-entropy contraction. Differentiation gives its BKM contraction. These constants still approach one exponentially with length; they do not give the deficit-paid gain bound. They are **not** asserted after adjoining arbitrary untouched memory, nor tensorized into a squared coefficient for quantum mutual information without an additional theorem.
