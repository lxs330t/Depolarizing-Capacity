# Independent audit of the fixed-block memory-potential obstruction

Status: rigorous PASS, including exact fixed-b alignment and the endpoint
quantifiers. Channel convention: total Pauli error q=1/5, Bloch contraction
eta=11/15. Put J_n(rho)=Ic(rho,N^n). Previous numerical capacity bounds are
not used, except their positive lower bound in the optional reliability
padding observation below.

## 1. What the proposed assertion actually requires

The proposed loss inequality, with L_n=n/5-J_n and R=1/5-ell, is exactly

    J_(n+b)(omega)-J_n(omega_1:n)
       <= bR + Phi_(n+b)(omega)-Phi_n(omega_1:n),                 (1)
    f(n):=sup_rho |Phi_n(rho)|=o(n).                              (2)

Here b is any fixed positive integer. The universal input quantifier and
UNIFORM endpoint bound in (2) are material. The assertion forces R>=1.

The constant 1 is also valid: replace the new block's noisy channel by
the identity, use coherent-information data processing and subadditivity,

    J_(n+b)(omega)
      <= Ic(omega,N^n tensor id_b)
      = S(B^n A_new)-S(E^n)
      <= J_n(omega_1:n)+b.                                    (3)

Thus the best pointwise increment constant in the entire class (1)--(2)
is EXACTLY 1. In loss notation ell<=-4/5. This says nothing against a
global inequality J_n<=nR with R much smaller than one.

Applying (3) to complementary old/new channels also gives the useful
general identity-independent estimate |J_(n+b)-J_n|<=b.

This pointwise no-go does NOT establish sup_n[C_(n+b)-C_n]=b for the
already optimized sequence C_n=max_rho J_n(rho). That sequence satisfies
0<=C_(n+b)-C_n<=b: tensoring a pure new input proves the lower bound and
(3) proves the upper bound. Formally phi_n=C_n-nQ=o(n) gives
C_(n+b)-C_n=bQ+phi_(n+b)-phi_n, but this potential already contains the
unknown capacity and is not a constructive converse. A reduction proved
only on genuine optimizing inputs, or on a separately justified sufficient
code normal form, is not excluded merely by the universal-state theorem.

## 2. Exact type construction, without approximate compression

Fix m and rational p in (0,1), and write

    rho=(1-p)|0^m><0^m|+p|1^m><1^m|,
    S(rho)=h_2(p).

For t with k=pt integral, let Omega_t be the uniform mixture over strings
of t such blocks with exactly k all-one blocks. Its rank is
K_t=binomial(t,k), every block marginal is rho, and

    d_t=D(Omega_t || rho^tensor t)
       =-log[binomial(t,k)p^k(1-p)^(t-k)] <= log(t+1).             (4)

The bound follows because k=pt is a binomial mode, whose mass is at least
1/(t+1). In particular log K_t=t h_2(p)-d_t.

Let T_B and T_E be the total correlations among the t output blocks.
Because the output block marginals are exactly the corresponding outputs
of rho, data processing of (4) gives 0<=T_B,T_E<=d_t. Therefore

    J_(mt)(Omega_t)=t J_m(rho)-T_B+T_E
                  =t J_m(rho)+O(log t).                         (5)

The error in (5) has absolute value at most d_t, not 2d_t.

An EXACT purification fits in

    q_t=b ceil(log K_t / b)

new physical qubits, with q_t/t -> h_2(p). Send ALL of them through N as
well. The full input Psi_t is pure, so J_(mt+q_t)(Psi_t)=0. No ideal
purification transmission is being granted. Telescope (1) over the q_t/b
successive appended blocks of this ONE input. It gives

    -J_(mt)(Omega_t)
      <= R q_t + Phi_(mt+q_t)(Psi_t)-Phi_(mt)(Omega_t).             (6)

For fixed m,p, both endpoint lengths are Theta(t), and (2) makes the last
difference o(t). Divide by t to get

    R >= -J_m(rho)/h_2(p).                                      (7)

If the original template is only stated for prefix lengths divisible by
b, choose t additionally divisible by b. If it starts in another fixed
residue class, add O(b) pure prefix qubits. None of these choices changes
(5)--(7). A large fixed b is therefore not an escape.

## 3. A rational family forces the right side of (7) to approach one

Let p=2^(-s). Bob's two branch states are products of the commuting
distributions (13/15,2/15) and (2/15,13/15), so

    chi(U:B) <= p m (11/15) log_2(13/2) < 2mp.                   (8)

The strict comparison uses the exact integer inequality 13^11<2^41.
The two environment branch states E0,E1 have

    Tr[P_supp(E0) E1]=121/195=:r.                               (9)

For completeness, in the I,Z sector their unnormalized vectors are
(sqrt(4/5),+/-sqrt(1/15)), with squared norm 13/15 and inner product
11/15. Their X,Y vectors have squared norm 2/15 and are orthogonal.
This gives (9) directly.

The measurement {P_supp(E0)^tensor m,I-P_supp(E0)^tensor m} detects the
rare branch with probability c_m=1-r^m and never fires on the common
branch. Hence

    chi(U:E) >= h_2(pc_m)-p h_2(c_m) >= c_m h_2(p)-p.              (10)

