# A square-root-scale quantitative singlet normal form

All logarithms in entropies are base two. The physical channel is
\(N=\mathcal D_{1/5}\), in the total-Pauli-error convention. Write
\(f_n(\rho)=I_c(\rho,N^{\otimes n})\),
\(\delta_n=S(\rho)-f_n\), and
\(T_{n,\lambda}=\lambda f_n-(\lambda-1)S\), for a fixed finite
\(\lambda\ge1\). Let \(a_{n,\lambda}\) be its maximum over the complete
physical singlet subspace. Mixed multiplicity inputs are unrestricted.

## Finite-block theorem

Let \(n\ge2\) be even, choose integers \(1\le r\le n/2\) and
\(0\le J\le n/2\), and put

\[
 u=\max\{1,\lceil\log_4 n\rceil\},\quad
 K_n=\binom{n+3}{3},\quad L_n=n/2+1.
\]

Define the rational spin-tail upper bound

\[
 w_{n,r,J}=\begin{cases}
 0,&J=n/2,\\
 \displaystyle\min\left\{1,
 {3(2r+1)\over2}\,{(2r-1)!!(n/4)^r\over(J+1)^{2r}}\right\},&J<n/2.
 \end{cases}
\]

For every physical input \(\rho\) on \(n\) qubits, there exist
\(0\le j\le J\) and an input \(\widehat\rho\) on \(N'=n+2j\)
physical qubits supported in total spin zero, such that

\[
 \boxed{T_{N',\lambda}(\widehat\rho)\ge T_{n,\lambda}(\rho)
   -E_{n,\lambda}(r,J),}\tag{1}
\]

where the fully explicit error is

\[
 E_{n,\lambda}(r,J)=
 (2\lambda-1)[4ru+\log K_n]+\log L_n
       +n w_{n,r,J}+2\lambda J.\tag{2}
\]

Take

\[
 r=\min\{n/2,\lceil\log_2(n+1)\rceil\},\qquad
 J=\min\{n/2,\lceil\sqrt{nr}\rceil\}.
\tag{3}
\]

Then \(N'=n+O(\sqrt{n\log n})\) and

\[
 E_{n,\lambda}=O_\lambda(\sqrt{n\log n}+\log^2 n).
\tag{4}
\]

The constants and error for every finite \(n\) are given by (2), not
hidden in (4). At \(\lambda=1\) this improves the previous
\(O(n^{2/3}+\log n)\) coherent-information normal-form cost. At any
fixed finite \(\lambda\) it provides the same improvement for the
leakage-penalized objective. It is a comparison of two finite-block
optimization problems at slightly different physical lengths, not a
bound on \(nQ(N)-a_{n,\lambda}\).

## Proof

### 1. Covariant orbit mixing

For an ensemble of input unitaries under which the channel and its
complement are covariant, let \(\chi_A,\chi_B,\chi_E\) be the input,
receiver and environment Holevo quantities. Every ensemble letter has
the same entropy and coherent information. The exact identity is

\[
 \Delta T_\lambda=\lambda\chi_B-\lambda\chi_E
                    -(\lambda-1)\chi_A.
\]

Data processing gives \(0\le\chi_B,\chi_E\le\chi_A\), and hence

\[
 \Delta T_\lambda\ge-(2\lambda-1)\chi_A.\tag{5}
\]

A \(2r\)-wise independent Pauli mask can be realized by evaluating a
uniform degree-\((2r-1)\) polynomial over \(\mathbb F_{4^u}\) at
\(n\) distinct field elements and applying the surjective field trace
to \(\mathbb F_4\). Its seed has \(4ru\) bits. The resulting state
has every marginal on at most \(2r\) physical sites maximally mixed.
The Vandermonde determinant proves exact independence; no approximate
design is used. Equation (5) bounds its loss by
\((2\lambda-1)4ru\).

Next apply the collective \(SU(2)\) twirl. Its input Kraus rank is
\(K_n=\sum_j(2j+1)^2=\binom{n+3}{3}\); thus its input entropy gain
is at most \(\log K_n\). The same Holevo argument (5) bounds the
additional loss by \((2\lambda-1)\log K_n\). Collective rotations
preserve the locally maximally mixed marginals. Denote the resulting
invariant state by \(\sigma\).

### 2. Exact moments and a high-spin tail

Set \(J_z=\frac12\sum_iZ_i\). Every monomial in \(J_z^{2r}\) is
supported on at most \(2r\) sites, so

\[
 \operatorname{Tr}\sigma J_z^{2r}
 =2^{-n}\operatorname{Tr}J_z^{2r}
 \le(2r-1)!!(n/4)^r.\tag{6}
\]

The inequality follows by comparison with independent centered Gaussian
variables of variance \(1/4\). In the expansion, all terms with an odd
site multiplicity vanish; for each even multiplicity \(2s\), the
Rademacher moment \(1\) is at most the Gaussian moment \((2s-1)!!\).
All coefficients are nonnegative, and the sum of the Gaussians has
variance \(n/4\).

Since \(n\) is even, every spin \(j\) is an integer. In its invariant
state, for \(j\ge1\),

\[
 {1\over2j+1}\sum_{m=-j}^{j}m^{2r}
 \ge {2j^{2r+1}\over(2j+1)(2r+1)}
 \ge {2j^{2r}\over3(2r+1)}.\tag{7}
\]

The first inequality uses \(\sum_{m=1}^jm^{2r}\ge
\int_0^j x^{2r}\,dx\). Write
\(\sigma=\bigoplus_jp_j\pi_{V_j}\otimes\tau_j\). Equations
(6)--(7) show \(\sum_{j>J}p_j\le w_{n,r,J}\). If \(J=n/2\), the
tail is exactly empty.

For (3), in the nonempty-tail case,

\[
 w_{n,r,J}\le{3(2r+1)\over2}
       \left({nr\over2(J+1)^2}\right)^r
 \le {3(2r+1)\over2}\,2^{-r}.
\tag{8}
\]

For all sufficiently large even \(n\), \(r=\lceil\log_2(n+1)\rceil\),
so \(nw_{n,r,J}=O(\log n)\). Together with the \(4ru=O(\log^2 n)\)
seed this proves the announced scaling.

### 3. Sector selection and physical completion

For the orthogonal input-sector mixture, the entropy and Holevo
identities give

\[
 T_{n,\lambda}(\sigma)
 \le\sum_jp_jT_{n,\lambda}(\pi_{V_j}\otimes\tau_j)+H(p).
\tag{9}
\]

The coefficient of \(H(p)\) is one, independent of \(\lambda\).
The maximum over low sectors is nonnegative: \(j=0\) includes a pure
physical singlet input with \(T=0\). Also every sector has
\(T\le I_c\le n\). Hence (9) is at most the low-sector maximum plus
\(nw_{n,r,J}+\log L_n\). There is a \(j\le J\) with value at least
\(T(\rho)\) minus the first three terms in (2).

Append \(2j\) physical qubits in their symmetric spin-\(j\) space,
and replace the old carrier \(\pi_{V_j}\) by its pure spin-zero
purification with that space. Keep the full, arbitrary mixed
\(\tau_j\). The old marginal is unchanged, the new physical input is
a total singlet, its input entropy falls by \(\log(2j+1)\), and the
coherent information falls by at most \(2j\). Therefore

\[
 T_{n+2j,\lambda}(\widehat\rho)
 \ge T_{n,\lambda}(\pi_{V_j}\otimes\tau_j)
       -2\lambda j+(\lambda-1)\log(2j+1).
\tag{10}
\]

Discard the nonnegative logarithm and use \(j\le J\), proving (1).

## Consequence and remaining scope

If \(A_{n,\lambda}\) is the maximum over all physical inputs, then

\[
 A_{n,\lambda}\le
       \max_{0\le j\le J}a_{n+2j,\lambda}+E_{n,\lambda}(r,J).
\tag{11}
\]

This supplies an explicit improvement to the function--representation--
operator reduction and an error budget for transferring proposed
converses to the full problem. It does not control correlations inside
the exponential-dimensional multiplicity states \(\tau_j\), establish
an effective capacity convergence modulus, or supply a tighter numerical
capacity upper bound.

The Gaussian comparison in (6) controls a spin tail. It is not Gaussian
extremality for coherent information: all high-order logical operators
remain in \(\tau_j\). No claim that a one-mode CV input captures a
positive extensive rate follows.

## Reproduction

`certify_moment_normal_form.py` uses exact integer/Fraction arithmetic to
check the moment comparison, the spin-trace identity, the finite-spin
integral inequality, the chosen integer cutoffs, and the stated rational
tail bounds. The all-block theorem follows from (5)--(10); the finite
checks validate its formulas and implementation, not an extrapolation.
