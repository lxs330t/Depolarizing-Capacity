# C28 interface: explicit local improvement excludes uncompetitive correlated backgrounds

Date: 2026-10-24. Entropies are in bits. This note connects the actual joint score to **explicit external local reoptimization**. It proves a finite comparison theorem, not an all-input vanishing \(G_n\) bound. The hard-parity example is a calibration, rather than the theorem's hypothesis.

## C28.I.1 Objects and a legal local improvement

Fix an even physical module length \(m\), actual noise parameter \(0<p<1/4\), and the whole singlet channel \(F=K_{m,p}\). Let \(\alpha\) be any legal module input and put \(v=t_F(\alpha)\). No optimality of \(\alpha\) is assumed.

Suppose an explicitly given state \(\sigma\) on \(A_m^{\otimes r}\), for a fixed integer \(r\ge1\), has a certified improvement
\[
t_{F^{\otimes r}}(\sigma)\ge rv+\gamma,\qquad\gamma>0.
\tag{C28.I1}
\]
The full \(A_{rm}\) space contains this domain; no equality of the domains is asserted. For any \(k\ge r\), write \(q_k=\lfloor k/r\rfloor\) and \(s_k=k-rq_k\). The product input
\[
\zeta_k=\sigma^{\otimes q_k}\otimes\alpha^{\otimes s_k}
\tag{C28.I2}
\]
is physically legal on \(A_m^{\otimes k}\subseteq A_{km}\). All qubits accept their original actual noise. Entropy additivity for these independent tensor factors gives
\[
\boxed{a_{km}\ge t_{K_{km}}(\zeta_k)\ge kv+q_k\gamma.}
\tag{C28.I3}
\]
This is a finite, known local credit obtained from the supplied \(\sigma\). It contains no unknown capacity, unknown tail, or assumption on the optimizer's spectrum.

## C28.I.2 General comparison theorem

Let \(\tau\) be any joint input on the **whole** \(A_{km}\otimes A_{km}\). It need not belong to the repeated-module subspace used for the comparison input \(\zeta_k\). Write
\[
t_i=t_{K_{km}}(\tau_i),\qquad
c=I(A_1:A_2)_\tau,
\]
and let \(B_1B_2E_1E_2\) be the two true independent physical Stinespring outputs. The complete reference is used when defining each local or joint score. The verified score identity is
\[
\begin{aligned}
g_{km}(\tau)
&=t_{K_{km}\otimes K_{km}}(\tau)-2a_{km}\\
&=c+2I(E_1:E_2)-2I(B_1:B_2)
  -[a_{km}-t_1]-[a_{km}-t_2].
\end{aligned}
\tag{C28.I4}
\]
Insert the explicit lower bound (C28.I3), without replacing any marginal by \(\alpha^{\otimes k}\):
\[
\boxed{
\begin{aligned}
g_{km}(\tau)\le{}&c+2I(E_1:E_2)-2I(B_1:B_2)
 -2q_k\gamma\\
&+(t_1-kv)+(t_2-kv).
\end{aligned}}
\tag{C28.I5}
\]
This is the stronger signed same-input form.

Both environment outputs are local channels on their respective input blocks, so mutual-information data processing gives \(I(E_1:E_2)\le c\). Also \(I(B_1:B_2)\ge0\). Thus, if
\[
t_i\le kv+e_i,
\tag{C28.I6}
\]
then
\[
\boxed{
g_{km}(\tau)\le3c-2\lfloor k/r\rfloor\gamma+e_1+e_2.
}
\tag{C28.I7}
\]
The \(e_i\) need not be nonnegative if the displayed score estimates themselves permit negative values. Using their positive parts is a weaker valid alternative.

**Consequence.** For any sequence \(\tau^{(k)}\) in the whole two-block domain satisfying \(c(\tau^{(k)})=o(k)\) and \(e_1(k)+e_2(k)=o(k)\),
\[
\limsup_{k\to\infty}\frac{g_{km}(\tau^{(k)})}{k}
\le-\frac{2\gamma}{r}<0.
\tag{C28.I8}
\]
In particular these states eventually give strictly negative net gain against the actual full local optimum, even though their raw interaction \(c+2I_E-2I_B\) can be positive. The physical length is \(n=km\); divide by \(m\) to express (C28.I8) per physical qubit.

