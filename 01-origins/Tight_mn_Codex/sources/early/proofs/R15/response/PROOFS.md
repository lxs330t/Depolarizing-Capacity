# B: actual noise response with an arbitrary quantum memory

All information quantities are in bits. Natural logarithms appear only in the semigroup time. No claim of priority is made. The integral representation used below is an existing theorem of Frenkel; its application to a difference of data-processing defects is reconstructed here.

## B1. A comparison theorem for forward and reverse data-processing defects

Let \(T\) be a positive trace-preserving linear map between finite matrix algebras. For two states \(\rho,\sigma\) whose relative entropies are finite, set
\[
g_T(\rho,\sigma)=D(\rho\Vert\sigma)-D(T\rho\Vert T\sigma)\ge0.
\tag{B1}
\]
Suppose
\[
0<a\le1\le b<\infty,\qquad a\sigma\preceq\rho\preceq b\sigma.
\tag{B2}
\]
The common support may be restricted before applying the formulas. Then
\[
\boxed{\frac1b g_T(\rho,\sigma)\le g_T(\sigma,\rho)\le\frac1a g_T(\rho,\sigma).}
\tag{B3}
\]
The constants do not depend on either matrix dimension.

**Proof.** For a Hermitian matrix \(X\), write \(X_-\) for its negative part. A positive trace-preserving map contracts the trace norm of Hermitian matrices: with \(X=X_+-X_-\), the triangle inequality gives
\[
\|TX\|_1\le\operatorname{Tr}T X_++\operatorname{Tr}T X_-=\|X\|_1.
\]
Since \(\operatorname{Tr}X_-= (\|X\|_1-\operatorname{Tr}X)/2\),
\[
\operatorname{Tr}(TX)_-\le\operatorname{Tr}X_-.
\tag{B4}
\]
For \(X_t=(1-t)\rho+t\sigma\), define the nonnegative function
\[
F_T(t)=\operatorname{Tr}(X_t)_--\operatorname{Tr}(T X_t)_-\ge0.
\tag{B5}
\]
Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7,1102(2023), arxiv2208.12194v4, Theorem6, states in natural units that relative entropy is the integral of the negative part of this pencil. For normalized states the trace correction vanishes. Subtracting its two finite nonnegative integrals and changing to bits yields
\[
g_T(\rho,\sigma)=\frac1{\ln2}\int_{\mathbb R}
\frac{F_T(t)}{|t|(t-1)^2}\,dt.
\tag{B6}
\]
For the reversed pair, change variable \(t\mapsto1-t\). Thus
\[
g_T(\sigma,\rho)=\frac1{\ln2}\int_{\mathbb R}
\frac{F_T(t)}{|1-t|t^2}\,dt.
\tag{B7}
\]
The ratio of the second kernel to the first is
\[
\frac{|t|(t-1)^2}{|1-t|t^2}=\frac{|t-1|}{|t|}.
\tag{B8}
\]
For \(0\le t\le1\), \(X_t\succeq0\), so \(F_T(t)=0\). For \(t<0\), the lower comparison in(B2) gives
\[
X_t\succeq[a+(1-a)t]\sigma.
\]
Hence \(F_T(t)=0\) on \([-a/(1-a),0)\) if \(a<1\). On the remaining negative half-line,
\[
1\le\frac{|t-1|}{|t|}=1+\frac1{|t|}\le\frac1a.
\tag{B9}
\]
For \(t>1\), the upper comparison gives
\[
X_t=t\sigma-(t-1)\rho\succeq[b-(b-1)t]\sigma.
\]
Consequently \(F_T(t)=0\) for \(1<t\le b/(b-1)\), and on the remaining positive half-line,
\[
\frac1b\le\frac{|t-1|}{|t|}=1-\frac1t\le1.
\tag{B10}
\]
Where \(F_T\ne0\), the ratio in(B8) is therefore in \([1/b,1/a]\). Integrating this pointwise comparison with the nonnegative measure in(B6) proves(B3). If \(a=1\) or \(b=1\), normalization forces \(\rho=\sigma\), so the conclusion is immediate. The singularities of the displayed kernels at0,1 cause no problem because the negative parts vanish in neighborhoods of these points under(B2). Common kernels of \(\rho,\sigma\) can be deleted; after \(T\), their common support can again be restricted. All relative entropies are finite under(B2). \(\square\)

The one-sided upper conclusion only requires \(\rho\succeq a\sigma\) and finiteness; the two-sided form is convenient for the physical application.

## B2. Complete local positivity bounds from actual Pauli weights

