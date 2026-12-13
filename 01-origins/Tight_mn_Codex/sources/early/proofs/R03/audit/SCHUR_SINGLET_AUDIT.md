# Independent audit: a rate-preserving singlet multiplicity normal form

Status: PASS for the mathematical reductions below. They give an exact
capacity-equivalent operator problem, not a new numerical capacity value.
No literature-priority claim has been checked. All logarithms are base two.
Let N be any qubit depolarizing channel, with Bloch contraction eta, and
C_n=max_rho Ic(rho,N^n). The target channel has eta=11/15.

## 1. A low-entropy mask and collective twirl cost only O(log n)

For n even, put k=ceil(log_2(n+1)) and choose distinct nonzero vectors
v_1,...,v_n in F_2^k. For independent uniform a,b in F_2^k apply local
Paulis X^(a.v_i) Z^(b.v_i). Every pair of local Pauli labels is independent
uniform: distinct nonzero binary vectors are linearly independent. Thus
the averaged input has every two-site marginal exactly I_4/4. Its seed
entropy is 2k.

Both N and its canonical Pauli complement are covariant under each local
Pauli. Every branch therefore has the same receiver and environment
entropy as the original input. The coherent-information change on
averaging is chi_B-chi_E, whose absolute value is at most 2k. This bound
is uniform over the input, including mixed inputs.

Next apply the collective SU(2) input twirl. On n qubits its Kraus rank is

    K_A(n)=sum_j(2j+1)^2=binomial(n+3,3).                        (1)

Its input entropy increase is at most log K_A by entropy exchange. For
the collective orbit ensemble, both output Holevo quantities are between
zero and this input Holevo quantity by data processing. Hence the
ABSOLUTE Ic change is at most log K_A. This improves the also valid
canonical-environment twirl bound log[sum_(l=0)^n(2l+1)^2].

Let T denote mask followed by collective twirl, and set

    d_n=2 ceil(log_2(n+1))+log K_A(n).

Then |Ic(T rho)-Ic(rho)|<=d_n for EVERY rho. The two-site marginals of
T rho remain I_4/4.

## 2. A low-spin sector retains the regularized quantum objective

Write the collective twirled state as

    T rho=directsum_j p_j pi_Vj tensor tau_j,
    pi_Vj=I_(2j+1)/(2j+1).

All multiplicity states tau_j are arbitrary MIXED states. No permutation
average on these multiplicity spaces is allowed. The sector-ensemble
Holevo identity gives

    Ic(T rho)<=sum_j p_j Ic(pi_Vj tensor tau_j)+log J_n,
    J_n=n/2+1.                                                (2)

Because the input is two-flat,

    sum_j p_j j(j+1)=Tr(J_total^2 T rho)=3n/4.                   (3)

For cutoff J=n^(2/3), the total high-spin weight is
w<=3n/[4J(J+1)]. Every sector Ic is at most n. The best low-spin Ic is
nonnegative: j=0 is present for even n, and a pure multiplicity state
there is a pure physical input with Ic=0. Therefore (2), without any
division by 1-w or sign assumption about an optimizer, gives

    max_(j<=J,tau) Ic(pi_Vj tensor tau)
       >= C_n-d_n-log J_n-w n.                                (4)

This is C_n-O(n^(2/3)). Restricting to even n loses no regularized rate.

## 3. Sublinear physical completion makes the whole input a singlet

Choose j,tau from (4). Append b=2j PHYSICAL qubits in their symmetric
spin-j subspace, and pair their spin with the original V_j in a normalized
spin-j singlet. Keep tau on the original multiplicity factor. The new
input is supported in total spin zero, and its old marginal is exactly
pi_Vj tensor tau. Its length is N=n+2j=n+O(n^(2/3)), still even.

For ANY old/new channel and input, adding b physical input qubits changes
Ic by at most b. The upper bound follows by replacing their channel with
the identity and using S(A_new|B_old)<=b. Apply the same argument to both
complementary channels for the lower bound. Thus this completion loses at
most 2j, and all appended qubits are subject to the same physical noise.

Let S_N be the maximum physical Ic over spin-zero inputs at even length N.
We have proved S_(n+2j)>=C_n-O(n^(2/3)), while S_N<=C_N. Spin-zero inputs
are closed under tensor products; S_N is consequently superadditive on
even lengths and nonnegative. Fekete's lemma and the capacity coding
theorem now give

    Q(N)=sup_(N even) S_N/N=lim_(N even -> infinity) S_N/N.         (5)

This is also a code normal form: apply the ordinary coding theorem to a
fixed spin-zero restricted channel and concatenate its physical embedding.
All resulting encoded states remain in global total spin zero. No
efficient encoder or decoder is asserted.

## 4. The singlet restriction has an EXACT complementary multiplicity pair

Let M_0 be the spin-zero input multiplicity space, of Catalan dimension
binomial(2m,m)/(m+1) when N=2m. The canonical physical Stinespring isometry
intertwines SU(2), with receiver representation (spin-1/2)^N and
environment representation (spin-0 directsum spin-1)^N. Its restriction
to trivial-representation input must have the form

    W_phys= sum_j |Omega_j>_(V_Bj V_Ej) tensor A_j,
    A_j:M_0 -> M_Bj tensor M_Ej,
    sum_j A_j^dagger A_j=I_M0.                                (6)

Indeed an invariant vector in V_j tensor V_l exists precisely when j=l,
and the invariant coupling then has dimension one. Choose normalized
Omega_j. This proves (6), including its normalization.

Define a genuine isometry into direct-sum multiplicity outputs by

    W_mult=sum_j |j>_B |j>_E tensor A_j.                        (7)

