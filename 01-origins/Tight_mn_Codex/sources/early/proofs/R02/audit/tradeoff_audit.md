# Independent audit: baseline, tradeoff quantifiers, and structural obstructions

Date: 2026-10-16. Every capacity statement below concerns unassisted quantum capacity, equivalently Alice-to-Bob one-way distillation of the depolarizing Choi state. The noise convention is total Pauli error q=1/5. All logarithms are base two.

## 1. Frozen baseline certificates independently reproduced

Commands run from the repository root:

```bash
python research_round/verify_geometry_general_interval.py research_round/geometry_F4_final_witness_2000.json
python research_round/certify_analytic_flag_family.py
```

Both passed. Fresh logs are `research_round2/audit/baseline_F4_independent.log` and `analytic_F2_independent.log`. The first gives

\[
Q(D_{1/5})<0.106979398493876978083<0.10698.
\]

The exact F=2 family has an IVT-defined root and certified cost

\[
0.11996408445563931154<u<0.11996408719803296988.
\]

The F=4 verifier's polar repairs, state/channel perturbation bounds, eigenvector residual checks, Weyl bounds, and entropy intervals have also been checked at the formula level. The certified error is fixed-state trace distance, not a diamond-norm assertion. The published theorem applies to arbitrary joint Alice instruments on all copies. Bob-side extension monotonicity gives a bound on the Choi state's one-way distillation; depolarizing teleportation simulation then gives the capacity bound. Thus no unsupported promotion from a Choi-state error to an all-input diamond error is needed.

Primary theorem checked directly: Zhu–Mao–Fang–Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2, Theorem 1 and equations (23)–(28), <https://arxiv.org/html/2509.15106v2>. The stated continuity term is epsilon log(d_E^2-1)+h_2(epsilon), with d_E=4 independently of the flag dimension.

## 2. Exact decomposition and its immediate constraints

Let H:A→X=BF be the exact degradable F=2 parent, N=Tr_F H=D_{1/5}, and H^c:A→E its complement. Set

\[
A_n=nu-I_c(\rho,H^{\otimes n}),\quad
Z_n=I(R:F^n|B^n)=I_c(\rho,H^{\otimes n})-I_c(\rho,N^{\otimes n}).
\]

For \(\mathcal T(Y^n)=\sum_i S(Y_i)-S(Y^n)\), direct algebra gives

\[
A_n=\sum_i\bigl[u-I_c(\rho_i,H)\bigr]+\mathcal T(X^n)-\mathcal T(E^n),
\quad A_n+Z_n=nu-I_c(\rho,N^{\otimes n}).
\]

All displayed gap terms are nonnegative: the local deficits by definition of u; the total-correlation difference by the product degrading map and relative-entropy data processing; Z by strong subadditivity. Coherent information of a degradable channel is concave and is zero on every pure input, so it is nonnegative on all mixed inputs. Therefore

\[
0\le A_n/n\le u,\qquad 0\le Z_n/n\le 2\log|F|.
\]

Pure inputs give the exact point (u,0). A product maximally mixed input gives (0,u-[1-H_4(1/5)]), approximately (0,0.1588846813).

`check_tradeoff_structure.py` independently checks the algebra at a generic mixed two-qubit input, with residual below 5×10^-16. These numerical checks supplement the symbolic identity and are not certificates of a new capacity bound.

## 3. Convex closure and the direction of numerical evidence

Define

\[
\mathscr R=\overline{\{(A_n(\rho)/n,Z_n(\rho)/n):n\ge1,\rho\}}.
\]

It is compact. Tensor products add A and Z, so arbitrary repeated blocks realize rational convex combinations; closure gives real convex combinations. Hence the minimal boundary

\[
f_*(a)=\min\{z:(a,z)\in\mathscr R\},\quad a\in[0,u],
\]

exists and is convex and lower semicontinuous. In particular f_*(u)=0. Any proposed sharp tradeoff must respect these facts.