For a physical qubit \(j\), define the trace-preserving conditional expectation
\[
T_j(X)=\frac{I_j}{2}\otimes\operatorname{Tr}_jX.
\tag{B11}
\]
Let \(\operatorname{Ad}_P(X)=PXP^\dagger\). The Pauli twirl identity gives
\[
T_j=\frac14(\operatorname{id}+\operatorname{Ad}_{X_j}+\operatorname{Ad}_{Y_j}+\operatorname{Ad}_{Z_j}).
\tag{B12}
\]
For \(0<p\le3/4\), put
\[
a(p)=\frac{4p}{3},\qquad b(p)=4(1-p).
\tag{B13}
\]
Every Pauli coefficient of \(\mathcal N_p-aT_j\) and of \(bT_j-\mathcal N_p\) is nonnegative: the first has identity coefficient \(1-p-p/3=1-4p/3\) and zero nonidentity coefficients; the second has zero identity coefficient and nonidentity coefficient \(1-p-p/3\). Hence these maps are completely positive, i.e.
\[
\boxed{a(p)T_j\preceq_{\rm CP}\mathcal N_p\preceq_{\rm CP}b(p)T_j.}
\tag{B14}
\]
For any state \(\xi_{R B}\) with an arbitrary quantum system \(R\), let \(\omega=(\operatorname{id}\otimes\mathcal N_{p,j})\xi\). Since \(T_j\omega=T_j\xi\), the actual output satisfies
\[
a(p)T_j\omega\preceq\omega\preceq b(p)T_j\omega.
\tag{B15}
\]
No input spectrum, rank, tensor-product assumption, or bound on \(\dim R\) is used. In particular this applies after all other physical qubits have already experienced arbitrary channels.

## B3. Exact conditional entropy-production density

Parameterize physical depolarizing noise by
\[
s=-\ln(1-4p/3),\quad p(s)=\tfrac34(1-e^{-s}),\quad
\mathcal D_s=e^{-s}\operatorname{id}+(1-e^{-s})T.
\tag{B16}
\]
Then \(\mathcal D_s=\mathcal N_{p(s)}\), and
\[
\frac{d}{ds}\mathcal D_s^{\otimes n}=L\mathcal D_s^{\otimes n},
\qquad L=\sum_{j=1}^n(T_j-\operatorname{id}).
\tag{B17}
\]
Fix an arbitrary input purification \(\psi_{RQ}\), including a legal full singlet input if desired, and put
\[
\omega_{R B}(s)=(\operatorname{id}_R\otimes\mathcal D_s^{\otimes n})(\psi_{RQ}),
\quad \omega_B(s)=\operatorname{Tr}_R\omega_{R B}(s).
\]
Restrict \(R\) to its input support. For every \(s>0\), the full replacement component gives
\[
\omega_{R B}(s)\succeq(1-e^{-s})^n\psi_R\otimes I_B/2^n>0.
\tag{B18}
\]
Therefore entropy derivatives below are ordinary finite derivatives for \(s>0\); endpoint statements follow by improper integration and entropy continuity, not by inserting \(s=0\) in a logarithm.

Define
\[
J_j(X)=D(X\Vert T_jX)+D(T_jX\Vert X).
\tag{B19}
\]
Because \(\log(T_jX)=-I\log2+\log(\operatorname{Tr}_jX)\) acts trivially on qubit \(j\),
\[
\operatorname{Tr}(X-T_jX)\log(T_jX)=0.
\]
Consequently
\[
J_j(X)=\operatorname{Tr}(X-T_jX)\log_2 X,
\quad \frac{d}{ds}S(X(s))=\sum_jJ_j(X(s)).
\tag{B20}
\]
Let the local conditional response be
\[
\kappa_j(s)=J_j(\omega_{R B}(s))-J_j(\omega_B(s)).
\tag{B21}
\]
Writing \(B_{\bar j}\) for all Bob qubits except \(j\), the forward relative-entropy difference is exactly
\[
\begin{aligned}
&D(\omega_{R B}\Vert T_j\omega_{R B})-D(\omega_B\Vert T_j\omega_B)\\
&=[1-S(B_j\mid R B_{\bar j})]-[1-S(B_j\mid B_{\bar j})]\\
&=I(R:B_j\mid B_{\bar j})=:q_j(s).
\end{aligned}
\tag{B22}
\]
The reverse difference
\[
\xi_j(s)=D(T_j\omega_{R B}\Vert\omega_{R B})-D(T_j\omega_B\Vert\omega_B)\ge0
\tag{B23}
\]
is nonnegative by data processing under \(\operatorname{Tr}_R\). Therefore
\[
\boxed{\kappa_j=q_j+\xi_j\ge0.}
\tag{B24}
\]
This displays the reverse data-processing defect that a formula using only \(q_j\) would omit. It is not set to zero.

