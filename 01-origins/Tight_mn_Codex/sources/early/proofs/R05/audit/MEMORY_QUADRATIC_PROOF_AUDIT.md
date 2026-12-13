# Independent proof audit: the global quadratic entropy-reduction bound

The subsequent conditional upgrade, its primary-source derivative
contraction argument, and the resulting twenty-five-use plateau are proved
in CONDITIONAL_QUADRATIC_AUDIT.md. The all-state proof below is retained
as an independent resolvent proof which does not require that upgrade.

This note checks the fourth-derivative argument proposed by the entropy
workstream. It closes the global quantum-memory question that was still
explicitly open in the earlier boundary note. The proof is analytic in every
finite dimension; no numerical covering, minimum eigenvalue cutoff, tensorized
ordinary SDPI, or approximate classical representation is used.

## 1. A homogeneous matrix-entropy derivative lemma

In this section use natural logarithms. For a positive definite matrix $A$,
write $a=\operatorname{Tr}A>0$, and define

\[
 f(A)=\operatorname{Tr}(A\ln A)-a\ln a.
\]

For a Hermitian direction $D$, let $d=\operatorname{Tr}D$. The claim is

\[
 \boxed{\frac{d^4}{dt^4}f(A+tD)\bigg|_{t=0}\ge0.}
 \tag{1}
\]

Put $R_u=(A+uI)^{-1}$. The logarithm's resolvent derivative gives

\[
 \frac{d^2}{dt^2}f(A+tD)\bigg|_{t=0}
 =\int_0^\infty\operatorname{Tr}(DR_uDR_u)\,du-\frac{d^2}{a}.
\]

Using $\frac d{dt}(A+tD+uI)^{-1}=-R_uDR_u$ and cyclicity of the trace,
differentiate twice more:

\[
 f^{(4)}(A)[D]
 =6\int_0^\infty
   \operatorname{Tr}\bigl[(R_u^{1/2}DR_u^{1/2})^4\bigr]\,du
  -\frac{2d^4}{a^3}.
 \tag{2}
\]

Positive definiteness permits differentiation under the integral: on a
neighborhood of $t=0$, all resolvents are uniformly bounded at $u=0$,
and the four-resolvent integrand decays as $O(u^{-4})$.

For fixed $A$, define the integral in $2$ as $\mathcal I_A(D)$.
It is convex in $D$: $R_u^{1/2}DR_u^{1/2}$ depends linearly on $D$, and
its trace fourth power is the fourth power of a Schatten norm on Hermitian
matrices. Integration preserves convexity.

Constrain $\operatorname{Tr}D=d$, and put $D_0=(d/a)A$. At this point
the gradient is

\[
 \begin{aligned}
 \nabla\mathcal I_A(D_0)
 &=4(d/a)^3\int_0^\infty A^3(A+uI)^{-4}\,du\\
 &=\frac43(d/a)^3I,
 \end{aligned}
\]

because the scalar spectral integral is

\[
 \int_0^\infty\frac{\lambda^3}{(\lambda+u)^4}\,du=\frac13
 \qquad(\lambda>0).
\]

The gradient is a scalar multiple of the trace constraint. Convexity therefore
proves that $D_0$ is a global minimizer on that constraint. Its value is

\[
 \mathcal I_A(D_0)
 =(d/a)^4\int_0^\infty\operatorname{Tr}[A^4(A+uI)^{-4}]\,du
 =\frac{d^4}{3a^3}.
\]

Substitution in $2$ proves $1$. The argument covers negative $d$ and $d=0$
as well. If $f$ instead uses base-two logarithms, the right side of $2$ has
the additional factor $1/\ln2$, which does not change the sign.

## 2. A dimension-independent entropy theorem

Suppose the finite family of effects is

\[
 F_i(s)=p_i(I+sH_i),\quad p_i>0,\quad\sum_i p_i=1,
 \quad H_i=H_i^\dagger,\quad\|H_i\|\le1,\quad\sum_i p_iH_i=0,
 \quad -1\le s\le1.
 \tag{3}
\]

Let $\rho_{RA}$ be any joint quantum state, with no dimension restriction on
the finite reference $R$. The measurement outcome is $X_s$. The claim is

