# C20: noise transport, a buffered tail interface, and a conditional-information obstruction

All logarithms are base 2, except the constant `e`. The physical Pauli parameter is the total nonidentity probability. This branch proves actual all-input parameter-transport estimates and an actual full-singlet bath-synergy theorem. It does **not** prove the missing physical buffered comparison, an effective actual gain tail, or an analytic capacity formula.

## C20.1. Frozen objects and the fixed-reference score

Let
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{C20.1}
\]
For even `n`, let `A_n=M_(n,0)` be the full singlet input space and let `K_(n,p)` be its physical isometric embedding followed by `N_p^tensor n`. For a full purifier `R` of a legal input `tau`,
\[
I_c(\tau,K)=S(B)-S(E)=-S(R\mid B),\qquad
 t_K(\tau)=2I_c(\tau,K)-S(\tau).
\tag{C20.2}
\]
The entire true complement `E` is used in the first expression. The second expression is the exact entropy-duality identity on the full pure `RBE` output. It does not discard or measure the environment.

Write
\[
a_n(p)=\max_{\mathcal S(A_n)}t_{K_{n,p}},\quad
b_n(p)=\max_{\mathcal S(A_n\otimes A_n)}t_{K_{n,p}\otimes K_{n,p}},\quad
G_n(p)=b_n(p)-2a_n(p).
\tag{C20.3}
\]
These are the inherited objects; no identification of `A_n tensor A_n` with `A_(2n)` is made.

## C20.2. Actual noise-parameter transport with no reference-dimension cost

For `0<=x<=1`, define
\[
 g(x)=(1+x)h_2\!\left(\frac{x}{1+x}\right),\qquad
 F_2(x)=2x+g(x),\qquad
 \omega(x)=4F_2(x).
\tag{C20.4}
\]
Set all three functions to zero at `x=0`. Winter's conditional-entropy continuity theorem [C-L1, Lemma 2] says
\[
\frac12\|\rho_{QC}-\sigma_{QC}\|_1\le x
\quad\Longrightarrow\quad
|S(Q\mid C)_\rho-S(Q\mid C)_\sigma|
\le2x\log\dim Q+g(x).
\tag{C20.5}
\]
The conditioning system `C` is arbitrary quantum, with no dimension factor.

**Theorem C20.1.** For every even `n`, every legal input `tau`, and any `p,q in [0,1]`,
\[
\boxed{|t_{K_{n,p}}(\tau)-t_{K_{n,q}}(\tau)|
\le n\omega(|p-q|).}
\tag{C20.6}
\]
Consequently,
\[
\boxed{|a_n(p)-a_n(q)|\le n\omega(|p-q|),\qquad
|b_n(p)-b_n(q)|\le2n\omega(|p-q|).}
\tag{C20.7}
\]
For `0<=p,q<3/4`, monotonicity under receiver degradation additionally gives
\[
\boxed{|G_n(p)-G_n(q)|\le2n\omega(|p-q|).}
\tag{C20.8}
\]
The estimates hold for arbitrary isometrically embedded input subspaces, not only singlets. Their role here is a technical, uniform transport theorem, not a new singlet converse.

**Proof.** First,
\[
\mathcal N_p-\mathcal N_q
=(p-q)\left[\frac13\sum_a\operatorname{Ad}_{\sigma_a}-\operatorname{id}\right]
\]
and the diamond distance of two channels is at most 2, so
\[
\frac12\|\mathcal N_p-\mathcal N_q\|_\diamond\le|p-q|.
\tag{C20.9}
\]
Equality also holds by using half of a maximally entangled input, since the four Pauli Choi states are orthogonal; only the upper bound is needed.

