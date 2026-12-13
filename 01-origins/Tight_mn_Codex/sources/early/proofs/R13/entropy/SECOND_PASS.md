# B second pass: a maximal-divergence shortcut fails even on positive-rate nearoptimizers

**Result and limitation.** The actual positive-weight Pauli complement preserves all maximal \(f\)-divergences exactly, completely with arbitrary reference systems. Consequently its marginal-referenced Belavkin--Staszewski correlation divergence stays large even when the desired Umegaki leakage is small. In fact, every positive-score input satisfies an extensive lower bound on their difference. This rules out a small-error replacement by this otherwise natural weighted metric even on the class of positive-rate nearoptimizers. It does not prove a bound on the desired Umegaki leakage, the joint advantage \(\mathcal G_n\), or the final capacity.

This is the second-pass outcome requested after the support/spectral normal form: it attacks a proposed logarithmic/weighted replacement at the level of the actual channel and the nearoptimal class, rather than adding another low-order moment.

## 1. Primary-source check and distinction between the entropies

The additional primary search checked Hiai--Mosonyi, *Different quantum \(f\)-divergences and the reversibility of quantum operations*, arXiv:1604.03089v4, Sections 3.3 and 4.2, especially Theorem 3.34 and Example 4.8. URL: https://arxiv.org/html/1604.03089v4 . The paper distinguishes preservation of maximal divergences from preservation of Umegaki relative entropy and physical recoverability. Our equality below is proved directly for the actual complement; we do not infer recoverability from it.

For states \(\rho,\sigma\) with \(\operatorname{supp}\rho\subseteq S=\operatorname{supp}\sigma\), define

\[
\widehat D_f(\rho\Vert\sigma)
=\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}).
\tag{S1}
\]

All inverses act on \(S\). For operator-convex \(f\) this is the maximal \(f\)-divergence; \(f(x)=x\log_2x\) gives the Belavkin--Staszewski (BS) relative entropy, denoted \(\widehat D\). For singular \(\rho\), use the continuous value \(0\log0=0\). The Umegaki quantity relevant to capacity is instead

\[
D(\rho\Vert\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma).
\tag{S2}
\]

They agree on commuting pairs, but generally differ. The following exact channel theorem explains why this distinction is decisive here.

## 2. Complete preservation by the actual complement

Use the notation of B1--B11 in `PROOFS.md`: \(\Phi=K^c\),

\[
\Phi(X)=M(X\otimes I_B)M^\dagger,
\qquad M^\dagger M\succeq\beta I,
\qquad \operatorname{Tr}_B(M^\dagger M)=I_A,
\quad\beta=(2p/3)^L>0.
\tag{S3}
\]

**Theorem S1.** For every pair as in (S1),

\[
\boxed{\widehat D_f(\Phi\rho\Vert\Phi\sigma)
=\widehat D_f(\rho\Vert\sigma).}
\tag{S4}
\]

The equality holds for any continuous \(f\) for which the displayed expressions are finite; operator convexity is unnecessary for the algebraic equality. It holds after tensoring \(\Phi\) with the identity on an arbitrary reference. Also

\[
\boxed{D_{\max}(\Phi\rho\Vert\Phi\sigma)
=D_{\max}(\rho\Vert\sigma),}
\tag{S5}
\]

where \(D_{\max}(\rho\Vert\sigma)=\log\inf\{c:\rho\preceq c\sigma\}\).

**Proof.** Restrict \(M\) to \(S\otimes B\) and retain the same symbol. It is injective. Put \(\omega=\Phi\sigma\) and define

\[
V=\omega^{-1/2}M(\sqrt\sigma\otimes I_B).
\tag{S6}
\]

Then \(VV^\dagger\) is the identity on \(\operatorname{supp}\omega=M(S\otimes B)\). Both this space and \(S\otimes B\) have dimension \((\dim S)d_B\), so \(V\) is a unitary between the two spaces. Writing \(X=\sigma^{-1/2}\rho\sigma^{-1/2}\),

\[
\omega^{-1/2}(\Phi\rho)\omega^{-1/2}
=V(X\otimes I_B)V^\dagger.
\tag{S7}
\]

