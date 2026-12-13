# A sharp quadratic entropy-retention inequality with arbitrary quantum memory

All entropy and mutual-information statements use base-two logarithms.
The auxiliary derivative proof uses natural logarithms; its common
factor \(1/\ln2\) cancels from every inequality. All Hilbert spaces are
finite dimensional. The theorem allows arbitrary finite quantum
reference and memory dimensions.

## Theorem

Let \(\{p_i\}\) be a finite probability distribution with \(p_i>0\),
and let \(H_i=H_i^\dagger\) be operators on \(A\) such that

\[
 \|H_i\|\le1,\qquad \sum_i p_iH_i=0.
\]

For \(-1\le s\le1\), define the POVM

\[
 F_i(s)=p_i(I_A+sH_i).
\]

Let \(X_s\) be its classical outcome, for an arbitrary joint input
\(\rho_{RA}\). Then

\[
\boxed{
 I(R:X_s)\le {s^2\over2}
   [(1+s)I(R:X_1)+(1-s)I(R:X_{-1})]
 \le s^2\min\{S(R),I(R:A)\}.}                              \tag{1}
\]

In particular, if \(R\) purifies an arbitrary state \(\rho_{AM}\),
and the measurement is implemented efficiently with the single Kraus
operator \(\sqrt{F_i(s)}\) for outcome \(i\), then

\[
\boxed{
 \sum_i u_i S\!\left(
 { (\sqrt{F_i(s)}\otimes I_M)\rho_{AM}
          (\sqrt{F_i(s)}\otimes I_M)\over u_i}
             \right)
 \ge(1-s^2)S(\rho_{AM}),
 \quad u_i=\operatorname{Tr}[(F_i(s)\otimes I_M)\rho_{AM}].}  \tag{2}
\]

Terms with zero probability are assigned value zero. This is an exact
all-state inequality, including arbitrary coherences and all ranks.
It is not merely a boundary asymptotic or a numerical observation.

For the normalised trine of \(K_4\), \(s=121/160\), so the exact
coefficient in (2) is

\[
 1-s^2={10959\over25600}.
\]

No larger uniform coefficient can hold for that trine; Section 5 proves
sharpness.

## 1. A homogeneous entropy function has nonnegative fourth derivative

For a positive definite matrix \(A\), define

\[
 f(A)=\operatorname{Tr}(A\ln A)
             -\operatorname{Tr}(A)\ln\operatorname{Tr}(A).
\]

This is the negative homogeneous entropy:
\(f(A)=-a S_{\rm nat}(A/a)\), \(a=\operatorname{Tr}A\).
Let \(D=D^\dagger\), \(d=\operatorname{Tr}D\). Along the affine line
\(A+tD\), for \(t\) in an interval of strict positivity, the resolvent
formula for the derivative of \(\ln\) gives at \(t=0\)

\[
 {d^2\over dt^2}\operatorname{Tr}[(A+tD)\ln(A+tD)]\big|_0
 =\int_0^\infty\operatorname{Tr}[D R_u D R_u]\,du,
 \qquad R_u=(A+uI)^{-1}.                                    \tag{3}
\]

