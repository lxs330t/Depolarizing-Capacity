# D20: independent audit, actual full-reference obstructions, and positive-kernel checks

All entropies use base 2. The physical parameter \(p\) is the total nonidentity Pauli probability. The actual channel is
\[
\mathcal N_p=(1-p)\operatorname{id}
+(p/3)\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\]
not a replacement-probability convention. All physical witnesses below are legal in the complete singlet space. Every information identity uses the full purifier when \(R\) is written, and the whole true environment when \(E\) is written.

The new finite witnesses below do not prove a gain-tail bound. They distinguish technical support repair, cancellation of first variation, and signed changing-conditioning effects. In particular, the counterexamples do not refute selection of a favorable exact optimizer.

## D20.1. Independent check of the soft-center theorem

Let \(N\) be any finite-dimensional channel, let \(t=2I_c-S\), let \(a=\max t\), and let \(\alpha\) be an exact maximizer. For arbitrary \(\rho\) and \(0<q<1\), put \(\beta=(1-q)\alpha+q\rho\). For the binary ensemble and \(X=A,B,E\), write \(\chi_X\) for its Holevo information. Entropy expansion gives
\[
t(\beta)=(1-q)a+qt(\rho)+2\chi_B-2\chi_E-\chi_A.
\tag{D20.1}
\]
Since \(0\le\chi_B,\chi_E\le\chi_A\le h_2(q)\),
\[
0\le\delta(\beta):=a-t(\beta)
\le q\delta(\rho)+3h_2(q).
\tag{D20.2}
\]
Also \(\rho\preceq\beta/q\), so \(D_{\max}(\rho\Vert\beta)\le\log(1/q)\). For a preserving finite or countable ensemble \(\rho=\sum_hp_h\eta_h\), direct logarithm expansion yields
\[
\sum_h p_hD(\eta_h\Vert\beta)
=\chi_A+D(\rho\Vert\beta)
\le\chi_A+\log(1/q).
\tag{D20.3}
\]
All branches are supported because \(p_h\eta_h\preceq\rho\preceq\beta/q\). No branch-probability division is used in the average.

On \(A_k\), \(\log\dim A_k\le k\) and \(\delta(\rho)\le4k\). For \(q_k=(k+1)^{-3}\), the inequality \(h_2(q)\le q\log(1/q)+q\log e\) gives
\[
\delta_k(\beta_k)\le e_k:=
\frac4{(k+1)^2}+
\frac{9\log(k+1)+3\log e}{(k+1)^3}.
\tag{D20.4}
\]
Both summands decrease, and integration from \(n\) to infinity gives
\[
\sum_{k=n}^{\infty}e_k
\le\frac4n+
\frac{\frac92\log n+\frac{15}4\log e}{n^2}.
\tag{D20.5}
\]
The coefficient \(15/4\) is the sum \(9/4+3/2\) from the logarithmic and constant integrals. This independently verifies A20.1 including its summable score cost. It does not make the logarithmic divergence costs summable.

## D20.2. A summably nearoptimal, support-compatible center can have extensive first variation

For any \(\beta\) positive on its declared support define
\[
\begin{aligned}
\mathcal D_\beta(\rho)
&=2D(N\rho\Vert N\beta)
-2D(N^c\rho\Vert N^c\beta)-D(\rho\Vert\beta),\\
H_\beta&=\log\beta+2(N^c)^\dagger\log N^c\beta
-2N^\dagger\log N\beta.
\end{aligned}
\tag{D20.6}
\]
All logarithms are restricted to the containing positive supports. Direct entropy expansion, with no stationarity assumption, gives
\[
\boxed{\delta(\rho)=\delta(\beta)+\mathcal D_\beta(\rho)
-\operatorname{Tr}(\rho-\beta)H_\beta.}
\tag{D20.7}
\]
By data processing \(D_B,D_E\le D_A\),
\[
\mathcal D_\beta(\rho)\le D(\rho\Vert\beta).
\tag{D20.8}
\]
Thus soft support repair does not itself turn (D20.7) into an optimizer-centered gap identity.

