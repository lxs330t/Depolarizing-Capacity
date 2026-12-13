# Round 25 D: support-safe curvature audit and explicit truncation

**Status.** The effective tail of the actual optimized gain remains **OPEN**. This note proves uniform, explicit reductions and actual-channel stress tests. None of the stress tests is a counterexample to the deficit-paid, integrated gain inequality. The historical operational equality is an inherited premise, not a theorem proved here.

All logarithms in entropies and relative entropies are base two. `ln` is natural. The physical channel is
\[
 N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
 \qquad p\in I=[p_-,p_+]\Subset(0,1/4).
\]
Set \(r_-=4p_-/3\). For even \(n\), \(A_n\) is the **complete** physical singlet space of dimension \(d_n=\operatorname{Cat}_{n/2}\), and \(K=N_p^{\otimes n}\operatorname{Ad}_{V_n}\). Its entire genuine complement is \(K^c\). No bath dephasing is performed.

For any input state \(\rho\),
\[
 t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)
 =S(\rho)-2I(R:E).
\]
Define \(a_n=\max t_K\), \(b_n=\max t_{K\otimes K}\), and \(G_n=b_n-2a_n\). The optimization domains of \(b_n\) and \(a_{2n}\) differ.

For a joint input \(\tau\), let
\[
 \tau_i=\operatorname{Tr}_{3-i}\tau,\quad
 \beta=\tau_1\otimes\tau_2,\quad X=\tau-\beta,\quad
 \rho_s=(1-s)\beta+s\tau,
 \quad \delta_i=a_n-t_K(\tau_i).
\]
Write \(F=K\otimes K\), \(F^c=K^c\otimes K^c\), and
\[
 J_\omega(Y)=\frac1{\ln2}\int_0^\infty
 \operatorname{Tr}[Y(\omega+u)^{-1}Y(\omega+u)^{-1}]\,du,
\]
with inverses on the fixed support. The signed curvature is
\[
 q_s=J_{\rho_s}(X)+2J_{F^c\rho_s}(F^cX)-2J_{F\rho_s}(FX).
\]
The exact optimization identity is
\[
 G_n=\sup_\tau\left\{
 \int_0^1(1-s)q_s\,ds-\delta_1-\delta_2\right\}.
 \tag{D.1}
\]
We keep the deficits throughout.

## D.1 Fixed supports, metric monotonicity, and the sharp product-root budget

Let \(M_i=\operatorname{supp}\tau_i\), \(r_i=\dim M_i\). Positivity implies
\(\operatorname{supp}\tau\subset M_1\otimes M_2\): the expectation of each positive projector onto a marginal kernel is zero, so that projector annihilates \(\tau^{1/2}\). Thus \(\beta\) is faithful on the entire relevant input face, and \(\rho_s\) is faithful on that face for every \(s<1\). For a channel \(M\), all \(M\rho_s\), \(s<1\), are faithful on the support of \(M\beta\). This justifies every metric below without assuming a lower bound on the nonzero eigenvalues of the marginals.

For any CPTP map \(M\), relative-entropy DPI applied to \(\omega+hY\) and \(\omega\), followed by the second derivative at \(h=0\), gives
\[
 J_{M\omega}(MY)\le J_\omega(Y).
 \tag{D.2}
\]
In particular,
\[
 -J_{\rho_s}(X)\le q_s\le3J_{\rho_s}(X).
 \tag{D.3}
\]
The lower bound follows from \(J_B\le J_A\) and \(J_E\ge0\); the upper bound follows from \(J_E\le J_A\) and \(J_B\ge0\). No DPI is asserted for the signed combination itself.

**Theorem D.1 (sharp equal-rank budget).** For every finite-dimensional bipartite state \(\tau\),
\[
 \boxed{J_\beta(\tau-\beta)\le\frac{r_1r_2-1}{\ln2}.}
 \tag{D.4}
\]
When \(r_1=r_2=d\), this upper bound is attained by a maximally entangled pure \(\tau\), with \(\beta=I/d^2\). This is sharpness of the **input metric budget**, not of \(G_n\).

