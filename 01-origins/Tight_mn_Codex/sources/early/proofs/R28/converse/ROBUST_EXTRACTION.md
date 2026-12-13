# B28.R · Robust task-specific extraction from approximate input-effect certificates

Date: 2026-10-24. Root-proposed transfer theorem, independently checked and sharpened by Agent B. Status: proved below using standard cq conditional-mutual-information continuity; **not a full `G_n` tail bound**. All entropies are in bits. No novelty claim is made for the continuity lemma.

## R1. Objects and precise approximation metric

Let `K:A_1 -> B_1` be the actual channel, with full true complement `K^c:A_1 -> E_1`. Let

\[
\mathcal M=\{M_j:A_1\to A_1'\}_{j=1}^r,
\qquad D_j=M_j^\dagger M_j,\qquad\sum_j D_j=I
\tag{B28.R1}
\]

be an efficient target input instrument. For a given `tau_A1A2`, fix its **full** purification `psi_RA1A2`. Define the target correlation destruction

\[
d_{\mathcal M}(\tau)
=I(A_1:A_2)_\tau-I(A_1'J:A_2)_{(\mathcal M\otimes\mathrm{id})(\tau)}\ge0.
\tag{B28.R2}
\]

Choose a target heralding probability `0<=s<=1`. Include a failure label `f`, and put `m=r+1`. The target heralded input effects are

\[
D_j^*=sD_j,\qquad D_f^*=(1-s)I.
\tag{B28.R3}
\]

Let `{E_h}_{h=1,...,r,f}` be any actual bath POVM with positive effects summing to `I_E`. Its efficient physical implementation can be chosen as `L_h=sqrt(E_h)`, retaining the remaining environment. Its induced input effects are

\[
\widetilde D_h=K^{c\dagger}(E_h).
\]

Assume a certified number `0<=epsilon<=1` satisfies

\[
\boxed{\frac12\sum_h\|\widetilde D_h-D_h^*\|_\infty\le\epsilon.}
\tag{B28.R4}
\]

Neither the actual success probability nor each normalized posterior is required to approximate the corresponding ideal quantity uniformly. The target `s` need not be an exact actual success probability.

Let `Omega_A2RH` and `Sigma_A2RH` be the actual and target reference–record cq states, respectively. The target instrument for the latter has Kraus operators `sqrt(s)M_j` on success and `sqrt(1-s)I` on failure.

## R2. Operator-norm effect error controls the complete reference–record state

For a purified marginal input `rho_A1`, the unnormalized reference block of a POVM effect `D` is unitarily/isometrically equivalent to

\[
(\sqrt\rho D\sqrt\rho)^T.
\tag{B28.R5}
\]

This follows by expanding the Schmidt purification; an arbitrary full purification differs by a reference isometry. For `X=X^dagger`, Holder's inequality gives

\[
\|\sqrt\rho X\sqrt\rho\|_1
\le\|\sqrt\rho\|_2\,\|X\sqrt\rho\|_2
\le\|X\|_\infty\operatorname{Tr}\rho
=\|X\|_\infty.
\tag{B28.R6}
\]

Applying (B28.R5)–(B28.R6) to the full purifier `A_2R` of `tau_1` yields

\[
\boxed{\tfrac12\|\Omega_{A_2RH}-\Sigma_{A_2RH}\|_1\le\epsilon.}
\tag{B28.R7}
\]

Both states have exactly the same `A_2R` marginal, since summing the actual or target effects gives identity. This proof works on every input support and has no minimum-eigenvalue or rare-outcome denominator.

For a **given** input `tau`, a weaker, state-adapted certificate is sufficient. In fact (B28.R5) gives the exact equality

\[
\epsilon_{\tau_1}:=\frac12\sum_h
\|\sqrt{\tau_1}(\widetilde D_h-D_h^*)\sqrt{\tau_1}\|_1
=\frac12\|\Omega_{A_2RH}-\Sigma_{A_2RH}\|_1.
\tag{B28.R7a}
\]

All the conclusions below hold with `epsilon_tau1` in place of the uniform operator-norm estimate `epsilon`. This depends on the actual marginal only, not on a particular purification or its dimension. It does not require approximating effects on unused input directions. The state-independent estimate (B28.R4) is one sufficient way to control it uniformly over all inputs; it is not a necessary condition for extracting curvature from one specified input.

## R3. Equal-average cq continuity with only the record dimension

Define

\[
g(x)=(1+x)h_2\!\left(\frac{x}{1+x}\right),\qquad
F_m(x)=x\log m+g(x),\qquad F_m(0)=0.
\tag{B28.R8}
\]

**Lemma.** Suppose `omega_XCH` and `sigma_XCH` are cq in the same `m`-valued classical register `H`, and have the same `XC` marginal. If `delta=(1/2)||omega-sigma||_1`, then

\[
\boxed{
|I(X:H\mid C)_\omega-I(X:H\mid C)_\sigma|
\le\min\{\log m,F_m(\delta)\}.
}
\tag{B28.R9}
\]

The same formula with `C` trivial gives the equal-average Holevo-continuity bound. This is a standard continuity specialization; see the source/provenance note below.

**Full proof.** The case `delta=0` is immediate. Otherwise put

\[
\Delta_\pm=\frac{(\omega-\sigma)_\pm}{\delta}.
\]

The positive and negative parts have trace `delta`, so `Delta_+` and `Delta_-` are states. They are cq in `H`, because the difference is block diagonal. The equal-`XC` hypothesis implies

\[
(\Delta_+)_{XC}=(\Delta_-)_{XC}=\zeta_{XC}.
\tag{B28.R10}
\]

Let `a=1/(1+delta)`, `b=delta/(1+delta)`, and form the common state

\[
\chi=a\omega+b\Delta_-=a\sigma+b\Delta_+.
\tag{B28.R11}
\]

For a two-state mixture `chi=a theta_0+b theta_1`, attach a classical binary mixture label `Z`. Conditional entropy obeys the exact identity

\[
S(X\mid CH)_\chi-
\bigl[aS(X\mid CH)_{\theta_0}+bS(X\mid CH)_{\theta_1}\bigr]
=I(Z:X\mid CH)\in[0,h_2(b)].
\tag{B28.R12}
\]

The upper bound uses that `Z` is classical: `I(Z:X|CH)<=S(Z|CH)<=H(Z)`.

Write the two nonnegative mixture remainders in (B28.R11) as `r_0,r_1`, each at most `h_2(b)`. Then

\[
S(X\mid CH)_\omega-S(X\mid CH)_\sigma
=\delta\bigl[S(X\mid CH)_{\Delta_+}-S(X\mid CH)_{\Delta_-}\bigr]
+(1+\delta)(r_1-r_0).
\tag{B28.R13}
\]

For a classical `H`,

\[
0\le I(X:H\mid C)\le S(H\mid C)\le\log m.
\tag{B28.R14}
\]

Since the two `Delta` states share `XC`, their conditional entropies satisfy

\[
S(X\mid CH)_{\Delta_\pm}
=S(X\mid C)_\zeta-I(X:H\mid C)_{\Delta_\pm}.
\]

Their difference therefore has absolute value at most `log m`, rather than a bound involving `dim X` or `dim C`. Equation (B28.R13) gives the claimed `delta log m+g(delta)` bound for the conditional-entropy difference. The equal `XC` marginal of `omega,sigma` turns this into the CMI difference. The separate trivial bound `log m` follows from (B28.R14). This proves (B28.R9).

The function `F_m` is increasing for `x>=0`, since `g'(x)=log(1+1/x)>0` for `x>0`. Thus the upper estimate `delta<=epsilon` can be substituted without a binary-entropy monotonicity restriction.

## R4. The extraction curvature is one CMI, so only one continuity error is needed

Apply the actual one-sided bath instrument to block 1 and the identity instrument to block 2. In the local score for `tau_1`, the full purifier is `A_2R`; in the joint score for `tau`, it is `R`. Consequently the actual record-information curvature is exactly

\[
\begin{aligned}
B_I^{\mathrm{act}}(\tau)
&=I(A_2R:H)_\Omega-I(R:H)_\Omega\\
&=I(A_2:H\mid R)_\Omega.
\end{aligned}
\tag{B28.R15}
\]

It should not be bounded as two unrelated mutual-information differences.

For an arbitrary efficient input instrument, pure conditional states give

\[
\begin{aligned}
d_{\mathcal M}(\tau)
&=[S(\tau_1)-\sum_j p_jS(\tau_{1'|j})]
-[S(\tau)-\sum_jp_jS(\tau_{1'2|j})]\\
&=I(A_2R:J)-I(R:J)=I(A_2:J\mid R).
\end{aligned}
\tag{B28.R16}
\]

For the target heralded instrument, the success/failure flag is independent of the entire reference, and failure is the identity input operation. Hence

\[
B_I^*(\tau)=I(A_2:H\mid R)_\Sigma=s\,d_{\mathcal M}(\tau).
\tag{B28.R17}
\]

Equations (B28.R7), (B28.R9), and (B28.R15)–(B28.R17) prove

\[
\boxed{
B_I^{\mathrm{act}}(\tau)
\ge s\,d_{\mathcal M}(\tau)-F_m(\epsilon).
}
\tag{B28.R18}
\]

For the actual efficient instrument, write `P=I(R:H)+2I(R:H|B)` and `W=2I(R:H)+2I(R:H|B)`. In this one-sided setting the conditional-price curvature has a direct chain-rule proof. On the actual joint state after applying block 2's Stinespring isometry, the local full reference `A_2R` is isometric to `B_2E_2R`. Thus

\[
\begin{aligned}
B_Q&:=I(A_2R:H\mid B_1)-I(R:H\mid B_1B_2)\\
&=I(B_2E_2R:H\mid B_1)-I(R:H\mid B_1B_2)\\
&=I(B_2:H\mid B_1)+I(E_2:H\mid B_1B_2R)\ge0.
\end{aligned}
\tag{B28.R18a}
\]

This compares two descriptions related by an isometry; it does not keep a copy of `A_2` together with its outputs. All conditional mutual informations in the last line are in one actual experiment. Since `B_P=B_I+2B_Q` and `B_W=2B_I+2B_Q`, it follows that

\[
\boxed{
B_P^{\mathrm{act}}\ge s d_{\mathcal M}-F_m(\epsilon),\qquad
B_W^{\mathrm{act}}\ge2s d_{\mathcal M}-2F_m(\epsilon).
}
\tag{B28.R19}
\]

If all actual bath effects are supported on a fixed set of `k` physical noise positions, R27's true-support payment applies to the **same actual instrument**:

\[
\overline\delta_1^{\mathrm{br}}+\mathcal W_1(\tau_1)
\le\delta_1+\widehat C_k.
\]

Since block 2 has no cut, `B_W=W_1-W_12`. Retaining the signs and using (B28.R19),

\[
\boxed{
2s d_{\mathcal M}(\tau)+\overline\delta_1^{\mathrm{br}}
+\mathcal W_{12}^{\mathrm{act}}(\tau)
\le\delta_1+\widehat C_k+2F_m(\epsilon).
}
\tag{B28.R20}
\]

Every branch regret, price, and reference in this inequality belongs to the actual instrument. No assertion of normalized branch-state closeness was used.

## R5. A finite semidefinite certificate with explicit approximation errors

For fixed `epsilon`, the largest certifiable target `s` can be found by an SDP. Choose variables `E_h>=0`, scalar `s in [0,1]`, and `e_h>=0`, subject to

\[
\sum_hE_h=I_E,\quad
-e_h I\preceq K^{c\dagger}(E_h)-D_h^*(s)\preceq e_h I,
\quad\sum_he_h\le2\epsilon.
\tag{B28.R21}
\]

Here `D_j^*(s)=sD_j`, `D_f^*(s)=(1-s)I`, so every constraint is affine. One may restrict `E_h` to `E_{h,C} tensor I_{E_{C^c}}` on a chosen physical support. The resulting feasible certificate then pays the actual support cost in (B28.R20). A global feasible POVM alone has no such support guarantee.

At a fixed marginal `tau_1`, the weaker certificate (B28.R7a) is also an SDP at fixed `epsilon`. Introduce Hermitian variables

\[
Z_h=\sqrt{\tau_1}\,[K^{c\dagger}(E_h)-D_h^*(s)]\sqrt{\tau_1},
\quad Z_h=X_h-Y_h,\quad X_h,Y_h\succeq0,
\]
\[
\sum_h\operatorname{Tr}(X_h+Y_h)\le2\epsilon.
\tag{B28.R21a}
\]

The trace-norm variational formula `||Z||_1=min_{Z=X-Y;X,Y>=0}Tr(X+Y)` shows equivalence. No inverse of `tau_1` appears, so singular marginals are allowed. This SDP need not simulate the same measurement accurately on every other input. An eventual universal tail argument must prove that sufficiently effective feasible certificates exist for every input relevant to the converse; access to a numerically guessed optimizer does not establish that quantifier.

The SDP is an existence/certification problem for a selected measurement task. It does not optimize over all logical codes, and it does not require reconstructing the full quantum input. Numerical feasibility must be converted to rigorous operator inequalities, e.g. by interval bounds on each slack; an uncertified solver status is insufficient.

## R6. What the theorem accomplishes and the remaining burden

This theorem makes the task-specific extraction interface robust under controlled operator residuals. Its error depends on the number of recorded outcomes and the certified effect error, **not** on an exponential input/reference dimension or a branch-probability lower bound. This is useful for analytic approximate constructions and for certified SDP solutions that cannot satisfy exact equalities numerically.

It does not prove that there is a physical low-cost measurement with both sufficiently large `s d_M(tau)` and sufficiently small error for every gain-relevant input. Nor does it control the residual leakage curvature or independent optimized inputs at all scales. Those remain necessary before deriving a full effective `G_n` tail bound.

## Primary-source provenance

- A. Winter, **Tight uniform continuity bounds for quantum entropies**, arXiv:1507.07775v6, Lemma 2 and its common-state/Jordan-part proof: https://arxiv.org/pdf/1507.07775 . Retrieved reference `turn1285view1`; relevant proof on PDF pages 2–3 read.
- M. E. Shirokov, **Tight continuity bounds for the quantum conditional mutual information, for the Holevo quantity and for capacities of quantum channels**, arXiv:1512.09047v7: https://arxiv.org/pdf/1512.09047 . Retrieved `turn1285view0`, specifically Proposition 5B, Eq. (61), and its equal-average clause (`turn1286view1`) read. The same-average Holevo bound is explicitly `epsilon log m+g(epsilon)` there. QCMI variants are in §3; (B28.R9) is proved here directly to make the exact needed assumptions visible.

The underlying continuity mechanism is established literature. The new use in this round is the concrete transfer from approximate true-complement input-effect certificates to actual price curvature and the already-paid local external regret.
