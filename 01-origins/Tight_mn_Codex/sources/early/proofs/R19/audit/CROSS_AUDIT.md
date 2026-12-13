# Round19 independent cross-audit

Audit owner: D. Date: 2026-10-21. The checked statements below are not justified by agent agreement: each item records the mathematical check and the scope that survives it.

## A. `renewal/PROOFS.md`, A19.1–A19.13

**Verdict: PASS.** Read the complete proof, including the later occupation budget.

The pair effect normalization and full-reference signed score identity were independently derived in audit D19.1–D19.3 and checked on physical singlet bases in the exact certificate. The record entropy and whole-complement leakage formulas preserve the original full purifier and the actual environments of the respective legal inputs. The finite cutoff diamond estimate is valid: the omitted and abort CP maps each have scalar effect `q^k I`, hence each has diamond norm `q^k`, and the triangle inequality gives `2q^k` on the enlarged common output space.

The extra fixed-pair nearoptimality condition is valid. If `v_n-t=epsilon`, the legal child-score upper bounds give

\[
t\le p_0v_{n-2}+p_1v_n+\Lambda_C
=v_n-p_0\Delta v+\Lambda_C,
\]

so `Lambda_C>=p_0 Delta v-epsilon`. It applies to that state, with its full objective, and does not assert nearoptimality of all descendants or local marginals.

For A19.9 define `D=log_2 dim(A_n tensor Z)`, and retain its notation `d_r=E[1_{T>r}delta_r]`. At one live history,

\[
E\delta_{\rm child}=\delta_r+\overline\Lambda-\pi\Delta v
\le\delta_r+2-\pi\Delta v.
\]

Discarding only the nonnegative success deficit yields

\[
d_{r+1}\le d_r+(2-\pi\Delta v)q^r,
\quad
d_r\le\min\{\epsilon+2/\pi-\Delta v,4Dq^r\}.
\]

This proves the stated logarithmic occupation budget and its Cauchy–Schwarz and Markov consequences. An immediately effective coarse envelope, requiring no computation of an optimum increment, is

\[
\sum_{r\ge0}d_r
\le\sum_{r\ge0}\min\{\epsilon+2/\pi,4Dq^r\}.
\]

If `epsilon=O(1)` and `D=O(n)`, the sum is `O(log n)`. This is a useful weighted global-nearmax statement, not a physical joint/local contraction theorem.

The later conditional acceptance theorem A19.12 also passes. Summing its inhomogeneous recurrence gives precisely

\[
\sum_{j\ge0}\frac{G_{2^jn}}{2^{j+1}n}
\le\frac{G_n}{(2-\theta)n}
+\frac{Cn^{\beta-1}}{(2-\theta)(2-2^\beta)}.
\]

I checked the resonance `theta=2^beta`, the `theta=0` convention, the dyadic-to-all-even argument, and the explicit fusion sum. The Gaussian error sums to `(4Z_n+36)/n`, matching the displayed expression. The recurrence premise is clearly unproved, so none of these conditional consequences is promoted to an unconditional tail.

The scalar obstruction A19.13 passes as a statement about the limited scalar axioms. Its nondecreasing increment construction is superadditive, has even smaller deletion constants, exact zero fusion, valid complete-singlet dimension envelopes, and the stated arbitrarily slow Cesaro deficit. Its exact telescoping identifies that deficit with the scalar gain tail. The construction is **not** an actual quantum channel and does not show that the actual rate lacks an effective modulus.

## Root. `root/RESTART_RESOLVENT_AND_SLOW_MODE.md`

**Verdict: PASS.** Read the complete current proof.

The local row identity follows from total spin zero:

\[
\sum_{j\ne i}P_{ij}=\frac{n+2}{4}I.
\]

Consequently the average conjugation of `P_12` equals

\[
\frac{\binom{n-2}{2}+1}{M}P_{12}
+\frac1M\sum_{j=3}^n(P_{1j}+P_{2j})
=\left(1-\frac4n\right)P_{12}+\frac{4\pi_n}{n}I.
\]