**Proof, including the noncommuting steps.** Diagonalize \(\beta\), with eigenvalues \(b_u>0\). In that basis,
\[
 (\ln2)J_\beta(Y)=\sum_{u,v}|Y_{uv}|^2\,c(b_u,b_v),
 \quad c(a,b)=\frac{\ln a-\ln b}{a-b},\quad c(a,a)=a^{-1}.
\]
The logarithmic mean \(L(a,b)=(a-b)/(\ln a-\ln b)\) is at least \(\sqrt{ab}\), hence \(c(a,b)\le(ab)^{-1/2}\). One direct proof sets \(a/b=e^{2z}\), so \(L(a,b)/\sqrt{ab}=\sinh z/z\ge1\).

Since \(D\ln\beta[\beta]=I\) on the support and \(\operatorname{Tr}\tau=\operatorname{Tr}\beta=1\), expanding \(Y=\tau-\beta\) yields
\[
 (\ln2)J_\beta(X)
 =\operatorname{Tr}[\tau D\ln\beta[\tau]]-1
 \le\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2-1.
 \tag{D.5}
\]
Put \(Y=\beta^{-1/4}\tau\beta^{-1/4}\ge0\). Its eigenvalues are nonnegative, so
\(\operatorname{Tr}Y^2\le(\operatorname{Tr}Y)^2\). This is valid even when \(\tau\) and \(\beta\) do not commute.

In marginal eigenbases, write \(\tau_1=\sum_i\lambda_i|i\rangle\langle i|\), \(\tau_2=\sum_j\mu_j|j\rangle\langle j|\), and \(p_{ij}=\langle ij|\tau|ij\rangle\). The diagonal entries form a classical distribution with row sums \(\lambda_i\) and column sums \(\mu_j\). Therefore
\[
 \begin{aligned}
 \operatorname{Tr}Y
 &=\operatorname{Tr}(\tau\beta^{-1/2})
 =\sum_{i,j}\frac{p_{ij}}{\sqrt{\lambda_i\mu_j}}\\
 &\le\left(\sum_{i,j}\frac{p_{ij}}{\lambda_i}\right)^{1/2}
       \left(\sum_{i,j}\frac{p_{ij}}{\mu_j}\right)^{1/2}
 =\sqrt{r_1r_2}.
 \end{aligned}
 \tag{D.6}
\]
Combining (D.5)–(D.6) proves the claim. For maximally entangled \(\tau\), \(\beta=I/d^2\), and
\(\operatorname{Tr}X^2=1-d^{-2}\), giving equality. \(\square\)

**Lemma D.2 (metric along the mixture).** For \(s<1\),
\[
 J_{\rho_s}(X)\le\frac{J_\beta(X)}{1-s}.
 \tag{D.7}
\]
Use the flagged reference \(\Omega=(1-s)\beta\oplus s\tau\) and tangent \(Y=X\oplus0\). The tangent has trace zero and is supported in the first, faithful block. Forgetting the flag maps \((\Omega,Y)\) to \((\rho_s,X)\). By (D.2) and homogeneity of the metric,
\(J_{\rho_s}(X)\le J_\Omega(Y)=(1-s)^{-1}J_\beta(X)\).
This proof avoids any unproved operator-order assertion about a noncommutative logarithmic derivative. \(\square\)

Consequently the early signed integral obeys
\[
 -\frac{\eta(r_1r_2-1)}{\ln2}
 \le\int_0^\eta(1-s)q_s\,ds
 \le\frac{3\eta(r_1r_2-1)}{\ln2}.
 \tag{D.8}
\]
For the actual channel, \(r_1r_2\le d_n^2\). Thus arbitrarily nearly pure states do not require an assumed spectral gap. The cost of a uniform early cutoff is controlled by the **known dimension**. A cutoff of order \(d_n^{-2}\) is exponentially small in \(n\); this is not a polynomial-time evaluation theorem.

## D.2 The singular terminal endpoint costs only a dimension-free logarithm

**Theorem D.3 (exact terminal payment).** For any states \(\tau,\beta\) with \(\operatorname{supp}\tau\subset\operatorname{supp}\beta\), any channel \(M\), and \(s_0\in(0,1)\),
\[
 \boxed{\int_{s_0}^1(1-s)J_{M\rho_s}(MX)\,ds
 =D(M\tau\|M\rho_{s_0})\le-\log_2s_0.}
 \tag{D.9}
\]

