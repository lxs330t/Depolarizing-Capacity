# The zero-leakage axis and what a tight tradeoff must prove

All logarithms are base two. This is an independently reconstructed structural theorem, not a new numerical capacity upper bound. The main finite-dimensional model is exactly the certified F=2 extension in `research_round/analytic_flag_family.md`.

## 1. Model and exact loss coordinates

Let N=D_{1/5}:A→B be the qubit depolarizing channel with total Pauli error q=1/5. Fix the exact degradable receiver extension H:A→X=BF, defined by the rational root certificate of the previous round, with Tr_F H=N. A Stinespring isometry has output BFE, so H^c has output E and N^c has output FE. Let

u=Q(H)=max_ρ I_c(ρ,H),

where u∈(0.1199640844556393,0.1199640871980330). For every n and input ρ_{A^n}, choose any purification R and set

A_n(ρ)=nu−I_c(ρ,H^{⊗n}),
Z_n(ρ)=I(R:F^n|B^n)=I_c(ρ,H^{⊗n})−I_c(ρ,N^{⊗n}).

Because H is degradable, coherent information is nonnegative, concave and additive at the optimum; therefore 0≤A_n≤nu. Data processing gives Z_n≥0. Exactly,

A_n+Z_n=nu−I_c(ρ,N^{⊗n}).                                    (1)

The quantum capacity formula is Q(N)=sup_n max_ρ I_c(ρ,N^{⊗n})/n. Define the normalized attainable set as the closure

R_cl = closure { (A_n(ρ)/n,Z_n(ρ)/n): n≥1,ρ a state on A^n }.

It is bounded and hence compact. Tensor-product inputs add both coordinates. Consequently R_cl is convex: rational convex combinations follow by choosing suitable numbers of repeated blocks, and real combinations follow by closure. For every pure input, both coherent informations vanish, so (u,0) belongs to R_cl.

## 2. Reliable quantum codes have asymptotically zero flag leakage

**Theorem 1.** Suppose an entanglement-transmission code for N^{⊗n} has isometric encoder V_n:C^{K_n}→A^n and decoder L_n:B^n→C^{K_n}. Let ρ_n=V_n(I/K_n)V_n†. Let δ_n be the half trace distance between its decoded reference/output state and a K_n-dimensional maximally entangled state. Then

0≤Z_n(ρ_n)≤e_n,
nu−log K_n≤A_n(ρ_n)≤nu−log K_n+e_n,                        (2)

where

e_n=2δ_n log K_n+(1+δ_n)h_2(δ_n/(1+δ_n)).                  (3)

In particular, if δ_n→0 and log K_n/n→r, then

(A_n/n,Z_n/n)→(u−r,0).                                    (4)

**Proof.** The encoded maximally mixed state has S(ρ_n)=log K_n. Winter's uniform continuity inequality for conditional entropy, using dimension K_n of the reference, yields

I_c(R⟩decoded B)≥log K_n−e_n.

Coherent information cannot increase under receiver decoding, so I_c(ρ_n,N^{⊗n})≥log K_n−e_n. The receiver extension and the general entropy bound on coherent information give

log K_n−e_n ≤ I_c(ρ_n,N^{⊗n})
≤I_c(ρ_n,H^{⊗n})≤S(ρ_n)=log K_n.

Subtracting proves both bounds in (2). If δ_n→0, e_n/n→0, since log K_n≤n. This proves (4). ∎

Use of isometric encoders causes no asymptotic restriction in the usual unassisted entanglement-transmission coding theorem. The theorem is not claiming that a finite-block small coherent-information leakage alone guarantees high fidelity; only the reliable-code-to-small-leakage direction was used.

## 3. Exact capacity characterization of the zero axis

**Theorem 2.**

Q(N)=u−min{a:(a,0)∈R_cl}.                                 (5)

Moreover, every r∈[0,Q(N)] gives a point (u−r,0)∈R_cl.

