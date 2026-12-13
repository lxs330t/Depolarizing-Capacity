# Exact nonlinear stability frontier for conditional binary dephasing

This is a Round-6 theorem, proved here from the higher-derivative integral
formula and independently checked by the entropy and audit workstreams.
It is uniform over all finite reference and conditioning dimensions.
Optimality for physical states is not claimed. The frontier is exact for
the enlarged capped-density optimization used in its proof.

## 1. Objects

Let Z=Z*=Z^{-1} on A and

\[
\Delta_t=(1+t)\mathrm{id}/2+(1-t)\operatorname{Ad}_Z/2,\quad -1\le t\le1.
\]

For any finite-dimensional state \(\omega_{RMA}\), use bit units and set

\[
 F(t)=I(R:\Delta_t(A)\mid M),\quad
 C=F(1)-F(0),\quad
 J_t=t^2F(1)+(1-t^2)F(0)-F(t).
\]

The system M is arbitrary quantum memory; it is not implicitly classical.
The quantity C measures conditional information destroyed by full binary
pinching. It is not \(S(\omega)\) or necessarily \(I(R:A\mid M)\).

For \(0<t<1\), define \(A_t=t^2(1-t^2)\) and, for \(0\le C\le1\),

\[
 x=2^C-1,\qquad
 \boxed{\Phi_t(C)=t^2C-\frac{1-t}{2}\log_2(1-tx)
                         -\frac{1+t}{2}\log_2(1+tx).}       \tag{1}
\]

All logarithm arguments are positive in this range.

## 2. Theorem

\[
 \boxed{
 0\le C\le1,\qquad
 J_t\ge\Phi_t(C)
 \ge\frac{A_t(2^C-1)^3}{3\ln2\,2^C}
 \ge\frac{(\ln2)^2}{3}A_t C^3 .
 }                                                        \tag{2}
\]

Moreover \(\Phi_t\) is increasing and convex, and
\[
 \Phi_t'(C)=\frac{A_t x^2}{1-t^2x^2},\qquad
 \Phi_t''(C)=\frac{2A_t\ln2\,x(1+x)}{(1-t^2x^2)^2}\ge0.     \tag{3}
\]

Thus \(J_t=0\) if and only if \(C=0\). In that case the full even family
F is constant, but it need not vanish.

## 3. Negative-part representation, with support and units

Write \(A_0=(\mathrm{id}_{RM}\otimes\Delta_0)\omega\),
\(D=\omega-A_0\), \(B_0=\operatorname{Tr}_R A_0\) and
\(D_M=\operatorname{Tr}_R D\). Both \(A_0+D\) and \(A_0-D\) are states.
Consequently \(\operatorname{im}D\subseteq\operatorname{im}A_0\), and on
this support \(A_0+zD\) has positive Hermitian part for complex |z|<1.
Its principal matrix logarithm is analytic. The same is true after
partial trace. Also \(\Delta_{-t}=\operatorname{Ad}_Z\circ\Delta_t\), so
F is even.

For Hermitian H let \(\operatorname{Tr}H_-\) be its negative spectral
mass. Set
\[
 g(u)=\operatorname{Tr}(A_0+uD)_-
       -\operatorname{Tr}(B_0+uD_M)_- .
\]
Positive trace-preserving maps contract negative mass, hence g>=0.
The two pencils are positive for |u|<=1. For |u|>1 express the pencil
as the difference of positive multiples of its endpoint states:
\[
 0\le g(u)\le\operatorname{Tr}(A_0+uD)_-
 \le(|u|-1)/2.                                            \tag{4}
\]

Frenkel's Theorem 7 for the 2k-th derivative of Tr(A ln A), followed by
partial-trace contraction and conversion from nats to bits, gives
\[
 F(t)=F(0)+\sum_{k\ge1}c_kt^{2k},\qquad
 c_k=\frac1{\ln2}\int_{|u|>1}\frac{g(u)}{|u|^{2k+1}}\,du\ge0.
\]
Endpoint continuity and monotone convergence justify summing the
nonnegative coefficients, including singular endpoints. Geometric
summation then gives
\[
 C=\frac1{\ln2}\int_{|u|>1}\frac{g(u)}{|u|(u^2-1)}du,\quad
 J_t=\frac{A_t}{\ln2}\int_{|u|>1}
       \frac{g(u)}{|u|(u^2-1)(u^2-t^2)}du.                 \tag{5}
\]
This step uses the DIFFERENCE of the joint and marginal derivative
formulas; subtracting independent lower bounds would be invalid.

