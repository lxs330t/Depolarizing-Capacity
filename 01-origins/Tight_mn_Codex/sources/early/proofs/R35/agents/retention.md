# Round35 C — reference-information retention

Date: 2026-10-26. This record contains the early checkpoint, final proofs and scope audit. I have read COMMON.md, Historical_Tools_Audit.md, and the relevant Round34 report sections. All systems, actual Pauli weights, full singlet multiplicity and a common output G are retained.

**Final stop rule:** the canonical common-channel half-mixture is dominated by an exact construction retaining the full actual bath in one flagged branch; see C35.4a. Its spin-label entropy bound is a correct secondary calculation, not a new upper-bound improvement. The useful general-(n) family result is the coherent-flag Pauli-information ledger and the factor-width obstruction in C35.5. No vanishing normalized target gap is claimed.

## Early checkpoint

No new vanishing normalized gap has yet been established. Broad primary-source checks have begun in three directions: quantum information bottleneck/source coding (Datta–Hirche–Winter, arXiv:1810.03644; Salek et al., arXiv:1704.02903), broadcasting/quantumness (Piani–Horodecki–Horodecki, arXiv:0707.0848; Piani et al., arXiv:0901.1280), and degradable channel extensions (Smith–Smolin, arXiv:0712.2471; Kianvash–Fanizza–Giovannetti, arXiv:2008.02461). Full theorem scopes, rather than abstracts alone, are being checked.

The quantum information bottleneck operational theorem controls compression with entanglement assistance/quantum side information. Its feasible test channels do not include the essential requirement that the *composite actual residual channel* be antidegradable; it does not by itself construct an admissible (chi,Theta) pair. Likewise, no-local-broadcasting preserves an original state by a local map and is stronger/different from the existence of a two-output extension of a compressed marginal. Neither supplies an entropy-retention rate without a new construction.

For a candidate actual tau=(id_R tensor Lambda)Omega_RE and its symmetric target tau', the immediate retention task remains to certify I(R:G)_tau' >= log d - Ic(K,omega) - zeta. I will evaluate candidates supplied by A/B and separately seek intrinsic all-n entropy laws. The identity U-Ic(K,omega)=h_pi-[Ic(K,omega)-Ic(K,pi)] will be used only as an exact budget, not described as progress toward its unknown leading term.

## C35.1. Primary-source scope audit

The following checks used the primary papers and their theorem statements. This is a targeted literature search, not an exhaustive literature claim.

1. Datta–Hirche–Winter, *Convexity and Operational Interpretation of the Quantum Information Bottleneck Function*, https://arxiv.org/pdf/1810.03644 (v3, 2019), Theorems 1–2 and Appendix. The bottleneck minimizes `I(YR:W)` subject to a lower constraint on `I(Y:W)` over arbitrary test channels `X->W`. Theorem 1 proves convexity by copied classical flags. Theorem 2 connects it to an entanglement-assisted helper/source-coding task, with a decoder and quantum communication. Its achievability uses state splitting and FQSW. None of these constraints requires a test channel, or a composite channel with the actual bath, to be antidegradable. Its output-dimension issue is explicitly left open in the conclusion. Applying its compression theorem does not produce our missing global Theta.
2. Salek–Cadamuro–Kammerlander–Wiesner, *Quantum Rate-Distortion Coding of Relevant Information*, https://arxiv.org/pdf/1704.02903 (2018/2019). The relevant-information distortion is formulated through mutual information. The operational scheme has entanglement assistance and classical communication; the original convexity conjecture is supplied by the preceding paper. These are different resource assumptions from an admissible output extension of the fixed actual K_n.
3. Piani–Horodecki–Horodecki, *No-local-broadcasting theorem for quantum correlations*, https://arxiv.org/pdf/0707.0848, Theorems 2–4. The local-broadcasting hypotheses include generation by local maps and preservation of the original mutual information. They cannot be substituted for existence of a two-output extension of a *compressed* marginal. In particular, our Theta need not arise from a channel acting on the actual E; requiring this would add a joint compatibility constraint.
4. Piani–Christandl–Mora–Horodecki, *Broadcast copies reveal the quantumness of correlations*, https://arxiv.org/pdf/0901.1280, Theorems 1–4. Its n-copy broadcast mutual information duplicates the whole bipartite marginal across n pairs; its asymptotic variable is the number of broadcast copies. This is not our blocklength n and not two-extendibility of G with one shared reference R. In particular, its many-copy entanglement lower bounds cannot be inserted as a two-copy constraint here.
5. Smith–Smolin, *Additive extensions of a quantum channel*, https://arxiv.org/pdf/0712.2471, Definition 1, Theorem 3 and Lemma 4. Degradable extensions upper-bound both full quantum and private capacity, and flagged mixtures of degradable channels are one sufficient construction. The paper does not assert convergence of arbitrary-block flagged extensions to Q. Kianvash–Fanizza–Giovannetti, https://arxiv.org/pdf/2008.02461, Proposition 3.1 and Section 5, gives more general sufficient conditions with nonorthogonal flags; the larger-block discussion is not a convergence theorem.
6. Dutta–Faulkner, *A canonical purification for the entanglement wedge cross-section*, https://arxiv.org/pdf/1905.00577, Section 2, equations (2.9)–(2.17), gives the canonical purification and the elementary bounds `I(A:B)<=S_ref(A:B)<=2 min(S(A),S(B))`. Hayden–Parrikar–Sorce, https://arxiv.org/pdf/2107.00009, identifies the Markov gap with conditional mutual information, but its positive geometric lower bounds have holographic assumptions absent here. Hayden–Lemm–Sorce, *Reflected entropy is not a correlation measure*, https://arxiv.org/html/2302.10208v2, gives explicit partial-trace counterexamples. Consequently no monotonicity-based singlet/product reflected-entropy sandwich is available.