Apply(B3) to \(\rho=\omega_{R B}\), \(\sigma=T_j\omega_{R B}\), \(T=\operatorname{Tr}_R\), using the genuine physical comparison(B15). The resulting complete, dimension-free conditional response theorem is
\[
\boxed{
\left(1+\frac1{4(1-p)}\right) I(R:B_j\mid B_{\bar j})
\ \le\ \kappa_j
\ \le\ \left(1+\frac3{4p}\right)I(R:B_j\mid B_{\bar j}),
\quad0<p<3/4.
}
\tag{B25}
\]
This holds for arbitrary \(n\), arbitrary complete references, arbitrary logical inputs, and arbitrary other-site processing. The constants are uniform on any declared compact \(p\)-interval bounded away from0. The theorem does NOT require a small classical or quantum memory. It is a consequence of actual Pauli weights, not covariance alone.

## B4. Exact finite increments, area, and what has not closed

Let \(\ell(s)=I(R:E_s)=S(\psi_R)+S(R\mid B_s)\), with \(E_s\) a genuine whole complement, and let \(t(s)=S(\psi_R)-2\ell(s)\). Then
\[
\ell'(s)=-\frac{d}{ds}I(R:B_s)=\sum_j\kappa_j(s),\qquad
t'(s)=-2\sum_j\kappa_j(s).
\tag{B26}
\]
For \(0\le s_0<s_1<\infty\),
\[
\ell(s_1)-\ell(s_0)=\int_{s_0}^{s_1}\sum_j\kappa_j(s)\,ds,
\quad t(s_0)-t(s_1)=2\int_{s_0}^{s_1}\sum_j\kappa_j(s)\,ds.
\tag{B27}
\]
When \(s_0=0\), the integral means the monotone improper limit. Equivalently, composing the actual channels and retaining the fresh noise environment \(F\) gives the finite identity
\[
t(s_0)-t(s_1)=2I(R:F\mid B_{s_1}).
\tag{B28}
\]
At \(s=0\), \(I(R:B)=2S(\psi_R)\); at \(s\to\infty\), \(\omega_{R B}\to\psi_R\otimes I/2^n\), so \(I(R:B)\to0\). Thus
\[
\boxed{\int_0^\infty\sum_j\kappa_j(s)\,ds=2S(\psi_R).}
\tag{B29}
\]
This is an all-input quantum area identity. The known stabilizer correction-class area formalism is a special operational interpretation, not needed for this derivation.

Combining(B25) and(B27) gives controlled bounds using the physical conditional mutual-information profile. For any \(0<s_0<s_1\),
\[
\int_{s_0}^{s_1}\!\left(1+\frac1{4(1-p(s))}\right)\sum_jq_j(s)\,ds
\le\ell(s_1)-\ell(s_0)
\le\int_{s_0}^{s_1}\!\left(1+\frac3{4p(s)}\right)\sum_jq_j(s)\,ds.
\tag{B30}
\]
The measure is \(ds=4\,dp/(3-4p)\), not \(dp\). On compact intervals all constants are explicit. Pointwise conditioning involves the complete quantum system \(B_{\bar j}\), whose dimension can be exponential. The theorem is uniform in that dimension; it does not compress or reconstruct that system.

The unresolved part is now clear and remains substantial. The scalar quantity \(\sum_jq_j(s)\) is NOT fixed by the total area, nor by the input entropy. The theorem controls the conversion between that physical profile and true entropy loss, but no universal tight comparison of profiles of nearoptimal joint and locally reoptimized inputs has been proved. Nothing in(B25)--(B30) supplies an effective physical fusion tail or a matching lower bound.

## B5. A nontrivial prediction and its precise boundary

Both constants in(B25) tend to2 as \(p\uparrow3/4\). Consequently, whenever \(q_j>0\),
\[
1+\frac1{4(1-p)}\le\frac{\kappa_j}{q_j}\le1+\frac3{4p},
\qquad\sup_{n,R,\psi,j}\left|\frac{\kappa_j}{q_j}-2\right|\longrightarrow0.
\tag{B31}
\]
The supremum is over terms for which the ratio is defined. If \(q_j=0\), (B25) forces \(\kappa_j=0\). Thus local response vanishes exactly with conditional mutual information in the physical output family. The high-noise quadratic factor2 is dimension-free, despite arbitrary conditional quantum memory. At \(p=3/4\) itself the state is replaced, so both numerator and denominator are0; no ratio is assigned there.

At \(p\downarrow0\), the upper constant diverges. The proof supplies no uniform noiseless-boundary comparison; singular entropy derivatives can occur there. Even when a singlet input makes the first noisy site exactly correctable, that does not justify taking a bounded reverse-defect factor at zero noise. This is a stated failure boundary, not evidence for an erroneous all-noise constant.

## B6. Independent check of the folded budget found by D

