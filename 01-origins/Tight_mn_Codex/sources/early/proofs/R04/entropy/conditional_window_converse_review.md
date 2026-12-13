# Independent entropy review of the conditional finite-window converse

This is a conditional theorem. The sole new analytic hypothesis is the
uniform optimized multiplicity-correlation estimate (H) below. That
hypothesis has not been proved in this round. The spin reduction and the
window induction are proved statements.

Let

\[
\varphi(x)=\sqrt{x\log_2(x+1)},\qquad x>0,
\]

and fix finite computable \(\lambda\ge1\). Let
\(\widetilde a_m^{(2)}\) be the maximum of the same functional
\(T_\lambda\) over arbitrary joint inputs to \(K_m\otimes K_m\),
including inputs entangled across the two multiplicity factors. Suppose
an explicit \(G\ge0\), independent of the unknown capacity, obeys

\[
\boxed{\widetilde a_m^{(2)}\le2a_{m,\lambda}
+G\varphi(m)\quad\text{for every even }m.}
\tag{H}
\]

This is an optimized inequality; its local comparison values are maxima,
not the values of the given input's marginals. Thus the pure-padding
pointwise counterexamples do not invalidate (H).

## 1. Verified fusion recurrence

The fusion normal form gives, for an explicit cutoff \(J=J_n\),

\[
J\le n/2,\quad J\le2\varphi(n),\quad
E_{n,J,\lambda}+4\lambda J\le(20\lambda-4)\varphi(n),
\tag{1}
\]

and for some even \(m=n+2j\), \(0\le j\le J\),

\[
a_{2n,\lambda}\le\widetilde a_m^{(2)}
+E_{n,J,\lambda}+4\lambda J.
\tag{2}
\]

One may make the child length deterministic, \(m=n+2J\), by appending
pure singlet pairs separately to the two completed halves. Padding
preserves \(T_\lambda\) exactly.

Since \(m\le2n\), we have
\(\varphi(m)\le\varphi(2n)\le2\varphi(n)\). Consequently (H)
and (1)--(2) imply

\[
a_{2n,\lambda}\le2a_{m,\lambda}+b\varphi(n),
\quad b=20\lambda-4+2G,
\quad n\le m\le\min(2n,n+4\varphi(n)).
\tag{3}
\]

The constants in (1) are conservative. Indeed the Gaussian cutoff has
\(\beta_{n,J}\le(n+1)^{-2}\), so

\[
E_{n,J,\lambda}
\le(6\lambda-2)\log_2(n+1)+\tfrac12
\le(6\lambda-1)\varphi(n).
\]

Adding \(4\lambda J\le8\lambda\varphi(n)\) gives
\((14\lambda-1)\varphi(n)\le(20\lambda-4)\varphi(n)\).

For arbitrary even \(L\), take \(n=2\lceil L/4\rceil\).
Then \(2n-L\in\{0,2\}\), so pure-singlet padding gives
\(a_L\le a_{2n}\). Thus (3) implies

\[
\boxed{a_L\le2a_m+b\varphi(L),\qquad
L/2\le m\le L/2+5\varphi(L),\qquad
0\le2m-L\le10\varphi(L),}
\tag{4}
\]

where \(m\) is even. Here and below the fixed \(\lambda\) index
is omitted.

## 2. The window induction and every constant

Choose an even \(N\ge16\), and set

\[
R_N=\max_{\substack{N\le r\le2N\\2\mid r}}a_r/r,
\quad
K=5(20+b)=100\lambda+80+10G,
\quad \varepsilon_N=K\varphi(N)/N.
\]

Assume \(\varepsilon_N\le1\) and
\(10\varphi(2N)<2N\). Then

\[
\boxed{R_N\le Q(N_{\rm channel})
\le R_N+K\sqrt{\frac{\log_2(N+1)}N}.}
\tag{5}
\]

The notation \(N_{\rm channel}\) distinguishes the physical channel
from the finite window length \(N\).

To prove the upper bound, let \(A=R_N+\varepsilon_N\le2\), and
strongly induct on even \(L\ge N\) that

\[
a_L\le AL-K\varphi(L).
\tag{6}
\]

The function \(\varphi(x)/x\) decreases for \(x>0\). Hence for
\(N\le L\le2N\), the right side of (6) is at least \(R_NL\),
which bounds \(a_L\) by the definition of the finite window.

For \(L>2N\), (4) has \(m>N\). The cutoff condition, together
with the decreasing ratio \(\varphi(L)/L\), ensures \(m<L\).
Thus the induction applies to \(m\). Moreover, for \(L\ge16\),

\[
2\varphi(m)\ge2\varphi(L/2)\ge\frac65\varphi(L).
\tag{7}
\]

For a simple proof, use
\(\log_2(L/2+1)\ge\log_2(L+1)-1\) and
\(\log_2(L+1)\ge4\). The squared ratio in (7) is at least
\(2(1-1/4)=3/2>(6/5)^2\).

Finally,

\[
\begin{aligned}
a_L
&\le2(Am-K\varphi(m))+b\varphi(L)\\
&\le AL+20\varphi(L)-\frac65K\varphi(L)
+b\varphi(L)\\
&=AL-K\varphi(L),
\end{aligned}
\]

because \(K/5=20+b\). Divide by \(L\), take the even-block
limit, and obtain (5). The lower bound follows from \(a_r/r\le Q\).

The extra cutoff condition is actually redundant under the given
constants: \(K\ge180\) and \(\varepsilon_N\le1\) imply
\(10\varphi(2N)/(2N)\le10/K<1\). Keeping it explicit is harmless.

## 3. How to use actual finite optimization certificates

If certified upper endpoints \(U_r\ge a_r\) are available throughout
the finite window, define

\[
\widehat R_N=
\min\left\{1,
\max_{\substack{N\le r\le2N\\2\mid r}}U_r/r\right\}.
\]

Then \(R_N\le\widehat R_N\le1\); clipping is justified by
\(a_r/r\le1\). The same proof gives

\[
Q\le\widehat R_N+K\sqrt{\log_2(N+1)/N}.
\tag{8}
\]

Certified lower endpoints \(L_r\le a_r\) independently give
\(Q\ge\max L_r/r\). All constants in (8) are explicit once (H)
has been established; no unknown capacity or capacity-dependent
convergence modulus occurs in them.

The theorem handles the physical completion overhead through a finite
window. It does not assume any Lipschitz estimate for
\(a_{m+2}-a_m\), and it does not identify an unproved pointwise
inequality with an optimized one. The remaining obstacle is precisely
the uniform all-input multiplicity estimate (H).