This independently proves `T_n X_n=(1-4/n)X_n`, `X_n=P_12-pi_nI`. Expansion of `(I-U)X(I-U)/4` and `(I+U)X(I+U)/4` proves exactly

\[
S_n^0=\frac3{4(n-1)}\mathrm{id}+\frac14T_n,
\quad
F_n^0=\frac{2n-5}{4(n-1)}\mathrm{id}+\frac14T_n.
\]

Both CP maps have scalar effects, so `||F_n^0||_diamond=q_n<1`. The Neumann resolvent is lawful, with CP remainder diamond norm exactly `q_n^L`, and its eigenvalue on `X_n` is

\[
r_n=\frac{n^2-2n+4}{n^2+6n-4}\to1.
\]

For `lambda_p=1-4p/3`, the dual actual channel sends the pair-singlet observable to `lambda_p^2P_12+(1-lambda_p^2)I/4`. Since

\[
\operatorname{Tr}(X_nP_{12})=d_n\pi_n(1-\pi_n)>0,
\]

the mode is visible after true physical noise. Faithful normalized states `(I plus/minus epsilon X_n)/d_n`, `0<epsilon<1`, realize the exact trace-distance ratio `r_n`, including after `K_{n,p}`. This is a valid actual-domain obstruction to a uniform contraction assertion for this erased-record retained-`n` channel.

The scope statements in root are necessary and correct: the map retains the successful pair at its original physical positions and erases the record; it is not the shortened recorded instrument. The states have not been certified nearmaximal at fixed positive noise. Thus this result neither refutes a nearmax-specific physical theorem nor a joint-gain recurrence or tight rate. The exact script in this directory independently checks the slow-mode relations at `n=4,6,8` in a nonorthogonal physical singlet basis.

The later finite-visibility strengthening R19.11 passes too. For trace-zero Hermitian `Y`, `||Y||_1>=2|Tr Pi Y|` for every projection. Thus the actual output separation is at least `4epsilon lambda_p^2 pi_n(1-pi_n)>epsilon/3`, uniformly over `n>=4` and `0<p<1/4`. The slow ratio does not hide an exponentially disappearing signal.

## B. `physical/PROOFS.md`, B19.1–B19.11

**Verdict: PASS.** Read the full current proof. The double-replacement estimate and the stronger coherent-bath theorem were independently checked, and the entire actual pair-bath block structure was symbolically certified in this directory.

Let `d_p=4p/3`, so `N_p=(1-d_p)id+d_p R`, with `R(X)=Tr(X)I/2`. On the chosen pair,

\[
\mathcal N_p\otimes\mathcal N_p
=d_p^2(\mathcal R\otimes\mathcal R)+(1-d_p^2)\mathcal H
\]

for a CPTP `H`. Choose an independent mixture flag `S`, and let `W` be the fair physical swap bit, initially independent of an arbitrary extension `ZRA`. The `S=0` branch traces and replaces the pair. Tracing a swapped pair leaves `RZA_-` unchanged, so its entire `RZB` output is independent of `W`. The flag is independent of `WZ`. Hence, with `Z` untouched,

\[
\begin{aligned}
I(W:RB\mid Z)
&\le I(W:RBS\mid Z)\\
&=(1-d_p^2)I(W:RB\mid Z,S=1)\\
&\le(1-d_p^2)I(W:RA\mid Z).
\end{aligned}
\]

The last inequality is data processing on the `RA` side, adjoining untouched `Z`; `A` includes all joint input blocks. Subtract the exact term `I(W:B|Z)` to obtain

\[
I(R:W\mid BZ)
\le(1-d_p^2)I(W:RA\mid Z)-I(W:B\mid Z).
\]

For a **full pure `RA`** input and no additional quantum `Z`, the two conditional states are pure and their overlap is `Tr(U_C tau)=1-2p_C`. Thus `I(W:RA)=h_2(p_C)`. This evaluation must not be asserted for a general mixed extension with an extra quantum conditioning system. It is valid separately at each fully conditioned classical history, taking `R` to purify the whole joint input.