Equivalently, any full-domain state with \(g_{km}(\tau)\ge-\varepsilon\) must satisfy the entirely finite necessary condition
\[
\boxed{
3c+(t_1-kv)+(t_2-kv)
\ge2\lfloor k/r\rfloor\gamma-\varepsilon.
}
\tag{C28.I9}
\]
Thus an actual profitable candidate must either carry enough macroscopic input correlation, or already improve its marginal scores beyond the repeated background, or both. Neither option is assumed impossible. This is the precise role of external reoptimization: a previously found legal improvement can be copied within each comparison block and must be paid before a raw correlated gain counts toward \(G\).

**Scope and remaining difficulty.** The inequality is full-domain, but its useful exclusion applies to a broad class once marginal upper estimates are available. Actual maximizers may have \(c=\Theta(k)\), or improve their marginals beyond the reference background by \(\Theta(k)\). Neither possibility is controlled here. The factor 3 is a universal inexpensive estimate; the signed form (C28.I5) should be retained whenever actual information is available. For lengths \(n\) not divisible by \(m\), take \(k=\lfloor n/m\rfloor\) and append the remaining even number of physical spins as fixed pure singlet pairs in the comparator; their actual noisy score is zero. The same finite inequality holds with \(a_n,t_{K_n}\) in place of \(a_{km},t_{K_{km}}\).

## C28.I.3 Hard parity as an explicit calibration

Take any fixed mixed legal \(\alpha\), and choose a spectral involution \(Z\) on its support, with \([Z,\alpha]=0\), \(Z^2=P_{\operatorname{supp}\alpha}\), and \(z=\operatorname{Tr}\alpha Z\in(-1,1)\). Put \(r_0=|z|\). For an even \(k\), define the physical two-large-block state
\[
\tau^{(k)}=
\frac{\alpha^{\otimes2k}+(\alpha Z)^{\otimes2k}}{1+z^{2k}}.
\tag{C28.I10}
\]
Each large block contains \(k\) physical modules. Let
\[
\alpha_{k,\pm}=\frac{\alpha^{\otimes k}\pm(\alpha Z)^{\otimes k}}{1\pm z^k},
\quad
w_{k,\pm}=\frac{(1\pm z^k)^2}{2(1+z^{2k})}.
\tag{C28.I11}
\]
The two \(\alpha_{k,\pm}\) have orthogonal support and
\[
\tau^{(k)}=\sum_{u=\pm}w_{k,u}\alpha_{k,u}\otimes\alpha_{k,u}.
\tag{C28.I12}
\]
Consequently the input mutual information is exactly a single shared classical bit entropy:
\[
\boxed{c(\tau^{(k)})=h_2(w_{k,+})\le1.}
\tag{C28.I13}
\]

The large-block marginal is generally not \(\alpha^{\otimes k}\). Explicitly,
\[
\tau^{(k)}_1-\alpha^{\otimes k}
=\frac{z^k[(\alpha Z)^{\otimes k}-z^k\alpha^{\otimes k}]}{1+z^{2k}}.
\tag{C28.I14}
\]
Since \(\|\alpha Z\|_1=1\), the half trace distance is bounded by
\[
\frac12\|\tau^{(k)}_1-\alpha^{\otimes k}\|_1
\le\frac{r_0^k(1+r_0^k)}{2(1+r_0^{2k})}\le r_0^k.
\tag{C28.I15}
\]
For \(r_0^k\le1/2\), entropy continuity on the actual input, Bob, and full Pauli-environment dimensions \(2^{mk},2^{mk},4^{mk}\), respectively, yields
\[
\boxed{
|t_{K_{km}}(\tau_i^{(k)})-kv|
\le e_k:=7mk\,r_0^k+5h_2(r_0^k).
}
\tag{C28.I16}
\]
The input dimension can be reduced to \(d_m^k\), but this rougher physical bound suffices. Every state difference is contracted by the actual channels; no logarithmic spectral floor is needed.

The existing Round 21 theorem provides an explicit even \(r\) and a legal hard-parity module input \(\sigma\) such that
\[
t_{F^{\otimes r}}(\sigma)>rv+\frac12.
\tag{C28.I17}
\]
For a self-contained computable choice, define
\[
c_m=(4p/3)^m,
\quad q_0=1-c_m(1-r_0^2)<1,
\]
and choose an even \(r\ge2\) for which
\[
\log_2(1+r_0^r)+2\log_2(1+q_0^r)
+14mr\,r_0^{r-1}<\frac12.
\tag{C28.I18}
\]
Such an \(r\) exists because all three terms vanish. Round 21 B21.49, B21.65--66 imply (C28.I17): the Bob chi-square term is bounded by \(q_0^r\), the moving-marginal gradient term by \(14mr r_0^{r-1}\), and the environmental relative entropy is nonnegative. This use of Round 21 retains the full moving marginal, rather than assuming \(\alpha\) is an exact optimizer.

