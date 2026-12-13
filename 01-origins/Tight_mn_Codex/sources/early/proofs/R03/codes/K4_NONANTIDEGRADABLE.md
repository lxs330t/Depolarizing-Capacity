# A strict base-case obstruction: the four-qubit singlet channel is not antidegradable

At total Pauli error \(q=1/5\), the exact total-spin-zero input
multiplicity channel \(K_4\) is a channel from one logical qubit to a
six-dimensional compressed Bob output. It is **not antidegradable**.
This is proved by a frozen rational separating witness for symmetric
output extensions. The result does not prove that \(K_4\) has positive
quantum capacity or positive one-shot coherent information.

## 1. Exact physical channel and compression

Put \(|s\rangle=(|01\rangle-|10\rangle)/\sqrt2\). Define integer vectors
\(w_1,w_2\in\mathbb R^{16}\) as follows: \(w_1=2|s\rangle_{12}|s\rangle_{34}\),
\(v=2|s\rangle_{13}|s\rangle_{24}\), and choose the sign of \(v\) so that
\(\langle w_1,v\rangle=2\); then \(w_2=2v-w_1\). Their squared norms
are 4 and 12, and their inner product is zero. The encoding isometry is

\[
W_0=\bigl[w_1/2,\ w_2/(2\sqrt3)\bigr].
\]

The two-dimensional range is precisely the total-spin-zero space of four
physical qubits. Hence every operator \(W_0XW_0^\dagger\), including the
off-diagonal logical operators, is invariant under collective SU(2).
The local depolarizing channel is covariant, so its output has the form

\[
N^{\otimes4}(W_0XW_0^\dagger)
=\bigoplus_{j=0,1,2}\frac{I_{2j+1}}{2j+1}\otimes K_{4,j}(X).
\]

The output multiplicities are \((m_0,m_1,m_2)=(2,3,1)\), and
\(K_4=\bigoplus_jK_{4,j}\) is CPTP with output dimension six. Discarding
the irrelevant spin representation compresses the physical output; it can
be reconstructed exactly by tensoring each sector with \(I_{2j+1}/(2j+1)\).

For concrete highest-weight coordinates, take \(U_0=W_0\). In the
weight-one computational basis with indices \((1,2,4,8)\), let \(U_1\)
have columns

\[
(1,-1,0,0)/\sqrt2,\quad
(1,1,-2,0)/\sqrt6,\quad
(1,1,1,-3)/\sqrt{12}.
\]

Take \(U_2=|0000\rangle\). Then

\[
K_{4,j}(X)=(2j+1)U_j^\dagger
N^{\otimes4}(W_0XW_0^\dagger)U_j.                          \tag{1}
\]

Let \(J_j\) be the unnormalized Choi block of (1), with reference index
ordered before its multiplicity index. Thus \(\sum_j\operatorname{Tr}J_j=2\).
Every entry is an explicit integer divided by
\(15^4\sqrt{d_ad_bd_ud_v}\), with
\(d_a\in\{4,12\}\), \(d_u\in\{4,12\}\), \(\{2,6,12\}\), or \(\{1\}\).

## 2. Dual criterion excluding every symmetric output extension

If \(K_4\) were antidegradable, apply its antidegrading map to a Choi
purification. This produces an output extension with both reference--Bob
marginals equal to \(J=\bigoplus_jJ_j\). Average under exchange of the
two Bob systems and dephase their classical spin labels. The extension
then has PSD blocks \(X_{jk}\) on
\(\mathbb C^2_A\otimes\mathbb C^{m_j}\otimes\mathbb C^{m_k}\), satisfying

\[
J_j=\sum_k\operatorname{Tr}_{M_k}X_{jk},\qquad
X_{kj}=S_{jk}X_{jk}S_{jk}^\dagger.
\]

For \(j=k\), \(X_{jj}\) commutes with the two-copy swap.
For real symmetric witnesses \(Y_j\) define, with the reference ordering
retained,

\[
L_{jk}=Y_j\otimes I_{M_k}
+S_{jk}^\dagger(Y_k\otimes I_{M_j})S_{jk}\quad(j<k),
\]

\[
L_{jj}=\tfrac12\left[Y_j\otimes I_{M_j}
+S_{jj}(Y_j\otimes I_{M_j})S_{jj}\right].
\]

If every \(L_{jk}\) is PSD, any such extension must obey

\[
\sum_j\operatorname{Tr}(Y_jJ_j)
=\sum_{j\le k}\operatorname{Tr}(L_{jk}X_{jk})\ge0.           \tag{2}
\]

The frozen witness violates (2).

## 3. Exact certificate

`k4_nonantidegradable_witness.json` specifies all entries of three
matrices \(Y_j\) as signed integers with common denominator \(2^{40}\).
They were discovered by an SDP, rounded, and shifted by \(2^{-20}I\).
Neither the numerical optimizer nor its feasibility estimate is a proof
step.

Run

