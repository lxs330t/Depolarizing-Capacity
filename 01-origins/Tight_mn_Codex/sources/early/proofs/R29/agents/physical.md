# Agent B — actual weighted bath geometry and optimal physical probes

2026-10-24, Round 29. This note proves actual complete-singlet bath statements. It does **not** prove a bound on G_n. The main positive theorem, developed during the round and stated in Section 9, is a **balanced two-success filter with quadratic failure cost**, together with depth-free payment for an adaptive binary-success/first-failure history. Sections 3–7 give auxiliary optimal Hermitian reconstruction, a restricted Lüders-probe interpretation, and information–disturbance coercivity. The signed global score comparison still requires a new theorem.

## 1. Literature actually checked

1. D'Ariano–Perinotti, *Optimal data processing for quantum measurements*, quant-ph/0610058v2, pp. 1–3, especially Eqs. (13)–(24): weighted least-squares/pseudoinverse reconstruction, not arbitrary unweighted inversion. https://arxiv.org/pdf/quant-ph/0610058 . The idea of optimizing a weighted unbiased reconstruction is established; no novelty is claimed for generic weighted least squares.
2. Hirche, *Quantum estimation, channel orders, and private capacity*, 2610.03706v1, Appendix A.1, especially coupled quadratic tests and matching all means: https://arxiv.org/html/2610.03706v1 . Statewise individual observable optimizers do not by themselves supply one common complete signed lift; coupled positive block weights enforce compatibility.
3. Zhu–Wang, *Quantum incapacity from observable shadows*, 2607.24693v3, Supplement S2.2–S2.3: https://arxiv.org/html/2607.24693v3 . Hermitian variance control stable under all reference extensions implies a BKM/relative-entropy comparison. Our actual K_n has not been shown to meet that premise.
4. Innocenti et al., *Shadow tomography on general measurement frames*, 2301.13229 / PRX Quantum 4, 040328: abstract and primary journal result description checked; the arXiv HTML version was unavailable. https://arxiv.org/abs/2301.13229 . This was used only to locate the relation to state-dependent dual frames, not as an unverified theorem prerequisite.

The derivations below are given in full. Source summaries are deliberately short; these sources do not establish our score-credit or G_n tail claim.

## 2. Actual model and support convention

Let
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad 0<p<1/4,\quad \lambda=1-4p/3>0.
\]
For even n, retain the entire
\[
A_n=\operatorname{Inv}_{SU(2)}((\mathbb C^2)^{\otimes n}),
\qquad K=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\]
Write a Stinespring isometry as W:A_n→B⊗E and E=K^c for its complementary channel (the same letter E for the map is replaced by \(\mathcal E\) below). The actual Gram form is
\[
\mathcal E(X)=C^{1/2}(I_B\otimes X)C^{1/2},\quad C\succ0,
\quad\operatorname{Tr}_B C=I_A.
\tag{B.1}
\]
Thus \(\mathcal E\) is injective. Its minimal output support has dimension d_Bd_A; for faithful input ρ>0, σ=\(\mathcal E(ρ)\)>0 on this support. A nonminimal physical Pauli bath has additional unused output directions. They must not be called faithful directions: compress to the common output support before taking inverses.

The Bob map K is also injective. Indeed \(\mathcal N_p^{\otimes n}\) multiplies a Pauli word P by \(\lambda^{|P|}>0\), and V_n is an isometry. Hence K† is onto \(\mathcal B(A_n)\).

## 3. Exact optimal Hermitian unbiased lift

Fix faithful ρ and input observable H=H†. An environment estimator J=J† is unbiased for **all** inputs when
\[
\mathcal E^\dagger(J)=H.
\tag{B.2}
\]
The feasible set is nonempty because \(\mathcal E\) is injective and its adjoint is onto. Define
\[
\mathcal L_\sigma(J)=\tfrac12(\sigma J+J\sigma),
\qquad
\mathcal M_\rho=\mathcal E^\dagger\mathcal L_\sigma^{-1}\mathcal E.
\tag{B.3}
\]
All maps act on real Hilbert spaces of Hermitian operators with inner product Tr XY. \(\mathcal L_\sigma\) is positive definite; since \(\mathcal E\) is injective, \(\mathcal M_\rho\) is positive definite too.

**Proposition B1.** The unique minimal-support Hermitian solution minimizing the second moment is
\[
\boxed{
J_* =\mathcal L_\sigma^{-1}\mathcal E(\mathcal M_\rho^{-1}H),
\quad
\min_{\mathcal E^\dagger J=H}\operatorname{Tr}\sigma J^2
=\operatorname{Tr}H\mathcal M_\rho^{-1}H.
}
\tag{B.4}
\]