Here is an actual full-singlet, fixed-noise demonstration with all block lengths explicit. Let \(\omega_4=I_{A_4}/2\). Its entropy is one bit. The physical channel is random unitary, so \(S(B)\ge S(\omega_4)=1\). Dephasing the true Pauli environment gives diagonal distribution \(w_P\) and therefore
\[
S(E)\le H(w_P)=4h_4(p),\quad
\ell=S(\omega_4)+S(E)-S(B)\le4h_4(p).
\]
Consequently
\[
t_{K_4}(\omega_4)\ge1-8h_4(p),\qquad
h_4(p)=h_2(p)+p\log 3.
\tag{D20.9}
\]
For \(0<p\le1/1024\), \(h_4\) is increasing and
\[
h_4(1/1024)
\le\frac{\log_2(3072)+\log_2e}{1024}
<\frac{14}{1024}.
\]
The last strict inequality follows from \(3072<2^{12}\) and \(e<4\); no decimal entropy evaluation is used. Hence \(t(\omega_4)>57/64\). For \(n=4m\), the product \(\omega_4^{\otimes m}\) lies in the complete \(A_n\), and \(t\) is additive on this product, so
\[
\boxed{a_n(p)\ge57n/256\qquad
(n=4m,\ 0<p\le1/1024).}
\tag{D20.10}
\]

Let \(\alpha_n\) be an exact maximizer, and choose any legal pure \(\rho_n\in A_n\). Pure-input score is zero, so \(\delta(\rho_n)=a_n\). Set
\[
q_n=(n+1)^{-3},\qquad
\beta_n=(1-q_n)\alpha_n+q_n\rho_n.
\]
Then
\[
\delta(\beta_n)\le nq_n+3h_2(q_n)=O(n^{-2}),\qquad
D_{\max}(\rho_n\Vert\beta_n)\le3\log(n+1).
\tag{D20.11}
\]
Combining (D20.7)-(D20.11),
\[
\boxed{
-\operatorname{Tr}(\rho_n-\beta_n)H_{\beta_n}
\ge\frac{57n}{256}
-\delta(\beta_n)-3\log(n+1).
}
\tag{D20.12}
\]
In particular it is at least \(n/16\) for \(n\ge256\), \(4\mid n\). Indeed, \(\log(n+1)/n\) decreases, and \(\log257<9\), hence \(3\log(n+1)\le27n/256\). Also \(\delta(\beta_n)<1\) from \(h_2(q)\le2\sqrt q\) and \(n\ge256\). Thus the right side is at least \(30n/256-1\ge n/16\).

This is not a numerical counterexample and not a claim that \(\rho_n\) is nearoptimal. The CENTER \(\beta_n\) is summably nearoptimal and contains the TEST \(\rho_n\) with only logarithmic \(D_{\max}\), yet the missing first variation is linear. Therefore any argument that treats \(\beta_n\) as an exactly stationary center on individual tests must retain a drift term or prove an additional cancellation.

The actual soft ensemble \(\{(1-q_n,\alpha_n),(q_n,\rho_n)\}\) is mean preserving. The bad test has rare weight \(q_n\), so its weighted contribution is small. This does not contradict averaged deficit budgets or the next theorem.

## D20.3. Two common-mean ensembles cancel that drift exactly

Let two ensembles \(\mathcal E^W\) and \(\mathcal E^J\) have the same mean \(\mu\). For any fixed supported center \(\beta\), put \(F_\beta=-\mathcal D_\beta\). Donald expansion gives
\[
\mathbb E_HF_\beta(\rho_H)
=F_\beta(\mu)+\mathbb E_Ht(\rho_H)-t(\mu)
\quad(H=W,J).
\]
Subtracting gives
\[
\boxed{\mathbb E_Wt-\mathbb E_Jt
=\mathbb E_WF_\beta-\mathbb E_JF_\beta.}
\tag{D20.13}
\]
No stationarity of \(\beta\) is used. Equivalently the two linear terms in (D20.7) cancel because the means agree.

For a product local center \(\beta_1\otimes\beta_2\),
\[
F_{\beta_1\otimes\beta_2}(\rho_{12})
=F_{\beta_1}(\rho_1)+F_{\beta_2}(\rho_2)+\Xi(\rho_{12}),
\tag{D20.14}
\]
where \(\Xi=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2)\). It follows from the product-reference relative-entropy chain rule separately at \(A,B,E\).