**Proof.** For \(s<1\), differentiate \(D(M\tau\|M\rho_s)\). Since \(M\tau=M\rho_s+(1-s)MX\),
\[
 \begin{aligned}
 \frac d{ds}D(M\tau\|M\rho_s)
 &=-\frac1{\ln2}\operatorname{Tr}[M\tau D\ln(M\rho_s)[MX]]\\
 &=-(1-s)J_{M\rho_s}(MX).
 \end{aligned}
\]
The omitted first term is \(\operatorname{Tr}[M\rho_s D\ln(M\rho_s)[MX]]=\operatorname{Tr}MX=0\). Integrating to \(1-u\) and then taking \(u\downarrow0\) is legitimate because \(\rho_{1-u}\ge(1-u)\tau\), which implies
\(0\le D(M\tau\|M\rho_{1-u})\le-\log_2(1-u)\to0\).
The same operator inequality at \(s_0\), followed by operator monotonicity of log on the support, proves the bound. No derivative at the possibly singular state \(\tau\) is needed. \(\square\)

Let \(C_{s_0}=\int_{s_0}^1(1-s)q_s\,ds\). Its exact form is
\[
 C_{s_0}=D(\tau\|\rho_{s_0})
 +2D(F^c\tau\|F^c\rho_{s_0})
 -2D(F\tau\|F\rho_{s_0}).
\]
Using DPI for the two positive divergences separately gives
\[
 \boxed{-c_{s_0}\le C_{s_0}\le3c_{s_0},\qquad c_{s_0}=-\log_2s_0.}
 \tag{D.10}
\]
In particular, removing the final interval \([1-\epsilon,1]\) costs at most \(3[-\log_2(1-\epsilon)]\), uniformly in dimension, ranks, input spectrum, channel, and quantum ancillas. Much more strongly, the entire interval \([n^{-c},1]\) costs only \(3c\log_2 n\). This does not control the remaining interval beginning exponentially near zero.

Combining (D.8)–(D.10), for \(0<\eta<s_0<1\),
\[
 \left|\Xi(\tau)-\int_\eta^{s_0}(1-s)q_s\,ds\right|
 \le\frac{3\eta(d_n^2-1)}{\ln2}+3\log_2(1/s_0).
 \tag{D.11}
\]
For example, \(\eta=n^{-c}/d_n^2\), \(s_0=n^{-c}\) isolates the interval between exponential and polynomial mixing weights at an explicit cost
\(3n^{-c}/\ln2+3c\log_2n\). This is a real narrowing of the unresolved mechanism, not an estimate of its value.

## D.3 Independent audit of A's hard-testing reduction; an ultra-high cutoff

This subsection independently verifies the proposal sent by agent A, using the original Hirche–Tomamichel text, equations (1.6)–(1.7) and (2.60)–(2.63), and the definition of its new integral \(f\)-divergence. This is **not** a substitution of a measured divergence for Umegaki relative entropy.

For normalized states put
\[
 E_\gamma(\omega\|\zeta)=\operatorname{Tr}(\omega-\gamma\zeta)_+,
 \quad H_\Lambda(M)=\frac1{\ln2}\int_\Lambda^\infty
 \frac{E_\gamma(M\tau\|M\beta)}\gamma\,d\gamma,
 \quad\Lambda\ge1.
\]
The original integral identity for \(f(x)=x^2-1\), whose two second-derivative weights are both 2, gives the fully noncommutative formula
\[
 (\ln2)J_\beta(X)
 =2\int_1^\infty\left[
 E_\gamma(\tau\|\beta)+\gamma^{-3}E_\gamma(\beta\|\tau)
 \right]d\gamma.
 \tag{D.12}
\]
Here the convention at a singular \(\tau\) is the monotone limiting convention; the forward integral is finite because \(\beta\) is faithful on the input face. This can also be obtained by taking faithful approximants in the original formula and using (D.5).