Apply (C28.I7) with \(\gamma=1/2\), \(c\le1\), and \(e_1=e_2=e_k\):
\[
\boxed{
g_{km}(\tau^{(k)})
\le3-\lfloor k/r\rfloor+2e_k.
}
\tag{C28.I19}
\]
Thus these positive raw parity interactions are eventually rejected by actual full local reoptimization. A finite cutoff can be obtained by choosing an even \(K\ge4r\) with \(r_0^K\le1/2\), \(e_K\le1/4\), and \(K\ge r_0/(1-r_0)\). Then \(e_k\) is nonincreasing for \(k\ge K\), and all even \(k\ge K\) satisfy \(g_{km}(\tau^{(k)})\le-1/2\).

This cutoff is uniform over a fixed module length and a compact noise interval \(p\in[p_-,p_+]\) if the selected spectral partitions obey \(|z|\le r_*<1\). One replaces \(r_0\) by \(r_*\) and \(c_m\) by \((4p_-/3)^m\). A bound \(\lambda_{\max}(\alpha)\le1-\delta_*\), together with the greedy balanced spectral partition already used in Round 21, gives \(|z|\le1-\delta_*\). No uniformity is claimed if the module itself grows with the final block or \(\alpha\) approaches a pure state without a bound.

## C28.I.4 Relation to the actual bath extraction results

Agent A's actual heralded effect-lifting theorem constructs an environment record whose input-information curvature equals \(s[c-I(A_1'J:A_2)]\), and whose full leakage-price curvature is at least twice that amount. Agent D's bounded-support stopping calculation applies this to the parity bit and extracts its entire asymptotic residual leakage curvature at bounded expected physical cost for fixed modules.

Those results and (C28.I19) answer different parts of the same question. The actual bath construction identifies an observable physical mechanism for the parity correlation; the explicit comparator theorem shows why a fixed repeated background cannot continue to compete with the externally reoptimized full local blocks. The latter conclusion does not require replacing the full \(G\) optimization by this family.

Do **not** infer from a bounded-price cut alone that the branch regret is extensive or that arbitrary \(G\) is paid. Round 27's \(u_j\le a_n+C_k\) is an upper bound; it does not give the converse \(u_j\ge a_n-C_k\) for each branch. The explicit tiled comparator supplies the credit directly and avoids this unsupported reverse inference.

## C28.I.5 Which direct converse certificates survive the degradable-score obstruction?

Agent B exhibits a degradable erasure channel with \(a(F)=a(F^{\otimes2})=0\) but \(a(F^{\otimes3})>0\), where \(a\) denotes the present \(t=2I_c-S\) maximum. Therefore **degradability does not single-letterize this score**. A direct upper certificate must not use the implication \(a(F^{\otimes n})=na(F)\).

The ordinary coherent-information converse is nevertheless valid. For every channel and every input,
\[
t_F(\rho)=I_c(F,\rho)-I(R:E)\le I_c(F,\rho).
\tag{C28.I20}
\]
If \(F\) is degradable, its two-block true environment is a local processing of Bob's output. Hence
\[
\begin{aligned}
I_c(F^{\otimes2},\rho_{12})
&=I_c(F,\rho_1)+I_c(F,\rho_2)
-I(B_1:B_2)+I(E_1:E_2)\\
&\le I_c(F,\rho_1)+I_c(F,\rho_2).
\end{aligned}
\tag{C28.I21}
\]
Induction yields \(\max I_c(F^{\otimes n})=n\max I_c(F)=nQ(F)\), so
\[
\boxed{\max_\rho t_{F^{\otimes n}}(\rho)\le nQ(F).}
\tag{C28.I22}
\]
The negative input entropy term that spoils \(t\)-additivity is absent from (C28.I21).

