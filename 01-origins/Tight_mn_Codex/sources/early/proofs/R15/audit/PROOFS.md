# Round15 independent audit proofs: real noise response and complementary folding

All logarithms below are base2. No priority claim. The complete singlet domain of the project is always embedded into the original physical qubits; several facts below are stronger and hold for every physical density matrix. The historical rate reduction is not proved here.

## D1. Canonical physical reference, with all environment coordinates retained

Let \(\rho\) be any state on \(L\) physical qubits, let \(\upsilon=I/2^L\), and let \(|\psi\rangle_{RA}\) be a full purification. For a product Pauli law \(w_{\boldsymbol p}\), choose
\[
W_{\boldsymbol p}=\sum_P\sqrt{w_{\boldsymbol p}(P)}P\otimes|P\rangle_E,
\quad B_{\boldsymbol p}=\Phi_{\boldsymbol p}(\rho),
\quad E_{\boldsymbol p}=\Phi^c_{\boldsymbol p}(\rho).
\tag{D1}
\]
Here \(\boldsymbol p=(p_1,\ldots,p_L)\in[0,3/4]^L\), with probability \(1-p_j\) of identity and \(p_j/3\) of each nonidentity Pauli. Set
\[
H(\boldsymbol p)=\sum_j h_4(p_j),\quad c=L-S(\rho),
\quad D_B(\boldsymbol p)=D(B_{\boldsymbol p}\Vert\upsilon),
\quad D_E(\boldsymbol p)=D(E_{\boldsymbol p}\Vert\Phi^c_{\boldsymbol p}(\upsilon)).
\tag{D2}
\]
Pauli Hilbert--Schmidt orthogonality gives \(\Phi^c_{\boldsymbol p}(\upsilon)=\operatorname{diag}w_{\boldsymbol p}\). The actual complementary output has the same diagonal, because \(P^\dagger P=I\). Hence
\[
D_B=L-S(B),\qquad D_E=H(\boldsymbol p)-S(E),
\qquad 0\le D_B,D_E\le c.
\tag{D3}
\]
The upper bounds are data processing of \(D(\rho\Vert\upsilon)=c\). Vanishing Pauli weights at endpoints are handled by deleting their zero coordinates; equivalently by continuity from the interior. The full purification and purity of \(RBE\) give
\[
\ell_{\boldsymbol p}(\rho):=I(R:E)=S(\rho)-I_c(\rho,\Phi_{\boldsymbol p})
=H(\boldsymbol p)-c-D_E(\boldsymbol p)+D_B(\boldsymbol p).
\tag{D4}
\]

## D2. Opposite monotonicities of Bob and environment distinguishability

Suppose \(\boldsymbol q\ge\boldsymbol p\) coordinatewise. For every \(p_j<3/4\), define
\[
r_j=\frac{q_j-p_j}{1-4p_j/3}\in[0,3/4].
\tag{D5}
\]
The qubit Bloch multiplier of \(\mathcal N_p\) is \(1-4p/3\), so
\(\mathcal N_{q_j}=\mathcal N_{r_j}\circ\mathcal N_{p_j}\).
Thus \(\Phi_{\boldsymbol q}=\mathcal M\circ\Phi_{\boldsymbol p}\), with \(\mathcal M=\bigotimes_j\mathcal N_{r_j}\). All these channels fix \(\upsilon\); therefore
\[
D_B(\boldsymbol q)\le D_B(\boldsymbol p).
\tag{D6}
\]
For the complementary inequality it is essential to use a real sequential dilation, rather than equate error-label bases. Let \(U_1:A\to B_1E_1\) dilate \(\Phi_{\boldsymbol p}\), and let \(U_2:B_1\to B_2F\) dilate \(\mathcal M\). Their composition has complementary output \(E_1F\). Stinespring uniqueness supplies an environment isometry from a minimal complement of \(\Phi_{\boldsymbol q}\) into this sequential complement. Composing that isometry with \(\operatorname{Tr}_F\) yields a channel \(\mathcal T\) such that, for all inputs \(X\),
\[
\mathcal T(\Phi^c_{\boldsymbol q}(X))=\Phi^c_{\boldsymbol p}(X).
\tag{D7}
\]
For the canonical physical complements in the interior, both are minimal because all Pauli Kraus operators are nonzero and linearly independent. At endpoints the assertion follows by restricting to their support or by continuity. Apply D7 to both \(\rho\) and the SAME physical \(\upsilon\), then data processing gives
\[
D_E(\boldsymbol q)\ge D_E(\boldsymbol p).
\tag{D8}
\]
The reference output is transported along the actual channel \(\mathcal T\); it is not an independently chosen marginal. No environment has been deleted from the original leakage definition.