Functional calculus and cyclicity of trace give

\[
\begin{aligned}
\widehat D_f(\Phi\rho\Vert\Phi\sigma)
&=\operatorname{Tr}\bigl((V^\dagger\omega V)[f(X)\otimes I_B]\bigr)\\
&=\operatorname{Tr}\bigl((\sqrt\sigma\otimes I_B)M^\dagger M
 (\sqrt\sigma\otimes I_B)[f(X)\otimes I_B]\bigr)\\
&=\operatorname{Tr}_A[\sqrt\sigma(\operatorname{Tr}_BM^\dagger M)
 \sqrt\sigma f(X)]\\
&=\operatorname{Tr}\sigma f(X).
\end{aligned}
\tag{S8}
\]

This proves (S4). For (S5), congruence by injective \(M\) gives
\(M[(c\sigma-\rho)\otimes I]M^\dagger\succeq0\) if and only if
\((c\sigma-\rho)\otimes I\succeq0\). The converse uses the Moore--Penrose left inverse of \(M\). Thus the feasible scalars \(c\) are identical. For a reference \(R\), replace \(M\) by \(I_R\otimes M\) and use the marginal identity \(\operatorname{Tr}_B[I_R\otimes M^\dagger M]=I_{RA}\); restrict to the support of the second reference-input state as above. QED.

The strict positivity of \(p\) matters. At \(p=0\), the Choi matrix loses rank, \(M\) ceases to be injective and the theorem does not hold for the constant complement of an isometry. The equality for \(p>0\) concerns the listed divergences, not the Umegaki leakage and not deterministic physical transmission to Eve.

There is a concrete known-mechanism interpretation, which is not a new capacity gain. Let \(L_M=(M^\dagger M)^{-1}M^\dagger\) be the left inverse and define

\[
\mathcal R_{\rm suc}(Y)=\beta\operatorname{Tr}_B(L_MY L_M^\dagger).
\tag{S8a}
\]

The map is CP and trace nonincreasing, since
\(\mathcal R_{\rm suc}^*(I)=\beta L_M^\dagger L_M\preceq I\) by the least singular value bound \(M^\dagger M\succeq\beta I\). Direct substitution gives

\[
\mathcal R_{\rm suc}\circ\Phi(X)=\beta d_BX=q^LX.
\tag{S8b}
\]

Thus a processing of the environment can herald perfect input recovery with success probability \(q^L\), while its failure is assigned a separate flag. The success probability is exponentially small; it is not discarded in an operational protocol. The maximal-divergence identity is compatible with sensitivity to this small-probability sector, while Umegaki leakage still weighs the sector's actual probability. No flag is supplied to Bob.

## 3. Exact reference-environment value for a canonical purification

Let \(\tau\) have positive eigenvalues \(\lambda_1,\ldots,\lambda_r\). Its canonical purification is
\(|\psi_\tau\rangle=\sum_i\sqrt{\lambda_i}|ii\rangle\) in its Schmidt basis. Define the **marginal-referenced** BS correlation divergence

\[
\widehat I_{\rm marg}(R:E)
:=\widehat D(\rho_{RE}\Vert\rho_R\otimes\rho_E).
\tag{S9}
\]

This notation specifies the reference product. It is not an optimization over auxiliary states and is not being assigned the operational meaning or chain rules of Umegaki mutual information.

By complete preservation, (S9) equals
\(\widehat D(\psi_\tau\Vert\tau^T\otimes\tau)\). Put \(\sigma=\tau^T\otimes\tau\). The rank-one positive operator
\(X=\sigma^{-1/2}\psi_\tau\sigma^{-1/2}\) has sole nonzero eigenvalue

\[
\kappa=\langle\psi_\tau|\sigma^{-1}|\psi_\tau\rangle
=\sum_{i=1}^r\lambda_i^{-1}.
\tag{S10}
\]

As \(X\log X=(\log\kappa)X\) and \(\operatorname{Tr}\sigma X=1\),

\[
\boxed{\widehat I_{\rm marg}(R:E)
=\log\sum_{i=1}^r\lambda_i^{-1}.}
\tag{S11}
\]