This subsection independently verifies D's formula; D owns its main proof and literature audit. Let \(q=f(p)=[3-2p-2\sqrt{3p(1-p)}]/4\), and use the Bell-environment representation from Mandal--Gökduman--Pfister arxiv2610.22710v1 Lemma21. Its full environment is \(E_1E_2\), with \(E_1\) exactly \(\mathcal N_q\)'s receiver output. For arbitrary physical input \(\rho\), pure full reference \(R\), and \(n\) sites, coherent-information chain rule gives
\[
I_c(p;\rho)+I_c(q;\rho)=-C_p(\rho),\qquad C_p=I(R:E_2^n\mid E_1^n)\ge0.
\tag{B32}
\]
Write \(H_p=h_2(p)+p\log3\), \(c=n-S(\rho)\),
\[
D_E(p)=D(\mathcal N_p^{c\otimes n}\rho\Vert\mathcal N_p^{c\otimes n}(I/2^n)),\quad
D_B(p)=D(\mathcal N_p^{\otimes n}\rho\Vert I/2^n).
\]
Pauli orthogonality gives \(I_c(p)=n(1-H_p)+D_E(p)-D_B(p)\). Since \(q\ge p\) for \(p\le1/4\), the real degradation and its complete environment imply
\[
\Delta_E=D_E(q)-D_E(p)\ge0,\quad
\Delta_B=D_B(p)-D_B(q)\ge0.
\tag{B33}
\]
Subtract the two coherent informations, then combine with(B32):
\[
\boxed{2I_c(p;\rho)=n(H_q-H_p)-\Delta_E-\Delta_B-C_p.}
\tag{B34}
\]
No stabilizer or flat-input hypothesis was used. In particular \(I_c(p;\rho)\le n(H_q-H_p)/2\) for every physical input. The resulting regularized capacity upper bound is explicit but the cited paper itself states that its stabilizer counterpart is not competitive with the strongest known bounds; no new best capacity bound is claimed here.

For the completely mixed physical input, \(D_E=D_B=0\), and
\[
C_p=n(H_p+H_q-2).
\tag{B35}
\]
For the complete singlet flat input, \(c_n=n-\log d_n=O(\log n)\) and \(0\le D_E,D_B\le c_n\), so(B32) gives
\[
|C_p-n(H_p+H_q-2)|\le2c_n.
\tag{B36}
\]
The folded channel family therefore closes exactly, while its discarded-half conditional information can remain extensive. The same-input map closure cannot by itself replace a proof that the nonnegative cost in(B34) has a sharp minimum on the relevant optimization class.

## B7. A lawful full-reference singlet family with persistent information but vanishing total local response

This rules out an ALL-INPUT lower bound \(\sum_jq_j\ge c(p)I(R:B)\) with \(c(p)>0\) independent of block length. The family is NOT a counterexample to a statement restricted to unpaid positive-rate maximizers.

On four spins define
\[
|u_0\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|u_1\rangle=\frac1{\sqrt3}\bigl(|t_+\rangle_{12}|t_-\rangle_{34}-|t_0\rangle_{12}|t_0\rangle_{34}+|t_-\rangle_{12}|t_+\rangle_{34}\bigr),
\tag{B37}
\]
where \(|s\rangle=(|01\rangle-|10\rangle)/\sqrt2\), \(|t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2\), \(|t_+\rangle=|00\rangle\), \(|t_-\rangle=|11\rangle\). Both states have total spin0 and are orthonormal. For each integer \(r\ge2\), the legal singlet input and its full purification are
\[
\tau_r=\tfrac12\sum_{b=0}^1|u_b\rangle\langle u_b|^{\otimes r},\qquad
|\Psi_r\rangle=\frac{|0\rangle_R|u_0\rangle^{\otimes r}+|1\rangle_R|u_1\rangle^{\otimes r}}{\sqrt2}.
\tag{B38}
\]
The physical block length is \(n=4r\); product singlets embed isometrically into the COMPLETE \(A_{4r}\). This does not replace the input domain by arbitrary spin states. Let
\[
\rho_b=\mathcal N_p^{\otimes4}(|u_b\rangle\langle u_b|),\quad
X=\mathcal N_p^{\otimes4}(|u_0\rangle\langle u_1|).
\]
The true receiver state is
\[
\omega_r=\frac12\begin{pmatrix}\rho_0^{\otimes r}&X^{\otimes r}\\ (X^\dagger)^{\otimes r}&\rho_1^{\otimes r}\end{pmatrix}_R.
\tag{B39}
\]
Its reference dephasing \(\bar\omega_r\) is used only as a comparison state, never as a free physical operation on the original task.

