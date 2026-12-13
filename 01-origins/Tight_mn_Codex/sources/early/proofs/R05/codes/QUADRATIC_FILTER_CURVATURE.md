# Conditional contraction implies sharp curvature retention for efficient filters

Status: analytic corollary of the proved conditional quadratic measurement
inequality in `../entropy/CONDITIONAL_QUADRATIC_DOMINATION.md`. The proof
below is self-contained once that conditional inequality is supplied. Independent
adversarial audit of the deficit identity, curvature sign and product iteration
passed. No
ordinary SDPI tensorization is invoked.

Let \(F_i(s)=p_i(I+sH_i)\), \(\|H_i\|\le1\),
\(\sum_ip_iH_i=0\). The efficient measurement acts on \(A\), while an arbitrary
finite quantum memory \(M\) is retained. Define
\[
 g_s(\rho_{AM})=\sum_i u_i S(\rho_{AM}^{i,s}),\qquad
 f_s(\rho)=S(\rho)-g_s(\rho),
\]
where \(u_i\rho^{i,s}=(\sqrt{F_i(s)}\otimes I_M)\rho
(\sqrt{F_i(s)}\otimes I_M)\). All logarithms are base two.

Assume the conditional theorem, valid for every joint input and memory \(T\),
\[
 I(Z:C_s\mid T)\le {s^2\over2}
 [(1+s)I(Z:C_1\mid T)+(1-s)I(Z:C_{-1}\mid T)],               \tag{1}
\]
where \(C_s\) is the classical measurement outcome. In particular (1) with
trivial \(T\) gives the corresponding unconditional inequality.

## Theorem

For every ensemble \(\{r_j,\rho_j\}\) on \(AM\), with
\(\bar\rho=\sum_jr_j\rho_j\),
\[
 \boxed{g_s(\bar\rho)-\sum_jr_jg_s(\rho_j)
 \ge(1-s^2)\left[S(\bar\rho)-\sum_jr_jS(\rho_j)\right].}      \tag{2}
\]
Equivalently, \(g_s-(1-s^2)S\) is concave. This is a curvature statement;
it is stronger than the pointwise bound \(g_s\ge(1-s^2)S\).

Proof: choose purifications \(|\psi_j\rangle_{RAM}\) in one sufficiently large
reference \(R\), and introduce two coherent copies of the ensemble index:
\[
 |\Psi\rangle_{UVRAM}=\sum_j\sqrt{r_j}|j\rangle_U|j\rangle_V
                       |\psi_j\rangle_{RAM}.
\]
This purifies \(\bar\rho_{AM}\). Efficient measurement leaves the conditional
state pure, so its entropy reduction is
\[
 f_s(\bar\rho)=I(RUV:C_s).
\]
After tracing \(V\), the register \(U\) is classical and the conditional
\(RAM\) state is \(\psi_j\). Consequently
\[
 I(RU:C_s)=I(U:C_s)+\sum_jr_j f_s(\rho_j).
\]
The mutual-information chain rule gives the exact identity
\[
 \Delta f_s:=f_s(\bar\rho)-\sum_jr_jf_s(\rho_j)
           =I(U:C_s)+I(V:C_s\mid RU).                       \tag{3}
\]
Both terms have the same fixed input state and the same measurement family.
Applying (1) to each yields
\[
 \Delta f_s\le {s^2\over2}
       [(1+s)\Delta f_1+(1-s)\Delta f_{-1}].                 \tag{4}
\]
For either endpoint, \(g_{\pm1}\) is concave: each term is the perspective of
the concave von Neumann entropy applied to a positive linear map. Explicitly,
for \(Q_i=\sqrt{F_i(\pm1)}\otimes I_M\), the unnormalised post-state of the
average is \(\sum_jr_jQ_i\rho_jQ_i^\dagger\); normalising it and applying
entropy concavity gives
\[
 \operatorname{Tr}(Q_i\bar\rho Q_i^\dagger)
 S\!\left({Q_i\bar\rho Q_i^\dagger\over\operatorname{Tr}Q_i\bar\rho Q_i^\dagger}\right)
 \ge\sum_jr_j\operatorname{Tr}(Q_i\rho_jQ_i^\dagger)
 S\!\left({Q_i\rho_jQ_i^\dagger\over\operatorname{Tr}Q_i\rho_jQ_i^\dagger}\right).
\]
Zero-probability terms vanish by continuity. Summing proves
\(\Delta g_{\pm1}\ge0\), hence
\(\Delta f_{\pm1}=\Delta S-\Delta g_{\pm1}\le\Delta S\).
Equation (4) gives \(\Delta f_s\le s^2\Delta S\), which is exactly (2).