Dropping the reverse nonnegative term and using (D.2),
\[
 0\le H_\Lambda(M)
 \le\frac{J_{M\beta}(MX)}{2\Lambda}
 \le\frac{r_1r_2-1}{2\Lambda\ln2}.
 \tag{D.13}
\]
Hockey-stick DPI implies \(H_\Lambda(F),H_\Lambda(F^c)\le H_\Lambda(\operatorname{id})\). Hence the signed ultra-tail satisfies
\[
 \left|H_\Lambda(\operatorname{id})+2H_\Lambda(F^c)-2H_\Lambda(F)\right|
 \le\frac{3(d_n^2-1)}{2\Lambda\ln2}.
 \tag{D.14}
\]
With \(\Lambda=\Gamma d_n^2\), the right side is at most \(3/(2\Gamma\ln2)\). Thus no unknown minimum marginal eigenvalue appears in a uniform hard-testing truncation.

For clarity, the **low** testing part is also explicit. Frenkel's identity is
\[
 D(\omega\|\zeta)=\frac1{\ln2}\int_1^\infty
 \left[\frac{E_\gamma(\omega\|\zeta)}\gamma+
 \frac{E_\gamma(\zeta\|\omega)}{\gamma^2}\right]d\gamma.
\]
For every channel, its difference from \(H_\Gamma(M)\) is nonnegative and at most
\(\log_2\Gamma+1/\ln2\). It also obeys DPI. Splitting off both the low and ultra-high parts therefore gives
\[
 \begin{aligned}
 \Xi(\tau)&=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
 \frac{E_\gamma(\tau\|\beta)+2E_\gamma(F^c\tau\|F^c\beta)
 -2E_\gamma(F\tau\|F\beta)}\gamma\,d\gamma+\mathcal E,\\
 |\mathcal E|&\le3\log_2\Gamma+\frac3{\ln2}+
 \frac3{2\Gamma\ln2}.
 \end{aligned}
 \tag{D.15}
\]
Taking the supremum **after retaining the same \(\tau\), its marginals, and its deficits** yields an exact finite-band optimization up to this explicit error. The logarithmic band width is \(2\log d_n=\Theta(n)\); finite-band is not finite-complexity or a completed tensorization bound.

The additional mixture-to-hard-tail bridge proposed by A was also checked independently. If \(\epsilon=1/(\Gamma+1)\),
\[
 L_\epsilon(M):=\int_0^\epsilon(1-s)J_{M\rho_s}(MX)ds
 =D(M\tau\|M\beta)-D(M\tau\|M\rho_\epsilon).
\]
Changing variables in the forward and reverse Frenkel integrals gives respectively the two nonnegative difference kernels
\[
 \frac{1-(1+t/\Gamma)^{-2}}t,
 \qquad \frac1{t^2}-\frac{\Gamma^2}{(1+\Gamma t)^2}.
\]
Let \(c_-=1-1/(2\ln2)\), \(c_+=1+1/(2\ln2)\). For \(\Gamma\ge1\),
\[
 -c_-\le L_\epsilon(M)-H_\Gamma(M)\le c_+.
 \tag{D.16}
\]
For the upper bound it is essential to pay the reverse positive term: its total kernel mass is \(1/(\Gamma+1)\), which cancels precisely the corresponding term excluded from the lower end of the forward kernel. The sharper upper envelope is \(c_+-\log_2(1+1/\Gamma)\). The negative high-threshold kernel mass is \(c_-\). Combining the signed coefficients gives an absolute discrepancy at most
\[
 3c_++2c_-=5+\frac1{2\ln2}<6\text{ bits}.
 \tag{D.17}
\]

## D.4 Actual-channel all-length exponential curvature spikes with negligible score

This is an exact actual-model obstruction to pointwise curvature payment. It is **not** an obstruction to integrated payment.

Fix two orthogonal four-spin singlets \(|0_L\rangle,|1_L\rangle\). For \(n=4m\), their product code is a lawful subspace of the **complete** \(A_n\). Let
\[
 \rho_q=(1-q)|0_L\rangle\langle0_L|+q|1_L\rangle\langle1_L|,
\]
and, across the two large blocks, take
\[
 \tau_q=\left[(1-q)|0_L0_L\rangle\langle0_L0_L|
 +q|1_L1_L\rangle\langle1_L1_L|\right]^{\otimes m}.
 \tag{D.18}
\]
The marginals are \(\rho_q^{\otimes m}\), of rank \(2^m\) and entropy \(m h_2(q)\). On their support \(\tau_q\) and \(\beta_q\) commute. A direct classical computation gives
\[
 (\ln2)J_{\beta_q}(\tau_q-\beta_q)
 =\sum_x\frac{p_x^2}{p_x^2}-1=2^m-1,
 \tag{D.19}
\]
independently of \(q\in(0,1)\). Here \(p_x\) is the Bernoulli product weight of the logical string \(x\). Also
\[
 \|\tau_q-\beta_q\|_1\le4m q,
 \tag{D.20}
\]
by the tensor-product telescoping inequality: for one paired bit the trace distance is exactly \(4q(1-q)\), and after reordering physical modules both distributions are products of \(m\) such pairs.

