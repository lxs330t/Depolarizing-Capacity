# Round 9 A: actual singlet codes with identical split enumerators and different leakage

**Status.** Proved here, with a strict integer/rational entropy certificate. This is an obstruction to recovering actual environmental leakage from all scalar second-order weight data. It is **not** a counterexample to the desired net-gain bound, and it does not identify a sufficient `u(P)` for that bound. No claim of literature priority is made.

## 1. Frozen physical and coding objects

Let

\[
\mathcal N(X)=\frac45X+\frac1{15}\sum_{a=x,y,z}\sigma_aX\sigma_a
=\frac{11}{15}X+\frac4{15}\operatorname{Tr}(X)I_2/2.
\tag{1}
\]

All logarithms are base 2. `A_n=M_{n,0}` denotes the **complete** `n`-qubit singlet space. For a rank-`D` physical code projector `P` supported in `A_n tensor A_n`, write

\[
\pi_P=P/D,\qquad
\delta(P)=I(R:E)_{\pi_P}
=\log D+S(\mathcal N^{c\otimes 2n}(\pi_P))
-S(\mathcal N^{\otimes 2n}(\pi_P)).
\tag{2}
\]

The choice of a complementary Stinespring representation does not change this quantity. `R` purifies the flat code state. The objective is

\[
t(P)=\log D-2\delta(P).
\tag{3}
\]

For a fixed half partition, define the unnormalized **scalar split** Shor--Laflamme polynomials

\[
\mathsf A_P(z_1,z_2)=\sum_{E\in\mathcal P_{2n}}
 z_1^{|E_1|}z_2^{|E_2|}\,|\operatorname{Tr}(PE)|^2,
\tag{4}
\]

\[
\mathsf B_P(z_1,z_2)=\sum_{E\in\mathcal P_{2n}}
 z_1^{|E_1|}z_2^{|E_2|}\,\operatorname{Tr}(PEPE).
\tag{5}
\]

Here the Hermitian Pauli set has no phases, and `E_i` is the restriction to half `i`. All normalized conventions divide these polynomials by the same `D^2` or `D`; our equality therefore holds for those conventions too. Setting `z_1=z_2` gives the usual all-weight enumerators. Equations (4)--(5) retain all error weights but remain quadratic scalar data. They are **not** Ouyang--Lai's auxiliary exact enumerator, which records all projector coefficients and is exponentially large.

## 2. Four-spin singlet alphabet and two actual projectors

Use the orthonormal four-spin singlets

\[
|s_0\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|s\rangle=(|01\rangle-|10\rangle)/\sqrt2,
\tag{6}
\]

\[
|s_1\rangle=\frac{|t_+t_-\rangle+|t_-t_+\rangle-|t_0t_0\rangle}{\sqrt3},
\quad |t_+\rangle=|00\rangle,\quad |t_-\rangle=|11\rangle,
\quad |t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2.
\tag{7}
\]

The spin-1 Clebsch--Gordan singlet in (7) has total spin zero. Its orthogonality to (6) follows from the two-spin singlet versus triplet sectors. Define

\[
|+\rangle=(|s_0\rangle+|s_1\rangle)/\sqrt2,
\qquad | -\rangle=(|s_0\rangle-|s_1\rangle)/\sqrt2.
\tag{8}
\]

A physical swap `S=(12)` acts as

\[
S|s_0\rangle=-|s_0\rangle,\quad S|s_1\rangle=|s_1\rangle,
\quad S|+\rangle=-|-\rangle,\quad S|-\rangle=-|+\rangle.
\tag{9}
\]

Write `|0>=|+>`, `|1>=|->` only as a logical alphabet, and place four such blocks into two halves of eight physical sites each. Bit positions `0,1` belong to half 1, and `2,3` to half 2. Take

\[
C=\{0,1,6,14\},\qquad D=\{0,1,5,14\}\subseteq\{0,1\}^4,
\tag{10}
\]

with integers interpreted in binary, least significant bit first. Define

\[
P_X=\sum_{c\in X}|c\rangle\langle c|,
\qquad |c\rangle=\bigotimes_{i=0}^3 |c_i\rangle,
\qquad X\in\{C,D\}.
\tag{11}
\]

