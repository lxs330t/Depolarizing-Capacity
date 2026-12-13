# A finite operator certificate for all-block quantum-information comparison

This note closes a proof bridge and an exact test case. It does **not** improve the previous-round capacity upper bound 0.10698. The new proof ingredient is an independent reconstruction and implementation of the signed-lift CP-defect criterion from Zhu–Wang, arXiv:2607.24693, Theorem 3.3. Complete relative-entropy ordering and its tensorization are established in Hirche–Rouzé–Stilck França, arXiv:2011.05949v4, Proposition 2.3 and Lemma 3.1. Hirche, arXiv:2610.03706v1, gives a recent estimation interpretation. Our search outputs below are numerical exploration, not exact feasibility certificates.

## 1. The independently checkable finite condition

Let M:A→B and H:A→X be channels with faithful effective outputs M(I)>0 and H(I)>0. Let J:L(B)→L(X) be a complex-linear Hermiticity-preserving observable map. Its Hilbert–Schmidt adjoint is J†. Suppose

H† J=M†,                                                        (1)

and define the operator-valued map on input matrices

Delta_J(tau)=L_{M(tau)}−J† L_{H(tau)} J,
where L_s(Y)=sY and L_s acts on the Hilbert space HS(B) of matrices. (2)

Assume Delta_J:L(A)→L(HS(B)) is completely positive. This is an ordinary finite Choi-positivity condition:

C_Delta=sum_ij |i><j|⊗[L_{M(Eij)}−J† L_{H(Eij)} J] >=0.         (3)

No physical simulation M=D H is required, and J need not be positive. Equations (1) and (3), rather than a single-input SDPI estimate, are the proposed new certificate class.

**Theorem 1.** For every finite quantum reference R and every pair of input states rho_RA,sigma_RA with supp rho⊆supp sigma,

D((id_R⊗M)(rho)||(id_R⊗M)(sigma))
<=D((id_R⊗H)(rho)||(id_R⊗H)(sigma)).                            (4)

The same comparison holds with M^{⊗n},H^{⊗n} for every n and every correlated input pair.

### Proof of the single-use complete comparison

It suffices first to take sigma_RA positive definite. Positivity of (3) implies positivity at all reference amplifications. After the standard row-vectorization identification HS(RB)=R⊗B⊗R'⊗B', and a permutation of factors, this gives

L_{M_R(sigma)} >= J_R† L_{H_R(sigma)} J_R.

Because J preserves adjoints, the analogous inequality holds for right multiplication R_s(Y)=Ys. Hence for every theta∈[0,1],

A_theta=(1−theta)L_{M_R(sigma)}+theta R_{M_R(sigma)}
>=J_R† B_theta J_R,
B_theta=(1−theta)L_{H_R(sigma)}+theta R_{H_R(sigma)}.

For any Hermitian tangent T_RA, reconstruction implies M_R(T)=J_R†H_R(T). The variational inverse formula gives

<M_R(T),A_theta^{-1}M_R(T)>
=sup_Y {2 Re<H_R(T),J_RY>−<Y,A_thetaY>}
<=sup_Y {2 Re<H_R(T),J_RY>−<J_RY,B_thetaJ_RY>}
<=<H_R(T),B_theta^{-1}H_R(T)>.

Integrating theta from 0 to 1 is exactly the Bogoliubov–Kubo–Mori metric comparison; on matrix units the inverse logarithmic mean is

int_0^1 [(1−theta)L_s+theta R_s]^{-1} dtheta.

The second-order integral identity for relative entropy, along sigma+t(rho−sigma), then yields (4). General supported state pairs follow by mixing both with a common faithful state and taking the limit. This is precisely the proof bridge in the cited literature, spelled out to identify every reference and positivity assumption.

### Tensorization and capacity consequence

Replace one use at a time. At each replacement, all other output systems and R serve as the reference in (4). This proves the tensor comparison, including heterogeneous products.

For an input rho_{A^n} purified by R, set sigma_RA=rho_R⊗rho_{A^n}. Equation (4) becomes

I(R:B^n)_M <= I(R:X^n)_H.

Subtract the same S(R)=S(rho). Therefore

I_c(rho,M^{⊗n}) <= I_c(rho,H^{⊗n}).                           (5)

If H has an independently proved single-letter capacity u_H, for example because it is degradable or completely receiver-less-noisy than its complement, then

Q(M)<=u_H.                                                     (6)

Unlike defining a tradeoff as an unknown multi-copy minimum, (1)–(3) are finite algebraic checks. A new numerical upper bound still requires finding a parent H with u_H below the existing baseline and rigorously certifying those checks.

