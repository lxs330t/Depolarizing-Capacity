# Actual shell multipliers: a nontrivial logical high-weight check

Status: exact finite-dimensional calculation and scope check. It does not contradict the uniform entropy transport theorem and does not prove a leakage bound.

For the uniform weight-k Pauli channel on n qubits, every physical Pauli observable R of weight r is an eigenoperator with multiplier
\[
\lambda_{n,k}(r)=\frac1{\binom nk}\sum_j(-1/3)^j\binom rj\binom{n-r}{k-j}.
\]
The intersection j of the random error support with the observable support is hypergeometric; at each intersection, the average conjugation sign of the three nonidentity errors is -1/3. This proves the formula directly.

For r=n one gets \(\lambda_{n,k}(n)=(-1/3)^k\). On the complete singlet, however, \(Z^{\otimes n}=(-1)^{n/2}I\), so this observable alone carries no logical information. It excludes a coefficientwise physical multiplier domination, but by itself says nothing about nontrivial logical leakage.

There is a nontrivial version at r=n-2. Let
\[
R=Z^{\otimes n}Z_iZ_j,
\]
which is identity on i,j and Z elsewhere. A collective rotation average on the singlet gives
\[
V_n^\dagger Z_iZ_jV_n
=\frac13 V_n^\dagger(\sigma_i\cdot\sigma_j)V_n.
\]
The pair-spin-zero and pair-spin-one sectors have eigenvalues -1 and +1/3. Both occur inside a global singlet for every even n>=4: couple the chosen pair of spin j=0 or1 to the same spin in the remaining n-2 positions. Therefore this compression is not scalar, and
\[
V_n^\dagger R V_n=(-1)^{n/2}V_n^\dagger Z_iZ_jV_n
\]
is a genuinely nontrivial logical operator. Its high *physical* Pauli weight is aliased to a two-site logical compression; no independent high-order logical sector is claimed.

Count how many of the k errors fall on the two identity positions of R. If that count is l=0,1,2, the multiplier is
\[
\begin{aligned}
\lambda_{n,k}(n-2)
&=(-1/3)^k\sum_{l=0}^2(-3)^l
\frac{\binom2l\binom{n-2}{k-l}}{\binom nk}\\
&=(-1/3)^k
\frac{(n-k)(n-k-1)-6k(n-k)+9k(k-1)}{n(n-1)}\\
&=\boxed{(-1/3)^k\frac{(n-4k)^2-n-8k}{n(n-1)}}.
\end{aligned}
\]
For 10 dividing n, the central k=n/5 is even and
\[
\lambda_{n,n/5}(n-2)=3^{-n/5}\frac{n-65}{25(n-1)}.
\]
The actual canonical multiplier is \(\eta^{n-2}\), \(\eta=11/15\). Their absolute ratio is
\[
\frac{|\lambda_{n,n/5}(n-2)|}{\eta^{n-2}}
=\eta^2\frac{n-65}{25(n-1)}
\left(\frac{15}{11\,3^{1/5}}\right)^n.
\]
For n>=130 the prefactor outside the exponential is at least \(\eta^2/50\), while \(15^5>3\cdot11^5\) proves that the exponential base exceeds one. Thus no n-independent constant can give the pointwise inequality \(|\lambda_{n,k_0}(r)|\le C\eta^r\) for all physical Pauli weights, even when restricted to observables with nontrivial singlet compression.

Both absolute coefficients still decay exponentially. This calculation does not invalidate the O(sqrt n) all-input entropy comparison, does not establish a diamond-norm separation, and does not identify the multiplicity entropy needed for H. It specifically rules out importing the canonical eigenvalue envelope term by term into the central shell.

The strict script `certify_high_weight_multiplier.py` checks the closed formula at every n=2,...,128 and every k, plus the exact central ratios at multiples of ten and the two four-site singlet expectations.