Because each branch input is pure, J_m=chi_B-chi_E. Together with
h_2(p)>=sp, (8)--(10) give the strict rational bound

    -J_m(rho)/h_2(p) > 1-(121/195)^m-(2m+1)/s.                   (11)

For m=20,s=100000 its right side is >0.99951838. First send s to
infinity for fixed m, then m to infinity; (7) proves R>=1. No entropy
perturbation expansion, numerical eigenvalues, or approximate typical
purification is needed.

The standard-library Fraction certificate in
`research_round3/codes/certify_purifier_obstruction.py` was independently
rerun; its output is in `purifier_obstruction_independent.log`.
These ratios use NEGATIVE coherent information and are not capacity
lower bounds.

## 4. Restricting to cuts of terminally reliable codes is insufficient

Suppose one tries (1) only on prefix marginals of a terminal reliable
isometric code. Tensor any independent reliable good encoder V_good with
the fixed pure ancillary state Psi_t above. Order all good physical
qubits first, then Omega_t's mt physical positions, then its compressed
purifier. The full encoder

    V_full|logical> = V_good|logical> tensor |Psi_t>

is still isometric and just as reliable: its decoder ignores the ancillary
outputs. Between the two relevant cuts its Ic increment is still exactly
-J_(mt)(Omega_t), because the independent good-code contribution cancels.

Choose good-code length L_t=ct+o(t) for a fixed c. Its contribution to the
potential endpoints still makes both endpoint sizes Theta(t), so the same
no-go proof applies. More strongly, for any fixed r_min<Q(N), choose a
good-code rate r0 with r_min<r0<Q(N), and then choose finite c large enough
that

    r0 c / [c+m+h_2(p)] > r_min.

The terminal padded code remains above rate r_min. Thus terminal
reliability, even together with any fixed rate threshold below capacity,
does not by itself remove the counterexample.

This statement concerns CUTS of a terminal reliable code. It does not
assert that every intermediate marginal is itself the maximally mixed
input of a reliable code for its entire entropy. A proof restricting to
that narrower class would need a normal-form theorem showing it is
sufficient for the original converse. One cannot replace that theorem by
the phrase 'reliable protocol states.'

## 5. Necessary endpoint repair

On this path any valid potential must satisfy

    Phi_final-Phi_initial
      >= t[-J_m(rho)-R h_2(p)]-O(log t).                         (12)

For the family with -J_m/h_2(p) close to one this is approximately
(1-R) times the compressed-purifier length. It is extensive for each
fixed m,p. A useful charged reduction must retain this contribution and
then prove a distinct bound on its endpoints for the relevant coding
class. The unknown Q(N) must not be inserted into the definition of that
charge. Global inequalities, order-averaged reductions, and endpoint
normal forms remain possible; uniformly o(n) pointwise charges do not.

## 6. The obstruction survives global singlet input restrictions

The new singlet normal form does not by itself repair (1). Here is a
version whose ENTIRE final pure input is a global singlet and whose
successive prefix marginals are all SU(2)-invariant.

Choose any two orthogonal four-qubit singlet vectors psi0,psi1. The
restricted two-dimensional channel T=N^4 composed with this pure embedding
has full Choi rank 32: N has a positive completely-depolarizing CP term,
so J_T is strictly positive on C^2 tensor C^16. Bob's output of each
pure psi_u is full rank 16. Thus the two complementary states E0,E1
each have rank 16, while (E0+E1)/2 has rank 32. In particular

    r=Tr[P_supp(E0) E1]<1.

Bob's D(B1||B0) is finite. Use the orthogonal singlet letters
psi0^tensor l and psi1^tensor l in place of |0^m>,|1^m>. The same
environment Z measurement has rare detection probability 1-r^l. Bob's
Holevo information is at most p l D(B1||B0). Sending p to zero, then l
to infinity, again makes -Ic/h_2(p) approach one. All these old-block
states are supported in total spin zero.

The exact type state has rank K_t as before. Embed its purification label
space into the singlet multiplicity space of q_t new physical qubits.
Its Catalan dimension obeys

    dim M_0(q)=binomial(q,q/2)/(q/2+1)>=2^q/(q+1)^2.

Consequently q_t=log K_t+O(log log(K_t+2)) even qubits suffice. Choose
the next multiple of lcm(2,b) to preserve the fixed-b alignment, costing
only O(b). Every old type basis vector is a singlet, and every new
purifier basis vector is a singlet, so their coherent exact purification
is itself a global singlet. Its intermediate prefix marginals are
SU(2)-invariant by reduced-state covariance.

The ratio q_t/t still tends to h_2(p). Telescoping therefore proves R>=1
even if (1) is required only on all SU(2)-invariant inputs, or on every
prefix cut of pure global singlets, with the same uniform endpoint bound.
This does NOT prove the assertion for a different template that only
permits each successive endpoint itself to have STRICT spin-zero support:
a proper prefix of a singlet need only be invariant, not spin zero.
That narrower quantifier would need its own sufficient normal form.