## 2. The Schur-complement search used here

Let C_M be the Choi matrix of tau↦L_{M(tau)}, C_H the corresponding matrix for H, and K=I_A⊗J. Then

C_Delta=C_M−K† C_H K.

Writing C_H=F†F gives the semidefinite constraint

[[ C_M, K† F† ],[ F K, I ]] >=0.                              (7)

It is affine in the entries of J. Reconstruction (1), Hermiticity preservation and unitality are linear constraints. Thus for a **fixed parent**, the complete CP-defect search is a finite SDP. Optimizing the parent remains nonconvex.

If C_M is singular, its kernel must be annihilated by F K. One may impose that exact linear condition and whiten the positive support of C_M. The test becomes ||F K C_M^{−1/2}||<=1 on that support. Ignoring the kernel condition would be an invalid relaxation. Several numerical objectives equal one because unitality forces structural singular values equal one; raw optimizer feasibility near that value is not an exact certificate.

For a Pauli-covariant qubit-input parent with a qubit flag, equivariance reduces a lift from 2×2 observables to 4×4 observables to J(P_a)=P_a⊗L_a. For self-comparison H versus H^c, both operator spaces have dimension 16 and decompose into four Pauli-character sectors. The exploratory scripts implement these finite character blocks without discarding quantum references.

## 3. An exact depolarizing-versus-erasure test case

Write D_eta(X)=eta X+(1−eta)Tr(X)I/2, 0<eta<1, and let E_t be the qubit erasure channel with transmission probability t:

E_t(X)=tX directsum (1−t)Tr(X).

Set

t_*=3 eta^2/(1+2 eta),
J(Y)=D_{eta/t_*}(Y) directsum Tr(Y)/2.                         (8)

The observable map is generally nonpositive because eta/t_*>1, but it is Hermiticity-preserving and satisfies E_t†J=D_eta† and J(I)=I.

For general t>0, direct expansion gives

Delta_tau(Y)
=(eta−eta^2/t)tau Y
−eta(1−eta/t)[Tr(Y)tau+Tr(tau Y)I]/2
+(1−eta)Tr(tau)Y/2
−(1−2eta+eta^2/t)Tr(tau)Tr(Y)I/4.

Its 8×8 Choi matrix has eigenvalues

0 (multiplicity 2),
(1−eta)/2 (multiplicity 4),
(1+2eta−3eta^2/t)/2 (multiplicity 2).

In particular it is PSD at t=t_*. Theorem 1 proves complete relative-entropy domination E_{t_*} ≽ D_eta at every block length. The familiar erasure capacity therefore yields the valid, but weak, bound

Q(D_eta)<=max{0,2t_*−1}.                                      (9)

At q=1/5, eta=11/15 and t_*=121/185. `certify_erasure_signed_comparison.py` uses only exact Fraction arithmetic to check reconstruction, real symmetry, and

C_Delta^2=(2/15)C_Delta, Tr C_Delta=8/15.

Thus the Choi matrix has rank four and only nonnegative eigenvalues. The output `erasure_signed_certificate.json` independently certifies Q(D_.2)<=57/185≈0.308108. It is explicitly **not** used to replace the stronger 0.10698 result. The purpose is to close and test the all-reference proof machinery with a genuinely nonpositive lift.

Symmetry also explains the limitation of this erasure test. Averaging any feasible lift over SU(2) preserves reconstruction and CP-defect feasibility by convexity. A covariant unital lift is forced to have the form J(Y)=D_{eta/t}(Y) directsum Tr(Y)/2. The spectrum above then forces t≥t_*. Therefore this CP-defect certificate class cannot obtain a better erasure parent than (8), although this does not prove the optimal complete-relative-entropy comparison threshold outside that certificate class.

## 4. Why single-use pure-reference information order is insufficient

Let H_Z be complete dephasing in the computational basis. It is self-complementary, so I_c(rho,H_Z)=0 for every rho and Q(H_Z)=0. The already proved one-copy fact C_1(D_.2)=0 implies that for every pure state psi_RA,

I(R:H_Z(A))=S(rho_A) >= I(R:D_.2(A)).                         (10)

Nevertheless Q(D_.2)>0 by the previous-round finite-block certificate. Thus an all-pure-reference single-use comparison such as (10) does not tensorize.

The failure with a mixed reference is explicit at one copy: encode a classical reference bit U into |+> and |−> with equal probability. Complete Z dephasing gives I(U:H_Z(A))=0, while D_.2 gives