The marginal-referenced \(D_{\max}\) has the same value by (S5). In particular, for a flat rank-\(D\) input,

\[
\widehat I_{\rm marg}(R:E)=2\log D
\quad\text{for every }p>0.
\tag{S12}
\]

All actual Pauli weights are present in the environment state, yet this divergence's value is independent of them.

## 4. The discrepancy is extensive precisely on positive-score inputs

Let the true operational leakage and tilted score be

\[
\delta(\tau)=I(R:E),\qquad t(\tau)=S(\tau)-2\delta(\tau).
\tag{S13}
\]

Jensen's inequality for the exponential, with probability weights \(\lambda_i\), gives

\[
\log\sum_i\lambda_i^{-1}
=\log\sum_i\lambda_i\,2^{2\log(1/\lambda_i)}
\ge2\sum_i\lambda_i\log(1/\lambda_i)=2S(\tau).
\tag{S14}
\]

Combining (S11), (S13) and (S14) proves

\[
\boxed{\widehat I_{\rm marg}(R:E)-I(R:E)
\ge\frac{3S(\tau)+t(\tau)}2
\ge2t(\tau).}
\tag{S15}
\]

The last step uses \(S(\tau)\ge t(\tau)\), since mutual information is nonnegative. Thus if \(\tau\) is \(\varepsilon\)-optimal at length \(L\), and a known local baseline proves \(a_L\ge cL\), then

\[
\boxed{\widehat I_{\rm marg}(R:E)-I(R:E)
\ge2cL-2\varepsilon.}
\tag{S16}
\]

This applies to the true optimizer normal form, including the spectral floor and all necessary stationarity conditions. The obstruction is not removed by discarding low-score examples.

An actual interval baseline makes the quantifiers concrete. For \(p\in[1/8192,1/4096]\), choose a flat rank-two input in \(K_{6,p}\). Equations (B24)--(B25) give
\(t>1-12/256=61/64\). Its \(m\)-fold product is a legal input in the complete \(6m\)-site singlet space, because a product of singlets is a singlet. Hence

\[
a_{6m}(p)>61m/64.
\tag{S17}
\]

Every \(\varepsilon\)-optimal input for the actual full \(K_{6m,p}\) therefore satisfies

\[
\boxed{\widehat I_{\rm marg}(R:E)-I(R:E)
>61m/32-2\varepsilon,\qquad p\in[1/8192,1/4096].}
\tag{S18}
\]

Equivalently the error is at least \((61/192)L-2\varepsilon\) for \(L=6m\). This continuous-parameter, all-block-length statement is derived from exact inequalities. It does not use \(p=1/5\), sampling, or a numerical nearoptimizer.

## 5. Exact remaining entropy term, rather than a replacement theorem

For a pair \(\rho,\sigma\) on the same input support, define the discrepancy

\[
\mathfrak c(\rho,\sigma)=\widehat D(\rho\Vert\sigma)-D(\rho\Vert\sigma).
\tag{S19}
\]

The preservation theorem gives the exact identity

\[
D(\rho\Vert\sigma)-D(\Phi\rho\Vert\Phi\sigma)
=\mathfrak c(\Phi\rho,\Phi\sigma)-\mathfrak c(\rho,\sigma).
\tag{S20}
\]

If \(\rho\) commutes with \(\sigma\), the second term vanishes. In particular it vanishes for any \(\rho\) supported on a flat input \(\sigma=\pi_P\). Thus all Umegaki contraction of the true environment is then carried by the noncommuting output discrepancy \(\mathfrak c(\Phi\rho,\Phi\pi_P)\). The actual noise-dependent problem has not disappeared; it is concentrated in this term.

For a support-stationary state \(\tau\), the exact score remainder from B45 reduces to

\[
t(\rho)-t(\tau)
=D_A-2D_B+2D_E,
\tag{S21}
\]

where \(D_A=D(\rho\Vert\tau)\), and \(D_B,D_E\) are the output divergences with the corresponding \(\tau\) references. A global maximizer on that support must satisfy

\[
D_B-D_E\ge\tfrac12D_A\quad\text{for all supported }\rho.
\tag{S22}
\]