For the actual pair-SWAP \(W\) ensemble and physical \(P/Q\) ensemble \(J\), both means are \(\mu=(\tau+U\tau U)/2\). Thus the drift cancels, but the remaining expression is exactly the signed difference \(\mathbb E_W\Xi-\mathbb E_J\Xi\). The untouched block has a fixed \(W\) marginal but generally a steered \(J\) marginal; its local score difference \(\Lambda_2\) must be retained:
\[
\Lambda_{12}-\Lambda_1-\Lambda_2
=\mathbb E_W\Xi-\mathbb E_J\Xi.
\tag{D20.15}
\]
This independently verifies A20.24-A20.30. Support repair is a genuine positive result, and (D20.12) is a genuine limit on its use. Their scopes are compatible.

## D20.4. Independent derivation of the positive response measure and its joint/marginal order

Let \(\rho_{VCQ}\) be arbitrary, \(d=\dim Q\), \(\sigma=(I_Q/d)\otimes\rho_{VC}\), \(\Delta=\rho-\sigma\), and \(\rho_\lambda=\sigma+\lambda\Delta\). All systems except \(Q\) stay fixed. A \(d^2\)-unitary twirl gives \(\rho\preceq d^2\sigma\). Therefore the pencil \(\sigma+u\Delta\) is positive on \([-1/(d^2-1),1]\).

For \(T=\operatorname{Tr}_V\), define
\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0.
\]
Positivity and trace preservation of \(T\) prove the inequality; \(h\) vanishes on the indicated interval. Frenkel's Theorem 6, applied before subtracting the two relative entropies, gives
\[
\begin{aligned}
F(\lambda)&:=I(V:Q\mid C)_{\rho_\lambda}\\
&=\frac1{\ln2}\int_{\mathbb R}
\frac{h((1-t)\lambda)}{|t|(t-1)^2}\,dt\\
&=\frac{\lambda^2}{\ln2}\int_{\mathbb R}
\frac{h(u)}{|u|^3(1-\lambda/u)}\,du.
\end{aligned}
\tag{D20.16}
\]
The absolute Jacobian gives the same expression for negative interior \(\lambda\). On the nonzero support of \(h\), the denominator \(1-\lambda/u\) is positive.

Push forward \(h(u)du/(\ln2\,|u|^3)\) under \(x=1/u\). This is a finite positive measure \(\nu\) on \([-(d^2-1),1]\): its \(u\) support stays away from zero and \(h(u)=O(1+|u|)\) at infinity. Thus
\[
\boxed{F(\lambda)=\lambda^2\int\frac{d\nu(x)}{1-\lambda x}.}
\tag{D20.17}
\]
For \(J=F/\lambda^2\) and \(H=\lambda J\), the divided difference of \(H\) is the Gram kernel
\[
\frac{H(\lambda_i)-H(\lambda_j)}{\lambda_i-\lambda_j}
=\int\frac{d\nu(x)}
{(1-\lambda_i x)(1-\lambda_j x)}.
\tag{D20.18}
\]
All Loewner matrices are positive semidefinite. The Taylor coefficients of \(J\) at zero are moments of \(\nu\), and around any interior \(\lambda\) they are moments of \(x/(1-\lambda x)\) under \(d\nu/(1-\lambda x)\). Hankel and support-localizing matrices are therefore positive semidefinite.