The actual depolarizing channel is
\(N_p=(1-r)\operatorname{id}+r\mathcal R\), \(r=4p/3\), with \(\mathcal R\) the completely replacing channel. Therefore the two-block receiver satisfies
\[
 F\beta_q\ge(r/2)^{2n}I,
\quad
 J_{F\beta_q}(FX)
 \le\frac{16m^2q^2}{\ln2}(2/r)^{2n}.
 \tag{D.21}
\]
The metric estimate follows from \(J_\omega(Y)\le\|Y\|_2^2/(\lambda_{\min}\omega\ln2)\), trace-norm contraction, and \(\|Y\|_2\le\|Y\|_1\).

Choose the fully explicit value, uniformly for every \(p\in I\),
\[
 \boxed{q_n=\frac{(r_-/2)^{\max(n,16)}}{16m}.}
 \tag{D.22}
\]
Then (D.21) is at most \(1/(16\ln2)\). Dropping the nonnegative environmental metric proves
\[
 \boxed{q_{s=0}\ge\frac{2^m-1-1/8}{\ln2}.}
 \tag{D.23}
\]
In contrast, since \(0\le a_n\le\log_2d_n\le n\) and \(t_K(\rho)\ge-3S(\rho)\),
\[
 0\le\delta_1+\delta_2\le2n+6m h_2(q_n)=O(n).
 \tag{D.24}
\]
Thus no universal inequality of the form
\(q_0\le P(n)(1+\delta_1+\delta_2)+h_n\), with \(P\) polynomial and \(h_n\) subexponential, can hold for all actual inputs. This remains true even though the marginals become arbitrarily close to pure states and have exponentially small entropy.

**The integrated net gain is strictly negative on this witness.** This requires a separate proof; blockwise separability alone does not imply it. For one eight-spin module let \(B_i=N_p^{\otimes8}(|i_Li_L\rangle\langle i_Li_L|)\). Both branches are pure at the input, so their individual coherent informations vanish, and
\[
 I_c(\tau_q^{\mathrm{module}},N_p^{\otimes8})
 =\chi_B-\chi_E\le\chi_B\le qD(B_1\|B_0).
\]
The last bound follows from the exact ensemble relative-entropy identity with reference \(B_0\). Since \(B_0\ge(r/2)^8I\),
\(D(B_1\|B_0)\le8\log_2(2/r_-)\). The score is consequently bounded by
\[
 t_{K_4\otimes K_4}(\tau_q^{\mathrm{module}})
 \le16q\log_2(2/r_-)-h_2(q).
\]
For (D.22),
\(\log_2(1/q_n)\ge16\log_2(2/r_-)+\log_2(16m)\), hence the right side is at most \(-4q_n\). Additivity on the product of the \(m\) modules gives
\[
 \boxed{t_F(\tau_{q_n})-2a_n\le-4m q_n-2a_n<0.}
 \tag{D.25}
\]
The sharp spike is therefore either integrated away or paid by the exact local deficits; it cannot refute the desired upper bound on \(G_n\). It rules out an unjustified replacement of the integrated problem by a pointwise Hessian estimate with polynomial constants.

**Strict full-rank version on the complete singlet.** The phenomenon is not an artifact of using a proper support face. Put
\[
 \widetilde\tau=(1-\kappa)\tau_{q_n}+\kappa I_{A_n\otimes A_n}/d_n^2,
 \qquad
 \kappa=\frac{q_n^{m+2}}{100(n+1)^2},
\]
and form its own product of marginals \(\widetilde\beta\) and tangent \(\widetilde X\). Both \(\widetilde\tau\) and \(\widetilde\beta\) have full rank on the complete \(A_n\otimes A_n\).