This is a necessary and, together with stationarity, sufficient face-optimality condition. It is not a newly proved channel comparison; it follows by substituting the optimizer condition into the exact identity.

If \(\tau=\pi_P\), then \(\widehat D_A=D_A\) and S20 gives \(D_E=D_A-\mathfrak c_E\). Equation (S21) becomes

\[
\boxed{t(\rho)-t(\pi_P)=3D_A-2D_B-2\mathfrak c_E.}
\tag{S23}
\]

Therefore the stationary face-optimality condition requires
\(\mathfrak c_E\ge\tfrac32D_A-D_B\ge\tfrac12D_A\). A maximal-divergence replacement that simply sets this discrepancy to zero gives the wrong sign even before the external-local comparison is addressed.

The genuine remaining research task is still a quantitative comparison of the **Umegaki/BKM** weights, now explicitly including this generally extensive discrepancy, with a legal external local reencoding or a finite joint improvement. The theorem in this note excludes a shortcut and locates a necessary term. It supplies no effectively summable upper bound for \(\mathcal G_n\), and it does not refute a route that estimates this discrepancy at its actual extensive scale and lets the local slack compensate it.

## 6. An exact logarithmic commutator kernel for the remaining curvature

The equality theorem also identifies a genuine entropy-level kernel on a flat code. It must not be mistaken for an entropy bound obtained from an unweighted second moment.

For a positive state \(\omega\) and a Hermitian perturbation \(Y\) on its support, define the natural-log right-logarithmic-derivative quadratic form and its BKM difference by

\[
g^{\rm RLD}_\omega(Y)=\operatorname{Tr}(Y\omega^{-1}Y),
\qquad Q_\omega(Y)=g^{\rm RLD}_\omega(Y)-g_\omega(Y).
\tag{S24}
\]

The first form is the coefficient of \(s^2\) in the maximal quadratic divergence \(\widehat D_{f_2}(\omega+sY\Vert\omega)\), \(f_2(x)=(x-1)^2\). Hence complete maximal-divergence preservation gives

\[
g^{\rm RLD}_{\Phi\tau}(\Phi\Delta)
=g^{\rm RLD}_\tau(\Delta).
\tag{S25}
\]

Now restrict to a code of dimension \(D\), take \(\tau=I_D/D\), and reshape the restricted actual Kraus operators into \(M\) as before. Put \(J=M^\dagger M>0\), and let \(J=\sum_i h_i\Pi_i\). Its polar decomposition gives

\[
\Phi(\tau)\simeq J/D,\qquad
\Phi(\Delta)\simeq\sqrt J(\Delta\otimes I_B)\sqrt J.
\tag{S26}
\]

For a traceless Hermitian \(\Delta\), write \(X=\Delta\otimes I_B\). The BKM spectral formula gives

\[
g_{\Phi\tau}(\Phi\Delta)
=D\sum_{i,j}h_ih_j
\frac{\ln h_i-\ln h_j}{h_i-h_j}
\operatorname{Tr}(\Pi_iX\Pi_jX),
\tag{S27}
\]

with diagonal continuous value \(1/h_i\). By contrast,
\(g^{\rm RLD}_{\Phi\tau}(\Phi\Delta)
=D\operatorname{Tr}(JX^2)=D\operatorname{Tr}\Delta^2
=g_\tau(\Delta)\), where the Choi marginal \(\operatorname{Tr}_BJ=I_D\) was used. Thus

\[
\boxed{Q_E:=Q_{\Phi\tau}(\Phi\Delta)
=D\sum_{i,j}k(h_i,h_j)
\operatorname{Tr}(\Pi_iX\Pi_jX),}
\tag{S28}
\]

\[
\begin{aligned}
k(a,b)&=\frac{a+b}{2}
-ab\frac{\ln a-\ln b}{a-b}\\
&=(a-b)^2\int_0^1
\frac{s(1-s)}{(1-s)a+sb}\,ds\ge0,
\qquad k(a,a)=0.
\end{aligned}
\tag{S29}
\]