The four states in each sum are orthonormal. Thus `rank P_C=rank P_D=4`, and

\[
P_C,P_D\subseteq(A_4\otimes A_4)\otimes(A_4\otimes A_4)
\subseteq A_8\otimes A_8.
\tag{12}
\]

No averaging, relaxation of the complete singlet condition, or external reference resource is used.

## 3. Exact equality of every scalar split coefficient

For an inner Pauli string `F` on four physical sites, define

\[
a_{xy}(z)=\sum_F z^{|F|}\langle x|F|x\rangle\langle y|F|y\rangle,
\tag{13}
\]

\[
b_{xy}(z)=\sum_F z^{|F|}|\langle x|F|y\rangle|^2.
\tag{14}
\]

Conjugating by the physical swap (9) permutes the Pauli strings without changing their weights. Therefore, for `f=a` or `b`,

\[
f_{00}=f_{11}=\alpha_f,\qquad f_{01}=f_{10}=\beta_f.
\tag{15}
\]

For this explicit alphabet, direct exact enumeration of all `4^4=256` inner Pauli strings gives

\[
\alpha_a(z)=\alpha_b(z)=1+6z^2+9z^4,
\quad \beta_a(z)=1-2z^2+z^4,
\quad \beta_b(z)=4z^2+8z^3+4z^4.
\tag{15a}
\]

These formulas and all 81 outer split coefficients were independently recomputed with standard-library rational arithmetic in `research_round9/audit/certify_split_enumerators_independent.py`; that replay does not depend on the source-channel entropy implementation.

For two words `c,d`, let `d_1(c,d)` and `d_2(c,d)` be their Hamming distances within the two logical positions in each half. Expanding the two copies of `P_X` in (4) or (5) and using (15) gives

\[
\mathsf F_{P_X}(z_1,z_2)=\sum_{c,d\in X}
\alpha_f(z_1)^{2-d_1}\beta_f(z_1)^{d_1}
\alpha_f(z_2)^{2-d_2}\beta_f(z_2)^{d_2},
\quad (\mathsf F,f)=(\mathsf A,a),(\mathsf B,b).
\tag{16}
\]

The unordered pair split-distance multisets of **both** sets in (10) are

\[
\{(0,1),(1,0),(1,1),(1,2),(2,1),(2,2)\}.
\tag{17}
\]

The four diagonal pairs contribute the same `(0,0)` term as well. Hence

\[
\boxed{\mathsf A_{P_C}(z_1,z_2)=\mathsf A_{P_D}(z_1,z_2),\qquad
\mathsf B_{P_C}(z_1,z_2)=\mathsf B_{P_D}(z_1,z_2).}
\tag{18}
\]

This is a polynomial identity: all physical split weights agree simultaneously. It is not just equality at the actual noise parameter. Consequently scalar data obtained from these polynomials by linear transforms or by evaluating physical noise weights also agree. This includes their usual MacWilliams-related total-weight forms.

### 3.1 The complete actual-noise quadratic KL data agree too

Let `W` be any Pauli channel whose probability `w_E` depends only on the two half weights. This includes the actual canonical channel and the two central-shell channels. On the phase-free Pauli group, put

\[
v_G=\sum_Ew_Ew_{EG}.
\tag{18a}
\]

The weight-preserving local Clifford/permutation group is transitive at a fixed split weight. Thus `v_G` also depends only on the two half weights. For a flat code of rank `D`, the exact environment marginal `Gamma_E` and its joint-reference state `Omega_RE` satisfy

\[
\operatorname{Tr}\Gamma_E^2
=\frac1{D^2}\sum_Gv_G|\operatorname{Tr}(PG)|^2,
\quad
\operatorname{Tr}\Omega_{RE}^2
=\frac1{D^2}\sum_Gv_G\operatorname{Tr}(PGPG).
\tag{18b}
\]

These follow by multiplying the full Pauli Gram blocks and grouping the products `F^dagger E` by their phase-free label; their phases cancel. Hence (18) proves equality of both purities for the two actual codes, including all error pairs and degeneracy. For

