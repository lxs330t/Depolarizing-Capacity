# Independent audit of polynomial Young kernels and K4 local curvature

Status: PASS. This covers `operator/young_kernel_blocks.md`, the exact
K4 instrument certificate, and `operator/certify_k4_bkm.py`.

## 1. Polynomial structure describes the kernel, not the coding cone

For n=2m, the singlet input carries the S_n module lambda=(m,m), and
receiver spin k carries mu=(m+k,m-k). Permutation covariance implies the
channel's Choi block commutes with conjugate(lambda) tensor mu. Thus its
matrix blocks have sizes g(lambda,mu,nu), repeated dim[nu] times.

Both lambda,mu have two rows and embed in (C^2)^n, so their tensor product
embeds in (C^4)^n. Only nu with <=4 rows occur. Restriction of the U(4)
Schur module to U(2) tensor U(2) gives

    (2k+1)g(lambda,mu,nu)<=dim U_nu^(4)<=(n+3)^6/12.

The count of four-row partitions is O(n^3). These are valid polynomial
block bounds for the known Choi KERNEL. They do not average, project, or
otherwise reduce an arbitrary input tau on the exponential Catalan space.

The local spin-flipped depolarizing Choi tensor is

    C_eta=((1+eta)/2)I-eta F=(13 I-11 F)/15

at the target noise. Its singlet/triplet eigenvalues are 2(1-q),2q/3.
The collective input spin flip acts as a scalar on spin-zero input, so
restricting C_eta^tensor n to that input gives the correct exact kernel.
The simultaneous-permutation algebra on (C^4)^n has dimension
binomial(n+15,15), also a valid coarse polynomial bound.

## 2. The multiplicity-free input-operator decomposition is existing work

Manivel, arXiv:0809.3710v1, Theorem 1 was independently opened and checked.
It gives [m,m] tensor [m,m] as the multiplicity-free sum of diagrams of
size 2m whose parts are all even with <=4 rows, or all odd with exactly
4 rows. This is an existing theorem, not a result proved by our sprint.

Since Specht modules are real/self-dual, this is End(M_(m,m)) under
conjugation. Every invariant self-adjoint quadratic form is consequently
a scalar on each such Young sector. In particular the full BKM Hessian
of Ic at the maximally mixed logical input has polynomially many scalar
eigenvalues. At n=4 the sectors are identity (4), the real symmetric
traceless plane (2,2), and the imaginary axis (1,1,1,1).

The receiver Hessian term simplifies because K_n(Pi) is scalar within
every irreducible output block and every traceless input tangent has
zero branch trace. The COMPLEMENTARY BKM term is still essential. A
receiver spectral bound does not determine the entropy difference.

## 3. The exact four-qubit instrument was independently rerun

The verifier checks all 56 matrix elements for all four logical matrix
units in Q(sqrt(3)) against the integer physical depolarizing kernel.
The three spin-one character vectors are orthogonal, norm two, and have
zero coefficient sum; they are valid highest weights. Their Klein-four
characters make the output diagonal in this basis. The exact instrument
is the common-denominator 50625 family

    K0(rho)=21029 rho+580 XrhoX+96 YrhoY+580 ZrhoZ,
    K1(rho)=diag Tr[(8320 I+6292 n_i.sigma)rho],
    K2(rho)=3380 Tr(rho),

where the denominator is suppressed and the n_i form a unit trine in the
real x,z plane. Conditional trine sharpness is 6292/8320=121/160. The
weights sum to 22285+24960+3380=50625. This exactly matches the general
input-independent flag formula. This dictionary alone does not prove
antidegradability, coherent-information positivity or a capacity value.

## 4. Independent derivation of the two Hessian scalars

For the path tau(t)=(I+t sigma_a)/2, let
L(x,y)=xy[ln x-ln y]/(x-y), with L(x,x)=x. A weighted Pauli branch gives
the coherent-information numerator

    2[L(w0,wa)+L(wb,wc)]-(w0+wa-wb-wc)^2/sum(w).

The two off-diagonal environment pairs explain the first term; the
receiver Bloch contraction explains the second. With wx=wz, the real
x,z modes coincide and the imaginary y mode is separate.

For one trine effect aI+b n.sigma, the negative conditional-entropy
Hessian numerator in direction e is

    c(n.e)^2+ell[1-(n.e)^2],
    c=(a^2-b^2)/a,
    ell=(a^2-b^2) ln[(a+b)/(a-b)]/(2b).

Summing the trine gives (3/2)(c+ell) for each real-plane unit direction,
and 3ell on the imaginary axis. The constant branch contributes +3380.
Divide the total by 50625 ln2. These are exactly the formulas in the
verifier. The gradient vanishes: the Pauli environment tangent is
off-diagonal at its diagonal reference and sum_i n_i=0 for the trine.
Symmetry eliminates cross-mode Hessian entries.

Fresh Fraction logarithm certificates prove

    Ic''_(real plane)=0.02086152099684892435...>0,
    Ic''_(imaginary axis)=0.04684595838881320381...>0,
    Ic(I/2,K4)=-0.060489741108981665...<0.

Thus the maximally mixed logical input is a STRICT LOCAL MINIMUM. This
does not prove global convexity, C1(K4)=0, Q(K4)=0, or any all-n gap
bound. A pure endpoint has Ic=0 and already requires a larger exact
reference-gap coefficient than either local Hessian ratio. This is a
direct warning against extrapolating reference curvature to the global
coding cone.

The fresh independent outputs are `k4_instrument_independent.log` and
`k4_bkm_independent.log` in this audit directory. Optimizer scans are not
proof steps and were not needed for any claim above.