## D3. All-input entropy-coordinate response bound

Bob postprocessing makes \(I(R:B)\) nonincreasing. Since \(I(R:B)+I(R:E)=2S(\rho)\), it follows that \(\ell\) is nondecreasing. Subtract D4 at the two parameter vectors and use D6--D8:
\[
\boxed{0\le\ell_{\boldsymbol q}(\rho)-\ell_{\boldsymbol p}(\rho)
\le H(\boldsymbol q)-H(\boldsymbol p).}
\tag{D9}
\]
More precisely the slack is the sum of two genuine data-processing defects,
\[
H(\boldsymbol q)-H(\boldsymbol p)-[\ell_{\boldsymbol q}-\ell_{\boldsymbol p}]
=[D_E(\boldsymbol q)-D_E(\boldsymbol p)]
+[D_B(\boldsymbol p)-D_B(\boldsymbol q)]\ge0.
\tag{D10}
\]
This holds for every physical mixed input, all complete references, all dimensions of its support, and hence for every legal encoded singlet input. There is no stabilizer, flat spectrum, nearoptimizer, or iid-input assumption.

In particular, for equal noise on all sites and \(0\le p\le q\le3/4\),
\[
0\le\ell_q-\ell_p\le L[h_4(q)-h_4(p)],
\quad0\le t_p-t_q\le2L[h_4(q)-h_4(p)].
\tag{D11}
\]
The entropy coordinate \(a=h_4(p)/2\) increases continuously from0 to1. Define
\(F_\rho(a)=\ell_{p(a)}(\rho)/(2L)\).
For all \(a_2\ge a_1\),
\[
0\le F_\rho(a_2)-F_\rho(a_1)\le a_2-a_1.
\tag{D12}
\]
Therefore \(F_\rho\) is absolutely continuous, has an almost-everywhere derivative \(g_\rho\in[0,1]\), and
\[
\ell_0=0,\quad\ell_{3/4}=2S(\rho),\qquad
\boxed{\int_0^1 g_\rho(a)\,da=S(\rho)/L.}
\tag{D13}
\]
The second endpoint uses the full replacer channel, whose complement contains a reversible copy of the input. Equivalently \(I(R:B)=0\) there. This is a quantum-information response area theorem for arbitrary mixed input. For a maximally mixed stabilizer-code input \(S(\rho)=k\), the area is the code rate, agreeing with the scope in Mandal--Gökduman--Pfister. Here it is proved without classical correction-class variables. It is NOT a claim that every allowed curve is physically realizable, or that the area or slope locates its leakage threshold.

## D4. Exact complementary depolarizing channel and involution

This actual channel identity is Lemma21 of the primary paper arXiv2610.22710v1; we independently reconstruct it here. Let \(\sigma_0=I,\sigma_1=X,\sigma_2=Y,\sigma_3=Z\), and let
\(\alpha=\sqrt{1-p},\ \beta=\sqrt{p/3}\).
Let \(|\phi\rangle=(|00\rangle+|11\rangle)/\sqrt2\), and \(|\psi_e\rangle=(\sigma_e\otimes I)|\phi\rangle\). Choose the physical environment split \(E=E_1E_2\) by
\[
W_p=\alpha I\otimes|\psi_0\rangle
+\beta\sum_{e=1}^3\sigma_e\otimes|\psi_e\rangle.
\tag{D14}
\]
This is only a unitary change of basis of the canonical four-dimensional environment. Since
\(\operatorname{Tr}_{E_2}|\psi_e\rangle\langle\psi_f|=\sigma_e\sigma_f/2\),
\[
\operatorname{Tr}_{E_2}\Phi_p^c(X)
=\frac12\sum_{e,f}\sqrt{w_ew_f}\operatorname{Tr}(\sigma_f\sigma_eX)\sigma_e\sigma_f.
\tag{D15}
\]
Write \(X=(\operatorname{Tr}X)I/2+\sum_{a=1}^3\operatorname{Tr}(\sigma_aX)\sigma_a/2\). The identity coefficient in D15 is unchanged, while every nonidentity coefficient has multiplier
\[
\theta(p)=2\alpha\beta+2\beta^2.
\tag{D16}
\]
For example the four ordered pairs \((e,f)\) with \(e+f=a\) contribute \(2\alpha\beta+2\beta^2\). Pauli commutation phases in the trace and product cancel. Consequently, as LINEAR MAPS on all operators,
\[
\boxed{\operatorname{Tr}_{E_2}\Phi_p^c=\mathcal N_{f(p)},\qquad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.}
\tag{D17}
\]
This identity therefore extends to entangled inputs and arbitrary reference systems, and tensorizes site by site. No environmental half is forgotten in the original complement; D17 describes a lawful subsequent processing used for data processing.