## 4. A capped-density optimization

For v>1 combine u=v and u=-v:
\[
 h(v)=\frac{g(v)+g(-v)}{\ln2\,v(v^2-1)},\qquad
 0\le h(v)\le q(v):=\frac1{\ln2\,v(v+1)} .
\]
Thus \(\int h=C\), \(\int q=1\), proving \(0\le C\le1\), and
\[
 J_t=A_t\int_1^\infty\frac{h(v)}{v^2-t^2}\,dv.             \tag{6}
\]

For C>0 choose \(T=(2^C-1)^{-1}\ge1\), so \(\int_T^\infty q=C\).
The cost \(1/(v^2-t^2)\) decreases with v. Define
\(h_*(v)=q(v)\mathbf1_{v\ge T}\). Since h and h* have the same mass,
\[
 \int_1^\infty\frac{h-h_*}{v^2-t^2}dv
 =\int_1^\infty
 \left[\frac1{v^2-t^2}-\frac1{T^2-t^2}\right](h-h_*)dv\ge0.
\]
Below T both factors are nonnegative; above T both are nonpositive.
Therefore
\[
 J_t\ge\frac{A_t}{\ln2}\int_T^\infty
        \frac{dv}{v(v+1)(v^2-t^2)}
 =\frac{A_t}{\ln2}\int_0^x
        \frac{u^2\,du}{(1+u)(1-t^2u^2)}
 =\Phi_t(C).                                             \tag{7}
\]
The last identity follows by differentiating (1) in x and checking
zero value at x=0; it does not use a numerical integral.

For 0<=u<=x, the integrand in (7) is at least u^2/(1+x). This proves
the middle lower bound in (2). Put y=C ln2. Since
\(e^y-1=2e^{y/2}\sinh(y/2)\ge ye^{y/2}\),
\[
 \frac{(2^C-1)^3}{2^C}
 =\frac{(e^y-1)^3}{e^y}\ge y^3,
\]
which gives the cubic bound. The C=0 case follows from (5).
Equation (3) follows by differentiating (7), using dx/dC=ln2(1+x).

## 5. Sharpness statements and aggregation

At C=1 equality in the frontier is achieved by a Bell input with no M:
\(F(t)=2-h_2((1+t)/2)\), so
\[
 J_t=t^2-1+h_2((1+t)/2)=\Phi_t(1).
\]
As C decreases to zero,
\[
 \Phi_t(C)=\frac{A_t(\ln2)^2}{3}C^3+O(C^4).
\]
This makes the cubic coefficient asymptotically exact for the capped
density relaxation. It does NOT establish realizability of the
minimizing density by physical states for every 0<C<1.

For common t and weights w_i>=0, W=sum w_i>0, convexity gives
\[
 \boxed{\sum_iw_iJ_i\ge
 W\Phi_t\!\left(\frac{\sum_iw_iC_i}{W}\right)
 \ge\frac{(\ln2)^2 A_t}{3W^2}(\sum_iw_iC_i)^3.}             \tag{8}
\]
For different t_i, Holder gives the dimension-free statement
\[
 \sum_iw_iJ_i\ge\frac{(\ln2)^2}{3}
 \frac{(\sum_iw_iC_i)^3}
      {(\sum_iw_i/\sqrt{t_i^2(1-t_i^2)})^2}.              \tag{9}
\]
All states and memories in this sum must be those of the actual hybrid
comparison. For h equal-strength, unit-weight terms the denominator is
h^2; treating it as a constant is unjustified.

## 6. Exact remaining bridge to capacity

Equations (2),(8) retain a certified portion of previously discarded
information loss. They do not identify sum C_i with the original input
entropy or with Gamma_b. Quantum-memory marginal corrections, rare
priors, and discarded environments prevent such an identification
without a new theorem. The full-block H and tight original R* remain open.

Primary source for the derivative identity:
P. E. Frenkel, Quantum 7,1102 (2023), arXiv:2208.12194v4, Theorem 7.
The density cap, variational frontier, and stability deduction above
are the present derivation, not a statement attributed to that paper.
