# Independent audit of the conditional dephasing upgrade

This note independently checks the final comparison in
entropy/DEPHASING_QUADRATIC_59.md and records its exact finite-block
method gap. It uses the same total-Pauli-error convention $q=1/5$.

## 1. The phase/flag issue

For a Pauli axis $j$, put

\[
 \Delta_{j,t}(\rho)={1+t\over2}\rho+
                    {1-t\over2}\sigma_j\rho\sigma_j,
 \qquad -1\le t\le1.
\]

For an arbitrary joint state $\omega_{RMA}$ define
$F_j(t)=I(R:B|M)$ after applying $\Delta_{j,t}$ on $A$.
The identity

\[
 \Delta_{j,-t}=\operatorname{Ad}_{\sigma_j}\circ\Delta_{j,t}
\]

shows that $F_j$ is even, including with quantum reference $R$ and
conditioning system $M$. A unitary on $B$ leaves this conditional mutual
information unchanged.

The output state is affine in $t$. Frenkel's fourth-derivative formula
and partial trace over $R$ give $F_j''''(t)\ge0$. Put
$E_j(t)=F_j(t)-F_j(0)$; then $E_j(0)=E_j'(0)=0$ and

\[
 q_j(t)={E_j(t)\over t^2}
       =\int_0^1(1-u)F_j''(ut)\,du,\qquad
 q_j''(t)=\int_0^1(1-u)u^2F_j''''(ut)\,du\ge0.
\]

The continuous value at $t=0$ is $F_j''(0)/2$.
Both $E_j$ and $q_j$ are even. A convex function on $[-1,1]$
lies below its endpoint chord, so

\[
 \boxed{F_j(t)\le t^2F_j(1)+(1-t^2)F_j(0).}                 \tag{1}
\]

At $t=1$ the channel is the identity. At $t=-1$ it is
$\operatorname{Ad}_{\sigma_j}$, which gives the same information and can
be corrected using the retained axis label. At $t=0$ it is complete
dephasing. Its diagonal output is equivalent, by a basis unitary, to
the classical record of a rank-one projective measurement. Thus (1)
gives exactly a quantum-identity flag with probability $t^2$ and a
rank-one classical flag with probability $1-t^2$ at the level of
conditional information comparison.

For the Pauli channel in $K_4$,

\[
 L_0=\sum_{j=x,y,z}r_j\Delta_{j,t_0},\qquad
 t_0={19773\over22285},\qquad
 (r_x,r_y,r_z)={1\over1256}(580,96,580).                     \tag{2}
\]

Indeed $(1+t_0)/2=21029/22285$ and
$r_j(1-t_0)/2=(580,96,580)_j/22285$.
Revealing the independently sampled axis $j$ to the receiver is a
physical enhancement before applying (1). The labels are retained in
the classical branch, where the measurement bases differ. The quantum
branch may drop the label because its conditional channel is the same
corrected identity for every $j$.

The same memory-conditioned hybrid proof used for the trine channel
therefore applies at every use and every blocklength.

## 2. Canonical rational probabilities

The final comparison probabilities are

\[
 a=p_0t_0^2={4826809\over13928125},\qquad
 c=p_0(1-t_0^2)+p_1s^2={3390140111\over9025425000},
\]

\[
 e=p_2+p_1(1-s^2)={562601\over2025000}.
\]

They sum to one and

\[
 a-e={24810383\over361017000}=0.068723586423908\ldots.
\]

The flag-pairing coefficient at two uses is

\[
 g_2=(a-e)(1+c)
 ={308034925565347513\over3258331857225000000}
 =0.0945376158914916\ldots.
\]

These are information-comparison probabilities. They are distinct from
the older physical-postprocessing probabilities in FLAG_PAIRING_THEOREM.md.

Within arbitrary mixtures of partial dephasings, the common choice $t_0$
minimizes the resulting identity-flag probability. If the Bloch matrix of
the target channel is $T$, a partial dephasing about any unit axis has
trace $1+2t_j$. Hence every such decomposition satisfies