Put \(a=4p/3\). The genuine decomposition \(\mathcal N_p=(1-a)\operatorname{id}+aT\) implies
\[
\mathcal N_p^{\otimes4}=a^4T^{\otimes4}+(1-a^4)M
\]
for a CPTP map \(M\), since the remaining tensor terms have nonnegative weights. The completely replacing term annihilates \(|u_0\rangle\langle u_1|\). A CPTP map contracts the trace norm of an arbitrary operator: duality and the Kadison--Schwarz inequality give \(\|M^\dagger(U)\|_\infty\le1\) for each unitary \(U\), and maximizing \(|\operatorname{Tr}UX|\) proves contraction. Hence
\[
\|X\|_1\le\gamma:=1-a^4<1.
\tag{B40}
\]
The singular values of an off-diagonal Hermitian block matrix occur in opposite pairs. Therefore
\[
\epsilon_r:=\tfrac12\|\omega_r-\bar\omega_r\|_1=\tfrac12\|X\|_1^r\le\tfrac12\gamma^r.
\tag{B41}
\]
All reference coherences have been explicitly bounded; none is omitted without a cost.

The projector onto the two-spin singlet is
\[
\Pi_s^{12}=\frac14\left(I-\sum_{c=x,y,z}\sigma_1^c\sigma_2^c\right).
\]
With \(\lambda=1-4p/3>0\), \(\mathcal N_p^\dagger\) multiplies each nonidentity Pauli by \(\lambda\). Since the pair12 is a singlet in \(u_0\) and a triplet in \(u_1\), measuring this projector at the receiver has conditional success probabilities
\[
v_0=\frac{1+3\lambda^2}{4},\qquad v_1=\frac{1-\lambda^2}{4},\qquad v_0-v_1=\lambda^2>0.
\tag{B42}
\]
Define its classical Bhattacharyya coefficient
\[
\beta=\sqrt{v_0v_1}+\sqrt{(1-v_0)(1-v_1)}<1.
\tag{B43}
\]
After measuring \(m\) intact four-spin blocks, maximum-likelihood discrimination of the equiprobable classical bit has error
\[
e_m=\tfrac12\sum_y\min\{P_0^{\otimes m}(y),P_1^{\otimes m}(y)\}
\le\tfrac12\sum_y\sqrt{P_0^{\otimes m}(y)P_1^{\otimes m}(y)}=\tfrac12\beta^m.
\tag{B44}
\]
For a binary variable, the classical conditional entropy after this decision is at most \(h_2(e_m)\): write the bit as its estimated value plus its binary error and apply the entropy chain rule. By data processing, giving the entire quantum receiver system cannot increase this conditional entropy. Thus
\[
I(R:B)_{\bar\omega_r}\ge1-h_2(\beta^r/2).
\tag{B45}
\]
If a SINGLE physical site \(j\) is removed, at least \(r-1\) intact blocks remain. Since \(R\) is classical in \(\bar\omega_r\), \(S(R\mid B)_{\bar\omega_r}\ge0\). Therefore
\[
I(R:B_j\mid B_{\bar j})_{\bar\omega_r}
=S(R\mid B_{\bar j})_{\bar\omega_r}-S(R\mid B)_{\bar\omega_r}
\le h_2(\beta^{r-1}/2).
\tag{B46}
\]

For completeness, the required reference-dimension continuity bound can be derived without invoking any dimension of Bob. If \(\epsilon=\tfrac12\|\rho-\sigma\|_1\), write \(\rho-\sigma=\Delta_+-\Delta_-\), each of trace \(\epsilon\). The common state
\[
\zeta=(\rho+\Delta_-)/(1+\epsilon)=(\sigma+\Delta_+)/(1+\epsilon)
\]
has two binary mixture decompositions. Conditional entropy of a mixture lies between the average conditional entropy and that average plus the mixing entropy, by strong subadditivity and a classical flag. As \(|S(R\mid B)|\le\log\dim R\), comparing the two decompositions yields
\[
|S(R\mid B)_\rho-S(R\mid B)_\sigma|
\le2\epsilon\log\dim R+(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right).
\tag{B47}
\]
This is the standard Winter uniform conditional-entropy continuity bound, independently reconstructed here. In our construction \(\dim R=2\). Define the explicit increasing function
\[
v(\epsilon)=2\epsilon+(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right),\quad
v'\!(\epsilon)=2+\log\frac{1+\epsilon}{\epsilon}>0.
\tag{B48}
\]
Combining(B41),(B45)--(B48), with \(\epsilon=\gamma^r/2\), gives the genuine full-reference inequalities
\[
\boxed{I(R:B)_{\omega_r}\ge1-h_2(\beta^r/2)-v(\gamma^r/2),}
\tag{B49}
\]
\[
\boxed{\sum_{j=1}^{4r}I(R:B_j\mid B_{\bar j})_{\omega_r}
\le4r\left[h_2(\beta^{r-1}/2)+2v(\gamma^r/2)\right].}
\tag{B50}
\]
The complementary upper bound is \(I(R:B)_{\omega_r}\le1+v(\gamma^r/2)\), since a classical reference bit has mutual information at most1. For every fixed \(0<p<3/4\), \(\beta,\gamma<1\), so the first quantity tends to1 and the second tends to0. The bounds are effective and uniform on any compact interval \([p_{\min},p_{\max}]\subset(0,3/4)\): put \(\lambda_{\min}=1-4p_{\max}/3\), then \(\beta\le\sqrt{1-\lambda_{\min}^4}<1\) and \(\gamma\le1-(4p_{\min}/3)^4<1\). To check the first inequality, for two classical distributions the Cauchy--Schwarz inequality gives \(\operatorname{TV}\le\sqrt{1-\beta^2}\); here \(\operatorname{TV}=|v_0-v_1|=\lambda^2\). Equation(B25) further implies \(\sum_j\kappa_j(p)\to0\) along the same sequence, although the receiver retains one bit of reference information.

