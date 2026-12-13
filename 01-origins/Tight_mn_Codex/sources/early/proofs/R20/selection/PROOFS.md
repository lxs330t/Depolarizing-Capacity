# A20: external local centers with summable score cost

All logarithms and entropies are base 2. The results below hold for every finite-dimensional channel, hence in particular for the actual complete-singlet channels at every `0<p<1/4`. They repair support and averaged center change. They do **not** prove quantum-memory amplification, an effective gain tail, or an analytic capacity formula.

## A20.1. Score and mixing identities

Let `N:A->B` be a channel, let `N^c:A->E` be its entire complement, and put

\[
t_N(\rho)=2S(N\rho)-2S(N^c\rho)-S(\rho),\qquad
a(N)=\max_{\rho\in\mathcal S(A)}t_N(\rho),\qquad
\delta_N(\rho)=a(N)-t_N(\rho).
\tag{A20.1}
\]

The legal density-operator domain is the full state space of the declared input subspace. Let `alpha` be an exact maximizer (existence follows from finite-dimensional compactness and entropy continuity). For arbitrary legal `rho` and `0<q<1`, define a different lawful local comparison state

\[
\beta_q=(1-q)\alpha+q\rho.
\tag{A20.2}
\]

It is allowed to depend on `rho`: it is still one state on the same local input space, not a correlated two-block comparator or an operation on an inaccessible purifier.

For `X=A,B,E`, let `chi_X` denote the Holevo information of the binary ensemble `{1-q,alpha;q,rho}` after the identity, `N`, or `N^c`. Expanding each entropy gives the exact equality

\[
t_N(\beta_q)
=(1-q)t_N(\alpha)+qt_N(\rho)
+2\chi_B-2\chi_E-\chi_A.
\tag{A20.3}
\]

Data processing gives `0<=chi_B,chi_E<=chi_A<=h_2(q)`. Consequently

\[
\boxed{0\le\delta_N(\beta_q)
\le q\delta_N(\rho)+3h_2(q).}
\tag{A20.4}
\]

The lower bound uses optimizing alpha, not concavity of `t`. In fact `t` need not be concave.

For any input state, `-S(rho)<=I_c(rho,N)<=S(rho)`. The upper inequality follows from `I(R:B)<=2S(R)` on a purification, and the lower from `I(R:B)>=0`. Hence

\[
-3S(\rho)\le t_N(\rho)\le S(\rho),\quad
0\le a(N)\le\log\dim A,\quad
0\le\delta_N(\rho)\le4\log\dim A.
\tag{A20.5}
\]

The lower bound on `a` uses any pure input, whose Bob and entire-environment entropies agree and whose score is zero.

## A20.2. Support repair and aggregate branch comparison

**Theorem A20.1.** For the center (A20.2),

\[
\rho\preceq q^{-1}\beta_q,\qquad
D_{\max}(\rho\Vert\beta_q)\le\log(1/q),\qquad
D(\rho\Vert\beta_q)\le\log(1/q).
\tag{A20.6}
\]

Let `rho=sum_h p_h eta_h` be any finite or countable preserving ensemble of legal input states. Then all displayed relative entropies below are finite and

\[
\boxed{\sum_hp_hD(\eta_h\Vert\beta_q)
=\chi_A+D(\rho\Vert\beta_q)
\le\chi_A+\log(1/q),}
\tag{A20.7}
\]

where `chi_A=S(rho)-sum_h p_h S(eta_h)`. For each channel `M` (in particular `N` and the true `N^c`),

\[
\sum_hp_hD(M\eta_h\Vert M\beta_q)
=\chi_M+D(M\rho\Vert M\beta_q)
\le\chi_A+\log(1/q).
\tag{A20.8}
\]

**Proof.** Positivity of `(1-q)alpha` proves the operator inequality in (A20.6), so support(rho) is contained in support(beta_q). Every positive-probability branch obeys `p_h eta_h<=rho<=beta_q/q`; thus its support is contained too. Operator monotonicity of logarithm on the common containing support gives `D(rho||beta_q)<=log(1/q)`; alternatively use `D<=Dmax`. Expanding all finite-dimensional logarithms proves

\[
\begin{aligned}
\sum_hp_hD(\eta_h\Vert\beta_q)
&=-\sum_hp_hS(\eta_h)-\operatorname{Tr}\rho\log\beta_q\\
&=S(\rho)-\sum_hp_hS(\eta_h)+D(\rho\Vert\beta_q).
\end{aligned}
\]