\[
 \sum_jr_jt_j={\operatorname{Tr}T-1\over2}=t_0,\qquad
 \sum_jr_jt_j^2\ge\left(\sum_jr_jt_j\right)^2=t_0^2.          \tag{3}
\]

This is an optimality statement for that decomposition class only.

## 3. The two-use envelope is sharp as a supremum

The old exact saturating $Y$-basis state cannot be reused without change:
the new classical branch contains a genuine $Y$-axis measurement.
Nevertheless the entropy coefficient $g_2$ remains sharp as a supremum.

For any finite rank-one classical POVM, choose a unit Bloch vector
$u$ avoiding the finitely many effect kernels for both $u$ and $-u$.
Here the explicit choice $u=(2,3,6)/7$ works: its inner products with all
Pauli axes and both signed trine directions have absolute value below one.
Let $\pi_{\pm u}=(I\pm u\cdot\sigma)/2$, and set

\[
 \tau_p=(1-p)\pi_u\otimes\pi_u+p\pi_{-u}\otimes\pi_{-u},
 \qquad 0<p<1.
\]

It has entropy $h_2(p)$. Its GHZ purification makes each reference-local
marginal a classical binary ensemble, because the other untouched
local states are orthogonal. If $P,Q$ are its two full-support fine
measurement output laws, the elementary identity

\[
 I(J:X)=pD(Q\|P)-D((1-p)P+pQ\|P)\le pD(Q\|P)               \tag{4}
\]

shows $I(R:X_A)+I(R:X_C)=O(p)$.

For the comparison channel, the exact two-use identity is

\[
 I_c(\tau_p,\widehat K^{\otimes2})
 =g_2h_2(p)-c(a-e)[I(R:X_A)+I(R:X_C)].
\]

Since $h_2(p)\sim p\log_2(1/p)$, (4) gives

\[
 \lim_{p\downarrow0}
 {I_c(\tau_p,\widehat K^{\otimes2})\over S(\tau_p)}=g_2.
                                                               \tag{5}
\]

Thus a sharper bound for the original channel must quantify the
information-comparison deficit; optimizing only this final scalar
entropy coefficient cannot remove the method gap.

## 4. A precise curvature expression for that deficit

For any of the conditional-information functions above, let
$E(0)=E'(0)=0$, $q(s)=E(s)/s^2$, and $E''''\ge0$. The exact
endpoint-chord deficit is

\[
\begin{aligned}
 &s^2\left[{1+s\over2}q(1)+{1-s\over2}q(-1)-q(s)\right]\\
 &\quad=s^2\int_{-1}^1G(s,u)
          \int_0^1(1-r)r^2E''''(ru)\,dr\,du,
\end{aligned}                                                \tag{6}
\]

where the positive Dirichlet Green kernel is

\[
 G(s,u)=
 \begin{cases}
 (1-s)(1+u)/2,&u\le s,\\
 (1+s)(1-u)/2,&u\ge s.
 \end{cases}
\]

Equation (6) follows by integrating the second derivative of $q$ with
zero endpoint chord error. It applies to the trine comparison and,
with $E=F-F(0)$, to the even dephasing comparison.

The full hybrid information deficit is a sum of axis-label conditional
mutual informations and such nonnegative curvature integrals. This gives
a concrete next operator-function target. For the product-$K_4$ family,
if $\Lambda_\ell(\tau)$ denotes the actual-to-comparison mutual-information
deficit, then exactly

\[
 T_2(\tau,K_4^{\otimes\ell})
 =T_2(\tau,\widehat K^{\otimes\ell})-2\Lambda_\ell(\tau)
 \le(2g_\ell-1)S(\tau)-2\Lambda_\ell(\tau).
\]

After the flag-only test crosses $g_\ell=1/2$, a sufficient continuation
would control $\Lambda_\ell(\tau)\ge(g_\ell-1/2)S(\tau)$ for all inputs.
No such lower bound is proved here, and this product-space question is
still separate from the full singlet fusion problem and global H.