## BKM consequence

For positive definite \(A\) and Hermitian \(X\), use the base-two BKM form
\[
 q_A(X)={1\over\ln2}\int_0^\infty
        \operatorname{Tr}[X(A+tI)^{-1}X(A+tI)^{-1}]\,dt.
\]

For a faithful input \(\rho\), let \(X=X^\dagger\), \(\operatorname{Tr}X=0\).
Set \(Q_i=\sqrt{F_i(s)}\otimes I_M\) for the current sharpness \(s\), and
\[
 A_i=Q_i\rho Q_i^\dagger,\quad X_i=Q_iXQ_i^\dagger,\quad
 u_i=\operatorname{Tr}A_i,\quad x_i=\operatorname{Tr}X_i.
\]
The homogeneous entropy identity
\(g_s(\rho)=-\sum_i\operatorname{Tr}A_i\log_2 A_i
                 +\sum_i u_i\log_2u_i\)
implies
\[
 -D^2g_s(\rho)[X,X]
 =\sum_iq_{A_i}(X_i)-{1\over\ln2}\sum_i{x_i^2\over u_i}.
\]
Differentiating the concavity in (2) gives
\[
 \boxed{\sum_iq_{A_i}(X_i)
       -{1\over\ln2}\sum_i{x_i^2\over u_i}
       \ge(1-s^2)q_\rho(X).}                               \tag{5}
\]
For \(|s|<1\), all effects are strictly positive, so all terms are finite for
faithful \(\rho\); endpoint versions follow on the appropriate support or by
limits. Equation (5) holds with arbitrary finite memory dimension.

Here the subtracted Fisher information is that of the **scalar** outcome
probabilities. It does not retain the quantum memory at the receiver. Replacing
it by the BKM metric of a reference--outcome output would be a different,
stronger claim. In particular (5) does not contradict the complete BKM
counterexample in `COMPLETE_BKM.md`.

The coefficient is sharp for the planar trine. Indeed, take
\(\rho_\varepsilon=(1-\varepsilon)|+y\rangle\langle+y|
+\varepsilon|-y\rangle\langle-y|\). Its scalar outcome probabilities are
constant, and every filtered posterior has smaller eigenvalue
\(c\varepsilon+O(\varepsilon^2)\), where \(c=1-s^2\). Hence
\[
 -{d^2\over d\varepsilon^2}g_s(\rho_\varepsilon)
 ={c\over\varepsilon\ln2}+O(|\ln\varepsilon|),\qquad
 -{d^2\over d\varepsilon^2}S(\rho_\varepsilon)
 ={1\over\varepsilon\ln2}+O(1),
\]
so the curvature ratio tends to \(c\) as \(\varepsilon\downarrow0\).
No larger uniform coefficient can hold.

For the trine, \(s=121/160\) and \(1-s^2=10959/25600\). Iterating (2) on
conditioned states, or applying the bound to concavity deficits, gives the
product-instrument coefficient \(\prod_j(1-s_j^2)\). This offers rigorous
BKM lower bounds for the entirely measurement/constant branches of
\(K_4^{\otimes2}\). The signed Pauli-containing branches still require separate
analysis; ordinary two-use coherent-information convexity is not proved here.
