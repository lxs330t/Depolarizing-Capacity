# The full-fusion spin-1 branch has private information and is not antidegradable

Status: strict finite-ensemble certificate, independently proof-audited.
All objects are for the normalized spin-1 multiplicity branch of COMPLETE
`K8`. These conclusions do not prove positive unassisted quantum capacity of
that branch or of `K8`; they do not falsify the all-block hypothesis H.

## 1. The precise channel and witness states

Let `F1` denote the unnormalized full-fusion spin-1 multiplicity receiver map
of the fusion workstream. Its input dimension is 14, output dimension is 28,
and its input-independent trace is
\[
 p_1={150583472\over284765625}.
\]
Define the genuine trace-preserving channel
\[
 L_1=F_1/p_1.
\]
Every coherent input matrix unit between the 4+9+1 fusion summands is retained.
For any density matrix `rho`,
\[
 I_c(\rho,L_1)=S(L_1(\rho))-S((\operatorname{id}_R\otimes L_1)(\psi_\rho)).
                                                               \tag{1}
\]
Here `psi_rho` is any purification of `rho`, so the second entropy is that of
a genuine complementary channel, with no artificial environment assignment.

Two exact orthonormal singlet vectors `u,v` are specified over Q(i) in
`j1_nonconvex_input.json`. The supplied coordinates are relative to the integer
noncrossing link basis `B0=link_basis(8,0)`. If `C` is its 14-by-2 coordinate
matrix and `G0=B0^T B0`, the certificate checks exactly
\[
 C^\dagger G_0 C=I_2.                                         \tag{2}
\]
Thus the physical vectors are `u=B0 C[:,0]`, `v=B0 C[:,1]`. Define
\[
 \rho_p=(1-p)|u\rangle\langle u|+p|v\rangle\langle v|,
 \quad p\in\{9/25,1/2,16/25\}.
\]
In particular `rho_(1/2)=(rho_(9/25)+rho_(16/25))/2` exactly.
The input vectors have nonzero coherence between fusion sectors; the
certificate does not pinch or measure these sectors.

## 2. Exact numerical intervals and non-antidegradability

`certify_j1_nonconvex.py` proves the following outward intervals, using only
integer/rational arithmetic after the eigensystem proposals:
\[
 \begin{split}
 I_c(\rho_{9/25},L_1)&\in[-.021233211535,-.021233098406],\\
 I_c(\rho_{1/2},L_1)&\in[-.019380435124,-.019380320465],\\
 I_c(\rho_{16/25},L_1)&\in[-.022098207790,-.022098094971].
 \end{split}                                                  \tag{3}
\]
The complete JSON retains tighter bounds. Most importantly,
\[
 \boxed{\delta:=I_c(\rho_{1/2},L_1)
  -\tfrac12I_c(\rho_{9/25},L_1)
  -\tfrac12I_c(\rho_{16/25},L_1)
  \in[.002285161565472089,.002285389197120493].}                 \tag{4}
\]
Every interval in (3) is negative. The new witness is nonconvexity, not
positive ordinary coherent information.

For any channel `L` and ensemble `r_x,rho_x`, put
`rho_bar=sum r_x rho_x`. Directly from the entropy definition,
\[
 I_c(\bar\rho,L)-\sum_xr_x I_c(\rho_x,L)=\chi(X:B)-\chi(X:E),    \tag{5}
\]
where `E` is a genuine complement. If `L` is antidegradable, there is a CPTP
map `D` such that `L=D composed L^c`. Holevo data processing then gives
`chi(X:B)<=chi(X:E)` for EVERY mixed ensemble, so (5) is nonpositive.
Thus antidegradable channels have convex coherent information. Equation (4)
strictly contradicts this necessary condition:
\[
 \boxed{L_1\text{ is not antidegradable}.}                     \tag{6}
\]
Consequently a proof that replaces every nonzero-spin full-K8 branch by an
antidegradable branch cannot apply as
stated. This does not rule out a different comparison with an additional
quantum component. It also does not by itself prove the full flagged `K8`
non-antidegradable: a degrading map for that complete channel could mix its
input-independent output branch flags.