Extend the logical string basis to a basis of \(A_n\). If \(x\) is one of the \(2^m\) logical strings, its weight \(p_x\) is at least \(q_n^m\). The marginal diagonal entry is
\(u_x=(1-\kappa)p_x+\kappa/d_n\), and the joint diagonal entry at \((x,x)\) is at least \((1-\kappa)p_x\). Our choice satisfies
\[
 \frac{\kappa}{d_n(1-\kappa)p_x}\le\frac1{100}.
\]
Consequently, restricting the nonnegative classical chi-square sum to these diagonal pairs gives
\[
 (\ln2)J_{\widetilde\beta}(\widetilde X)
 =\sum_{x,y}\frac{\widetilde p_{xy}^2}{u_xu_y}-1
 \ge\left(\frac{100}{101}\right)^2 2^m-1.
\]
Also \(\|\widetilde X\|_1\le4mq_n+6\kappa\le5mq_n\). Thus
\[
 J_{F\widetilde\beta}(F\widetilde X)
 \le\frac{25}{256\ln2}<\frac1{8\ln2},
 \qquad
 \boxed{\widetilde q_0\ge
 \frac{(100/101)^2 2^m-5/4}{\ln2}.}
 \tag{D.25a}
\]
The last bound is already positive for \(m=1\), and is exponential for arbitrary \(m\).

The strict negative net gain also survives with an explicit estimate. The half trace distance between the original and perturbed input is at most \(\kappa\). Output dimensions can be taken as \(D_B=2^{2n}\), \(D_E\le2^{4n}\), \(D_A=d_n^2\le2^{2n}\). The uniform finite-dimensional entropy bound therefore gives
\[
 |t_F(\widetilde\tau)-t_F(\tau_{q_n})|
 \le14n\kappa+5h_2(\kappa)\le mq_n.
\]
For the last inequality, use \(h_2(x)\le x\log_2(e/x)\),
\(q^{m+1}\log_2(1/q)\le[(m+1)e\ln2]^{-1}<(m+1)^{-1}\), and \(\log_2(100(n+1)^2)+\log_2e<9+2(n+1)\). Dividing by \(mq\) bounds the left side by
\[
 \frac{24n+63}{100m(n+1)^2}<1\qquad(n=4m\ge4).
\]
It follows that
\[
 t_F(\widetilde\tau)-2a_n\le-3mq_n-2a_n<0.
 \tag{D.25b}
\]
The marginal entropy is at most
\(m h_2(q_n)+\kappa n+h_2(\kappa)\); hence the full-rank deficits remain \(O(n)\). This provides a full-domain, full-rank actual counterexample to pointwise polynomial curvature payment, with a rigorously nonpositive integrated gain.

**Even marginal \(o(n)\)-near-optimality does not remove pointwise spikes.** This extension uses the separately inherited constant-cost length theorem
\[
 0\le a_k-a_{k-2}\le32.
 \tag{D.25c}
\]
For even \(n\ge8\), take \(m=\lfloor\sqrt n/2\rfloor\), \(N=n-4m\ge2\), and let \(\alpha_N\) be an exact optimizer of \(a_N\). Use \(\alpha_N\otimes\alpha_N\) as a product input on the first \(N\) spins of the two blocks, tensor the unperturbed bad-module state (D.18) on the remaining \(4m\) spins, and set
\(q=(r_-/2)^{\max(4m,16)}/(16m)\).

Both the actual channel and its true complement factor on this lawful product-singlet subspace. The BKM metric is stable under a common tensor factor:
\[
 J_{\omega\otimes\sigma}(Y\otimes\sigma)=J_\omega(Y).
\]
To verify this, diagonalize \(\sigma\) with eigenvalues \(u_k\); each matrix-element contribution has the factor \(u_k^2 c(u_k\lambda_i,u_k\lambda_j)=u_kc(\lambda_i,\lambda_j)\), and \(\sum_k u_k=1\). This works on the support even if \(\alpha_N\) is singular. Hence the actual signed curvature \(q_0\) of the padded state is exactly that of its bad modules and obeys (D.23) with \(n\) replaced there by \(4m\).

