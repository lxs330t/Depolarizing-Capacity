# The depolarizing capacity is exactly a fixed-singlet multiplicity problem

This theorem was proposed by the root thread, completed jointly with the
operator workstream, and independently checked by the audit workstream.
It is a positive structural reduction, not a solution of the capacity.
The probability kernel in Section 5 is an additional exact calculation by
the operator workstream.

All logarithms are base two. Let N=N_q be the qubit depolarizing channel in
the total-Pauli-error convention, with eta=1-4q/3. Let C_n=max_rho Ic(rho,N^n).
For even n let H_{n,0} be the total-spin-zero subspace, let

    W_{n,0}:M_{n,0} -> (C^2)^n

be a singlet Schur isometry, and define

    S_n=max_{tau in D(M_{n,0})} Ic(W_{n,0} tau W_{n,0}^dagger,N^n).

Tau is an arbitrary mixed state. For n=2m the input multiplicity dimension
is the Catalan number `dim M_{2m,0}=binomial(2m,m)/(m+1)`.

## 1. Main theorem

There is an explicitly defined finite channel K_n on the singlet
multiplicity space, with a genuinely complementary multiplicity channel,
such that

    S_n=max_tau Ic(tau,K_n),                               (1)

and

    Q(N)=lim_{even n->infinity} S_n/n
        =sup_{even n} S_n/n
        =sup_{even n} Q(K_n)/n.                            (2)

In particular the full capacity problem can be restricted, without a
capacity-rate loss, to one fixed total-spin sector and its complete
multiplicity operator algebra. There is no large-spin entropy term left in
(1): it cancels exactly between the complementary outputs.

The following explicit finite-block approximation proves the nontrivial
direction. For even n, let

    r=ceil(log2(n+1)),
    J=min(n/2,floor(n^(2/3))),
    t_n=floor(n/2)+1,
    E_n=2r+log binomial(n+3,3)+log t_n
                    +3n^2/[4J(J+1)]+2J.                  (3)

For every even n>=2 there is an integer j in [0,J] for which

    S_{n+2j} >= C_n-E_n.                                   (4)

The choice J~n^(2/3) gives E_n=O(n^(2/3)) and n+2j=n+o(n).
Equation (4) supplies a constructive normal-form argument; it does not
assert that the best original block of size n is already a singlet.

## 2. Proof of the capacity-preserving singlet completion

### 2.1 A small-key physical Pauli mask makes all two-site marginals flat

Choose n distinct nonzero vectors v_i in F_2^r. For uniform independent
a,b in F_2^r define the local Pauli word

    P_{a,b}=tensor_i X_i^(a dot v_i) Z_i^(b dot v_i).

For every two distinct sites, the two pairs of mask bits are independent
and uniform. Averaging the input over this ensemble makes every two-site
marginal exactly I/4. The mask uses 2r bits of randomness.