Combining with the independently proved ledger yields

\[
\Lambda_C\le
2(1-d_p^2)h_2(p_C)-2I(W:B)
-I(R:J)-2I(R:J\mid B).
\]

Average over the fresh uniform pair and use `E p_C=pi_n` and concavity. This gives a valid constant-cost improvement, retaining every negative credit. It is not a joint/local compensation inequality. No assumption that final Bob is untouched has been used.

For the stronger coherent-flag theorem, purity gives

\[
D(\Omega_{FRB}\Vert\Delta_Z\Omega_{FRB})
=h_2(s)-I(J:E)_{\rm project}.
\]

Measuring `F` in `X` sends the pinched second argument to `I_W/2 tensor Omega_RB`, so relative-entropy data processing proves `I(W:RB)<=h_2(s)-I(J:E)`. Complete singlet invariance gives exactly the Werner pair marginal `sP+(1-s)Q/3`. The whole-bath chain rule and the nonnegative DPI slack then give the exact, signed identity

\[
\Lambda_C=2e_p(s)-\mathcal Q_C,\quad \mathcal Q_C\ge0.
\]

All terms of `Q_C`, including `2I(J:E_outside|E_pair)` and the uncertainty slack, are retained; this is stronger than a pair-marginal analogy. `e_p(s)=H(J|E_pair)` is concave in the prior, so the stopped normalization yields exactly `C=kappa-F`, with `F>=0`. The same background `kappa` cancels between the two actual local reductions and the joint two-block reduction. The remaining optimizer-dependent signed credits and reoptimization deficits are not ordered by nonnegativity alone.

The bath-spectrum formulas match a separate symbolic calculation from the full physical Pauli Gram output. My certificate verifies the two scalar-block eigenvalues, the two eigenvalues of each of the three odd spin-1 blocks, the even spin-1 multiplicity 3 and spin-2 multiplicity 5. It also checks actual bath swap parity and the stronger one-error-sector measurement. In particular the latter has no information in its count flag alone; its spin information is in coherent `|aI>`/`|Ia>` exchange parity. The exact bath envelope can therefore improve the local cost by an actual order-`p` physical credit without implying a gain-tail theorem.

**Later B19.10–11: PASS.** Subtracting the joint and first-marginal entropy/Holevo ledgers gives exactly the stated transverse CMI identity. Its input term `-I(J:A_2|A_1)` vanishes only because the retained-`n` projective input sectors on `A_1` are orthogonal and hence determine `J`. The lawful unconditioned `A_2` ensemble credit has the displayed local-deficit bound; it does not control the separate conditionings by `B_1,E_1` or the fair-coin input CMI.

The actual `A_4` erasure comparison is valid. A physical erasure with probability `d=4p/3`, followed by replacing its erased flag by `I/2`, gives the actual depolarizing channel. Receiver postprocessing decreases coherent information. Each one-spin marginal is `I/2`; complementary one-site partial-bra Kraus operators satisfy `K_j^dagger K_k=delta_jk I/2`, giving `S_3=1+S(tau)`. In the flagged four-erasure pattern sum, paired size-2/complement terms cancel, while size-0/4 and size-1/3 terms give

\[
I_c\le(1-6d^2+4d^3)S(\tau),\quad
t\le(1-12d^2+8d^3)S(\tau).
\]

The second coefficient is decreasing on `(0,1)` and equals `-307/32768` at `d=21/64`, so `a_4=0` on the entire interval `[63/256,1/4)`. For the pure entangled `A_4 tensor A_4` input the joint reward is zero, whereas its flat local marginal reward is at most `-307/32768`. This is an actual-domain counterexample to **raw** marginal-reward domination; it is not certified joint-nearmaximal and its lawful local reoptimization deficit pays the gap. It determines no `b_4` or capacity interval.

## C. `bridge/PROOFS.md`, C19.1–C19.11

**Verdict: PASS.** Read the full current proof.