On each large block, the marginal score equals \(a_N+m t_{K_4}(\rho_q)\). Telescoping (D.25c) gives
\(a_n-a_N\le32(4m)/2=64m\), and thus
\[
 0\le\delta_1+\delta_2\le128m+6m h_2(q)=O(\sqrt n)=o(n),
 \quad
 q_0\ge\frac{2^m-1-1/8}{\ln2}.
 \tag{D.25d}
\]
The latter exceeds every polynomial in \(n\). Under the already inherited qualitative \(G_n=o(n)\), the same joint input is also \(o(n)\)-near-optimal for \(b_n\): its gap is at most
\(G_n+128m+3m h_2(q)=o(n)\).

This refutes a pointwise polynomial curvature lemma even if it is restricted only by marginal or joint **rate-near-optimality**. It does not refute an exact-optimizer or constant-deficit statement, and it does not refute any of the integrated inequalities sought in this round. The length theorem is explicitly inherited, not proved anew by the numerical checks.

## D.5 Actual-channel information fragility with retained memory

The original LaRacuente–Smith example shows that arbitrarily weak depolarization can remove an unbounded fraction of mutual information. The following direct specialization uses the actual complete-singlet channel, with explicit constants, and does not require treating logical \(K_4\) as a depolarizing channel.

Let
\[
 |\psi_\pm\rangle=\sqrt{1-q}|0_L\rangle\pm\sqrt q|1_L\rangle,
 \quad
 \omega_{CA}=\frac12\sum_{c=\pm}|c\rangle\langle c|_C\otimes|\psi_c\rangle\langle\psi_c|.
\]
Then \(I(C:A)_\omega=h_2(q)\). Put \(\lambda_*=(r_-/2)^4\), and let \(H=K_4(|0_L\rangle\langle1_L|+|1_L\rangle\langle0_L|)\). Its trace norm is at most 2. The average receiver output is at least \(\lambda_*I\); the two deviations are \(\pm\sqrt{q(1-q)}H\). The upper bound on relative entropy by the Petz order-two divergence, followed by \(\ln(1+x)\le x\), gives
\[
 I(C:B)\le\frac{4q(1-q)}{\lambda_*\ln2}.
\]
Therefore
\[
 \boxed{\frac{I(C:B)}{I(C:A)}
 \le\frac{4(1-q)}{\lambda_*\ln2\,\log_2(1/q)}\longrightarrow0.}
 \tag{D.26}
\]
Tensoring \(m\) independent copies embeds this construction legally in \(A_{4m}\) and preserves the ratio. Padding by independent pure pair singlets covers every even \(n\ge4\). Every mixed \(CA\) state here can be purified by an additional retained reference; no purification is discarded to obtain the inequality.

Thus a spectrum-independent reverse mutual-information estimate on **all** actual inputs, even with classical memory, is false. An optimizer-restricted, already-smoothed, or deficit-paid version is not refuted. This is why a lower bound on receiver response cannot simply be assumed from finite local noise strength.

## D.6 What the effective-tail goal would imply, and what strong converse does not imply

Assume the inherited equality
\[
 Q(N_p)=\lim_n a_n(p)/n,
\quad Q(N_p)-a_n(p)/n=T_f(n,p)+T_G(n,p),
\]
and the inherited effective bound on \(T_f\). If the target supplies a computable bound
\(0\le T_G(n,p)\le\epsilon_G(n,p)\to0\), with a computable convergence modulus and computable noise parameter \(p\), then \(Q(N_p)\) is a computable real, uniformly wherever all these data are uniform.

Here is the algorithmic implication in detail. The finite-dimensional objective \(t_K\) has a computable uniform entropy modulus on the compact state space. With half trace distance \(\zeta\), the elementary entropy bound gives a usable modulus
\[
 |t_K(\rho)-t_K(\sigma)|
 \le2[\zeta\log D_B+h_2(\zeta)]
 +2[\zeta\log D_E+h_2(\zeta)]
 +[\zeta\log d_n+h_2(\zeta)],
\]
in its usual small-\(\zeta\) range; dimensions \(D_B=2^n\), \(D_E\le4^n\) are explicit. A finite rational net of states, and interval computations of the channel and entropy, therefore compute \(a_n/n\) to any prescribed finite precision. Choose \(n\) so that the two certified tails are below half the desired precision, and compute that finite optimum to the other half. This is enormous finite computation, but it is a genuine capacity-computation theorem if the tail modulus is proved.

