# Independent audit of leakage-controlled singlet normal forms

Status: PASS as capacity-equivalent structural statements. No new
converse or numerical endpoint is proved. Fix the depolarizing channel N,
and let

    J(rho)=Ic(rho,N^n),
    delta(rho)=S(rho)-J(rho)=I(R:E^n)>=0,                         (1)

where R purifies rho.

## 1. High coherent information and small leakage can be selected together

The maximally mixed input of a reliable isometric rate-r code has
S(rho)=nr+o(n), J(rho)=nr-o(n), hence delta=o(n). Apply the low-seed
pairwise Pauli mask and collective SU(2) twirl. Input entropy increases
by at most d_n=O(log n), and Ic changes by at most d_n, so

    delta(twirled rho)<=delta(rho)+2d_n=o(n).                     (2)

For its sector decomposition rho_bar=directsum_j p_j rho_j,

    delta(rho_bar)
       =sum_j p_j delta(rho_j)+H(p)-chi(j:B)+chi(j:E)
       >=sum_j p_j delta(rho_j).                               (3)

Choose epsilon_n->0 sufficiently slowly that
delta(rho_bar)/(epsilon_n n)->0. By (3), the weight of sectors with
delta(rho_j)>epsilon_n n tends to zero. The weight of j>n^(2/3) also
tends to zero by pairwise flatness. Remove their union, of weight w=o(1).
For the remaining sectors, J_j is between -n and n. If M_good is their
largest Ic, the sector-mixture identity safely gives

    J(rho_bar)<=M_good+2wn+H(p).

Thus one COMMON sector has simultaneously

    j<=n^(2/3), delta_j=o(n), J_j>=nr-o(n).                      (4)

There is no independent selection of one sector for entropy and another
for Ic. The factor two in the discarded-weight estimate avoids an
unjustified sign assumption about M_good.

Complete that sector to a physical singlet using b=2j extra qubits. Its
input entropy drops exactly log(2j+1); Ic drops by at most 2j. Therefore

    delta_new<=delta_j+2j-log(2j+1)=o(n).                         (5)

Length changes by o(n), so both Ic density and zero leakage DENSITY are
preserved. Equation (5) does not imply that a single transformed block
has entanglement fidelity tending to one: an o(n) total leakage can still
diverge. Outer coding / a separate recovery theorem is needed for an
operational block-fidelity conclusion.

## 2. A family of genuinely quantum coding objectives

For EVERY FIXED lambda>=1 define

    T_lambda(rho)=S(rho)-lambda delta(rho)
       =J(rho)-(lambda-1)delta(rho).                            (6)

It is at most J on every input. For the singlet sequence in (4)--(5)
obtained from capacity-approaching reliable codes, T_lambda/n tends to Q.
The maximum of T_lambda over even-length singlet inputs is nonnegative
(pure inputs give zero) and superadditive: S,J,delta all add on products,
and products of singlets remain singlets. Fekete's lemma therefore proves

    Q(N)=lim_(n even) [max_(tau in M0(n)) T_lambda(tau)]/n
        =sup_(n even) [max_(tau in M0(n)) T_lambda(tau)]/n.         (7)

The common classical code family used against the positive-entropy affine
gap target has S/n->c and J/n->0, so its T_lambda density tends to
-(lambda-1)c<=0. This is a statement about THAT FAMILY and asymptotic
density, not a proof that every classical input has finite-block T<=0.

Equation (7) avoids imposing complete RE order or a private-information
upper bound. It is a global reformulation of the quantum objective. It
does not supply an independent proof of its required all-input operator
inequality, or show such an inequality efficiently certifiable.

There is also a direct functional reduction. For a sector mixture,

    T_lambda(mixture)
       =sum_j p_j T_lambda(rho_j)
          +lambda(chi_B-chi_E)-(lambda-1)H(p)
       <=sum_j p_j T_lambda(rho_j)+H(p).

The flag penalty is independent of lambda. The low-spin tail argument
applies to T_lambda<=J<=n; a low-spin maximum is nonnegative because a
pure j=0 input gives zero at even n. Singlet completion obeys

    T_lambda(new)>=T_lambda(old)-2lambda j
                                  +(lambda-1)log(2j+1).

Mask/twirl cost O(lambda log n). These give an o(n) reduction for fixed
lambda without separately selecting low leakage. Both derivations agree.

## 3. Fixed lambda is essential; the two limits do not commute

For the present N, write t=4/15. The product channel contains the positive
mixture term t^n R_n, where R_n replaces its whole input by I/2^n. Choose
a Stinespring dilation for this mixture and measure its environment's
branch flag. In the replacement branch, the complementary output retains
the entire original input (besides a fixed purification of I/2^n).
Data processing and the input-independent flag imply

    delta_n=I(R:E^n)>=2t^n S(rho).                              (8)

Thus, for any fixed finite block n,

    lambda>=1/(2t^n)  ==>  T_lambda(rho)<=0 for all rho,

and its maximum is exactly zero. The same holds after the exact singlet
embedding/compression, which preserves Ic and input entropy. Nevertheless
for ANY FIXED finite lambda, (7) and the independently certified Q(N)>0
force a positive T_lambda at some sufficiently large blocks.

One must not interchange lambda->infinity and n->infinity, promote a
small-block zero to tensorization, or allow lambda_n to grow while using
delta_n=o(n) without a new quantitative estimate. The exponential factor
in (8) also explains why finite-block strict leakage is compatible with
vanishing leakage density along good codes.