Fix the full purification `|psi_tau>_(R A_n)` once and embed it into the `n` physical input qubits. Interpolate by applying `N_q` on sites `1,...,j` and `N_p` on the other sites. Let `rho^j_(R B^n)` be the corresponding output. Consecutive states have trace distance at most `d=|p-q|`. Because channels are trace preserving, their common marginal on `R B_barj` is exactly the same. Thus
\[
\begin{aligned}
I_c(\rho^j)-I_c(\rho^{j-1})
={}&S(B_j\mid B_{\bar j})_{\rho^j}
-S(B_j\mid B_{\bar j})_{\rho^{j-1}}\\
&-S(B_j\mid RB_{\bar j})_{\rho^j}
+S(B_j\mid RB_{\bar j})_{\rho^{j-1}}.
\end{aligned}
\tag{C20.10}
\]
Each conditional system being scored is only the physical Bob qubit `B_j`. Two applications of (C20.5) give an absolute bound `2 F_2(d)` for this coherent-information increment. Summing `n` increments and multiplying by 2 for the tilted score proves (C20.6); the input entropy has not changed. Maximizing the same pointwise estimate over the same input domains gives (C20.7), using `2n` physical sites for `b_n`.

For the improvement (C20.8), assume `p<=q<3/4`. The Bloch contraction factors satisfy `eta_r=eta_q/eta_p in[0,1]` for a valid depolarizing parameter `r in[0,3/4]`; hence `N_q=N_r circle N_p`. Coherent information is monotone under receiver postprocessing, so both `a_n` and `b_n` are nonincreasing in `p`. Put
\[
 A=a_n(p)-a_n(q)\in[0,n\omega(d)],\qquad
 B=b_n(p)-b_n(q)\in[0,2n\omega(d)].
\]
Then `G_n(p)-G_n(q)=B-2A` lies in `[-2n omega,2n omega]`. QED.

This is the Leung-Smith hybrid argument [C-L2, Theorem 11] with Winter's sharper conditional-entropy modulus, specialized to the actual Pauli parameter and the tilted score. No claim of literature priority is made.

For later use, the elementary bound
\[
 g(x)=(1+x)\log(1+x)-x\log x
\le x\log\frac{2e}{x}\quad(0<x\le1)
\tag{C20.11}
\]
follows from `(1+x)ln(1+x)<=x(1+ln(1+x))` and `1+x<=2`. In particular,
\[
\omega(x)\le4x\left[2+\log\frac{2e}{x}\right].
\tag{C20.12}
\]
There is no inverse smallest eigenvalue, rare-branch division, or `p`-dependent singular constant.

### C20.2a. A stronger linear modulus on every positive-noise interval

The actual depolarizing channel supplies more than generic trace-distance continuity. The following sharpened theorem is the preferred parameter transport in the target compact interval.

**Theorem C20.1a (actual conditional modular bound).** Let \(0<p,q<3/4\), \(d=|p-q|\), and \(r=\min(p,q)\). For every legal full-reference input,
\[
\boxed{|t_{K_{n,p}}(\tau)-t_{K_{n,q}}(\tau)|
\le4nd\log(3/r).}
\tag{C20.6a}
\]
The same maximum argument and monotonicity give
\[
\boxed{\begin{aligned}
|a_n(p)-a_n(q)|&\le4nd\log(3/r),\\
|b_n(p)-b_n(q)|&\le8nd\log(3/r),\\
|G_n(p)-G_n(q)|&\le8nd\log(3/r).
\end{aligned}}
\tag{C20.6b}
\]
The full-reference leakage for a fixed input satisfies
\[
0\le\ell_q(\tau)-\ell_p(\tau)
\le2n(q-p)\log(3/p)\quad(0<p<q<3/4).
\tag{C20.6c}
\]

**Proof.** Consider one physical qubit \(Q\) with any quantum system \(C\) and a fixed input \(\omega_{QC}\). Let \(\rho_{QC}(u)=(\mathcal N_u\otimes\operatorname{id}_C)(\omega)\). The marginal \(\rho_C=\omega_C\) is independent of \(u\). Since
\[
\mathcal N_u=(1-4u/3)\operatorname{id}
+(4u/3)\mathcal R,\qquad
\mathcal R(\omega_{QC})=I_Q/2\otimes\omega_C,
\]
and \(u<3/4\),
\[
\frac{2u}{3}I_Q\otimes\rho_C
\preceq\rho_{QC}(u)
\preceq2I_Q\otimes\rho_C.
\tag{C20.6d}
\]
For the universal upper bound, pinch an arbitrary positive bipartite state in a two-element basis of \(Q\). The pinching inequality gives
\[
\rho\preceq2\sum_i|i\rangle\langle i|\otimes\rho_{ii},
\]
and each positive diagonal block \(\rho_{ii}\) is at most \(\rho_C=\sum_i\rho_{ii}\). This proves the upper bound without any commutativity assumption.