The scope is exact. Since \(S(\tau_r)=1\) and \(I_c=I(R:B)-S(R)\), the true tilted score is \(t=2I(R:B)-3\to-1\). Pure inputs already have score0. Thus these states are paid/suboptimal and do NOT refute a new lower bound restricted to positive-rate nearoptimizers. They show why a universal mixing inequality for all reference correlations would be too strong, and why any proposed positive-rate restriction requires an actual proof.

## B8. A fixed-dimension high-noise prediction from the first nontrivial compressed Pauli weight

This supplement explains the factor2 in(B31) and produces an independent prediction from the physical operator structure. It is a fixed-\(n\) expansion near \(p=3/4\), not a uniform fixed-density capacity argument.

For a fixed purification \(\psi_{RQ}\), physical dimension \(D=2^n\), and Hermitian Pauli words \(P\), define
\[
A_P=\operatorname{Tr}_Q[(I_R\otimes P)\psi],\quad
C_P=A_P-\rho_R\operatorname{Tr}(\rho_QP).
\tag{B51}
\]
Pauli orthogonality gives
\[
\omega_{R B}(\lambda)-\rho_R\otimes\omega_B(\lambda)
=\frac1D\sum_{P\ne I}\lambda^{|P|}C_P\otimes P,
\quad\lambda=e^{-s}=1-4p/3.
\tag{B52}
\]
If every \(C_P=0\), the receiver is independent of \(R\) at every noise level and the prediction is trivial. Otherwise put \(w_*:=\min\{|P|:C_P\ne0\}\). Restrict \(R\) to the support of \(\rho_R\), so \(\rho_R>0\). The limiting product state is \(\rho_R\otimes I/D\), which is positive definite. The Fréchet derivative of the logarithm is
\[
\mathcal T_\rho(X)=\int_0^\infty(\rho+uI)^{-1}X(\rho+uI)^{-1}\,du.
\tag{B53}
\]
The second-order relative-entropy expansion about a faithful state is
\[
D(\beta+\Delta\Vert\beta)
=\frac1{2\ln2}\operatorname{Tr}\Delta\mathcal T_\beta(\Delta)+O(\|\Delta\|^3).
\tag{B54}
\]
It follows by twice differentiating \(\operatorname{Tr}(\beta+t\Delta)\ln(\beta+t\Delta)\); the first derivative cancels because \(\operatorname{Tr}\Delta=0\). The output product reference in(B52) differs from its limiting faithful state by \(O(\lambda)\). Analyticity on this fixed finite-dimensional positive neighborhood and Pauli orthogonality therefore give
\[
\boxed{I(R:B_\lambda)=c_*\lambda^{2w_*}+O(\lambda^{2w_*+1}),\qquad
c_*:=\frac1{2\ln2}\sum_{|P|=w_*}\operatorname{Tr}C_P\mathcal T_{\rho_R}(C_P)>0.}
\tag{B55}
\]
To check the normalization, \(\mathcal T_{\rho_R\otimes I/D}(C\otimes P/D)=\mathcal T_{\rho_R}(C)\otimes P\), and \(\operatorname{Tr}PQ=D\delta_{PQ}\). Removing site \(j\) deletes exactly the terms whose Pauli word is nonidentity on that site. Hence
\[
q_j(\lambda)=\frac{\lambda^{2w_*}}{2\ln2}
\sum_{\substack{|P|=w_*\\P_j\ne I}}\operatorname{Tr}C_P\mathcal T_{\rho_R}(C_P)
+O(\lambda^{2w_*+1}),
\tag{B56}
\]
\[
\sum_jq_j=w_*c_*\lambda^{2w_*}+O(\lambda^{2w_*+1}),\quad
\sum_j\kappa_j=-\frac{dI}{ds}=2w_*c_*\lambda^{2w_*}+O(\lambda^{2w_*+1}).
\tag{B57}
\]
Differentiating the expansion is legitimate because it is a convergent analytic power expansion at this fixed faithful limiting state. In particular the factor2 agrees with the nonperturbative dimension-free bounds(B25), rather than being fitted from numerical data.