Sampled input points and their convex hull form an **inner** approximation of the attainable region. They therefore upper-bound its minimum a+z and lower-bound capacity. A numerical lower-envelope fit cannot be used as a converse without an independent proof for the unsampled region. One-copy points all satisfy a+z≥u because C_1(N)=0; their product/time-sharing convex hull has the same property. The existing positive multi-copy coherent information disproves promotion of that one-copy line to all blocks.

For a fixed function f, an all-input bound

\[
Z_n/n\ge f(A_n/n)-\varepsilon_n,\qquad\varepsilon_n\to0,
\]

already implies the exact finite-block bound Z_n/n≥f(A_n/n). Fix a block and repeat it k times: both normalized coordinates remain exactly unchanged, while epsilon_{kn} tends to zero. No continuity of f is required. Thus a uniform sublinear remainder cannot evade a finite-block counterexample.

## 4. Reliable codes force zero normalized flag leakage

Let an isometric n-use code encode K dimensions, with maximally mixed code input rho and decoded reference-output half trace distance delta from Phi_K. Conditional entropy continuity gives

\[
I_c(\rho,N^{\otimes n})\ge\log K-e,
\quad e=2\delta\log K+(1+\delta)h_2\left(\frac\delta{1+\delta}\right).
\]

Receiver data processing and the general input-entropy upper bound give

\[
\log K-e\le I_c(\rho,N^{\otimes n})
\le I_c(\rho,H^{\otimes n})\le S(\rho)=\log K.
\]

Therefore 0≤Z_n≤e and nu-log K≤A_n≤nu-log K+e. Reliable codes of rate r have

\[
(A_n/n,Z_n/n)\longrightarrow(u-r,0).
\]

Isometric encoders are sufficient asymptotically in the standard quantum coding theorem. At a rate endpoint, taking achievable rates approaching the endpoint and then the closure is sufficient; no finite-block code at exactly capacity is asserted.

It follows that the zero axis is exactly

\[
\boxed{\mathscr R\cap\{z=0\}=\{(a,0):u-Q(N)\le a\le u\}.}
\]

The reverse inclusion follows from I_c/n≤Q for every input. Every subcapacity rate supplies the forward inclusion, and closure supplies the endpoint. Hence

\[
f_*(a)=0\iff a\ge u-Q(N),\qquad
\min_a[a+f_*(a)]=u-Q(N).
\]

Any positive coherent-information point (a,z) can be outer-coded to rates approaching u-a-z, giving the point (a+z,0) in the closure. Thus the operational minimizer may always be taken on the zero-leakage axis. An interpretation requiring a positive asymptotic leakage to balance parent optimality is incorrect.

Because Q(N)>0 is already rigorously known in this project, no uniform bound

\[
Z_n\ge c I_c(\rho,H^{\otimes n}),\qquad c>0,
\]

can hold. Reliable positive-rate codes make the left side o(n), while the right side is asymptotically cnr.

The special hinge f_R(a)=(u-R-a)_+ satisfies

\[
[\forall n,\rho:\ Z_n/n\ge f_R(A_n/n)]\iff Q(N)\le R.
\]

This identity is a useful audit of a proposed proof, but not an independent bridge to capacity. The all-block property must be derived from an additional verified constraint, not defined through the unknown lower frontier.

The entropy agent's `zero_leakage_axis.md`, Theorems 1/2 and Proposition 3, was independently checked and agrees with this argument. Primary ingredients: Devetak arXiv:quant-ph/0304127; Winter arXiv:1507.07775, Lemma 2.

## 5. A strict no-go for unrestricted contraction of the explicit degrader

In the Pauli-flag output representation, the F=2 degrading map has frame vectors v_0,v_x,v_y,v_z in R^2 with v_x=v_y. The physical receiver extension is related to this representation by CZ; conjugating the constructed input examples by CZ transfers the same no-go to its degrading map. In the Pauli-flag representation the Stinespring isometry is

