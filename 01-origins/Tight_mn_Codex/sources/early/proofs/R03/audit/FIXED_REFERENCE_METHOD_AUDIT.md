# Independent audit of the fixed-reference affine entropy-gap route

Status: identities, conditional implication, and method obstruction PASS.
The proposed global gap inequality remains UNPROVED. This note audits
`research_round3/entropy/fixed_reference_affine_gap.md`.

## 1. Exact identity and the conditional capacity cost

Write h=H(4/5,1/15,1/15,1/15)-1>0, pi_n=I/2^n, and
epsilon_n=Nc^n(pi_n). Every canonical complementary output has the same
diagonal Pauli-word probabilities as epsilon_n. Therefore, for all rho,

    Ic(rho,N^n)=-hn+D(Nc^n rho||epsilon_n)-D(N^n rho||pi_n).       (1)

If the difference of these two specified-reference divergences obeys

    gap_n(rho)<=kappa[n-S(rho)]+o(n)                           (2)

uniformly over inputs, with kappa>=0, then Ic<=S(rho) gives

    (1+kappa) Ic <= (kappa-h)n+o(n),
    Q(N)<=(kappa-h)/(1+kappa).                                (3)

No complete RE order, arbitrary reference state sigma, or conditional
memory order has been assumed. Thus the private-capacity monotonicity
obstruction cannot be imported just by renaming (2) a comparison.

For the singlet channel K_n, irreducibility under S_n makes both adjoint
log-reference operators scalar. This gives the analogous exact identity
about Pi_n=I/Cat(n/2). Moreover its Ic baseline differs from -hn by at
most n-log Cat(n/2)=O(log n), by data processing from pi_n. The singlet
specified-reference affine bound therefore has the same asymptotic cost.

## 2. A common classical code forces an explicit method floor

For the uniform Z-basis input alphabet, Bob's Holevo information is

    C_Z=1-h_2(2/15)=0.433490493447094...,

and Eve's is C_Z+h. At every fixed rate c<C_Z, standard cq random coding
for the two channels gives the SAME codebook with vanishing average error
for both receivers (their decoders may differ). The expectations of the
two errors both vanish, so a union/Markov argument selects a simultaneous
good code. Codewords may be distinct: with iid uniform binary sampling,
their collision probability is at most 2^[n(2c-1)+o(n)], tending to zero
since C_Z<1/2. Equivalently one may invoke finite-compound cq coding.

The uniform mixture rho_n of those orthogonal pure product codewords has
S(rho_n)=log K_n=nc+o(n). Fano plus Holevo data processing give
chi_B,chi_E=log K_n-o(n). Pure letters have zero Ic, so

    Ic(rho_n,N^n)=chi_B-chi_E=o(n).                            (4)

Substitution of (4) into (1)--(2) forces h<=kappa(1-c). Let c increase
to C_Z. Consequently

    kappa>=h/(1-C_Z)=0.068702457030981...,

and the effective cost in (3) obeys

    (kappa-h)/(1+kappa)
       >= h C_Z/(1-C_Z+h)=0.027867309374516....                 (5)

This is a limitation of the proof family, NOT a capacity lower bound.
It excludes tightness of (2) if the actual Q lies below (5), while still
leaving constants potentially improving the old 0.09719 upper bound.

Primary cq-coding reference: Bjelakovic--Boche, arXiv:0710.3027. The
specific two-receiver case also follows directly by the shared random
codebook argument above; the output Hilbert spaces can be embedded in a
common finite space if using the compound formulation.

## 3. Why singlet-only tests retain the same obstruction

Transfer F_kappa=Ic+kappa S, rather than trying to preserve its two terms
separately in sector selection. The mask/twirl raises entropy and loses
only O(log n) in Ic. Sector mixing satisfies

    F_kappa(mixture)
       <=sum_j p_j F_kappa(pi_Vj tensor tau_j)
                            +(1+kappa)H(p).                   (6)

High-spin weight is O(n^(-1/3)) after two-flat masking, and every sector
has F_kappa<=(1+kappa)n. A low-spin sector thus retains
F_kappa>=kappa nc-o(n) for the common-code family. Its singlet completion
uses 2j=o(n) new noisy qubits, changes Ic by at most 2j, and removes only
log(2j+1) input entropy. The completed singlet still has
F_kappa>=kappa nc-o(n). Comparing with the singlet form of (2) gives
the same h<=kappa(1-c). No single chosen sector was required to preserve
S and Ic separately.

## 4. Local curvature and all-reference traps

At one qubit's maximally mixed reference, the ratio of the gap Hessian
to the input-RE Hessian is

    (8/55) ln 12-91/225=-0.043003477202553...,

yet a pure input has positive exact gap h. Thus even a negative reference
Hessian does not prove a nonpositive GLOBAL gap. The ratio follows from
the two environment off-diagonal Pauli pairs (I,Z) and (X,Y), followed by
subtracting Bob's eta^2 coefficient.

Conversely, replacing the specified reference by EVERY reference state
is substantially stronger. With an orthogonal pure rare letter and its
near-pure mixture, Bob's RE stays bounded while a complement support
measurement gives c_m log(1/p)+O(1). Input RE is log(1/p). Repeating the
two branch letters makes c_m tend to one. Any such uniform all-block
arbitrary-reference coefficient therefore requires kappa>=1.

The fixed-reference target is the open space BETWEEN these two traps.
Its resolution needs global input control beyond the maximally mixed
Hessian; it is not established by any certificate of this round.

## 5. Independent arithmetic reruns

Fresh runs of `certify_entropy_method_floors.py` and
`certify_pairwise_pauli_mask.py` both passed. Their logs and the independent
mask JSON are in this audit directory. The former uses exact Fraction
atanh-log intervals, the latter exact F_2 arithmetic. Finite mask checks
are regression checks; the all-n independence theorem follows from the
binary linear-algebra proof, not from enumerating finitely many n.