\[
\sigma_{RE}=I_R/D\otimes\Gamma_E,
\]

one also has exactly

\[
\|\Omega_{RE}-\sigma_{RE}\|_2^2
=\operatorname{Tr}\Omega_{RE}^2-\frac1D\operatorname{Tr}\Gamma_E^2.
\tag{18c}
\]

The cross term is `Tr[Omega sigma]=Tr Gamma^2/D`. Thus the complete actual-noise-weighted unwhitened quadratic KL defect is **identical**, not just exponentially close, for the two codes. No low-weight truncation is involved.

## 4. The actual spectra already differ at cubic order

Let `K=N^{tensor4}|_{A_4}`. On Bob or on the actual environment separately, write

\[
\rho_0=K(|0\rangle\langle0|),\quad \rho_1=K(|1\rangle\langle1|)
\tag{19}
\]

or replace `K` by `K^c`. Permutation covariance and (9) give a unitary involution interchanging `rho_0,rho_1` (on a possibly nonminimal environment). Therefore

\[
a=\operatorname{Tr}\rho_0^3=\operatorname{Tr}\rho_1^3,
\qquad b=\operatorname{Tr}\rho_0^2\rho_1=\operatorname{Tr}\rho_0\rho_1^2.
\tag{20}
\]

Both channels have `a>b>0` here. Bob's outputs are different because the depolarizer has nonzero Pauli eigenvalue `eta`; its full-replacement branch makes them positive definite. Environment outputs are different because the positive-weight Pauli Gram contains every expectation coefficient of the two distinct input projectors. Their supports overlap because

\[
\operatorname{Tr}\bigl(K^c(\pi_0)K^c(\pi_1)\bigr)
=\|K(|0\rangle\langle1|)\|_2^2>0.
\tag{21}
\]

Finally

\[
a-b=\frac12\operatorname{Tr}\bigl[(\rho_0-\rho_1)^2(\rho_0+\rho_1)\bigr]>0,
\tag{22}
\]

since zero would force the two positive operators to agree on their joint support. The certificate additionally checks `a>b>0` as exact rational inequalities, so these qualitative arguments are independently calibrated.

For a triple of distinct words, let

\[
u(c,d,e)=|\operatorname{supp}(c\oplus d)\cup\operatorname{supp}(c\oplus e)|.
\tag{23}
\]

Every coordinate of an ordered binary triple contributes `a` if all bits agree, and `b` otherwise. In the expansion of `Tr[(1/4 sum_c tensor_i rho_{c_i})^3]`, triples with only one or two distinct words depend only on pair distances, and therefore cancel between `C,D`. The distinct-triple union histograms are

\[
C:\{3,3,4,4\},\qquad D:\{2,4,4,4\}.
\tag{24}
\]

There are six orderings of each unordered triple. Thus for either Bob or the actual environment,

\[
\boxed{
\operatorname{Tr}\rho_C^3-\operatorname{Tr}\rho_D^3
=-\frac{3}{32}b^2(a-b)^2<0.
}
\tag{25}
\]

All scalar split enumerators agree, yet the actual complete output spectra differ. **A cubic moment difference alone does not prove an entropy or leakage difference.** The next section certifies that stronger claim separately.

## 5. Exact physical block reduction for the entropy calculation

For four spins, the physical output decomposition has spins `j=0,1,2` with multiplicities

\[
(m_0,m_1,m_2)=(2,3,1),\qquad d_j=2j+1.
\tag{26}
\]

Since the singlet input is invariant and the physical depolarizer is `SU(2)` covariant,

\[
K(X)=\bigoplus_{j=0}^2\frac{I_{d_j}}{d_j}\otimes T_j(X),
\tag{27}
\]

where `T_j` is completely positive, possibly trace-decreasing. It is explicitly computed without group integration by choosing an orthonormal basis `H_j` in the highest-weight space `J_z=j`:

\[
T_j(X)=d_jH_j^\dagger\mathcal N^{\otimes4}(VXV^\dagger)H_j,
\quad V=(|s_0\rangle,|s_1\rangle).
\tag{28}
\]