Cauchy-Schwarz gives
\[
JJ''\ge2(J')^2,\qquad (1/J)''\le0
\quad(J>0).
\tag{D20.19}
\]
The total mass is
\[
\nu(\mathbb R)
=\frac{g_\sigma(\Delta)-g_{T\sigma}(T\Delta)}{2\ln2}
\le\frac{d^2-1}{2\ln2},
\tag{D20.20}
\]
Here \(g\) is the natural-unit BKM quadratic form. The proof is
\[
g_\sigma(\Delta)\le\operatorname{Tr}\Delta\sigma^{-1}\Delta
=\operatorname{Tr}\rho\sigma^{-1}\rho-1\le d^2-1.
\]
The first inequality follows from the scalar divided-difference bound for \(\log\); the last follows from \(0\preceq\sigma^{-1/2}\rho\sigma^{-1/2}\preceq d^2I\). A maximally entangled \(VQ\) state saturates it.

For the actual joint input with full purifier \(R\), let \(Q\) be one physical qubit of block 1, \(C_1\) its other fixed outputs, and keep the entire block 2 dilation \(B_2E_2\). Define
\[
F_L=I(RB_2E_2:Q_\lambda\mid C_1),\qquad
F_J=I(R:Q_\lambda\mid C_1B_2).
\]
Chain expansion gives
\[
F_L-F_J=I(B_2:Q_\lambda\mid C_1)
+I(E_2:Q_\lambda\mid RC_1B_2).
\tag{D20.21}
\]
More strongly, all four h functions telescope pointwise on one common pencil:
\[
h_L=h_J+h_{B_2}+h_{E_2}.
\]
Hence the pushforward measures obey
\[
\boxed{\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2}.}
\tag{D20.22}
\]
This independently verifies root Section3. It compares the joint input with its OWN actual marginal, not with a different optimizing local input.

Endpoint limits in (D20.17) can be taken separately on positive and negative \(x\) support. The entire integral need not be monotone when both signs occur. No endpoint monotonicity is needed in the compact-interior applications.

## D20.5. Actual complete-singlet, full-reference CMI can increase under IID noise

Inside the complete \(A_4\), define
\[
\begin{aligned}
|\psi_0\rangle&=|s\rangle_{12}|s\rangle_{34},\\
|\psi_1\rangle&=\frac{|t_+\rangle_{12}|t_-\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}}{\sqrt3}.
\end{aligned}
\tag{D20.23}
\]
Both have total spin zero and are orthonormal. Let
\(\omega_4=(|\psi_0\rangle\langle\psi_0|+|\psi_1\rangle\langle\psi_1|)/2\),
with the FULL purifier
\[
|\Psi\rangle_{RA_4}
=\frac{|0\rangle_R|\psi_0\rangle+|1\rangle_R|\psi_1\rangle}{\sqrt2}.
\tag{D20.24}
\]
Set \(Q=B_1\), \(C=B_{234}\), and
\[
F_R(p)=I(R:B_1\mid B_{234})_
{(\operatorname{id}_R\otimes\mathcal N_p^{\otimes4})(\Psi)}.
\tag{D20.25}
\]
The reference is not dephased in this definition.

Here are exact spectra sufficient to evaluate \(F_R\). Write \(\lambda=1-4p/3\) and \(u=\lambda^2\). The two conditioned physical outputs \(\mathcal N_p^{\otimes4}(\psi_x)\) commute. Define
\[
\begin{aligned}
a&=(1+3u)^2/16,\quad b=(1-u)(1+3u)/16,\quad c=(1-u)^2/16,\\
d&=(1-u)(u+3)/48,\quad e=(1-u)(13u+3)/48.
\end{aligned}
\]

| Pair-spin sector \((j_{12},j_{34},J)\) | Multiplicity | Output \(\psi_0\) | Output \(\psi_1\) |
|---|---:|---:|---:|
| (0,0,0) | 1 | a | c |
| (0,1,1) | 3 | b | d |
| (1,0,1) | 3 | b | d |
| (1,1,0) | 1 | c | a |
| (1,1,1) | 3 | c | e |
| (1,1,2) | 5 | c | c |

The averaged \(B_{1234}\) output has the arithmetic mean of the last two columns. After tracing \(B_1\), let \(A=(1+3u)/8\) and \(B=(1-u)/8\). The corresponding \(B_{234}\) spectra are \((A,B,B)\) and \((B,A,B)\), with multiplicities \((2,2,4)\).

