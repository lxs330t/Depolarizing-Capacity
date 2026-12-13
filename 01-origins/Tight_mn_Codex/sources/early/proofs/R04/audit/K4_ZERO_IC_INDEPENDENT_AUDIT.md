# Independent audit: exact zero one-shot coherent information of K4

Status: PASS. The theorem is

\[
I_c(\rho,K_4)\le-S(\rho)/50
\]

for every logical qubit input. Consequently \(C^{(1)}(K_4)=0\), all pure
inputs and only pure inputs maximize it, and \(a_{4,\lambda}=0\) for
every fixed \(\lambda\ge1\). This closes the one-shot question left
open in Round 3; it does not close the regularized \(Q(K_4)\).

The auditor read both `codes/K4_ZERO_COHERENT_INFORMATION.md` and its
complete standalone verifier, then reran the verifier. The fresh run
passed all 990 closed rational covering intervals, with the least
negative upper bound
\(-0.0025599689689813064\ldots\), and the analytic boundary coefficient
was bounded above by \(-0.05527761237305192\ldots\).

The proof checks, independently of these decimal displays, are:

* For the Pauli branch, writing
  \(\rho=(1-r)I/2+r\psi_{\mathbf u}\) is a valid convex decomposition.
  Complementary-output entropy concavity gives exactly the stated lower
  bound. Its pure-state entropy is the receiver entropy \(H(t_{\mathbf
  u})\). The function \(H(rt)-rH(t)\) increases in \(t\), so replacing
  the orientation-dependent \(t_{\mathbf u}\) by its largest possible
  value is an upper bound.
* The trine radial bound is the Jensen step of the already audited qubit
  filtering lemma before its quadratic relaxation. It applies to every
  Bloch direction and uses the same physical input in all branches.
* On every bulk interval \([a,b]\), each of the six terms in the scalar
  upper bound is evaluated at the endpoint giving an upper value. All
  entropy and square-root intervals are outward; the signs in every
  subtraction were checked.
* The rational log series has the correct geometric tail and range
  reduction. The integer-square-root bracketing gives
  \(l^2\le x<u^2\), and decreasing binary entropy reverses the needed
  root endpoints. No eigenvalue cutoff or real-number optimizer is used.
* At the pure boundary, let
  \(F(v)=(1-v^2)\operatorname{atanh}(v)/v\). The displayed power series
  proves that \(F>0\) decreases. For
  \(g_t(u)=t\operatorname{atanh}(tu)/\operatorname{atanh}(u)\), the
  missing intermediate identity can be written explicitly as

  \[
  \frac{g_t'(u)}{g_t(u)}
  =\frac1u\left[\frac1{F(tu)}-\frac1{F(u)}\right]\le0.
  \]

  The ratio \([H(tr)-H(t)]/H(r)\) is the weighted tail average of
  \(g_t\) with positive weight \(\operatorname{atanh}(u)\); it therefore
  decreases in \(r\). This proves the entire continuum boundary bound,
  including arbitrarily small nonzero input eigenvalues. At \(r=1\),
  the input is pure and coherent information is exactly zero.

This certificate is stronger than the separate four-qubit tilted zero
proof. Both one-block proofs remain valid. Neither can be tensorized
over arbitrary entangled inputs without an additional theorem.

The subsequently added correlation corollary also passes review. On
\(K_4^{\otimes\ell}\), let \(\mathfrak T_X\) be output/input total
correlation. Exact entropy bookkeeping and product-channel data
processing give

\[
I_c\le-\frac1{50}\sum_iS(\rho_i)
+\mathfrak T_E-\mathfrak T_B,
\quad
T_2\le-\frac{26}{25}\sum_iS(\rho_i)+3\mathfrak T_A.
\]

Thus positive \(T_2\) requires
\(\mathfrak T_A>(26/75)\sum_iS(\rho_i)\). This is a necessary
correlation condition for the product-four-qubit-singlet subspace, not a
statement about the whole singlet cone at arbitrary physical length.