```
python research_round3/codes/certify_k4_nonantidegradable.py
```

The verifier uses the Python standard library only. It checks:

1. Each frozen \(Y_j\) has the prescribed exact dimension and symmetry.
2. All six lifted matrices \(L_{jk}\) are strictly positive definite.
   Their dimensions are 8, 12, 4, 18, 6, and 2. Fraction-free Bareiss
   elimination verifies every leading principal minor is strictly
   positive, so Sylvester's criterion applies exactly.
3. Formula (1) is evaluated using the integer depolarizing kernel. Every
   reciprocal square root is enclosed with integer-square-root arithmetic
   on a \(2^{-100}\) grid.
4. The Choi pairing obeys

\[
\boxed{
\sum_j\operatorname{Tr}(Y_jJ_j)
<-\frac{1023}{100000}=-0.01023<0.
}                                                        \tag{3}
\]

The enclosed value is approximately \(-0.010234810799627953\).
The saved certificate records all positive-minor checks and the exact
rational endpoint enclosure. Complex symmetric extensions are also
excluded: real PSD witnesses pair nonnegatively with every complex PSD
extension, so no restriction to real extensions enters (2).

## 4. Research consequence and limits

The first nontrivial total-spin-zero multiplicity channel already lies
outside the antidegradable cone at \(q=1/5\). Thus a proposed induction
based on all small singlet/fusion channels being antidegradable fails at
four physical qubits. Nonantidegradability cannot replace a capacity
proof: zero-capacity nonantidegradable channels exist, and this witness
neither certifies a positive rate nor improves the known global bounds.

For numerical discovery calibration only, both CLARABEL and SCS gave a
negative optimal symmetric-extension eigenvalue margin near
\(-0.0017061197\) at \(q=1/5\). At the antidegradable depolarizing point
\(q=1/4\), the same implementation gave a positive feasible margin.
Those tests motivated the frozen dual witness; the exact verifier above
is independent of their correctness.

## 5. An exact small-instrument dictionary

The channel can be expressed without the 16-dimensional physical output.
In another fixed orthonormal basis of the spin-one multiplicity output,

\[
\boxed{K_4=K_0\oplus K_1\oplus K_2,}                       \tag{4}
\]

where all three maps are trace-nonincreasing, with input-independent
branch probabilities

\[
(p_0,p_1,p_2)=\frac1{50625}(22285,24960,3380).
\]

The qubit branch is

\[
K_0(\rho)=\frac{21029\rho+580X\rho X+96Y\rho Y+580Z\rho Z}{50625}.
                                                               \tag{5}
\]

The spin-one branch is a classical three-outcome measurement,

\[
K_1(\rho)=\operatorname{diag}\{\operatorname{Tr}(E_i\rho)\}_{i=0}^2,
\quad
E_i=\frac{8320I+6292\,n_i\cdot\sigma}{50625},
\]

with

\[
n_0=(0,0,-1),\qquad n_1=(-\sqrt3/2,0,1/2),\qquad
n_2=(\sqrt3/2,0,1/2).
\]

Conditioned on this branch its trine sharpness is \(121/160\).
The scalar branch is \(K_2(\rho)=3380\operatorname{Tr}(\rho)/50625\).

To verify (4)--(5), use the spin-one highest-weight columns

\[
(1,1,-1,-1)/2,\quad(1,-1,1,-1)/2,\quad(1,-1,-1,1)/2
\]

in the same weight-one computational ordering \((1,2,4,8)\). These are
the three nontrivial character vectors of the Klein four subgroup. The
integer channel kernel makes every off-diagonal output matrix element
in this basis exactly zero. The verifier
`certify_k4_instrument.py` checks all 56 matrix elements for all four
logical matrix units in the exact field \(\mathbb Q(\sqrt3)\).

This gives a short exact coherent-information formula. Write
\(P=K_0/p_0\), \(t_i=\operatorname{Tr}(E_i\rho)\), and
\(\rho_i=\sqrt{E_i}\rho\sqrt{E_i}/t_i\). Then

\[
I_c(\rho,K_4)
=p_0 I_c(\rho,P)-\sum_i t_i S(\rho_i)-p_2S(\rho).           \tag{6}
\]

The conditional reference state in a purification has the same nonzero
spectrum as \(\rho_i\). Formula (6) follows because each classical spin
label is also present in the complementary output, so its entropy cancels.

An unrestricted three-parameter Bloch-vector numerical search found no
positive value. Differential evolution and radius/angle grids approached
the exact pure-state value zero; the largest floating value was
\(4.4\times10^{-15}\), consistent with rounding. The best sampled values
at radii 0.5, 0.9, 0.99 and 0.99999 were approximately
\(-0.05408,-0.02957,-0.007354,-2.2623\times10^{-5}\), respectively.
This is recorded in `k4_Ic_scan.json` and is **not** a proof that
\(C_1(K_4)=0\). In particular, the nonantidegradability certificate and
this numerical observation must not be combined into an unproved
capacity claim.