For \(0\le p\le3/4\), define
\[
\alpha'=\frac{\alpha+3\beta}{2},\quad\beta'=\frac{\alpha-\beta}{2}.
\tag{D18}
\]
Both are nonnegative, \(\alpha'^2+3\beta'^2=1\), and \(f(p)=3\beta'^2\). The linear transformation D18 squares to the identity. Thus \(f(f(p))=p\), and it is decreasing. Its unique fixed point is \(p=1/4\). In particular \(f(p)\ge p\) for \(0\le p\le1/4\).

## D5. Full-reference folding and the complete missing term

For any \(L\)-qubit physical input \(\rho\), let the actual p-noise environment be \(E_1^LE_2^L\) as in D14. Set
\[
C_p(\rho)=I(R:E_2^L\mid E_1^L)\ge0.
\tag{D19}
\]
Because the original global state \(RB^LE_1^LE_2^L\) is pure,
\(I_c(R\rangle E_1^LE_2^L)=-I_c(R\rangle B^L)\). On the other hand,
\[
I_c(R\rangle E_1^LE_2^L)-I_c(R\rangle E_1^L)
=I(R:E_2^L\mid E_1^L)=C_p(\rho).
\tag{D20}
\]
By D17 the retained half is precisely the q-noise output for the SAME input, with \(q=f(p)\). Thus
\[
\boxed{I_c(\rho,\Phi_p)+I_c(\rho,\Phi_q)=-C_p(\rho)\le0,}
\tag{D21}
\]
or equivalently \(\ell_p+\ell_q=2S(\rho)+C_p(\rho)\). Equality means that this particular conditional mutual information vanishes; it does not imply a dimension-small quantum memory, a single recovery map for all inputs, or that q-output equals the whole complement.

For \(0\le p\le1/4\), set
\[
\Delta H=L[h_4(q)-h_4(p)],\quad
\Delta_E=D_E(q)-D_E(p)\ge0,\quad
\Delta_B=D_B(p)-D_B(q)\ge0.
\tag{D22}
\]
D4 gives \(I_{c,p}-I_{c,q}=\ell_q-\ell_p=\Delta H-\Delta_E-\Delta_B\). Together with D21 this proves the exact three-defect formula
\[
\boxed{2I_{c,p}(\rho)=\Delta H-\Delta_E-\Delta_B-C_p(\rho).}
\tag{D23}
\]
In particular
\[
\boxed{I_{c,p}(\rho)\le\frac L2[h_4(f(p))-h_4(p)].}
\tag{D24}
\]
It holds at every blocklength, for ALL physical inputs and hence for the full singlet input. The usual regularized coherent-information formula would yield the same capacity upper bound. The formula of the scalar upper matches Theorem23 of arXiv2610.22710v1, which is stated there for stabilizer code families. We make no priority or best-known-bound claim; its scalar value is generally loose and established depolarizing upper bounds can be stronger.

For the project's tilted score, D23 gives
\[
\boxed{t_p(\rho)=\Delta H-S(\rho)-\Delta_E-\Delta_B-C_p(\rho).}
\tag{D25}
\]
Combining D25 with \(t_p\le S(\rho)\) also yields \(t_p\le\Delta H/2\). This does not prove the final tight rate. It exposes three costs that may depend extensively on the input and cannot be independently dropped in a tight argument.

## D6. A real calibration: the discarded environment half is extensive

For the full physical maximally mixed input \(\upsilon\), \(D_E=D_B=0\) at every noise. Since \(I_{c,p}(\upsilon)=L[1-h_4(p)]\), D21 gives
\[
C_p(\upsilon)=L[h_4(p)+h_4(f(p))-2].
\tag{D26}
\]
This coefficient is nonnegative by the real-channel proof of D19--D21. It vanishes at noiseless/replacer paired endpoints and is positive, for example, at the antidegradable fixed point where it is \(2[h_4(1/4)-1]>0\). Thus retaining only the complementary clone can discard linear conditional information; channel-family closure is not response closure.

For the actual full singlet flat input \(\rho_n=V_n(I_{d_n}/d_n)V_n^\dagger\), put \(c_n=n-\log d_n\). D3 and the identity
\(I_{c,p}=n[1-h_4(p)]+D_E(p)-D_B(p)\) imply
\[
|C_p(\rho_n)-n[h_4(p)+h_4(f(p))-2]|\le2c_n=O(\log n).
\tag{D27}
\]
Also \(0\le\Delta_E,\Delta_B\le c_n\). This transfers the physical calibration to the actual complete-singlet sequence with an explicit dimension error. It does not say these flat states are optimal; Round14 showed they are asymptotically suboptimal in the positive hashing-rate region.

## D7. Why separate complete entropy-production bounds do not close the signed response

Suppose a local depolarizing semigroup is generated by \(T_j-\operatorname{id}\), where \(T_j\) replaces site j by the maximally mixed qubit. For faithful states, its entropy production is
\[
J_j(\omega)=D(\omega\Vert T_j\omega)+D(T_j\omega\Vert\omega).
\tag{D28}
\]
Indeed \(\frac d{ds}S(\omega_s)=\operatorname{Tr}[(\omega-T_j\omega)\log\omega]\), while \(\operatorname{Tr}[(\omega-T_j\omega)\log(T_j\omega)]=0\) by the conditional-expectation property; expanding the two relative entropies proves D28. With a passive reference,
\[
\frac d{ds}S(R\mid B)_{\omega_s}
=\sum_j[J_j(\omega_{RB})-J_j(\omega_B)]\ge0.
\tag{D29}
\]
Nonnegativity follows by tracing R in BOTH directions of each relative entropy. However, two lower bounds \(J_{RB}\ge\alpha D_{RB}\) and \(J_B\ge\alpha D_B\) cannot be subtracted to conclude \(J_{RB}-J_B\ge\alpha(D_{RB}-D_B)\). In general algebra this implication is false; the negative term needs an upper bound or a shared-defect argument. For R independent of B, both differences vanish even when both unconditioned productions are arbitrarily nonzero. Complete MLSI constants handle ancillary dimensions, but they do not eliminate this signed-difference issue.

At nonfaithful initial encoded inputs D28 can contain infinities. The finite-channel identities D9--D25 avoid an \(\infty-\infty\) subtraction. A differential proof must regularize first, or establish the finite integral identity before taking derivatives almost everywhere.

## D8. What is and is not settled

PROVED: an all-input uniform entropy-coordinate response law; an exact real complement involution; a full-reference three-defect folding identity; finite-block scalar converse and a calibration of extensive discarded information. These facts do not classify encodings and do not require a small conditional state.

OPEN: a physical lower bound on the combined defects strong enough on original nearmaximizers to match a certified achievable rate, or an effective joint-vs-local response comparison with summable fusion error. Neither the area law, nor exact family closure, nor the scalar upper above supplies it. No proof that the actual capacity interval narrows beyond best known upper bounds is asserted.

## D9. Independent audit of B's two-sided conditional entropy-production theorem

This section independently proves the comparison proposed by B. Its imported ingredient is Frenkel, *Quantum*7:1102(2023), Theorem6, read in the primary journal PDF. It is a comparison of DATA-PROCESSING DEFECTS, not merely of two relative entropies.

Let \(\mathcal T\) be a positive trace-preserving linear map, and assume density matrices \(\rho,\sigma\) obey
\[
0<a\le1\le b<\infty,\qquad a\sigma\le\rho\le b\sigma.
\tag{D30}
\]
This ensures they have the same support, their images also have the same support, and all relative entropies below are finite. Define
\[
G_{\mathcal T}(\rho,\sigma)=D(\rho\Vert\sigma)-D(\mathcal T\rho\Vert\mathcal T\sigma),
\quad X_t=(1-t)\rho+t\sigma,
\quad v(t)=\operatorname{Tr}(X_t)_--\operatorname{Tr}(\mathcal T X_t)_-.
\tag{D31}
\]
For a Hermitian X, \(\operatorname{Tr}X_-=(\|X\|_1-\operatorname{Tr}X)/2\). Positivity and trace preservation imply \(\|\mathcal TX\|_1\le\|X\|_1\): write \(X=X_+-X_-\) and use the triangle inequality and positivity. Hence \(v(t)\ge0\). Frenkel's identity, converted from natural logarithms to bits, gives
\[
G_{\mathcal T}(\rho,\sigma)=\frac1{\ln2}\int_{\mathbb R}\frac{v(t)}{|t|(t-1)^2}\,dt.
\tag{D32}
\]
The trace correction cancels under \(\mathcal T\). The swap of \(\rho,\sigma\) is precisely \(t\mapsto1-t\), with the SAME nonnegative v. Its kernel ratio is
\[
\frac{w(1-t)}{w(t)}=\frac{|t-1|}{|t|},\qquad w(t)=\frac1{|t|(t-1)^2}.
\tag{D33}
\]
By D30, \(X_t\ge0\) for
\(-a/(1-a)\le t\le b/(b-1)\); the endpoints at \(a=1\) or \(b=1\) are interpreted by limits (in either case trace1 forces \(\rho=\sigma\), and both G vanish). To check the left interval, for \(t<0\),
\[
X_t\ge[a+(1-a)t]\sigma.
\]
To check the right interval, for \(t>1\),
\[
X_t\ge[1-t+t/b]\rho.
\]
The middle \([0,1]\) is a positive convex combination. Thus v vanishes on that interval. Outside it,
\[
\frac1b\le\frac{|t-1|}{|t|}\le\frac1a.
\tag{D34}
\]
Integrating the shared positive kernel proves
\[
\boxed{\frac1bG_{\mathcal T}(\rho,\sigma)
\le G_{\mathcal T}(\sigma,\rho)
\le\frac1aG_{\mathcal T}(\rho,\sigma).}
\tag{D35}
\]

Now let \(\omega_{RB}\) be the result of applying actual p-noise to site j of any prior state, with arbitrary passive quantum systems. Write \(T_j\) for replacement of that qubit by \(I/2\). Direct Pauli coefficient comparison gives, in completely positive order,
\[
\frac{4p}{3}T_j\le\mathcal N_{p,j}\le4(1-p)T_j,
\qquad0<p\le3/4.
\tag{D36}
\]
Indeed \(T_j=\tfrac14\sum_{e=0}^3\operatorname{Ad}_{\sigma_e,j}\); subtracting the left side leaves identity coefficient \(1-4p/3\), while subtracting \(\mathcal N_p\) from the right side leaves nonidentity coefficients \(1-4p/3\). Every remainder is CP, including under the full reference. Since \(T_j\mathcal N_{p,j}=T_j\), D36 yields
\[
a\sigma\le\omega\le b\sigma,
\quad\sigma=T_j\omega,\quad a=4p/3,\quad b=4(1-p).
\tag{D37}
\]
Apply D35 to \(\mathcal T=\operatorname{Tr}_R\). Its forward defect equals
\[
G_{\operatorname{Tr}_R}(\omega,T_j\omega)
=S(B_j\mid B_{\ne j})-S(B_j\mid RB_{\ne j})
=I(R:B_j\mid B_{\ne j})_\omega.
\tag{D38}
\]
Let \(\kappa_j=J_j(\omega_{RB})-J_j(\omega_B)\), where J is D28. The two terms in each J form exactly the forward and reverse defects. Therefore the signed production has the dimension-independent, full-reference bound
\[
\boxed{\left(1+\frac1{4(1-p)}\right)I(R:B_j\mid B_{\ne j})
\le\kappa_j
\le\left(1+\frac3{4p}\right)I(R:B_j\mid B_{\ne j}).}
\tag{D39}
\]
This is stronger than merely stating that \(\kappa_j\ge0\). It controls the same signed difference that separate CMLSI inequalities could not be subtracted to control. All entropies in D38--D39 are bits; no extra \(\ln2\) remains because both defect integrals carry the same conversion factor.

For \(p=p(s)=\frac34(1-e^{-s})\), \(\partial_s\omega=\sum_j(T_j-\operatorname{id})\omega\). Hence
\[
\frac d{ds}\ell_{p(s)}=\sum_j\kappa_j,
\quad-\frac d{ds}t_{p(s)}=2\sum_j\kappa_j,
\tag{D40}
\]
at positive s, with the finite integral interpretation avoiding singular initial inputs. Since \(dp/ds=(3-4p)/4\), the p-derivative is \(4/(3-4p)\sum_j\kappa_j\). D39 does not imply that this sum is controlled by a few scalar state variables, nor that the joint-vs-local response difference is small. Those are additional global physical questions.

## D10. The other environment marginal is entanglement breaking, yet its conditional contribution is extensive

Root proposed the following check; the calculation here is independent. In the same Bell environment D14, tracing \(E_1\) instead gives
\[
\operatorname{Tr}_{E_1}\Phi_p^c(X)
=\mathcal T_{\kappa(p)}(X):=\kappa(p)X^{\mathsf T}+[1-\kappa(p)]\operatorname{Tr}(X)I/2,
\quad\kappa(p)=2\beta(\alpha-\beta).
\tag{D41}
\]
The partial Bell matrix is now \((\sigma_f\sigma_e)^{\mathsf T}/2\). The two identity--Pauli ordered pairs contribute \(+2\alpha\beta\), while the two distinct nonidentity pairs contribute \(-2\beta^2\), proving D41 on the complete Pauli operator basis. On \([0,3/4]\), \(\alpha\ge\beta\), so \(\kappa\ge0\); moreover
\[
1-3\kappa=(\alpha-3\beta)^2\ge0.
\tag{D42}
\]
Thus \(0\le\kappa\le1/3\). Entanglement breaking can be proved constructively. Let \(|a,s\rangle\) be the \(s\in\{\pm1\}\) eigenvector of Pauli \(a\in\{x,y,z\}\). The six effects \(M_{a,s}=|a,s\rangle\langle a,s|/3\) sum to I, and direct Bloch expansion gives
\[
\sum_{a,s}\operatorname{Tr}(M_{a,s}X)|a,s\rangle^*\langle a,s|^*
=\frac{X^{\mathsf T}+\operatorname{Tr}(X)I}{3}
=\mathcal T_{1/3}(X).
\tag{D43}
\]
The map \(\mathcal T_{\kappa}=3\kappa\mathcal T_{1/3}+(1-3\kappa)\mathcal T_0\) is a convex mixture of measure-and-prepare maps, so it is EB. Equivalently its normalized Choi matrix is
\[
J(\mathcal T_\kappa)=\kappa F/2+(1-\kappa)I_4/4,
\tag{D44}
\]
with eigenvalues \((1+\kappa)/4\) of multiplicity3 and \((1-3\kappa)/4\) of multiplicity1. These spectra also independently check complete positivity. The measure-and-prepare proof avoids assuming a dimensional PPT criterion.

Nevertheless D26--D27 show that \(C_p=I(R:E_2^L\mid E_1^L)\) is generally linear in L, including for the actual complete-singlet flat input. Thus an EB MARGINAL is not a license to discard its contribution conditional on a correlated quantum system. This is a real physical calibration at all blocklengths; it does not prove this cost is large or small on original nearmaximizers.

## D11. Effective regularity of optimized values, without changing input domain

D11 is pointwise for every input from a fixed allowed set. Maximizing within the SAME allowed set gives
\[
0\le a_n(p)-a_n(q)\le2n[h_4(q)-h_4(p)]\quad(p\le q),
\tag{D45}
\]
and the same normalization per qubit for every finite joint domain. For ordinary coherent information, pointwise D9 gives
\[
0\le\max_\rho I_c(\rho,\mathcal N_p^{\otimes L})-
\max_\rho I_c(\rho,\mathcal N_q^{\otimes L})
\le L[h_4(q)-h_4(p)].
\tag{D46}
\]
Passing to the regularized capacity formula yields
\[
\boxed{0\le Q(\mathcal N_p)-Q(\mathcal N_q)\le h_4(q)-h_4(p).}
\tag{D47}
\]
This is a universal effective noise-coordinate regularity statement, not a computable capacity bracket at one p. It does not need the singlet operational reduction. In particular, tighter discretization in p is justified, but no mesh of unknown capacity values becomes known automatically.

## D12. A strictly positive, explicit discarded-half coefficient at every interior noise

No equality classification for an uncertainty theorem is needed. In dimension4 let
\[
x=(\alpha,\beta,\beta,\beta)^T,\quad y=Hx/2,
\quad\varrho=|x\rangle\langle x|,\quad\varsigma=\operatorname{diag}(x_i^2),
\tag{D48}
\]
where H is the real Hadamard matrix with first row all1 and the other rows of sum0. Let \(\Delta_H\) dephase in the Hadamard basis. Mutual unbiasedness gives
\[
\Delta_H\varsigma=I_4/4,\quad
\Delta_H\varrho=\operatorname{diag}_H(y_i^2),\quad
G_{\Delta_H}(\varrho,\varsigma)=h_4(p)+h_4(f(p))-2.
\tag{D49}
\]
For \(0<p<3/4\), both probability distributions have full support. Put
\[
m=\min_i y_i^2=f(p)/3>0,\quad
A=1-\operatorname{Tr}\varsigma^2
=1-(1-p)^2-p^2/3>0.
\tag{D50}
\]
For \(t=-u\) and \(0<u<m\), the measured pencil remains positive:
\[
\Delta_H[(1+u)\varrho-u\varsigma]
=(1+u)\operatorname{diag}_H(y_i^2)-uI_4/4
\succeq(m-u/4)I_4\succeq3mI_4/4.
\tag{D51}
\]
Meanwhile the projection \(\Pi=I_4-\varrho\) gives
\[
\operatorname{Tr}\Pi[(1+u)\varrho-u\varsigma]=-uA.
\]
Since \(\operatorname{Tr}X_-\ge-\operatorname{Tr}\Pi X\) for any projection, the premeasurement negative-part trace is at least uA. Thus the positive DPI-defect integrand in D32 is at least uA on \(-m<t<0\). Integrate only that interval to obtain
\[
\boxed{h_4(p)+h_4(f(p))-2
\ge\frac{A}{\ln2}\int_0^m\frac{du}{(1+u)^2}
=\frac{A m}{(1+m)\ln2}>0.}
\tag{D52}
\]
This bound is explicit and uniformly positive on every fixed compact interval inside \((0,3/4)\). It tends to zero at the paired noiseless/replacer endpoints, as required. Together with D27, it proves the discarded-half CMI is extensive on the actual singlet flat family at ANY fixed interior noise, with a computable threshold determined by the displayed dimension error. It remains an all-input calibration, not a nearoptimizer obstruction.

## D13. Independent scope and certificate audit of A/C

A's optimal heralding success theorem is valid in its declared scope. An environment CPTNI recovery \(\mathcal R\circ\Phi^c=s\operatorname{id}_d\) produces a successful Choi state with pure R/recovered-input marginal. Its full successful state must factor as \(s\Phi_{RQ'}\otimes\sigma_B\). Hence the successful Bob subchannel is \(s\operatorname{Tr}(\cdot)\sigma_B\), a CP subchannel of the original Pauli channel. Against any normalized Bell error vector, its normalized Choi expectation is \(s/d^2\), while the original expectation is \(w_P\). Positivity forces \(s\le d^2\min_Pw_P\), attained by A's diagonal filter. This does not optimize recovery restricted to a singlet code or only a logical subsystem.

