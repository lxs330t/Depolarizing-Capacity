# A rate-faithful Schur reduction for tensor-power depolarizing channels

Status: full mathematical proof, independently audited, plus exact small-n
kernel checks.
The proof does not assume degradability, coherent-information concavity,
permutation invariance of an optimizer, or typical-input/Haar-average bounds.

All logarithms are base two. Let

    N_q(X)=(1-q)X+(q/3) sum_{a=x,y,z} sigma_a X sigma_a,
    eta=1-4q/3,
    C_n(q)=max_rho Ic(rho,N_q^n).

The central reduction is valid for every q in [0,1]. The polynomial constants
below are uniform upper bounds at the degenerate endpoint Kraus ranks.
For 0<q<1 the stated environment representation contains every listed spin,
and its twirl Kraus rank is exactly the polynomial below.

## 1. Finite twirling rank, with all multiplicities retained

For a finite-dimensional unitary representation

    R(g) = directsum_lambda V_lambda(g) tensor I_{M_lambda},
    d_lambda=dim V_lambda,

the compact-group twirl has the exact form

    T_R(X)=directsum_lambda [I_{V_lambda}/d_lambda]
                                   tensor Tr_{V_lambda}(P_lambda X P_lambda).
                                                                  (1)

It has Kraus operators

    A_{lambda,a,b}=(|a><b|/sqrt(d_lambda)) tensor I_{M_lambda}

supported in sector lambda. These operators are linearly independent over
all occurring lambda,a,b. Hence

    KrausRank(T_R)=sum_lambda d_lambda^2=:K_R.                (2)

Crucially, (2) does not grow with the multiplicity dimensions. The twirl
erases representation factors and coherences between inequivalent sectors;
it retains every operator acting on each M_lambda.

For every state omega,

    0 <= S(T_R(omega))-S(omega) <= log K_R.                   (3)

The first inequality follows because the twirl is a mixture of unitaries.
For the second, use an isometric dilation with K_R-dimensional environment
and subadditivity:

    S(output)-S(input) <= S(environment) <= log K_R.

This is an entropy-exchange bound. It does not assert that omega is close
in trace norm to its twirl.

## 2. Covariance of both outputs of the local noise isometry

Use the minimal Pauli Stinespring isometry

    V_q|psi> = sqrt(1-q)|psi>_B |0>_E
                 +sqrt(q/3) sum_{a=x,y,z} sigma_a|psi>_B |a>_E.
                                                                  (4)

For U in SU(2), its adjoint action on the three Pauli matrices is a real
orthogonal spin-one representation R_1(U). Directly from orthogonality,

    V_q U = [U_B tensor (1 directsum R_1(U))_E] V_q.          (5)

Thus the receiver representation after n uses is `(spin 1/2)^n`, while the
environment representation is `(spin 0 directsum spin 1)^n`.

Let T_A, T_B, T_E denote the corresponding collective SU(2) twirls. Equation
(5) gives exact intertwining of channels:

    N_q^n T_A = T_B N_q^n,
    (N_q^c)^n T_A = T_E (N_q^c)^n.                          (6)

No channel input or reference has been averaged by a statistical assumption;
(6) is a deterministic symmetry identity.

## 3. Exact polynomial entropy costs

For n qubits, the occurring receiver spins are

    j=n/2, n/2-1, ..., j_min,
    j_min=0 for even n and 1/2 for odd n.

The number of sectors is J_n=floor(n/2)+1, and

    K_B(n)=sum_j (2j+1)^2=binomial(n+3,3).                   (7)

The environment has every integer spin l=0,...,n, so

    K_E(n)=sum_{l=0}^n (2l+1)^2
          =(n+1)(2n+1)(2n+3)/3.                            (8)

Let `bar rho=T_A(rho)`. By (3) and (6),

    -log K_E(n)
      <= Ic(bar rho,N_q^n)-Ic(rho,N_q^n)
      <= log K_B(n).                                      (9)

Both signs in (9) matter: coherent information is not presumed concave.
The receiver entropy and environment entropy each increase by a separately
bounded amount. In particular twirling may lower coherent information, but
only by a sublinear number of bits.

