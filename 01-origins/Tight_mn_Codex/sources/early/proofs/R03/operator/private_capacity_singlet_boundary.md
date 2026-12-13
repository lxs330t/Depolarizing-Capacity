# Singlet restriction preserves private capacity too

This note records a limitation of the positive singlet normal form. The
normal form is capacity preserving, but is not itself quantum-only. Direct
coherent-information entropy bounds on the reduced channel may still be
quantum-only; complete-RE comparison to a channel with P=Q retains the
private-capacity floor.

Use the notation and exact complementary multiplicity channel K_n from
`singlet_multiplicity_channel.md`. Let

    P_n(N)=max_{ensemble {p_u,rho_u}}
             [Ic(rho_bar,N^n)-sum_u p_u Ic(rho_u,N^n)].

This is the n-copy private information. Let `P_n^sing=P_1(K_n)` for even n.
Then

    P(N)=lim_even n P_n^sing/n
        =sup_even n P_n^sing/n
        =sup_even n P(K_n)/n.                              (1)

Tau in the definition of each private ensemble may be mixed. There is no
claim that P(N)=Q(N), or that their capacity-achieving ensembles coincide.

## 1. Uniform twirl cost applies to private information

If an input averaging operation changes every coherent information by an
amount in [-h,h], it changes the private information of any ensemble by an
amount in [-2h,2h], directly from the ensemble identity above.

The two-wise Pauli mask in the main singlet theorem has h=2r,
`r=ceil(log2(n+1))`. Collective SU(2) twirling has
`h=log binomial(n+3,3)`. Thus applying both operations to every signal in an
optimal private ensemble costs at most

    4r+2 log binomial(n+3,3).                              (2)

Every resulting signal is SU(2)-invariant, and the average has all two-site
marginals I/4. In particular its spin distribution has mean j(j+1)=3n/4.

## 2. Sector selection costs only logarithmically many private bits

Write each twirled signal and the average as

    rho_u=directsum_j p(j|u) rho_{u,j},
    rho_bar=directsum_j p_j rho_bar_j,

where the sector inputs are `rho_{u,j}=pi_Vj tensor tau_{u,j}` and
`rho_bar_j=sum_u p(u|j)rho_{u,j}`.

These intermediate sector ensemble objectives are evaluated using the
original physical channel N^n and its original complement. They are not
automatically the private information of the channel `N^n composed J_j`
on input M_j: the mixed-spin preparation J_j has an additional spin
purifier in its own channel complement. The pure singlet completion below
removes that distinction before K_n is invoked.

For any mixture over sectors,

    Ic(sum_j p_j rho_j)=sum_j p_j Ic(rho_j)+delta,
    |delta|<=H({p_j}),

because delta=chi(j:B)-chi(j:E). Apply this once to the average state and
once to every signal. The private information of the twirled ensemble is

    P_info=sum_j p_j P_info(ensemble conditioned on j)
                              +delta_bar-sum_u p_u delta_u.

Hence

    P_info<=sum_j p_j P_info(ensemble_j)+2 log t_n,
    t_n=floor(n/2)+1.                                     (3)

This step retains the correct conditional signal probabilities p(u|j).
It does not select a sector independently for each signal and then forget
which ensemble was used.

Let J be as in the main theorem and w the average probability of j>J.
Then w<=3n/[4J(J+1)]. Every conditional private information is at most n,
and the best low-spin-sector private information is nonnegative (a
one-letter ensemble achieves zero). Therefore some fixed j<=J satisfies

    P_info(ensemble_j)
      >=P_n(N)-4r-2log binomial(n+3,3)-2log t_n
                                      -3n^2/[4J(J+1)].     (4)

## 3. Complete that common sector into a singlet

Use the same spin-j singlet completion for every signal in the ensemble.
The completion is linear in the multiplicity input tau, so it maps their
average to the completion of the average. Adding b=2j physical qubits
changes each coherent information by at most b, by the universal increment
identity in the main theorem. Thus it changes private information by at
most 2b=4j.

For some j<=J,

    P_{n+2j}^sing >=P_n(N)-E_n^P,
    E_n^P=4r+2log binomial(n+3,3)+2log t_n
                                 +3n^2/[4J(J+1)]+4J.      (5)

Again J~n^(2/3) gives E_n^P=o(n) and n+2j=n+o(n).

Products of singlet ensembles are singlet ensembles, and private
information adds on product ensembles. The even sequence P_n^sing is
therefore nonnegative and superadditive. Equation (5), together with the
private coding theorem `lim P_n(N)/n=P(N)`, proves the first two equalities
in (1). The exact receiver/complement equivalence of K_n and the physical
singlet restriction gives `P(K_n)<=nP(N)`; also `P(K_n)>=P_1(K_n)`.
This proves the last equality in (1).

## 4. Consequence for the next converse

Suppose H_n completely relative-entropy dominates K_n and satisfies
`P(H_n)=Q(H_n)`. The complementary-order/private-monotonicity theorem
independently audited by the team yields

    Q(H_n)>=P(K_n).

Thus an all-n upper-envelope scheme using only such comparisons cannot
have normalized supremum below

    sup_even n P(K_n)/n=P(N)>0.00884506                     (q=1/5).

In fact `P(K_n)/n->P(N)` by the same squeeze between P_1(K_n)/n and P(N),
so any all-n costs satisfying this comparison have asymptotic lower limit
at least P(N). This statement concerns a complete, all-n envelope. A particular finite n
may have a smaller private-information value, so its local number alone
must not be substituted for the asymptotic floor.

What remains available is an inequality directly bounding
`max_tau Ic(tau,K_n)` without simultaneously bounding the convex-roof
private ensemble expression. The exact complementary isometry and fixed
operator cone make that distinction concrete; they do not eliminate it.