A's full-positive-weight congruence preserves separability and PPT because both the filter and its inverse are local invertible congruences on the environment. At the uniform Pauli law the complement is unitarily the physical input tensored with a maximally mixed ancillary system. It follows that the singlet 1/2/3-fragment onset statement is exact: singleton joint reference state is product, pair joint reference state is separable, and three fragments can support NPT multiplicity correlations. Success probability \((4p/3)^3\) is paid in the negativity bound. The normalized complete-singlet coefficient \((n+2)/[4(n-1)]\) and its \(1/4\) limit are correct. None proves positive complementary quantum capacity or a final rate gap.

For C, independent algebraic construction in `verify_intervention_algebra.py` verifies the four-spin singlet projector, x/z Pauli-weight2/4 decompositions, y chirality decomposition and all squared norms. Its nine exact checks pass. The script shares only C's rational field arithmetic, not the Pauli expansion construction. Replaying C's two standard-library checks rebuilds all18 actual-channel characteristic blocks, all ordinary A enumerators, and every entropy interval using rational Sturm chains and bounded logarithm series. These checks pass.

The complete-channel purity equalities follow analytically: Bob purity is \(2^{-n}\sum_w A_w\lambda^{2w}\), and full-environment purity is \(\sum_w A_w a^{n-w}b^w\), where a,b are the real difference-error probabilities. Thus x/z ordinary A equality suffices at ALL p. The certified positive score difference at \(p_0=1/16\) is
\[
0.000717782879<t_x-t_z<0.000717782880.
\tag{D53}
\]
The existence proof can legitimately use this rational parameter. It is not a numerical proof of an all-p converse. Legal product-singlet embeddings amplify D53 linearly while preserving the claimed whole input spectrum, ordinary quadratic enumerators, whole purity-versus-noise curves and total-spin probabilities. Consequently these retained data cannot universally reconstruct the score with o(n) error. The example does not rule out conservative upper bounds from those data or claims restricted to actual nearoptimizers.