The integral identity follows by integrating the difference between the arithmetic interpolation and its reversed weighted harmonic mean; explicitly
\(((1-s)a+sb)-ab/((1-s)b+sa)
=s(1-s)(a-b)^2/((1-s)b+sa)\), followed by \(s\mapsto1-s\) where needed. Each matrix coefficient in (S28) is the squared Hilbert--Schmidt norm \(\|\Pi_iX\Pi_j\|_2^2\), hence nonnegative. The actual spectral weights, including all multiplicities, remain in \(k\).

The kernel is a weighted commutator form. In particular,

\[
Q_E=D\int_0^1s(1-s)
\left\langle[J,X],
\bigl[(1-s)L_J+sR_J\bigr]^{-1}[J,X]
\right\rangle_{\rm HS}\,ds,
\tag{S29a}
\]

where \(L_J(Y)=JY\), \(R_J(Y)=YJ\), and \(\langle Y,Z\rangle_{\rm HS}=\operatorname{Tr}Y^\dagger Z\). Both multiplication maps are positive and commute as superoperators. Their joint eigenvalues are \((h_i,h_j)\), so (S29a) is exactly (S28)--(S29), including the anti-Hermitian commutator's squared absolute matrix entries.

In particular,

\[
\frac{D}{6h_{\max}}\|[J,X]\|_2^2
\le Q_E\le
\frac{D}{6h_{\min}}\|[J,X]\|_2^2,
\tag{S30}
\]

because \(\int_0^1s(1-s)ds=1/6\). These coarse endpoint bounds can be exponentially loose; (S28), rather than (S30), is the exact logarithmic object.

Substituting \(g_E=g_A-Q_E\) into the true score Hessian (B43) yields

\[
\boxed{\ln2\,t''(\tau;\Delta)
=3g_A-2g_B-2Q_E.}
\tag{S31}
\]

If a flat input is a local maximizer on its support, every such direction must satisfy

\[
Q_E\ge\tfrac32g_A-g_B\ge\tfrac12g_A.
\tag{S32}
\]

The final inequality uses BKM DPI \(g_B\le g_A\). Thus a maximizing flat support requires a quantitative noncommutativity property of the actual full Gram matrix with every logical traceless observable. This is stronger information than the exact error algebra having a trivial center, but it is currently a **necessary optimizer condition**, not a proved upper bound on the size or rate of that support.

For a nonflat input, (S25) instead gives \(g_E=g_A+Q_A-Q_E\), and the signed Hessian is \(3g_A-2g_B+2Q_A-2Q_E\). Keeping the input discrepancy is essential. A future use of this representation would have to connect the allowed \(Q_E\) to external local reoptimization or a finite support change; mere evaluation of the kernel does not produce the missing summable compensation.

There is also an exact finite relative-entropy consequence, useful for identifying rather than bounding the remaining term. Let \(\pi=I_D/D\), let \(\rho\) be any state on this code, put \(\Delta=\rho-\pi\), and \(\tau_s=\pi+s\Delta\). For \(s<1\), \(\tau_s\) commutes with \(\Delta\), so \(Q_{\tau_s}(\Delta)=0\). Combining (S25) with the BKM integral (B41) gives

\[
\boxed{D(\rho\Vert\pi)-D(\Phi\rho\Vert\Phi\pi)
=\frac1{\ln2}\int_0^1(1-s)
 Q_{\Phi\tau_s}(\Phi\Delta)\,ds.}
\tag{S33}
\]

The integrand uses the actual varying output spectrum, not the fixed \(J\) at \(s=0\). It is nonnegative: in any state eigenbasis, RLD minus BKM has coefficient
\((a+b)/(2ab)-(\ln a-\ln b)/(a-b)\ge0\), by the same integral identity as (S29) divided by \(ab\). Moreover \(Q_{\Phi\tau_s}(\Phi\Delta)=g_{\tau_s}(\Delta)-g_{\Phi\tau_s}(\Phi\Delta)\le g_{\tau_s}(\Delta)\), so its weighted integral is finite, even if \(\rho\) is singular. This justifies the endpoint limit without separately integrating divergent terms.

Equation (S33) expresses the true Umegaki contraction defect as an integrated, fully weighted noncommutativity term. It is a dictionary at the correct entropy level, but is still an exact identity. A uniform effective estimate or a local coding comparison for this integral remains unproved.