\[
T(|b\rangle|f\rangle)=\sum_i|i\rangle_E P_i|b\rangle_G\langle v_i,f\rangle.
\]

Choose a real unit f perpendicular to v_0-v_z. Put a=<v_0,f>=<v_z,f>, c=<v_x,f>=<v_y,f>. For the orthogonal BF inputs xi_b=|b,f><b,f|, their degraded states have the following orthogonal-support decompositions in the Pauli-index basis:

\[
D(\xi_0)=|(a,0,0,a)\rangle\langle(a,0,0,a)|
+|(0,c,ic,0)\rangle\langle(0,c,ic,0)|,
\]
\[
D(\xi_1)=|(a,0,0,-a)\rangle\langle(a,0,0,-a)|
+|(0,c,-ic,0)\rangle\langle(0,c,-ic,0)|.
\]

Thus D(xi_0)D(xi_1)=0. An equiprobable classical bit has input and output Holevo information both exactly one bit. Likewise the two-site state (xi_0⊗xi_0+xi_1⊗xi_1)/2 has total correlation one bit before and after D⊗D. Consequently neither a uniform strict MI/relative-entropy contraction nor a uniform strict total-correlation contraction can hold on the **whole BF state cone** for this degrading map.

This does not by itself rule out a restricted comparison on actual H^{⊗n} outputs. The constructed BF inputs need not lie in that reachable cone. Any restricted proof must retain and use the reachable-operator constraints; covariance or the numerical spectrum of the superoperator alone cannot supply the missing contraction.

The independent floating diagnostic obtains an output-support product norm below 2×10^-19 and Holevo information 1 bit to 10^-15, consistent with the exact algebra.

## 6. Private-information barrier independently certified

For equal probabilities on rho_±=(I±rZ)/2,

\[
\chi(B)-\chi(E)=I_c(I/2,N)-I_c(\rho_+,N).
\]

An independent exact-rational certificate at r=69/100 gives the interval

\[
0.00884505555340820181484071159830945801155
<P^{(1)}(N).
\]

The operator agent's improved all-rational witness r=825/1196 was independently reviewed and rerun:

\[
\sqrt{121+48r^2}=3586/299,
\quad P^{(1)}(N)>0.00884506506593768424>0.00884506.
\]

For any k-use exact-degradable channel parent M_k with receiver postprocessing N^{⊗k},

\[
\frac1k Q(M_k)=\frac1k P(M_k)\ge\frac1k P(N^{\otimes k})=P(N)>0.00884506.
\]

Thus enlarging a flag or regularizing exact-degradable parents cannot evade this cost floor. This is **not** a lower bound on Q(N), and does not prove P(N)>Q(N). The stronger witness and verifier are in `research_round2/structure/`; this audit's r=.69 certificate is an independent cross-check. General approximate-state bounds are not covered by this exact-channel theorem.

## 7. Finite-block rate verifier audit

The diff from the previously audited `certify_finite_spin.py` to `research_round2/codes/certify_finite_spin_rate.py` changes input/target parameters, output metadata, and witness-hash-separated caches. The exact dictionary and numerical-error logic are unchanged. The certificate remains restricted to K=90, cutoff D=135, nonnegative integer amplitudes, rank-two purification, and the stated mod-3 support. Changing M and the multipole cutoff is legitimate when all runtime error checks and exact excluded-mass checks pass.

The new M=750 certificate and an independent fresh no-resume run both completed with all 135 sectors checked. All frozen input/verifier/helper hashes match the manifest. Both runs give the identical exact lower endpoint

\[
\frac{36919749912123740968715049}{1298074214633706907132624082305024}
\approx2.8441940758018852\times10^{-8}\ \text{bits}.
\]

The frozen target is I_c>28×10^-9, hence

\[
Q(N)>\frac7{187500000000}\approx3.7333333333\times10^{-11}.
\]

The exact endpoint divided by M would support the slightly stronger lower bound 3.7922587×10^-11, but the main target is deliberately conservative. See `finite_spin_fresh_comparison.json` for the exact endpoint, metadata and hash comparisons. An upper endpoint of postprocessed coherent information must not be called an upper bound on full-channel coherent information.