Proof. Let X=\(\mathcal M_\rho^{-1}H\). Then \(\mathcal E^\dagger J_*=H\). For any other feasible J=J_*+Z, \(\mathcal E^\dagger Z=0\). Its cost is
\[
\begin{aligned}
\operatorname{Tr}J\mathcal L_\sigma J
&=\operatorname{Tr}J_*\mathcal L_\sigma J_*
+2\operatorname{Tr}Z\mathcal E(X)
+\operatorname{Tr}Z\mathcal L_\sigma Z\\
&=\operatorname{Tr}XH+\operatorname{Tr}\sigma Z^2.
\end{aligned}
\]
The last term is strictly positive unless Z=0. This proves attainment, value and uniqueness. Equivalently the dual is
\[
\min_{\mathcal E^\dagger J=H}\operatorname{Tr}\sigma J^2
=\sup_{X=X^\dagger}
\{2\operatorname{Tr}HX-\operatorname{Tr}\mathcal E(X)\mathcal L_\sigma^{-1}\mathcal E(X)\}.
\tag{B.5}
\]
No numerical or asymptotic argument is used.

Define the **optimal unbiased reconstruction noise**
\[
\nu_\rho(H)
=\operatorname{Tr}H\mathcal M_\rho^{-1}H-\operatorname{Tr}\rho H^2.
\tag{B.6}
\]
The means of J and H agree, so this is equally the minimal excess variance over Var_ρ(H).

For a feasible J, let
\[
S_J=(I_B\otimes J)W-WH.
\]
Unbiasedness gives W†S_J=0 and direct multiplication gives
\[
S_J^\dagger S_J=\mathcal E^\dagger(J^2)-H^2\succeq0.
\tag{B.7}
\]
Consequently \(\nu_\rho(H)\ge0\). Formula (B.4), not a particular symmetrized Pauli right-multiplication lift, gives the best value. The previously obtained explicit normal-defect penalty is an upper bound on this optimum; its large size cannot certify an intrinsic obstruction.

### 3.1 Physical support restriction

Let S be k physical bath sites and \(\mathcal E_S=\operatorname{Tr}_{E_{\bar S}}\mathcal E\). On its common output support take σ_S=\(\mathcal E_S(ρ)\)>0 and
\[
\mathcal M_{\rho,S}=\mathcal E_S^\dagger\mathcal L_{\sigma_S}^{-1}\mathcal E_S.
\]
The restricted lift exists iff
\[
H\in\operatorname{ran}\mathcal E_S^\dagger
=\operatorname{ran}\mathcal M_{\rho,S}.
\]
If feasible, replace the inverse in (B.4) by the Moore–Penrose inverse. This follows from the same square-completion proof, since \(\ker\mathcal M_{\rho,S}=\ker\mathcal E_S\). If infeasible its cost is +∞. This exposes a genuine feasibility issue hidden by global bath invertibility.

## 4. Zero-noise algebra and reference extensions

**Proposition B2.** For faithful ρ in the actual complete-singlet model,
\[
\nu_\rho(H)=0\quad\Longleftrightarrow\quad H=cI_A.
\tag{B.8}
\]

Proof. At the attained minimum, zero cost in (B.7) and ρ>0 imply S_J=0. For arbitrary Bob O,
\[
[H,K^\dagger(O)]
=W^\dagger(O\otimes I)S_J-S_J^\dagger(O\otimes I)W=0.
\tag{B.9}
\]
Because K† is onto, H commutes with every input operator and must be scalar. Conversely J=cI gives zero noise. This proof was independently checked by audit29.

In a nonminimal bath with common output-support projection Q, write J in Q⊕Q⊥ blocks. The mean depends only on J_00, whereas its second moment is
\[
\operatorname{Tr}\sigma(J_{00}^2+J_{01}J_{10})\ge\operatorname{Tr}\sigma J_{00}^2.
\]
Hence compression cannot worsen the optimum; uniqueness is asserted only on the minimal support.

**Reference correction.** For \(\mathcal E\otimes\operatorname{id}_C\) on a faithful joint state, the zero-noise algebra is
\[
I_A\otimes\mathcal B(C),
\tag{B.10}
\]
not merely the scalars. A complementary map is K⊗Tr_C; its adjoint range is \(\mathcal B(A)\otimes I_C\). The proof above identifies precisely its commutant. Operators on the untouched memory can be reconstructed without noise. Any complete coercivity statement must quotient by this memory algebra; scalar centering alone is insufficient.