For `j=0`, use `H_0=V`. For `j=2`, use `|0000>`. For `j=1`, in the one-excitation basis `(1,2,4,8)` use the three rational orthonormal columns

\[
\frac12(1,1,-1,-1)^T,\quad
\frac12(1,-1,1,-1)^T,\quad
\frac12(1,-1,-1,1)^T.
\tag{29}
\]

All exact entries of `T_j(|x><y|)` lie in `Q(sqrt3)`. A common coefficient denominator checked by the script is `101250`. The exact trace identities are

\[
\operatorname{Tr}T_j(|x\rangle\langle y|)=p_j\,\delta_{xy},
\quad (p_0,p_1,p_2)=\left(\frac{4457}{10125},\frac{1664}{3375},\frac{676}{10125}\right),
\quad\sum_jp_j=1.
\tag{30}
\]

For a pattern `bold j=(j_0,...,j_3)`, Bob's unnormalized multiplicity block is

\[
B_{X,\boldsymbol j}=\frac14\sum_{c\in X}\bigotimes_{i=0}^3 T_{j_i}(|c_i\rangle\langle c_i|).
\tag{31}
\]

It has dimension `m=prod_i m_{j_i}<=81` and trace `prod_i p_{j_i}`.

To compute environment entropy with no large Stinespring matrix, choose any Kraus representation `T_j(Y)=sum_l L_{j,l}Y L_{j,l}^dagger` and set `Z_{j,x}(l,a)=(L_{j,l}|x>)_a`. Then

\[
T_j^c(|x\rangle\langle x|)=Z_{j,x}Z_{j,x}^\dagger,
\qquad
Z_{j,x}^\dagger Z_{j,y}=T_j(|y\rangle\langle x|)^T.
\tag{32}
\]

The nonzero environment multiplicity spectrum is therefore the spectrum of the `4m x 4m` Gram matrix

\[
(G_{X,\boldsymbol j})_{c,d}=\frac14\bigotimes_{i=0}^3
T_{j_i}(|d_i\rangle\langle c_i|)^T.
\tag{33}
\]

This is an exact same-code Gram, not separately optimized entries. The largest matrix has dimension `324`. A Kraus realization of (27) gives the actual complementary form

\[
K^c(Y)\simeq\bigoplus_j\frac{I_{d_j}}{d_j}\otimes T_j^c(Y).
\tag{34}
\]

Thus the spin entropy terms cancel between Bob and environment, since the corresponding traces agree. Writing `s(X)=-Tr X log X` for unnormalized positive matrices,

\[
\boxed{\delta(P_X)=2+\sum_{\boldsymbol j}\bigl[s(G_{X,\boldsymbol j})-s(B_{X,\boldsymbol j})\bigr].}
\tag{35}
\]

There are `3^4=81` patterns. The summed Bob and environment Gram eigenvalue counts are respectively

\[
\sum_{\boldsymbol j}m=6^4=1296,
\qquad\sum_{\boldsymbol j}4m=5184.
\tag{36}
\]

## 6. Strict certification, including the spectral and logarithmic errors

The executable is `certify_isoweight_leakage.py`. NumPy/SciPy supply only **candidate** eigenvectors and eigenvalues. Every acceptance check below uses exact integers or rationals.

### 6.1 Exact source matrices

The physical noise is evaluated entry by entry using (1). For a bit mask `b`, the replacement term on matrix entry `(r,s)` is zero unless `r_b=s_b`; in the latter case it is

\[
\frac{\beta}{2}\sum_{t\in\{0,1\}}X_{r[b\leftarrow t],s[b\leftarrow t]}.
\tag{37}
\]

All operations are rational in the two coefficient arrays of `A+B sqrt3`. The square root is enclosed by

\[
q/2^{120}<\sqrt3<(q+1)/2^{120},
\quad q=\lfloor\sqrt{3\cdot2^{240}}\rfloor,
\tag{38}
\]

verified by exact squaring. Every exact symmetric source matrix `X` is approximated by a dyadic `X_d` with denominator `2^45`; an exact per-entry check gives

\[
|(X-X_d)_{ab}|\le2^{-45},\qquad \|X-X_d\|_2\le d\,2^{-45}.
\tag{39}
\]