## 3. A certified binary private-information advantage

For the binary ensemble
\[
 \mathcal E=\{(1/2,\rho_{9/25}),(1/2,\rho_{16/25})\},
\]
(5) identifies exactly the same number as its private information:
\[
 \boxed{\chi(X:B)-\chi(X:E)=\delta>.00228516\text{ bits}.}       \tag{7}
\]
Thus the normalized spin-1 branch has positive one-shot private information.
This concerns the legitimate standalone CPTP branch `L1`; it is not an
achievable rate obtained by conditioning away all other physical branches.
In particular the original single-way LOCC rate is unchanged by this result.

## 4. Explicit conversion into erasure-assisted coherent information

The private-information mechanism is related to Smith--Yard, *Quantum
communication with zero-capacity channels*, Science 321, 1812--1815 (2008),
arXiv:0807.4935, DOI 10.1126/science.1162242. To make every dimensional and
normalization condition explicit, the complete construction needed here is
derived below.

Let `C` be a four-dimensional input with basis
`|0,0>,|0,1>,|1,0>,|1,1>`. Define orthogonal purifications
\[
 |\psi_0\rangle_{AC}={4\over5}|u\rangle|0,0\rangle
                         +{3\over5}|v\rangle|0,1\rangle,
\]
\[
 |\psi_1\rangle_{AC}={3\over5}|u\rangle|1,0\rangle
                         +{4\over5}|v\rangle|1,1\rangle,
 \qquad\Omega_{AC}=\tfrac12\psi_0+\tfrac12\psi_1,              \tag{8}
\]
where pure vectors without kets on the last line denote their projectors.
The A marginals are exactly the two states in `E`, and `S(Omega)=1`.
Pass `A` through `L1` and `C` through the 50% erasure channel `E_(1/2,4)`.
Both Bob and environment know the erasure flag. When C is transmitted, its
orthogonal x supports imply
\[
 S(BC)=1+\tfrac12S(E_0)+\tfrac12S(E_1),\qquad S(E)=S(\bar E),
\]
so
\[
 I_c^{\rm transmitted}=1-\chi(X:E).
\]
When C is erased, Bob receives `B_bar`, while the environment receives C:
\[
 S(EC)=1+\tfrac12S(B_0)+\tfrac12S(B_1),
\]
so
\[
 I_c^{\rm erased}=\chi(X:B)-1.
\]
Averaging the two equally likely branches yields the exact identity
\[
 \boxed{I_c(\Omega,L_1\otimes E_{1/2,4})=\delta/2
 >.001142580782736044\text{ bits}.}                            \tag{9}
\]
This is a positive coherent-information witness for the AUXILIARY product
channel with an externally supplied four-dimensional 50% erasure channel.
The erasure channel alone has zero quantum capacity. We have not proved that
`Q(L1)=0`, so (9) is not claimed as a pair of two zero-capacity channels
(superactivation). No such external channel is present in the original LOCC
resource model, and (9) is not a lower bound on the original rate.

## 5. How the strict entropy certificate works

The exact integer link kernel is contracted with the rational coordinates in
(2). For `j=1`, the physical highest-weight computational support has dimension
56; the normalized Bob matrix has rank 28. Keeping a two-dimensional reference
produces a 112-by-112 matrix of rank 56. All six matrices for the three inputs
are exactly rational complex density matrices. The endpoint purification
weights are `(4/5,3/5)` and `(3/5,4/5)`; at the midpoint their products are
all `1/2`. Thus no square-root approximation enters their exact construction.