The following root-derived certificate is valid with that memory present. Write W'=W⊗I_C, \(\mathcal E'=\mathcal E\otimes\mathrm{id}_C\), and S=(I⊗J)W'−W'H. For every Bob observable O=O† with ||O||≤1,
\[
\boxed{
\operatorname{Tr}\rho S^\dagger S
\ge\frac14\left\|\sqrtρ[H,K^\dagger(O)\otimes I_C]\sqrtρ\right\|_1^2.
}
\tag{B.10a}
\]
Indeed (B.9) still holds. Each of its two terms, sandwiched by √ρ, has trace norm at most \(\|O\|\|S\sqrtρ\|_2\), using Schatten Cauchy–Schwarz and \(\|W'\sqrtρ\|_2=1\). Taking the supremum over O gives a state-weighted, memory-safe obstruction with no inverse input spectrum. This is a lower certificate for reconstruction noise, not an upper bound on the signed score.

### 4.1 No uniform unweighted gap at the boundary

For n≥4 let ψ be a pure logical input and π=I_A/d_A. Actual K(ψ) is positive definite, so \(\mathcal E(ψ)\) has rank d_B, strictly smaller than d_Bd_A. Let Q project onto its kernel and put H=\(\mathcal E^\dagger Q\). Then 0≤H≤I, Hψ=0, and H is nonzero because \(\mathcal E(π)\)>0. Thus H is nonscalar.

J=Q is an unbiased feasible lift, with
\[
\operatorname{Tr}\psi[\mathcal E^\dagger(Q)-H^2]=0.
\]
For faithful \(ρ_δ=(1-δ)ψ+δπ\), (B.8) and the same feasible lift give
\[
0<\nu_{ρ_δ}(H)
\le δ\operatorname{Tr}\pi(H-H^2)\le δ/4.
\tag{B.11}
\]
Thus faithfulness does not yield a state-uniform coercivity in a fixed unweighted norm of H. This actual-model family was supplied by audit29; it does not contradict the state-variance coercivity below, since Var_ψ(H)=0.

## 5. Actual information–disturbance coercivity

The following argument originates with audit29 in this round; the physical-support compression step is recorded here.

**Proposition B3.** Every Hermitian bath observable J with H=\(\mathcal E^\dagger J\) satisfies
\[
\operatorname{Tr}\rho[\mathcal E^\dagger J^2-H^2]
\ge\frac{\lambda^{2n}}2\operatorname{Var}_\rho(H),
\tag{B.12}
\]
for every input ρ, including singular inputs. If J is supported on only k actual bath sites, the stronger bound is
\[
\boxed{
\operatorname{Tr}\rho[\mathcal E^\dagger J^2-H^2]
\ge\frac{\lambda^{2k}}2\operatorname{Var}_\rho(H).
}
\tag{B.13}
\]

Proof of the physical m-site bound. Start with a pure physical ψ, put \(h=\langleψ,Hψ\rangle\), \(χ=(H-h)ψ\), \(w=Wψ\), and \(s=S_Jψ\). For the anti-Hermitian rank-two operator
\[
X=|ψ\rangle\langleχ|-|χ\rangle\langleψ|,
\quad\|X\|_2=\sqrt2\|χ\|,
\]
the identity \(\operatorname{Tr}_E[I\otimes J,|w\rangle\langle w|]=0\) gives
\[
\mathcal N_p^{\otimes m}(X)
=\operatorname{Tr}_E(|s\rangle\langle w|-|w\rangle\langle s|).
\]
Trace-norm contraction under partial trace for anti-Hermitian operators follows by multiplying by i and using the Hermitian contraction. The Pauli eigenvalues of the actual noise give
\[
\lambda^m\sqrt2\|χ\|
\le\|\mathcal N_p^{\otimes m}(X)\|_2
\le\|\mathcal N_p^{\otimes m}(X)\|_1
\le2\|s\|.
\]
Squaring proves the bound for a pure input.

For arbitrary ρ, let h=TrρH and diagonalize the Hermitian traceless matrix \(A=\sqrtρ(H-hI)\sqrtρ\) on suppρ. A Fourier change of its eigenbasis gives an orthonormal basis \(e_j\) with \(\langle e_j,Ae_j\rangle=0\). Define \(q_j=\langle e_j,ρe_j\rangle\) and \(ψ_j=\sqrtρe_j/\sqrt{q_j}\). Then ρ=Σq_jψ_j and every ψ_j has H-expectation h. Applying the pure bound and averaging gives
\[
\sum_jq_j\operatorname{Var}_{ψ_j}(H)
=\operatorname{Tr}\rho H^2-h^2=\operatorname{Var}_\rho(H).
\]
The left side of (B.12) is linear in ρ, so the general physical bound follows. The full singlet bound (B.12) follows either from the same proof after V_n or from the next compression argument.

For J on k bath sites define the physical H_S=\((\mathcal N_p^c)^{\otimes k}\)^†J and H=V_n†(I⊗H_S)V_n. With physical input \(\widetildeρ=V_nρV_n^\dagger\), set
\[
D=\operatorname{Tr}\widetildeρ H_S^2-\operatorname{Tr}\rho H^2\ge0.
\]
Then
\[
\nu_{\rm logical}(J)
=\nu_{\rm physical}(J)+D,
\qquad
\operatorname{Var}_{\widetildeρ}(H_S)=\operatorname{Var}_\rho(H)+D.
\]
Apply the physical k-site bound and retain D≥0. This proves (B.13) while preserving all singlet multiplicities. For reference-coupled estimators a plain Var_ρ(H) lower bound is false by (B.10); only the bath-only setting is asserted here.

The coefficient decays exponentially with support. This is a genuine information–disturbance law, but it is not a sublinear bound for G_n.

## 6. From a Hermitian lift to an actual weak probe

Fix any feasible Hermitian J and H=\(\mathcal E^\dagger J\). Put M=||J||∞. Unital positivity implies ||H||∞≤M. Choose 0<εM=z<1 and define actual bath effects and canonical input effects
\[
E_\pm=\tfrac12(I\pm εJ),\qquad
D_\pm=\mathcal E^\dagger(E_\pm)=\tfrac12(I\pm εH).
\tag{B.14}
\]
Both POVMs are exactly normalized. Let
\[
A_\pm=\sqrt{E_\pm},\qquad M_\pm=\sqrt{D_\pm},
\quad\Delta_\pm=(I\otimes A_\pm)W-WM_\pm.
\]
The actual bath measurement and ideal input measurement have exactly the same outcome probabilities and reference–record cq state. Their quantum conditional channels need not agree.

**Exact Sylvester identity:**
\[
(I\otimes A_\pm)\Delta_\pm+\Delta_\pm M_\pm
=\pm\tfrac ε2 S_J.
\tag{B.15}
\]
Indeed its left side is \((I\otimes A_\pm^2)W-WM_\pm^2\). Because both positive roots are bounded below by \(\sqrt{(1-z)/2}\), the equation uniquely determines Δ and can also be written as a convergent semigroup integral.

For a purified input define the unnormalized aggregate mismatch
\[
d_\rho^2=\sum_\pm\|\Delta_\pm\sqrtρ\|_2^2.
\]
This has no rare-outcome denominators.

**Proposition B4 (finite remainder).** Define
\[
a_2(z)=1-\frac{\sqrt{1+z}+\sqrt{1-z}}2,
\quad
a_3(z)=\frac{\sqrt{1+z}-\sqrt{1-z}-z}{2},
\]
\[
R(z)=4za_3(z)+4a_3(z)^2+4a_2(z)^2=O(z^4).
\]
Then
\[
\boxed{
\left|d_\rho^2-\frac{ε^2}{4}
\operatorname{Tr}\rho[\mathcal E^\dagger J^2-H^2]\right|
\le R(z).
}
\tag{B.16}
\]

Proof. Expand \(\sqrt{I+x}=\sum_{m\ge0}b_mx^m\), \(b_m=\binom{1/2}{m}\), and set
\(\Delta_m=(I\otimes J^m)W-WH^m\). Then
\[
\Delta_\pm=\frac1{\sqrt2}\sum_{m\ge1}b_m(\pm ε)^m\Delta_m,
\qquad\|\Delta_m\|_\infty\le2M^m.
\]
Write the odd part as O=εS_J/(2√2)+O_3 and the even part as E_2. The two branch errors are E_2±O; hence all odd cross terms cancel in the sum of squared norms. The binomial coefficients give
\[
\|O_3\|\le\sqrt2a_3(z),\quad
\|E_2\|\le\sqrt2a_2(z),\quad
\|εS_J/(2\sqrt2)\|\le z/\sqrt2.
\]
Use \(\|\sqrtρ\|_2=1\), expand \(2\|O\sqrtρ\|_2^2+2\|E_2\sqrtρ\|_2^2\), and bound the cross term by Cauchy–Schwarz. This yields exactly R(z).

The actual and ideal coherent flagged maps are isometries. For any full purification, the trace distance of their pure outputs is at most d_ρ. Dephasing the flag and discarding systems cannot increase this distance. Thus their full-reference flagged output trace distance is at most
\[
\sqrt{\frac{ε^2}{4}\operatorname{Tr}\rho[\mathcal E^\dagger J^2-H^2]+R(ε\|J\|)}.
\tag{B.17}
\]
The optimized lift J_* minimizes the leading coefficient in this physical mismatch, not only an abstract estimator variance. If supported on k sites, (B.13) lower-bounds that coefficient by \(\lambda^{2k}\operatorname{Var}_\rho(H)/8\). The result does not force a positive lower bound for d² at finite ε without retaining R.

Important limits: J_* may act on the whole bath and may have large operator norm; ε must satisfy ε||J_*||<1. The ideal input measurement changes the input and is only an analysis comparison, not a free protocol operation. Turning (B.17) into an entropy-score bound can introduce an O(n) continuity factor; no dimension-free finite-score theorem is asserted.

### 6.1 Finite information–disturbance inequality for the same probe

Let Z∈{+,−} be its actual record and R the complete input purifier. Put h=TrρH. The cq reference blocks are \((\sqrtρD_\pm\sqrtρ)^T\). Relative to ρ_R⊗ρ_Z, their order-two quadratic moment is at most
\[
1+\frac{\operatorname{Var}_ρ(D_+)}{q_+(1-q_+)}
=1+\frac{ε^2\operatorname{Var}_ρ(H)}{1-ε^2h^2}.
\]
For faithful ρ the first inequality is equality; for singular ρ the missing support projections can only decrease the quadratic trace. The standard inequality \(D(ω\|σ)\le\log_2\operatorname{Tr}ω^2σ^{-1}\) follows by scalar Jensen applied to the positive relative modular operator \(L_ωR_{σ^{-1}}\) in the unit Hilbert–Schmidt vector √ω. Hence
\[
I(R:Z)\le\log_2\left(1+\frac{ε^2\operatorname{Var}_ρ(H)}{1-ε^2h^2}\right)
\le\frac{ε^2\operatorname{Var}_ρ(H)}{\ln2(1-z^2)}.
\tag{B.17a}
\]
The same upper bound holds for an arbitrary reference extension by data processing. Combining (B.13), (B.16), and (B.17a) yields
\[
\boxed{
d_ρ^2\ge
\frac{\lambda^{2k}\ln2\,(1-z^2)}8 I(R:Z)-R(z),
\qquad z=ε\|J\|<1.
}
\tag{B.17b}
\]
This is an explicit lower cost law for the **positive-root/Lüders bath implementation** A±=√E± compared with the chosen ideal input probe. Its coefficient depends on the actual support k, not the entire blocklength n. It is not a bound for arbitrary outcome-dependent bath unitaries: such unitaries preserve the POVM but change purification mismatch, and non-Hermitian success-preserving filters exploit precisely that freedom. It does not assert a lower trace-distance disturbance, and it does not pay a signed entropy-score defect. In particular, it cannot be used as an upper bound on U_T.

## 7. Which defect is relevant to the signed score?

For a Bob observable O=O† put H=K†O. Its Bob noise is
\[
V_B(O)=K^\dagger(O^2)-(K^\dagger O)^2\succeq0.
\]
Means match, so the **best possible** environment-vs-Bob variance difference is exactly
\[
\boxed{
\min_{\mathcal E^\dagger J=K^\dagger O}
\{\operatorname{Var}_{\mathcal Eρ}(J)-\operatorname{Var}_{Kρ}(O)\}
=\nu_\rho(K^\dagger O)-\operatorname{Tr}\rho V_B(O).
}
\tag{B.18}
\]
This signed expression replaces the earlier nonoptimal symmetrized-lift formula. Positivity of raw ν alone says nothing about the sign of (B.18). In particular the raw defect cannot generically be paid by local score deficit: credit29 supplies an actual small-p K_4 faithful maximizer with δ=0 but ν>0 for nonconstant H.

For BKM geometry replace \(\mathcal L_\sigma\) by the positive logarithmic-mean map
\[
\Omega_\sigma(J)=\int_0^1\sigma^sJ\sigma^{1-s}ds.
\]
The same square-completion argument gives a constrained minimum with \(\mathcal E^\dagger\Omega_\sigma^{-1}\mathcal E\). It is a modular quadratic cost, not an ordinary physical variance. State-dependent minimizers along a path do not automatically combine into one actual affordable instrument.

The local score Hessian is
\[
\mathcal H_ρ=\Omega_ρ^{-1}
+2\mathcal E^\dagger\Omega_{\mathcal Eρ}^{-1}\mathcal E
-2K^\dagger\Omega_{Kρ}^{-1}K,
\tag{B.19}
\]
up to the universal positive 1/ln2 factor. Therefore the relevant quadratic comparison is a **combined input-plus-environment** comparison against Bob, not environment reconstruction in isolation. One can package it into the flagged actual channel
\[
\mathcal F=\tfrac13\operatorname{id}\oplus\tfrac23\mathcal E,
\qquad Q_{\mathcal Fρ}(\mathcal F X)=\tfrac13Q_ρ(X)+\tfrac23Q_{\mathcal Eρ}(\mathcal E X).
\]
At a faithful local maximum, the nonpositive Hessian means \(Q_{Kρ}(KX)\ge(3/2)Q_{\mathcal Fρ}(\mathcal F X)\) on local traceless tangents. This does not imply a complete comparison under arbitrary correlated quantum boundaries or a finite global score supporting inequality.

Even a suitably fixed-memory anchored complete comparison is not by itself a tensorization theorem for t. Entropy29 gives an exact erasure-channel counterexample to that method claim. Algebraically, \(\mathcal F^{\otimes2}\) contains crossed id⊗\(\mathcal E\) contexts, whereas the flagged channel built from the two-use objective contains id⊗id and \(\mathcal E\)⊗\(\mathcal E\). Their coefficients and conditional contexts are different. This example tests the proposed route's scope; it is not a counterexample for actual K_n.

## 8. Contribution and remaining bridge

Positive results here are exact optimal physical reconstruction, full-reference-aware weak-probe disturbance, and support-dependent information–disturbance coercivity. They clarify the mathematical quantity an affordable physical witness must control.

What remains unproved is a comparison of the **signed combined** defect with a constructive finite local score improvement and the exact terminal balance U_T. Root's certificate cancellation shows why this distinction matters: extraction identities plus completion can merely move the original local optimization into leaf comparisons. None of (B.4), (B.13), or (B.17) by itself overcomes that cancellation.

The next legitimate use of these results is to select a score-calibrated Hermitian witness from (B.19), realize it by (B.14), and prove that its **signed** finite score effect is paid by explicit comparisons while all branch channels are retained. A failed raw-variance or scalar-centered complete coercivity ansatz should be abandoned rather than numerically optimized.

No low-n scan, envelope fit, special p=1/5 criterion, or capacity number was used in this note.

## 9. Main positive theorem: balanced exact filtering with quadratic payment

This construction fixes a scale mismatch in the previous unbalanced filter. A single success operator I+εT has an O(ε) normalization cost. Pairing the signs cancels the linear part of the actual bath normalization, yielding an O(ε²) failure mass while retaining the original channel on **both** success branches.

### 9.1 Actual support and weighted right lift

Choose a Hermitian physical X_phys on a set S of k≥1 spins, commuting with common SU(2) rotations, and let X be its restriction to the entire A_n. The actual weighted Pauli construction gives a bath operator T=T_X on E_S satisfying
\[
(I_B\otimes T)W=WX,
\qquad\|T\|\le r_p^k\|X_{\rm phys}\|,
\quad r_p=\sqrt{3(1-p)/p}>3.
\tag{B.20}
\]
This is the inherited weighted intertwining identity; all multiplicities remain. Set x=||X|| and choose
\[
M\ge\|T\|,\quad M>x,
\qquad \varepsilon x<1.
\]
For example M=r_p^k||X_phys|| is valid and M≥3x. X_phys=0 is trivial and can be omitted.

Put \(c=(1+\varepsilon^2M^2)^{-1/2}\) and define bath Kraus operators
\[
A_\pm=\frac c{\sqrt2}(I\pm\varepsilon T),
\qquad
A_f=\sqrt{I-c^2(I+\varepsilon^2T^\dagger T)}.
\tag{B.21}
\]
Indeed
\[
A_+^\dagger A_++A_-^\dagger A_-=c^2(I+\varepsilon^2T^\dagger T)\preceq I,
\]
so this is a complete actual instrument on the same k bath sites. No environment access is granted to the original communication protocol; this is an analysis instrument on its actual dilation.

Both success branches satisfy
\[
(I\otimes A_\pm)W=\frac c{\sqrt2}W(I\pm\varepsilon X).
\tag{B.22}
\]
Since I±εX>0, their canonical branch channel is exactly K and their posteriors are
\[
\rho_\pm=\frac{(I\pm\varepsilon X)\rho(I\pm\varepsilon X)}
{1\pm2\varepsilon\operatorname{Tr}\rho X+\varepsilon^2\operatorname{Tr}\rho X^2}.
\]
Their logical effects are \(D_\pm=c^2(I\pm\varepsilon X)^2/2\). The remaining effect is
\[
\boxed{
D_f=c^2\varepsilon^2(M^2I-X^2),
\quad
\eta=\operatorname{Tr}\rho D_f
=\frac{\varepsilon^2(M^2-\operatorname{Tr}\rho X^2)}{1+\varepsilon^2M^2}.
}
\tag{B.23}
\]
It is strictly positive, so the failure canonical input support remains the whole A_n. The failure mass is O(ε²), uniformly in n for fixed p,k and bounded physical X. It is not legitimate to hold ε fixed and let r_p^k diverge.

### 9.2 Failure object is explicit and independent of ε

Let Y=M²I−X²>0 and Q_T=√(M²I−T†T). Then
\[
A_f=c\varepsilon Q_T,
\qquad
W_f=(I\otimes Q_T)W Y^{-1/2},
\qquad
\rho_f=\frac{Y^{1/2}\rho Y^{1/2}}{M^2-\operatorname{Tr}\rho X^2}.
\tag{B.24}
\]
W_f is an isometry because W†(I⊗Q_T²)W=Y. Thus both failure channel F_f and its canonical posterior are ε-independent. Sending ε→0 does not discard or simplify this failure object; it only gives it quadratic probability.

### 9.3 Quadratic single-step payment

Let α_f=max t_Ff and use the inherited R27 whole-support comparison α_f≤a_n+C_k, C_k≤3k+11log₂(k+1). Both success branch maxima are a_n. With the exact physical price \(\mathcal P=I(R:Z)+2I(R:Z|B)\),
\[
\boxed{
\bar\delta^{\rm br}+\mathcal P\le\delta(\rho)+\eta C_k.
}
\tag{B.25}
\]
This follows by the same algebra as R27:
\(\bar\delta^{br}+\mathcal P=q_+a_n+q_-a_n+\eta\alpha_f-t_K(\rho)\).

The constructive R27 failure comparison ζ_f, together with success comparisons ρ±, gives
\[
\boxed{
q_+t_K(\rho_+)+q_-t_K(\rho_-)+\eta t_K(\zeta_f)
\ge t_K(\rho)+\mathcal P-\eta C_k.
}
\tag{B.26}
\]
The ensemble's success barycenter is \(c^2(\rho+\varepsilon^2X\rho X)\), not a scalar multiple of ρ. Its O(ε²) drift must be retained in every curvature expansion. Entropy29 and credit29 analyze this exact finite score effect; no Jensen argument around the wrong barycenter is allowed.

### 9.4 Reference-record information is also quadratic

Coarse-grain Z to failure/success F. Set
\[
v=\frac{\varepsilon^2M^2}{1+\varepsilon^2M^2},
\qquad\Gamma=\frac{M^2}{M^2-x^2}.
\]
Since 0≤D_f≤vI and η/v≥1/Γ, the thin-record bound gives
\[
I(R:F)\le v h_2(\eta/v)\le v\le\Gamma\eta.
\tag{B.27}
\]
This applies to the complete reference, including any other input block.

Conditioned on success, the refined input POVM is
\[
D_\pm^{s}=\frac12(I\pm Y_s),
\qquad
Y_s=\frac{2\varepsilon X}{I+\varepsilon^2X^2},
\quad
\|Y_s\|\le y=\frac{2\varepsilon x}{1+\varepsilon^2x^2}<1.
\tag{B.28}
\]
An equivalent construction measures \((I\pm Y_s/y)/2\) and passes the result through a binary symmetric channel with flip probability (1−y)/2. For any quantum reference, data processing and the classical channel capacity imply
\[
I(R:\pm\mid F=s)\le\phi(y):=1-h_2((1+y)/2)\le y^2.
\]
The last inequality follows from the positive power series for φ: its coefficients sum to φ(1)=1 and y^{2j}≤y². Also
\[
(1-\eta)y^2
\le4c^2\varepsilon^2x^2
\le\frac{4x^2}{M^2-x^2}\eta.
\]
Consequently
\[
\boxed{
I(R:Z)\le
\left(\Gamma+\frac{4x^2}{M^2-x^2}\right)\eta
\le\frac{13}{8}\eta<2\eta,
\quad M\ge3x.
}
\tag{B.29}
\]
In particular there is no ε²log(1/ε) loss. With \(\mathcal W=\mathcal P+I(R:Z)\),
\[
\boxed{
\bar\delta^{\rm br}+\mathcal W
\le\delta(\rho)+\eta(C_k+2).
}
\tag{B.30}
\]
If desired the first Γ in (B.29) can be replaced by Γh₂(1/Γ), because h₂(t)/t decreases; this sharper constant is auxiliary and is not needed for the theorem.

### 9.5 Adaptive binary-success histories, stopping at first failure

Consider any finite actual tree. At a live node v choose a balanced instrument as above, potentially depending on all previous ± records; continue on either success sign, stop on f. Let s_v be its reach probability and η_v its conditional failure probability. Then
\[
\Pr(\mathrm{fail})=\sum_{v\text{ live}}s_v\eta_v\le1.
\]
On every all-success path, the actual conditional isometry has form W A_v with A_v an invertible product of legal input filters. At first failure in v the leaf map has form W_{f,v}Y_v^{1/2}A_v, up to its scalar normalization. Polar-decompose Y_v^{1/2}A_v=U_h|Y_v^{1/2}A_v|. Its canonical leaf channel is F_{f,v}∘Ad_Uh, whose maximum score equals that of F_{f,v}. The full-success leaves similarly have K∘Ad_Uh and maximum a_n. Thus only the support of the **last, failing** probe enters leaf comparison; the union of positions visited on preceding successes is absorbed into legal input reoptimization.

Summing the instrument identity over leaves gives
\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal P_{\mathcal T}
\le\delta(\rho)+\sum_{h\text{ failure leaf}}q_h C_{k_h}.
}
\tag{B.31}
\]
At each live node, the current reference is an extension of its canonical input, and (B.29) applies. The chain rule for the padded stopped record gives
\[
\boxed{
I(R:H_{\mathcal T})
\le2\sum_vs_v\eta_v
=2\Pr(\mathrm{fail}).
}
\tag{B.32}
\]
Combining these exact same-experiment statements,
\[
\boxed{
\bar\delta^{\rm leaf}+\mathcal W_{\mathcal T}
\le\delta(\rho)+\sum_{h\text{ failure}}q_h C_{k_h}
+2\Pr(\mathrm{fail}).
}
\tag{B.33}
\]
If every probe has support ≤k, the right side is at most \(\delta(\rho)+(C_k+2)\Pr(\mathrm{fail})\). This theorem permits genuine success branching, unlike the previous unique all-success path. All statements concern finite actual histories; no uncontrolled infinite limit is used.