### 6.2 Rational residual certificate for each complete spectrum

The candidate eigenvector matrix `Q` and diagonal `Lambda` also have denominator `2^45`. Compute exactly

\[
\varepsilon\ge\|Q^TQ-I\|_2,\qquad r\ge\|X_dQ-Q\Lambda\|_2,
\tag{40}
\]

using the maximum absolute row/column sums as norm bounds. Signed 15-bit limb multiplication implements exact integer matrix products; the int64 partial sums are explicitly checked to fit. No floating dot product enters (40).

If `epsilon<1/4` and `||Lambda||<=2`, write the polar decomposition `Q=UH`, where `U` is orthogonal. Since

\[
\|H-I\|\le\varepsilon,\quad \|H^{-1}\|\le2,\quad
\|H^{-1}-I\|\le2\varepsilon,
\tag{41}
\]

and `X_dQ-QLambda=R`, one has

\[
X_d=UH\Lambda H^{-1}U^T+RH^{-1}U^T,
\]

\[
\|X_d-U\Lambda U^T\|\le2r+8\varepsilon.
\tag{42}
\]

Weyl's inequality and (39) consequently certify every ordered eigenvalue within

\[
d\,2^{-45}+2r+8\varepsilon\le2^{-34}.
\tag{43}
\]

Every block passes. Clamping a candidate eigenvalue to `[0,1]` cannot increase its distance to the exact eigenvalue of a positive trace-at-most-one source matrix.

### 6.3 Rational entropy interval

For `f(x)=-x log_2 x`, if `x,y in[0,1]` and `|x-y|<=epsilon<=1/e`,

\[
|f(x)-f(y)|\le-\varepsilon\log_2\varepsilon.
\tag{44}
\]

One proof fixes the distance `a`: `f(y+a)-f(y)` decreases with `y`, so its extrema occur at the interval endpoints. Their absolute values are bounded by `max(f(a),f(1-a))=f(a)` for `a<=1/e`, and `f(a)<=f(epsilon)`.

Using (43), the per-eigenvalue allowance is the exact rational `34/2^34`. Each candidate logarithm is independently enclosed by the exact atanh series. For `1<=z<=2`, let `t=(z-1)/(z+1)`. Then

\[
2\sum_{k=0}^{K-1}\frac{t^{2k+1}}{2k+1}
\le\ln z\le
2\sum_{k=0}^{K-1}\frac{t^{2k+1}}{2k+1}
+\frac{2t^{2K+1}}{(2K+1)(1-t^2)}.
\tag{45}
\]

The script uses `K=22`, rescales dyadic eigenvalues to `[1,2]`, also encloses `ln2`, and rounds each rational entropy interval outward to a common `2^-60` grid. After adding the full allowances from (36), the strict rational output implies the following outward-rounded decimal enclosures:

\[
\delta(P_C)\in[2.1213669979,\ 2.1213926466],
\tag{46}
\]

\[
\delta(P_D)\in[2.1201755057,\ 2.1202011545],
\tag{47}
\]

\[
\boxed{\frac1{1000}<\delta(P_C)-\delta(P_D)<\frac{13}{10000}.}
\tag{48}
\]

The exact rational endpoints, exact cubic moments, source denominator, and every spectral error budget are recorded in `isoweight_leakage_certificate.json`. A separate audit branch replayed the full strict certificate and audited its source/block/residual/logarithm derivation; it obtained the same gap interval. This is an internal mathematical cross-check, not external peer review or proof-assistant verification. On the supplied environment the full replay takes approximately 7 seconds with `OPENBLAS_NUM_THREADS=1`.

## 7. Growing-rank all-blocklength consequence

For every positive integer `ell`, tensor the two projectors `ell` times and regroup all first halves and all second halves:

\[
P_{C,\ell},P_{D,\ell}\subseteq A_{8\ell}\otimes A_{8\ell},
\quad \operatorname{rank}P_{C,\ell}=\operatorname{rank}P_{D,\ell}=4^\ell.
\tag{49}
\]

The split enumerator polynomials multiply under tensor products, so they remain exactly equal. The actual channel and the inputs are products before regrouping; leakage is additive. With `g=delta(P_C)-delta(P_D)>1/1000`,

