# Polynomial Young blocks of the singlet channel kernel

This note concerns the *known channel kernel*, not a polynomial-dimensional
set of all coding inputs. The input density matrix on the singlet
multiplicity space remains unrestricted and exponentially large.

Let n=2m, lambda=(m,m), and let K_n be the exact singlet multiplicity channel
of `singlet_multiplicity_channel.md`. Its input S_n representation is the
irreducible Specht module M_lambda. Its receiver block k carries the
two-row Specht module M_mu, with mu=(m+k,m-k).

## 1. Covariant channel Choi matrices have polynomial block descriptions

Permutation covariance of the physical product channel and of the singlet
embedding implies

    K_n(D_lambda(pi) tau D_lambda(pi)^dagger)
       =[directsum_k D_mu(k)(pi)] K_n(tau)
                         [directsum_k D_mu(k)(pi)]^dagger.

Consequently the Choi matrix of its k-th subchannel commutes with
`conjugate(D_lambda) tensor D_mu`. Specht modules are self-dual, so

    M_lambda^* tensor M_mu
       =directsum_{nu partition n} M_nu tensor C^{g(lambda,mu,nu)},

and Schur's lemma gives

    J(K_{n,k})=directsum_nu I_{M_nu} tensor C_{k,nu},
    C_{k,nu}>=0.                                           (1)

Only nu with at most four rows can occur. A short proof is to embed both
two-row modules into `(C^2)^n`. Their tensor product embeds into
`(C^2 tensor C^2)^n=(C^4)^n`, whose S_n irreducibles have at most four rows.

The multiplicity sizes are polynomially bounded as well. The U(4)
Schur module U_nu restricted to U(2) tensor U(2) contains

    U_lambda^(2) tensor U_mu^(2) tensor C^{g(lambda,mu,nu)}.

Here dim U_lambda^(2)=1 and dim U_mu^(2)=2k+1, so

    (2k+1)g(lambda,mu,nu)<=dim U_nu^(4)
      =product_{1<=a<b<=4}(nu_a-nu_b+b-a)/(b-a)
      <=(n+3)^6/12.                                       (2)

The number of partitions with at most four rows is O(n^3). Equations
(1),(2) therefore give a polynomial-sized block description for each known
Choi matrix. The total permutation-invariant matrix algebra on `(C^4)^n`
has dimension exactly `binomial(n+15,15)`; this is a coarse global bound on
the number of scalar kernel parameters before additional SU(2) symmetry.

These statements do not average tau over S_n. Such an average on the
irreducible input M_lambda would send every tau to I/dim M_lambda and
discard the coding degrees of freedom.

## 2. A simple exact local Choi tensor

After the standard spin flip on the local Choi input, the unnormalized
depolarizing Choi matrix is

    C_q=[(1+eta)/2] I-eta F,                               (3)

where F swaps the two qubits. Its spin-zero eigenvalue is 2(1-q), and its
spin-one eigenvalue is 2q/3. At q=1/5,

    C_q=(13 I-11 F)/15.                                   (4)

The global physical Choi matrix is C_q^tensor n. On the input-singlet
sector the collective spin flip acts as a scalar, so it changes no channel
matrix elements after restriction. Therefore the physical singlet-channel
Choi kernel is exactly the restriction of

    (P_0^input tensor I_output) C_q^tensor n
                                (P_0^input tensor I_output).      (5)

The output spin partial trace and the controlled reconstruction from the
main note turn (5) into the multiplicity Choi blocks (1). Equations (3)--(5)
give an exact swap/Temperley--Lieb tensor, rather than an entropy analogy.

Under U(4) Schur--Weyl decomposition, the product C_q^tensor n acts as
`Schur_nu(C_q) tensor I_{M_nu}`. The input-singlet/output-spin projectors
also commute with simultaneous permutations and hence act inside the
polynomial U(4) blocks. This supplies a concrete route to compute (1)
without building an exponentially large physical Choi matrix.

## 3. The input operator representation is even multiplicity free

A particularly useful existing theorem is Manivel, *A note on certain
Kronecker coefficients*, arXiv:0809.3710v1, Theorem 1:

    [m,m] tensor [m,m]
      = directsum_{nu partition 2m, all parts even, length<=4} [nu]
          directsum_{nu partition 2m, all parts odd, length=4} [nu].
                                                                  (6)