\[
 \boxed{I(R:X_s)\le s^2 S(R).}
 \tag{4}
\]

Write $\rho=\rho_R$, and let the unnormalized conditional reference blocks be

\[
 \omega_i(s)=p_i(\rho+sD_i).
\]

They are affine in $s$. Positivity of both endpoint measurements implies
$-\rho\preceq D_i\preceq\rho$, and the normalization in $3$ implies
$\sum_i p_iD_i=0$. Restrict to the support of $\rho$; every $D_i$ has that
support because $\rho\pm D_i\succeq0$. Then

\[
 \rho+sD_i\succeq(1-|s|)\rho\succ0\qquad(|s|<1).
\]

For now use natural-log mutual information, denoted (G(s)). Homogeneity of
$f$ gives

\[
 G(s)=\sum_i p_i[f(\rho+sD_i)-f(\rho)].
 \tag{5}
\]

Equation $1$ implies $G^{(4)}(s)\ge0$ on ((-1,1)).
Also $G(0)=0$, and $G'(0)=0$ because $\sum_i p_iD_i=0$.
For $s\ne0$, Taylor's integral formula yields

\[
 q(s):=\frac{G(s)}{s^2}
 =\int_0^1(1-v)G''(vs)\,dv.
\]

The displayed integral defines its smooth value at $s=0$. Differentiating
twice under this finite integral shows

\[
 q''(s)=\int_0^1 v^2(1-v)G^{(4)}(vs)\,dv\ge0.
\]

Thus $q$ is convex. Conditional reference states always form an ensemble
of $\rho$, so $G(\pm1)\le S_{\rm nat}(\rho)$. Entropy continuity on the
finite-dimensional positive cone, with $0\ln0=0$, lets $q$ extend to these
endpoints even when conditional blocks become singular or vanish. Convexity
now gives

\[
 q(s)\le\frac{1-s}{2}q(-1)+\frac{1+s}{2}q(1)
 \le S_{\rm nat}(\rho).
\]

Multiplying by $s^2$ and dividing by $\ln2$ proves $4$, including $s=0$
and both endpoints.

The argument actually proves the endpoint-refined inequality

\[
 I(R:X_s)\le s^2\left[
 \frac{1-s}{2}I(R:X_{-1})+
 \frac{1+s}{2}I(R:X_{1})\right].
 \tag{6}
\]

## 3. The required quantum-memory filtering consequence

Let $\rho_{AM}$ be arbitrary and let $R$ purify it. Apply the efficient
instrument with Kraus operators $\sqrt{F_i(s)}\otimes I_M$, and retain its
outcome. Conditional states on (RAM) are pure. If $u_i$ and
$\rho_{AM}^i$ denote the outcome probabilities and normalized post-filter
states, their entropy-reduction identity is

\[
 S(\rho_{AM})-\sum_i u_iS(\rho_{AM}^i)=I(R:X_s).
\]

Equation $4$ therefore proves the global memory-safe bound

\[
 \boxed{\sum_i u_iS(\rho_{AM}^i)
        \ge(1-s^2)S(\rho_{AM}).}
 \tag{7}
\]

For the exact trine in $K_4$, $s=121/160$, the coefficient is

\[
 1-s^2=\frac{10959}{25600}.
\]

It is optimal uniformly over inputs: take a qubit state with eigenvectors
$|\pm Y\rangle$ and eigenvalues $1-\varepsilon,\varepsilon$. Every outcome
has probability $1/3$. The smaller post-filter eigenvalue is
$(1-s^2)\varepsilon+O(\varepsilon^2)$, so the ratio of remaining average
entropy to input entropy approaches $1-s^2$.

Sequential application with all other systems as memory gives, for example,
a two-trine remaining-entropy lower bound $(1-s^2)^2S(\tau_{AC})$.
This strengthens the measurement-only branch estimates in the two-use
pure-boundary proof. It does not itself control all positive Pauli-branch
contributions, prove $Q(K_4)=0$, or establish the growing-kernel hypothesis H.

## 4. Audit verdict

The fourth-derivative formula, constrained minimization, interpolation,
support reduction, endpoint continuity, and filtering interpretation all
pass independent mathematical audit. The coefficient is sharp. This is a
newly closed statement within the present research program; a claim of
priority in the literature would require a separate novelty review.
