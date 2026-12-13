# Round 28 C: global closure gates and a uniform actual-channel degradability obstruction

Date: 2026-10-24. All entropy units are bits. This note is a mathematical contribution to the requested multi-agent round; it does **not** prove an effective vanishing tail for the actual \(G_n\), and does not claim a new operational rate interval. The nondegradability mechanism is related to the known rank criterion of Cubitt--Ruskai--Smith; the quantitative bound and its uniform embedding application are derived here without a novelty claim.

## C28.1 Fixed objects

For \(0<p<1/4\), put
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad q=\frac{4p}{3},\quad \beta_m=\left(\frac{2p}{3}\right)^m.
\tag{C28.1}
\]
Thus \(\mathcal N_p=(1-q)\mathrm{id}+q\mathcal R_2\), where \(\mathcal R_2(X)=\operatorname{Tr}(X)I_2/2\). For even \(m\), \(A_m\) is the complete physical singlet, \(V_m:A_m\hookrightarrow(\mathbb C^2)^{\otimes m}\), and
\[
K_m=\mathcal N_p^{\otimes m}\operatorname{Ad}_{V_m},\qquad
d_m=\dim A_m=\frac1{m/2+1}\binom m{m/2}.
\tag{C28.2}
\]
The complement is the full actual complement, modulo fixed output isometries only.

For a general finite-dimensional channel \(F:A\to B\), define its **half-diamond degradability defect**
\[
\eta(F)=\inf_{\mathcal D:B\to E\ {\rm CPTP}}
\frac12\|F^c-\mathcal D\circ F\|_\diamond.
\tag{C28.3}
\]
This convention differs by a factor two from a convention in which the full diamond error is called \(\epsilon\).

## C28.2 A quantitative support obstruction

**Lemma C1.** Let \(F:A\to B\), let \(\sigma\) be any input state, and let \(\psi\) be a pure input. Suppose
\[
F(\psi)\succeq\kappa F(\sigma),\qquad \kappa>0.
\tag{C28.4}
\]
Let \(Q\) be any projection on the true environment satisfying \(QF^c(\psi)=0\), and put \(m_Q=\operatorname{Tr}QF^c(\sigma)\). Then
\[
\boxed{\eta(F)\ge\frac{\kappa m_Q}{1+\kappa}.}
\tag{C28.5}
\]

**Proof.** Fix a CPTP \(\mathcal D\), and abbreviate \(\delta=\tfrac12\|F^c-\mathcal DF\|_\diamond\). For two trace-one operators with half trace distance at most \(\delta\), every effect changes its probability by at most \(\delta\). Apply this separately at \(\psi\) and \(\sigma\):
\[
\operatorname{Tr}Q\mathcal DF(\psi)\le\delta,
\qquad
\operatorname{Tr}Q\mathcal DF(\sigma)\ge m_Q-\delta.
\tag{C28.6}
\]
Positivity of \(\mathcal D\) and (C28.4) imply
\[
\delta\ge\operatorname{Tr}Q\mathcal DF(\psi)
\ge\kappa\operatorname{Tr}Q\mathcal DF(\sigma)
\ge\kappa(m_Q-\delta).
\]
Rearrange and then infimize over \(\mathcal D\). No reference system was removed from the diamond norm; unreferenced input tests give a valid lower bound on that norm. \(\square\)

**Corollary C2.** Write \(d=\dim A\ge2\), \(b=\dim B\), and use an unnormalized Choi operator \(J_F\), so \(\operatorname{Tr}_B J_F=I_A\). Suppose
\[
J_F\succeq\beta I_{A\otimes B},\qquad
F(\psi)\succeq\beta I_B
\tag{C28.7}
\]
for at least one pure \(\psi\), where \(\beta>0\). Then
\[
\boxed{
\eta(F)\ge\frac{\beta^2 b(d-1)}{d(1+\beta)}.
}
\tag{C28.8}
\]

**Proof.** Full Choi rank gives a minimal actual environment of dimension \(db\). For \(\sigma=I_A/d\), the nonzero spectrum of \(F^c(\sigma)\) equals that of \(J_F/d\). This follows by writing a Kraus-column matrix \(R\): \(J_F=R^\dagger R\), while \(F^c(I_A/d)=RR^\dagger/d\), up to fixed transpose or basis conventions. Therefore
\[
F^c(\sigma)\succeq\frac\beta d I_E
\tag{C28.9}
\]
on the minimal environment. The pure Stinespring output at \(\psi\) has \(B:E\) Schmidt rank \(b\), since \(F(\psi)\) is full rank. Hence the kernel projection \(Q\) of \(F^c(\psi)\) has rank \(db-b\), and
\[
m_Q\ge\frac\beta d (db-b)=\frac{\beta b(d-1)}d.
\tag{C28.10}
\]
Every density matrix is bounded above by the identity, so \(F(\psi)\succeq\beta I_B\succeq\beta F(\sigma)\). Lemma C1 with \(\kappa=\beta\) proves the assertion. If a nonminimal actual environment is used, choose \(Q\) inside its fixed minimal support. The same proof applies. \(\square\)