\[
\boxed{\delta(P_{C,\ell})-\delta(P_{D,\ell})=\ell g>\ell/1000.}
\tag{50}
\]

Thus an estimator depending only on length, rank, and the two scalar split enumerators cannot approximate leakage for both families with `o(n)` error. Indeed its worst error on the pair is at least

\[
\frac{\ell g}{2}>\frac{\ell}{2000}=\frac n{16000},\qquad n=8\ell.
\tag{51}
\]

The equality of scalar split enumerators is exact; no exponentially tiny numerical effect is amplified here.

### Central-shell consequence from the already proved transport

Let `delta_0` use `(K_{n,k0})^{tensor2}` with `k0=round(n/5)`. The pointwise Round 8 transport, **for the same input P**, says

\[
-(2u_n+4H_n)\le t_{\rm actual}(P)-t_0(P)\le2u_n,
\quad u_n\le24\sqrt n,\quad H_n\le\log(n+1).
\tag{52}
\]

Because the flat input entropy is the same on both channels,

\[
-u_n\le\delta(P)-\delta_0(P)\le u_n+2H_n.
\tag{53}
\]

Subtracting (53) for the two codes gives

\[
\boxed{\delta_0(P_{C,\ell})-\delta_0(P_{D,\ell})
\ge\ell g-48\sqrt{8\ell}-2\log(8\ell+1).}
\tag{54}
\]

It is eventually linear although the seed central-shell entropy was not computed. An explicit very conservative threshold is `ell>=10^12`: using `sqrt8<3` and `log_2(8ell+1)<=sqrtell` for `ell>=256`, (54) is greater than `ell/2000`. Thus the all-weight split-data ambiguity persists in the **central-shell target itself** at growing high rank.

## 8. What is and is not excluded

1. This is an actual physical singlet/noise theorem, unlike an unconstrained matched-moment matrix example. It shows that complete scalar second-order data cannot determine full leakage to a sublinear additive accuracy. The ambiguity survives the exact central-shell reduction.
2. The seed scores are negative: `t(P_C) about -2.24276`, `t(P_D) about -2.24038`. This does **not** refute `F_n<=h(n)` or the difficult-positive-score version of its bridge. A one-sided enumerator bound may still be useful; the theorem does not exclude that possibility.
3. If an actual positive flat singlet seed `Q` of score `t(Q)>0` is separately established, pad both families with the **same** number `r=O(ell)` of copies of `Q tensor Q`. Choose `r` so `2rt(Q)` exceeds both negative seed totals. The padded codes then have positive score, retain equal split enumerators, and retain the same linear leakage gap. This is a conditional corollary until such a seed is independently verified.
4. The complete auxiliary exact enumerator, matrix-valued enumerators, higher cyclic products, or full Gram pencils are not contradicted. In particular, the third loop geometry (24) distinguishes the codes immediately.
5. The same code projector is retained throughout each calculation. The construction does not independently select compatible compressed Pauli blocks, and uses no illegal decoder, environmental operation as a receiver resource, two-way communication, or input permutation averaging.
6. No common structural `u(P)` with both desired leakage and local-code inequalities has been found in this branch. This theorem instead supplies an exact acceptance test for proposed reductions: if they erase all data beyond the scalar split enumerators while claiming sublinear loss in leakage, they fail on (49)--(54).

## 9. Primary literature and attribution