For each matrix `A`, a floating diagonalizer proposes a matrix `U0` and
nonnegative diagonal `D`. Their entries are rounded to exact rational numbers;
`Tr D=1` is enforced exactly. Define rationally bounded Frobenius errors
\[
 r\ge\|A-U_0DU_0^\dagger\|_F,\qquad
 \eta\ge\|U_0^\dagger U_0-I\|_F,\quad\eta<1/2.
\]
The polar factor `U` of `U0` is exactly unitary and satisfies
\[
 \|U-U_0\|_F^2
 =\sum_i(\sigma_i-1)^2
 \le\sum_i(\sigma_i^2-1)^2\le\eta^2.
\]
Since `||D||op<=1` and `||U0||op<=sqrt(1+eta)<2`,
\[
 \|A-UDU^\dagger\|_F\le r+3\eta,
 \qquad\tfrac12\|A-UDU^\dagger\|_1
 \le\tfrac12\sqrt n(r+3\eta)=:\varepsilon.
\]
An integer upper bound on `sqrt n` is used in the code. The resulting
trace-distance bounds are below `1.1e-9`. Entropy continuity gives
\[
 |S(A)-S(D)|\le\varepsilon\log_2(n-1)+h_2(\varepsilon),         \tag{10}
\]
which contributes at most `4.2e-8` bits per matrix. Every logarithm in
`S(D)`, `h2(epsilon)` and (10) is bounded with the exact Fraction atanh
series and rigorous remainder described in `MAXMIXED_EXACT_ENTROPY.md`.
The positive gap in (4) exceeds all combined errors by more than four orders
of magnitude. Thus the floating eigensystems are proposals only; the final
sign is independently certified.

## 6. A quantitative restriction on physical Q/C/E enhancements

The same witness does more than exclude zero quantum weight. Suppose a channel
`F` on the same input is an input-independent flagged direct sum of:

- identity transmission with probability `q`;
- genuinely self-complementary channels with total probability `c`;
- a replacement receiver with probability `e`, where `q+c+e=1`;

and suppose the actual branch is a physical receiver postprocessing
`L1=T composed F`. For any input ensemble, the private information of `F` is
exactly
\[
 \chi_F(X:B)-\chi_F(X:E)=(q-e)\chi(X:A).                       \tag{11}
\]
This follows branchwise: identity has constant complement, replacement has
identity complement (up to fixed ancillas), and self-complementary branches
have equal receiver/environment Holevo information. The flag entropy cancels
because its probabilities are input-independent.

A receiver postprocessing cannot increase private information. Indeed, dilate
`T:B->B'F'`; Bob's Holevo information decreases under the partial trace to
`B'`, while the actual environment now contains the original `E` and `F'`,
whose Holevo information is at least that of `E`. Thus (7),(11) imply
\[
 (q-e)\chi(X:A)\ge\delta.
\]
Our two endpoint states commute on the orthonormal span of `u,v`, and hence
\[
 \chi(X:A)=1-h_2(9/25)=.0573168107445077\ldots.
\]
The strict certificate also verifies the resulting necessary inequality
\[
 \boxed{q-e>.0398,\qquad
 q-e\ge .039868958788692881\ldots\ \text{(certified lower bound)}.} \tag{12}
\]
The decimal on the right is rounded down from the certified ratio of the
private-information lower endpoint to the input-Holevo upper endpoint.
This statement requires a PHYSICAL receiver enhancement, or another comparison
proved to dominate private information for mixed ensembles. A mere pointwise
coherent-information upper bound does not automatically satisfy that condition.

This lower bound does not itself rule out a refined Q/C/E comparison. For
orientation only, if full-K8 spin0 is wholly quantum, spin2/3 wholly
self-complementary-enhanced, spin4 wholly erased, and spin1 has no extra erasure,
then the two-use random-walk criterion permits a spin1 quantum fraction below
approximately `.14032359`. Equation (12) leaves a nonempty possible interval.
Finding a valid enhancement in that interval, or proving none exists, is a
precise new target suggested by this obstruction. The numerical threshold is
not a proof of existence of any such enhancement.