## D14. A stronger necessary condition on true nearoptimizers, independently audited

Root proposed this consequence; its proof is independently checked here. It uses the inherited \(a_n/n\to Q(\mathcal N_p)\) and the known quantum coding theorem, so it is a new inference within the adopted model, not a new proof of that historical rate reduction.

For every physical n-qubit input, the standard coherent-information coding theorem applied to n uses treated as one channel gives
\[
I_c(\rho,\mathcal N_p^{\otimes n})\le nQ(\mathcal N_p).
\tag{D54}
\]
Equivalently it follows directly from the regularized coherent-information capacity formula. Suppose \(t_p(\tau_n)\ge a_n-r_n\), \(r_n=o(n)\). Set \(\Delta_n=nQ-a_n\ge0\), so \(\Delta_n=o(n)\). Since \(t=I_c-\ell\),
\[
\boxed{0\le\ell_p(\tau_n)\le\Delta_n+r_n=o(n),\qquad
S(\tau_n)=t_p+2\ell_p=nQ+o(n).}
\tag{D55}
\]
Thus \((n-S(\tau_n))/n\to1-Q\), a stronger asymptotic entropy statement than the interval established in Round14. For true joint nearoptimizers on \(A_n\otimes A_n\), replace n by2n and use the inherited joint normalized limit.