- E. M. Rains, *Quantum Weight Enumerators*, arXiv:quant-ph/9612015, Sections 1--2, Theorem 7. https://arxiv.org/pdf/quant-ph/9612015 . Definitions of scalar A/B enumerators and MacWilliams transforms. The construction and the actual-leakage certificate above are derived here, not claimed from this paper.
- Y. Ouyang and C.-Y. Lai, *Linear programming bounds for quantum channels acting on quantum error-correcting codes*, arXiv:2108.04434, Sections III--V, Lemma 1, Definitions 2--3, Lemma 4; published title *Linear Programming Bounds for Approximate Quantum Error Correction Over Arbitrary Quantum Channels*. https://arxiv.org/pdf/2108.04434 . Their scalar AQEC constraints involve Frobenius deviations, while their auxiliary exact enumerator records all projector coefficients. Our obstruction concerns the former coarse scalar data; it does not identify their exact enumerator with those data.
- L. Gao and C. Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146, Theorem 5.1 and Section 2.2. https://arxiv.org/pdf/2102.04146 . Their complete approximate tensorization uses genuine conditional expectations, clustering, and subalgebra index data. No such pair of expectations/index bound for arbitrary code-dependent Gram references has been proved here; therefore this theorem is not imported as the missing converse.
- G. Smith and P. Wu, *Additivity of quantum capacities in simple non-degradable quantum channels*, arXiv:2409.03927v4, Definition III.2 and Theorem III.3. https://arxiv.org/html/2409.03927v4 . Information degradability/regularized less-noisy hypotheses can imply coherent-information additivity. They have not been established for the actual singlet channel, and coherent-information additivity alone would not settle the mixed-sign objective `2Ic-S`.
- C. Beny and O. Oreshkov, *General conditions for approximate quantum error correction and near-optimal recovery channels*, arXiv:0907.5391. https://arxiv.org/pdf/0907.5391 . Complementary-channel optimization characterizes approximate correction. It does not supply the required quantitative comparison with two locally reoptimized codes without a new structural estimate.

The broad literature search also checked recent hypercontractive entropy-factorization work (arXiv:2609.20753); its semigroup/invariant-state hypotheses do not by themselves identify the code-dependent two-block bridge, so no theorem from that preprint is used.

## 10. A verified higher-order representation-theoretic continuation

A directly relevant pre-existing framework is Rains, *Polynomial invariants of quantum codes*, arXiv:quant-ph/9704042, Theorems 1 and 3 and the section "Reductions and relations": https://arxiv.org/pdf/quant-ph/9704042 . Its degree-`k` local polynomial invariants are spanned by

\[
\operatorname{Tr}\!\left[T(\pi_1,\ldots,\pi_N)P^{\otimes k}\right],
\qquad (\pi_1,\ldots,\pi_N)\in S_k^N,
\tag{55}
\]

with `T` independently permuting the `k` replicas at each physical site. Group-algebra idempotents provide higher-order shadow inequalities. Projector identities and dimension relations give linear reductions. This framework is already in the literature; it is not a new theorem of this round.

For the actual depolarizer, the moment

\[
\operatorname{Tr}\bigl[\mathcal N^{\otimes N}(P)\bigr]^k
\tag{56}
\]

is a local-unitary invariant homogeneous polynomial of degree `k` in `P`, because the channel is covariant under independent physical one-qubit unitaries and the trace of a power is invariant under output conjugation. Therefore it is a linear combination of the replica contractions (55), with noise-dependent coefficients. The same applies to moments of the complementary output: complementary covariance is an isometry on its support, so these moments are also invariant degree-`k` polynomials. This application follows from Rains's spanning theorem and physical covariance, not from an unproved entropy inequality.

The two codes above obey the exact same-projector conditions, complete singlet condition, and qubit relations, yet retain different cubic contractions (25). Thus these conditions do not collapse the higher-order hierarchy to the scalar quadratic weight data. This is a concrete restriction on any proposed small invariant dictionary.

A potentially useful next implementation would retain a selected family of **compatible** degree-3 and degree-4 contractions in a Gram/semidefinite formulation, and check whether they quantitatively control the leakage witness needed by the local-reoptimization proof. This remains a proposal: no all-`n` entropy bound or sum of local-code scores follows from (55) alone. A finite hierarchy could still have an extensive unknown remainder, and higher polynomial degree should not be confused with high spatial support.

Related primary modern work found in the broad search: *Quantum Lego Expansion Pack: Enumerators from Tensor Networks*, PRX Quantum 5,030313 (2024), https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.5.030313 ; and *Narain CFTs and Quantum Codes at Higher Genus*, arXiv:2205.00025, https://arxiv.org/abs/2205.00025 . Their mixed/higher-genus enumerator viewpoints are relevant organizational analogies. Only overview/abstract material was inspected here, and no technical theorem from either is used in the proofs above.