**Proof.** Every achievable rate r<Q(N) admits codes with δ_n→0 and normalized log dimension→r. Theorem 1 places (u−r,0) in R_cl. The endpoint follows by closure. Conversely, if (a,0) is a limit of finite-block input points, then (1) and the regularized coherent-information formula imply u−a≤Q(N). Thus all zero-axis points have a≥u−Q(N), and the preceding coding argument reaches equality. ∎

There is a useful stronger geometric consequence. A finite-block point (a,z) with r=u−a−z>0 certifies an achievable rate r. Applying an outer quantum code to repeated uses of that block produces the zero-axis point (a+z,0) in R_cl. Thus a positive coherent-information point can be converted asymptotically to zero flag leakage, at exactly the corresponding rate. Any globally sharp lower frontier must accommodate this coding closure.

This also shows why an inequality Z_n≥c I_c(ρ,H^{⊗n}) with c>0 cannot hold uniformly in n when Q(N)>0. On reliable codes at any positive rate r, Z_n/n→0 whereas I_c(ρ_n,H^{⊗n})/n→r>0. Our previous-round q=1/5 certificate proves Q(N)>0, so this obstruction applies to the actual model, not only to a hypothetical positive-capacity channel.

## 4. A hinge tradeoff is exactly the original converse

For any explicit candidate rate R≥0, put

f_R(a)=(u−R−a)_+.

**Proposition 3.** The following statements are equivalent:

1. Q(N)≤R.
2. For every finite n and input ρ, Z_n(ρ)/n≥f_R(A_n(ρ)/n).
3. The same bound holds with a uniform additive remainder ε_n→0.

**Proof.** Statement 1 is equivalent, by the capacity formula, to I_c(ρ,N^{⊗n})≤nR for all n and ρ. By (1), this is A_n+Z_n≥n(u−R). Since Z_n≥0, it is precisely statement 2. Statement 2 implies 3 with ε_n=0. For 3⇒2, fix any block length m and input ρ and repeat it k times. Both normalized coordinates are unchanged at length km. Let k→∞; the uniform remainder ε_{km} vanishes and proves statement 2 for that fixed point. ∎

The same repetition argument removes a uniform o(1) remainder from **any** proposed tradeoff f, with no continuity assumption on f required, because the repeated coordinate is exactly unchanged. Therefore an asymptotically uniform statement does not evade finite-block counterexamples.

Equations (1) and (5) are useful research coordinates, but they do not independently solve capacity. Calling f_R a “new entropy inequality” without deriving it from a separate property of the channels would merely rename the desired converse.

## 5. Consequences for the research program

- The sharp bottleneck is the zero-leakage threshold: prove independently that Z_n=o(n) forces I_c(ρ,H^{⊗n})/n≤R. By Theorem 2, its optimal constant is Q(N).
- A matching original-channel code must approach (a,z)=(u−R,0), even if its finite precursor initially lies at z>0. Looking only for an interior tangency can miss the operational saturation point.
- The old numeric bound R<0.10698 already implies the explicit hinge Z_n/n≥(u−0.10698−A_n/n)_+. This is a valid baseline, but is just the old converse rewritten. A claimed improvement needs a new independent certificate.
- A one-copy tradeoff valid only for product inputs cannot certify arbitrary block codes. Quantum memories and coding closure are essential, and a normalized vanishing error term cannot repair a failed finite-block inequality.
- The proposed all-n functional inequality remains a legitimate target, provided its proof comes from a verifiable operator comparison, a completely stable entropy inequality, or another independently certified constraint. Its right-hand side cannot be defined as an unknown multi-copy infimum and then presented as an explicit solution.

## Primary references used for the proof ingredients

- Devetak, *The private classical capacity and quantum capacity of a quantum channel*, arXiv:quant-ph/0304127: the coherent-information coding theorem and regularization.
- Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775, Lemma 2: the conditional-entropy continuity bound in (3).
- The exact extension, full-operator degrading map, and independent rational root certificate are supplied by the previous-round `analytic_flag_family.md` and verifier. No approximate degradability or symmetry restriction on the input is assumed here.

## Independent audit and the finite/asymptotic distinction