For an actual singlet input, all single-site compressed Paulis vanish, so \(C_P=0\) at weight1 and \(w_*\ge2\). For a density matrix \(\tau\) faithful on a logical support projection \(P_\tau\), canonical purification gives, up to an irrelevant reference transpose,
\[
C_Q=\sqrt{\tau^T}\,(V^\dagger QV)^T\sqrt{\tau^T}
-\tau^T\operatorname{Tr}(\tau V^\dagger QV).
\]
Multiplication by the inverse square root on that support shows \(C_Q=0\) if and only if
\[
P_\tau V^\dagger QV P_\tau=\alpha_QP_\tau.
\tag{B58}
\]
Thus the first nonzero reference response is determined by the first physical Pauli that is non-scalar on the actual input support. This is the usual error-detection structure stated as a measurable heat-flow response, not a classification of codes. The coefficient depends on the full input spectrum as well as the support. No \(n\)-uniform remainder or prediction at the capacity-relevant fixed \(p\) follows from this high-noise Taylor expansion.

## B9. Nearmaximizers: what the inherited capacity reduction really forces

This result was identified by root and independently reconstructed here. It uses the explicitly INHERITED premise \(a_n(p)/n\to Q(\mathcal N_p)\), not a new proof of that reduction. It also uses the standard coherent-information capacity theorem (Devetak, arxivquant-ph/0304127, Theorem5 and Proposition7), which implies for every finite physical input
\[
I_c(\rho,\mathcal N_p^{\otimes n})\le n Q(\mathcal N_p).
\tag{B59}
\]
Indeed the maximum coherent information is superadditive under product inputs; repeating any fixed block makes its normalized coherent information a lower bound on the regularized limit. This argument includes the singlet-embedded input as one lawful physical input.

Fix \(p_0\in(0,1/4)\), abbreviate \(Q_0=Q(\mathcal N_{p_0})\), and for any legal input define its (not necessarily computable) capacity deficit
\[
\varepsilon_n=nQ_0-t_{p_0}(\tau_n)\ge0.
\tag{B60}
\]
Using \(t=I_c-\ell=S-2\ell\) and(B59),
\[
\boxed{0\le\ell_{p_0}(\tau_n)\le\varepsilon_n,\quad
|S(\tau_n)-nQ_0|\le\varepsilon_n,\quad
nQ_0-\varepsilon_n\le I_c(p_0;\tau_n)\le nQ_0.}
\tag{B61}
\]
The entropy bound follows from \(S=nQ_0-\varepsilon_n+2\ell\). If \(t_{p_0}(\tau_n)\ge a_n(p_0)-o(n)\), the inherited limit implies \(\varepsilon_n=o(n)\). Hence every such nearmaximizer has vanishing leakage RATE and input entropy rate \(Q_0\). This is much stronger than a generic all-input entropy-deficit interval, but it gives no effective block threshold because \(nQ_0-a_n\) itself is unknown.

Put \(p_1=f(p_0)\), \(s_i=-\ln(1-4p_i/3)\). In the actual Bell-environment representation,
\[
\ell_{p_0}=I(R:E_1^n)+I(R:E_2^n\mid E_1^n)
=I(R:B_{p_1})+C_{p_0}.
\tag{B62}
\]
Therefore \(0\le C_{p_0}\le\ell_{p_0}\), \(0\le I(R:B_{p_1})\le\ell_{p_0}\). The exact area identity(B29) splits as
\[
\begin{aligned}
A_{\rm pre}&:=\int_0^{s_0}\sum_j\kappa_j\,ds=\ell_{p_0},\\
A_{\rm post}&:=\int_{s_1}^{\infty}\sum_j\kappa_j\,ds=I(R:B_{p_1})=\ell_{p_0}-C_{p_0},\\
A_{\rm window}&:=\int_{s_0}^{s_1}\sum_j\kappa_j\,ds
=2S-2\ell_{p_0}+C_{p_0}.
\end{aligned}
\tag{B63}
\]
All are for the SAME input and real physical noise path. In particular
\[
\boxed{A_{\rm pre}+A_{\rm post}\le2\varepsilon_n,\qquad
|A_{\rm window}-2nQ_0|\le2\varepsilon_n.}
\tag{B64}
\]
For \(Q_0>0\) and true nearmaximizers, an extensive reference-information response is confined, up to a sublinear integrated leakage, to the fixed window \([p_0,f(p_0)]\). This is not an assumed sharp threshold or a claim about the pointwise derivative at the window endpoints.