The sum in (7) is COHERENT. It must not be replaced at the joint-isometry
level by a classical mixture. On tracing either side, all j!=l cross
terms vanish because that traced side's sectors are orthogonal. Therefore

    K_N(tau)=directsum_j Tr_MEj(A_j tau A_j^dagger),
    K_N^c(tau)=directsum_j Tr_MBj(A_j tau A_j^dagger)             (8)

are exact complementary channels. The physical receiver/environment
marginals are obtained by conditionally adding pi_Vj to the corresponding
block. Conversely tracing those representation factors gives (8).
These are channel equalities with arbitrary quantum reference coefficients.

The two sides have identical sector weights. Hence their representation
entropy terms sum_j p_j log(2j+1) cancel EXACTLY, and

    Ic(tau,K_N)=Ic(embedded tau,N^N).                           (9)

There is no O(log N) boundary error at the singlet stage. One need not
recreate the joint Omega_j entanglement locally to establish receiver
channel equivalence; (6)--(8) already establish the complementary pair.
For a general nonzero input spin, preparing a mixed spin factor has an
extra purifier and this exact complement conclusion would not follow.

## 5. Exact input-independent sector flags

For any singlet input rho at N=2m, use
U=diag(e^(i theta),e^(-i theta)). Since N^dagger(U) has diagonal entries
cos(theta)+/-i eta sin(theta), and every computational basis string in
the singlet support has exactly m zeros and m ones,

    Tr[U^tensor N N^N(rho)]
       =(cos(theta)^2+eta^2 sin(theta)^2)^m.                    (10)

Set z=e^(2i theta), A=(1+eta^2)/2, B=(1-eta^2)/4, and

    [A+B(z+z^(-1))]^m=sum_r a_r z^r.

The same character is sum_j[p_j/(2j+1)] sum_(r=-j)^j z^r. Thus

    p_j=(2j+1)(a_j-a_(j+1)), a_(m+1)=0,                        (11)
    A_j^dagger A_j=p_j I.                                    (12)

Equation (12) follows because (11) holds for every density input. An
independent proof uses permutation covariance: the pulled-back output
spin projector commutes with S_N and is scalar on its irreducible singlet
multiplicity module. For eta=11/15, A=173/225 and B=26/225. At N=2,
p_0=49/75 and p_1=26/75, matching direct physical depolarization.

For p_j>0, A_j/sqrt(p_j) is an isometry. Thus K_N is a flagged mixture of
genuine branch channels with an input-independent flag known to BOTH
receiver and environment, and Ic(tau,K_N)=sum_j p_j Ic(tau,K_(N,j)).
The arbitrary multiplicity input tau is shared across branches. Knowing
only their weights does not optimize or bound this noncommutative entropy
difference.

## 6. The private capacity has the same singlet normal form

For an ensemble E={p_u,rho_u}, write its physical private information as
Priv(E)=Ic(bar rho)-sum_u p_u Ic(rho_u). Applying the SAME mask and twirl
to every letter loses at most 2d_n. Decompose each invariant signal by
its input spin j and introduce the joint classical flag (U,J). The exact
identity is

    Priv(U)=sum_j p_j Priv(U|J=j)
           +[I(J:B)-I(J:E)]-[I(J:B|U)-I(J:E|U)].                 (13)

The bracket contribution is at most H(J)+H(J|U)<=2 log J_n. The averaged
input is two-flat, so its high-j weight has the bound in (3). Conditional
private information is at most n, and its low-j maximum is >=0 by a
singleton ensemble. Hence some low j retains P^(1)(N^n)-O(n^(2/3)).

At this intermediate stage the sector objective must still mean the
private information of PHYSICAL input states pi_Vj tensor tau_u under
the ORIGINAL N^n complement. It must not be called the private information
of N^n after mixed-spin preparation: that channel's true complement has
an additional spin purifier.

Perform the same singlet completion on every tau_u. The old marginal is
preserved for each signal and its average. Each physical Ic changes by
at most 2j, so private information changes by at most 4j. The resulting
singlet embedding is pure; its private information now equals that of
the exact complementary pair (8), with no hidden spin purifier.

P^(1)(K_N) is superadditive on even N by product singlet embeddings and
product ensembles. Its normalized limit is therefore P(N), just as in
(5). In particular

    P(N)=lim_(N even) P^(1)(K_N)/N
        =sup_(N even) P(K_N)/N.                               (14)

Thus the singlet reduction itself does NOT erase the private floor. A
successful tight quantum converse must still control the quantum coding
objective rather than bounding a larger private objective by default.

## 7. Exact singlet channels beyond the trivial one are not degradable

For the target noise, every K_N with even N>=4 is nondegradable. Put
k=dim M_0=Cat(N/2)>1 and D=sum_j dim M_Bj=binomial(N,N/2). The positive
completely-depolarizing CP term in N^N and the pure singlet embedding give
after receiver compression

    J_(K_N) >= c I_k tensor [directsum_j (2j+1) I_MBj] >0

for some c>0. Thus K_N has full Choi rank kD, and every pure input has
full-rank D-dimensional receiver output.

Suppose a degrading channel existed. On any one pure input, its receiver
state is full rank while its environment state has rank D, by purity of
the dilation. Positivity of the degrading map then forces its ENTIRE
range into that D-dimensional environment support: if beta>=lambda I,
the positive operator D_map(I) has support contained in D_map(beta).
But the environment output of the maximally mixed logical input has
rank kD, equal to the minimal Choi rank. This is a contradiction.

The four-qubit K4 is additionally non-antidegradable by the independently
rerun strict dual certificate; see `K4_NONANTIDEGRADABLE_AUDIT.md`.
Neither conclusion establishes a positive capacity for K4. The exact
singlet reduction is a restriction of the capacity problem, not a route
to an automatically degradable family.

