# Complete relative-entropy order preserves private capacity

Status: independent proof audit, PASS. All spaces are finite dimensional and
all logarithms have base two. This note corrects the optimistic scope remark
in the previous round: dropping a physical postprocessing requirement does
not remove the private-capacity floor if complete relative-entropy order is
still imposed.

Let H:A->B_H and N:A->B_N be channels, with fixed Stinespring complements
Hc and Nc. Write H >=cRE N when, for every quantum reference Z and every
state pair rho_ZA,sigma_ZA,

    D((id_Z tensor H)(rho) || (id_Z tensor H)(sigma))
       >= D((id_Z tensor N)(rho) || (id_Z tensor N)(sigma)).       (1)

The extended-value convention is understood. It suffices first to prove the
claim for supp(rho) contained in supp(sigma); replacing sigma by a faithful
mixture and taking its limit gives the general statement.

## 1. A coherent-flag identity with all purifiers retained

Take any finite ensemble {p_u,rho_ZA^u}. Omit zero-probability letters and
choose purifications |psi_u>_TZA with the same finite purifier T. Define

    |Psi>_UTZA = sum_u sqrt(p_u)|u>_U |psi_u>_TZA,
    kappa_UTA = Tr_Z |Psi><Psi|,
    sigma_UTA = Delta_U(kappa_UTA).                              (2)

Here Delta_U is complete dephasing of the flag. Positivity of a block
matrix gives kappa <= |U| Delta_U(kappa), so all relative entropies used
below are finite and have the required support. For a channel M with
complement Mc, put omega=(id_UT tensor M)(kappa). Dephasing commutes with
the channel, and the pinching relative-entropy identity gives

    D(omega || Delta_U omega) = S(Delta_U omega)-S(omega).         (3)

To evaluate both entropies, apply the Stinespring isometry of M to the
pure state in (2). The resulting state on U T Z B_M E_M is pure.
Its ZE marginal is sum_u p_u (id_Z tensor Mc)(rho_ZA^u), because tracing U
removes the cross-letter terms. Within each dephased letter, TB and ZE
are complementary marginals of the pure state psi_u after the isometry.
Consequently

    D(omega || Delta_U omega)
       = H(p) + sum_u p_u S((id_Z tensor Mc)(rho_ZA^u))
                    - S((id_Z tensor Mc)(sum_u p_u rho_ZA^u))
       = H(p) - chi({p_u,(id_Z tensor Mc)(rho_ZA^u)}).             (4)

Crucial conventions: Z is traced out BEFORE applying (1), while U and T
are kept as its quantum reference. Z is kept on the complementary side
of the entropy evaluation. This is why (4) covers arbitrary mixed input
letters and arbitrary retained quantum references, not only pure letters.

## 2. Complementary order reverses exactly

Applying (1) to kappa and Delta_U kappa, with reference UT, and then (4)
gives, for every ensemble on ZA,

    chi({p_u,(id_Z tensor Hc)(rho_u)})
       <= chi({p_u,(id_Z tensor Nc)(rho_u)}).                    (5)

For supported states rho,sigma, apply (5) to the binary rare ensemble
{epsilon,rho;1-epsilon,sigma}. Donald's identity is

    chi_epsilon
       = epsilon D(rho||sigma)
          - D((1-epsilon)sigma+epsilon rho || sigma).             (6)

The last term is o(epsilon) in finite dimension on supp(sigma). Thus
chi_epsilon/epsilon tends to D(rho||sigma). Taking this limit in (5),
then faithful regularization if needed, proves

    H >=cRE N  ==>  Nc >=cRE Hc.                                (7)

Applying (7) to the two complementary channels gives the converse, since
double complements are channel-isometric to the original outputs. Hence

    H >=cRE N  iff  Nc >=cRE Hc.                                (8)

No physical degrading map between H and N has been assumed or constructed.

## 3. Pointwise private-information and capacity monotonicity

For any ordinary mixed ensemble {p_u,rho_A^u}, relative-entropy order
applied to every pair rho_u,bar(rho), followed by averaging, gives

    chi(U:B_H) >= chi(U:B_N).                                   (9)

Equation (5) with trivial Z gives chi(U:E_H)<=chi(U:E_N). Therefore the
private information of EVERY SAME ensemble obeys

    chi(U:B_H)-chi(U:E_H)
       >= chi(U:B_N)-chi(U:E_N).                               (10)

Complete RE order tensorizes directly. For two factors, first apply the
first comparison with the second output as part of the reference, and
then apply the second comparison with the first processed output as part
of the reference. Thus

    H >=cRE N  ==>  H^tensor n >=cRE N^tensor n.                 (11)

Maximizing (10) for each n, dividing by n and using the regularized private
classical capacity formula proves

    P(H) >= P(N).                                               (12)

This remains true for nonphysical comparisons: N need not be any
postprocessing of H.

## 4. The floor for an exactly tractable comparison channel

If P(H)=Q(H), (12) immediately implies Q(H)>=P(N). Degradable H is one
example. Another sufficient condition is complete self-order H>=cRE Hc:

* Ordinary self-order gives chi_B>=chi_E for all ensembles. Thus Ic is
  concave and nonnegative, since pure inputs have Ic=0.
* For any ensemble, private information equals
  Ic(bar rho)-sum_u p_u Ic(rho_u), so it is at most max Ic. A pure-state
  decomposition attains Ic(bar rho), hence P^(1)=max Ic.
* Tensorized self-order, tested on rho_A1...An versus the product of its
  marginals, gives total-correlation T_B>=T_E. Therefore
  Ic(rho,H^n)=sum_i Ic(rho_i,H)-T_B+T_E<=n max Ic.

It follows that P(H)=Q(H)=max_rho Ic(rho,H) in this case as well.

For the present N=D_(1/5), the previous round's independently checked
rational witness proves

    P(N) >= P^(1)(N) > 0.00884506.                              (13)

The witness is frozen in
`research_round2/structure/certify_private_floor.py` and
`research_round2/structure/private_floor_certificate.json`; it uses the
mixed Bloch-radius ensemble r=825/1196 and exact Fraction logarithm bounds.
Combining (12)--(13), EVERY complete-RE comparison channel H with
P(H)=Q(H) has cost strictly above 0.00884506. The same conclusion applies
to block comparisons H_k>=cRE N^k after dividing cost by k.

This is a lower bound on the cost of that converse method. It is neither
a quantum-capacity lower bound nor a proof that P(N)>Q(N). The currently
certified quantum-capacity interval does not change.

## 5. Scope of the correction

The previous suggestion that a nonphysical complete-RE comparison could
bypass the private floor is withdrawn. The comparison cone can still be
larger than physical degradable extensions, and can improve a numerical
bound above this floor. What is excluded is a cost below P(N) while both
complete RE order and P(H)=Q(H) are retained. We have not proved the same
claim for ordinary, unreferenced RE order, pure-state-only comparisons,
charged inequalities, or a restricted global objective without local
complete order.