For the full state \(RB_{1234}\), the eigenvalues and multiplicities are
\[
\begin{array}{c|c}
\text{eigenvalue}&\text{multiplicity}\\ \hline
(1-\lambda^2)^2/32&19\\
(1-\lambda^2)(13\lambda^2+3)/96&9\\
(13\lambda^4+8\lambda^3+10\lambda^2+1)/32&1\\
(1-\lambda)^3(3\lambda+1)/32&1\\
(1-\lambda)^2(5\lambda^2+2\lambda+1)/32&2
\end{array}
\tag{D20.26}
\]
For \(RB_{234}\), they are
\[
\begin{array}{c|c}
(1-\lambda^2)/16&8\\
(2\lambda^3+5\lambda^2+1)/16&2\\
(1-\lambda)^2(2\lambda+1)/16&2\\
(1-\lambda)(2\lambda^2+\lambda+1)/16&4.
\end{array}
\tag{D20.27}
\]

Derivation and verification of these spectra do not use a numerical diagonalization. The physical channel on site \(j\) is applied as \(\lambda\rho+(1-\lambda)T_j\rho\), with \(T_j=(I_j/2)\otimes\operatorname{Tr}_j\). For the physical outputs, total-spin and pair-spin projectors verify \(\Pi\rho(\lambda)=e(\lambda)\Pi\) coefficient by coefficient. For the full-\(R\) output, the fixed similarity \(\operatorname{diag}(I_{16},\sqrt3 I_{16})\) makes the whole matrix rational. At \(\lambda=1/2\), its exact rational spectral projectors are obtained by Lagrange interpolation. Each projector is then verified to be an eigenspace for EVERY coefficient of the degree-four matrix polynomial. The ranks in (D20.26)-(D20.27) sum to 32 and 16, respectively. Scripts and JSON certificates retain every formula.

Finally
\[
F_R(p)=S(B_{1234})-S(RB_{1234})
-S(B_{234})+S(RB_{234}).
\tag{D20.28}
\]
Every eigenvalue is rational at rational \(p\). To certify logarithms, scale \(x\) by powers of 2 into \([1,2]\) and use \(z=(x-1)/(x+1)\), \(|z|\le1/3\):
\[
\begin{aligned}
\ln x&=2\sum_{k=0}^{M-1}\frac{z^{2k+1}}{2k+1}+R_M,\\
0\le R_M&\le\frac{2z^{2M+1}}{(2M+1)(1-z^2)}.
\end{aligned}
\tag{D20.29}
\]
The same series bounds \(\ln2\). Exact Fraction interval arithmetic with \(M=28\) proves
\[
\begin{aligned}
F_R(1/1000)&\in
[0.01460359142331330605,\ 0.01460359142331330610],\\
F_R(1/100)&\in
[0.09844719922109553967,\ 0.09844719922109553972].
\end{aligned}
\tag{D20.30}
\]
In particular \(F_R(1/100)>6F_R(1/1000)>0\). The fixed-conditioning one-site upper contraction cannot be carried over to simultaneously noisy conditioning, even for a complete-singlet input and a full purifier. This does not contradict (D20.17), whose \(C\) is fixed.

## D20.6. Changing ONLY the conditioning system has both signs in the actual full-R singlet model

Define more generally
\[
F_R(q,c)=I(R:B_1\mid B_{234})
\]
with physical noise \(q\) on site 1 and \(c\) on sites 2, 3, 4, for the SAME input (D20.24). For \(q\) fixed, define \(\Gamma=F_R(q,c_1)-F_R(q,c_0)\).

For \(q=c_0=1/1000\) and \(c_1=1/100\), exact certification gives
\[
\Gamma\in
[0.09738063446538001122,\ 0.09738063446538001131].
\tag{D20.31}
\]
For \(q=c_0=11/50\) and \(c_1=49/200\), all strictly inside \((0,1/4)\), it gives
\[
\boxed{\Gamma\in
[-0.00266755493872088692,\ -0.00266755493872088683].}
\tag{D20.32}
\]
Thus full purification and the actual singlet constraint do not impose a sign.

For these nonuniform parameters the same physical matrices have rational entries after the fixed similarity above. The verifier computes their exact characteristic polynomials, factors them over \(\mathbb Q\), isolates all real roots with Sturm intervals of width at most \(10^{-25}\), checks positive eigenvalues and their full multiplicities, and then applies (D20.29). This is an exact algebraic-interval certificate, not a floating-point entropy observation.