### 9.6 Meaning and limits

The new positive mechanism is quadratic matching: actual failure payment, reference-record information, and symmetric filtering response all live on the ε² scale. This removes an avoidable first-order normalization loss from the earlier unbalanced construction.

It does not prove extraction of every net-gain contribution. The terminal F_f and ρ_f remain explicit but potentially hard. Because (B.32) is bounded independently of depth, these histories still cannot universally reduce a large input entropy to a small one; invertible canonical updates also preserve input rank. Root's exact certificate cancellation remains in force: a new finite, signed, optimizer-calibrated comparison is still needed to control U_T.

Independent checks: audit29 verified (B.21)–(B.24), the binary-capacity argument, adaptive chain rule, and the polar leaf normal form. Root independently derived the simpler 13/8 record coefficient. These checks are mathematical cross-reviews, not external peer review or formal theorem certification.

### 9.7 CP domination and exact recycling of coherence into failure

This is the clearest physical explanation of why quadratic payment still does not close the terminal balance. Root and Agent B independently obtained the following exact identity:
\[
\boxed{
M^2K(\rho)=K(X\rho X)+F_f(Y^{1/2}\rho Y^{1/2}),
\qquad Y=M^2I-X^2.
}
\tag{B.34}
\]
It follows by applying the actual bath instrument with Kraus \(T/M\) and \(\sqrt{M^2I-T^\dagger T}/M\). Equivalently, K∘Ad_X≤_CP M²K, with explicit CP remainder. In particular the failure Bob output is the known positive matrix
\[
B_f=\frac{M^2K(\rho)-K(X\rho X)}{M^2-\operatorname{Tr}\rho X^2}.
\tag{B.35}
\]
One does not need to treat it as an unknown new noisy channel. Its complementary output and correlated input can still be complicated.