## 8. Variable-environment upper certificate audit

The R=8 discovery engine was independently checked against explicit index-loop reconstruction of the Bell purification, Bob marginal and Alice/environment marginal. Cost-gradient finite differences agree within 1.1×10^-9, and a random Hermitian dual of the constraint Jacobian agrees within 1.4×10^-10. These checks validate the discovery implementation but do not themselves certify a capacity value.

The interval verifier `research_round2/upper/verify_variable_rank_interval.py` was independently diff-reviewed against the frozen R=4 verifier. Every environment loop uses R; V has dimensions FR×4, W has dimensions KR×B, the Alice/environment state has dimension 2R, the trace-norm eigenvalue-radius contribution is 2R times the radius, and the continuity penalty is log_2(R^2-1). The canonical Pauli-label input remains dimension four. State and channel polar perturbation bounds are dimension-independent and remain applicable.

The R=8 checkpoint independently passes Q(N)<0.09871, and the frozen stage-one witness independently passes Q(N)<0.09721. The final frozen witness `rank8_final_witness.json`, with F=4,R=8,K=64, was independently verified afresh and passed with exit code zero:

\[
\varepsilon<1.97139\times10^{-7}<2.02\times10^{-7},
\]
\[
U\in[0.09717801203859933780,\;0.09717823683541304536]
<0.0971784,
\]
\[
\boxed{Q(N)<0.09718439114147036205<0.09719.}
\]

The log is `rank8_final_independent.log`. The final K=64 environment changes the search landscape; the Choi-fiber bound below already shows K=32 suffices for all attainable fixed-state costs at these A,X,E dimensions. A moving optimization file is not used as proof.

## 9. Complete operator-comparison bridge audit

The entropy agent's `complete_operator_comparison.md`, Theorem 1, was independently checked in detail. If J is Hermiticity-preserving, H†J=M†, and the input-to-Hilbert-Schmidt-space map

\[
\Delta_J(\tau)=L_{M(\tau)}-J^\dagger L_{H(\tau)}J
\]

has PSD Choi matrix, its complete amplification gives the left-multiplier inequality for every quantum reference. Hermiticity preservation, via the antiunitary Y↦Y†, supplies the corresponding right-multiplier inequality. The inverse variational formula has the required direction. Integrating the inverse arithmetic means gives the BKM metric, and the second-order integral along a state line gives relative-entropy comparison. A hybrid replacement using all other outputs as references makes the comparison stable under arbitrary tensor powers. Mutual-information comparison on a purified input, minus the same reference entropy, then gives all-block coherent-information comparison.

The exact erasure test was also rerun independently: `certify_erasure_signed_comparison.py` passes C_Delta^2=(2/15)C_Delta and tr C_Delta=8/15. Its Choi row-vectorization convention and the scalar erasure-branch adjoint factor 1/2 were checked. It yields only the weak bound 57/185 and is a proof-machinery test, not a numerical capacity improvement.

The example strictly exceeds physical receiver order: t_*=3 eta^2/(1+2 eta)<eta for 0<eta<1. Orthogonal qubit inputs have erasure-output trace distance t_* and depolarizing-output trace distance eta. Contractivity therefore excludes **every** CPTP receiver simulation D_eta=R E_{t_*}, not just the particular nonpositive lift used in the certificate.

Two additional algebraic facts were independently derived in this audit. First, the finite certificate itself tensorizes. Write A(tau)=L_{M(tau)} and B(tau)=J†L_{H(tau)}J. Both are CP maps into a Hilbert-Schmidt operator algebra; Delta=A-B is CP by hypothesis. Then

\[
A^{\otimes n}-B^{\otimes n}
=\sum_{i=1}^n B^{\otimes(i-1)}\otimes\Delta\otimes A^{\otimes(n-i)}
\]