The sign persists on explicit open parameter sets. If all changed physical probabilities are at least \(r>0\), the interior conditional-entropy derivative bound independently audited in D20.8 below gives
\[
|F_R(q,c)-F_R(q',c')|
\le2|q-q'|\log(3/r)+12|c-c'|\log(3/r).
\tag{D20.33}
\]
For the negative witness, perturb each of \(q,c_0,c_1\) by at most \(10^{-6}\). All probabilities remain in \((1/8,1/4)\), so \(\log(3/r)\le\log24<5\), and the change of \(\Gamma\) is at most \(140\cdot10^{-6}\). Since (D20.32) is less than \(-1/500\), \(\Gamma\) remains strictly negative throughout this box. No special noise point is a proof criterion.

### Constant-deficit embedding

These witnesses are not restricted to a fixed far-suboptimal four-spin input. At either starting uniform \(p_0\), let \(\alpha_{n-4,p_0}\) be an exact optimizer on the complete \(A_{n-4}\). Place \(\omega_4\) beside it as a physical tensor factor. This is a legal \(A_n\) input, with full purifier a tensor product. The inherited deletion bound gives \(a_n-a_{n-4}\le16\), while \(t(\omega_4)\ge-3\). Hence its global deficit is at most
\[
a_n-\bigl[a_{n-4}+t(\omega_4)\bigr]\le19.
\tag{D20.34}
\]
All core systems cancel in the CMI because the core and the gadget are independent. The same values (D20.30)-(D20.32) persist at every even \(n\ge6\), even if all other conditioning sites' noise is changed too.

For a joint input on \(A_n\otimes A_n\), start with an exact \(b_{n-4}\) optimizer on the two cores, add \(\omega_4\) on block 1 and any pure \(A_4\) singlet on block 2. Now \(b_n-b_{n-4}\le32\), so the global joint deficit is at most 35. The full-reference gadget CMI again factors exactly. These are constant-deficit-at-the-START families, not exact joint optimizers or states certified nearoptimal at both noise endpoints. They refute a universal sign/contraction claim on all such nearoptimal starting states. The gadget contribution is \(O(1)\), so these results do not refute an \(o(n)\) cumulative-error theorem, an existence theorem selecting a special optimizer, or a signed gain-tail cancellation.

## D20.7. The changing-conditioning correction must be retained, but it can be paid once