`research_round2/audit/finite_markov_strictness.md` proves a complementary fact: for every finite n, every exact-degradable receiver parent of the full-Pauli-rank depolarizing channel, and every mixed input, Z_n is strictly positive. The proof goes through exact Markov recovery, recovery on the input support, complementary-channel equivalence, and a full-Choi-rank obstruction to degradability. Its explicit quantitative bound is positive but decays exponentially with n; it gives no positive lower bound on Z_n/n.

Together, the results show:

- the exact finite-block zero set consists only of the pure-input point (u,0);
- the closed asymptotic zero set is the full interval [u−Q(N),u]×{0};
- finite strictness does not identify its asymptotic endpoint.

The finite-zero conclusion also extends beyond degradable parents to any physical receiver parent H whose coherent information is nonnegative on every input. If Z(rho)=0 for a mixed rho, exact recovery makes H and N mutually receiver-postprocessable on supp rho, so their coherent information agrees for every state on that support. But the restricted depolarizing channel has a pure-input full-rank Bob output, while its environment gains a strictly positive kernel weight when mixed with the maximally mixed support state. For rho_epsilon=(1−epsilon)|v><v|+epsilon I_C/k, Bob's entropy changes by O(epsilon) and the environment entropy changes by c epsilon log(1/epsilon)+O(epsilon), c>0. Hence its coherent information is negative for small epsilon, a contradiction. This includes parents with complete relative-entropy self-domination H≽H^c. The independent audit note records the full proof and the distinction between this generalized qualitative result and the quantitative bound that additionally uses physical degradability.

The independent audit agent checked Theorems 1–2 and Proposition 3 in this note, including the continuity error, isometric-code convention, block repetition argument, and closure at the capacity endpoint. The entropy agent independently checked the audit note's finite rank proof and quantitative constants. Agreement is a cross-check of the explicit proofs, not a substitute for their mathematical steps.

## 6. Leakage is concave, and its concavity gap is private-information loss

This statement holds for **any** physical receiver extension, without degradability. Let V:A→BFE be a Stinespring isometry, let N=Tr_FE Ad_V and H=Tr_E Ad_V, and let R purify rho_A. Global purity gives the exact entropy identity

Z(rho)=I(R:F|B)=S(BF)−S(E)−S(B)+S(FE)
=S(F|B)+S(F|E).                                               (6)

Conditional entropy is concave in the joint state. Both joint states BF and FE depend linearly on rho, so Z is concave. Z is nonnegative by weak monotonicity (equivalently the CMI expression), and vanishes on pure inputs.

More precisely, for any finite ensemble {p_u,rho_u} averaging to rho, form the classical register U and its output state on UBFE. Directly expanding the conditional mutual informations gives

Z(rho)−sum_u p_u Z(rho_u)
=I(U:F|B)+I(U:F|E) >=0.                                      (7)

This has an exact private-information interpretation. Using the actual complementary outputs E for H and FE for N, define the one-ensemble private informations

P_H(U)=I(U:BF)−I(U:E),
P_N(U)=I(U:B)−I(U:FE).

The chain rule yields

P_H(U)−P_N(U)=I(U:F|B)+I(U:F|E),                              (8)

so the concavity gap in Z is exactly the private-information loss on discarding F. These are quantities of a specified ensemble, not optimized capacities. This directly explains the shared origin of flag leakage and the private-capacity obstruction for physical parents.

For the exact F=2 parent, Z is invariant under all input Pauli conjugations: the parent and original channels have the required covariant output representations, so both coherent informations are invariant. Pauli twirling any n-use input to I/2^n and using concavity gives

0<=Z_n(rho)<=Z_n(I/2^n)
=n[u−(1−H_4(1/5))].                                         (9)

The upper endpoint is attained by the product maximally mixed input and is about 0.1588846813 n bits. This is a characterization of the slack coordinate, not an additional upper bound on the original capacity. In contrast, reliable positive-rate codes can have Z_n=o(n), showing that their collective conditional correlations can remove a macroscopic leakage present for the independently maximally mixed input.
