# A finite-window converse from one multiplicity correlation inequality

This is a **conditional reduction**, not a proof of a capacity convergence
modulus. Its point is to specify one remaining all-block inequality and
to close the length-shift issue in the already proved fusion theorem.
All entropies use base-two logarithms. The physical noise is
\(N=\mathcal D_{1/5}\), and \(\lambda\ge1\) is fixed and finite.

Let \(a_n=a_{n,\lambda}\) be the complete singlet maximum of
\(T_\lambda=\lambda I_c-(\lambda-1)S\), for even \(n\). Define

\[
 \widetilde a_m^{(2)}=
 \max_{\tau\in\mathscr D(M_{m,0}\otimes M_{m,0})}
      T_\lambda(\tau,K_m\otimes K_m),\qquad
 \phi(x)=\sqrt{x\log_2(x+1)}.
\]

The unconditional properties used below are
\(0\le a_n\le n\), even-length superadditivity, pure-singlet padding
\(a_{n+2}\ge a_n\), and \(a_n/n\to Q(N)\).

## The one remaining hypothesis

Suppose there is an explicit constant \(G\ge0\), independent of the
unknown capacity, such that for every even \(m\ge2\),

\[
 \boxed{\widetilde a_m^{(2)}-2a_m\le G\phi(m).}\tag{H}
\]

Then, for every even \(N_0\ge16\), put

\[
 R_{N_0}=\max_{\substack{N_0\le r\le2N_0\\r\text{ even}}}{a_r\over r},
 \qquad K=70\lambda+95+10G.
\]

The following explicit interval is valid:

\[
 \boxed{R_{N_0}\le Q(N)\le R_{N_0}
    +K\sqrt{\frac{\log_2(N_0+1)}{N_0}}.}\tag{1}
\]

If true finite-dimensional certificates \(L_r\le a_r\le U_r\) are
available over that window, define
\(\widehat R_{N_0}=\min\{1,\max_r U_r/r\}\). Then

\[
 \max_r L_r/r\le Q(N)\le\widehat R_{N_0}
          +K\sqrt{\frac{\log_2(N_0+1)}{N_0}}.\tag{2}
\]

No comparison of \(a_{n+s}-a_n\) with \(s\) is assumed. Such a
Lipschitz claim for the restricted singlet sequence has not been proved.

## Proof: first obtain a shifted recursion

For even \(n\), use the proved fusion theorem with

\[
 J_n=\min\left\{n/2,
 \left\lceil\sqrt{\frac n4\ln[2(n+1)^5]}\right\rceil\right\},
 \qquad m_n=n+2J_n.
\]

It gives

\[
 a_{2n}\le\widetilde a_{m_n}^{(2)}
 +(2\lambda-1)\log\binom{n+3}{3}
 +\log(n/2+1)+2n\beta_{n,J_n}+4\lambda J_n,\tag{3}
\]

where \(\beta_{n,J_n}\le(n+1)^{-2}\), and the tail is zero if
\(J_n=n/2\). The extra physical qubits in each half can be padded by
pure singlet pairs, which justifies the deterministic \(m_n\) in (3).

The following coarse estimates hold for every even \(n\ge2\):

\[
 J_n\le2\phi(n),\quad n\le m_n\le\min\{2n,n+4\phi(n)\},
 \quad \phi(m_n)\le2\phi(n),\tag{4}
\]

and the error after \(\widetilde a\) in (3) is at most
\((14\lambda-1)\phi(n)\). Indeed
\(\ln[2(n+1)^5]\le6\ln(n+1)\), so
\(J_n\le\sqrt{(3\ln2/2)}\phi(n)+1\le2\phi(n)\).
Also \(\binom{n+3}{3}\le(n+1)^3\),
\(\log_2(n+1)\le\phi(n)\), and
\(2n/(n+1)^2\le1\le\phi(n)\). Thus the four error terms are bounded
respectively by
\(3(2\lambda-1)\phi\), \(\phi\), \(\phi\), and
\(8\lambda\phi\). The last bound in (4) follows from \(m_n\le2n\)
and \(2n+1\le(n+1)^2\).

Under (H), equation (3) becomes

\[
 a_{2n}\le2a_{m_n}+b\phi(n),\qquad
 b=14\lambda-1+2G.\tag{5}
\]