There is a sharper bound, independently pointed out by the coding agent.
Consider the collective-Haar orbit ensemble `{U^n rho U^{dagger,n}}` at the
input. Every ensemble letter has the same input entropy, receiver entropy,
and environment entropy. Its three Holevo informations therefore satisfy

    chi_A = S(T_A rho)-S(rho) <= log K_A(n),
    0<=chi_B<=chi_A,  0<=chi_E<=chi_A,
    K_A(n)=K_B(n)=binomial(n+3,3),

where the two inequalities are ordinary Holevo data processing. Moreover
`Ic(bar rho)-Ic(rho)=chi_B-chi_E`. Hence the bound used below is

    |Ic(bar rho,N_q^n)-Ic(rho,N_q^n)|
                          <=log binomial(n+3,3).            (9a)

The environment twirl count (8) remains correct; (9a) is tighter because
both output orbit ensembles originate from the same input ensemble. Haar
integration here defines an exact symmetry operation. It does not assume
that the capacity optimizer itself is random or typical.

The new input `bar rho` may need a different purifier from rho. This is
legitimate in C_n, whose maximization ranges over all inputs. The extra
purifying degrees of freedom introduced by the twirl are accounted for by
the polynomial entropy-exchange cost above. We do not claim a common-R
trace-norm approximation of the original output.

## 4. A single Schur sector suffices at asymptotic rate

The Schur--Weyl decomposition is

    (C^2)^n = directsum_j V_j tensor M_j,
    m_{n,j}=dim M_j
       =binomial(n,n/2-j)-binomial(n,n/2-j-1),               (10)

where out-of-range binomial coefficients are zero. Every twirled input is

    bar rho=directsum_j p_j [I_{V_j}/(2j+1)] tensor tau_j,   (11)

with arbitrary mixed density operators tau_j on M_j. Define

    c_n^Schur(q)=max_{j,tau in D(M_j)}
           Ic([I_{V_j}/(2j+1)] tensor tau, N_q^n).           (12)

The fixed-sector state is understood as embedded in the full n-qubit space.
For the ensemble of sector inputs rho_j in (11), linearity of both channels
and the Holevo entropy identity give the exact relation

    Ic(bar rho,N_q^n)
      =sum_j p_j Ic(rho_j,N_q^n) + chi(j:B^n)-chi(j:E^n).
                                                                  (13)

Therefore

    Ic(bar rho,N_q^n) <= c_n^Schur(q)+H(p)
                       <= c_n^Schur(q)+log J_n.            (14)

The positive Holevo term in (13) is chi_B; discarding `-chi_E<=0` gives
(14). There is no unsupported assertion that sector mixing helps or hurts.
Together with (9), and the fact that sector inputs are admissible original
inputs, this proves the finite-n two-sided bound

    0 <= C_n(q)-c_n^Schur(q)
         <= log[binomial(n+3,3) J_n].                      (15)

Consequently the capacity coding theorem and superadditivity of C_n imply

    Q(N_q)=lim_{n->infinity} c_n^Schur(q)/n.                 (16)

The limit on the right exists because its difference from C_n/n tends to
zero. In particular (16) is not merely a lower bound from symmetric codes.

An arbitrary tau in the multiplicity space is essential. Averaging it over
the permutation group, replacing it by I/m_{n,j}, assuming it pure, or
dropping the space entirely is not part of the theorem.

### Consequence for proving a tight rate

An upper bound R on Q(N_q) is equivalent to the following restricted but
still all-multiplicity assertion:

    max_{j,tau} Ic([I_Vj/(2j+1)] tensor tau,N_q^n)
                           <= nR+o(n).                    (17)

A matching lower bound can be sought within the same sector family. The
representation label contributes only O(log n) entropy; any positive-rate
coherent information must be carried by the growing multiplicity algebra.
This identifies a common mathematical object on which converse and coding
can be compared.

## 5. Exact cycle-deletion kernel on the invariant operator algebra

Schur--Weyl duality says that the SU(2)-invariant operator algebra is the
linear span of permutation operators P_pi, pi in S_n. The permutation
representation is not faithful for n>=3; its linear dependencies are to be
kept, rather than treating the P_pi as an orthogonal basis.

We use the convention `P_pi |x_1,...,x_n> = |y_1,...,y_n>`, where
`y_{pi(i)}=x_i`. For a subset S, let `pi|S` be the permutation obtained by
deleting all letters outside S from every cycle of pi. Its permutation
operator acts on S and is padded by identities outside S. Let
`c_dis(pi,S)` be the number of cycles of pi wholly contained in S^c.

