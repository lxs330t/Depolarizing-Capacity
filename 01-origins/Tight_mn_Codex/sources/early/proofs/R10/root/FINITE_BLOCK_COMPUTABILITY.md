# General-parameter finite-block optimization: an explicit compact-net reduction

Status: analytic derivation for this round; independent audit requested. This is not an effective capacity-convergence theorem and does not prove the all-code localization bridge. All logarithms are base 2.

## 1. Model and entropy continuity in the input

Let K_(n,p)=N_p^n Ad_(V_n), input dimension d_n<=2^n, physical Bob dimension 2^n and a padded physical environment of dimension 4^n. For density operators tau,sigma with half trace distance <=epsilon<=1/2, output trace distances are also <=epsilon. Audenaert's entropy continuity inequality gives (taking the elementary larger dimensions 2^n,4^n,2^n)

 |t_(n,p)(tau)-t_(n,p)(sigma)| <= 7 n epsilon + 5 h2(epsilon) =: w_n(epsilon).

Indeed t=2S(B)-2S(E)-S(A). The three continuity costs contribute 2n epsilon+2h2(epsilon), 4n epsilon+2h2(epsilon), n epsilon+h2(epsilon). For the two-half channel replace n by 2n. If an input dimension is one, its entropy difference is zero and the displayed larger-dimensional bound is still valid. This statement is uniform for all physical noise parameters p and needs no eigenvalue lower bound.

## 2. A finite net of rational density matrices

Every d-dimensional density operator has a purification x in C^(d^2). Set D=d^2. Fix integer m>=ceil(sqrt(2D)/epsilon). Round each of the 2D real coordinates of x to a multiple of 1/m, obtaining v. Then

 ||v-x||_2 <= sqrt(2D)/(2m) <= epsilon/2.

Since epsilon<=1/2, v is nonzero. Normalizing y=v/||v|| gives

 ||y-x||_2 <= 2||v-x||_2 <= epsilon.

The half trace distance of the associated pure states is at most ||y-x||_2. Partial trace therefore gives an epsilon-net for density matrices. All coordinate integers lie in [-m,m]. The net has at most (2m+1)^(2D) elements. Its density matrices have rational entries: y_i conjugate(y_j)=k_i conjugate(k_j)/sum_l |k_l|^2, for Gaussian integer coordinates k_i. Zero vectors are discarded and duplicate states do not matter.

For d=d_n the net N_epsilon is independent of p, consists entirely of legal singlet inputs and obeys

 max_(tau in N_epsilon) t_(n,p)(tau) <= a_n(p)
 <= max_(tau in N_epsilon) t_(n,p)(tau)+w_n(epsilon).

This is an explicit finite reduction. It is not polynomial-time and is not an achievability construction with useful resources.

## 3. Certified entropy evaluation without spectral-gap assumptions

Choose a computable algebraic orthonormal singlet embedding V_n. Such a choice is explicit: for even n the total-spin Casimir J^2 has eigenvalues j(j+1), j=0,...,n/2, and the singlet projector is the rational matrix P_0=product_(j=1)^(n/2)[I-J^2/(j(j+1))]. Select independent columns by rational elimination and apply algebraic Gram-Schmidt. For rational p and rational logical tau, both Bob's output and the true complementary output then have computable algebraic entries; V_n itself need not have rational entries. The complementary blocks additionally contain sqrt(w_mu(p)w_nu(p)). Matrix eigenvalues can be enclosed to any prescribed precision using finite algebraic root isolation; the entropy function -x log x is continuous at zero with value zero. No decision whether an eigenvalue is exactly zero is required: continuity bounds control small interval endpoints. Equivalently one can approximate the continuous scalar entropy function uniformly on [0,1] by explicit polynomials, evaluate traces and bound the uniform approximation error times the matrix dimension.

Thus each fixed-block optimum a_n(p) is a computable real for rational p. For computable real p, first approximate p by rationals and use the noise-parameter modulus; algebraic root isolation is used only at rational approximants. For interval statements, use a rational noise grid and the exact Pauli entropy-coordinate modulus in the parameter branch. With evaluation error <=zeta,

 A_j := max_(tau in N_epsilon) approx_t_(n,p_j)(tau)

 satisfies a_n(p_j) in [A_j-zeta, A_j+zeta+w_n(epsilon)]. Uniform noise interpolation adds at most 2n |h4(p)-h4(p_j)|. This produces certified finite-block FUNCTION envelopes with fully explicit finite resources.

The argument establishes approximability, not decidability of exact inequalities at zero and not a computable n-modulus for capacity regularization.

## 4. Connection to the conditional fusion certificate

For even N>=4096 set R_N(p)=max_(N<=r<=2N, r even) a_r(p)/r. There are finitely many r. Choose the input-net accuracy and numerical entropy accuracy so every a_r(p)/r is enclosed to the requested width, uniformly in p. Taking maxima preserves enclosure.

If an explicit uniform structural envelope G_n(p)<=e_I(n) has been proved, the inherited fusion theorem (with its monotone-envelope and even-rounding conditions) yields

 R_N(p) <= R_*(p) <= R_N(p) + sum_(j>=0) [37 sqrt(x_j log(x_j+1))+e_I(x_j)]/x_j,
 x_j=2N(4/3)^j.

Combining finite optimization enclosures and this tail gives an effective tight rate enclosure on I. The missing step is the uniform all-code structural envelope. The finite optimization is enormous but it is not a missing logical existence theorem.

## 5. What parameter continuity does not simplify

A finite noise grid gives a finite family of near-optimal codes at any fixed block length. The number of grid points can be controlled independently of block length when measuring normalized rate error. This small classical parameter-description length does not bound the quantum Schmidt rank, operator-algebra dimension, or cross-block comparison cost of any selected code. It therefore does not establish near-optimal low-cost coverage.