For countable ensembles, entropy is bounded by `log dim A`, and `log beta_q` is bounded on its finite-dimensional positive support. The series therefore converge without assuming finite `H(H)`. The same expansion after `M` proves the output equality, and relative-entropy/Holevo data processing proves its final bound. No factor `1/p_h` enters the averaged result. The per-branch domination bound `Dmax(eta_h||beta_q)<=log(1/(q p_h))` remains true but is not used to sum errors. QED.

This is the familiar skew/telescopic relative-entropy support regularization, combined here with the tilted-score optimum and actual branch ensembles. No priority claim is made for the divergence bound itself; see LITERATURE.md.

Define the signed centered functional

\[
F_\beta(\omega)=D(\omega\Vert\beta)
+2D(N^c\omega\Vert N^c\beta)-2D(N\omega\Vert N\beta).
\tag{A20.9}
\]

Writing `D_A,D_B,D_E` for the three divergences, DPI gives `0<=D_B,D_E<=D_A`, and hence

\[
-D_A\le F_\beta(\omega)\le3D_A.
\tag{A20.10}
\]

The external mean-center term that could be infinite at alpha is now explicitly bounded:

\[
-\log(1/q)\le F_{\beta_q}(\rho)\le3\log(1/q).
\tag{A20.11}
\]

For the preserving ensemble,

\[
\boxed{\sum_hp_hF_{\beta_q}(\eta_h)
=F_{\beta_q}(\rho)+\mathcal B,\qquad
\mathcal B=\chi_A+2\chi_E-2\chi_B.}
\tag{A20.12}
\]

Thus `-chi_A<=B<=3chi_A`, and independently

\[
-(\chi_A+\log(1/q))
\le\sum_hp_hF_{\beta_q}(\eta_h)
\le3(\chi_A+\log(1/q)).
\tag{A20.13}
\]

All occurrences of `E` in this proof are the entire actual complement. No error-count measurement or environment pinching is inserted.

## A20.3. A score-accurate center schedule with a summable total cost

Apply the theorem to `N=K_(k,p)` on the complete physical singlet `A_k`, where `log dim A_k<=k`. This elementary dimension bound is sufficient; no Catalan asymptotics are needed. Choose

\[
q_k=(k+1)^{-3},\qquad k\ge2.
\tag{A20.14}
\]

For arbitrary local mean `rho_k` and any exact external local optimizer `alpha_k`, the corresponding beta has

\[
\boxed{\begin{aligned}
\delta_k(\beta_k)&\le e_k,\\
D_{\max}(\rho_k\Vert\beta_k)&\le3\log(k+1),\\
\sum_hp_hD(\eta_{k,h}\Vert\beta_k)
&\le\chi_{A,k}+3\log(k+1),
\end{aligned}}
\tag{A20.15}
\]

where the explicit uniform bound is

\[
e_k=\frac4{(k+1)^2}
+\frac{9\log(k+1)+3\log e}{(k+1)^3}.
\tag{A20.16}
\]

Indeed, `q_k delta(rho_k)<=4k/(k+1)^3<=4/(k+1)^2`, and

\[
h_2(q)\le q\log(1/q)+q\log e
\tag{A20.17}
\]

follows from `-(1-q)ln(1-q)<=q`. Combining (A20.4) with (A20.17) gives (A20.16).

For every integer `n>=2`,

\[
\boxed{\sum_{k=n}^{\infty}e_k
\le\frac4n+
\frac{\frac92\log n+\frac{15}4\log e}{n^2}.}
\tag{A20.18}
\]

The same bound certainly controls the smaller sum over even pair-deletion lengths. To verify it, the two summands of (A20.16), as functions of `k+1>=3`, are decreasing. Bound each series by an integral from `n` to infinity and use

\[
\int_n^\infty\frac{dx}{x^2}=\frac1n,\qquad
\int_n^\infty\frac{\log_2x}{x^3}\,dx
=\frac{\log_2n}{2n^2}+\frac1{4n^2\ln2},\qquad
\int_n^\infty\frac{dx}{x^3}=\frac1{2n^2}.
\]

The logarithmic constant is `9/(4ln2)+3/(2ln2)=15/(4ln2)`, as stated.

If one needs a prescribed pointwise score deficit `epsilon in(0,1]`, a simpler explicit alternative is available. Put `M=4log dim A` and choose