Suppose now that X is a nontrivial Hermitian involution: X²=I. Then the canonical failure input is exactly ρ and
\[
F_f=\frac{M^2K-K\circ\operatorname{Ad}_X}{M^2-1}.
\tag{B.36}
\]
Let \(\Delta_X=(\mathrm{id}+\operatorname{Ad}_X)/2\), the pinching onto the X eigenvalue sectors. Then
\[
\boxed{
F_f=K\circ[\Delta_X+\gamma(\mathrm{id}-\Delta_X)],
\qquad\gamma=\frac{M^2+1}{M^2-1}>1.
}
\tag{B.37}
\]
The affine map inside the brackets is generally not CP; its composition with actual K is CP by (B.34). Thus the failure channel amplifies exactly the cross-sector coherence which the averaged successes suppress.

Indeed, conditioned on success and forgetting the sign, the input is
\[
\bar\rho_s=\frac{\rho+\varepsilon^2X\rho X}{1+\varepsilon^2}
=\Delta_X\rho+\frac{1-\varepsilon^2}{1+\varepsilon^2}(\rho-\Delta_X\rho).
\]
With \(q_s=c^2(1+\varepsilon^2)\) and \(\eta=c^2\varepsilon^2(M^2-1)\), the weighted off-diagonal response is exactly conserved:
\[
q_s\frac{1-\varepsilon^2}{1+\varepsilon^2}+\eta\gamma
=c^2(1-\varepsilon^2)+c^2\varepsilon^2(M^2+1)=1.
\tag{B.38}
\]
This is not a generic metaphor. The same actual coherence mode appears with a smaller coefficient in the success average and a larger coefficient in the failure channel. A small probability of failure does not by itself allow its coherent advantage to be discarded.