One obtains (3) by differentiating once to
\(\operatorname{Tr}[D(\ln(A+tD)+I)]\), then using
\(D\ln_A(D)=\int_0^\infty R_u D R_u\,du\).
Differentiating twice more, with \(R_u'=-R_u D R_u\), and using
cyclicity of the trace, yields

\[
 {d^4\over dt^4}f(A+tD)\big|_0
  =6\int_0^\infty\operatorname{Tr}[(R_u^{1/2} D R_u^{1/2})^4]\,du
       -{2d^4\over a^3}.                                   \tag{4}
\]

The factors are important: the third derivative of the matrix trace
term is \(-2\int\operatorname{Tr}[(R_uD)^3]du\), and its fourth
is \(6\int\operatorname{Tr}[(R_uD)^4]du\). The fourth derivative of
\((a+td)\ln(a+td)\) is \(2d^4/a^3\).

We claim that the right side of (4) is nonnegative. Put

\[
 J_A(D)=\int_0^\infty\operatorname{Tr}[(R_u^{1/2} D R_u^{1/2})^4]du.
\]

For each \(u\), the integrand is \(\|R_u^{1/2}DR_u^{1/2}\|_4^4\),
the fourth power of a Schatten norm. It is a convex function of the
Hermitian matrix \(D\); hence \(J_A\) is convex as well. The integral
and its first derivative are finite because \(A>0\) and the integrand
decays as \(u^{-4}\).

Restrict to matrices of trace \(d\). At
\(D_0=(d/a)A\), the derivative in a Hermitian direction \(K\) is

\[
\begin{split}
 {d\over d\varepsilon}J_A(D_0+\varepsilon K)\big|_0
 &=4(d/a)^3\operatorname{Tr}\!\left[
       K\int_0^\infty A^3(A+uI)^{-4}du\right]\\
 &={4\over3}(d/a)^3\operatorname{Tr}K.                       \tag{5}
\end{split}
\]

The second equality is functional calculus applied to
\(\int_0^\infty\lambda^3(\lambda+u)^{-4}du=1/3\).
Thus the derivative vanishes for every trace-zero direction. Convexity
makes \(D_0\) a global minimum on that affine hyperplane. Its value is

\[
 J_A(D_0)=(d/a)^4\sum_j\int_0^\infty
                  {\lambda_j^4\over(\lambda_j+u)^4}du
          ={d^4\over3a^3}.                                  \tag{6}
\]

Equations (4)--(6) prove

\[
 \boxed{{d^4\over dt^4}f(A+tD)\ge0}                         \tag{7}
\]

at every interior point of every affine line of positive matrices.
There is no commutation assumption on \(A\) and \(D\). In particular,
we did not use operator convexity of \(x^4\), which is false in the
needed generality; only convexity of the scalar Schatten norm power
under the trace is required.

## 2. The entropy reduction divided by \(s^2\) is convex

For the arbitrary input \(\rho_{RA}\), let

\[
 \omega_i(s)=\operatorname{Tr}_A[(I_R\otimes F_i(s))\rho_{RA}]
           =p_i(\rho_R+sD_i),
 \qquad D_i=\operatorname{Tr}_A[(I_R\otimes H_i)\rho_{RA}].
                                                                    \tag{8}
\]

These are the unnormalised conditional reference states. Partial-trace
cyclicity on \(A\) also expresses each as a positive filtered state,
so that \(D_i=D_i^\dagger\). We have
\(\sum_i p_iD_i=0\) and \(\sum_i\omega_i(s)=\rho_R\).

Restrict \(R\) to the support of \(\rho_R\). This changes no entropy or
mutual information. On that support \(\rho_R>0\), and for \(|s|<1\)

\[
 \omega_i(s)\ge p_i(1-|s|)\rho_R>0.                          \tag{9}
\]

Define the natural-logarithm entropy reduction

\[
 E(s)=\sum_i f(\omega_i(s))-f(\rho_R)
     =I_{\rm nat}(R:X_s).                                   \tag{10}
\]

The second identity follows directly from the entropy formula for a
classical-quantum state, or from
\(f(\omega_i)=-\operatorname{Tr}\omega_i\,
S_{\rm nat}(\omega_i/\operatorname{Tr}\omega_i)\).
At \(s=0\), \(\omega_i(0)=p_i\rho_R\), so \(E(0)=0\).
The derivative of \(f\) is

\[
 Df_A(K)=\operatorname{Tr}[K(\ln A-\ln\operatorname{Tr}(A)I)].
\]

At \(A=p_i\rho_R\), the logarithms of \(p_i\) cancel. Hence
\(E'(0)=\sum_i p_i\operatorname{Tr}(D_i\ln\rho_R)=0\).
By (7)--(9), \(E''''(s)\ge0\) for every \(-1<s<1\).

Taylor's formula with integral remainder therefore gives

\[
 {E(s)\over s^2}=\int_0^1(1-v)E''(vs)\,dv,\qquad s\ne0.     \tag{11}
\]

The same formula defines the continuous value at \(s=0\). Its second
derivative is

\[
 {d^2\over ds^2}{E(s)\over s^2}
   =\int_0^1v^2(1-v)E''''(vs)\,dv\ge0.                     \tag{12}
\]

Thus \(q(s)=E(s)/s^2\), continuously extended at zero, is convex on
\((-1,1)\).

## 3. Endpoint interpolation proves the information inequality

Finite-dimensional entropy is continuous even at singular states.
Therefore \(E(s)\) extends continuously to \(s=\pm1\), with
\(q(1)=E(1)\) and \(q(-1)=E(-1)\). Convex interpolation gives

\[
 E(s)\le {s^2\over2}[(1+s)E(1)+(1-s)E(-1)].                 \tag{13}
\]

For either endpoint measurement, the classical-quantum formula gives

\[
 I(R:X_{\pm1})=S(R)-\sum_i u_i^{\pm}S(\rho_R^{i,\pm})
              \le S(R).
\]

Data processing also gives
\(I(R:X_{\pm1})\le I(R:A)\). Divide (13) by \(\ln2\) and use both
endpoint bounds to obtain (1). The endpoints and \(s=0\) are covered
by continuity or directly: at zero the outcome is independent of \(R\).

## 4. Efficient instruments, products, and the exact scope

If \(R\) purifies \(AM\), a single-Kraus outcome leaves \(RAM\) pure.
Its reference and remaining-system entropies are equal. Thus

\[
 \sum_i u_iS(\rho_{AM}^i)=S(\rho_{AM})-I(R:X_s),
\]

and (2) follows from (1). The same proof works for Kraus operators
\(U_i\sqrt{F_i(s)}\) with an outcome-dependent isometry \(U_i\).

Apply (2) successively to \(k\) local efficient measurements, treating
all unmeasured or previously retained quantum systems as memory. The
conditioned state at every step is arbitrary, so iteration is valid:

\[
 \boxed{\sum_{x_1,\ldots,x_k}p_{x_1\cdots x_k}
          S(\rho^{x_1\cdots x_k})
     \ge\prod_{j=1}^k(1-s_j^2)S(\rho).}                    \tag{14}
\]

For a single product instrument on disjoint systems, the sequential
and simultaneous descriptions coincide. Equation (14) holds for fully
correlated input states. For equal trine sharpness \(s\), the
coefficient is \((1-s^2)^k\).

Equation (1) also proves a one-use mutual-information contraction bound
with an arbitrary quantum reference. It does not, by itself, prove a
conditional-mutual-information contraction inequality. Conditional
mutual information is a difference of two reference mutual
informations, and subtracting their separate upper bounds is invalid.
The stronger conditional interpolation is subsequently proved in
`CONDITIONAL_QUADRATIC_DOMINATION.md` by adding Frenkel's higher-
derivative monotonicity under partial trace. No unrestricted
tensorization of an ordinary SDPI coefficient is asserted. Equation (14) follows from applying the proved *entropy*
inequality to each conditioned state, not from an imported
tensorization theorem.

For the physical trine branch with total probability \(p_1\), multiply
(2) by \(p_1\): the exact unnormalised coefficient is
\(p_1(1-s^2)\). This improves the universally safe inverse-filter
coefficient \(p_1(1-s)\). It does not make the unsharp trine physically
equal to a mixture with erasure weight \(1-s^2\); that would require a
separate channel simulation, which is not claimed.

## 5. Sharpness for the planar trine

For a qubit with no additional memory, take

\[
 \rho_\varepsilon=(1-\varepsilon)|+y\rangle\langle+y|
                      +\varepsilon|-y\rangle\langle-y|.
\]

All planar trine outcomes have probability \(1/3\). The two eigenvalues
of every normalised filtered state have binary entropy

\[
 h_2\!\left({1+\sqrt{s^2+(1-s^2)(1-2\varepsilon)^2}\over2}\right).
\]

The smaller eigenvalue is
\((1-s^2)\varepsilon+O(\varepsilon^2)\). Consequently,

\[
 {\sum_i u_iS(\rho_\varepsilon^i)\over S(\rho_\varepsilon)}
 \longrightarrow1-s^2\qquad(\varepsilon\downarrow0).
\]

Thus no uniform coefficient larger than \(1-s^2\) can hold, even
without memory. Equivalently, the coefficient \(s^2\) in
\(I(R:X_s)\le s^2S(R)\) is optimal for that measurement family.

## Consequences for the capacity project

The missing quantum-memory extension of the qubit filtering lemma is
now proved, with its optimal coefficient. This allows the filtering
cost to be retained on entangled block inputs, rather than replacing it
by the weaker minimum-eigenvalue coefficient or assuming a qubit-only
formula remains valid.

It does not close the global optimized correlation hypothesis H.
Nor does it prove \(C^{(2)}(K_4)=0\). Applying (2) inside a signed
coherent-information expression still requires the correct common
purifier and the exact remaining receiver terms. A classical POVM
entropy bound cannot be substituted for a physical degrading map.
Its conditional upgrade is already applied in
`CONDITIONAL_QUADRATIC_DOMINATION.md` to obtain the 25-use baseline. The further dephasing interpolation in
`DEPHASING_QUADRATIC_59.md` gives the final 59-use plateau.
The exact pairing and postprocessing losses remain the objects needed
for still stronger coherent-information or all-block conclusions.

## Independent checks

The fourth-derivative formula, the trace-constrained convex minimizer,
and the endpoint interpolation were independently rederived by the
adversarial agent. The proof is analytic; no numerical search or
floating-point optimization is used to establish (1)--(14).