\[
q=\left(\frac{\epsilon}{M+6}\right)^2.
\tag{A20.19}
\]

Using `h_2(q)<=2sqrt(q(1-q))<=2sqrt q`,

\[
qM+3h_2(q)
\le\frac{M\epsilon^2}{(M+6)^2}
+\frac{6\epsilon}{M+6}\le\epsilon,
\]

because `M+6(M+6)<= (M+6)^2`. The corresponding domination constant is

\[
D_{\max}(\rho\Vert\beta_q)
\le2\log\frac{M+6}{\epsilon}.
\tag{A20.20}
\]

Formula (A20.14) is preferable when all length reductions are concatenated: its scalar score cost is already summable. Formula (A20.19) states the pointwise tradeoff directly.

For actual stopped Bayesian ensembles, the previously proved `chi_A<=g_k` (one block) or `<=2g_k` (two blocks) can now be inserted into (A20.15). For a physical shortened ensemble, apply the theorem to its legitimate average on `A_(k-2)`; no Bayes averaging identity on the old input is then assumed.

## A20.4. What this does not permit

1. The logarithmic divergence costs (A20.11), (A20.15) are not summable if one charges them independently at every physical deletion. Only the *nearoptimal-center approximation cost* (A20.16) has been made summable. The actual center-change credit must still cancel, telescope, or be coupled to local deficits.

2. A nearoptimal beta need not satisfy the exact optimizer-support stationarity identity. For any positive-on-its-support beta and supported rho, exact entropy expansion gives

\[
\delta_N(\rho)=\delta_N(\beta)-F_\beta(\rho)
-\operatorname{Tr}[(\rho-\beta)H_\beta],
\tag{A20.21}
\]

where

\[
H_\beta=\log\beta+2(N^c)^\dagger\log N^c\beta
-2N^\dagger\log N\beta
\tag{A20.22}
\]

is restricted to the declared positive input and output supports. The final first-variation term vanishes at an exact optimizer only on its optimizing support. Small `delta(beta)` and finite `Dmax(rho||beta)` do not justify deleting it. Audit branch D supplies an actual fixed-noise family where it is extensive despite the summable beta deficit.

3. BKM order is one-sided. Since `rho<=beta/q`, monotonicity of inverse BKM weights gives `g_beta(X)<=q^{-1}g_rho(X)` for supported X. This polynomial comparison does not give the reverse bound needed to transplant an exact alpha-centered Hessian inequality. Complete positivity of maps is not the same as positive semidefinite order of their Hilbert-Schmidt quadratic forms; see Belzig et al., Section4.2.

4. Adding quantum memory preserves support but not a small information budget. For arbitrary joint `rho_QA`,

\[
D(\rho_{QA}\Vert\rho_Q\otimes\beta)
=I(Q:A)_\rho+D(\rho_A\Vert\beta).
\tag{A20.23}
\]

The second term is logarithmic after buffering; the first can remain extensive. Its receiver/bath analogue is exactly the missing quantum conditional comparison, not eliminated by the center choice.

## A20.5. Exact scope of progress

The external local comparator can be made simultaneously (i) legal, (ii) arbitrarily score-accurate with a summable per-length schedule, and (iii) large enough to contain the full actual marginal and every preserving branch, at logarithmic averaged divergence cost. This removes support infinities as an independent obstruction and avoids rare-probability division in the averaged center bookkeeping.

The remaining burden is quantitative first variation / conditional quantum-memory transport and its signed cumulative compensation. The theorem does not prove `G_n<=o(n)` with an effective modulus, the recurrence in TARGET.md, or any new numerical capacity interval.

## A20.6. Two common-mean ensembles: the drift cancels exactly

The single-test warning in A20.4 has a precise boundary. It must not be used to dismiss comparisons of two ensembles with the *same actual mean*.

**Theorem A20.2.** Let `N_i:A_i->B_i` have entire complements `E_i`. Let `E^W={p_w,rho_w}` and `E^J={q_j,sigma_j}` be two finite or countable ensembles on `A_1 tensor A_2`, both with average `mu`. Choose exact lawful local optimizers `alpha_i`, set

\[
\beta_i=(1-r_i)\alpha_i+r_i\mu_i,\quad 0<r_i<1,\qquad
\beta_{12}=\beta_1\otimes\beta_2.
\tag{A20.24}
\]

