# Independent cross-audit by the fusion workstream

This is a mathematical cross-check, not an additional numerical witness.

## Root square-root singlet normal form: PASS

I independently read `../root/IMPROVED_SINGLET_NORMAL_FORM.md`, especially
(5)--(10), its finite-field seed count, and its small-size cutoffs.

* A degree-`2r-1` polynomial over `F_(4^u)` has `2r` coefficients, each
  `2u` bits: the seed size is exactly `4ru` bits. Field trace to `F_4`
  is surjective for every extension degree, including even degrees.
  Evaluation on any `2r` distinct points is independent by the square
  Vandermonde matrix, and tracing preserves uniform independence.
* Every term of `J_z^(2r)` has support at most `2r`; the mask therefore
  fixes this moment exactly at its maximally mixed value. The Gaussian
  comparison is coefficientwise valid because odd powers vanish and
  all remaining expansion coefficients are nonnegative.
* For integer `j>=1`,
  `sum_(m=-j)^j m^(2r)/(2j+1) >= 2 j^(2r)/[3(2r+1)]` follows by a
  monotone integral. The rational tail denominator `(J+1)^(2r)` and
  its factor `3(2r+1)/2` are correct.
* `(2r-1)!! <= (2r)^r` gives the advertised tail for
  `J=ceil(sqrt(nr))`. When this would exceed `n/2`, setting `J=n/2`
  makes the tail exactly empty. With `r=ceil(log2(n+1))` otherwise,
  the quantity `n w` is `O(log n)`.
* In the orthogonal-sector mixture, its input Holevo information is
  `H(p)`. Thus
  `lambda chi_B-lambda chi_E-(lambda-1)H(p)<=H(p)` without assuming
  receiver or environment flags. The coefficient is independent of
  `lambda`.
* Appending the physical spin purifier reduces input entropy by
  `log(2j+1)` and loses at most `2j` coherent information. This gives
  exactly the sign and factors in its completion inequality.

The root theorem permits a pure `j=0` fallback if every populated
low-sector component has negative objective; its existence statement
does not require selection of a positively populated component.

## Erasure obstruction to a representation-only logarithmic theorem: PASS

I independently checked the audit workstream's proposed erasure example.
Here is the complete checked chain, so the scope is explicit.

Let a qubit erasure channel erase with probability `p=1/4`, independently
on each physical use. Write `s=S(rho)` and let `R` purify the whole
`n`-qubit input. Let `g(k)` be the average entropy of a uniformly chosen
`k`-site input subset and define

`I_k=s+g(k)-g(n-k)`.

This is the average `I(R:A_S)` at fixed subset size `k`. It is monotone
in `k` by coupling nested random subsets and applying data processing;
`g(k)` itself need not be monotone. Also `I_k+I_(n-k)=2s`.
The entropy gain on adjoining `n-2k` qubits is at most `n-2k`, hence
`I_k >= (s-n+2k)_+` for `k<=n/2`. Monotonicity and the complement
identity give `I_k>=s` for `k>=n/2`.

If `K~Bin(n,1/4)`, the environment leakage is exactly `E I_K`, so

`delta >= E(s-n+2K)_+ - n Pr[K>n/2]`.

Consequently at `lambda=2`,

`T_2 <= n/2 - E|s-n+2K| + 2n Pr[K>n/2]`.

For independent `K'`, symmetrization gives
`E|s-n+2K| >= E|K-K'|`. Direct independent-sum moments are

`E(K-K')^2=3n/8`,
`E(K-K')^4=(27n^2-3n)/64`.

The log-convexity/Holder bound on the first, second and fourth absolute
moments therefore gives

`E|K-K'| >= sqrt[9n^2/(8(9n-1))] > sqrt(n/8)`.

Chernoff's inequality gives
`Pr[K>n/2] <= (sqrt(3)/2)^n`. Thus the all-input upper bound is

`max T_2 <= n/2-sqrt(n/8)+2n(sqrt(3)/2)^n`.

It also applies to singlet inputs. The singlet capacity normal form is
valid for this channel: its physical Pauli and collective SU(2)
covariances hold with the erasure flag in a trivial representation; the
input SU(2) twirl retains the same polynomial Kraus rank; and the
dimension-only extension bound `|Delta Ic|<=b` is channel independent.
The reliable-code leakage argument is likewise unchanged. Hence the
singlet optimized objective has limit `a_n/n -> Q=1/2`.

For completeness the erasure quantum capacity `1/2` follows here from
degradability: Bob's received probability `3/4` can be thinned by a
factor `1/3` to simulate the complement's received probability `1/4`.
Coherent information is then additive, its one-use value is
`(1-2p)S(rho)`, and the usual coherent-information coding theorem gives
the matching lower rate.

The proposed logarithmic dyadic inequality, if it held with one constant
for this channel, would imply by dyadic summation
`nQ-a_n=O(log n)`. The displayed square-root finite-size lower gap
contradicts this. Therefore a theorem based only on the shared input
representation, covariance and singlet normal-form properties is false.
This does not prove or disprove that dyadic inequality for the specific
depolarizing channel `D_(1/5)`.