**Cycle contraction identity.**

    Tr_{S^c} P_pi = 2^{c_dis(pi,S)} P_{pi|S}.                (18)

To see (18), write the matrix elements of P_pi as Kronecker-delta wires
along the cycles. Tracing a vertex joins its incoming and outgoing wires.
A cycle with a surviving vertex becomes the shortened cycle; a cycle with
no surviving vertex closes into a free qubit loop, contributing exactly 2.

Expanding the tensor product of
`N_eta=eta id+(1-eta)[Tr(.) I/2]` gives

    N_eta^n(P_pi)
      =sum_{S subset [n]} eta^{|S|}(1-eta)^{n-|S|}
          2^{c_dis(pi,S)-(n-|S|)}
          [P_{pi|S} tensor I_{S^c}].                       (19)

Equation (19) is exact even when eta is negative: the coefficients need not
then be probabilities. At the research point eta=11/15 it becomes an
entirely rational finite operator kernel,

    15^n N^n(P_pi)
      =sum_S 11^{|S|} 2^{n-|S|+c_dis(pi,S)}
                  [P_{pi|S} tensor I_{S^c}].               (20)

It maps the group-algebra quotient into itself and hence induces exact maps
between the multiplicity operator blocks of (10). This is a concrete
function--group--operator dictionary, without an approximate CV limit.

The verifier `verify_cycle_kernel.py` checks (20) against repeated local
Pauli conjugation using only integers. Its two implementations are distinct:
one deletes permutation cycles, while the other applies the four physical
Pauli Kraus probabilities to computational-basis matrix entries.

## 6. Exact environment Gram kernel and the remaining difficulty

Let a,b range over the `4^n` Pauli words, let
`p_a=product_i p_{a_i}`, `p=(1-q,q/3,q/3,q/3)`, and write P_a for the
corresponding tensor Pauli operator. The complementary output is exactly

    [N_q^{c,n}(rho)]_{a,b}
        =sqrt(p_a p_b) Tr(P_b^dagger P_a rho).              (21)

For an invariant input (11), (5) makes (21) invariant under
`(spin 0 directsum spin 1)^n`. Its Schur form is therefore

    N_q^{c,n}(rho)=directsum_l [I_{V_l}/(2l+1)] tensor E_l,
                                                                  (22)

where E_l is positive and its trace is the probability of that block.
The receiver has the analogous Schur form with unnormalized positive
multiplicity matrices B_k. Both entropies can be computed by

    S(directsum_l I_{d_l}/d_l tensor E_l)
      = H({w_l})+sum_l w_l[log d_l+S(E_l/w_l)],
    w_l=Tr E_l.                                           (23)

Equations (19),(21),(22) supply exact linear kernels for both sides of
coherent information. Their representation dimensions and number of labels
are polynomial. Their multiplicity matrices remain exponentially large;
the entropy difference of these matrices is the unresolved content of the
tight problem. Small Casimir/eigenvalue labels by themselves do not bound
that difference.

### 6.1 Completely positive multiplicity subchannels

Here is an exact channel dictionary that does not rely on the redundant
permutation basis. Fix Schur isometries

    W_A,j:V_j tensor M_j -> A^n,
    W_B,k:V_k tensor M_k -> B^n,
    W_E,l:V_l tensor M_l^E -> E^n.

Define the CPTP sector embedding

    J_j(tau)=W_A,j [I_Vj/d_j tensor tau] W_A,j^dagger.

For arbitrary operators tau on M_j, set

    K^B_{k<-j}(tau)
      =Tr_Vk[W_B,k^dagger N_q^n(J_j(tau)) W_B,k],
    K^E_{l<-j}(tau)
      =Tr_Vl[W_E,l^dagger (N_q^c)^n(J_j(tau)) W_E,l].       (24)

Each map is completely positive and trace nonincreasing; the traces sum
to Tr tau separately on the two sides. Invariance implies the exact
identities

    N_q^n(J_j(tau))
       =directsum_k I_Vk/d_k tensor K^B_{k<-j}(tau),
    (N_q^c)^n(J_j(tau))
       =directsum_l I_Vl/d_l tensor K^E_{l<-j}(tau).         (25)

These are equalities of channels, not just spectra of selected states.
They retain arbitrary matrix-valued reference coefficients of tau.