The means and every branch are supported on `supp beta_12`; all corresponding full-input, full-Bob and full-environment relative entropies are finite. With `F` as in A20.9 for the relevant product or local channel,

\[
\boxed{\mathbb E_Wt_{12}-\mathbb E_Jt_{12}
=\mathbb E_WF_{\beta_{12}}-\mathbb E_JF_{\beta_{12}}.}
\tag{A20.25}
\]

There is no optimizing-center gradient term in (A20.25), and no requirement that beta_12 be a joint optimizer. The same equality holds separately on each local marginal, with center beta_i. Each beta_i has the score accuracy from A20.4, or the summable accuracy A20.16 when the schedule is used.

**Proof.** A positive bipartite state is supported on the tensor product of its marginal supports; this follows by testing its nonnegative diagonal quadratic form on a marginal kernel and using positivity to eliminate the off-diagonal blocks. Thus `supp mu subset supp mu_1 tensor supp mu_2 subset supp beta_12`. Every positive-weight branch is dominated by its mean divided by its branch probability. Applying channels preserves the required support containments. Expanding relative entropy gives for either `H=W,J`

\[
\mathbb E_HF_{\beta_{12}}=F_{\beta_{12}}(\mu)
+\chi_A^H+2\chi_E^H-2\chi_B^H
=F_{\beta_{12}}(\mu)+\mathbb E_Ht_{12}-t_{12}(\mu).
\]

Subtract W and J. This proves the equality directly; equivalently the first-variation terms in A20.21 cancel because both ensembles have average mu. QED.

The explicit residual is best retained rather than absorbed into a center-change error. Define

\[
\Xi(\omega)=I(A_1:A_2)_\omega
+2I(E_1:E_2)_{(N_1^c\otimes N_2^c)\omega}
-2I(B_1:B_2)_{(N_1\otimes N_2)\omega}.
\tag{A20.26}
\]

The product-reference relative-entropy chain identities give for every supported branch

\[
F_{\beta_{12}}(\omega)
=F_{\beta_1}(\omega_1)+F_{\beta_2}(\omega_2)+\Xi(\omega).
\tag{A20.27}
\]

Consequently

\[
\boxed{\begin{aligned}
\mathbb E_Wt_{12}-\mathbb E_Jt_{12}
&=\sum_{i=1}^2(\mathbb E_Wt_i-\mathbb E_Jt_i)\\
&\quad+\mathbb E_W\Xi-\mathbb E_J\Xi.
\end{aligned}}
\tag{A20.28}
\]

For `X=A,B,E`, put

\[
\Omega_X^H=I(X_1:X_2)_{\mu_X}
-\mathbb E_HI(X_1:X_2)
=\chi_{X_1}^H+\chi_{X_2}^H-\chi_{X_1X_2}^H.
\]

Then the last line of A20.28 is exactly

\[
\boxed{\mathbb E_W\Xi-\mathbb E_J\Xi
=(\Omega_A^J-\Omega_A^W)
+2(\Omega_E^J-\Omega_E^W)
-2(\Omega_B^J-\Omega_B^W).}
\tag{A20.29}
\]

Each `Omega` is signed. This is the same quantum correlation balance isolated in R19; buffering removes support infinities and does not prove an ordering of this signed expression.

For the actual physical pair SWAP on block1, the W ensemble `{tau,U tau U}` and projector J ensemble have the common mean `mu=(tau+U tau U)/2`. Actual IID-noise permutation covariance makes each W branch score equal to the original one, both globally and locally. Writing `Lambda_i=t_i(tau_i)-E_Jt_i` and `Lambda_12=t_12(tau)-E_Jt_12`, equation A20.28 becomes

\[
\Lambda_{12}-\Lambda_1-\Lambda_2
=\mathbb E_W\Xi-\mathbb E_J\Xi.
\tag{A20.30}
\]

The untouched block2 has constant W marginal but not generally constant J marginal; its `Lambda_2` must not be dropped. No simultaneous classical W,J state is asserted. Each ensemble is a separate compatible extension of mu.

Thus two distinct issues are now separated rigorously. The actual extensive-drift counterexample applies to replacing a nearoptimal center by an exact stationary center in a *single test*. For two genuine common-mean ensembles, drift cancels exactly, but the entire signed conditional quantum correlation response remains. A new physical inequality controlling A20.29, together with lawful local reoptimization, is still required for the gain tail.