This is a robust version of the familiar qualitative conflict: one full-rank pure Bob output forces all degraded environmental outputs to share a fixed support, whereas a full-Choi channel has more environmental support when its input is mixed. The qualitative criterion is already in Cubitt--Ruskai--Smith, Theorem 3.

## C28.3 The actual singlet channels have a uniform nonzero defect

The replacer term in the product channel gives, for every state \(\rho\) on \(m\) physical qubits,
\[
\mathcal N_p^{\otimes m}(\rho)
\succeq q^m\frac{I_{2^m}}{2^m}
=\beta_m I_{2^m}.
\tag{C28.11}
\]
The Choi contribution of the same term after any isometric encoding \(V_m\) is
\[
J_{K_m}\succeq\beta_m I_{A_m\otimes B_m}.
\tag{C28.12}
\]
Indeed, the full replacer maps each encoded matrix unit \(V_m|i\rangle\langle j|V_m^\dagger\) to \(\delta_{ij}I_{2^m}/2^m\). In particular the minimal environment has dimension \(d_m2^m\).

For \(m=4\), \(d_4=2\) and \(\dim B_4=16\). Corollary C2 gives
\[
\boxed{
\eta(K_{4,p})\ge c_4(p):=
\frac{8(2p/3)^8}{1+(2p/3)^4}>0.
}
\tag{C28.13}
\]
This is an analytic all-parameter statement, with no distinguished numerical benchmark.

**Lemma C3 (embedding monotonicity for an actual fixed ancillary input).** Suppose a channel \(F\) has an input restriction whose actual Bob and complement channels are, respectively,
\[
G(\rho)\otimes\omega_{B_0},\qquad
G^c(\rho)\otimes\omega_{E_0}.
\tag{C28.14}
\]
Then \(\eta(F)\ge\eta(G)\). The ancillary Bob and environment states may be correlated in the full joint Stinespring output; only these marginal identities are needed.

**Proof.** For a degrading candidate \(\mathcal D_F\), let
\[
\mathcal D_G(X)=\operatorname{Tr}_{E_0}\mathcal D_F(X\otimes\omega_{B_0}).
\tag{C28.15}
\]
This is CPTP. Compose the error map of \(F\) with the input restriction and the output trace. Diamond norm contracts under these CPTP pre/postprocessings, giving
\[
\tfrac12\|G^c-\mathcal D_GG\|_\diamond
\le\tfrac12\|F^c-\mathcal D_FF\|_\diamond.
\tag{C28.16}
\]
Infimize. \(\square\)

For any even \(n\ge4\), embed \(A_4\) into \(A_n\) by appending \((n-4)/2\) fixed pure physical singlet pairs. Product physical noise yields exactly (C28.14). Consequently:
\[
\boxed{
\forall\ n\ge4\text{ even},\qquad
\eta(K_{n,p})\ge\eta(K_{4,p})\ge c_4(p)>0.
}
\tag{C28.17}
\]
For a compact interval \(p\in[p_-,p_+]\Subset(0,1/4)\), the same statement is uniform with \(c_4(p_-)\), since \(\beta\mapsto8\beta^2/(1+\beta)\) is increasing.

**Exact scope.** Increasing the complete singlet block size cannot make the whole true channel asymptotically degradable in diamond norm. The known approximate-degradability bound, in the half-diamond convention, is
\[
Q(F)\le Q^{(1)}(F)+\eta\log(d_E-1)+h_2(\eta)+2\eta\log d_E+g(\eta),
\quad g(x)=(1+x)h_2\!\left(\frac{x}{1+x}\right).
\tag{C28.18}
\]
For \(F=K_n\), \(d_E=d_n2^n\), so its explicit continuity correction divided by physical length is bounded below by \(2c_4(p)\). Thus this particular correction cannot be driven to zero merely by choosing a larger unrestricted singlet block and optimizing its degrading map.