In the actual Bell environment,
\[
\ell_p=I(R:E_1^n)+C_p,
\]
so D55 implies \(C_p=o(n)\) and \(I(R:B_{f(p)})=o(n)\), although neither need be o(1). Consequently
\[
\ell_{f(p)}=2S(\tau_n)-I(R:B_{f(p)})=2nQ+o(n).
\tag{D56}
\]
Monotonicity bounds the entire region below the operating noise:
\[
\sup_{0\le q\le p}\ell_q(\tau_n)/n\le\ell_p(\tau_n)/n\to0.
\tag{D57}
\]
The integrated true conditional production on \([p,f(p)]\) is \(2nQ+o(n)\). Below p its total is o(n), and by D39 the integrated conditional-mutual-information profile is also o(n). This does not prove an immediate transition at p, or a small pointwise derivative there.

This upgrades the interpretation of all-input counterexamples: flat singlet states and A's product witnesses with extensive \(C_p\) are automatically excluded from the true nearoptimizer class. One cannot use their extensive discard cost as evidence that true nearoptimizers must retain that same cost. Conversely, D55 does not give global trace-distance decoupling because o(n) mutual information may diverge. Its error \(\Delta_n=nQ-a_n\) is unknown and lacks an effective convergence rate; invoking D55 to provide that very rate would be circular. Final finite-block tightness and the effective physical fusion tail remain OPEN.