For a physical depolarizing-channel extension \(\widehat{\mathcal N}_p\) whose Bob output includes a helpful flag, discarding the flag produces \(\mathcal N_p\). Bob data processing and (C28.I20) give, for every actual singlet input,
\[
t_{K_{n,p}}(\rho)
\le I_c(\mathcal N_p^{\otimes n},V_n\rho V_n^\dagger)
\le I_c(\widehat{\mathcal N}_p^{\otimes n},V_n\rho V_n^\dagger).
\tag{C28.I23}
\]
If the extension is exactly degradable, (C28.I22) bounds this by \(nQ(\widehat{\mathcal N}_p)\). If a certified approximate-degradability converse gives \(Q(\widehat{\mathcal N}_p)\le U(p)\), regularization implies \(\max I_c(\widehat{\mathcal N}_p^{\otimes n})\le nU(p)\) for every \(n\). In either case \(R(p)\le U(p)\) is valid. No maximum of the extension's \(t\) score is substituted for its coherent information.

This explains exactly which standard direct upper route remains sound. It does not prove that the optimized extension family converges to the true rate; an explicit matching construction or a new vanishing gap is still required.

## C28.I.6 Input information and rank impose necessary costs on heralded tasks

For Agent A's actual heralded input-instrument implementation, let \(H\) denote its complete actual record, with state-independent success probability \(s\). Its exact identity is \(I(R:H)_\alpha=s\mathcal J_M(\alpha)\). Since \(H\) is obtained from the true environment by a physical measurement,
\[
\boxed{s\mathcal J_M(\alpha)\le I(R:E)_\alpha=\ell_K(\alpha).}
\tag{C28.I24}
\]
For an efficient complete rank-one POVM, every successful posterior input is pure, so \(\mathcal J_M(\alpha)=S(\alpha)\) for **every** input, not just a flat one. Hence
\[
\boxed{s_M(K)\le\inf_{\alpha:S(\alpha)>0}\frac{\ell_K(\alpha)}{S(\alpha)}.}
\tag{C28.I25}
\]
A fixed heralded task coefficient is input independent, which is why all input tests can be used to upper-bound it. Full quantum recovery gives the stronger corresponding factor \(s\,2S(\alpha)\le\ell_K(\alpha)\); measurement simulation only needs classical outcome information and must not be identified with full recovery.

For an explicitly assumed sequence with \(\ell_K(\alpha_n)=o(n)\) and \(S(\alpha_n)\ge qn\), \(q>0\), (C28.I25) implies \(s_M(K_n)\to0\). Reliable positive-rate code states satisfy these assumptions. Alternatively, with the inherited \(R=Q(\mathcal N_p)=\lim a_n/n\), a sequence satisfying \(t_K(\alpha_n)\ge a_n-e_n\), \(e_n=o(n)\), obeys
\[
\ell_K(\alpha_n)=I_c(K_n,\alpha_n)-t_K(\alpha_n)
\le nR-a_n+e_n=o(n),
\quad S(\alpha_n)=nR+o(n).
\tag{C28.I26}
\]
This second argument is qualitative, because it uses the unknown convergence gap \(nR-a_n\). It does not supply a tail exponent.

There is also a finite external-optimality constraint for an implementation supported on \(k\) actual physical sites. Suppose all successful input effects have rank at most \(r\), and the total failure effect is \((1-s)I\). Then successful canonical branch input faces have dimension at most \(r\), so \(u_j\le\log_2r\), while Round 27 gives \(u_f\le a_n+C_k\) for the entire failure face. At an exact maximizing input the actual price identity gives
\[
\begin{aligned}
a_n
&=\sum_hq_h t_{F_h}(\eta_h)-\mathcal P(\alpha_n)\\
&\le s\log_2r+(1-s)(a_n+C_k).
\end{aligned}
\tag{C28.I27}
\]
Thus
\[
\boxed{s(a_n-\log_2r)\le(1-s)C_k.}
\tag{C28.I28}
\]
If a certified local lower value \(L_n>\log_2r\) is available, then
\[
\boxed{s\le\frac{C_k}{L_n-\log_2r+C_k}.}
\tag{C28.I29}
\]
In particular, a full rank-one logical measurement obeys \(s\le C_k/(a_n+C_k)\) when \(a_n>0\). This is a computable obstruction using a supplied positive-score comparator, without estimating the unknown capacity or leakage convergence. It does not obstruct constant-success coarse measurements with exponentially large posterior faces, such as a physical pair's singlet/triplet test. No claim is made that a full rank-one task has a local implementation in the first place.
