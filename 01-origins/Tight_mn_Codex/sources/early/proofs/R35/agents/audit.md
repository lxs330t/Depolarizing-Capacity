# Round35 — independent audit (E)

Final independent audit: 2026-10-26. The primary-source checks, exact/robust certificate integration, actual private and symmetric-assistance transfer, and A/B/C candidate audits are persisted below. No new original-rate endpoint or vanishing normalized certificate gap is claimed.

## Contract checked before candidate evaluation

I read `COMMON.md` in full and Round34 `REPORT.zh.md`. The target is the complete finite-dimensional extension infimum for the actual singlet-restricted depolarizing channel, with arbitrary fixed $0<p<1/4$, complete multiplicity spaces, arbitrary finite auxiliary (G), and the complete reference (R). Approximate full-capacity certificates and exact $U_{\mathrm{deg}}$ certificates are different interfaces. An input lower witness must never replace the full input space in the upper certificate.

Primary-source checks initiated: Heinosaari–Miyadera, *Incompatibility of quantum channels*, arXiv:1608.01794v2 (compatibility and self-compatibility); Winter, arXiv:1507.07775v6 (conditional-entropy continuity); Sutter–Scholz–Winter–Renner, arXiv:1412.0980v3 (approximate degradability and capacity bounds). I am reading theorem assumptions, not using the abstracts as proofs. Further checks will include Stinespring continuity and degradable-extension capacity bounds.