The original Cubitt–Elkouss–Matthews–Ozols–Pérez-García–Strelchuk theorem constructs channels, with dimensions allowed to vary, whose positive quantum capacity is invisible to any prescribed finite number of coherent-information regularization steps. It does **not** prove that ordinary quantum capacity is uncomputable, and it does not rule out an explicit modulus for this fixed qubit depolarizing family. Nevertheless, a channel-independent finite-step cutoff or an unstated effective Fekete lemma would bypass precisely the phenomenon the original theorem warns about.

We inspected the new Beigi–Tomamichel preprint 2609.11771v2, Theorem 1 and its blowing-up/low-degree Stinespring-projector interface. If accepted, its conclusion is an exponential strong converse **above the unknown regularized capacity**: rates at least \(Q(N)+\gamma\), for sufficiently large block length, have exponentially decaying fidelity. This does not by itself upper-bound \(Q(N)-a_n/n\). The code conversion controls nonzero success at a rate; it does not say that a finite-block entropy optimum already approximates capacity. Its low-degree operator approximation could be a useful new geometric input, but an explicit transfer theorem to the same deficit-paid objective is still required.

Likewise an explicit upper bound \(U(p)\) from an antidegradable extension (including the candidate \(U(p)=\max(1-4p,0)\) in 2608.01308v1's Pauli specialization) would give
\[
 0\le T_G(n,p)\le U(p)-a_n(p)/n-T_f(n,p).
\]
This is a valid finite certificate if all terms are certified. Its limit is \(U(p)-Q(N_p)\), which need not vanish. No convergence modulus follows unless one proves equality or provides a converging hierarchy of external upper bounds. The new preprints' mathematical claims have not been independently re-proved in this audit.

The operational identity itself remains an inherited premise. The easy direction is \(t_K\le I_c(K,\rho)\), since \(t_K=I_c-I(R:E)\); hence the singlet score rate cannot exceed ordinary capacity. The reverse direction needs both a capacity-achieving code theorem and a valid negligible-overhead passage into the **physical singlet embedding**. Dimension counting alone does not prove that passage: an arbitrary isometry into a same-size singlet does not intertwine the physical product noise. This note does not challenge a separately proved historical singlet reduction, but it records exactly which nontrivial interface must be cited before promoting an effective score theorem into an operational rate theorem.

## D.7 Positive sufficient versions that survive the audit

Let \(B_{n,\Gamma}(\tau)\) denote the signed finite testing-band integral in (D.15). The genuinely new physical statement needed can be posed as
\[
 B_{n,\Gamma_n}(\tau)\le\delta_1+\delta_2+h_n
 \quad\text{for the same joint input and its same marginals.}
 \tag{D.27}
\]
With \(\Gamma_n=n^c\), this gives
\(G_n\le h_n+3c\log_2n+3/\ln2+3/(2n^c\ln2)\). Explicit dyadic summability of \(h_n/n\) then supplies the intended tail. This is a sufficient condition, not a proved consequence of complete-singlet covariance.

A weaker admissible version is
\[
 B_{n,\Gamma_n}(\tau)\le(1+\varepsilon_n)(\delta_1+\delta_2)+h_n.
\]
Because \(-3\log d_n\le t_K\le\log d_n\), one has \(\delta_1+\delta_2\le8n\). Thus it gives \(G_n\le8n\varepsilon_n+h_n+O(\log n)\), with all errors explicit. It still needs a real estimate; (D.4), ordinary DPI, or complete-singlet irreducibility does not imply it.

An optimizer-restricted proof is sufficient only if it includes a quantitative selection lemma: excluded states must be shown unable to improve the *joint* objective after local reoptimization. A bound on the measure, rank, or distance of an exceptional input set is not enough by itself. Near-pure support regularization must preserve the deficits and be paid using a stated entropy modulus, rather than discarding boundary optimizers.

**Final audit disposition.** Uniform endpoint payment, sharp product-root budget, a finite high-testing band, and explicit actual-model curvature/fragility calibrations are established. The deficit-paid value of that band and the effective optimized \(G_n\) tail remain open. No new tight capacity, noise threshold, or numerical capacity interval is claimed.