This **does not** prove a positive lower gap between every degradable-extension bound and the true capacity. It does not apply unchanged after adding a helpful flag, restricting the optimizing input family, or adopting an input-dependent/weighted comparison. Also \(Q(K_n)/n\le Q(\mathcal N_p)\): a capacity bound for one restricted \(K_n\) is not, by itself, a converse for the full physical channel. A separate uniform fusion/embedding argument would still be necessary. These qualifications prevent a restriction-domain reversal.

## C28.4 Scalar reductions and finite observations cannot determine the tail

This section is an abstract inference obstruction, **not** a family of physical counterexamples.

Fix any even cutoff \(N_0\ge4\), and any \(0<r\le1/4\). On even integers define
\[
\widetilde a_n=r(n-N_0)_+,
\quad\widetilde b_n=\widetilde a_{2n},
\quad\widetilde f_n=0,
\quad\widetilde G_n=\widetilde a_{2n}-2\widetilde a_n.
\tag{C28.19}
\]
Then all of the following hold:

1. \(0\le\widetilde a_n\le\log_2d_n\). For \(n=2\) it is zero. For even \(n\ge4\), Catalan numbers obey \(d_n\ge2^{n/2-1}\), hence \(\log_2d_n\ge n/4\), whereas \(\widetilde a_n\le rn\le n/4\).
2. \(\widetilde a_{n+m}\ge\widetilde a_n+\widetilde a_m\), because \((x+y-N_0)_+\ge(x-N_0)_++(y-N_0)_+\).
3. \(0\le\widetilde a_n-\widetilde a_{n-2}\le2r\), and \(0\le\widetilde b_n-\widetilde b_{n-2}\le4r\), substantially stronger than the currently proven constant deletion constraints.
4. \(\widetilde G_n\ge0\), and the exact dyadic identity holds:
\[
r-\frac{\widetilde a_n}{n}
=\sum_{j\ge0}\frac{\widetilde G_{2^jn}}{2^{j+1}n}.
\tag{C28.20}
\]

The last claim follows first for a finite sum by telescoping:
\[
\sum_{j=0}^{J-1}\frac{\widetilde G_{2^jn}}{2^{j+1}n}
=\frac{\widetilde a_{2^Jn}}{2^Jn}-\frac{\widetilde a_n}n,
\tag{C28.21}
\]
then by taking the limit.

For every \(n\le N_0/2\), both \(\widetilde a_n\) and \(\widetilde G_n\) are zero, yet the limiting rate equals \(r\). Since \(N_0\) is arbitrary, a finite plateau, superadditivity, dimension bounds, constant deletion bounds and even zero fusion cost do not by themselves exclude delayed macroscopic gains. Any proof specific to the actual \(K_n\) must add an operator/information constraint that this scalar model lacks.

Likewise, a candidate per-scale **upper cost** \(e_N=N/\log(e+N)\) is \(o(N)\), but
\[
\sum_{j\ge0}\frac{e_{2^jn}}{2^{j+1}n}
=\frac12\sum_{j\ge0}\frac1{\log(e+2^jn)}=\infty.
\tag{C28.22}
\]
Thus a merely sublinear cost is not the same as a normalized dyadically summable certificate. This example concerns a proposed majorant, not the actual \(G\), whose exact total tail is finite.

## C28.5 What a valid global certificate must supply

The established identity remains
\[
R(p)-a_n(p)/n=T_f(n,p)+T_G(n,p).
\tag{C28.23}
\]
There are two legitimate closure routes.

**Route I.** A new actual-channel comparison supplies upper quantities \(e_N\) satisfying \(G_N\le e_N\), together with a proved, computable sum \(\sum_{j\ge0}e_{2^jn}/(2^{j+1}n)\le\epsilon_G(n)\to0\). A direct aggregate proof can replace the separate majorants; it must still remain uniform over the optimizing roots and have an independently computable budget.

**Route II.** A direct all-input converse proves \(a_N\le NU(p)+o(N)\) with an explicit uniform remainder. This yields \(R\le U\) without computing the shape of \(G\). If any certified global \(U\) is available, the nonnegative identity automatically gives
\[
0\le T_G(n,p)\le U(p)-a_n(p)/n.
\tag{C28.24}
\]
This is useful only as far as \(U\) is close to the achievable rate; an existing nonmatching global bound does not become a vanishing-tail theorem merely by this rewrite.