Every summand occurs once. Since M_lambda is self-dual, this is precisely
the S_n conjugation representation on End(M_lambda).

For example, at n=4 the operator sectors are `(4),(2,2),(1,1,1,1)` of
dimensions 1,2,1. In a real qubit basis for M_(2,2), these correspond to
identity, the two-dimensional real symmetric traceless plane, and the
imaginary antisymmetric axis. At n=6 the sectors are
`(6),(4,2),(2,2,2),(3,1,1,1)`, whose dimensions sum to 25=dim End(M_(3,3)).

**Consequence.** Every S_n-covariant Hilbert--Schmidt self-adjoint quadratic
form on the input operators is a scalar on each sector in (6):

    H=sum_nu h_nu P_nu.                                   (7)

This includes the coherent-information Hessian at the maximally mixed
logical input, once the output supports are restricted faithfully.

Explicitly, with pi=I/dim M_lambda and an Hermitian traceless tangent T,

    d^2/dt^2 Ic(pi+tT,K_n)|_{t=0}
      =(1/ln2) [<K_n^c(T),Omega_{K_n^c(pi)}^-1 K_n^c(T)>
                 -<K_n(T),Omega_{K_n(pi)}^-1 K_n(T)>],      (8)

where Omega_sigma^-1 is the derivative of log at sigma (the BKM inverse
metric). The operator implementing (8) commutes with input conjugation
by S_n, hence (7) applies. Thus its complete local curvature spectrum is
indexed by only polynomially many Young diagrams and has no residual input
Kronecker multiplicity.

The normalized receiver output at pi is especially simple:

    K_n(pi)=directsum_k p_k I_{M_mu(k)}/dim M_mu(k),         (9)

by irreducibility and covariance. Since the branch trace is input
independent, K_{n,k}(T) is traceless for every traceless T, so the receiver
part of (8) is just

    sum_k [dim M_mu(k)/p_k] ||K_{n,k}(T)||_2^2.

The complementary BKM term still needs the exact complementary kernel;
replacing it by a receiver-only spectral estimate loses the quantum memory.

## 4. What the polynomial structure does and does not buy

The Choi block structure permits finite PSD, reconstruction, and symmetry
checks to be formulated in polynomial Young blocks. The multiplicity-free
operator spectrum gives a concrete family of scalar diagnostics, rather
than an unspecified representation-theoretic analogy.

A Hessian bound at pi is local. It is not a bound at every coding input,
does not imply coherent-information concavity, and does not automatically
tensorize. Higher derivatives couple the sectors in (6). Coding inputs can
carry an extensive entropy deficit and lie far from pi. The team's
independent entropy-deficit bound in `codes/` makes this last limitation
quantitative.

Similarly, a polynomial description of the symmetric channel does not
give a polynomial algorithm for optimizing an arbitrary exponentially large
tau. A useful next converse must supply a positivity/SOS, monotonicity, or
global comparison statement that controls this entire cone. A complete-RE
comparison to a P=Q parent remains subject to the private floor even after
the singlet normal form, as proved in the companion boundary note.

## Primary sources and implementation lead

- L. Manivel, *A note on certain Kronecker coefficients*,
  arXiv:0809.3710v1, Theorem 1 and Section 2. The complete theorem and
  proof were read from https://arxiv.org/html/0809.3710v1 . Equation (6) is
  this existing theorem, not a new result of the current project.
- B. Bergh and M. Parentin, *Permutation Invariant Optimization Problems
  in Quantum Information Theory: A Framework for Channel Fidelity and
  Beyond*, arXiv:2604.27040v1, Sections III and VI, provides algorithms for
  channel concatenations and partial traces inside Schur--Weyl blocks and
  the open-source permqit implementation. Full text:
  https://arxiv.org/html/2604.27040v1 . Its permutation-invariant coding
  restrictions should not be confused with retaining all tau here.

No claim is made here that every desired entropy certificate can already
be generated efficiently by those tools. They are an implementation lead
for the exact kernel decomposition (1)--(5).