Let \(L_0=1+[4(1-p_0)]^{-1}\), \(U_0=1+3/(4p_0)\). Since the physical coefficients in(B25) are bounded respectively below by \(L_0\) and above by \(U_0\) throughout that window,
\[
\boxed{\frac{\max\{0,2nQ_0-2\varepsilon_n\}}{U_0}
\le\int_{s_0}^{s_1}\sum_jI(R:B_j\mid B_{\bar j})\,ds
\le\frac{2nQ_0+\varepsilon_n}{L_0}.}
\tag{B65}
\]
For the upper numerator, \(A_{\rm window}=2nQ_0-2\varepsilon_n+2\ell+C\le2nQ_0+\varepsilon_n\). The CMI integral outside the window is at most \(2\varepsilon_n\), since \(\kappa_j\ge q_j\). These bounds translate actual nearoptimality into a physical response profile without classifying codes or compressing the quantum conditioning system. They still do not locate or determine the profile inside the window, and they contain the unknown finite convergence deficit.

### B9.1 Why a uniform global mixing inequality cannot be the missing step

Assume \(Q_0>0\); such a region is already certified by the known hashing lower bound at \(h_4(p_0)<1\). Choose any \(0<q_1<q_2<p_0\). For a sequence of original nearmaximizers at \(p_0\), data processing along the SAME physical path gives
\[
I_c(q;\tau_n)\ge I_c(p_0;\tau_n)\ge nQ_0-\varepsilon_n
\quad(q\le p_0).
\tag{B66}
\]
But the total response on this earlier fixed interval is
\[
\int_{s(q_1)}^{s(q_2)}\sum_j\kappa_j\,ds
=\ell(q_2)-\ell(q_1)\le\ell(p_0)\le\varepsilon_n=o(n).
\tag{B67}
\]
If a putative inequality \(\sum_j\kappa_j\ge c\,[I_c]_+\) held with one fixed \(c>0\) throughout this interval for all such actual input/noise pairs, integration would imply
\[
\varepsilon_n\ge c\,[s(q_2)-s(q_1)](nQ_0-\varepsilon_n),
\]
contradicting \(\varepsilon_n/n\to0\). Thus even positive quantum-rate states cannot satisfy a universal dimension-free exponential loss of their surviving coherent information on every earlier noise interval. This conclusion needs only the inherited capacity reduction and standard coding theorem; it does not rely on the paid classical family in B7.

Known complete log-Sobolev inequalities do not contradict this: they control relative entropy to a fixed-point algebra, not the difference between \(R B\) and \(B\) productions. Those individual productions can be large while their difference is small. A successful tight converse must use the location, redistribution, or quantum compatibility of the remaining response, rather than imposing such a false uniform global mixing law.

## B10. Sharpness of the general defect-comparison constants

This sharpness concerns(B3) with only the stated sandwich, NOT the optimal constants for the more special physical family in(B25). Fix \(0<a<1<b\). For \(x\in(a,b)\), choose a sufficiently small \(u\in(0,1)\) so that \((1-ux)/(1-u)\in(a,b)\). For sufficiently small nonzero \(\epsilon\), define classical probability distributions
\[
\sigma=(u/2,u/2,1-u),\qquad
\rho_\epsilon=(u(x+\epsilon)/2,u(x-\epsilon)/2,1-ux).
\tag{B68}
\]
Their coordinate likelihood ratios satisfy(B2). Let \(T\) merge the first two outcomes and preserve the third. All third-coordinate and merged-mass terms cancel in the data-processing defects, giving
\[
\begin{aligned}
g_T(\rho_\epsilon,\sigma)
&=\frac u2\left[(x+\epsilon)\log\frac{x+\epsilon}{x}+(x-\epsilon)\log\frac{x-\epsilon}{x}\right]
=\frac{u\epsilon^2}{2x\ln2}+O(\epsilon^4),\\
g_T(\sigma,\rho_\epsilon)
&=-\frac u2\log\left(1-\frac{\epsilon^2}{x^2}\right)
=\frac{u\epsilon^2}{2x^2\ln2}+O(\epsilon^4).
\end{aligned}
\tag{B69}
\]
Thus their ratio tends to \(1/x\). Taking \(x\downarrow a\) after \(\epsilon\to0\) approaches the upper constant \(1/a\); taking \(x\uparrow b\) approaches the lower constant \(1/b\). No improvement of these constants can therefore hold for arbitrary positive trace-preserving maps and only the stated comparison hypothesis. Improving physical(B25) away from the already-sharp high-noise limit2 would require exploiting extra constraints of \(\sigma=T_j\rho\), physical qubit dimensions, or the original singlet family.
