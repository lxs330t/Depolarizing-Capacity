# Round35 A: actual collective constructions

Status: full construction report, 2026-10-26; entropy closure remains open. This file is the only file edited by this role. No new rate certificate has been established. Exact positive general-\(n\) witnesses appear in A35.3 and A35.7–A35.8; A35.11 improves the midpoint and proves the canonical choice dominated within that mechanism. Effective actual-model family obstructions appear in A35.5–A35.6 and A35.11. A35.12 gives a quantitative full-multiplicity shape observable.

## Scope and inherited interface

I read `COMMON.md`, the Round34 report, and `prerequisites/Historical_Tools_Audit.md`. The actual objects are the complete singlet input (A_n), full (K_n), full purifying bath, all multiplicities, and one common residual output (G). Feasibility requires two states 

\[
\chi_{RBG}\succeq0,\quad\chi_{RB}=J(K_n),\qquad
\Theta_{RGG'}\succeq0,\quad F\Theta F=\Theta,\quad
\chi_{RG}=\Theta_{RG}.
\]

There is no imposed common (RBGG') state. The goal is an actual family with (S(R|G)-I_c(K_n,\omega_n)=o(n)), with effective error, or a genuine analytic obstruction to a specified family. Reproving the feasible geometry or the old spin distribution does not meet the goal.

## Primary-literature reading

* Heinosaari–Miyadera, *Incompatibility of quantum channels*, https://arxiv.org/pdf/1608.01794, primary PDF fetched (`turn1602view0`), Proposition 4 and Section 4.3 checked below; no qubit spectral criterion is imported.
* Kianvash–Fanizza–Giovannetti, *Bounding the quantum capacity with flagged extensions*, https://arxiv.org/pdf/2008.02461 (`turn1600view2`, `turn1602view2`–`turn1602view4`): Proposition 3.1 is sufficient, and Proposition 5.1 supplies a Pauli flagged family. Their larger-block comment is not a convergence theorem. This round will not repeat the zero-mask family already screened in Round34.
* Smith–Smolin, *Additive extensions of a quantum channel*, https://arxiv.org/pdf/0712.2471 (`turn1600view3`): Theorem 3 and Sections II–III explicitly cover quantum and private upper bounds from degradable extensions; they do not prove asymptotic tightness of the family.
* Girard–Plávala–Sikora, *Jordan products of quantum channels and their compatibility*, https://arxiv.org/pdf/2009.03279 (`turn1648view0`, `turn1649view0`–`turn1649view2`), Theorems 12,21,30 and their proofs. The ordinary Jordan CP test is sufficient; the generalized equivalence in Theorem 30 assumes two-sided linear inverse maps, not merely injectivity into a larger output algebra. Its state-marginal equivalence supplies no entropy guarantee.

## A35.1. First genuinely collective candidate: full-prior canonical/Petz residual

Let the inherited weighted-Gram representation be

\[
\mathcal E_n(H)=L(I_B\otimes H)L^\dagger,
\qquad C=L^\dagger L>0,\qquad\operatorname{Tr}_B C=I_A.
\]

Write (L=U\sqrt C), with (U:B\otimes A\to\operatorname{supp}(\mathcal E_n\pi)) an isometry. Define on that support

\[
\Lambda_P(X)=\operatorname{Tr}_B(U^\dagger XU).
\]

It extends to a CPTP map on the full bath by first pinching support/off-support and replacing the off-support part with a fixed state. Its actual residual channel is

\[
\boxed{
\mathcal T_n(H)=\operatorname{Tr}_B
   [\sqrt C(I_B\otimes H)\sqrt C],\qquad G\simeq A_n.
}
\]

This is the Petz recovery of the full actual complement relative to (\pi_n). It uses the full weighted (C), including all compressed Pauli relations. It is not the tensor product of the single-site Petz maps, since the square root is taken after restriction to the complete singlet Choi matrix.

The actual (chi) can be specified without any approximate lifting: canonically purify (J_{RB}) as (|\sqrt J\rangle_{RB\,R'B'}), put (G=R'), and trace (B'). Then (chi_{RB}=J) exactly. Basis transposes between this formula and (C) are fixed local conjugations and do not affect entropy or extendibility.

**Unproved gate:** (mathcal T_n) might or might not be antidegradable. An actual (Theta) is still required. For unrestricted one-qubit depolarizing noise this map is the depolarizing channel with Bloch factor

\[
t(p)=\frac{2p}{3}+2\sqrt{\frac{p(1-p)}3}\le\frac23
\quad(0\le p\le1/4),
\]

so it is antidegradable there and reproduces the old asymmetric-cloner residual. That single-site fact does not prove the complete-singlet statement. This distinction is the next test.

Sent this candidate to root, repair35, retention35, and audit35 for independent positivity, entropy, and scope checks. No leading-rate improvement is claimed.

## A35.2. Exact entropy identity for the canonical candidate; unresolved gate

Let 
\[
|\Psi\rangle_{RBR'B'}=|\sqrt{J_{RB}}\rangle,
\quad \tau_{RR'}=\operatorname{Tr}_{BB'}\Psi,
\quad S_{\rm ref}(R:B)_J:=S(RR')_\Psi.
\]
The reflected reference marginal is (\tau_{R'}=J_R^T=\pi_n). Consequently
\[
S(R|R')_\tau=S_{\rm ref}(R:B)_J-\log d_n.
\tag{A35.1}
\]
Because 
\(I_c(K_n,\pi_n)=I(R:B)_J-\log d_n\), its exact excess over this particular lower witness is
\[
S(R|R')_\tau-I_c(K_n,\pi_n)
=S_{\rm ref}(R:B)_J-I(R:B)_J
=I(R:B'|R')_\Psi\ge0.
\tag{A35.2}
\]
The last identity follows directly from purity and (S(R)=S(R')): expand its left-hand conditional mutual information and replace (S(RR'B')) with (S(B)) and (S(R'B')) with (S(RB)). Roles C and E independently reconstructed this identity. With (\alpha_n=c_n-I_c(K_n,\pi_n)), the hypothetical feasible candidate's gap over (c_n) would be (S_{\rm ref}-I(R:B)-\alpha_n), not just the Markov gap.

This does not establish feasibility. For a replacer (K), (J=\pi_R\otimes\sigma_B), its canonical purification has (RR') maximally entangled, and the canonical residual is identity, which is not antidegradable for (d>1). Thus no general theorem can make this canonical residual selfcompatible for every (K). The actual range (0<p<1/4) may have additional structure; no general-(n) proof or actual counterexample was found here. In particular,
\[
\sqrt{(I_B\otimes V^\dagger)C_{\rm phys}(I_B\otimes V)}
\ne (I_B\otimes V^\dagger)\sqrt{C_{\rm phys}}(I_B\otimes V)
\]
in general. The physical product broadcast witness therefore cannot simply be projected into a witness for this canonical candidate. Reflected entropy is also not generically monotone under local operations; a product leading-rate assertion needs an actual proof.

The broader family "Petz recovery followed by a map that is itself antidegradable" was already examined in planning and is not a new construction. A35.1 asks the different, actual question whether the unmodified (\mathcal T_n) is antidegradable, or whether its particular defect admits a cheap repair.

## A35.3. Pivot: a full collective family with an exact actual feasible pair

The following family is smaller than the complete extension family and also smaller than all nonorthogonal Pauli-flag families. Its merit is that the positive factors, full actual Pauli relations, entropy, and a genuine general-(n) obstruction can all be proved. It permits arbitrary collective commuting Pauli subgroups, including subgroups generated by operators of weight (\Theta(n)); it is not restricted to independent single-site axes.

Write (b=2^n), (d=d_n), and index Hermitian Pauli representatives (U_P) by the symplectic vector space (\mathsf P_n=\mathbb F_2^{2n}). Phases in products are retained wherever needed, although channels depend only on projective labels. The actual weights are
\[
w_P=(1-p)^{n-|P|}(p/3)^{|P|}>0.
\]
Choose a finite random variable (X), probabilities (q_x>0), and probability distributions (v_x) on (\mathsf P_n) satisfying
\[
\sum_xq_xv_x(P)=w_P \quad\text{for every }P.
\tag{A35.3}
\]
For every (x), require that (\operatorname{supp}v_x\subseteq a_x+S_x), where (S_x) is a symplectically isotropic subspace. Enlarge (S_x), if necessary, to a maximal isotropic subspace of size (b). Thus relative error unitaries within one branch commute up to a choice of phases. They have a common orthonormal eigenbasis (\{|z_x\rangle\}_{z=1}^b).

Define the physical branch channel and its flagged extension by
\[
\mathcal D_x(\rho)=\sum_Pv_x(P)U_P\rho U_P^\dagger,
\qquad
\mathcal M(\rho)=\bigoplus_xq_x\mathcal D_x(\rho).
\tag{A35.4}
\]
It has the original physical depolarizing product as its Bob marginal. Factoring (U_{a_x}) from the branch Kraus operators gives the Stinespring form
\[
W_x|z_x\rangle=U_{a_x}|z_x\rangle\otimes|\phi_{xz}\rangle,
\quad \langle\phi_{xz}|\phi_{xz}\rangle=1,
\tag{A35.5}
\]
where the Pauli-label coordinates of (\phi_{xz}) are (\sqrt{v_x(P)}\) times the exact eigenphases of (U_{a_x}^\dagger U_P). Therefore its complement is
\[
\mathcal E_x(\rho)=\sum_z\langle z_x|\rho|z_x\rangle
|\phi_{xz}\rangle\langle\phi_{xz}|.
\tag{A35.6}
\]
This is measure-and-prepare. A degrading map measures the branch Bob output in the (U_{a_x}|z_x\rangle) basis and prepares (\phi_{xz}), so (\mathcal D_x), and hence (\mathcal M), are degradable.

All branch residuals live in one common finite space
\[
G=\bigoplus_xG_x,
\qquad G_x=\operatorname{span}\{|x,P\rangle:P\in\operatorname{supp}v_x\}.
\]
No polynomial dimension claim is made. In fact, the construction naturally has exponentially large branch environments.

### Explicit actual-bath realization

For the actual Pauli bath basis (|P\rangle_E), set
\[
J_E|P\rangle_E
=\sum_x\sqrt{\frac{q_xv_x(P)}{w_P}}
 |x\rangle_F\otimes|x,P\rangle_G.
\tag{A35.7}
\]
Distinct (P) have orthogonal images, and (A35.3) gives unit norm, so (J_E) is an isometry. It is an exact operation on the actual bath. It does not independently select compressed Pauli matrix entries.

Put 
\[
|\psi_P\rangle_{RB}=(I_R\otimes U_PV_n)|\Phi_d\rangle,
\quad
|\Omega_x\rangle_{RBG}=\sum_P\sqrt{v_x(P)}
 |\psi_P\rangle_{RB}|x,P\rangle_G,
\]
and define
\[
\boxed{\chi_{RBG}=\sum_xq_x|\Omega_x\rangle\langle\Omega_x|.}
\tag{A35.8}
\]
It is PSD and normalized, and
\[
\chi_{RB}=\sum_{x,P}q_xv_x(P)|\psi_P\rangle\langle\psi_P|
=J(K_n).
\tag{A35.9}
\]
Its (RG) blocks are the actual full weighted compressed operators
\[
{}_G\langle x,P|\chi_{RG}|x,Q\rangle_G
=\frac{q_x\sqrt{v_x(P)v_x(Q)}}d
\bigl(V_n^\dagger U_Q^\dagger U_PV_n\bigr)^T.
\tag{A35.10}
\]
All nonzero compressed-Pauli linear relations are retained by this formula. No zero-mask scalar relaxation occurs.

### Explicit global broadcast witness

Let
\[
A_{xz}:=\frac1d\bigl(V_n^\dagger|z_x\rangle\langle z_x|V_n\bigr)^T\succeq0,
\quad \sum_zA_{xz}=\pi_R.
\]
Equation (A35.6), including its full reference, gives
\[
\tau_{RG}:=\chi_{RG}
=\sum_{x,z}q_x A_{xz}\otimes
 |x,\phi_{xz}\rangle\langle x,\phi_{xz}|_G.
\tag{A35.11}
\]
For (G'\simeq G), set
\[
\boxed{
\Theta_{RGG'}=
\sum_{x,z}q_x A_{xz}\otimes
 |x,\phi_{xz}\rangle\langle x,\phi_{xz}|_G\otimes
 |x,\phi_{xz}\rangle\langle x,\phi_{xz}|_{G'}.
}
\tag{A35.12}
\]
This is a single normalized PSD state, symmetric under (G\leftrightarrow G'), with (\Theta_R=\pi_R) and (\Theta_{RG}=\chi_{RG}). Thus (A35.8),(A35.12) are a genuine exact feasible pair for the complete actual (K_n), retaining every singlet multiplicity. There is no high-spin truncation or approximate repair. The construction happens to allow a stronger joint witness because the residual is entanglement breaking; that stronger property is not imposed on the complete optimization problem.

## A35.4. Exact entropy for the physical family and the actual-singlet comparison

Let \(P\) and \(X\) have joint distribution (\Pr(P,x)=q_xv_x(P)). At the unrestricted physical input (\pi_b=I/b), Pauli orthogonality gives
\[
\mathcal D_x(\pi_b)=\pi_b,
\qquad \mathcal E_x(\pi_b)=\operatorname{diag}(v_x),
\]
so
\[
I_c(\mathcal M,\pi_b)
=n-\sum_xq_xH(v_x)
=n-H(P|X).
\tag{A35.13}
\]
The physical Pauli covariance holds branch by branch; the complement transforms by a diagonal unitary of commutation phases. Averaging over the physical Pauli group and using concavity of degradable coherent information shows that (\pi_b) maximizes it. Hence
\[
Q(\mathcal M)=n-H(P|X).
\tag{A35.14}
\]

Now take the **complete** singlet prior (\rho_A=V_n\pi_nV_n^\dagger). Define 
\(\delta_n=n-\log d_n\). The branch probabilities and every complement diagonal remain (q_xv_x(P)), independently of input. Consequently, with (\mathcal L=\mathcal M^c), the entropy expansion is exactly
\[
I_c(\mathcal M,\pi_b)-I_c(\mathcal M,\rho_A)
=D(\mathcal M\rho_A\Vert\mathcal M\pi_b)
-D(\mathcal L\rho_A\Vert\mathcal L\pi_b).
\tag{A35.15}
\]
The right side is nonnegative by the degrading map. It is at most
\(D(\mathcal M\rho_A\Vert\mathcal M\pi_b)\), which by input DPI is at most
\(D(\rho_A\Vert\pi_b)=\delta_n\). Therefore
\[
\boxed{
n-H(P|X)-\delta_n
\le I_c(\mathcal M\operatorname{Ad}_{V_n},\pi_n)
\le n-H(P|X).
}
\tag{A35.16}
\]
The candidate pair has
\(S(R|G)_\tau=I_c(\mathcal M\operatorname{Ad}_{V_n},\pi_n)\). By the inherited copied-orbit symmetrization, this value is itself the capacity of a legitimate degradable extension of the actual (K_n). Without symmetrizing, (Q(\mathcal M\operatorname{Ad}_{V_n})\) is at least its displayed coherent information, so the lower bound also applies to every unsymmetrized capacity certificate in this family.

For an elementary effective estimate, put (n=2m). Since the central binomial coefficient is the largest of (2m+1) coefficients whose sum is (4^m),
\[
d_n=\frac{\binom{2m}m}{m+1}
\ge\frac{2^n}{(n+1)(n/2+1)},
\qquad
0\le\delta_n\le\log_2[(n+1)(n/2+1)].
\tag{A35.17}
\]
Thus the exact full-singlet restriction contributes only a proved (O(\log n)) change for this entire collective physical family, rather than merely for fixed single-site product extensions.

## A35.5. A general-(n) commuting-coset mass obstruction

Here is the nontrivial entropy obstruction to (A35.3)–(A35.4). It is a family theorem, not a theorem about all degradable extensions.

**Lemma (depolarizing mass of any maximal commuting coset).** For every maximal isotropic Pauli subgroup (S\subseteq\mathsf P_n) and every coset (a+S),
\[
\boxed{w(a+S)\le(1-2p/3)^n.}
\tag{A35.18}
\]

**Proof.** Choose a stabilizer pure state (s=|s\rangle\langle s|) with stabilizer labels (S), including compatible stabilizer phases. A Pauli (U_Q) has (|\langle s|U_Q|s\rangle|^2=1) for (Q\in S), and zero otherwise: outside a maximal isotropic subgroup it anticommutes with a stabilizer generator. Hence
\[
\begin{aligned}
w(a+S)
&=\sum_Pw_P|\langle s|U_a^\dagger U_P|s\rangle|^2\\
&=\langle U_as|\mathcal N_p^{\otimes n}(s)|U_as\rangle\\
&\le\|\mathcal N_p^{\otimes n}(s)\|_\infty.
\end{aligned}
\]
King's Theorem 3, https://arxiv.org/pdf/quant-ph/0204172, proves maximal output Schatten-(r) norm multiplicativity of a depolarizing factor with an arbitrary channel for every finite (r\ge1). Iterating and taking (r\to\infty) in finite dimension yields
\[
\max_\rho\|\mathcal N_p^{\otimes n}(\rho)\|_\infty
=\left[\max_\rho\|\mathcal N_p(\rho)\|_\infty\right]^n
=(1-2p/3)^n.
\]
The last equality uses the single-qubit pure-output eigenvalues \(1-2p/3\) and \(2p/3\), valid in the present \(0<p<1/4\) range. This proves (A35.18). Equality occurs for the product (Z)-stabilizer subgroup and the zero coset. ∎

For every branch (x), its support \(C_x\subseteq a_x+S_x\) therefore has (w(C_x)\le(1-2p/3)^n\). A distribution supported on \(C_x\) obeys
\[
D(v_x\Vert w)
=D(v_x\Vert w(\cdot|C_x))-\log_2w(C_x)
\ge-n\log_2(1-2p/3).
\tag{A35.19}
\]
The identity remains valid with zero (v_x) entries by the usual support convention. Averaging it and using the exact marginal (A35.3),
\[
\boxed{
I(P:X)=\sum_xq_xD(v_x\Vert w)
\ge-n\log_2(1-2p/3).
}
\tag{A35.20}
\]
Since (H(P)=n h_4(p)\), where (h_4(p)=h_2(p)+p\log_2 3\), (A35.13),(A35.16) give the effective actual bound
\[
\boxed{
S(R|G)_\tau
\ge n f_{\rm com}(p)-\delta_n,
\qquad
f_{\rm com}(p):=1-h_4(p)-\log_2(1-2p/3).
}
\tag{A35.21}
\]
This does not depend on the number of branches, generators, subgroup geometry, or whether the commuting subgroup is a product subgroup.

## A35.6. Explicit extensive actual gap near the antidegradable endpoint

The endpoint value is exactly
\[
\begin{aligned}
h_4(1/4)&=2-\tfrac12\log_2 3,\\
f_{\rm com}(1/4)
&=\tfrac32\log_2 3-\log_2 5
=\log_2\frac{3\sqrt3}{5}=:\zeta>0,
\end{aligned}
\tag{A35.22}
\]
where positivity is the integer inequality \(27>25\). Numerically \(zeta\approx0.055515\) bits, included only as a scale check, not as the proof criterion.

Furthermore,
\[
f_{\rm com}'(p)
=\frac{-\ln[3(1-p)/p]+2/(3-2p)}{\ln2}<0
\quad(0<p\le1/4),
\tag{A35.23}
\]
because (3(1-p)/p\ge9\) and (2/(3-2p)\le4/5<\ln9\). Thus (f_{\rm com}(p)\ge\zeta\) throughout the interval.

The qubit \(1\to2\) symmetric cloner 
\[
\mathcal C(\rho)=\frac23P_{\rm sym}(\rho\otimes I)P_{\rm sym}
\]
has both marginals \(\mathcal N_{1/4}\), so that channel is antidegradable. The convex decomposition
\[
\mathcal N_p=(1-4p)\operatorname{id}+4p\mathcal N_{1/4}
\]
and the known zero-capacity degradable extension of an antidegradable channel give the full quantum-capacity upper bound (Q(\mathcal N_p)\le1-4p\). This is the standard no-cloning extension bound, not a new converse. Restriction and capacity scaling imply
\[
c_n\le Q(K_n)\le nQ(\mathcal N_p)\le n(1-4p).
\tag{A35.24}
\]
Combining with the new family calculation,
\[
\boxed{
S(R|G)_\tau-c_n
\ge n\{f_{\rm com}(p)-(1-4p)\}-\delta_n.
}
\tag{A35.25}
\]
In particular, for every fixed
\[
\frac14-\frac\zeta8\le p<\frac14,
\]
every exact collective commuting-coset branch construction above obeys
\[
\boxed{
S(R|G)_\tau-c_n\ge\frac\zeta2 n-\log_2[(n+1)(n/2+1)].
}
\tag{A35.26}
\]
For every legal lower input \(\omega_n\), the same lower bound holds with \(c_n\) replaced by (I_c(K_n,\omega_n)\). This is an effective general-(n) obstruction involving the complete actual (K_n), so this family cannot achieve the requested (o(n)) slack on that fixed interior parameter interval.

**Scope and historical positioning.** This family has an entanglement-breaking residual and is therefore contained in previously identified broad families with a high-noise obstruction; (A35.26) is not presented as bypassing or strengthening the complete historical Q2-family no-go. The concrete addition is the exact actual feasible pair and the uniform weighted-Pauli coset-mass/entropy mechanism across arbitrary collective commuting branches. It does not constrain nonorthogonal coherent Pauli flags, non-EB antidegradable residuals, common-(G) cross-sector cancellation, the canonical-Petz candidate, or all \(U_{\rm deg}\).

## A35.7. Exact midpoint bridge: arbitrary actual collective residual plus a common channel

This supplies an exact feasible canonical-based construction even though the canonical residual itself is not proved antidegradable. It uses the composite actual channel rather than requiring the bath map to be antidegradable on arbitrary bath inputs. The construction was sent to B and C; it is the unstructured-midpoint version of B's more restrictive affine-factorization idea.

**General statement.** Fix any actual pure Choi state (\Omega_{RBE}) of a channel (K:A\to B). Let (G) be finite and suppose
\[
\mathcal T=\Lambda_T K^c:A\to G,
\qquad
\mathcal L_0=\mathcal D K=\Lambda_0K^c:A\to G
\tag{A35.27}
\]
for CPTP maps (\Lambda_T,\Lambda_0:E\to G), (\mathcal D:B\to G). Thus (\mathcal T) is any actually reachable residual, while (\mathcal L_0) is a common postprocessing of Bob and the actual bath. No antidegradability of any of these processing maps on arbitrary inputs is assumed.

Define
\[
\chi^T_{RBG}=(\operatorname{id}_{RB}\otimes\Lambda_T)\Omega,
\qquad
\chi^0_{RBG}=(\operatorname{id}_{RB}\otimes\Lambda_0)\Omega,
\]
\[
\Xi_{RGG'}
=(\operatorname{id}_R\otimes\mathcal D_{B\to G'}\otimes\operatorname{id}_G)(\chi^T),
\]
where factors are reordered as (R,G,G'). Then
\[
\Xi_{RG}=J(\mathcal T),\qquad
\Xi_{RG'}=J(\mathcal L_0).
\]
Set
\[
\boxed{
\chi^{\rm mid}:=\tfrac12(\chi^T+\chi^0),
\qquad
\Theta^{\rm mid}:=\tfrac12(\Xi+F_{GG'}\Xi F_{GG'}).
}
\tag{A35.28}
\]
Both are PSD normalized, (\chi^{\rm mid}_{RB}=J(K)), and
\[
\chi^{\rm mid}_{RG}=\Theta^{\rm mid}_{RG}
=\tfrac12[J(\mathcal T)+J(\mathcal L_0)].
\tag{A35.29}
\]
The second witness is globally swap-symmetric, with exactly (\Theta_R=\pi_A). Thus
\[
\boxed{\tfrac12(\mathcal T+\mathcal L_0)\text{ is an actual reachable antidegradable residual.}}
\tag{A35.30}
\]
This proof neither assumes nor constructs a common (RBGG') witness for (A35.28). It constructs the required two separate states directly. Its actual bath map is the CPTP map (\tfrac12(\Lambda_T+\Lambda_0)).

For the Choi reference prior, attach a fair classical preparation label (Z) to the two residual states. The exact identity
\[
S(R|G)_{\rm mid}
=\tfrac12S(R|G)_T+\tfrac12S(R|G)_0+I(R:Z|G)
\tag{A35.31}
\]
and classical (Z) imply the effective entropy bound
\[
\boxed{
S(R|G)_{\rm mid}
\le\tfrac12S(R|G)_T+\tfrac12S(R|G)_0+1.
}
\tag{A35.32}
\]
The upper cost is one bit regardless of \(dim G\), input dimension, or number of multiplicity sectors. Weak monotonicity applied to (\Xi) also gives (S(R|G)_T+S(R|G)_0\ge0\), so the average conditional entropy does not conceal a negative-capacity conclusion.

The midpoint itself is automatic; it is not an assertion that every weight (t>1/2) is feasible. If B's stronger exact factorization
\[
\mathcal D K=\alpha\mathcal T+(1-\alpha)\mathcal R_\gamma,
\quad0\le\alpha\le1,
\tag{A35.33}
\]
is available, then the same symmetrization has common marginal
\(\tfrac{1+\alpha}2\mathcal T+\tfrac{1-\alpha}2\mathcal R_\gamma\),
which is actual-reachable by output replacement of (\mathcal T). This is a conditional route past the midpoint; no useful actual general-(n) (alpha) is proved here.

## A35.8. Fully specified actual (K_n) midpoint using the canonical collective residual

Take common (G=(\mathbb C^2)^{\otimes n}). Embed the canonical candidate output (A_n) into its physical singlet subspace using (V_n:A_n\to G). Let (\Lambda_T=\operatorname{Ad}_{V_n}\Lambda_P), so the first branch uses the full collective \(\sqrt{C_n}\), rather than independent single-site processing.

For the common channel (\mathcal L_0), write
\[
\lambda=1-4p/3,
\qquad
t=t(p)=2p/3+2\sqrt{p(1-p)/3},
\qquad a=t/\lambda.
\tag{A35.34}
\]
For (0<p<1/4), (0<t<\lambda), so (0<a<1). To verify (t\le\lambda), square the nonnegative sides of
\(2\sqrt{p(1-p)/3}\le1-2p\); the difference is
\((4p-1)(4p-3)/3\ge0\).

Let (\mathsf D_u(\rho)=u\rho+(1-u)I\operatorname{Tr}\rho/2) denote a qubit depolarizing map with Bloch factor (u). Define
\[
\mathcal D=\mathsf D_a^{\otimes n}:B_n\to G,
\qquad
\mathcal L_0=\mathsf D_t^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{A35.35}
\]
The composition rule gives \(\mathcal D K_n=\mathcal L_0\) exactly.

Here is a CPTP actual-bath map for the same \(\mathcal L_0\), rather than just an assertion of compatibility. Let (\mathcal E_p) be the complete four-dimensional Pauli complement of the one-qubit physical channel and use its weighted-Gram polar form \(L_p=U_p\sqrt{C_p}\). Since (p>0), \(C_p>0\) and \(U_p:\mathbb C^2\otimes\mathbb C^2\to\mathbb C^4\) is unitary. Set
\[
\mathcal R_p(X)=\operatorname{Tr}_{\mathbb C^2_B}(U_p^\dagger XU_p),
\qquad
\Lambda_0=\mathcal R_p^{\otimes n}.
\tag{A35.36}
\]
Writing
\[
C_p=2(1-p)\Phi_2+\tfrac{2p}3(I-\Phi_2),
\quad
\sqrt{C_p}=\alpha I+\beta\Phi_2,
\]
with \(alpha=\sqrt{2p/3}\), (\beta=\sqrt{2(1-p)}-\alpha\), direct partial-trace expansion yields
\[
\begin{aligned}
\mathcal R_p\mathcal E_p(H)
&=\operatorname{Tr}_B\sqrt{C_p}(I_B\otimes H)\sqrt{C_p}\\
&=(2\alpha^2+\alpha\beta)H+\tfrac{\beta^2}{4}I\operatorname{Tr}H\\
&=tH+(1-t)I\operatorname{Tr}H/2
=\mathsf D_t(H).
\end{aligned}
\tag{A35.37}
\]
Thus the physical actual (n)-site bath satisfies \(\Lambda_0\mathcal E_n=\mathcal L_0\) even after restricting the complete input to \(A_n\). All maps in (A35.27) are now explicit, finite, and CPTP. Equations (A35.28)–(A35.29) are therefore an explicit general-(n), nonproduct collective feasible pair with the exact actual (J(K_n)\).

The resulting exact capacity certificate obeys
\[
\boxed{
U_{\rm mid,n}
\le\tfrac12\bigl[S_{\rm ref}(R:B)_{J(K_n)}-\log d_n\bigr]
+\tfrac12S(R|G)_{J(\mathcal L_0)}+1.
}
\tag{A35.38}
\]
The actual entropy (S(R|G)_{J(\mathcal L_0)}\) is retained; it is not replaced by an independent-sector optimization or scalar Pauli mask. C is refining the preparation-label cost using the actual singlet support of the canonical branch. The main unresolved term is the full-multiplicity reflected entropy of the actual (J(K_n)\).

**What would count as improvement.** If one proves for the actual model
\[
S_{\rm ref}(R:B)_{J(K_n)}-\log d_n
\le S(R|G)_{J(\mathcal L_0)}-2\varepsilon_n-2,
\]
then (A35.38) improves the baseline common-channel certificate by at least \(\varepsilon_n\). No such leading-rate inequality has been proved. A product calculation on the unrestricted physical Choi does not establish it. Nevertheless, unlike A35.1 alone, the midpoint construction already supplies the requested exact positive (chi,Theta) for every even \(n\), without an unproved antidegradability or marginal repair gate.

**Why this is not merely an antidegradable bath postprocessing.** Each (mathcal R_p) in (A35.36) is unitary conjugation followed by tracing one qubit. On arbitrary bath inputs it can transmit a qubit perfectly by fixing the traced factor, so it is not antidegradable. Likewise the full-prior (Lambda_P) is trace of a factor after an isometry on the actual support. The proof of (A35.30) relies on equality after composition with the complete actual complement and on the Bob compatibility channel. It does not silently impose the stronger requirement that (Lambda) itself be antidegradable.

## A35.9. Exact structured description with exponential (G): diagonal permutation algebras

The midpoint family has an exact polynomial-size operator-algebra description despite its exponentially large output Hilbert space. This is a standard Schur–Weyl representation applied to this particular actual construction, not a new Hilbert-dimension bound or a rate theorem.

Embed the code reference (R) into (R_{
m phys}=(\mathbb C^2)^{\otimes n}) by (\overline V_n), and let \(P_{0,R}\) be the full singlet projector there. Use
\[
J_p=(1-p)\Phi_2+(p/3)(I-\Phi_2),
\qquad q_n=d_n/2^n.
\]
The embedded actual normalized Choi state is exactly
\[
\boxed{
\widetilde J_n=q_n^{-1}
(P_{0,R}\otimes I_B)J_p^{\otimes n}(P_{0,R}\otimes I_B).
}
\tag{A35.39}
\]
Its normalization follows from the physical reference marginal \(I/2^n\). Its restriction to the embedded code reference is unitarily identical to (J(K_n)\), so no code multiplicity is discarded.

On (n) paired (RB) sites of local dimension four, both \(J_p^{\otimes n}\) and \(P_{0,R}\otimes I_B\) commute with simultaneous site permutations. The singlet projector has, for example, the exact expression
\[
P_{0,R}=\prod_{j=1}^{n/2}
\left[I-\frac{\mathbf J_R^2}{j(j+1)}\right],
\qquad \mathbf J_R=\tfrac12\sum_i\boldsymbol\sigma_i.
\tag{A35.40}
\]
Therefore \(\widetilde J_n\), its positive square root, and all actual midpoint residual \(RG\) states belong to
\[
\mathcal A_{4,n}:=\operatorname{End}_{S_n}((\mathbb C^4)^{\otimes n}).
\]

Here is a self-contained count of algebra size. In the matrix-unit tensor basis of (operatorname{End}((\mathbb C^D)^{\otimes n})\), a permutation orbit is specified by the (D^2) counts \(N_{ab}\ge0\), \(sum_{ab}N_{ab}=n\). The corresponding orbit sums have disjoint matrix-unit supports, so they are linearly independent and span the invariant algebra. Hence
\[
\dim\mathcal A_{D,n}=\binom{n+D^2-1}{D^2-1}.
\tag{A35.41}
\]
It is a finite (*)-algebra, so square roots of positive elements stay in the same algebra by finite-dimensional functional calculus. Per-site partial trace and the tensor-power channels used above are equivariant, so they map the appropriate invariant algebras into one another.

The usual Schur–Weyl decomposition makes positivity and all multiplicities explicit:
\[
(\mathbb C^D)^{\otimes n}
=\bigoplus_{\nu\vdash n,\,\ell(\nu)\le D}
\mathsf U_{\nu}^{(D)}\otimes\mathsf S_\nu,
\qquad
X=\bigoplus_\nu X_\nu\otimes I_{f_\nu},
\tag{A35.42}
\]
where \(f_\nu=\dim\mathsf S_\nu\) is given by the hook-length formula. The (U(D)) carrier dimension is
\[
D_\nu^{(D)}
=\prod_{1\le i<j\le D}
\frac{\nu_i-\nu_j+j-i}{j-i}
\le(n+D)^{D(D-1)/2}.
\tag{A35.43}
\]
Thus the \(RG\) matrices are described in \(\binom{n+15}{15}\) algebra coordinates, with carrier blocks of dimension at most ((n+4)^6\). The actual \(\chi_{RBG}\) and \(\Theta_{RGG'}\), after the same physical reference embedding, are invariant under simultaneous permutations on three local qubits and belong to \(\mathcal A_{8,n}\), of algebra dimension \(\binom{n+63}{63}\) and blocks bounded by ((n+8)^{28}\). These are exact descriptions, not proposed efficient numerical scans.

The large Specht multiplicities are essential. In these coordinates,
\[
\operatorname{Tr}X=\sum_\nu f_\nu\operatorname{Tr}X_\nu,
\qquad
X\succeq0\iff X_\nu\succeq0\ (\forall\nu),
\]
\[
S(X)=-\sum_\nu f_\nu\operatorname{Tr}(X_\nu\log_2X_\nu)
\quad\text{for a normalized positive }X.
\tag{A35.44}
\]
One must not replace the right side by the entropy of the carrier blocks alone. Formula (A35.44), applied to both \(RG\) and \(G\), gives an exact full-multiplicity expression for the remaining midpoint entropy. This is the structural route retained for further analysis. The old scalar total-spin law alone does not determine these blocks or the reflected entropy.

## A35.10. Source assumptions, independent audit, and checkpoint status

The primary reading changed the construction in two useful ways. Compatibility is tested on the exact actual image rather than by imposing an antidegradable bath map, and generalized Jordan criteria are not used without their two-sided invertibility assumptions. The midpoint is instead proved directly by positive factors. A sharp PVM channel would force pinching invariance of any compatible channel by Girard–Plávala–Sikora Theorem 21; that route cannot manufacture a nontrivial sharp logical record in the injective actual \(K_n\).

Additional primary sources and exact use:

* King, https://arxiv.org/pdf/quant-ph/0204172 (`turn1639view0`, `turn1640view0`–`turn1640view2`), Theorem 3: a depolarizing factor and an arbitrary finite-dimensional channel, every finite Schatten parameter \(r\ge1\). Only the finite-dimensional \(r\to\infty\) consequence is needed for (A35.18). No classical-capacity theorem is being confused with quantum capacity.
* Hayden–Lemm–Sorce, https://arxiv.org/abs/2302.10208 (`turn1653academia24`): explicit failures of reflected-entropy monotonicity rule out treating singlet projection as a free reflected-entropy DPI. This is a limitation statement, not an actual-model no-go.
* Heinosaari–Miyadera, https://arxiv.org/pdf/1608.01794 (`turn1639view1`, `turn1639view2`), Proposition 4 and Section 4.3: exact finite-dimensional compatibility/complement concatenation and selfcompatibility \(=\) antidegradability. Their all-(k) selfcompatibility/EB distinction is retained.

Role E independently audited (A35.3)–(A35.26), including the actual-bath isometry, reference transpose, common-\(G\) symmetric state, entropy deficit, King's theorem assumptions, coset overlap, and endpoint interval; it reported the proof sound. This is internal mathematical checking, not formal verification or an external peer review. The midpoint and permutation-algebra descriptions were sent for independent checks; pending responses are not presumed affirmative.

The following distinctions are the final status of this role:

| Item | Status | Remaining burden |
|---|---|---|
| Canonical actual \(chi\) and Petz map | Exact derived construction | Its unmodified antidegradability is open for actual full \(K_n\) |
| Canonical objective \(S_{\rm ref}-\log d\) | Exact derived identity | No full-multiplicity leading-rate estimate proved |
| Arbitrary collective commuting-coset branch \(chi,Theta\) | Exact feasible general-\(n\) pair | Cannot meet target in the explicit high-\(p\) interval, by (A35.26) |
| Weighted coset mass obstruction | Derived using King's primary theorem | Scope is the specified EB/Hadamard branch family |
| Canonical/common-channel midpoint \(chi,Theta\) | Exact feasible general-\(n\) pair | Need actual entropy improvement; no repair defect remains |
| Polynomial permutation algebra for exponential \(G\) | Exact standard representation applied to candidate | Spectral asymptotics still required |
| (U_{\rm deg}(K_n)-I_c(K_n,\omega_n)=o(n)\) | **Open** | No effective original-rate closure or new endpoint claimed |

**Subsequent pivot:** B's exact orthogonal-flag improvement below makes canonical reflected-entropy analysis unnecessary for optimizing this midpoint family. A35.12 retains the requested shape reduction as a correct actual entropy tool, but it is not the preferred construction after A35.11.

## A35.11. Orthogonal flags remove the midpoint mixing price; the entire bath dominates every processed first branch

This strengthening was identified by role B and communicated to root and C. It replaces the one-bit bound in (A35.32) by an exact average. The opposite-flag swap mechanism is established machinery: Smith–Smolin–Winter, https://arxiv.org/pdf/quant-ph/0607039v3, Lemma 1 proof (turn1671view0), uses a coherent swap with opposite orthogonal flag qubits to make symmetric assistance; Smith–Smolin, https://arxiv.org/pdf/0712.2471, Section III.B (turn1600view3), has the analogous construction for antidegradable channels. The actual common-channel plug-in below is proved directly; no claim of a new symmetrization principle is made.

Allow \(\mathcal T:A\to G_T\) and \(\mathcal L_0:A\to G_0\) to have different outputs. Assume exactly as in (A35.27) that
\[
\mathcal T=\Lambda_TK^c,\qquad
\mathcal L_0=\mathcal D K=\Lambda_0K^c.
\]
Let \(G=G_T\oplus G_0\), with orthogonal isometric embeddings \(i_0:G_T\to G\) and \(i_1:G_0\to G\). Write \(\widehat\Lambda_T=\operatorname{Ad}_{i_0}\Lambda_T\), \(\widehat\Lambda_0=\operatorname{Ad}_{i_1}\Lambda_0\), and \(\widehat{\mathcal D}=\operatorname{Ad}_{i_1}\mathcal D\). Apply the exact two-state construction (A35.28) with these maps. The unsymmetrized state has output support \(i_0G_T\otimes i_1G_0\); its swap has support \(i_1G_0\otimes i_0G_T\). Its common marginal is the orthogonal direct sum
\[
\boxed{\tau^{\rm flag}_{RG}
=\tfrac12J(\mathcal T)\oplus\tfrac12J(\mathcal L_0).}
\tag{A35.45}
\]
All actual, PSD, normalization, reference-marginal, and swap-symmetry constraints remain exact. Direct-sum entropy cancels the common flag entropy:
\[
\boxed{
U_{\rm flag}(\mathcal T,\mathcal L_0)
=S(R|G)_{\tau^{\rm flag}}
=\tfrac12 S(R|G_T)_{J(\mathcal T)}
+\tfrac12 S(R|G_0)_{J(\mathcal L_0)}.
}
\tag{A35.46}
\]
For the actual \(K_n\), this is an exact capacity certificate after the inherited copied-orbit symmetrization. For an arbitrary channel without the relevant irreducible symmetry, the construction still gives an antidegradable residual and a degradable extension, but its coherent information at the maximally mixed input alone need not be its capacity.

For any actually processed first branch \(\mathcal T=\Lambda_TK^c\), conditional-entropy DPI on the conditioning system gives
\[
S(R|G_T)_{J(\mathcal T)}\ge S(R|E)_\Omega
=I_c(K,\pi_A).
\tag{A35.47}
\]
The identity bath map attains equality. Therefore, for every fixed actual common channel \(\mathcal L_0\),
\[
\boxed{
\inf_{\Lambda_T\ {\rm CPTP}}U_{\rm flag}(\Lambda_TK^c,\mathcal L_0)
=\tfrac12\left[I_c(K,\pi_A)+S(R|G_0)_{J(\mathcal L_0)}\right].
}
\tag{A35.48}
\]
In particular, the full-prior canonical first branch is analytically dominated by retaining the entire actual bath. The penalty is exactly one half of its Markov gap (A35.2). There is no reason to spend further effort proving a rate improvement from that canonical choice within this midpoint mechanism. This is a real candidate-family obstruction for the actual \(K_n\), valid for every \(n\), rather than a local numerical failure.

### Fully explicit full-bath pair for actual \(K_n\)

Take \(G_T=E_n\), \(G_0=(\mathbb C^2)^{\otimes n}\), \(\mathcal T=\mathcal E_n\), and the explicit \(\mathcal D,\Lambda_0,\mathcal L_0\) of (A35.34)–(A35.37). Thus \(G=E_n\oplus G_0\) is naturally exponential. The actual bath map is simply
\[
\Lambda_{\rm full,mid}(X)
=\tfrac12 i_0Xi_0^\dagger
+\tfrac12i_1\Lambda_0(X)i_1^\dagger.
\tag{A35.49}
\]
Use \(\chi^T=\Omega_{RBE_n}\), \(\chi^0=(\operatorname{id}_{RB}\otimes\Lambda_0)\Omega\), embed them in the two orthogonal \(G\) sectors, and average. For the second state use
\[
\Xi_{R E_nG_0}
=(\operatorname{id}_{R E_n}\otimes\mathcal D_{B\to G_0})\Omega,
\tag{A35.50}
\]
embedded first into \(R\otimes i_0E_n\otimes i_1G_0\), then average it with its swapped copy. These are the exact required two witnesses. They keep the complete actual bath and all multiplicities; no scalar error variables or per-spin antidegradability appear.

Its value is
\[
\boxed{
U_{\rm full,mid,n}
=\tfrac12\left[I_c(K_n,\pi_n)
+S(R|G_0)_{J(\mathcal L_0)}\right].
}
\tag{A35.51}
\]
Equivalently, since \(S(R)=\log d_n\),
\[
U_{\rm full,mid,n}
=\tfrac12\left[I(R:B)_{J(K_n)}
-I(R:G_0)_{J(\mathcal L_0)}\right].
\tag{A35.52}
\]
The remaining search variable in the optimized midpoint family is now the common channel \(\mathcal L_0=\mathcal D K_n=\Lambda_0\mathcal E_n\), rather than an arbitrary first bath compression. This is a smaller, well-defined actual compatibility problem. It is still not proved to attain \(U_{\rm deg}\), and no leading-rate equality with \(c_n\) follows.

For the tensor-product physical common channel used here, the flagged whole-bath construction has the same leading rate as its physical one-site realization. It should not be called a new original-rate bound merely because a global flag and the complete singlet prior are used. Its utility is the exact actual positive construction and the proof that processed/canonical choices of the first branch cannot improve this mechanism.

More explicitly, put
\[
f(p)=\tfrac34[1-t(p)]
=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]
At the unrestricted physical prior, the first branch has conditional entropy \(n[1-h_4(p)]\), while the common branch has conditional entropy \(n[h_4(f(p))-1]\). Hence the physical value is
\[
n u_{\rm dual}(p),\qquad
u_{\rm dual}(p)=\tfrac12[h_4(f(p))-h_4(p)].
\]
The physical flagged midpoint has Pauli covariance and an antidegradable residual, hence a degradable extension. Its coherent information is maximized at the full physical prior. The same covariance log-expectation identity as (A35.15), followed by degrading-map and input DPI, gives
\[
n u_{\rm dual}(p)-\delta_n
\le U_{\rm full,mid,n}\le n u_{\rm dual}(p).
\]
This recovers the inherited noise-duality coarse converse in a concrete exact extension family. It does not improve its leading rate. A new leading mechanism within this construction therefore requires a genuinely better collective common channel \(\mathcal L_0\), rather than further processing of the first full-bath branch.

## A35.12. Quantitative entropy reduction to an actual Schur-shape observable

This addresses root's requested rate-level consequence of A35.9. It is valid for any permutation-invariant state with a fixed local dimension and retains all exponential multiplicities. It does not assume a limiting distribution of shapes.

Let \(X\) be a normalized positive state in \(\mathcal A_{q,n}\), with fixed integer \(q\ge2\), and use
\[
X=\bigoplus_{\nu\vdash n,\ell(\nu)\le q}a_\nu\otimes I_{f_\nu},
\quad p_\nu=f_\nu\operatorname{Tr}a_\nu,\quad
\widehat a_\nu=a_\nu/\operatorname{Tr}a_\nu
\]
for nonzero blocks. Define
\[
B_q(n):=(q-1)\log_2(n+1)
+\frac{q(q-1)}2\log_2(n+q).
\tag{A35.53}
\]
Then the exact block entropy is
\[
\boxed{
S(X)=H(p)+\sum_\nu p_\nu
\left[S(\widehat a_\nu)+\log_2f_\nu\right].
}
\tag{A35.54}
\]

### Uniform hook/type estimate

Write \(\bar\nu=(\nu_1/n,\ldots,\nu_q/n)\), appending zero rows. The hook-length formula in its Weyl form is
\[
f_\nu
=\frac{n!\prod_{1\le i<j\le q}(\nu_i-\nu_j+j-i)}
{\prod_{i=1}^q(\nu_i+q-i)!}.
\tag{A35.55}
\]
Compared with \(\binom n{\nu_1,\ldots,\nu_q}\), every numerator difference is at least one and the extra denominator contains \(q(q-1)/2\) factors at most \(n+q\). Therefore
\[
f_\nu\ge(n+q)^{-q(q-1)/2}
\binom n{\nu_1,\ldots,\nu_q}.
\tag{A35.56}
\]
For completeness, a sequential binomial factorization gives the elementary type bound
\[
(n+1)^{-(q-1)}2^{nH(\bar\nu)}
\le\binom n{\nu_1,\ldots,\nu_q}
\le2^{nH(\bar\nu)}.
\tag{A35.57}
\]
For the lower bound, each binomial \(\binom Nk\) in the factorization is at least \(2^{Nh_2(k/N)}/(N+1)\): \(k\) is a mode of the \(\mathrm{Bin}(N,k/N)\) law and some mode has probability at least \(1/(N+1)\). There are at most \(q-1\) factors, each \(N+1\le n+1\), and the successive binary entropies add to \(nH(\bar\nu)\). The upper bound follows by evaluating the probability of that type under its own distribution and using probability at most one. Terms with \(N=k=0\) are assigned their limiting value one.

Finally, standard Young tableaux inject into row assignments of content \(\nu\), so \(f_\nu\le\binom n{\nu_1,\ldots,\nu_q}\). Thus
\[
\boxed{
nH(\bar\nu)-B_q(n)
\le\log_2f_\nu\le nH(\bar\nu).
}
\tag{A35.58}
\]
This bound holds at boundary shapes as well, including zero rows; no typicality assumption is needed.

There are at most \((n+1)^{q-1}\) partitions with at most \(q\) rows, while (A35.43) bounds every carrier dimension by \((n+q)^{q(q-1)/2}\). Therefore
\[
0\le H(p)+\sum_\nu p_\nu S(\widehat a_\nu)\le B_q(n).
\tag{A35.59}
\]
Combining with (A35.54),(A35.58), the positive carrier/label correction and the negative hook deficit each lie in \([0,B_q]\), so their difference gives
\[
\boxed{
\left|S(X)-n\sum_\nu p_\nu H(\bar\nu)\right|\le B_q(n).
}
\tag{A35.60}
\]
The constant is \(B_q\), not \(2B_q\).

### Actual canonical and midpoint observables

For the physical two-register residual states in A35.8, \(q=4\) and
\[
B_4(n)=3\log_2(n+1)+6\log_2(n+4).
\tag{A35.61}
\]
Let \(\Pi_\nu^{(4,n)}\) be the actual Schur projector for simultaneous site permutations on \(RG\), and put
\[
p_\nu^T=\operatorname{Tr}(\Pi_\nu^{(4,n)}\tau^T_{RG}),
\qquad \mathscr H_T:=\sum_\nu p_\nu^T H(\bar\nu).
\tag{A35.62}
\]
These are traces of the actual positive canonical state from \(\sqrt{J(K_n)}\), not free optimization variables. Since \(S(G)_T=\log d_n\),
\[
\boxed{
\left|\frac{U_{\rm can,n}}n-(\mathscr H_T-1)\right|
\le\frac{B_4(n)+\delta_n}n
\le\frac{11\log_2(n+4)}n.
}
\tag{A35.63}
\]

For the unflagged physical-\(G\) midpoint of A35.8, let \(p_\nu^{\rm mid}\) be defined likewise. Linearity gives exactly
\[
p_\nu^{\rm mid}=\tfrac12(p_\nu^T+p_\nu^0),
\qquad\mathscr H_{\rm mid}=\tfrac12(\mathscr H_T+\mathscr H_0).
\tag{A35.64}
\]
Moreover \(S(G)_0\ge\log d_n\): the common channel is physical unital noise applied to \(V_n\pi_nV_n^\dagger\), and entropy increase follows by DPI to \(I/2^n\). The canonical \(G\) branch has entropy exactly \(\log d_n\), so concavity and output dimension give
\[
\log d_n\le S(G)_{\rm mid}\le n.
\tag{A35.65}
\]
Consequently
\[
\boxed{
\left|\frac{U_{\rm mid,n}}n-(\mathscr H_{\rm mid}-1)\right|
\le\frac{B_4(n)+\delta_n}n.
}
\tag{A35.66}
\]
For any explicit legal lower witness \(\omega_n\), this turns the exact residual's rate comparison into the concrete observable
\[
\mathscr H_{\rm mid}-1-\frac1nI_c(K_n,\omega_n),
\]
with the stated effective \(O(\log n/n)\) entropy-conversion error. There is still no proved asymptotic law for \(p_\nu^T\), and A35.11 shows that optimizing the canonical midpoint itself is dominated by the full-bath flagged version. The shape formula is thus a structural tool, not a rate improvement.

The earlier proposed next calculation was to analyze the carrier blocks of the midpoint \(\tau_{RG}\) in (A35.39)–(A35.44), retaining every \(f_\nu\), and compare its conditional entropy with an independently legal (I_c(K_n,\omega_n)\). If the canonical reflected term has the same leading rate as the product common channel, the midpoint does not improve that baseline; the exact midpoint still provides a way to test other collective actual residuals without first proving each residual antidegradable. A35.11 supersedes that priority by optimizing the first branch exactly.