One can construct the Kraus matrices directly from the physical isometry
V_n=V_q^tensor n. For an orthonormal basis e of E^n, a basis vector a of
V_j, and a basis vector m of V_k, the Bob-subchannel Kraus matrix is

    L^B_{k;m,e,a}
      =(1/sqrt(d_j)) (bra m tensor I_Mk) W_B,k^dagger
           (I_B tensor bra e) V_n W_A,j (ket a tensor I_Mj).
                                                                  (26)

Summing L tau L^dagger over m,e,a gives (24). Interchanging Bob and
environment gives the environment Kraus matrices. Clebsch--Gordan fusion
paths implement these Schur isometries without deleting their degeneracy
labels. At rational q, the matrix entries can be represented by algebraic
numbers; all CP statements already follow from (26), so need no numerical
PSD assumption.

### 6.2 The rate is exactly a multiplicity entropy difference

Write X_k=K^B_{k<-j}(tau), Y_l=K^E_{l<-j}(tau). For an unnormalized positive
matrix Z use `S_*(Z)=-Tr Z log Z`, with S_*(0)=0. Equations (25) give

    Ic(J_j(tau),N_q^n)
      =sum_k S_*(X_k)-sum_l S_*(Y_l)
         +sum_k Tr(X_k)log(2k+1)
         -sum_l Tr(Y_l)log(2l+1).                          (27)

The final two sums lie between `-log(2n+1)` and `log(n+1)`. Define the two
direct-sum multiplicity channels

    B_j^mult(tau)=directsum_k K^B_{k<-j}(tau),
    E_j^mult(tau)=directsum_l K^E_{l<-j}(tau),

and

    F_n=max_{j,tau} [S(B_j^mult(tau))-S(E_j^mult(tau))].      (28)

The sector entropy of the unnormalized blocks is included in these direct
sums. Combining (15) and (27) gives the explicit two-sided estimate

    F_n-log(2n+1) <= C_n(q)
       <= F_n+log[(n+1) binomial(n+3,3) J_n].               (29)

In particular

    Q(N_q)=lim_n F_n/n.                                    (30)

This is the promised all-n-equivalent multiplicity-kernel formulation.
An upper bound R is equivalent to `F_n<=nR+o(n)`; a sequence with
`F_n>=nR-o(n)` supplies the corresponding capacity lower bound via (29).

The two reduced channels in (28) must **not** automatically be treated as
an exact complementary pair on input M_j. The embedding J_j prepares a
mixed spin factor; its purifier has dimension d_j and belongs in a
Stinespring complement. Discarding the two output spin factors introduces
further polynomial boundary systems. Their entropy costs are exactly what
(27)--(29) control. This distinction prevents importing a degradability or
single-letterization assertion without proof.

An effective next finite operator certificate must therefore control these
multiplicity kernels, including coherent off-diagonal matrix elements in
each M_j, rather than controlling only the large-spin factor V_j. One can
combine (15) with an independently proved comparison/SOS bound on all these
blocks, paying only its explicit logarithmic remainder. No such sharp
uniform SOS inequality is claimed in this note.

## 7. Scope and references

This is an exact objective-level reduction with a finite-n error bound.
It is not an efficient algorithm for computing capacity, a reduction to
permutation-invariant states, or a theorem suppressing high-order operators.
It yields no new numerical endpoint on its own.

The proof uses standard compact-group Schur orthogonality, Schur--Weyl
duality, elementary entropy exchange, and the quantum coding theorem. The
specific finite-n polynomial costs, cycle kernel, and their proposed use
for the present capacity problem are spelled out here for independent
verification; no literature priority claim is made.

The stronger fixed-singlet completion, exact complementary multiplicity
isometry, and input-independent branch probabilities are proved separately
in `singlet_multiplicity_channel.md`. The arbitrary-single-j theorem above
is useful as its intermediate step. The scope boundary for private
capacity is proved in `private_capacity_singlet_boundary.md`.

Primary background references:

- I. Devetak, *The private classical capacity and quantum capacity of a
  quantum channel*, arXiv:quant-ph/0304127.
- M. Keyl and R. F. Werner, *Estimating the spectrum of a density operator*,
  arXiv:quant-ph/0102027 (Schur--Weyl representation framework).
- M. Hayashi, *Exponents of quantum fixed-length pure-state source coding*,
  arXiv:quant-ph/0202002 (quantum type/representation methods).