For one legitimate dilation \(C\to C'F\), chain rule gives
\[
\Gamma=I(V:Q'\mid C')-I(V:Q'\mid C'F)
=I(V:F\mid C')-I(V:F\mid Q'C').
\tag{D20.35}
\]
Both terms lie between zero and \(2S(F)\); hence \(|\Gamma|\le2S(F)\). For an actual fresh Pauli increment from \(p_0\) to \(p_1\), the increment parameter is \(r=(p_1-p_0)/(1-4p_0/3)\), and the full fresh bath has entropy at most \(m h_4(r)\) for \(m\) conditioning qubits. Its diagonal Pauli weights are input independent, so the dephasing entropy bound uses the whole bath, not a replacement environment.

For many target systems \(Q_1,\ldots,Q_m\) and the SAME \(C\) map, use the prefix chain. Define
\[
\Gamma_j=I(V:Q_j\mid Q_{<j}C')-I(V:Q_j\mid Q_{<j}C).
\]
Then
\[
\Gamma_j=I(V:F\mid C'Q_{<j})-I(V:F\mid C'Q_{\le j}),
\]
so
\[
\boxed{\sum_j\Gamma_j
=I(V:F\mid C')-I(V:F\mid C'Q^m),\qquad
\left|\sum_j\Gamma_j\right|\le2S(F).}
\tag{D20.36}
\]
The bath is charged once, not once per target. This independently verifies B's aggregate repair. The signed term still needs a physical comparison to external local optimization to control G.

## D20.8. Independent checks of the scale branch's interior noise modulus and tail constants

For a physical qubit \(Q\) and fixed arbitrary \(C\), let \(\rho(p)=(\mathcal N_p\otimes\operatorname{id}_C)(\omega_{QC})\), with \(0<p<3/4\). With \(a=2p/3\) and \(\rho_C\) fixed,
\[
a\,I_Q\otimes\rho_C\preceq\rho(p)
\preceq2I_Q\otimes\rho_C.
\]
Both bounds use the SAME operator \(I_Q\otimes\rho_C\). Thus log monotonicity legitimately gives
\[
\log a\,I
\preceq\log\rho(p)-I_Q\otimes\log\rho_C
\preceq I.
\]
No commutation of \(\rho\) and \(I_Q\otimes\rho_C\) is assumed. The spectral oscillation is at most \(\log(3/p)\). The derivative has trace zero and half trace norm at most 1 because \(\mathcal N'_p=\frac13\sum_a\operatorname{Ad}_{\sigma_a}-\operatorname{id}\) is a difference of two channels. Therefore Jordan decomposition gives
\[
\left|\frac{d}{dp}S(Q\mid C)\right|
\le\log(3/p).
\tag{D20.37}
\]
Two conditional entropies per coherent-information hybrid increment, and the factor two in \(t\), imply
\[
|t_p(\tau)-t_q(\tau)|
\le4n|p-q|\log\frac3{\min(p,q)}
\quad(0<p,q<3/4).
\tag{D20.38}
\]
It is independent of purifier dimension and canonical complement support.

For \(p\in[p_-,p_+]\) and \(q_m=p-\kappa/m\ge p_-/2\), a hypothetical physical bound \(b_m(p)\le2a_m(q_m)+Cm^\beta\) would give
\[
G_m(p)\le8\kappa\log(6/p_-)+C m^\beta.
\]
Thus its explicitly conditional gain tail would be
\[
\boxed{\mathcal T_G(n,p)
\le\frac{8\kappa\log(6/p_-)}n
+\frac{C n^{\beta-1}}{2-2^\beta}.}
\tag{D20.39}
\]
The onset includes \(n\ge2\kappa/p_-\). The physical premise is OPEN. This audits constants; it is not a new \(G\) converse.

## D20.9. Audit of the true-bath synergy and entropy-accumulation scope

The actual pair-12 marginals of the states (D20.23) are \(P\) and \(Q/3\). In the true pair environment, the one-error sector has probability \(2p(1-p)\), independently of the logical bit. Within each \(\{|a0\rangle,|0a\rangle\}\) block the normalized coherence is \(c_0=-1\) or \(c_1=1/3\). The symmetric/antisymmetric measurement therefore has conditional distributions
\[
P(Y|0)=(0,2r,1-2r),\quad
P(Y|1)=(4r/3,2r/3,1-2r),\quad r=p(1-p).
\]
Its accessible bit information is exactly \(r h_2(1/3)\). Each single environment has zero bit information, because every single physical input marginal is \(I/2\). Independent four-spin blocks give at least \(\lfloor n/4\rfloor r h_2(1/3)\) bits in the full true bath, and dephasing the full purifier to the bit label proves the same lower bound for \(I(R:E)\).

This independently verifies C20.3. An unrestricted entropy-accumulation penalty equal to maximal exported bath information is therefore linear for this natural allocation. This is an arbitrary-input statement, not a nearoptimal leakage lower bound. The generalised EAT non-signalling hypothesis must be checked on the actual retained-memory/environment allocation; it is not implied by single-site bath blindness.

## D20.10. Final audit status

Passed: A support repair and summable score schedule; A common-mean drift cancellation with the steered local term retained; B/root positive conditional response measure, total mass, moment/Loewner constraints and joint/marginal measure order; B one-site transport and signed aggregate changing-C repair; C Bob-only and interior continuity constants, conditional buffered tail, actual bath-synergy scope.

New actual negative results: (i) the soft nearoptimal center can have a linear single-test drift, despite logarithmic support cost; (ii) full-R complete-singlet conditional MI grows under IID noise at two interior parameters; (iii) changing only the conditioning block has either sign even on the actual singlet/full-R family, with explicit open parameter neighborhoods and constant-deficit padding.

Not established: an inequality comparing the joint response with an EXTERNALLY reoptimized local response, an effective actual G tail, a new certified capacity interval, or analytic tight R(p). The conditional recurrence/buffer premise remains OPEN.