For every efficient terminal Kraus operator `F_h`, `X_h=F_h sqrt(tau)` has `X_h X_h^dagger` equal to the physical posterior and `X_h^dagger X_h` equal to its original-domain Bayesian partner, up to their common probability. This proves the equal nonzero spectra and the support polar formula, including singular inputs. Completeness gives the exact input-preserving ensemble. Its input Holevo information is the efficient-instrument reference information `c<=g_n`.

Applying the original physical channel and its whole complement to that legal Bayesian ensemble gives

\[
\mathcal B=\chi_A+2\chi_E-2\chi_B\in[-c,3c],\quad
\mathcal P=\mathcal C+\mathcal B
=2E[\ell_{\rm shortened}(\sigma_h)-\ell_{\rm original}(\eta_h)].
\]

This is a valid **signed average** comparison, with no free covariance of the state-dependent polar map and no branchwise absolute-error claim. At exact global maxima `B<=0`; for an epsilon-nearmax input `B<=epsilon`. The partnered original-domain and shortened ensembles therefore have exactly the stated mean deficits and shared spectra.

The signed interaction terms satisfy

\[
\Omega_X=\chi_{X_1}+\chi_{X_2}-\chi_{X_1X_2}
=I(X_1:X_2)-I(X_1:X_2|H),
\]

so all three signs in `B_J=B_1+B_2-Omega_A-2Omega_E+2Omega_B` and the final deficit comparison are correct. Their boundedness refers to the Bayesian cq ensemble and does not transfer to physical `I(R:H|terminal B)`. The exact-maximizer intervals indeed give `|B_J-2B_L|<=2g_n`.

The input-correlation difference between the Bayesian and physical ensembles is in `[-g_n,3g_n]` because the physical loss is in `[0,2g_n]` and the Bayesian signed loss is in `[-g_n,g_n]`. The physical-history correlation bound uses the **fixed product local instruments**, whose Kraus families are independent of the other history; an arbitrary history-adapted policy could encode the first record into the second and would require a different statement.

The exact polar obstruction was independently checked by a different route from C's full Pauli expansion. For a pure four-spin singlet, all one-body and three-body reduced purities are fixed. In the output purity only the two-body reduced purities can change, with coefficient `lambda^4(1-lambda^2)^2/4`. C's physical branch has pair singlet weights `{1,1,1/4,1/4,1/4,1/4}`, whose reduced-purity sum is 3; its Bayesian partner has `{4/5,4/5,7/20,7/20,7/20,7/20}`, with sum `59/25`. This gives exactly `-(4/25)lambda^4(1-lambda^2)^2`. The symbolic certificate here verifies these coefficients as well.

The exact-optimizer noncommutation obstruction on the declared high-noise interval is correctly scoped. The flat-input bound can also be checked directly: data processing from `omega_n` versus `I/2^n` gives `S(E_omega)>=nh_4(p)-(n-log d_n)`, because its bath diagonal is the input-independent Pauli law. Hence `t(omega_n)<=n(1-2h_4(p))+3(n-log d_n)`, yielding its displayed `6log(n+1)` envelope. The dimension and monotonicity estimates used for `n>=256,p>=1/8` suffice. This is an exact state-identification obstruction at actual optimizers, not a quantitative approximate-transport counterexample.

Finally the skew-information continuity estimates and the marginal-coherence Holevo bound have the stated scope. The overlap for the **actual full-reference** random swap is `Tr tau U`; it cannot be replaced by the marginal conjugation overlap `Tr sqrt(tau) U sqrt(tau) U`. Their distinction is necessary and preserved.

The later finite small-noise zero-skew witness is valid: at `n=4,tau=I/2`, entropy concavity under the actual random-unitary channel gives `S(B)>=1`, and pinching the true environment gives `S(E)<=4h_4(p)`. Hence `t>=1-8h_4(p)>57/64` for `0<p<=1/1024`, while its global score deficit is at most `8h_4(p)` because `a_4<=1`. Every terminal physical and Bayesian branch is pure, so its polar score transport is exactly zero and its cost is paid by the Bayesian credit `B=-C`. The witness is finite-length and parameter-dependent, not a fixed-positive-noise asymptotic counterexample.

