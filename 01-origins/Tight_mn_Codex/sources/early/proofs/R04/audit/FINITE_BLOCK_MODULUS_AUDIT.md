# Quantifiers and strength of the proposed dyadic modulus

Let \(a_n=a_{n,\lambda}\) on even positive lengths, with \(\lambda\) fixed.
The established structural information is

\[
0\le a_n\le\log_2\dim\mathcal S_n\le n,
\quad a_{n+m}\ge a_n+a_m,
\quad Q=\lim_{n\text{ even}}a_n/n=\sup_n a_n/n.
\]

## 1. Conditional dyadic theorem and its exact error

Suppose an explicit nonnegative function \(b(n)\), independent of the
unknown capacity, satisfies

\[
a_{2n}\le2a_n+b(n)\qquad\text{for every even }n.
\]

Iterating and taking the dyadic limit gives

\[
0\le Q-a_n/n
\le e(n):=\sum_{j=0}^\infty\frac{b(2^jn)}{2^{j+1}n}.
\tag{1}
\]

The infinite sum must itself have a certified, explicit upper bound.
For \(b(n)=c\log_2(n+1)\), use
\(\log_2(2^jn+1)\le j+\log_2(n+1)\) to obtain

\[
0\le nQ-a_n\le c[\log_2(n+1)+1]. \tag{2}
\]

For \(b(n)=Cn^\alpha\), \(0\le\alpha<1\), the bound is

\[
e(n)\le\frac{Cn^{\alpha-1}}{2(1-2^{\alpha-1})}. \tag{3}
\]

Conversely, any independently proved finite-block estimate
\(0\le nQ-a_n\le C\log_2(n+1)\) gives

\[
a_{2n}-2a_n\le2C\log_2(n+1). \tag{4}
\]

Thus the proposed logarithmic fusion theorem is, up to constants, as
strong as an \(O(\log n/n)\) capacity convergence theorem. Merely proving
\(a_{2n}-2a_n=o(n)\) is automatic from the known limit and supplies no
effective modulus.

## 2. The known axioms do not force a logarithmic defect

Fix \(0<R\le1/4\), and define the abstract sequence

\[
b_{2m}=2R(m-\sqrt m),\qquad m\ge1.
\]

It is nonnegative, \(b_2=0\), superadditive by
\(\sqrt{m+r}\le\sqrt m+\sqrt r\), and has
\(b_{2m}/(2m)\to R\). Moreover,
\(\operatorname{Cat}_m\ge2^{m-1}\) and
\(2R(m-\sqrt m)\le m-1\) imply
\(b_{2m}\le\log_2\operatorname{Cat}_m\). Nevertheless,

\[
b_{4m}-2b_{2m}=2R(2-\sqrt2)\sqrt m,
\]

which exceeds every fixed multiple of \(\log m\) eventually. The
modification

\[
b_{2m}=2R(m-\sqrt{Lm})_+
\]

is zero through any prescribed finite \(m\le L\), and remains
superadditive: \(b_{2m}/m=2R(1-\sqrt{L/m})_+\) is nondecreasing, which
implies superadditivity. For \(m\ge L\), it has the same square-root
asymptotic defect.

These are abstract sequences, not channel constructions. They prove
only that superadditivity, the exact singlet dimension, finite initial
zeros, and existence of the limit do not establish the proposed
logarithmic theorem. A channel-specific entropy or optimizer argument
is indispensable.

## 3. Fixed penalty and growing penalty are different assertions

The physical channel contains a complete replacement branch of weight
\(t^n\), \(t=4/15\). Therefore

\[
\delta_n\ge2t^n S(\rho),
\quad \lambda\ge\tfrac12t^{-n}\Longrightarrow a_{n,\lambda}=0.
\]

If the logarithmic theorem held for every fixed \(\lambda\), its
constants would necessarily satisfy

\[
c_\lambda\ge
\frac{nQ}{\log_2(n+1)+1}
\quad\text{whenever }\lambda\ge\tfrac12(15/4)^n.
\]

In particular they cannot be uniformly bounded as \(\lambda\to\infty\)
when \(Q>0\). The fixed-\(\lambda\) equivalence does not establish
\(a_{n,\lambda_n}/n\to Q\) for a growing sequence \(\lambda_n\).

## 4. Numerical and literature scope

* A numerical feasible input proves a lower bound on \(a_n\), never an
  upper bound. To certify a positive superadditivity defect one needs a
  lower bound on \(a_{2n}\) and an upper bound on \(a_n\).
* A finite counterexample refutes only the proposed explicit constant or
  explicit modulus; it does not rule out a larger constant unless an
  unbounded family is proved.
* The Cubitt–Elkouss–Matthews–Ozols–Pérez-García–Strelchuk construction
  (Nature Communications 6,6739 (2015), DOI 10.1038/ncomms7739,
  arXiv:1408.5115) proves that for every finite number of channel uses
  there exists a channel with zero coherent information through that
  block and positive capacity. It is not a theorem about this fixed
  qubit depolarizing channel, does not falsify its logarithmic modulus,
  and does not prove quantum-capacity uncomputability.

## 5. Fixed positive leakage penalty cannot saturate Q at one finite block

Write \(\ell_n=2\beta_n(4/15)>0\), and let \(C_n\) be the maximum
coherent information on the same input class. Since
\(T_\lambda\le S\) and \(\delta\ge\ell_n S\),

\[
T_\lambda=I_c-(\lambda-1)\delta
\le C_n-(\lambda-1)\ell_nT_\lambda.
\]

Consequently, for every finite block and \(\lambda>1\),

\[
a_{n,\lambda}\le
\frac{C_n}{1+(\lambda-1)\ell_n}
\le\frac{nQ(N)}{1+(\lambda-1)\ell_n}<nQ(N),
\]

where the final strict inequality uses the previously certified
\(Q(N)>0\). This is only an exponentially small guaranteed backoff,
not an obstruction to a logarithmic modulus. It does show that the
fixed-penalty variational rewrite cannot reach the exact positive
capacity by equality at a single finite block; asymptotic coding or an
explicit vanishing error budget is indispensable.

