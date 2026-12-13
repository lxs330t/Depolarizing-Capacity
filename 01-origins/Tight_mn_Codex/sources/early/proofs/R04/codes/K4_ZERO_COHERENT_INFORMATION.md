# The first nontrivial singlet channel has exactly zero one-shot coherent information

Use the total-Pauli-error convention \(N=\mathcal D_{1/5}\), with Bloch
multiplier \(11/15\). Let \(K_4\) be the complete four-physical-qubit
spin-zero multiplicity channel, on an arbitrary logical qubit. All
logarithms are base two. Write

\[
 H(r)=h_2((1+r)/2),\quad 0\le r\le1.
\]

## Theorem and its scope

For every logical qubit density matrix \(\rho\),

\[
 \boxed{I_c(\rho,K_4)\le-{1\over50}S(\rho).}                    \tag{1}
\]

Consequently

\[
 C^{(1)}(K_4)=\max_\rho I_c(\rho,K_4)=0,
 \qquad a_{4,\lambda}=0\quad\text{for every }\lambda\ge1.        \tag{2}
\]

The maximizers are exactly the pure logical inputs. In particular,

\[
 T_{4,2}(\rho)=2I_c(\rho,K_4)-S(\rho)
 \le-{26\over25}S(\rho).                                      \tag{3}
\]

This is a full-Bloch-ball theorem, including the entire pure-state
boundary. It upgrades the Round-3 numerical observation
\(C^{(1)}(K_4)=0\) to an exact one-shot result. It does not prove
\(Q(K_4)=0\), and no tensorization claim is made.

## 1. Frozen exact instrument

The physical integer-kernel verifier in `certify_k4_tilt.py` establishes
the exact instrument dictionary, as detailed in `K4_TILT_ZERO.md`.
Set

\[
 p_0={22285\over50625},\quad p_1={24960\over50625},\quad
 p_2={3380\over50625},\quad s={121\over160}.
\]

The first branch is the normalized Pauli channel \(L_0\) with

\[
 w=(21029,580,96,580)/22285.
\]

The trine effects have common sharpness \(s\), and the last branch is
constant. Thus, for \(\rho=(I+r\mathbf u\cdot\boldsymbol\sigma)/2\),

\[
 I_c(\rho,K_4)=p_0 I_c(\rho,L_0)
              -\sum_i t_iS(\rho_i)-p_2 H(r).                  \tag{4}
\]

The elementary filtering proof in the previous note yields the stronger
radial inequality before its final quadratic relaxation:

\[
 \sum_i t_iS(\rho_i)
 \ge p_1\mathcal E\!\left(\sqrt{1-s^2}\sqrt{1-r^2}\right)
 =p_1H\!\left(\sqrt{s^2+(1-s^2)r^2}\right).                   \tag{5}
\]

It also gives the convenient weaker form
\(\sum_i t_iS(\rho_i)\ge p_1(1-s^2)H(r)\).
The same logical state is used in all three branches throughout.

## 2. A global radial upper bound for the Pauli branch

The Bloch multipliers of \(L_0\) are

\[
 (\eta_x,\eta_y,\eta_z)=(20933,19965,20933)/22285.
\]

For a pure state \(\psi_{\mathbf u}\), define
\(t_{\mathbf u}=|(\eta_xu_x,\eta_yu_y,\eta_zu_z)|\), so
\(t_{\mathbf u}\le t_*:=20933/22285<1\).
Let \(E_0\) be the Pauli complementary channel. Its output at \(I/2\)
has spectrum \(w\), while its output at \(\psi_{\mathbf u}\) has
entropy \(H(t_{\mathbf u})\), equal to the receiver entropy for that
pure input. Since

\[
 \rho=(1-r)I/2+r\psi_{\mathbf u},
\]

entropy concavity gives

\[
 S(E_0(\rho))\ge(1-r)H(w)+rH(t_{\mathbf u}).                   \tag{6}
\]

Meanwhile the receiver entropy is exactly \(H(rt_{\mathbf u})\).
Therefore