Audit conditions for every surviving candidate: exact positivity, CPTP and normalized reference marginal; actual Bob marginal (J_{RB}); actual-bath realizability or an equivalent compatible Choi witness; 2-extendibility only; correctly copied orbit flags; capacity valid for all inputs and arbitrary blocklength; explicit parameter scale at growing (n). No common four-party (RBGG') witness is required by the problem.

Pending: construction35/repair35/retention35/obstruction35 candidates and root mechanism. I will independently derive their claims, look for counterexamples, and separate inherited statements from newly proved statements and unresolved quantitative steps.

## 1. Primary-literature check and provenance

Full-text primary sources read at the relevant statements:

1. Heinosaari–Miyadera, [Incompatibility of quantum channels, arXiv:1608.01794v2](https://arxiv.org/html/1608.01794v2), Proposition 4 and §4.3. They work in the Heisenberg picture and finite dimensions. Translated to Schrödinger channels: a channel \(L\) is compatible with \(K\) exactly when \(L=\Lambda K^c\) for some CPTP \(\Lambda\); self-compatible channels are antidegradable. The paper explicitly distinguishes 2-self-compatibility from compatibility with every finite number of copies. These are the correct results for the two-witness formulation below.
2. Winter, [arXiv:1507.07775v6](https://arxiv.org/pdf/1507.07775), Lemma 2. Its hypothesis is half trace distance at most \(\epsilon\), and its bound is \(2\epsilon\log|A|+(1+\epsilon)h_2(\epsilon/(1+\epsilon))\). The dimension belongs to the unconditioned system \(A\), irrespective of the conditioning dimension. This fixes every factor in the robust chain below.
3. Kretschmann–Schlingemann–Werner, [quant-ph/0605009](https://arxiv.org/pdf/quant-ph/0605009), Theorem 1. In a common padded Stinespring space, channel diamond distance \(\delta\) permits an isometry distance at most \(\sqrt\delta\); complementary-channel distance is then at most \(2\sqrt\delta\). No bath dimension is paid.
4. Smith–Smolin, [Additive extensions of a quantum channel, arXiv:0712.2471](https://arxiv.org/pdf/0712.2471), Definition 1, Theorem 2 and flagged-extension constructions. A degradable extension bounds both quantum and private capacity by its single-letter coherent information; the extension marginal may be obtained through a CPTP postprocessing. Our physical Bob marginal is stronger: it is a literal partial trace.
5. Sutter–Scholz–Winter–Renner, [arXiv:1412.0980v3](https://arxiv.org/html/1412.0980v3), Definition 3.1 and Appendix A. Approximate degradability is a diamond-norm relation to a complementary channel. Appendix A explicitly distinguishes this from closeness to the set of exactly degradable channels. The former does not give a dimension-free exactification theorem.

**Current-source correction:** the authors published [Corrections to “Approximate Degradable Quantum Channels”](https://doi.org/10.1109/TIT.2025.3646986), IEEE TIT 72(4), 2602–2603 (April 2026; online December 2025). The [ETH institutional record](https://www.research-collection.ethz.ch/items/e5ded9b9-65fb-4baf-bf8c-3b6493d9b418) states that it corrects the original Theorem 11 proof for private capacity of approximately antidegradable channels and improves a quantum bound. Full correction text was blocked by the publisher's verification page and the institutional site returned 403. I therefore do not assert its revised formula. The robust private bound below has an independent telescoping proof and invokes no approximate-antidegradability private theorem.

This is a targeted primary-source search and theorem check, not a claim of exhaustive literature coverage or priority. Definitions and proofs below are reconstructed independently.

## 2. Two witnesses are exactly the full extension problem

Fix \(K:A\to B\), input dimension \(d\), and its actual Stinespring purification \(\Omega_{RBE}\) of the normalized Choi state \(J_{RB}\), with \(J_R=\pi_R=I/d\). In this section \(K=K_n\), except where generality is stated explicitly.

Let \(G\) be any finite-dimensional system. Consider independent states
\[
\chi_{RBG}\succeq0,\qquad \Theta_{RGG'}\succeq0,\qquad G'\cong G
\]
with
\[
\chi_{RB}=J,\quad
\chi_{RG}=\Theta_{RG}=:\tau,\quad
\mathsf F_{GG'}\Theta\mathsf F_{GG'}=\Theta.                 \tag{E1}
\]
Normalization and \(\Theta_R=\tau_R=\pi_R\) follow from these equalities.

**Actual-bath realization.** Purify \(\chi\) on \(RBGF\). Both this purification and \(\Omega\) purify \(J_{RB}\). Uhlmann/Stinespring uniqueness gives an isometry from the occupied support of the actual \(E\) into \(GF\). Taking its \(G\) output defines a CPTP map \(\Lambda:E\to G\), extending arbitrarily on the unused support if needed, such that
\[
\chi=(\mathrm{id}_{RB}\otimes\Lambda)\Omega,\qquad
\tau=J_{\Lambda K^c}.                                    \tag{E2}
\]
Conversely every actual-bath CPTP map supplies such a \(\chi\). Thus the \(\chi\) condition imposes the complete actual environmental image, with no omitted reference.

**Antidegradability.** The normalized state \(\Theta\) is the Choi state of a CPTP broadcast channel \(A\to GG'\); its two marginals are both \(L=\Lambda K^c\). As an extension of \(L\), its second marginal is a postprocessing of a complete complementary channel of \(L\), hence \(L\) is antidegradable. Conversely an antidegrading map applied to the complementary output constructs a two-output broadcast channel; exchange-averaging supplies the symmetric \(\Theta\). Therefore (E1) is equivalent to an actual \(\Lambda\) for which \(L\) is antidegradable. It does not constrain \(\Lambda\) itself to be antidegradable.

A dilation \(E\to FG\) gives \(M:A\to BF\), with \(\operatorname{Tr}_F M=K\) and \(M^c=L\). Consequently
\[
M\ {\rm degradable}\iff L\ {\rm antidegradable},\qquad
I_c(M,\pi)=S(R|G)_\tau.                                  \tag{E3}
\]

For the actual \(K_n\), the irreducible permutation action permits copied-label orbit symmetrization of any such \(M\). The original Bob marginal is restored with the physical covariance representation. Both the output and complement receive the same classical group label, so their label entropies cancel. At input \(\rho\), the symmetrized coherent information is the average of \(I_c(M,U_g^\dagger\rho U_g)\). Degradable coherent information is concave; Schur averaging of the input is \(\pi\). The maximum is therefore at \(\pi\), with capacity exactly \(I_c(M,\pi)\). Conversely every degradable extension has \(Q(M)\ge I_c(M,\pi)\). Hence
\[
\boxed{
U_{\rm deg}(K_n)
=\inf_{\substack{G\ {\rm finite}\\(\chi,\Theta)\ {\rm satisfy}\ (E1)}}
 S(R|G)_\tau.}                                           \tag{E4}
\]
The infimum need not be attained and no uniform auxiliary-dimension cutoff has been established here. Conditional entropy is nonnegative on feasible \(\tau\), by weak monotonicity applied to \(\Theta\):
\[
2S(R|G)_\tau=S(R|G)_\Theta+S(R|G')_\Theta\ge0.             \tag{E5}
\]

The input optimization is exactly separate. For any fixed symmetrized extension value \(U_J\), \(g_J(\omega)=U_J-I_c(K_n,\omega)\), so
\[
g_J(\rho)-g_J(\omega)=I_c(K_n,\omega)-I_c(K_n,\rho),\quad
\operatorname*{argmin}_\omega g_J
=\operatorname*{argmax}_\omega I_c(K_n,\omega),\quad
\inf_{J,\omega}g_J(\omega)=U_{\rm deg}(K_n)-c_n.
\]
The optimizer set is independent of \(J\). Accounting \(h_J+\mathfrak t_J\) at one input is still mandatory, but it does not create an additional joint optimization constraint. In particular, a lower bound on the price at \(\pi_n\) cannot by itself lower-bound the optimum price without subtracting the actual input advantage \(c_n-I_c(K_n,\pi_n)\).

### 2.1 Why no common \(RBGG'\) state may be imposed

Take qubit \(K=L=D_{2/3}\), with \(D_t(\rho)=t\rho+(1-t)I/2\). The universal two-cloner makes \(K,L\) compatible, and separately makes \(L\) self-compatible. Thus two witnesses of the form (E1) exist. A common four-party state would give three outputs, each with \(R\)-Bell fidelity \(3/4\), and require
\[
\sum_{i=1}^3\operatorname{Tr}(\Phi_{RB_i}\rho)=9/4.
\]
After a local change from Bell to singlet projectors,
\[
\sum_{i=1}^3\Phi_{RB_i}\simeq
\frac34I-\mathbf S_R\cdot\mathbf J_{B_1B_2B_3}.
\]
The three-output total spin satisfies \(j\le3/2\); the lowest coupling eigenvalue is \(-(j+1)/2\), so this sum has norm \(2\). The required \(9/4\) is impossible. Compatibility and self-compatibility are therefore separate marginal requirements. Requiring arbitrary numbers of \(G\) copies also changes the feasible set: in finite dimensions infinite extendibility forces separability/entanglement breaking.

## 3. Exactification gate independently checked

Suppose \(\chi_{RB}=J\), \(\tau=\chi_{RG}\), and \(\Theta\) is symmetric with exact \(\Theta_R=\pi\). Write \(\tau'=\Theta_{RG}\), \(\Delta=\tau'-\tau\), so \(\Delta_R=0\). Fix a faithful state \(\gamma_G\), and put
\[
\kappa=J_{RB}\otimes\gamma_G,\qquad
\Theta_0=\pi_R\otimes\gamma_G\otimes\gamma_{G'}.
\]
If a Hermitian \(X\) and \(\eta\ge0\) obey
\[
\operatorname{Tr}_G X=0,\qquad
\operatorname{Tr}_B X=\Delta,\qquad
\chi+X+\eta\kappa\succeq0,                               \tag{E6}
\]
then
\[
\chi_*=\frac{\chi+X+\eta\kappa}{1+\eta},\qquad
\Theta_*=\frac{\Theta+\eta\Theta_0}{1+\eta}               \tag{E7}
\]
satisfy (E1) exactly. The \(RB\) marginal is \(J\), and both \(RG\) marginals are
\[
\tau_*=\frac{\tau'+\eta\pi\otimes\gamma}{1+\eta}.
\]
The mixture entropy identity, with a classical binary flag, gives for \(r=\eta/(1+\eta)\)
\[
S(R|G)_{\tau_*}
\le(1-r)S(R|G)_{\tau'}+r\log d+h_2(r)
\le S(R|G)_{\tau'}+r\log d+h_2(r).                       \tag{E8}
\]
The last step uses (E5). This is a direct exact \(U_{\rm deg}\) certificate.

The stronger sufficient condition \(X+\eta\kappa\succeq0\) implies \(\|\Delta\|_1\le2\eta\): \(X=\eta(\sigma-\kappa)\) for a normalized state \(\sigma\), and partial trace is contractive. This necessary norm estimate does **not** follow under the weaker (E6), which may use slack in \(\chi\). The generic lift \(X=\Delta_{RG}\otimes I_B/b\) satisfies both trace constraints, but guarantees only the attainable sufficient bound
\[
\eta_{\rm sufficient}
=\frac{\|\Delta\|_\infty}{b\lambda_{\min}(J)\lambda_{\min}(\gamma)}. \tag{E9}
\]
For actual \(K_n\), the completely replacing contribution gives only
\(J\ge (4p/3)^n I_{RB}/(bd)\). With \(\gamma=I/g\), (E9) can grow as \(dg(3/4p)^n\|\Delta\|_\infty\). A polynomially small trace defect therefore supplies no useful exact scale by this argument. No choice of power \(\eta_n\) has been inferred.

## 4. Robust full-capacity interface, with all-input proof

Now assume exact PSD/TP/reference constraints as above and only
\[
\|\tau-\tau'\|_1\le\delta,\quad
\gamma=\min\{2,2\sqrt\delta\},\quad
w(x)=(1+x)h_2(x/(1+x)),\quad
\beta_b(\gamma)=\gamma\log b+w(\gamma/2).                 \tag{E10}
\]
Here \(\tau\) comes from the actual bath, while \(\tau'\) comes from an exact symmetric \(\Theta\). The latter is the normalized Choi state of an exact antidegradable channel \(L'\).

Copy the orbit label into both broadcast outputs:
\[
\bar L(\rho)=\frac1{|S_n|}\bigoplus_g L(U_g^\dagger\rho U_g),
\]
and similarly for \(L'\). The actual \(\bar L\) remains an actual bath postprocessing, by covariance of \(K_n^c\). The comparator remains antidegradable because its broadcast extension copies the same label into both outputs. Both channels are covariant with respect to the irreducible input and the regular output permutation of labels.

For any Hermiticity-preserving covariant difference \(T\), its unnormalized Choi \(C_T\) satisfies \(\operatorname{Tr}_{\rm out}|C_T|=\alpha I\), by Schur's lemma. The filtered-Choi variational expression for diamond norm is bounded above by \(\alpha\), since \(-|C_T|\preceq C_T\preceq|C_T|\); the maximally entangled input attains \(\|C_T\|_1/d=\alpha\). Thus Choi trace and diamond distances coincide. The copied-orbit Choi difference is a unitary-conjugated direct sum, so
\[
\|\bar L-\bar L'\|_\diamond\le\delta.                    \tag{E11}
\]
KSW aligns their complementary channels \(\bar M,\bar M'\) in a common output space \(Z\), with diamond distance at most \(\gamma\). The actual \(\bar M\) has a CPTP Bob postprocessing \(P:Z\to B\), extended by a fixed state on the orthogonal complement of its occupied subspace. Hence
\[
P\bar M=K_n,\quad K'_n=P\bar M',\quad
\|K_n-K'_n\|_\diamond\le\gamma.                          \tag{E12}
\]
The comparator \(\bar M'\) is degradable; copied orbit symmetry gives
\[
Q(\bar M')=P(\bar M')=S(R|G)_{\tau'}.                    \tag{E13}
\]

For arbitrary channels \(N,N':A\to B\) at distance \(\gamma\), arbitrary \(m\), arbitrary input \(\rho_{A^m}\), and its complete purification \(R\), telescope one channel use at a time. In each hybrid, all systems other than the replaced \(B_i\) have equal marginal. Both entropy differences in \(I_c=S(B^m)-S(RB^m)\) are therefore conditional entropy differences with unconditioned system \(B_i\). Winter's bound, with half-distance \(\gamma/2\), gives
\[
|I_c(N^{\otimes m},\rho)-I_c((N')^{\otimes m},\rho)|
\le 2m\beta_b(\gamma).                                 \tag{E14}
\]
Optimization and regularization preserve this bound. A private-information expression is the difference of one such coherent information at the average input and its ensemble average; hence its continuity constant is \(4m\beta_b(\gamma)\). Combining (E12)–(E14) with data processing proves
\[
\boxed{
Q(K_n)\le S(R|G)_{\tau'}+2\beta_{2^n}(\gamma),\qquad
P(K_n)\le S(R|G)_{\tau'}+4\beta_{2^n}(\gamma).}           \tag{E15}
\]
No auxiliary dimension, group-size factor, restricted input class or fixed-use optimization has entered. However, (E15) alone does not bound exact \(U_{\rm deg}(K_n)\).

## 5. One complete finite-rate integration chain

Let \(\omega_n\) be any explicitly legal input on the complete \(A_n\), and write \(L_n=I_c(K_n,\omega_n)\). Let \(v_n\) upper-bound the conditional entropy of a supplied PSD symmetric target \(\tau'_n\); a certified tangent-plane primal value is one valid \(v_n\). If there is an exact repair (E6), then a valid exact upper is
\[
U_n^{\rm exact}=v_n+r_n\log d_n+h_2(r_n).                \tag{E16}
\]
If there is merely the robust residual (E10), then the valid full-\(Q\) upper is
\[
U_n^{\rm robust}=v_n+2\beta_{2^n}(\min\{2,2\sqrt{\delta_n}\}). \tag{E17}
\]
Either chosen \(U_n\) integrates with the **inherited** fusion/length conversion, for every integer \(k\ge1\):
\[
\boxed{
0\le R_*-\frac{a_{kn}}{kn}
\le \frac{U_n-L_n}{n}
+\frac{32(1+\sqrt2)}{\sqrt n}
+\frac{9[\log_2(n+1)+1]}n
+\frac{15}{\sqrt k}+\frac1{kn}.}                         \tag{E18}
\]
This is the complete interface for every candidate audited this round. In the exact branch the new error is at most \(r_n+h_2(r_n)/n\); in the robust branch it is \(2\gamma_n+2w(\gamma_n/2)/n\). The unresolved main entropy difference \(v_n-L_n\) remains visible. An SDP dual lower value, or a low-rank/restricted-input upper problem, cannot replace \(U_n\).

As an explicit, always feasible baseline, take \(G=E\oplus\mathbb C|\perp\rangle\) and
\[
\chi=\tfrac12\Omega_{RBE}+\tfrac12 J_{RB}\otimes|\perp\rangle\langle\perp|,
\]
\[
\Theta=\tfrac12\Omega_{RG}\otimes|\perp\rangle\langle\perp|_{G'}
+\tfrac12|\perp\rangle\langle\perp|_G\otimes\Omega_{RG'}.
\]
These are exact positive witnesses with common marginal
\(\tau=\frac12\Omega_{RE}\oplus\frac12\pi_R\). Therefore
\[
U_{\rm deg}(K_n)
\le\frac12[\log d_n+I_c(K_n,\pi_n)]
=\frac12 I(R:B)_{J_n}.                                 \tag{E19}
\]
This is the familiar half-erasure/environment-routing (entanglement-assisted) baseline, not a new rate result. Together with any explicit lower witness it makes (E18) a concrete analytic finite certificate, but generally leaves a leading rate gap.

## 6. Independent audit of the actual extensive private witness

D proposed a negative-coherent-information witness on \(A_4\). The following is an independent derivation with all constants retained. Set
\[
q=4p/3,\quad a=q^4,\quad \beta=a/16,\quad
C=\log_2(1/\beta),\quad
\epsilon_4(p)=2^{-[(C+1)/a+2]}>0.                        \tag{E20}
\]
The physical channel is \(\mathcal N_p=(1-q)\mathrm{id}+q\mathcal R_2\). Its fourth tensor power contains \(a\mathcal R_{16}\), so \(K_4(u)\ge\beta I_B\) for every state \(u\), and the unnormalized Choi Gram matrix \(C_K\ge\beta I_{B\otimes A_4}\).

Choose arbitrary orthogonal pure \(u,v\in A_4\). In the full-column-rank actual Gram representation \(E(H)=L(I_B\otimes H)L^\dagger\), write \(L_u=L(I_B\otimes|u\rangle)\), \(L_v=L(I_B\otimes|v\rangle)\). The mass of \(E(v)\) outside the support of \(E(u)\) is
\[
\alpha=\operatorname{Tr}\{(I-\Pi_{\operatorname{supp}E(u)})E(v)\}
=\operatorname{Tr}[C_{vv}-C_{vu}C_{uu}^{-1}C_{uv}]
\ge16\beta=a.                                          \tag{E21}
\]
For the last step, the Schur-complement variational quadratic form of \(C_K\ge\beta I\) is at least \(\beta I_B\).

For \(\rho_\epsilon=(1-\epsilon)u+\epsilon v\), both pure components have zero coherent information. Thus \(I_c(K_4,\rho_\epsilon)=\chi_B-\chi_E\). Donald's identity and \(K_4(u)\ge\beta I\) give
\[
\chi_B\le\epsilon D(K_4(v)\Vert K_4(u))\le\epsilon C.
\]
Measuring whether the environment is outside \(\operatorname{supp}E(u)\) gives
\[
\chi_E\ge h_2(\epsilon\alpha)-\epsilon h_2(\alpha)
\ge\epsilon\alpha[\log_2(1/\epsilon)-\log_2e].            \tag{E22}
\]
The last inequality follows from \(h_2(x)\ge x\log_2(1/x)\) and
\(h_2(x)\le x\log_2(1/x)+x\log_2e\). At \(\epsilon=\epsilon_4(p)\), the bracket is positive and
\[
\chi_E\ge\epsilon[C+1+a(2-\log_2e)],
\qquad I_c(K_4,\rho_\epsilon)\le-\epsilon_4(p).           \tag{E23}
\]
No asymptotic eigenvalue perturbation argument or numerical search is needed.

Tensor the chosen four-spin witness \(\lfloor n/4\rfloor\) times and, if needed, add a two-spin singlet. This is an exact legal input on the complete \(A_n\), and product physical noise gives
\[
\min_\rho I_c(K_n,\rho)\le-\lfloor n/4\rfloor\epsilon_4(p).
\]
Take its finite permutation orbit. Covariance preserves each coherent information and irreducibility makes the ensemble mean \(\pi_n\). Its private information is therefore \(I_c(K_n,\pi_n)-I_c(K_n,\rho)\). Since \(U_{\rm deg}\ge P\ge P^{(1)}\),
\[
\boxed{
U_{\rm deg}(K_n)\ge P^{(1)}(K_n)
\ge I_c(K_n,\pi_n)+\lfloor n/4\rfloor\epsilon_4(p).}     \tag{E24}
\]
Every exact admissible bath compression consequently loses at least \(\lfloor n/4\rfloor\epsilon_4(p)\) of the actual \(\pi_n\)-reference information:
\[
I(R:E)_\Omega-I(R:G)_\tau
=S(R|G)_\tau-I_c(K_n,\pi_n)
\ge\lfloor n/4\rfloor\epsilon_4(p).                     \tag{E25}
\]
This is an actual all-\(n\) extensive necessary loss, though the explicit constant is tiny. It rules out \(h_J(\pi_n)=o(n)\) for exact candidates. It does **not** rule out \(U_{\rm deg}-c_n=o(n)\), because \(c_n-I_c(K_n,\pi_n)\) may absorb that loss.

For completeness, put \(s_n=\log_2(2^n/d_n)\). Input DPI against the unrestricted maximally mixed state gives two deficits in \([0,s_n]\):
\[
S(K_n\pi_n)=n-\delta_B,\quad
S(E_n\pi_n)=nh_4(p)-\delta_E,\quad 0\le\delta_B,\delta_E\le s_n.
\]
The environment identity uses its fixed diagonal Pauli weights; the unrestricted comparison state is \(\operatorname{diag}w\). Therefore
\[
|I_c(K_n,\pi_n)-n[1-h_4(p)]|\le s_n=O(\log n).           \tag{E26}
\]
Combining (E24) and (E26) gives a direct effective lower bound on exact \(U_{\rm deg}\), without converting it into an unjustified capacity gap.

## 7. Independent private-information transfer to the actual singlet channel

This is D's proposed general mechanism, refined by root's direct tail selection and same-length stopping argument. I checked each step independently; the proof below is the resulting complete audit.

Let \(\mathcal N=\mathcal N_p\). Define \(P^{(1)}(\mathcal N^{\otimes m})\) by maximizing \(\chi(X:B)-\chi(X:E)\) over arbitrary finite ensembles of mixed \(m\)-qubit inputs. This uses the complete physical complement, and all operations below are applied to one explicitly chosen ensemble. No additional flags are granted to the original protocol.

For even \(N\ge256\), set
\[
J=\left\lceil\sqrt{3N\ln(N+1)}\right\rceil,\qquad m=N-2J>0,
\]
\[
L_m=\sum_{j=0}^{m/2}(2j+1)^2\le(m+1)^3,\quad
B_N=2\log_2L_m+\log_2(m/2+1)+\frac{m}{(N+1)^5}
+2\log_2(2J+1),\quad F_N=4J+B_N.                        \tag{E27}
\]
Then
\[
\boxed{
0\le P^{(1)}(\mathcal N^{\otimes N})-P^{(1)}(K_N)
\le F_N=O(\sqrt{N\ln N}).}                              \tag{E28}
\]

### 7.1 Stop to \(m\) sites, keeping arbitrary mixed inputs

For an arbitrary cq ensemble on \(N\) sites, trace its input down to the first \(m\). The output marginals on \(B_{\rm head}\) and \(E_{\rm head}\) are exactly the corresponding \(m\)-site outputs, because the physical channel is a tensor product. The private-information difference is
\[
\mathcal P_N-\mathcal P_m
=I(X:B_{\rm tail}|B_{\rm head})
-I(X:E_{\rm tail}|E_{\rm head})
\le2(N-m)=4J.                                          \tag{E29}
\]
The second conditional mutual information is nonnegative. The first is at most twice the logarithm of the tail Bob dimension, irrespective of correlations or input mixedness. This is an exact entropy identity with the actual outputs, not a local-code assumption.

### 7.2 A deterministic local Pauli rotation controls the high-spin tail

Let \(\bar\rho\) be the mean \(m\)-spin input. Uniform product Pauli conjugation averages \(\bar\rho\) to \(I/2^m\). Hence some deterministic product Pauli \(U\) satisfies
\[
\operatorname{Tr}[\Pi_{j>J}U\bar\rho U^\dagger]
\le 2^{-m}\operatorname{Tr}\Pi_{j>J}.
\]
The same \(U\) is applied to every ensemble component. Physical Pauli covariance preserves both output Holevo informations, including the environment Holevo information.

For \(m\) even, the maximally mixed spin weights are
\[
q_j^{\rm unif}
=\frac{(2j+1)^2}{m/2+j+1}\,2^{-m}\binom m{m/2-j}
\le(m+1)2^{-m}\binom m{m/2-j}.
\]
Summing the binomial lower tail and applying Hoeffding yields
\[
q_{\rm tail}\le(m+1)\exp[-2(J+1)^2/m]\le(N+1)^{-5}.      \tag{E30}
\]
If \(J\ge m/2\), the tail is empty and the same bound holds. This is a gauge on the arbitrary ensemble mean, not the special input-independent noisy-singlet spin law from earlier rounds.

### 7.3 Exact finite collective twirl, with a logarithmic information price

In the Schur decomposition, the complex linear span of the unitaries \(U_g^{\otimes m}\) has dimension \(L_m=\sum_j(2j+1)^2\); multiplicity identities do not enlarge that span. Their normalized Choi vectors lie in an \(L_m\)-dimensional subspace. The Haar-twirl Choi state is an average of rank-one states there. Carathéodory in the trace-one Hermitian affine space, of real dimension \(L_m^2-1\), therefore gives an **exact** finite twirl with at most \(L_m^2\) unitaries. The distribution of its independent label \(G\) has
\[
H(G)\le2\log_2L_m\le6\log_2(m+1).                       \tag{E31}
\]
With \(G\) retained, covariance preserves the old Holevo informations. Forgetting it changes
\[
\mathcal P_{\rm twirled}
=\mathcal P_{\rm old}-I(X:G|B)+I(X:G|E)
\ge\mathcal P_{\rm old}-H(G).                           \tag{E32}
\]
The last bound uses classicality of \(G\); its entropy price is one \(H(G)\), not a factor proportional to the physical dimension.

The twirled input components have the exact form
\[
\tilde\rho_x=\bigoplus_jq(j|x)\,\pi_{V_j}\otimes\xi_{xj}.
\]
Temporarily attach their mathematical mixture label \(j\) to both outputs. This defines a comparison ensemble only. Its private information is \(\sum_jq_j\mathcal P_j\), since the common \(I(X:j)\) terms cancel. Data processing and the classical conditional-entropy bound give
\[
\mathcal P_{\rm twirled}\le\sum_jq_j\mathcal P_j+H(j),
\qquad H(j)\le\log_2(m/2+1).                            \tag{E33}
\]
Every tail \(\mathcal P_j\le m\). Thus the head weighted sum is at least
\(\mathcal P_{\rm old}-H(G)-H(j)-m q_{\rm tail}\). If this is nonnegative, one head ensemble has at least that private information, since the head weights sum to at most one. If it is negative, a trivial one-state ensemble gives the required lower value zero. This handles the sign and selection quantifiers without granting the flag for free.

### 7.4 Complete the selected irrep to a singlet

For a chosen \(j\le J\), add \(2j\) physical spins in their symmetric spin-\(j\) irrep. Replace \(\pi_{V_j}\) by a fixed singlet between \(V_j\) and that added irrep \(T\), while retaining each mixed multiplicity state \(\xi_{xj}\). The resulting input is an exact total singlet on \(m+2j\) physical spins. Its old-spin marginal is exactly \(\pi_{V_j}\otimes\xi_{xj}\), for every \(x\).

Apply the actual product noise to all spins. Tracing the new Bob output restores the old Bob output exactly, so \(\chi_B^{\rm new}\ge\chi_B^{\rm old}\). The old environment marginal is also exact, and
\[
\chi_E^{\rm new}-\chi_E^{\rm old}
=I(X:E_T|E_{\rm old})
\le I(X:T|E_{\rm old})
\le2\log_2(2j+1).                                      \tag{E34}
\]
For the first inequality, apply the old complement first, leaving \(T\) untouched, then use conditional-mutual-information data processing through the actual added-spin complementary channel. Although the physical Hilbert space of \(T\) has dimension \(2^{2j}\), its input support is exactly the spin-\(j\) irrep of dimension \(2j+1\), which is the dimension in the last bound. Thus arbitrary quantum conditioning on the old environment is explicitly covered.

Finally add independent singlet pairs to reach exactly \(N\) spins; the number is integral because \(m,N,2j\) are even. These pairs carry no information about \(X\), so they change neither Holevo information. All resulting inputs lie in the complete \(A_N\), and (E29)–(E34) give the upper inequality in (E28). The lower inequality follows because singlet inputs form a subset of all physical \(N\)-spin inputs. Supremizing over finite ensembles preserves the bound; no optimizer attainment is needed.

### 7.5 Capacity consequences and the precise new obligation

The standard private-capacity regularization is
\[
P(\mathcal N)=\lim_{\ell\to\infty}
\frac1\ell P^{(1)}(\mathcal N^{\otimes\ell}).
\]
The even subsequence has the same limit, by product superadditivity and pure-input padding. Because \(F_N/N\to0\), and because restriction gives \(P(K_N)\le NP(\mathcal N)\),
\[
\boxed{
\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{P^{(1)}(K_N)}N
=\lim_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{P(K_N)}N
=P(\mathcal N_p).}                                     \tag{E35}
\]
This does not assert an effective convergence modulus for the private-capacity regularization itself. The new effective statement is the same-block overhead (E28).

Together with the inherited \(c_N/N\to Q(\mathcal N_p)\),
\[
\boxed{
\liminf_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge P(\mathcal N_p)-Q(\mathcal N_p).}                    \tag{E36}
\]
Consequently the desired \(U_{\rm deg}-c_N=o(N)\) would imply \(P(\mathcal N_p)=Q(\mathcal N_p)\). This is a substantive intrinsic obligation of the actual extension problem, not a proof that the two capacities differ. The robust family with \(\delta_N\to0\) faces the same obligation by (E15): its extra private continuity price divided by \(N\) tends to zero.

The one-physical-qubit version of (E20)–(E23), with
\[
\beta_1=q/2,\quad C_1=\log_2(2/q),\quad
\epsilon_1(p)=2^{-[(C_1+1)/q+2]},
\]
and a Pauli orbit gives \(P^{(1)}(\mathcal N_p)\ge1-h_4(p)+\epsilon_1(p)\). Product ensembles and (E28) imply the stronger asymptotic necessary information loss
\[
S(R|G)_\tau-I_c(K_N,\pi_N)
\ge N\epsilon_1(p)-F_N-s_N                              \tag{E37}
\]
for every exact candidate. This uses the private transfer; (E24) remains the simpler direct finite-\(N\) actual witness.

## 8. Symmetric assistance transfers with no assistant-dimension cost

I independently read Smith–Smolin–Winter, [quant-ph/0607039v3](https://arxiv.org/pdf/quant-ph/0607039), Eq. (25), Theorem 2, Lemma 3 and Theorem 6. The existing results used are
\[
Q_{ss}(L)=\sup_{\mathcal A\ {\rm finite\ symmetric},\rho}
 I_c(L\otimes\mathcal A,\rho),\quad
Q_{ss}(L_1\otimes L_2)=Q_{ss}(L_1)+Q_{ss}(L_2),
\]
and \(Q_{ss}(M)=Q(M)\) for degradable \(M\). Their assistant output dimension is unrestricted; it is not legitimate to replace the supremum by a fixed small assistant.

D's §9 transfer survives that unrestricted quantifier. Fix a finite assistant \(\mathcal A:S\to F\) with environment \(H\), whose isometry has swap-invariant range on \(F\otimes H\). Every reduced assistant input, including one obtained by conditioning a physical spin sector, has identical \(F,H\) outputs. Thus for any joint \(m\)-physical-spin/assistant input,
\[
f=I_c(\mathcal N_p^{\otimes m}\otimes\mathcal A,\rho)
=S(BF)-S(EH)
\le S(F)+m-[S(H)-2m]=3m.                               \tag{E38}
\]
The actual Pauli bath has dimension \(4^m\); no assistant dimension enters this bound.

Apply the deterministic physical Pauli tail gauge and the finite collective twirl to the joint input, leaving \(S\) untouched. Covariance preserves the old \(f\), including all assistant correlations. The coherent-information mixture identity has the sign
\[
I_c(\mathcal C,\textstyle\sum_zp_z\rho_z)
=\sum_zp_zI_c(\mathcal C,\rho_z)+\chi_{\rm Bob}-\chi_{\rm env}.
\]
First, twirling costs at most \(H(G_{\rm label})\). Second, resolving the spin mixture gives
\[
\sum_jq_jf_j\ge f_{\rm old}-H(G_{\rm label})-H(j).        \tag{E39}
\]
The spin-\(j\) input is \(\pi_{V_j}\otimes\xi^{M_jS}_j\), retaining the quantum correlation with the assistant. By (E38), the discarded tail costs at most \(3m q_{\rm tail}\). Head selection and the zero-value case are handled exactly as in §7.

Here is a self-contained check of the carrier-completion lemma with the full reference. Purify \(\xi^{M_jS}_j\) by \(R\) and the old maximally mixed carrier by \(T\), of dimension \(r=2j+1\). The old input's complete reference is \(RT\); the new input replaces that carrier purification by an actual added physical input \(T\), so its reference is only \(R\). Let \(Y=EH\) be the entire old environment, including the assistant's environment. Before the actual added-spin channel, the state on \(R,T,\text{old Bob},Y\) is pure and \(R,T\) have product marginal. The added complementary channel maps \(T\to E_T\). Therefore
\[
\begin{aligned}
f_{\rm new}-f_{\rm old}
&=S(R|YE_T)-S(RT|Y)\\
&=-S(T|RY)-I(R:E_T|Y)\\
&=-\log_2r+I(T:Y)+I(R:T|Y)-I(R:E_T|Y)\\
&\ge-\log_2r.                                          \tag{E40}
\end{aligned}
\]
The last bracket is nonnegative by data processing on \(T\), and \(I(T:Y)\ge0\). This calculation explicitly includes quantum conditioning and the changed complete reference.

With \(N,J,m\) from (E27), set
\[
B_N^{ss}=6\log_2(m+1)+\log_2(m/2+1)
+\frac{3m}{(N+1)^5}+\log_2(2J+1).
\]
Completing the selected carrier and padding pure singlet pairs gives
\[
Q_{ss}(K_N)\ge mQ_{ss}(\mathcal N_p)-B_N^{ss}.
\]
The reverse restriction bound and \(Q_{ss}(\mathcal N_p)\le Q_{ss}(\mathrm{id}_2)=1\) prove
\[
\boxed{
0\le NQ_{ss}(\mathcal N_p)-Q_{ss}(K_N)
\le2J+B_N^{ss}=O(\sqrt{N\ln N}).}                        \tag{E41}
\]
This is an effective full-\(Q_{ss}\) comparison, uniform over all finite assistants, not a fixed-use optimizer statement.

Since every exact degradable extension bounds \(Q_{ss}\), combining (E35), (E41) and the inherited \(c_N/N\to Q(\mathcal N_p)\) yields
\[
\boxed{
\liminf_{N\ {\rm even}}\frac{U_{\rm deg}(K_N)-c_N}{N}
\ge\max\{P(\mathcal N_p),Q_{ss}(\mathcal N_p)\}
-Q(\mathcal N_p).}                                     \tag{E42}
\]
Thus exact extension tightness forces both \(P=Q\) and \(Q_{ss}=Q\) for the actual physical depolarizing channel. Neither strict separation is established here, and these equalities would not be sufficient for extension tightness.

## 9. A/B exact canonical midpoint and C's entropy evaluation

### 9.1 Canonical residual: actual, but not automatically antidegradable

The canonical purification \(|\Psi\rangle=|\sqrt{J_{RB}}\rangle_{RBR'B'}\), with \(\chi^T=\operatorname{Tr}_{B'}\Psi\), is an exact actual-bath extension. Its residual has both reference marginals equal to \(\pi\), and
\[
U_{\rm can}:=S(R|R')=S_{\rm ref}(R:B)_J-\log d,
\]
\[
U_{\rm can}-I_c(K,\pi)
=S_{\rm ref}(R:B)-I(R:B)
=I(R:B'|R')_\Psi\ge0.                                  \tag{E43}
\]
The CMI identity follows by purity and \(S(R')=S(R)\). It is not an antidegradability criterion. A replacer channel has \(J=\pi_R\otimes\sigma_B\); its canonical residual is identity, hence is not antidegradable when \(d>1\). This rules out a general unconditional canonical-feasibility claim. The actual singlet model may have additional structure, but no all-\(n\) canonical antidegradability theorem was obtained.

### 9.2 Exact midpoint from a common Bob/bath channel

Suppose \(T=\Lambda_T E:A\to G\) is any actual residual and \(L_0=DK=\Lambda_0E:A\to G\) is both Bob- and bath-processible, with all maps CPTP. Let \(\chi^T,\chi^0\) be their actual joint witnesses, and form
\[
\Xi=(\mathrm{id}_R\otimes D_{B\to G'}\otimes\mathrm{id}_G)\chi^T,
\]
\[
\chi^{\rm mid}=\tfrac12(\chi^T+\chi^0),\qquad
\Theta^{\rm mid}=\tfrac12(\Xi+\mathsf F\Xi\mathsf F).      \tag{E44}
\]
The marginals of \(\Xi\) are \(J(T)\) and \(J(L_0)\). Therefore (E44) is exactly feasible, with common residual \(J((T+L_0)/2)\), original \(RB=J(K)\), and exact reference \(\pi\). The midpoint residual is actual through \((\Lambda_T+\Lambda_0)/2\). This proves antidegradability of the composite residual without requiring any bath map to be antidegradable on arbitrary bath inputs.

For actual \(K_n\), take common \(G=(\mathbb C^2)^{\otimes n}\). Embed the full collective canonical output \(A_n\) into \(G\). Put
\[
\lambda=1-4p/3,\quad
\mu=\frac{2p}{3}+2\sqrt{\frac{p(1-p)}3},\quad a=\mu/\lambda\in(0,1).
\]
The common channel is
\[
L_0=D_\mu^{\otimes n}\operatorname{Ad}_{V_n}
=D_a^{\otimes n}K_n.
\]
Its bath realization is the product of physical one-site polar maps. To check this directly, write the unnormalized one-site Gram matrix and its square root as
\[
C_p=2(1-p)\Phi+\tfrac{2p}{3}(I-\Phi),\quad
\sqrt{C_p}=\alpha I+\beta\Phi,\quad
\alpha=\sqrt{2p/3},\quad\beta=\sqrt{2(1-p)}-\alpha.
\]
Then
\[
\operatorname{Tr}_B[\sqrt{C_p}(I\otimes H)\sqrt{C_p}]
=(2\alpha^2+\alpha\beta)H+\tfrac{\beta^2}{4}I\operatorname{Tr}H
=D_\mu(H).                                             \tag{E45}
\]
Its polar-unitary bath map is CPTP on the complete actual four-dimensional bath. The tensor product remains an actual bath map after restricting the input to the complete \(A_n\). The inequality \(\mu\le\lambda\) follows by squaring \(2\sqrt{p(1-p)/3}\le1-2p\), whose squared difference is \((4p-1)(4p-3)/3\ge0\). Thus (E44) is an explicit exact general-\(n\) collective pair, with auxiliary \(G\) allowed to be exponential.

If the stronger factorization \(DK=\alpha T+(1-\alpha)\mathcal R_\gamma\) were proved, the same swap average would certify \(\frac{1+\alpha}{2}T+\frac{1-\alpha}{2}\mathcal R_\gamma\). B's affine-factorization lemma is correct, but supplies no useful actual \(\alpha_n\) by itself.

### 9.3 The label ambiguity has a derived small scale

Let \(X\) be the fair preparation label of the two midpoint branches. The exact entropy identity is
\[
U_{\rm mid}=\tfrac12(U_{\rm can}+U_0)+I(R:X|G).
\]
The canonical embedded \(G\) is supported on spin zero; the common cloner output has spin-zero probability \(q_0\). Measuring \(G\)'s spin loses conditioning information, so
\[
0\le I(R:X|G)\le H(X|G)\le H(X|j)
=\epsilon_n:=\frac{1+q_0}{2}h_2\left(\frac{q_0}{1+q_0}\right). \tag{E46}
\]
For \(m=n/2\), \(v=1-\mu^2\ge5/9\), the exact spin-zero coefficient is
\[
q_0=\frac1{2\pi}\int_{-\pi}^{\pi}
(1-\cos\theta)[1-v\sin^2(\theta/2)]^m\,d\theta
\le\min\left\{1,\frac{\pi^{5/2}}{8(mv)^{3/2}}\right\}.   \tag{E47}
\]
I independently checked the constant: \(1-\cos\theta\le\theta^2/2\), \(\sin(|\theta|/2)\ge|\theta|/\pi\), and the Gaussian second moment give the displayed factor \(1/8\). The spin formula is valid for this \(\mu\) range, even though its equivalent Pauli noise lies outside the original \(p<1/4\) interval: on any singlet input the adjoint collective-rotation expectation is exactly \([\cos^2(\theta/2)+\mu^2\sin^2(\theta/2)]^{n/2}\), since every computational component has \(J_z=0\). Fourier coefficient subtraction gives the integral. Thus \(\epsilon_n=O(n^{-3/2}\log n)\), uniformly in the stated actual \(p\) range.

Let \(s(p)=3(1-\mu)/4\), \(u_0(p)=h_4(s(p))-1\), and \(\kappa_n=n-\log d_n\). The complement of \(D_\mu\) is degradable, and physical Pauli covariance makes both reference-log pullbacks scalar. Its exact relative-entropy expansion and DPI give
\[
nu_0-\kappa_n\le U_0\le nu_0.
\]
Consequently
\[
\boxed{
\left|U_{\rm mid}-\tfrac12[U_{\rm can}+nu_0]\right|
\le\tfrac12\kappa_n+\epsilon_n.}                         \tag{E48}
\]
This is a useful effective entropy evaluation of an exact candidate, not a bound on the unknown leading canonical entropy. In particular \(U_{\rm mid}-c_n=o(n)\) would require \(U_{\rm can}=2c_n-nu_0+o(n)\); merely making \(U_{\rm can}-c_n=o(n)\) would not suffice in general.

The midpoint now supplies an explicit instance of the full finite-rate chain:
\[
\boxed{
R_*-\frac{a_{kn}}{kn}
\le \frac{\frac12[\,S_{\rm ref}(R:B)_{J_n}-\log d_n+nu_0(p)\,]
+\epsilon_n-I_c(K_n,\omega_n)}n
+E_F(n)+\frac{15}{\sqrt k}+\frac1{kn}.}                  \tag{E49}
\]
Every map and positivity/marginal constraint in this exact certificate is explicit. The reflected-entropy term in (E49) has not been proved to yield an \(o(n)\) leading gap.

The embedded permutation-algebra dimension counts in A's final section are also valid upper bounds: \(\tau_{RG}\) lies in the simultaneous-site permutation commutant for local dimension four, of dimension \(\binom{n+15}{15}\); \(\chi_{RBG},\Theta_{RGG'}\) use local dimension eight, giving \(\binom{n+63}{63}\). These are dimensions of invariant **operator spaces**, not polynomial output Hilbert dimensions. Exponential Specht multiplicities remain in all entropy calculations.

## 10. B's repair results: correct algebra, genuine operator no-go, open value modulus

For normalized faithful \(J\), B's actual canonical right inverse is
\[
Q_J(H)=d\operatorname{Tr}_B[\sqrt J(H\otimes I_B)\sqrt J].
\]
It is CP, TP, unital, and Hilbert–Schmidt self-adjoint positive definite, since
\[
\langle H,Q_J(H)\rangle
=d\|J^{1/4}(H\otimes I_B)J^{1/4}\|_2^2>0\quad(H\ne0).
\]
Thus \(Q_J^{-1}\) exists as a Hermiticity/trace-preserving linear map, not necessarily a positive map. With \(\rho'=(Q_J^{-1}\otimes\mathrm{id})(\tau')\), the lift
\[
Y=d(\sqrt J\otimes I_G)(\rho'\otimes I_B)(\sqrt J\otimes I_G)
\]
has exact \(Y_{RB}=J\) and \(Y_{RG}=\tau'\). Its repaired positivity is equivalent, by faithful congruence, to
\(\rho'+\eta\pi\otimes\gamma\succeq0\). Optimizing the replacement state gives the exact SDP and dual
\[
\min_{W\ge0}\{\operatorname{Tr}W:\rho'+\pi\otimes W\ge0\}
=\max_{Z\ge0,\ \operatorname{Tr}_R Z\le dI_G}(-\operatorname{Tr}\rho'Z). \tag{E50}
\]
I checked the factors of \(d\), marginal identities and dual signs independently. The strong/weak full marginal repair SDP duals in B35.5–9 also have the correct signs; strict feasibility follows by adding sufficiently large \(J\otimes\gamma\). None bounds the actual inverse amplification in growing \(n\).

B's general fixed-qubit counterexample is valid. Set
\[
J_\varepsilon=(1-\varepsilon)\Phi_{RB}+\varepsilon I/4,\quad
\chi=J_\varepsilon\otimes\pi_G,\quad
\tau'_\delta=\tfrac14(I+\delta Z_RZ_G).
\]
The target is exactly classical symmetric-extendible and is at trace distance \(\delta\) from the actual independent residual. In any repaired joint state with fixed \(RB=J_\varepsilon\) and target mixed with \(\pi_R\otimes\gamma_G\),
\[
\langle X_RX_B\rangle=1-\varepsilon,\qquad
\langle Z_RZ_G\rangle=\delta/(1+\eta).
\]
These two Hermitian unitaries anticommute, so their squared expectations sum to at most one. Hence
\[
\eta\ge\frac{\delta}{\sqrt{2\varepsilon-\varepsilon^2}}-1. \tag{E51}
\]
For \(\varepsilon=\delta^4\), this diverges. The argument even allows optimizing \(\gamma\), since its \(\pi_R\) factor contributes zero \(Z_RZ_G\) expectation. Thus trace residual alone cannot give a universal small operator-repair mixture, even with fixed dimensions and faithful, varying \(J\).

The counterexample is **not** a value obstruction: \(1-S(J_\varepsilon)\le U_{\rm deg}\le1\), while \(S(R|G)_{\tau'_\delta}=h_2((1+\delta)/2)\), so the value gap is only \(\delta^2/(2\ln2)+o(\delta^2)\). B's separate \(d=2^m\), rare-classical-record example correctly disproves an absolute dimension-free additive \(f(\delta)\to0\) value bound, but not a normalized \(f(\delta)\log d+g(\delta)\) bound. Fixed-\(J\), fixed-\(G\) compactness proves continuity only in those fixed dimensions. Exchanging a vanishing-residual limit with the infimum over all finite \(G\), or proving normalized dimension-uniform value continuity, remains open.

## 11. A/C commuting-branch and coherent-flag obstruction

I audited A35.3–26, C35.15–24, and independently checked King's [quant-ph/0204172](https://arxiv.org/pdf/quant-ph/0204172), Theorem 3. The theorem gives maximal-output Schatten-\(r\) multiplicativity of a depolarizing factor with an arbitrary channel for every finite \(r\ge1\). Passing to \(r\to\infty\) in fixed finite dimensions is valid.

A's exact data \(\sum_xq_xv_x(P)=w_P\), with every \(v_x\) supported inside one commuting Pauli coset, define an actual bath isometry
\[
|P\rangle\longmapsto\sum_x\sqrt{q_xv_x(P)/w_P}\,
|x\rangle_F|x,P\rangle_G.
\]
Its exact \(\chi\) retains the blocks
\(\frac{q_x\sqrt{v_x(P)v_x(Q)}}d(V^\dagger Q^\dagger PV)^T\).
Relative errors within a coset have a common eigenbasis, so their complement is measure-and-prepare. Copying its prepared states gives A's single exact global \(\Theta\). All nonzero Pauli compression relations and complete references are retained.

For a maximal commuting subgroup \(S\) and stabilizer state \(|s\rangle\),
\[
w(a+S)
=\langle U_as|\mathcal N_p^{\otimes n}(s)|U_as\rangle
\le\|\mathcal N_p^{\otimes n}(s)\|_\infty
\le(1-2p/3)^n.
\]
Thus \(D(v_x\Vert w)\ge-n\log_2(1-2p/3)\), and averaging gives
\(I(P:X)\ge-n\log_2(1-2p/3)\). The physical degradable extension has coherent information \(n-H(P|X)\) at the uniform input; the actual full-singlet restriction lowers it by at most \(\kappa_n\), by the exact relative-entropy expansion and degrading-map DPI. Therefore
\[
S(R|G)_\tau\ge n f_{\rm com}(p)-\kappa_n,\quad
f_{\rm com}(p)=1-h_4(p)-\log_2(1-2p/3).                 \tag{E52}
\]
The endpoint \(\zeta=f_{\rm com}(1/4)=\log_2(3\sqrt3/5)>0\), its monotonic derivative, and the no-cloning upper \(c_n\le n(1-4p)\) give a gap at least \(\zeta n/2-\kappa_n\) whenever \(1/4-\zeta/8\le p<1/4\). This is a specified EB-residual family, already contained in older broad-obstruction families.

C's enlargement replaces \(|x\rangle_F\) by arbitrary normalized \(|f_x\rangle_F\), with Gram matrix \(\Gamma_{xx'}=\langle f_{x'}|f_x\rangle\). The map remains an actual isometry because the \(G\) basis retains orthogonal \(x,P\). Pinching \(G\) in its \(x\) blocks gives A's EB residual. The exact entropy improvement is the reference-sensitive coherence
\[
S(R|G)_{\tau_\Gamma}
=S(R|G)_{\tau_{\rm EB}}-
[C_X((\tau_\Gamma)_{RG})-C_X((\tau_\Gamma)_G)].           \tag{E53}
\]
If \(\Gamma=\sum_a z_az_a^\dagger\), with every \(z_a\) supported on at most \(r\) labels, each corresponding positive component of \(\tau_\Gamma\) has at most \(r\) blocks. The pinching entropy gain of such a component is at most \(\log_2r\); convexity of relative-entropy coherence then gives
\[
0\le C_X((\tau_\Gamma)_{RG})-C_X((\tau_\Gamma)_G)
\le\log_2r.
\]
Hence every member, including each one whose own global anti witness exists, satisfies
\[
S(R|G)_{\tau_\Gamma}-c_n
\ge\zeta n/2-\kappa_n-\log_2r                             \tag{E54}
\]
on the same fixed interior high-noise interval. Factor width is an explicit restriction on positive Gram factors, not matrix rank, auxiliary dimension, or a WLOG property of all flags.

There is also a checked physical interpretation. At the unrestricted uniform input the flag extension has exact coherent information
\[
I_c(M_\Gamma,\pi_{2^n})=n-H(P)+I(P:F).
\]
The complementary \(G\) state is block diagonal in \(P\); each conditional Gram block is isospectral to the prepared flag state \(\rho_{F|P}\). Physical Pauli covariance gives
\[
|I_c(M_\Gamma,\pi_{2^n})-I_c(M_\Gamma\operatorname{Ad}_V,\pi_n)|
\le\kappa_n.
\]
The sign need not be fixed without physical degradability. For the Markov chain \(P-X-F\),
\[
I(P:X)-I(P:F)=I(P:X|F)
\le H(X|F)=H(q)-S(\sqrt q\,\Gamma\sqrt q)\le\log_2r.
\]
Thus subexponentially broad coherent factors cannot hide the extensive classical branch-information price. This proves a family obstruction with genuine coherent, possibly non-EB members, but leaves exponentially broad factors and different residual constructions open.

## 12. Final audit verdict and outstanding mathematical gap

The following survive independent derivation:

- The exact two-witness \(U_{\rm deg}\) formulation, with two separate PSD states and arbitrary finite \(G\).
- The exact repair algebra, its canonical weighted right inverse and valid SDP duals; the residual-only operator-repair no-go, with its value-level limitations.
- The actual all-\(n\) private witness and explicit necessary loss of \(\pi\)-reference information.
- Effective same-block private-information transfer and assistant-dimension-uniform symmetric-assistance transfer to the complete singlet model.
- An explicit exact collective canonical/common-channel midpoint, with a derived \(O(n^{-3/2}\log n)\) flag ambiguity and full multiplicities retained.
- A uniform commuting-coset entropy obstruction and its factor-width-controlled coherent enlargement.
- Exact and robust finite-rate chains (E18), and the concrete midpoint chain (E49).

The root standalone private proof was checked against (E28)–(E35). Its conservative extra one bit in the twirl cardinality and its \(N/(N+1)^5\), instead of \(m/(N+1)^5\), are safe. No sign, dimension, reference, all-input, or missing-tail correction was needed.

No surviving proof establishes an effective \(o(n)\) gap between any constructed full-capacity upper and a legal input lower value. The canonical residual's own antidegradability is unknown; its exact midpoint is, more decisively, dominated by the full-bath flagged certificate proved below. The affine Bob comparison is subject to the same midpoint domination for its chosen common channel. A normalized value-continuity/exactification theorem uniform in arbitrary auxiliary dimension is not proved. No strict \(P-Q\) or \(Q_{ss}-Q\) separation for the actual physical depolarizing channel is proved. Therefore the original tight \(m/n\) remains unsolved, with inherited original-EPR operational equivalences explicitly kept as premises.

## 13. Late stop rule: the canonical midpoint cannot improve the full-bath flag

B and C supplied a stronger audit of the midpoint mechanism. I independently reconstructed its exact witnesses and the comparison. It changes which term is worth investigating: the canonical entropy is not needed to prove that this midpoint is dominated.

For a common channel \(L_0=DK=\Lambda_0E:A\to G_0\), take
\(G_{\rm full}=E\oplus G_0\). Let \(\chi^0\) be the actual joint witness for \(\Lambda_0\), and define
\[
\chi^{\rm full}
=\tfrac12\Omega_{RBE}\text{ in the }E\text{ output block}
+\tfrac12\chi^0_{RBG_0}\text{ in the }G_0\text{ output block}.
\]
The residual is the actual channel
\[
L_{\rm full}=\tfrac12 E\oplus\tfrac12 L_0.
\]
On the orthogonal cross block \(E\otimes G_0\), put
\[
\Gamma_{REG_0}=(\mathrm{id}_{RE}\otimes D_{B\to G_0})\Omega,\qquad
\Theta^{\rm full}=\tfrac12\Gamma+\tfrac12\mathsf F\Gamma\mathsf F.
\]
Its two marginals are precisely \(\frac12\Omega_{RE}\oplus\frac12\tau_0\), it is PSD and symmetric, and \(\chi^{\rm full}_{RB}=J\). Thus this is an exact all-input candidate, with
\[
\boxed{
U_{\rm full}=S(R|G_{\rm full})
=\tfrac12[I_c(K,\pi)+U_0].}                             \tag{E55}
\]
Weak monotonicity on \(\Gamma\) ensures the displayed value is nonnegative.

For any processed actual residual \(T=\Lambda_TE\), apply \(\Lambda_T\) on the \(E\) block and the identity on the \(G_0\) block, merging into the chosen common output. This is CPTP and sends \(L_{\rm full}\) to \((T+L_0)/2\). Conditional entropy increases under a local channel on the conditioning output, so
\[
\boxed{U_{\rm mid}(T,L_0)\ge U_{\rm full}.}              \tag{E56}
\]
For the canonical branch this is the exact decomposition
\[
U_{\rm mid}^{\rm can}-U_{\rm full}
=\tfrac12[U_{\rm can}-I_c(K,\pi)]+I(R:X|G)
=\tfrac12H_{\rm can}+I(R:X|G)\ge0.                      \tag{E57}
\]
The spin-label estimate (E46)–(E47) remains correct, but cannot turn this family into an upper-bound improvement over (E55). B's affine-factorization construction is also a merged midpoint with its specific common \(DK\), so the same comparison applies.

For the explicit physical cloner common channel,
\[
s(p)=\frac34[1-\mu(p)]
=\frac{3-2p-2\sqrt{3p(1-p)}}4=f(p)
\]
is exactly the inherited noise-response endpoint. Equations (E26) and the bound on \(U_0\) give
\[
\frac{U_{\rm full}}n
=\frac12[h_4(f(p))-h_4(p)]+O(\log n/n).                  \tag{E58}
\]
This is the old response-window leading converse, now realized by an explicit exact flagged extension; it is not a new original-rate endpoint. A genuinely better common channel, or a construction beyond this midpoint, would require a new all-input mechanism. Continuing to estimate the canonical reflected entropy solely to optimize this dominated midpoint is not justified.

## 14. Robust certificates also control symmetric assistance

The robust interface (E15) admits one further uniform extension. For any finite symmetric assistant \(\mathcal A:S\to F\) and joint input \(\rho_{AS}\), with complete purification \(R\),
\[
I_c(N\otimes\mathcal A,\rho)=S(BF)-S(RBF).
\]
Replacing \(N\) by a diamond-\(\gamma\)-close \(N'\) leaves the \(RF\) marginal identical. Each entropy difference is therefore a conditional-entropy difference on the physical \(B\), conditioned on \(F\) or \(RF\). Two applications of Winter's bound give
\[
|I_c(N\otimes\mathcal A,\rho)-I_c(N'\otimes\mathcal A,\rho)|
\le2\beta_b(\gamma),
\]
uniformly over input, purification and assistant dimension. The known single-letter supremum formula for \(Q_{ss}\) yields
\[
|Q_{ss}(N)-Q_{ss}(N')|\le2\beta_b(\gamma).
\]
Applying this to (E12), and using \(Q_{ss}(K'_n)\le Q_{ss}(\bar M')=Q(\bar M')\), proves the strengthened certificate
\[
\boxed{
Q_{ss}(K_n)\le S(R|G)_{\tau'}+2\beta_{2^n}(\gamma).}     \tag{E59}
\]
Thus both equalities in (E42) are also necessary for any robust vanishing-residual certificate with \(o(n)\) slack against legal coherent-information lower values. This proof has no auxiliary-dimension continuity price and invokes no unverified approximate-antidegradability theorem.

## 15. Late Schur-shape lemma: effective entropy conversion, no shape law

A35.53–66 are also sound. For a normalized \(X\in\operatorname{End}_{S_n}((\mathbb C^q)^{\otimes n})\), write its Schur blocks as \(a_\nu\otimes I_{f_\nu}\), define \(p_\nu=f_\nu\operatorname{Tr}a_\nu\), and put
\[
B_q(n)=(q-1)\log_2(n+1)+\frac{q(q-1)}2\log_2(n+q).
\]
The exact entropy is
\[
S(X)=H(p)+\sum_\nu p_\nu[S(\widehat a_\nu)+\log_2f_\nu].
\]
I checked the uniform hook/type estimates, including boundary shapes with zero rows:
\[
(n+q)^{-q(q-1)/2}\binom n{\nu_1,\ldots,\nu_q}
\le f_\nu\le\binom n{\nu_1,\ldots,\nu_q},
\]
\[
(n+1)^{-(q-1)}2^{nH(\nu/n)}
\le\binom n{\nu_1,\ldots,\nu_q}\le2^{nH(\nu/n)}.
\]
The hook lower bound uses exactly \(q(q-1)/2\) extra denominator factors, each at most \(n+q\), and numerator integer factors at least one. The upper bound follows by injecting standard tableaux into row assignments. Sequential binomial factorization supplies the displayed lower type bound: \(k\) is a mode of \(\mathrm{Bin}(N,k/N)\), with mass at least \(1/(N+1)\), including the degenerate endpoints.

The hook deficit \(nH(\nu/n)-\log f_\nu\) is in \([0,B_q]\). The nonnegative carrier-and-shape-label correction is also in \([0,B_q]\), because the number of shapes is at most \((n+1)^{q-1}\) and the largest carrier dimension is at most \((n+q)^{q(q-1)/2}\). Their difference, rather than their sum, gives
\[
\boxed{\left|S(X)-n\sum_\nu p_\nu H(\nu/n)\right|\le B_q(n).} \tag{E60}
\]
For the embedded canonical \(RG\) state, \(q=4\) and \(S(G)=\log d_n\), so
\[
\left|\frac{U_{\rm can}}n-
\left[\sum_\nu p_\nu^{\rm can}H(\nu/n)-1\right]\right|
\le\frac{B_4(n)+\kappa_n}{n}
\le\frac{11\log_2(n+4)}n.
\]
For the unflagged physical-\(G\) midpoint the same bound holds because
\(\log d_n\le S(G)_{\rm mid}\le n\), and its shape probabilities are exactly the average of the two branches. This retains the entire actual shape distribution and exponential multiplicities. It gives no asymptotic law for that distribution, and (E56) still stops the canonical-midpoint optimization as an upper-improvement route.