Restrict to \(Q\otimes\operatorname{supp}\rho_C\), on which all states at \(u>0\) are strictly positive. Operator monotonicity of the logarithm gives, on this same support,
\[
\log(2u/3)I
\preceq L_u:=\log\rho_{QC}(u)-I_Q\otimes\log\rho_C
\preceq I.
\tag{C20.6e}
\]
Both bounding operators in (C20.6d) contain the same \(I_Q\otimes\rho_C\); no assertion that it commutes with \(\rho_{QC}\) is made or needed. The spectral oscillation of the Hermitian \(L_u\) is at most \(\log(3/u)\).

The derivative is
\[
\dot\rho=[(\mathcal P-\operatorname{id}_Q)\otimes\operatorname{id}_C](\omega),
\qquad
\mathcal P=\frac13\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\]
It has trace zero and \(\|\dot\rho\|_1/2\le1\), since \(\mathcal P\) and \(\operatorname{id}\) are channels. Exact entropy differentiation gives
\[
\frac{d}{du}S(Q\mid C)_{\rho(u)}
=-\operatorname{Tr}\dot\rho\,L_u.
\]
For a trace-zero Hermitian \(X\) and a Hermitian \(L\) with spectrum in \([a,b]\), the Jordan decomposition gives \(|\operatorname{Tr}XL|\le(b-a)\|X\|_1/2\). Thus
\[
\left|\frac{d}{du}S(Q\mid C)\right|\le\log(3/u).
\tag{C20.6f}
\]
Integrate from \(p\) to \(q\). Apply this bound to both conditional entropies in the exact one-site identity (C20.10), then sum the physical sites and multiply by 2 for \(t\). This proves (C20.6a). The same proof also yields the slightly stronger integral modulus
\[
4n\int_r^{\max(p,q)}\log(3/u)\,du.
\]
Equation (C20.6b) follows as in Theorem C20.1. Finally \(\ell=S-I_c\) for fixed input, so its variation is half that of \(t\) in magnitude and is nonnegative under receiver degradation. QED.

This bound is independent of the amount and dimension of the quantum conditioning system. It uses an actual physical output-qubit replacement component, not a hypothesized quantum-memory order. Its constant diverges as \(r\to0\); the generic modulus (C20.6) remains available at the endpoint. There is no claim that noise continuity alone proves a block-length convergence modulus.

## C20.3. A fully explicit interface for a possible noise-buffered physical theorem

The following theorem is explicitly conditional on its displayed physical premise. Its premise is not proved in this branch.

**Theorem C20.2 (conditional buffered tail).** Fix a compact target interval `I=[p_-,p_+] subset (0,1/4)`, constants `kappa>0`, `C>=0`, `beta<1`, and an explicit even onset `n_0`. Suppose that for all even `m>=n_0`, all `p in I`, and `q_m=p-kappa/m>=0`, the actual optimized channels satisfy
\[
\boxed{b_m(p)\le2a_m(q_m)+Cm^\beta.}
\tag{C20.13}
\]
Then for every even `n>=max(n_0,kappa/p_-)`,
\[
\boxed{\begin{aligned}
\mathcal T_G(n,p)
:=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}
\le{}&\frac{8\kappa}{n}
\left[\log\frac{2en}{\kappa}+3\right]\\
&+\frac{Cn^{\beta-1}}{2-2^\beta}.
\end{aligned}}
\tag{C20.14}
\]
More sharply, for `n>=max(n_0,2kappa/p_-)`, the actual interior modulus gives
\[
\boxed{\mathcal T_G(n,p)
\le\frac{8\kappa\log(6/p_-)}n
+\frac{Cn^{\beta-1}}{2-2^\beta}.}
\tag{C20.14a}
\]
For `kappa=0`, the first term is interpreted as zero by continuity. A more general premise with an explicit remainder `r_m` gives
\[
\mathcal T_G(n,p)
\le\sum_{j\ge0}\omega\!\left(\frac{\kappa}{2^jn}\right)
+\sum_{j\ge0}\frac{r_{2^jn}}{2^{j+1}n}.
\tag{C20.15}
\]