Every ensemble letter has the same coherent information, because the
physical N^n and its complement are locally Pauli covariant. For the
averaged input rho',

    Ic(rho',N^n)-Ic(rho,N^n)=chi_B-chi_E >=-H(a,b)=-2r.     (5)

This is an exact finite symmetry operation. There is no typical-input
assumption.

### 2.2 Collective SU(2) twirling and a low-spin sector

Twirl rho' collectively by SU(2). As proved in `schur_rate_reduction.md`,

    |Ic(T_SU2 rho',N^n)-Ic(rho',N^n)|
                                     <=log binomial(n+3,3).(6)

The two-site marginals remain I/4. With

    J_vec=(1/2)sum_i sigma_vec_i,

this gives exactly

    Tr(J_vec^2 T_SU2 rho')=3n/4.                            (7)

Write the twirled state as the Schur mixture

    directsum_j p_j [I_{V_j}/(2j+1)] tensor tau_j.

The total weight w of sectors j>J obeys

    w<=3n/[4J(J+1)].                                      (8)

The coherent information of a mixture is at most the average coherent
information plus H(p). Every high-spin sector has Ic<=n. The maximum M_low
over the low-spin sectors is nonnegative: n is even and j=0 contains pure
physical inputs, whose coherent information is zero. Therefore

    Ic(T_SU2 rho',N^n)<=M_low+wn+log t_n.                   (9)

Combining (5),(6),(8),(9) produces a j<=J and an arbitrary mixed tau_j
with

    Ic([I_Vj/(2j+1)] tensor tau_j,N^n)
      >=C_n-2r-log binomial(n+3,3)-log t_n
                                     -3n^2/[4J(J+1)].      (10)

Restricting to even n is useful in (9); it avoids an unnecessary sign
qualification for M_low. It does not affect capacity regularization.

### 2.3 Complete the spin factor into an exact singlet

Realize another spin-j representation as the symmetric subspace of 2j new
physical qubits. In a standard angular-momentum basis the two spin-j
factors have the normalized singlet

    |Omega_j>=(1/sqrt(2j+1)) sum_{m=-j}^j
                         (-1)^(j-m)|j,m>|j,-m>.

Replace the maximally mixed old V_j factor by |Omega_j><Omega_j| with these
new physical qubits, retaining the same tau_j. The resulting input omega
has total spin zero on n+2j qubits and has exactly the desired old marginal.

For any channel used on the newly appended b-qubit system C, the universal
increment bound is

    |Ic(omega,N^{n+b})-Ic(Tr_C omega,N^n)|<=b.              (11)

One exact identity, with R purifying the full input and with B the old
receiver, D the new receiver, is

    Delta Ic=S(C|RB)+I(R:D|B)>=-S(C)>=-b.

The equivalent identity

    Delta Ic=S(C|B)-I(R:E_new|BD)<=b

proves the other sign. In particular (11) does not depend on the dimension
of a chosen channel environment. Apply b=2j<=2J to (10) to obtain (4).

### 2.4 Close the limit and the supremum

The product of two singlet inputs is again a singlet, and coherent
information adds on product inputs. Thus S_{n+m}>=S_n+S_m for even n,m.
Also S_n>=0. Fekete's lemma gives

    lim_even n S_n/n = sup_even n S_n/n <=Q(N).

Equation (4), C_n/n->Q(N), and E_n=o(n) give the reverse inequality.
This proves the first two equalities of (2). The operational multiplicity
channel below proves the last equality.

## 3. A genuinely complementary multiplicity isometry

The physical isometry `V_q^n` intertwines collective SU(2). If its input is
in the spin-zero sector, the joint receiver--environment output also lies
in the invariant sector of

    B^n tensor E^n
       = [directsum_k V_k^B tensor M_k^B]
           tensor [directsum_l V_l^E tensor M_l^E].

A singlet exists in V_k tensor V_l if and only if k=l, and then it is
unique. Consequently there are linear maps

    A_k:M_{n,0} -> M_k^B tensor M_k^E,
    sum_k A_k^dagger A_k=I,

for which, after reordering tensor factors,

    V_q^n W_{n,0}=directsum_k |Omega_k>_{V_k^B V_k^E}
                                                   tensor A_k.    (12)

Only receiver-allowed k=0,...,n/2 occur. Although the full environment
representation has spins as large as n, all higher-spin environment blocks
are exactly zero for a singlet input.

Define the multiplicity isometry

    W_mult= sum_k |k>_K_B |k>_K_E tensor A_k.                (13)

Its receiver output channel K_n and complement K_n^c are

    K_n(tau)=directsum_k X_k(tau),
    X_k(tau)=Tr_{M_k^E} A_k tau A_k^dagger,

    K_n^c(tau)=directsum_k Y_k(tau),
    Y_k(tau)=Tr_{M_k^B} A_k tau A_k^dagger.                  (14)

Joint coherence between different k in (12) is retained in (13); partial
trace of either side kills it because the opposite labels are orthogonal.
Thus no hidden sector-dephasing assumption is present.

The two physical channel outputs are exactly

    N^n(W0 tau W0^dagger)=directsum_k pi_{V_k} tensor X_k,
    Nc^n(W0 tau W0^dagger)=directsum_k pi_{V_k} tensor Y_k.   (15)

Both sides have the same block weights

    p_k(tau)=Tr X_k(tau)=Tr Y_k(tau).

The representation-dimension terms `p_k log(2k+1)` therefore cancel
*exactly*, including their weights. This gives

    Ic(W0 tau W0^dagger,N^n)
      =sum_k S_*(X_k)-sum_k S_*(Y_k)
      =Ic(tau,K_n),                                       (16)

with S_*(Z)=-Tr Z log Z. The classical block entropy also cancels when
normalized conditional block states are used.

Bob can discard the maximally mixed spin factors in (15) and can reprepare
them conditioned on k. Hence K_n is exactly receiver-equivalent to
`tau -> N^n(W0 tau W0^dagger)`. Its quantum capacity obeys

    Q(K_n)<=nQ(N).

Conversely Q(K_n)>=max_tau Ic(tau,K_n)=S_n. Combine this with the limit
already proved to obtain the final equality in (2).

For comparison, the general single-j multiplicity channels require a
spin-preparation purifier of dimension 2j+1 and are only complementary up to
that boundary. Fixed j=0 is what removes that remaining boundary entirely.

## 4. Exact kernels and the remaining operator problem

Choose Schur isometries at Bob and environment. Then the maps A_k in (12)
are given explicitly by

    A_k=(bra Omega_k tensor I_MBk tensor I_MEk)
                  (W_B,k^dagger tensor W_E,k^dagger)
                       V_q^n W_{n,0},                     (17)

with tensor factors permuted to place the spin factors adjacent. Equations
(4),(17) in `schur_rate_reduction.md` give a finite physical Kraus/fusion
path construction. All multiplicity and Clebsch--Gordan labels are retained.

The singlet projector also has two exact group-algebra descriptions:

    P_0=product_{j=1}^{n/2} [I-J_vec^2/(j(j+1))],           (18)

and, for lambda=(n/2,n/2),

    P_0=(dim M_lambda/n!) sum_{pi in S_n} chi_lambda(pi^-1) P_pi.
                                                                  (19)

Here `J_vec^2=sum_{i<j}P_(ij)+n(4-n)I/4`. The operators P_0 P_pi span the
full endomorphism algebra of M_{n,0}; no linear-independence claim for them
is required. The exact cycle-deletion formula in the companion note thus
determines the receiver kernel on every singlet operator. The environment
Gram kernel determines the complementary side, and (17) relates them as
actual complementary channels.

This gives a fixed cone rather than a new name for an unknown tradeoff:
an arbitrary positive matrix on the Catalan-dimensional space is the input,
and finite known matrices A_k determine both outputs. The unresolved all-n
converse becomes

    sup_tau [sum_k S_*(X_k(tau))-sum_k S_*(Y_k(tau))]
                                                   <=nR+o(n),    (20)

to be matched by explicit inputs in the same cone.

## 5. A closed, input-independent probability kernel

The classical branch weights in (15) are independent of the logical input
tau, and have a simple exact formula. For n=2m, define Laurent coefficients
a_r by

    [A+B(z+z^-1)]^m=sum_{r=-m}^m a_r z^r,
    A=(1+eta^2)/2,  B=(1-eta^2)/4.                          (21)

Then, with a_{m+1}=0,

    p_k=(2k+1)(a_k-a_{k+1}),  k=0,...,m.                   (22)

### Proof of input independence

Every singlet input has J_z=0. For U=diag(e^(i theta),e^(-i theta)),

    N^dagger(U)=cos(theta) I+i eta sin(theta) Z.

On every computational-basis vector of weight m, the diagonal product
`[N^dagger(U)]^tensor n` has the same eigenvalue

    (cos^2(theta)+eta^2 sin^2(theta))^m.

Therefore for *every* singlet density operator rho,

    Tr[U^tensor n N^n(rho)]
      =(cos^2(theta)+eta^2 sin^2(theta))^m
      =[A+B(e^(2i theta)+e^(-2i theta))]^m.                 (23)

The receiver is SU(2)-invariant and has character expansion

    Tr[U^tensor n N^n(rho)]
        =sum_k [p_k/(2k+1)] sum_{r=-k}^k e^(2i r theta).

Comparing adjacent Fourier coefficients proves (22), with no dependence
on rho. Equivalently A_k^dagger A_k=p_k I. This latter equality also follows
from permutation covariance and irreducibility of M_{n,0} as an S_n module.

For p_k>0, every A_k/sqrt(p_k) is an isometry. It defines a branch channel
L_{n,k} and its complement. Equation (16) becomes

    Ic(tau,K_n)=sum_k p_k Ic(tau,L_{n,k}).                  (24)

The same tau must be used in every branch; maximizing each branch
independently gives only a relaxation.

### At the research noise point

For q=1/5, eta=11/15,

    [A+B(z+z^-1)]^m=[173+26(z+z^-1)]^m/225^m.              (25)

Thus all weights are rational, with common denominator 225^m=15^n.
For n=2 the weights are `(49/75,26/75)`. For n=4 they are

    (22285,24960,3380)/50625.

They have the exact second moment

    sum_k p_k k(k+1)=3n(1-eta^2)/4=26n/75.                 (26)

The spin label describes a classical noise branch and itself reveals no
logical input information. Typical spin k is on the scale sqrt(n); this
does not simplify the logical multiplicity matrices inside the branch.

## 6. Temperley--Lieb / valence-bond coordinates

For n=2m, noncrossing perfect matchings pi of the ordered 2m sites label a
basis of singlet vectors. Orient every bond from its odd endpoint to its
even endpoint, and place the normalized qubit singlet on each bond. With
this convention the Gram matrix is

    G_{pi,sigma}=2^{L(pi,sigma)-m},                         (27)

where L is the number of closed loops obtained by superimposing the two
matchings. Every noncrossing bond has opposite endpoint parity. The Gram
matrix is positive definite; the noncrossing vectors form the standard
Rumer/Temperley--Lieb singlet basis. The finite verifier checks (27) and
nonzero Gram determinants for n<=10 without using a floating eigensolver.

Here is an elementary all-n independence proof, separate from those finite
checks. Temporarily orient each bond from its smaller to its larger site.
The lexicographically smallest computational word in that valence vector
places 0 at every left endpoint and 1 at every right endpoint. For a
noncrossing matching this is a Dyck word, and the matching is uniquely
recovered from the word by the stack rule. Sort these distinct words and
their corresponding vectors lexicographically. Restriction of the vectors
to these computational rows is triangular with nonzero diagonal: a vector
has no word smaller than its own distinguished word. The vectors are thus
linearly independent. There are Catalan_m of them, equal to the already
known singlet dimension, so they form a basis. Returning to odd-to-even
orientation changes only whole-vector signs and preserves independence.

The positive loop formula follows directly with odd-to-even orientation.
Every component of the superimposed matchings is an even bipartite loop.
There are two compatible spin assignments on each loop; the product of the
two valence-vector amplitudes is positive for each assignment. Each loop
therefore contributes 2 before the shared normalization 2^m. This proves
(27) exactly for all n, in addition to the finite implementation checks.

Let V have these physical vectors as columns. Then W0=V G^(-1/2) is an
orthonormal singlet embedding. Alternatively use the exact cone

    rho=V A V^dagger,  A>=0,  Tr(G A)=1.                    (28)

The cone (28) is often more convenient than introducing square roots of
the Gram matrix. Its dimension is still Catalan; truncating the pairing
set or setting off-diagonal entries to zero would be an additional coding
restriction. The physical channel is applied linearly to every
`|pi><sigma|`; its action is not determined by the number of loops alone
after arbitrary logical superpositions are included.

Equations (12)--(28) give concrete noncommutative kernels, exact branch
weights, and an exact positive operator cone on which coding and converse
can now be tested. They do not provide the missing sharp entropy inequality
(20), a tensorization theorem for it, or a matching positive-rate code.