Neither recent strong-converse statements nor a converging hierarchy for each fixed block eliminates this logical requirement. For example, Cheng--Tomamichel arXiv:2609.08998 proves its proposed exponential converse using the **regularized** sandwiched-Rényi quantity \(Q_\alpha\), with \(Q_\alpha\to Q\). The displayed finite-block quantities satisfy the lower direction \(Q_\alpha^{(1)}(\mathcal N^{\otimes n})/n\le Q_\alpha\); substituting them for \(Q_\alpha\) on the right of the Arimoto exponent is not justified. Their support-restoration technique is valuable, but their theorem is not an effective finite-block converse for this \(a_n\).

## C28.A Optional transfer lemma: restore actual physical channel images locally

This is an auxiliary robustness tool, not a new \(G_n\) bound. Its mechanism follows the local restoration/telescoping method of Cheng--Tomamichel and Leung--Smith; the present signed score version is proved explicitly below.

Let \(U_i:A_i\to B_iE_i\) be fixed finite-dimensional isometries and \(P_i=U_iU_i^\dagger\). For an arbitrary state \(\omega\) on \(B^nE^n\), set
\[
\epsilon_i=\operatorname{Tr}[(I-P_i)\omega],
\quad\delta_i=\sqrt{2\epsilon_i-\epsilon_i^2}\in[0,1].
\tag{C28.A1}
\]
Choose any \(\eta_i\) supported on \(P_i\), and define the local CPTP map
\[
\mathcal R_i(X)=P_iXP_i+\operatorname{Tr}[(I-P_i)X]\eta_i.
\tag{C28.A2}
\]
Successively applying these maps produces \(\omega^{(n)}\) supported on \(\bigotimes_i\operatorname{im}U_i\), so \(\omega^{(n)}=(\bigotimes_iU_i)\rho(\bigotimes_iU_i)^\dagger\) for a genuine normalized input \(\rho\). Earlier restorations act on other tensor factors and leave the \(i\)-th violation unchanged. For any purification before step \(i\), the Kraus operator \(P_i\) contributes at least \((1-\epsilon_i)^2\) to its overlap fidelity with the state after restoration; all other Kraus contributions are nonnegative. Fuchs--van de Graaf gives
\[
\tfrac12\|\omega^{(i)}-\omega^{(i-1)}\|_1
\le\sqrt{1-(1-\epsilon_i)^2}=\delta_i.
\tag{C28.A3}
\]
All untouched marginals coincide at each step, even with an arbitrary additional reference.

Put \(g(x)=(1+x)h_2(x/(1+x))\) and \(f_d(x)=2x\log_2d+g(x)\). Winter's conditional-entropy continuity bound, with dimension only of the changed local factor, gives for
\[
\mathsf T(\omega)=2S(B^n)_\omega-2S(E^n)_\omega-S(B^nE^n)_\omega
\]
the estimate
\[
\boxed{
\left|\mathsf T(\omega)-t_{F_1\otimes\cdots\otimes F_n}(\rho)\right|
\le\sum_i\left[2f_{\dim B_i}(\delta_i)
+2f_{\dim E_i}(\delta_i)+f_{\dim B_i\dim E_i}(\delta_i)\right].
}
\tag{C28.A4}
\]
For example,
\[
S(B^n)_{\omega^{(i)}}-S(B^n)_{\omega^{(i-1)}}
=S(B_i|B_{-i})_{\omega^{(i)}}-S(B_i|B_{-i})_{\omega^{(i-1)}},
\tag{C28.A5}
\]
because \(B_{-i}\) is unchanged. The same argument applies to \(E_i\), and to \(B_iE_i\) conditioned on all remaining pairs. Triangle inequality and summation prove (C28.A4). For the true single-qubit Pauli isometry, \(\dim B_i=2,\dim E_i=4\), giving \(\sum_i[18\delta_i+5g(\delta_i)]\).

**Important domain limitation.** Product Stinespring-image support restores an arbitrary physical input. It does **not** restore its global singlet property. To upper-bound \(a_n\), one must additionally verify global singlet support or supply a separately paid singlet comparison. Nor does a small local image defect imply a simple optimizing quantum boundary. This transfer lemma is to be used only when a concrete approximate certificate produces the required defects.

## Final status of Agent C

- Actual all-block mathematical result: (C28.17) excludes a vanishing whole-channel degradability defect as a shortcut.
- General inference result: (C28.19)--(C28.22) exclude extracting a tail from the existing scalar reductions and finite plateaus alone.
- Optional tool: (C28.A4) supplies robust local image restoration for the signed score; no invented capacity certificate is asserted.
- Full actual \(G_n\) tail, matching global converse, and a new optimized operational rate remain unproved by this branch.