The communicated stronger exact-optimal-support condition passes independently; its full proof is also in audit D19.12. On `C=supp tau_*`, positivity makes every relative entropy finite and permits two-sided traceless tangent directions. The score gradient is scalar on `C`. Exact entropy expansion therefore gives

\[
a(N)-t_N(\sigma)=2D(N\sigma\Vert N\tau_*)
-2D(N^c\sigma\Vert N^c\tau_*)-D(\sigma\Vert\tau_*)\ge0
\]

for every density supported on `C`. For a legal input-preserving Bayesian ensemble at an epsilon-nearmax input, the finite counterpart is `chi_B-chi_E>=(chi_A-epsilon)/2`. This does not give an ambient or arbitrary-memory relative-entropy order, does not tensorize itself, and has no uniform derivative extension to nearmax inputs without support/spectral control.

**Later C19.10 finite error: PASS.** The oriented functional is `F=D_A+2D_E-2D_B`, so data processing gives the required **lower** bound `F>=-D_A`. If `rho_q=(tau-q sigma)/(1-q)`, the binary-ensemble inequality and the actual quantum chi-square bound imply exactly

\[
2(D_B-D_E)\ge D_A-\epsilon/q
-\frac{q\,\operatorname{Tr}[(\sigma-\tau)\tau^{-1}(\sigma-\tau)]}{(1-q)\ln2}.
\]

I checked the modular-operator proof of the chi-square bound: the positive operator `L_rho R_tau^{-1}` on vector `sqrt(rho)` has logarithm expectation `D(rho||tau)` and first moment `Tr rho^2 tau^{-1}`. The condition `q<1/L_tau(sigma)` guarantees a positive residual. The rare-probability and small-spectrum costs are retained and cannot be declared uniform.

**Later C19.11 primary-source scope: PASS.** Independently opened Buscemi arXiv:1511.08893v2, read Corollary 4 and the invertible-CPTP-ancilla remark after Lemma 2; independently opened Shmaya quant-ph/0410233v2, read Theorem 2 and Section 6's transpose obstruction. They do require the specified complete guessing/min-entropy or decision-game comparisons. Our support-centered Umegaki inequalities do not furnish those hypotheses. Donald's identity gives the displayed center-change formula with the unremoved `F_alpha(tau)` term; without support containment it can be infinite. No degradability conclusion is silently drawn.

**Root's final actual-ensemble common-center extension: PASS.** For a globally epsilon-nearmax input `tau`, both the actual fair-`W` ensemble and the retained-`n` physical-projector `J` ensemble preserve `mu=(tau+U tau U)/2`. With actual original deficit `epsilon_tau`, entropy expansion gives `delta(mu)=epsilon_tau+chi_A^W+2chi_E^W-2chi_B^W<=epsilon+3`. Thus the general conditional order applies separately to these actual families at the legal `mu` center, with that explicit deficit. `W` branch deficits equal `epsilon_tau`; `J` mean original-domain deficit is `epsilon_tau+Lambda<=epsilon+2`. This qualifies the earlier original-center family restriction without invoking a simultaneous `WJ` state. The `W` block-2 marginal is unchanged, so its conditional expression is exactly `epsilon_tau-delta(mu)`. Two lower bounds cannot be subtracted; relative/cumulative credit control and external local center transport remain unproved. Full derivation: audit D19.13.

## D. New nearmax padding construction and final scope

Root independently checked D19.9. It certifies nearmaximality by the proved upper bound `b_n-b_{n-k}<=8k`, then pays the faithful-mixture errors explicitly. It shows that a universal unscaled `O(log n)` internal-memory condition is incompatible with every `o(n)`-nearmax family. It does **not** concern exact maximizers or uniformly bounded-deficit families and does not contradict a normalized sublinear-memory condition. The actual slow-mode probe and four-spin cipher examples have **not** been certified nearmaximal and are not used as such.

All reviewed positive statements and all counterexample scopes are consistent. No effective physical gain/noise-buffer tail, new numerical capacity interval, analytic tight rate, or matching saturation construction has been proved by this round.