\[
 I_c(\rho,L_0)
 \le H(rt_{\mathbf u})-rH(t_{\mathbf u})-(1-r)H(w)
 \le H(rt_*)-rH(t_*)-(1-r)H(w).                              \tag{7}
\]

The last step is analytic, not a choice of an optimal input axis:

\[
 {\partial\over\partial t}[H(rt)-rH(t)]
 ={r\over\ln2}[\operatorname{atanh}t-
                \operatorname{atanh}(rt)]\ge0.
\]

Combine (4), (5), and (7) to obtain the uniform scalar upper bound

\[
 I_c(\rho,K_4)\le U(r),                                    \tag{8}
\]

where

\[
 U(r)=p_0[H(t_*r)-rH(t_*)-(1-r)H(w)]
      -p_1H\!\left(\sqrt{s^2+(1-s^2)r^2}\right)-p_2H(r).      \tag{9}
\]

No multiplicity matrix has been replaced by its maximum-mixed value in
this reduction. The maximally mixed point appears only as one endpoint
of an entropy-concavity inequality for the fixed qubit Pauli branch.

## 3. A finite exact certificate on the bulk

Partition \([0,99/100]\) into the 990 closed intervals
\([a,b]=[k/1000,(k+1)/1000]\). Entropy \(H(r)\) decreases with \(r\),
and the square-root argument in (9) increases with \(r\).
Hence every \(r\in[a,b]\) satisfies

\[
\begin{split}
 U(r)+{H(r)\over50}
 \le {}&p_0[H(t_*a)-aH(t_*)-(1-b)H(w)]\\
       &-p_1H\!\left(\sqrt{s^2+(1-s^2)b^2}\right)
        -p_2H(b)+{H(a)\over50}.                             \tag{10}
\end{split}
\]

The program `certify_k4_zero_ic.py` evaluates the right side using only
outward rational intervals. It verifies that all 990 upper endpoints are
strictly negative. This proves

\[
 U(r)\le-H(r)/50\qquad(0\le r\le99/100).                    \tag{11}
\]

The entropy intervals are obtained from a geometric-tail bounded series,
after reducing each logarithm argument to \([1,2]\):

\[
 \ln x=2\sum_{j=0}^{L-1}{z^{2j+1}\over2j+1}+R_L,
 \quad z={x-1\over x+1},\quad
 0\le R_L\le{2z^{2L+1}\over(2L+1)(1-z^2)}.                  \tag{12}
\]

Here \(L=32\). A square root is bracketed by consecutive rational
numbers with denominator \(2^{56}\), using the integer-square-root
algorithm and checking their squares exactly. Thus (10) is a rigorous
covering proof; it does not interpret point samples as a global maximum.

## 4. An analytic certificate for the pure-state boundary

Another entropy-concavity decomposition,

\[
 \rho={1+r\over2}\psi_{\mathbf u}
     +{1-r\over2}\psi_{-\mathbf u},
\]

gives \(S(E_0\rho)\ge H(t_{\mathbf u})\), since the two pure-input
environment entropies equal the two identical receiver entropies.
Consequently

\[
 I_c(\rho,L_0)\le H(rt_*)-H(t_*).                          \tag{13}
\]

The ratio

\[
 b_t(r)={H(tr)-H(t)\over H(r)}
\]

is nonincreasing in \(r\in[0,1)\) for fixed \(0<t<1\). Here is a
direct proof. It is the weighted tail average on \([r,1]\) of

\[
 g_t(u)={t\operatorname{atanh}(tu)\over\operatorname{atanh}u},
\]

with positive weight \(\operatorname{atanh}u\). The function
\(g_t\) decreases: writing

\[
 F(v)={(1-v^2)\operatorname{atanh}v\over v}
 =1-\sum_{k\ge1}{2v^{2k}\over(2k-1)(2k+1)},
\]