**Proof.** From (C20.13),
\[
\begin{aligned}
G_m(p)&\le2[a_m(q_m)-a_m(p)]+Cm^\beta\\
&\le2m\omega(\kappa/m)+Cm^\beta,
\end{aligned}
\tag{C20.16}
\]
using the same legal input domain at both noise parameters. Divide by `2m`, then sum over `m=2^j n`. By (C20.12),
\[
\begin{aligned}
\sum_{j\ge0}\omega\left(\frac\kappa{2^jn}\right)
&\le\frac{4\kappa}{n}
\sum_{j\ge0}2^{-j}
\left[2+\log\frac{2en}{\kappa}+j\right]\\
&=\frac{8\kappa}{n}
\left[\log\frac{2en}{\kappa}+3\right],
\end{aligned}
\]
because both `sum 2^-j` and `sum j2^-j` equal 2. The remainder sum is
\[
\sum_{j\ge0}\frac{C(2^jn)^\beta}{2^{j+1}n}
=\frac{Cn^{\beta-1}}{2-2^\beta}.
\]
All errors are explicit, including the finite onset. No unknown `R`, `nR-a_n`, or leakage convergence rate enters. QED.

For the strengthened result (C20.14a), note that `q_m>=p_-/2`. Equation (C20.6b) gives `a_m(q_m)-a_m(p)<=4kappa log(6/p_-)`. Hence `G_m(p)<=8kappa log(6/p_-)+Cm^beta`. Summing its constant term with `sum_j1/(2^(j+1)n)=1/n` proves the sharper formula. The additional hypothesis is only the explicit positive-noise onset; the physical buffered premise is unchanged and remains unproved.

A recurrence with a buffered smaller-scale gain can likewise be converted to an unbuffered one: if
\[
G_{2m}(p)\le\theta G_m(p-\delta_m)+r_m,
\]
then (C20.8) gives
\[
G_{2m}(p)\le\theta G_m(p)+2\theta m\omega(\delta_m)+r_m.
\tag{C20.17}
\]
This is useful only after a genuine physical recurrence is proved. It is not obtained from the one-site response comparison or from continuity alone.

## C20.4. Single-site bath blindness can coexist with extensive true-bath information

We now give an actual physical theorem that sharply limits a direct non-signaling or unrestricted leakage-budget shortcut.

Let
\[
|s\rangle=(|01\rangle-|10\rangle)/\sqrt2,\quad
|t_+\rangle=|00\rangle,\quad
|t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2,\quad
|t_-\rangle=|11\rangle.
\]
Inside the complete four-spin singlet space define orthogonal vectors
\[
\begin{aligned}
|0_L\rangle&=|s\rangle_{12}|s\rangle_{34},\\
|1_L\rangle&=\frac{|t_+\rangle_{12}|t_-\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}}{\sqrt3}.
\end{aligned}
\tag{C20.18}
\]
Their total spin vanishes, and their pair-12 marginals are respectively `P=|s><s|` and `Q/3=(I-P)/3`. Every single physical qubit of both vectors is maximally mixed.

Let a fair classical bit `X` select these two vectors. Use the actual Stinespring isometry
\[
V_p|v\rangle=\sqrt{1-p}|v\rangle|0\rangle
+\sqrt{p/3}\sum_{a=x,y,z}\sigma_a|v\rangle|a\rangle.
\tag{C20.19}
\]
Write `E_i` for its true environment at physical site `i`.

**Theorem C20.3 (actual conditional bath synergy).** For every `0<p<1/4`,
\[
\boxed{I(X:E_i)=0\quad\text{for each single site }i,\qquad
I(X:E_1E_2)\ge p(1-p)h_2(1/3)>0.}
\tag{C20.20}
\]
Consequently,
\[
I(X:E_2\mid E_1)\ge p(1-p)h_2(1/3),
\tag{C20.21}
\]
even though neither single environment carries any information about `X`.