I(U:D_.2(A))=1−h_2(2/15)>0.

This is why (3) must control arbitrary mixed quantum-reference states, rather than only purifications of single-use inputs or an SDPI coefficient at one reference state.

## 5. Numerical explorations and their present status

- `search_signed_parent.py` searches a covariant lift proving D_.2≼H for exact-degradable F=2 parents. Raising the parent's original q from .2 to .205, .21 or .22 reduces its coherent-information cost but yielded whitening norms strictly above one. Scanning y at seven values for q=.205,.21,.22,.23 found no new feasible improved parent. This is finite numerical evidence, not a global impossibility theorem.
- `signed_degradability.py` drops the old explicit degrading-frame constraint and tests the CP-defect comparison H≽H^c for general F=2 Pauli-flag parents that still recover D_.2 after CZ/discard. At fixed y≈.7627743555, the numerical criterion remains feasible up to about x=.5218, slightly past the old exact rank-two degrading construction x≈.5209802666. The cost falls from .119964086 to about .119854558. These are **unverified candidate certificates**, weaker than .10698; they do not enter any rigorous capacity interval.
- `check_physical_degrader.py` finds positive optimization residual beyond the old root, suggesting a possible distinction between physical degradation and the signed comparison. Residuals alone do not prove nondegradability. No claim of a new nondegradable family is made without an exact dual or algebraic proof.
- The signed-defect Choi matrices have structural zero modes. Ordinary floating eigenvalues near zero do not certify PSD. A rigorous extension of this candidate requires exact reconstruction/kernel elimination followed by a positive margin certificate on the remaining support.

This is a concrete operator enlargement worth retaining: the finite certificate can compare information without providing a physical simulation. It has not yet furnished a capacity value below the strongest previous witness.

## 6. Boundary of the relaxation: the private-capacity floor

There are two distinct enlargements, and they must not be conflated.

**(a) Signed self-comparison while retaining a physical receiver parent.** Suppose M=R H for a genuine receiver CPTP map R, and H completely dominates H^c. Complete ordering tensorizes and implies I_c(rho,H^{⊗n})>=0 for every input: apply relative-entropy/Holevo comparison to a pure-state ensemble averaging to rho; each pure letter has zero coherent information. For every possibly mixed private ensemble {p_u,rho_u},

I(U:X^n)−I(U:E^n)
=I_c(sum_u p_u rho_u,H^{⊗n})−sum_u p_u I_c(rho_u,H^{⊗n})
<=max_rho I_c(rho,H^{⊗n}).

Thus P(H)<=Q(H), while the opposite inequality is general, so P(H)=Q(H). Physical postprocessing gives P(M)<=P(H)=Q(H). Therefore any bound from this enlarged **physical-parent** class is still bounded below by P(M), including the independently certified previous-team private-information floor at q=.2. Nonpositive J does not by itself remove this barrier.

**(b) Direct complete information comparison without physical postprocessing.** If H completely dominates M through (1)–(3), but no CPTP recovery M=R H is required, Theorem 1 still proves Q(M)<=Q(H). The preceding private-capacity monotonicity argument no longer applies merely from that comparison. This is the version that may, in principle, bypass a physical-parent/private-capacity floor. No such improved low-cost parent has yet been certified in this round.

A practical next implementation would use a full F=4 or larger channel parent and solve the finite signed-lift SDP in place of physical degradability, keeping track of which version is used. A noncovariant parent can be Pauli-twirled with an orthogonal branch flag delivered to both receiver and environment. The branch entropy cancels in coherent information, complete self-comparison is preserved branchwise, and concavity plus covariance makes the twirled parent's capacity equal to the original parent's coherent information at I/2. If physical recovery is retained, that twirl also preserves it, and hence retains the private-capacity floor.

For completeness, single-letterization of the self-comparison parent follows directly from the same machinery, without assuming a physical degrading map. For an arbitrary correlated input rho_{A^n}, apply the tensorized comparison H^{⊗n}≽(H^c)^{⊗n} to the state pair rho and tensor_i rho_{A_i}. It gives

T(X^n)=D(rho_Xn||tensor_i rho_Xi)
>=D(rho_En||tensor_i rho_Ei)=T(E^n).

Hence I_c(rho,H^{⊗n})<=sum_i I_c(rho_i,H). For any input ensemble, the single-use comparison likewise makes chi(U:X)>=chi(U:E), which is exactly concavity of I_c. Thus Q(H)=max_rho I_c(rho,H), and a covariant twirl locates that maximum at I/2 as described above. All required references remain explicit.
