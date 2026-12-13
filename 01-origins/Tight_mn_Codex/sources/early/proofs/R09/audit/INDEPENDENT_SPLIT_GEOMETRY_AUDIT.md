# Independent audit of the actual n=8+8 split-enumerator obstruction

Status: PASS. The obstruction concerns information lost by scalar quadratic reductions, not the desired all-code net-gain inequality. The geometric proof and strict entropy certificate were both checked. A separate stdlib-only script independently enumerates every inner Pauli matrix element and every outer split coefficient.

## 1. Exact independent Pauli computation

The script `certify_split_enumerators_independent.py` represents

  |psi_x>=(u+(-1)^x sqrt(3) v)/(6 sqrt(2))

with integer computational-basis arrays u,v. It explicitly enumerates all 4^4=256 Hermitian four-qubit Paulis in Q(i,sqrt(3)). Define

  a_xy(z)=sum_F z^wt(F) <x|F|x><y|F|y>,
  b_xy(z)=sum_F z^wt(F) |<x|F|y>|^2.

Exact arithmetic gives

  a_00=a_11=b_00=b_11=1+6z^2+9z^4,
  a_01=a_10=1-2z^2+z^4,
  b_01=b_10=4z^2+8z^3+4z^4.                         (G1)

For C={0,1,6,14} and D={0,1,5,14}, with bits 0,1 in the first physical half and bits 2,3 in the second half, the script expands all 16 ordered outer pairs into all 9*9 bivariate coefficients. Both A and B split polynomials agree coefficient by coefficient, not only at a noise value. Its JSON certificate is `split_enumerators_independent_certificate.json`.

The unordered pair split-distance list of both codes is

  (0,1),(1,0),(1,1),(1,2),(2,1),(2,2).

The independent triple-union counts are C:{3:2,4:2}, D:{2:1,4:3}. Thus the scalar split data forget a genuinely higher cyclic correlation.

## 2. Quadratic environment formulas and normalization

For any Pauli probability w depending only on the two half weights, let v_G=sum_E w_E w_(EG) on the phase-free group. This convolution is split-radial because independent local Clifford/permutation automorphisms preserve w and act transitively on each split-weight class.

For a rank-D flat code, direct multiplication of the same-code Gram blocks gives

  Tr Gamma_E^2=D^(-2) sum_G v_G |Tr(PG)|^2,
  Tr Omega_RE^2=D^(-2) sum_G v_G Tr(PGPG).

If sigma_RE=I_R/D tensor Gamma_E, then

  Tr(Omega_RE sigma_RE)=Tr(Gamma_E^2)/D,
  ||Omega_RE-sigma_RE||_2^2
    =Tr Omega_RE^2-Tr(Gamma_E^2)/D.                  (G2)

All factors agree with the geometry branch. Hence the actual complete unwhitened quadratic KL defect is equal for C,D, including all error pairs and central-shell probabilities. This does not state equality after relative-reference whitening, or equality of higher moments.

## 3. Exact spectra certificate audited and replayed

The geometry certificate was replayed with its output redirected to this audit directory. Source matrices are in Q(sqrt(3)), using exact rational application of eta X+beta Tr_i(X) tensor I_i/2. Four-qubit SU(2) invariance permits blocks with spin dimensions 1,3,5 and multiplicities 2,3,1. The selected spin-1 highest-weight Hadamard columns are orthonormal and annihilated by the collective raising operator. The singlet source states and logical basis are exactly orthonormal.

For each four-block spin pattern, Bob's multiplicity matrix has size m<=81. The complementary nonzero spectrum is computed using a 4m<=324 Gram matrix. Equivalently it is the whole transpose of the appropriate RB block, so no forbidden partial-transpose positivity assertion is involved. Its trace matches Bob's sector trace. Consequently the spin entropy terms cancel exactly in S(E)-S(B).

The numerical diagonalizer supplies only candidates. The accepted inequalities use exact source enclosures, dyadic integer residuals and Gram residuals. Signed 15-bit limb products are bounded to fit int64 before conversion to arbitrary-precision integers. For Q=UH, ||Q^TQ-I||<=epsilon<1/4 gives ||H-I||<=epsilon, ||H^{-1}||<=2 and ||H^{-1}-I||<=2epsilon. Thus

  ||X_d-U Lambda U^T||<=2||X_d Q-Q Lambda||+8epsilon,

when ||Lambda||<=2, and Weyl's inequality plus the entrywise source error certifies every eigenvalue within 2^-34. Clamping to [0,1] can only reduce the error. The scalar entropy modulus at this distance is 34*2^-34. Rational atanh expansions enclose every candidate logarithm, with outward rational rounding.

The replay returns

  delta(C) in [2.121366997915665,2.121392646539376],
  delta(D) in [2.120175505780566,2.120201154404277],
  delta(C)-delta(D) in
       [0.00116584351138798,0.00121714075880905].       (G3)

In particular the exact rational certificate proves 1/1000<gap<13/10000. The stored rational endpoints, rather than the displayed decimal conversions, are the rigorous bounds. The replay JSON is `isoweight_leakage_certificate.json` in this directory.

## 4. Tensor and central-shell consequences

Tensor ell copies and regroup halves. Both ranks are 4^ell and the half length is n=8ell. Split polynomials multiply, while actual leakage adds, yielding gap ell*g with g>1/1000. Any estimator using only n, rank and these two scalar split polynomials therefore has worst-case error at least ell*g/2>n/16000 on one of the two codes.

The inherited pointwise actual-to-shell comparison gives, on the same input,

  -u_n<=delta_actual-delta_shell<=u_n+2H_n,
  u_n<=24sqrt(n), H_n<=log_2(n+1).

Therefore the shell gap is at least

  ell*g-48sqrt(8ell)-2log_2(8ell+1).                 (G4)

This is eventually linear; ell>=10^12 is a valid conservative threshold for a gap exceeding ell/2000. Thus the ambiguity persists in the original central-shell target, not only in an auxiliary depolarizing calculation.

## 5. Scope limits retained

Both unpadded seed scores are negative. The construction does not refute the net-gain upper bound, does not prove every useful one-sided scalar bound impossible, and does not rule out full matrix-valued, whitened or higher-order information. Padding into a strictly positive-score region needs an independently established positive actual flat seed and remains conditional until such a seed is supplied. Same-projector compatibility is respected throughout.