For an arbitrary even \(L\), take
\(n=2\lceil L/4\rceil\). Then \(L\le2n\le L+2\) and padding
gives \(a_L\le a_{2n}\). Its child \(m=m_n\) satisfies

\[
 a_L\le2a_m+b\phi(L),\quad
 {L\over2}\le m\le {L\over2}+5\phi(L),\quad
 0\le2m-L\le10\phi(L).\tag{6}
\]

## Proof: a potential on optimized values closes the recursion

Set \(R=R_{N_0}\), \(K=5(20+b)\), and
\(\varepsilon=K\phi(N_0)/N_0\). If \(\varepsilon\ge1\), the
upper bound in (1) follows immediately from \(Q(N)\le1\) and
\(R\ge0\). Suppose \(\varepsilon<1\).

The function \(\phi(x)/x\) decreases. Since \(K\ge165>10\),
for \(L>2N_0\) the child in (6) obeys \(N_0<m<L\). The first
inequality follows from \(m\ge L/2\); for the second use
\(10\phi(L)/L\le10\varepsilon/K<1\).

We prove by strong induction over even \(L\ge N_0\) that

\[
 a_L\le(R+\varepsilon)L-K\phi(L).\tag{7}
\]

For \(N_0\le L\le2N_0\), the definition of \(R\) and the monotonic
ratio give \(a_L\le RL\) and
\(\varepsilon L\ge K\phi(L)\). For a larger \(L\), apply the
induction hypothesis to its child in (6). Since \(R\le Q(N)\le1\)
and \(\varepsilon<1\), the overhead is
\((R+\varepsilon)(2m-L)\le20\phi(L)\).
For \(L\ge16\),

\[
 {2\phi(L/2)\over\phi(L)}
 =\sqrt{\frac{2\log_2(L/2+1)}{\log_2(L+1)}}
 \ge\sqrt{\frac32}>{6\over5}.\tag{8}
\]

Here \(\log_2(L/2+1)\ge\log_2(L+1)-1\) and
\(\log_2(L+1)\ge4\). Equations (6)--(8) yield

\[
 a_L\le(R+\varepsilon)L
  +[20+b-6K/5]\phi(L)
 =(R+\varepsilon)L-K\phi(L).
\]

Taking \(L\to\infty\) proves (1). Replacing \(R\) by
\(\widehat R\in[R,1]\) proves (2) by the same argument.

This potential applies to optimized global values. It asserts no
pointwise bound along marginal prefixes and is therefore different from
the previously disproved all-input, changing-purifier recursion.

## The exact logical inequality to attack

For a state \(\tau_{AC}\) on two copies of \(M_{m,0}\), define the
nonnegative marginal suboptimalities

\[
 s_m(\tau_A)=a_m-T_\lambda(\tau_A,K_m),\qquad
 s_m(\tau_C)=a_m-T_\lambda(\tau_C,K_m).
\]

With \(B,D\) the two receivers and \(E,F\) the two actual complements,
let

\[
 D_\lambda(\tau)=
 \lambda[I(E:F)-I(B:D)]+(\lambda-1)I(A:C).
\]

Entropy identities give the exact reformulation

\[
 \widetilde a_m^{(2)}-2a_m
 =\max_\tau[D_\lambda(\tau)-s_m(\tau_A)-s_m(\tau_C)].\tag{9}
\]

Thus (H) is equivalent to the following all-input inequality with the
correct optimization slack:

\[
 \boxed{D_\lambda(\tau)\le s_m(\tau_A)+s_m(\tau_C)+G\phi(m).}
\tag{10}
\]

Pure logical Bell padding can make \(D_\lambda=\Theta(m)\), but its
marginal suboptimalities cancel that gain in (9). A theorem controlling
only \(D_\lambda\), only spin labels, only Schmidt number, or only low
moments misses this cancellation. Equation (10) specifies the remaining
finite-dimensional operator/entropy problem on the exact kernels.

Neither (H) nor (10) is proved in this round. Their validity must exploit
the depolarizing multiplicity kernels beyond covariance and dimension
counting. The window reduction proves what such a result would deliver,
and avoids adding an unproved same-length regularity assumption. The
constants are conservative, and the computation of exponentially large
finite maxima would still be a separate practical bottleneck.