For every even `n>=4`, there is a lawful cq input on the complete `A_n` such that
\[
\boxed{I(X^{\lfloor n/4\rfloor}:E^n)
\ge\lfloor n/4\rfloor p(1-p)h_2(1/3).}
\tag{C20.22}
\]
The same lower bound holds for `I(R:E^n)` with the full input purifier `R`. On any declared compact `I=[p_-,p_+] subset(0,1/4)`, the coefficient is uniformly at least `p_-(1-p_-)h_2(1/3)>0`.

**Proof.** For either codeword, a one-site input is `I_2/2`. Directly tracing Bob in (C20.19),
\[
\mathcal N_p^c(I_2/2)
=\operatorname{diag}(1-p,p/3,p/3,p/3),
\]
independent of `X`; thus the first assertion follows exactly.

For the true pair bath, retain the one-error subspace spanned by `|a0>,|0a>` for `a=x,y,z`. Let `r=p(1-p)`. On each two-dimensional subspace the environment Gram block is
\[
\frac r3\begin{pmatrix}1&c_x\\c_x&1\end{pmatrix},
\qquad c_0=-1,\quad c_1=1/3.
\tag{C20.23}
\]
Indeed the off-diagonal entry is `(r/3)Tr[rho_x sigma_a tensor sigma_a]`, and the singlet/triplet isotropic correlations are `-1` and `1/3`. The entire one-error event has probability `2r` for either input, hence itself reveals no bit information.

Measure symmetric/antisymmetric position parity in each of these subspaces, merge the three Pauli labels, and merge all other bath outcomes into a third outcome. This is a physical projective measurement of the true bath; off-block coherences are not assumed absent. Its conditional probabilities, ordered as `(+,-,outside)`, are
\[
P(Y\mid X=0)=(0,2r,1-2r),\qquad
P(Y\mid X=1)=(4r/3,2r/3,1-2r).
\tag{C20.24}
\]
Conditional on the one-error event, the antisymmetric probability is 1 or `1/3`, with average `2/3`. Therefore
\[
\begin{aligned}
I(X:Y)&=2r\left[h_2(2/3)-\tfrac12h_2(1/3)\right]\\
&=r h_2(1/3).
\end{aligned}
\tag{C20.25}
\]
Quantum data processing gives `I(X:E1E2)>=I(X:Y)`. Equation (C20.21) follows by the MI chain rule and `I(X:E1)=0`.

For `n=4m`, choose independent fair bits and take the tensor product of the corresponding `A4` codewords. This is a legal subspace of the complete `A_(4m)`. The physical channel and the resulting cq state factor by four-spin blocks, so mutual information is additive. Discarding environments 3 and 4 within each block can only decrease it. This proves `m r h2(1/3)`. For `n=4m+2`, append one pure physical singlet in `A2`, which carries no bit information. Finally purify the input mixture as
\[
|\Psi\rangle_{R A_n}=2^{-m/2}\sum_{x^m}|x^m\rangle_R
\bigotimes_j|x_j{}_L\rangle.
\]
Dephasing `R` to `X^m` is a local channel, so `I(R:E^n)>=I(X^m:E^n)`. Since `p(1-p)` is increasing for `0<p<1/2`, the uniform compact-interval bound follows. QED.

The mechanism is exactly the actual same-count position coherence. The scalar classical noise count is independent of the encoded bit. The theorem therefore addresses the conditional rather than merely marginal content of the environment.

### Exact scope for entropy accumulation

The generalised EAT [C-L3, Lemma 3.6 and Theorem 4.1] requires a map on retained memory `M` and past environment `E_old` to satisfy
\[
\operatorname{Tr}_{\rm outputs,new\ memory}\mathcal M
=\mathcal R\circ\operatorname{Tr}_{M}
\tag{C20.26}
\]
for a fixed channel `R` on the old environment. For the natural two-step physical-noise allocation, this would imply `X -> E1 -> E1E2` is a data-processing chain whenever the only possible new source of `X` is the retained physical memory. But (C20.20) has `I(X:E1)=0` and `I(X:E1E2)>0`; no such map can exist on the declared actual family.

A leakage version that charges the unrestricted maximum correlation exported from a macroscopic input to its entire true bath has a penalty at least the linear lower bound (C20.22). Thus that generic maximum-leakage estimate cannot supply an `o(n)` remainder. This statement concerns that natural allocation and that unrestricted penalty. It does **not** exclude another allocation with a proved trusted-input constraint, an optimizer-restricted leakage estimate, or a signed receiver/bath cancellation.