There is a sharp finite-dimensional cost interpretation. Let C_K>0 be the Choi matrix and R_X=I_B⊗X^T in a consistent input-Choi convention. The least unrestricted CP-domination constant is
\[
m_X=\inf\{m:K\circ\operatorname{Ad}_X\le_{\rm CP}mK\}
=\|C_K^{-1/2}R_X C_KR_X C_K^{-1/2}\|_\infty.
\tag{B.39}
\]
To see this, the CP condition is exactly \(mC_K\succeq R_X C_KR_X\). Congruence by C_K^{-1/2} proves the norm formula.

In a minimal full-rank Kraus family, this equals ||T_X||² for the unique exact right lift. To check it directly, let V be the square invertible matrix whose columns are vec(K_a); then C_K=VV† and right multiplication by X is R_X. The intertwining equations give \(T_X^T=V^{-1}R_XV\). Polar-decompose V=C_K^{1/2}U; the resulting norm is \(\|C_K^{-1/2}R_XC_K^{1/2}\|\). Its square is exactly (B.39). Transpose preserves singular values.

For an involution, split C_K by its two input eigenspaces:
\[
C_K=\begin{pmatrix}A&Z\\Z^\dagger&B\end{pmatrix},
\qquad r=\|A^{-1/2}ZB^{-1/2}\|<1.
\]
The failure Choi matrix is \(\begin{pmatrix}A&\gamma Z\\\gamma Z^\dagger&B\end{pmatrix}\). Its positivity is equivalent by Schur complement to γr≤1. Therefore
\[
\boxed{m_X=\frac{1+r}{1-r}.}
\tag{B.40}
\]
The r=0 case is the limiting value m_X=1. In the actual injective K a nontrivial two-sector involution has r>0, since otherwise K annihilates all cross-sector input operators.

This connects the earlier normalized Gram pinching factor s_pin=1−r to the new balanced filter's precise CP cost. A global Choi minimum may require a nonlocal bath operator; to retain a k-site comparison cost, perform the same construction on the actual k-site physical noise channel and a k-site SU(2)-invariant X_phys. The resulting bath operator is then actually local, and restriction to complete A_n is legitimate. This distinction cannot be omitted.

The new obstruction is now concrete: cheap success dephasing and rare failure amplification are two sides of the same actual CP identity. A proof of G_n control must show why local comparison credit pays the amplified failure advantage, or why the relevant normalized blocks cannot remain adverse at all scales. Neither positivity of C_K nor precise knowledge of r alone proves that statement.