## C35.2. Canonical/Petz candidate: exact retention budget

Fix the actual normalized Choi state J_RB, with J_R=pi_R=I_R/d, and define its normalized canonical purification by vectorization:

\[
|\Psi\rangle_{RBR'B'}=|\sqrt{J_{RB}}\rangle,
\qquad
\tau^{\rm can}_{RR'}=\operatorname{Tr}_{BB'}\Psi.
\]

This is A's actual polar/Petz residual; its actual chi is `Tr_B' Psi`. Put

\[
S_{\rm ref}(R:B)_J:=S(RR')_\Psi,
\quad U_{\rm can}:=S(R|R')_{\tau^{\rm can}},
\quad \alpha_n:=c_n-I_c(K_n,\pi_n).
\]

The reflected marginal is J_R^T=pi_R, so

\[
\boxed{U_{\rm can}=S_{\rm ref}(R:B)_J-\log d.}
\tag{C35.1}
\]

For any legal input omega,

\[
\boxed{
U_{\rm can}-I_c(K_n,\omega)
=H_{\rm can}-[I_c(K_n,\omega)-I_c(K_n,\pi_n)],
\quad
H_{\rm can}:=S_{\rm ref}(R:B)_J-I(R:B)_J.
}
\tag{C35.2}
\]

The Markov-gap term has the exact expression

\[
H_{\rm can}=I(R:B'|R')_\Psi\ge0.
\tag{C35.3}
\]

Indeed, expanding the CMI and using purity gives

\[
\begin{aligned}
I(R:B'|R')
&=S(RR')+S(R'B')-S(R')-S(RR'B')\\
&=S_{\rm ref}+S(RB)-\log d-S(B)
=S_{\rm ref}-I(R:B).
\end{aligned}
\]

Thus `U_can-c_n=H_can-alpha_n`. This identity does not certify antidegradability of the actual canonical residual and does not control its leading entropy. In particular, a small/large Markov gap by itself is not the target comparison with c_n.

There is an exact sector entropy decomposition which preserves common G and every multiplicity. Write the inherited actual source decomposition as

\[
J_{RB}=\bigoplus_j q_j\,\pi_{V_j}\otimes J^{(j)}_{R M_j},
\qquad J^{(j)}_R=\pi_R.
\]

The square root can be taken separately across these already orthogonal Bob blocks. Let tau_j on R R' be the canonical reflected marginal of `J^(j)`. The canonical purification of `pi_Vj` is a pure carrier state, and tracing B B' kills all different-j terms. Therefore

\[
\tau^{\rm can}_{RR'}=\sum_jq_j\tau_j,
\qquad (\tau_j)_R=(\tau_j)_{R'}=\pi_R.
\]

Writing `chi_ref:=S(sum q_j tau_j)-sum q_j S(tau_j)`,

\[
\boxed{
U_{\rm can}
=\sum_jq_j\{S_{\rm ref}(R:M_j)_{J^{(j)}}-\log d\}
+\chi_{\rm ref},
\quad 0\le\chi_{\rm ref}\le H(q)\le\log(n/2+1).
}
\tag{C35.4}
\]

This shows precisely that the leading uncertainty is in the full multiplicity canonical roots. It neither makes a branch antidegradable nor supplies a sectorwise Theta. It also does not commute the square root with the original singlet compression.

## C35.3. Exact mixture entropy and B's shrink family

For any states tau_1,tau_0 with the same R marginal pi_R, define

\[
\tau_t=t\tau_1+(1-t)\tau_0,
\quad
\sigma_{RGX}=t\tau_1\otimes|1\rangle\langle1|
+(1-t)\tau_0\otimes|0\rangle\langle0|.
\]

The chain rule gives the exact, dimension-free ledger

\[
\boxed{
S(R|G)_{\tau_t}
=tS(R|G)_{\tau_1}+(1-t)S(R|G)_{\tau_0}
+I(R:X|G)_\sigma,
\quad 0\le I(R:X|G)\le H(X|G)\le h_2(t).
}
\tag{C35.5}
\]

The first inequality is SSA. The upper bound uses `I(R:X|G)=H(X|G)-H(X|RG)` and nonnegativity of conditional entropy of a classical register. All dependence on the quantum output dimension is absent.

For B's exact correlated-noise shrink, `tau_1=tau_can` and `tau_0=pi_R tensor gamma_G`. Set `ell_pi=log d-Ic(K_n,pi_n)`. Then

\[
\boxed{
S(R|G)_{\tau_t}-c_n
=tH_{\rm can}+(1-t)\ell_\pi-\alpha_n+I(R:X|G)_\sigma.
}
\tag{C35.6}
\]

This applies to B's `t=(1+alpha_sim)/2` when the required actual relation `D K_n=alpha_sim T_n+(1-alpha_sim) R_gamma` is proved. It does not estimate `alpha_sim`.

The shrink cannot improve the canonical entropy: conditional-entropy concavity gives

\[
S(R|G)_{\tau_t}\ge tU_{\rm can}+(1-t)\log d\ge U_{\rm can},
\tag{C35.7}
\]

because `U_can<=S(R)=log d`. This is a structural limitation of this repair: it can buy exact feasibility, but cannot rescue an already excessive canonical objective.

The same ledger sharpens the exactification mixture in COMMON.md from the coarse overhead `r log d+h2(r)` to the actual information removed:

\[
S(R|G)_{(1-r)\tau'+r\pi\gamma}-S(R|G)_{\tau'}
=rI(R:G)_{\tau'}+I(R:X|G)
\le rI(R:G)_{\tau'}+h_2(r).
\tag{C35.8}
\]

No small r is asserted without B's actual lifting proof.

## C35.4. Exact common-channel midpoint: a much smaller label cost

Suppose a common channel has exact representations

\[
L_0=D K_n=\Lambda_0\mathcal E_n,
\]

and let an arbitrary actual bath residual T have actual chi_T. Applying D to the B leg gives a joint state with marginals tau_T and tau_0. Its swap average is a symmetric extension of

\[
\tau_{\rm mid}=\tfrac12(\tau_T+\tau_0).
\]

The residual is also actual, through the bath map `(Lambda_T+Lambda_0)/2`. This gives an exact feasible pair, even if T itself is not antidegradable. This feasibility mechanism is supplied by A/B/root; the following is its entropy evaluation.

Take T to be the canonical residual, embed its output A_n into the physical n-qubit singlet subspace G by V_n, and take L_0 to be the physical product cloner residual with shrink

\[
\mu(p)=\frac{2p}{3}+2\sqrt{\frac{p(1-p)}3},
\quad 0<\mu<2/3,
\quad s(p)=\tfrac34[1-\mu(p)].
\]

Thus `L_0=N_s(p)^tensor n Ad_Vn`. Its Bob representation uses the additional depolarizing factor `mu/lambda<=1`. Its bath representation is the physical single-site polar/cloner map applied to every actual bath site. These are actual common-channel identities, not a claim that the actual collective canonical root factors.

Let `q_0=q_0(n,mu)` be the exact spin-zero output probability of L_0. The canonical output has spin zero with probability one. In the mixture state from (C35.5), measuring the output spin gives

\[
\Pr(J=0)=\tfrac12(1+q_0),
\quad
\Pr(X=0|J=0)=\frac{q_0}{1+q_0},
\quad
H(X|J>0)=0.
\]

Since output measurement loses conditioning information,

\[
\boxed{
0\le I(R:X|G)\le H(X|G)\le H(X|J)
=\epsilon_n:=\frac{1+q_0}{2}\,h_2\!\left(\frac{q_0}{1+q_0}\right).
}
\tag{C35.9}
\]

Consequently, writing `U_0=S(R|G)_tau0`,

\[
\boxed{
\tfrac12(U_{\rm can}+U_0)
\le U_{\rm mid}
\le\tfrac12(U_{\rm can}+U_0)+\epsilon_n.
}
\tag{C35.10}
\]

This beats a one-bit mixture penalty in an effective absolute sense. To make its asymptotic scope explicit, set `m=n/2` and `v=1-mu^2>=5/9`. The inherited exact spin law gives the elementary integral

\[
q_0=\frac1{2\pi}\int_{-\pi}^{\pi}
(1-\cos\theta)[1-v\sin^2(\theta/2)]^m\,d\theta.
\]

Use `1-cos theta<=theta^2/2`, `sin(|theta|/2)>=|theta|/pi` on this interval, and `1-x<=e^{-x}`. Extending the nonnegative Gaussian integral to the real line yields

\[
\boxed{
q_0\le\min\left\{1,\frac{\pi^{5/2}}{8[m(1-\mu^2)]^{3/2}}\right\}.
}
\tag{C35.11}
\]

Hence `epsilon_n=O(n^{-3/2} log n)` uniformly over the present p interval. This exponent is derived for this specific label ambiguity; it is not guessed for an exactification defect, and the underlying spin law is inherited.

For completeness the physical product cloner has one-site conditional entropy

\[
u_0(p)=h_4(s(p))-1.
\]

Its degradable complementary extension is covariant, so the complete-singlet input restriction changes this value by a controlled amount. With `kappa_n=n-log d_n`, exact relative-entropy expansion and degrading-map DPI give

\[
nu_0(p)-\kappa_n\le U_0\le nu_0(p),
\quad
0\le\kappa_n\le\log[(n+1)(n/2+1)].
\tag{C35.12}
\]

To verify (C35.12), at the full physical maximally mixed input all Pauli complementary diagonals are fixed. Covariance and irreducibility of the physical Pauli representation make the pullbacks `M^dagger(log M(pi_b))` and `L_0^dagger(log L_0(pi_b))` scalar on the input; the output logarithms themselves need not be scalar. The difference of coherent information from the singlet prior is therefore `D(M rho||M pi_b)-D(L_0 rho||L_0 pi_b)`. It lies between zero and `D(rho||pi_b)=kappa_n`, because M is degradable and both maps are CPTP. No multiplicity is discarded.

Combining,

\[
\boxed{
\left|U_{\rm mid}-\tfrac12\{U_{\rm can}+nu_0(p)\}\right|
\le\tfrac12\kappa_n+\epsilon_n.
}
\tag{C35.13}
\]

Thus any normalized improvement of the unknown canonical entropy over the physical product baseline survives with exactly half its coefficient. Conversely, if `U_mid-c_n=o(n)`, one necessarily needs

\[
U_{\rm can}=2c_n-nu_0(p)+o(n).
\tag{C35.14}
\]

It is not sufficient merely to show `U_can-c_n=o(n)` unless the product baseline already matches c_n. No proof of (C35.14), or any other useful leading bound for the actual canonical entropy, was obtained.

## C35.4a. Stop rule: the full-bath flagged bridge dominates every processed midpoint

B subsequently identified an exact dominating construction. This changes the research priority: the canonical midpoint need not have its leading reflected entropy solved to know that it cannot improve this half-mixture mechanism.

Keep the same common channel `L_0=D K_n=Lambda_0 E_n`, and form a single common output space

\[
G_{\rm full}=E_n\oplus G_0,
\quad
L_{\rm full}(\rho)=\tfrac12\mathcal E_n(\rho)\oplus\tfrac12L_0(\rho).
\tag{C35.14a}
\]

This is actual, via the bath postprocessing which retains E in the first branch and applies Lambda_0 in the second branch. Let

\[
\Gamma_{R E G_0}:=(\mathrm{id}_{RE}\otimes D_{B\to G_0})\Omega_{RBE}.
\]

Its marginals are exactly Omega_RE and tau_0. Regard Gamma as supported on `G_full(E) tensor G_full'(G_0)` and put half its mass there; put half the swapped state on the orthogonal support `G_full(G_0) tensor G_full'(E)`. Their sum is a normalized PSD swap-symmetric Theta with marginal

\[
\tau_{\rm full}=\tfrac12\Omega_{RE}\oplus\tfrac12\tau_0.
\tag{C35.14b}
\]

The actual chi is the same flagged mixture of the untouched original pure Choi state and the actual chi_0 obtained by Lambda_0. Thus its RB marginal is exactly J. This proves exact feasibility without a common RBGG' assumption.

Because the output flag is readable and both reference marginals equal pi,

\[
\boxed{
U_{\rm full}:=S(R|G_{\rm full})_{\tau_{\rm full}}
=\tfrac12[I_c(K_n,\pi_n)+U_0].
}
\tag{C35.14c}
\]

Now let `T=Lambda_T E_n` be any actual processed residual. Apply Lambda_T only to the E branch of G_full, leave the G_0 branch unchanged, and retain or forget the branch label as desired. This is a CPTP output map. In particular, it produces any processed common-channel half-mixture `(tau_T+tau_0)/2` after the prescribed output embeddings. Quantum conditional entropy cannot decrease when its conditioning output is processed, so

\[
\boxed{U_{\rm processed\ midpoint}\ge U_{\rm full}.}
\tag{C35.14d}
\]

For the unflagged canonical midpoint, the exact excess is especially transparent:

\[
\boxed{
U_{\rm mid}-U_{\rm full}
=\tfrac12H_{\rm can}+I(R:X|G)\ge0.
}
\tag{C35.14e}
\]

Thus the actual canonical Markov gap is a pure extra tax within this precise bridge family. Better control of it can only quantify the amount by which the midpoint fails to beat the full-bath bridge. It cannot yield a new advantage over that bridge.

The physical cloner yields `s(p)=f(p)` in the historical notation. Combining (C35.12) and the analogous actual Choi hashing sandwich,

\[
\left|U_{\rm full}
-\frac n2\{h_4(f(p))-h_4(p)\}\right|\le\kappa_n.
\tag{C35.14f}
\]

This is the same leading physical response bound already recorded historically. It is not asserted to be a new best rate or a closing of `U_deg-c_n`. Direct antidegradability of an unmodified collective canonical residual, or a mechanism outside these half-mixtures, remains a logically separate possibility.

## C35.5. A coherent, fully actual extension of A's commuting-coset family

This is a scope-limited obstruction beyond orthogonal/EB flags. It does not impose EB, canonical form, or small flag coherence as a WLOG restriction on U_deg.

Use A's family data: exact Pauli marginal `sum_x q_x v_x(P)=w_P`, each `v_x` supported inside a coset of a maximal commuting Pauli subgroup, and the actual states

\[
|\Omega_x\rangle_{RBG}=\sum_P\sqrt{v_x(P)}\,
|\psi_P\rangle_{RB}|x,P\rangle_G,
\quad
|\psi_P\rangle=(I_R\otimes U_PV_n)|\Phi_d\rangle.
\]

The spaces G_x spanned by `|x,P>` are mutually orthogonal and may each be exponentially large. Replace the orthogonal environment record `|x>_F` in A's actual bath isometry with arbitrary normalized vectors `|f_x>_F`:

\[
\boxed{
J_E^{\Gamma}|P\rangle
=\sum_x\sqrt{\frac{q_xv_x(P)}{w_P}}\,
|f_x\rangle_F|x,P\rangle_G.
}
\tag{C35.15}
\]

This is still an isometry: G makes different P orthogonal, and the norm of a fixed P is exactly `sum_x q_x v_x(P)/w_P=1`. Therefore it acts on the actual bath, with all original weights and all compressed-Pauli relations. Let

\[
\Gamma_{xx'}:=\langle f_{x'}|f_x\rangle,
\quad \Gamma\succeq0,\quad \Gamma_{xx}=1.
\]

Tracing F produces the exact actual extension

\[
\boxed{
\chi^{\Gamma}_{RBG}
=\sum_{xx'}\sqrt{q_xq_{x'}}\Gamma_{xx'}
|\Omega_x\rangle\langle\Omega_{x'}|,
\quad \chi^{\Gamma}_{RB}=J(K_n).
}
\tag{C35.16}
\]

For distinct x, tracing G kills the cross terms. The diagonal x blocks are exactly A's orthogonal commuting-coset construction. If `Delta_X` is the pinching onto the G_x blocks and `tau_Gamma=chi_Gamma_RG`, then

\[
(\mathrm{id}_R\otimes\Delta_X)\tau_\Gamma=\tau_{\rm EB},
\tag{C35.17}
\]

where tau_EB is A's exact feasible EB residual. The coherent tau_Gamma need not be EB or antidegradable; existence of its own single global Theta remains a separate gate.

Define pinching coherence and its reference-sensitive part by

\[
C_X(\rho):=D(\rho\|\Delta_X\rho)
=S(\Delta_X\rho)-S(\rho),
\]
\[
\mathcal C_R(\tau_\Gamma)
:=C_X((\tau_\Gamma)_{RG})-C_X((\tau_\Gamma)_G)
=I(R:G)_{\tau_\Gamma}-I(R:G)_{\tau_{\rm EB}}\ge0.
\tag{C35.18}
\]

Nonnegativity follows by relative-entropy DPI under tracing R. Subtract the two entropy definitions to get the exact retention identity

\[
\boxed{
S(R|G)_{\tau_\Gamma}
=S(R|G)_{\tau_{\rm EB}}-\mathcal C_R(\tau_\Gamma).
}
\tag{C35.19}
\]

Only reference-sensitive coherence can improve the rate. Large bath coherence with no corresponding change in R correlations does not help.

### A sharper exact Pauli-record ledger

There is also a leading-rate entropy formula that avoids the unknown reference-sensitive coherence. Define the cq Markov state

\[
\xi_{PXF}=\sum_{P,x}q_xv_x(P)|P,x\rangle\langle P,x|
\otimes|f_x\rangle\langle f_x|,
\qquad P-X-F.
\tag{C35.19a}
\]

Its P marginal is exactly the full actual product error distribution w. The corresponding extension of the unrestricted physical channel is

\[
M_\Gamma(\rho)=\sum_xq_xD_x(\rho)\otimes|f_x\rangle\langle f_x|.
\]

At the full physical maximally mixed input pi_b,

\[
M_\Gamma(\pi_b)=\pi_b\otimes\xi_F.
\]

Pauli orthogonality makes its complementary G output a direct sum over P, with block weight w_P and conditional Gram matrix

\[
(\sigma_P)_{xx'}
=\sqrt{\Pr(x|P)\Pr(x'|P)}\,\Gamma_{xx'}.
\]

The nonzero spectrum of sigma_P equals that of
`xi_F|P=sum_x Pr(x|P)|f_x><f_x|`. Therefore

\[
S(G)=H(P)+\sum_Pw_PS(\xi_{F|P}),
\quad S(BF)=n+S(\xi_F),
\]

and hence the exact identity

\[
\boxed{I_c(M_\Gamma,\pi_b)
=n-H(P)+I(P:F)_\xi
=n[1-h_4(p)]+I(P:F)_\xi.}
\tag{C35.19b}
\]

This is an entropy identity; full-physical degradability has not been assumed.

It transfers to the complete singlet with only an absolute O(log n) uncertainty. Indeed, M_Gamma is covariant under physical Pauli conjugation on Bob, and its complement transforms by the commutation-phase diagonal unitaries on `|x,P>_G`. Physical Pauli irreducibility makes both reference-log pullbacks scalar on the input. For `rho=V_n pi_n V_n^dagger`, exact relative-entropy expansion gives

\[
I_c(M_\Gamma,\pi_b)-I_c(M_\Gamma,\rho)
=D(M_\Gamma\rho\|M_\Gamma\pi_b)
-D(L_\Gamma\rho\|L_\Gamma\pi_b).
\]

Both relative entropies belong to `[0,kappa_n]` by input DPI. Their difference need not have a fixed sign without physical degradability. Since the actual canonical input is fully purified,

\[
\boxed{
\left|S(R|G)_{\tau_\Gamma}
-\{n[1-h_4(p)]+I(P:F)_\xi\}\right|
\le\kappa_n.
}
\tag{C35.19c}
\]

If the actual residual is antidegradable, copied-orbit symmetrization turns precisely this actual conditional entropy into a full-capacity extension certificate. No assumption about the unrestricted physical extension's degradability is needed for (C35.19c).

The original actual Choi coherent information also satisfies

\[
|I_c(K_n,\pi_n)-n[1-h_4(p)]|\le\kappa_n.
\]

Thus, for this whole actual nonorthogonal-flag family,

\[
\boxed{
\left|\{S(R|G)_{\tau_\Gamma}-c_n\}
-\{I(P:F)_\xi-\alpha_n\}\right|
\le2\kappa_n.
}
\tag{C35.19d}
\]

This identifies the leading scalar budget in a concrete source quantity: a tight member must have `I(P:F)=alpha_n+o(n)`, while also admitting its required global Theta. It is not an assertion that such Gram matrices exist or can be found efficiently.

By the Markov property `I(P:F|X)=0`,

\[
I(P:X)-I(P:F)=I(P:X|F)
\le H(X|F)=H(q)-S(\xi_F).
\tag{C35.19e}
\]

The last equality uses that F conditioned on X is pure. The weighted Gram state

\[
\sigma_X=\operatorname{diag}(\sqrt q)\,\Gamma\,
\operatorname{diag}(\sqrt q)
\]

has the same nonzero spectrum as xi_F, so this last budget is explicitly `H(q)-S(sigma_X)`. It is also the relative-entropy coherence of sigma_X in the x basis. A directly sharpened version of (C35.22) is therefore

\[
\boxed{
S(R|G)_{\tau_\Gamma}
\ge n f_{\rm com}(p)-\kappa_n-I(P:X|F)_\xi.
}
\tag{C35.19f}
\]

Compared with the orthogonal family, only relevance about the actual Pauli word P that becomes hidden in the nonorthogonal record can reduce the leading entropy. This is more precise than counting flag states. It remains a family ledger, not an inequality constraining arbitrary residual channels.

### Factor width and the entropy it can save

Say Gamma has factor width at most r if it has a finite PSD factorization

\[
\Gamma=\sum_a z_a z_a^\dagger,
\qquad |\operatorname{supp}z_a|\le r\quad\text{for every }a.
\tag{C35.20}
\]

This is a condition on how many commuting branches can participate coherently in each positive component. It is **not** a rank bound on Gamma, not a bound on dim F or G, and not asserted for all Gram matrices.

By (C35.16),

\[
\chi^\Gamma=\sum_a|\Xi_a\rangle\langle\Xi_a|,
\qquad
|\Xi_a\rangle=\sum_x\sqrt{q_x}(z_a)_x|\Omega_x\rangle.
\]

Because the G_x are orthogonal, `p_a=||Xi_a||^2=sum_x q_x |(z_a)_x|^2`, and `sum_a p_a=1`. After normalizing each nonzero component and tracing B, this is a convex decomposition of tau_Gamma into states supported on at most r G_x blocks.

Any state supported on r pinching blocks satisfies `C_X<=log r`: assign these r blocks the r-th roots of unity and average the r powers of the resulting phase unitary. This average is exactly the pinching, and the entropy of an r-term mixture is at most its average component entropy plus `log r`. Convexity of relative entropy gives convexity of C_X, so

\[
0\le\mathcal C_R(\tau_\Gamma)
\le C_X((\tau_\Gamma)_{RG})\le\log r.
\tag{C35.21}
\]

Applying the same r-block convex decomposition to the weighted Gram state sigma_X gives the sharper record form

\[
I(P:X|F)_\xi\le H(X|F)_\xi
=H(q)-S(\sigma_X)\le\log r.
\tag{C35.21a}
\]

Combining (C35.19) with A's independently derived actual bound gives

\[
\boxed{
S(R|G)_{\tau_\Gamma}
\ge n f_{\rm com}(p)-\kappa_n-\log r,
\quad
f_{\rm com}(p)=1-h_4(p)-\log(1-2p/3).
}
\tag{C35.22}
\]

The input of this inequality is an actual state from (C35.15), so it preserves complete R, common G, all Pauli weights and all singlet multiplicities. It does not assume a sectorwise broadcast extension.

For reference, A's coset entropy ingredient follows from King's maximal-output-norm theorem, https://arxiv.org/pdf/quant-ph/0204172, Theorem 3. The theorem proves multiplicativity of a depolarizing factor's maximal output Schatten norm with any channel for finite exponent at least one; taking the finite-dimensional limit to infinity gives `w(a+S)<=(1-2p/3)^n`. Consequently each branch pays `D(v_x||w)>=-n log(1-2p/3)`, and averaging with the exact w marginal gives the displayed f_com. This is not a numerical code scan.

Use the inherited standard no-cloning capacity bound `c_n<=n(1-4p)`. With

\[
\zeta:=\log\frac{3\sqrt3}{5}>0,
\qquad \frac14-\frac\zeta8\le p<\frac14,
\]

A's elementary calculation gives `f_com(p)-(1-4p)>=zeta/2`. Therefore for every legal omega_n and every Gamma of factor width at most r_n,

\[
\boxed{
S(R|G)_{\tau_\Gamma}-I_c(K_n,\omega_n)
\ge\frac\zeta2 n-\log[(n+1)(n/2+1)]-\log r_n.
}
\tag{C35.23}
\]

This remains true for every member for which a genuine global Theta is found. In particular, `log r_n=o(n)` cannot remove the extensive family gap. More quantitatively, an `o(n)` target slack within this family requires

\[
\liminf_n\frac{\log r_n}{n}\ge\frac\zeta2.
\tag{C35.24}
\]

Without any factor-width restriction, (C35.19f) still gives a necessary entropy condition. A candidate in this full coherent-flag family with slack at most `zeta_n` on the same p interval must satisfy

\[
\boxed{
I(P:X|F)_\xi\ge\frac\zeta2 n-\kappa_n-\zeta_n,
\qquad
H(X|F)_\xi\ge\frac\zeta2 n-\kappa_n-\zeta_n.
}
\tag{C35.24a}
\]

Thus the loss of distinguishability in the Bob flag must hide an extensive amount of information about the *actual Pauli word*, rather than merely increasing total flag overlap. The separate antidegradability constraint must remain valid while that relevance is removed. This is the concrete unresolved collective-compression tradeoff exposed by the ledger.

The theorem allows non-EB coherent outputs and arbitrary large internal branch multiplicities; its restriction is explicit. It leaves all exponentially broad Gram factors, completely different residual channels, and the canonical candidate open. Agent E independently checked the isometry, PSD decomposition, pinching bound and quantifier scope.

## C35.6. Outcome and remaining bottleneck

The canonical midpoint has a derived `O(n^{-3/2} log n)` ambiguity overhead, but B's later exact full-bath flagged bridge dominates it. This is a decisive family stop rule: canonical compression cannot improve this half-mixture construction, independently of the unknown reflected-entropy asymptotics. The same leading full-bath bridge value was already present in the historical physical response bound.

The Pauli-record identity (C35.19c) evaluates an entire actual nonorthogonal-flag family's leading entropy, including its full singlet restriction, through `I(P:F)` up to `kappa_n=O(log n)`. The proved obstruction (C35.23) covers a genuinely coherent enlargement of A's collective commuting-coset family. To escape its high-noise leading gap, coherent superpositions must involve exponentially many branch labels per positive Gram factor, or the construction must leave that family. This is a structural failure of a specified collective compression mechanism, not a converse gap for all U_deg.

No `zeta_n=o(n)` comparison with c_n, no new original-rate certificate, and no general canonical antidegradability theorem is claimed. For a direct feasible canonical candidate the unproved scalar comparison remains `H_can` versus `alpha_n`; for the coherent-flag family it is the explicit `I(P:F)` versus `alpha_n` together with exact global broadcast feasibility. Input layered/KL representatives do not establish either missing output theorem, so they have not been rederived here.

