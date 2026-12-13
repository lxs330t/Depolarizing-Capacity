# Independent audit of the K4 non-antidegradability certificate

Status: fresh execution PASS and independent mathematical audit PASS.
Certificate files owned by the coding route:

* `research_round3/codes/certify_k4_nonantidegradable.py`
* `research_round3/codes/k4_nonantidegradable_witness.json`
* `research_round3/codes/k4_nonantidegradable_certificate.json`

The result is that the four-physical-qubit spin-zero restricted channel
K4, at q=1/5, is NOT antidegradable. It does not prove positive coherent
information, positive quantum capacity, or an improved numerical rate.

## 1. Physical and compressed channel conventions

The input multiplicity has dimension two. Let w1 be the unnormalized
singlet-pair vector for bonds (01)(23), and v the pair vector for
(02)(13), choosing its sign so <w1,v>=2. Then w2=2v-w1 satisfies

    ||w1||^2=4, ||w2||^2=12, <w1,w2>=0.

Thus the logical basis w1/2,w2/(2 sqrt(3)) is orthonormal and consists of
physical singlets. The output multiplicities for spins 0,1,2 have
dimensions 2,3,1. For spin zero use the same basis. For spin one use the
one-excitation coefficient vectors

    (1,-1,0,0), (1,1,-2,0), (1,1,1,-3),

whose squared norms are 2,6,12. They are pairwise orthogonal, have zero
coefficient sum, and are therefore annihilated by total spin raising.
They form a full highest-weight multiplicity basis. For spin two the
highest-weight vector is |0000>.

For any operator on the singlet logical input, its physical output is
SU(2)-invariant. Its compressed spin-j matrix is therefore (2j+1) times
the highest-weight matrix element. The verifier includes this factor,
and uses the UNNORMALIZED Choi convention Tr J=2.

The independent physical kernel is exact on computational matrix units:
an equal local pair is sent to (13 same + 2 flipped)/15, and a differing
local pair is multiplied by 11/15. The denominator is 15^4. All basis
normalizations enter as reciprocal square roots of positive integers;
integer-square-root intervals rigorously enclose each such factor.

## 2. Why the dual tests cover every symmetric extension

Antidegradability is equivalent to a positive symmetric Choi extension
J_RB1B2 with both RB marginals equal to the channel's J_RB. The receiver
channel is already block diagonal in the spin flag, so any extension can
first be dephased in BOTH output flags. This preserves both marginals,
positivity and swap symmetry.

Write its ordered flag blocks X_jk on R tensor M_j tensor M_k. For j<k,
swap symmetry relates X_kj to X_jk; for j=k, X_jj is invariant under the
swap within M_j tensor M_j. Take arbitrary Hermitian dual matrices Y_j
on R tensor M_j. If an extension exists, its channel pairing is a sum of

    Tr[(Y_j tensor I_k + Y_k lifted on R,M_k) X_jk]   (j<k),

and

    Tr[{1/2}(Y_j tensor I_j
                +Swap(Y_j tensor I_j)Swap) X_jj]      (j=k).

Thus positivity of all six displayed lifts forces sum_j Tr(Y_j J_j)>=0
for EVERY possible complex Hermitian positive extension. This is not a
restriction to real or Bose-symmetric extension supports.

The verifier's `left_lift`, `right_lift`, and `swap_index` implement exactly
these expressions in index order (reference,first output,second output).
The extra factor 1/2 in the equal-sector lift is included. All six integer
lift matrices have strictly positive leading principal minors, verified
by fraction-free Bareiss elimination. Sylvester's criterion proves exact
positive definiteness, not a floating numerical tolerance.

## 3. The pairing and its sign

For Choi blocks J_(a,u),(b,v), Tr(YJ) uses Y_(b,v),(a,u); this is exactly
the index reversal in the verifier. Physical input and output basis
normalizations, the spin factor, and 15^4 are all present. The result is
enclosed using rational arithmetic and outward dyadic rounding:

    sum_j Tr(Y_j J_j) < -0.01023,
    displayed interval approximately [-0.010234810799627953,
                                      -0.010234810799627953].

This contradicts the nonnegative pairing required of an extension.
The six lift PSD checks and the negative pairing use only Python standard
library integer/Fraction arithmetic. No SDP solver, floating eigensolver,
optimizer convergence, or unverified state spectrum enters the proof.

The independent fresh command was

    python research_round3/codes/certify_k4_nonantidegradable.py

It returned `verified: true`. Solver diagnostics that motivated the
witness are unnecessary for reproducing or interpreting this certificate.

