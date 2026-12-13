# What an effective fusion theorem must prove

Fix a computable finite \(\lambda\ge1\), and abbreviate
\(a_n=a_{n,\lambda}\) for even \(n\). The previous round proves

\[
0\le a_n\le n,\quad a_{n+m}\ge a_n+a_m,\quad
Q=\lim_{n\to\infty,\,2\mid n}a_n/n=\sup_{2\mid n}a_n/n.
\tag{1}
\]

## 1. Exact dyadic error formula

Suppose a proposed theorem supplies explicit nonnegative \(b(n)\) with

\[
a_{2n}\le2a_n+b(n)\qquad(2\mid n).
\tag{2}
\]

Then for every integer \(k\ge1\),

\[
\frac{a_{2^kn}}{2^kn}
\le\frac{a_n}n+
\sum_{j=0}^{k-1}\frac{b(2^jn)}{2^{j+1}n}.
\tag{3}
\]

Consequently the sufficient quantitative target is

\[
e(n)=\sum_{j\ge0}\frac{b(2^jn)}{2^{j+1}n}
\tag{4}
\]

with a certified finite upper bound \(E(n)\ge e(n)\) for every
relevant \(n\), and \(E(n)\to0\). Such a theorem gives

\[
\boxed{\frac{L_n}n\le Q\le\frac{U_n}n+E(n)}
\tag{5}
\]

whenever \(L_n\le a_n\le U_n\) are genuine finite-block
certificates. A numerical optimizer produces a lower bound only; it
cannot be used as \(U_n\).

Merely proving \(b(n)=o(n)\) is **not enough for (4)**. For example,
\(b(n)=n/\log_2(n+1)\) is sublinear, but its dyadic error series is
comparable to the divergent harmonic series. One needs dyadic Dini
summability and an effective upper bound on its tail, or a different
argument that directly certifies \(Q-a_n/n\to0\).

Useful sufficient forms are:

* \(b(n)=C\log_2(n+1)\):
  \(E(n)=C[\log_2(n+1)+1]/n\).
* \(b(n)=Cn^\alpha\), fixed \(0\le\alpha<1\):
  \(E(n)=Cn^{\alpha-1}/[2(1-2^{\alpha-1})]\).
* \(b(n)=Cn/[\log_2(n+1)]^p\), fixed \(p>1\):
  using \(\log_2(2^jn+1)\ge\log_2n+j\),
  \[
  E(n)\le\frac C2\left[
  (\log_2n)^{-p}+\frac{(\log_2n)^{1-p}}{p-1}\right].
  \]

The last estimate is the elementary decreasing-series integral bound.

## 2. Fekete's lemma does not imply the desired scale

For any fixed rational \(0<R\le1\), define, for positive integers
\(n\),

\[
\widetilde a_n=Rn\left[1-\frac1{\log_2(n+1)}\right].
\tag{6}
\]

This is a nonnegative computable sequence bounded by \(n\). It is
superadditive: the loss per unit length
\(R/\log_2(n+1)\) decreases with \(n\), so

\[
\frac{R(n+m)}{\log_2(n+m+1)}
\le\frac{Rn}{\log_2(n+1)}+
\frac{Rm}{\log_2(m+1)}.
\]

Its normalized limit is \(R\), but

\[
\widetilde a_{2n}-2\widetilde a_n
=2Rn\left[\frac1{\log_2(n+1)}-
\frac1{\log_2(2n+1)}\right]
\sim\frac{2Rn}{(\log_2n)^2}.
\tag{7}
\]

Thus neither an \(O(\log n)\) fusion remainder nor any
\(O(n^\alpha)\) remainder with fixed \(\alpha<1\) follows from
the existence or computability of the regularized limit. This is an
abstract sequence counterexample, **not a counterexample for the
depolarizing channel**. It identifies the extra channel-specific content
that a proof of M must supply.

## 3. Effective regularization is already a substantive theorem

For each fixed finite \(n\), \(a_n\) is a computable real in
principle. Its domain is a compact finite-dimensional density-matrix
space. The channel has algebraic coefficients. Entropy is uniformly
continuous, with an explicit finite-dimensional continuity bound even
at rank-deficient states. Rational finite nets, certified eigenvalue
intervals, and that continuity modulus give arbitrarily narrow upper
and lower bounds on the finite maximum. This statement concerns
computability, not practical complexity.

Equation (1) therefore makes \(Q\) lower semicomputable. Producing an
effective upper error envelope

\[
Q\le a_n/n+E(n),\qquad E(n)\ge0,
\quad E(n)\text{ computable},\quad E(n)\to0,
\tag{8}
\]

makes \(Q\) a computable real: search for a block with certified
\(E(n)\) smaller than a prescribed tolerance, and compute its finite
maximum to the remaining tolerance. Conversely, if \(Q\) is already
computable, such a computable envelope exists: compute a rational upper
bound \(q_n^+\) on \(Q\) with error \(1/n\), and a rational lower
bound \(l_n\) on \(a_n\) with error \(1\), and set

\[
E(n)=q_n^+-l_n/n.
\tag{9}
\]

Then \(E(n)\ge Q-a_n/n\ge0\), and \(E(n)\to0\).

An explicit conventional convergence modulus can also be obtained if
\(Q\) is computable. Find an even \(m\) with
\(a_m/m\ge Q-\varepsilon/2\), using certified approximations.
For any even \(n=km+r\), \(0\le r<m\), superadditivity and
\(a_r\ge0\) give

\[
\frac{a_n}n\ge\frac{km}{n}\frac{a_m}m
\ge\frac{a_m}m-\frac mn
\ge Q-\varepsilon
\]

whenever \(n\ge2m/\varepsilon\). The zero-length remainder is
handled by \(a_0=0\).

This equivalence does not establish that the capacity of this fixed
depolarizing channel is noncomputable. It explains why a genuine
effective finite-block theorem is much stronger than restating the
regularized formula. Proving the logarithmic M would additionally
give a particular convergence speed; that speed needs its own evidence.

## 4. A clean research deliverable

A successful fusion round must deliver one of the following:

1. an unconditional bound (2) plus a certified, vanishing error envelope
   for (4), uniformly over the full multiplicity input algebra;
2. a direct certified bound of the form (8), with all constants explicit
   and independent of an oracle for the unknown capacity;
3. a rigorous finite-block counterexample to a *specified* proposed
   constant or remainder, using an upper bound on \(a_n\) and a lower
   bound on \(a_{2n}\).

Neither a pointwise marginal inequality nor low-dimensional spin labels
alone supply these deliverables. Extensive quantum information remains
in the multiplicity factors after all spin labels have been controlled.