The recent chain-rule analysis [C-L4, Sections 3.3–3.6 and Eq. (18)] makes the missing hypotheses explicit. Product marginal constraints in its stated marginal-constrained corollary are not implied by each physical singlet site's marginal being `I/2`. Nor does any theorem there directly control the signed combination of three entropies defining `t`. In particular the fresh side-information system in its new Section4 chain rule is classical, whereas the actual `E_i` and their same-count coherences here are quantum.

This is not a near-optimizer counterexample: no statement that the input in (C20.22) is optimal or near optimal is made. It is a rigorous obstruction to importing an all-input conditional-independence or zero-marginal-leakage shortcut.

## C20.5. Exact residual after soft external local-center repair

Agent A proves that for a local mean `tau_i`, an exact local optimizer `alpha_i`, and a small `q`, the lawful center `beta_i=(1-q)alpha_i+q tau_i` has small score deficit and
\[
D(\tau_i\Vert\beta_i)\le\log(1/q).
\tag{C20.27}
\]
The following identity specifies exactly what this repair does not remove. For `X=A,B,E`, write `tau_X` for the joint state in the corresponding experiment and `beta_X=beta_X1 tensor beta_X2`. Then
\[
\boxed{D(\tau_{X_1X_2}\Vert\beta_{X_1}\otimes\beta_{X_2})
=I(X_1:X_2)_\tau
+D(\tau_{X_1}\Vert\beta_{X_1})
+D(\tau_{X_2}\Vert\beta_{X_2}).}
\tag{C20.28}
\]
All quantities are finite: the buffered centers contain the input marginal supports, the joint input is supported on their product, and positivity of the channels preserves this support inclusion. Equation (C20.28) follows by `log(beta1 tensor beta2)=log beta1 tensor I+I tensor log beta2` and adding/subtracting the marginal entropies.

Define the signed centered functional
\[
F_\beta(\tau)=D_A+2D_E-2D_B.
\]
Then (C20.28) gives
\[
\boxed{F_{\beta_1\otimes\beta_2}(\tau)
=F_{\beta_1}(\tau_1)+F_{\beta_2}(\tau_2)+\Xi_n(\tau),}
\tag{C20.29}
\]
where
\[
\Xi_n(\tau)=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
\]
Thus logarithmic marginal center-change costs do not remove the potentially extensive conditional-correlation combination. This exact residual is consistent with A's first-variation identity; a nearoptimal buffered center cannot be treated as an exact stationary optimizer.

## C20.6. What is actually new and what remains open

1. Proven actual parameter-transport inequalities (C20.6)–(C20.8) and the stronger positive-noise conditional modular bound (C20.6a)–(C20.6f) close the finite-reference/noise-change technical cost, without canonical-complement support assumptions. The generic estimate uses established continuity tools; the sharpened proof explicitly uses actual depolarizing output domination. Neither is a physical gain converse.
2. The noise-buffered-tail interfaces (C20.14) and (C20.14a) give all constants once the actual physical premise (C20.13) is proved. On a compact positive-noise interval the buffer cost is `O(1/n)`, rather than `O(log n/n)`. The premise is OPEN; no capacity or gain-tail result is claimed from the conditional theorem alone.
3. The actual whole-singlet bath theorem (C20.20)–(C20.22) proves zero single-site bath information can coexist with extensive accumulated conditional bath information, at every declared noise parameter. It pinpoints a concrete limit of unrestricted entropy-accumulation imports. The pair credit itself was already derived in Round19; its independent-block synergy and the EAT-scope consequence are the use made here.
4. Soft external support repair leaves the exact conditional residual (C20.29). Paying or controlling that residual through actual noise and local reoptimization remains the central missing mechanism.

The script `verify_scale_interfaces.py` uses only Python's standard library and exact Fraction arithmetic. Its 27 checks verify the actual A4 states, all-parameter probability coefficients, and dyadic constants. It does not substitute for any full-block analytic proof. Effective actual G tail, a new numerical capacity interval, and analytic tight capacity are all OPEN.