is CP. Under the standard Hilbert-Schmidt tensor identification this is exactly the defect of J^{⊗n}, whose reconstruction identity also tensorizes. A quantum identity reference similarly corresponds to the CP map L_id tensor Delta. Thus the all-block proof can be checked directly at the finite CP-defect level as well as through relative-entropy hybrid replacement.

Second, when H(I)>0, Hermiticity preservation, reconstruction and CP defect already force J(I)=I. At input tau=I, positivity gives Tr H(I)J(I)^2≤Tr I. Reconstruction gives Tr H(I)J(I)=Tr I, and trace preservation gives Tr H(I)=Tr I. Consequently Tr H(I)(J(I)-I)^2≤0, which forces J(I)=I by faithfulness. For any positive tau one then has <I,Delta(tau)I>=0, so positivity forces Delta(tau)|I>=0. By linearity the defect Choi matrix has the known kernel A⊗span{|I_B>}. This structural kernel should be removed algebraically before any numerical positive-margin test; it explains one source of boundary eigenvalues that floating-point eigensolvers cannot certify.

Complete self-comparison H≽H^c supplies nonnegative coherent information, concavity, and single-letterization without a physical degrading map. If the original channel is still a physical receiver postprocessing of such H, the private-capacity floor remains: H has P(H)=Q(H). A direct information comparison H≽N without physical postprocessing has a different scope; no private-capacity monotonicity, nor an actual escape from the floor, has been proved merely from it.

The Pauli input twirl with orthogonal receiver/environment branch flags was checked: coherent information is the branch average of I_c(P_g rho P_g†,H), complete self-order is preserved, and concavity plus input covariance makes the twirled capacity equal I_c(I/2,H). For depolarizing N, input covariance also preserves direct complete domination of N. When physical recovery is retained, reading the branch and undoing its Pauli preserves that recovery and the private floor.

## 10. Additional finite-cone and private-information checks

The exact finite-block theorem `finite_markov_strictness.md` and its weak explicit quantitative estimate have been independently checked by both root and entropy agents. Its final section extends exact strictness from physical degradable parents to parents with nonnegative coherent information on every input, using the negative coherent-information epsilon log(1/epsilon) term at a mixed perturbation of a pure input.

The operator agent's global one-copy private-information formula was checked: strict convexity of I_c(r)=G(r^2), negative G'(0), and endpoint values imply a unique radial minimum r_*. The convex roof on the Bloch ball equals that minimum inside the r_*-ball and equals I_c(r) outside. Therefore P^(1)(N)=I_c(0)-I_c(r_*), attained by equal antipodal mixed signals. This is P^(1)>C_1, not regularized P>Q.

Finally, for fixed sigma_AX with dimensions A=2,X=8 and degrading output E=8, fixing the entire state Y=(id_A⊗D)(sigma) and trace preservation imposes at most 64+256=320 real Hermitian affine constraints on the degrader Choi matrix. A fiber extreme point of Choi rank r must have r^2≤320, hence r≤17. The TP fiber is compact, so such an extreme point exists and retains both the error and output entropy. Thus the current K=32 degrading-isometry environment already contains an optimizer for every attainable fixed-state objective at these dimensions. This is a dimension-completeness observation, not global optimization of the parent or a capacity formula.

The exact thinning certificate was also independently rerun and checked against its rare-signal entropy derivation. For the frozen F=2 root interval, the necessary thinning ceiling is below 0.000855196228; the certified coarse method-cost floor exceeds 0.11982. These are limitations of the stated thinning construction, not a capacity lower bound and not a general no-go for changing the parent embedding jointly with its recovery.

## Final audited capacity statement

\[
\boxed{\frac7{187500000000}<Q(D_{1/5})=D_\rightarrow(\rho_{1/5})<0.09719.}
\]

Both numerical endpoints have fresh independent full verifications, and the old baseline has also been independently rerun. The final statement does not claim tightness, optimality of the chosen parent class, best-known global literature priority, or an improvement in the positive-capacity noise threshold.