shows \(F\) decreases; its derivative sign is equivalent to
\(g_t'\le0\). Removing a left portion of a decreasing function's
weighted tail cannot increase its average. Thus \(b_t\) decreases.
All formulas extend to \(r=0\) by continuity. The derivative in \(t\)
of the numerator in (13) is nonnegative, so using \(t_*\) is valid.

For \(r\ge r_0=99/100\), apply the weaker filtering inequality after
(5), equations (4),(13), and this monotonic ratio:

\[
 {I_c(\rho,K_4)\over H(r)}
 \le p_0 b_{t_*}(r_0)-p_1(1-s^2)-p_2
 <-{55\over1000}<-{1\over50}.                              \tag{14}
\]

The strict inequality in (14) is independently checked by the same
rational logarithm intervals. It covers the entire continuum
\([99/100,1)\), including arbitrarily small input eigenvalues. At
\(r=1\), both sides of (1) are exactly zero.

Equations (11) and (14) prove (1) globally. Pure inputs show that the
maximum is at least zero. Every mixed input has strictly positive
entropy and therefore strictly negative coherent information, proving
(2) and its equality statement. Equation (3) follows immediately.

## 5. Implication for the capacity project

For the exact singlet variational sequence,

\[
 a_{2,\lambda}=a_{4,\lambda}=0\quad(\lambda\ge1),\qquad
 \lim_{n\text{ even}}a_{n,\lambda}/n=Q(N)>0.
\]

Thus the capacity-equivalent functional has a certified small-block
plateau. Its positive asymptotic rate necessarily uses larger blocks.
The new theorem supplies a true full-input upper certificate, rather
than a numerical lower estimate of a maximum, for testing optimized
fusion relations. It also closes the smallest finite-channel coherent
information question left explicitly open by Round 3.

The global quantum capacity is regularized. Nothing in the proof
controls arbitrary entangled inputs across several \(K_4\) uses, so
it cannot be used to claim \(Q(K_4)=0\). The existing nonantidegradability
certificate for \(K_4\) remains valid and consistent with this theorem.
The certified numerical bounds for \(Q(\mathcal D_{1/5})\) are unchanged.

There is nevertheless an exact necessary correlation budget for an
arbitrary input \(\omega\) to \(K_4^{\otimes\ell}\). Define total
correlations \(\mathfrak T_X=\sum_iS(X_i)-S(X_1\cdots X_\ell)\),
and write \(s_i=S(\omega_i)\). The entropy identity and (1) give

\[
 I_c(\omega,K_4^{\otimes\ell})
 =\sum_i I_c(\omega_i,K_4)+\mathfrak T_E-\mathfrak T_B
 \le-{1\over50}\sum_i s_i+\mathfrak T_E-\mathfrak T_B.       \tag{15}
\]

Thus positive coherent information requires an environment--receiver
correlation advantage exceeding \(\sum_i s_i/50\). For the tilted
objective, the corresponding exact identity is

\[
 T_{\ell,\lambda}
 =\sum_iT_{1,\lambda}
   +\lambda(\mathfrak T_E-\mathfrak T_B)
   +(\lambda-1)\mathfrak T_A.
\]

Since \(\mathfrak T_E\le\mathfrak T_A\), for \(\lambda=2\) we obtain

\[
 T_{\ell,2}\le-{26\over25}\sum_i s_i+3\mathfrak T_A.        \tag{16}
\]

In particular a positive tilted value requires
\(\mathfrak T_A>(26/75)\sum_i s_i\). This is only a necessary
correlation condition on the product-of-four-qubit-singlet subspace.
It permits arbitrary quantum or classical input correlations and does
not assume that the full \(4\ell\)-qubit singlet space equals that
product subspace. Equations (15)--(16) identify exactly the term a
putative tensorization argument must control; they supply no such
upper bound on that term.

## Reproduction

Run `python research_round4/codes/certify_k4_zero_ic.py`. The program
uses only Python's standard library and the adjacent independent
physical-dictionary verifier `certify_k4_tilt.py`. It writes all 990
exact rational covering certificates to `k4_zero_ic_certificate.json`.
