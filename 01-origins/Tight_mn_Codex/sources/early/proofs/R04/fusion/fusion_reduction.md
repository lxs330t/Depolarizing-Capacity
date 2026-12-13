# Exact dyadic fusion, a rank-controlled balanced cut, and the remaining correlation problem

This note fixes the total-Pauli-error convention `q=1/5`, hence
`eta=11/15`, and uses base-two entropies. The algebraic results below hold
for every qubit depolarizing parameter. All block sizes `n` are even.
Let `N=D_q`, and let

\[
 T_\lambda(\rho,N^{\otimes L})
 =\lambda I_c(\rho,N^{\otimes L})-(\lambda-1)S(\rho),
 \qquad 1\le\lambda<\infty.
\]

Write `a_{L,lambda}` for its maximum over all total-spin-zero inputs on
`L` physical qubits. The earlier result is
`a_{L,lambda}/L -> Q(N)` along even `L`. We do not assume an effective
modulus of this limit, or the proposed logarithmic dyadic defect bound.

## 1. Exact fusion isometry, including off-diagonal spin labels

The Schur decomposition of each half is

\[
 H_n=\bigoplus_{j=0}^{n/2} V_j\otimes M_{n,j},\qquad
 m_{n,j}=\dim M_{n,j}
 =\binom n{n/2-j}-\binom n{n/2-j-1}.
\]

The singlet fusion isometry is exactly

\[
 F_n:\bigoplus_j M_{n,j}\otimes M_{n,j}\longrightarrow H_{2n,0},
 \quad F_n\big|_j=|\Omega_j\rangle_{V_j^A V_j^C}\otimes I.
 \tag{1}
\]

In particular

\[
 \sum_j m_{n,j}^2=\operatorname{Cat}_n=\dim H_{2n,0}.
 \tag{2}
\]

Let `V_n` be the physical noise isometry on one half. Choose normalized
Clebsch--Gordan isometries
`C^j_{be}:V_j -> V_b^B tensor V_e^E`. Covariance gives the exact form

\[
 V_n W_{n,j}=\sum_{b,e} C^j_{be}\otimes A^j_{be},\qquad
 A^j_{be}:M_{n,j}\to M^B_{n,b}\otimes M^E_{n,e},\quad
 \sum_{b,e}(A^j_{be})^\dagger A^j_{be}=I.
 \tag{3}
\]

Only admissible triangles occur; the SU(2) tensor-product multiplicity in
(3) is one. Every output multiplicity of the environment is retained.
For a tuple `(b,e,c,f)` define the exact recoupling coefficient by the
overlap of normalized four-spin invariant tensors,

\[
 R^{j,k}_{b e c f}
 =\left\langle
 (C^k_{bc}\otimes C^k_{ef})\Omega_k,
 (C^j_{be}\otimes C^j_{cf})\Omega_j
 \right\rangle .                                      \tag{4}
\]

The tensor factors on both sides of (4) are ordered `B_A,B_C,E_A,E_C`.
This definition fixes all phases and is an exact finite
Clebsch--Gordan/9j formula. Let `J^B_{bc;k}` and `J^E_{ef;k}` be the
canonical embeddings of the two-half multiplicities into the full
receiver/environment multiplicity of spin `k`. Then the full singlet
multiplicity isometry is determined by

\[
 A_{2n,k}=
 \sum_{j,b,e,c,f}R^{j,k}_{b e c f}
 (J^B_{bc;k}\otimes J^E_{ef;k})
 (A^j_{be}\otimes A^j_{cf})P_j .                         \tag{5}
\]

Here `P_j` maps the fused input direct sum onto its `j` summand. The
joint isometry is
`sum_k |k>_B |k>_E tensor A_{2n,k}`. Consequently, with
`A_{k,j}=A_{2n,k} P_j^dagger`, the receiver CP kernel is

\[
 [K_{2n}(\tau)]_k
 =\sum_{j,j'}\operatorname{Tr}_{E_k}
 A_{k,j}\tau_{jj'}A_{k,j'}^\dagger .                    \tag{6}
\]

The complement traces `B_k` instead. Terms with `j != j'` must be
included. They do not vanish merely because the number of `j` labels is
polynomial. For example at `n=2`, the two four-qubit singlet basis vectors
are a pair of singlets and a pair of triplets coupled to a singlet. The
cross operator between them is nonzero and is not annihilated by
`N^4`: the depolarizing superoperator is invertible when `eta != 0`.
The accompanying standard-library verifier checks this example with
integer arithmetic after clearing `15^4`.

## 2. Removing fusion-label coherence costs only logarithmic entropy

For any fused logical density matrix `tau`, let
`p_j=Tr(P_j tau)` and let `tau_j` be its normalized diagonal block.
Twirl only the left half by collective SU(2). Schur orthogonality gives
the exact physical state

\[
 \sigma=\bigoplus_j p_j
 [\pi_{V_j^A}\otimes\pi_{V_j^C}\otimes\tau_j].          \tag{7}
\]

This operation destroys cross-`j` coherence and also depolarizes the two
carrier factors; it does not remove correlations in `tau_j`.
For the input orbit ensemble, let `chi_A=S(sigma)-S(rho)`. Directly,

\[
 \chi_A=S(\Delta_j\tau)-S(\tau)+2\sum_jp_j\log(2j+1)
 \le H(p)+2\sum_jp_j\log(2j+1)
 \le\log K_n,
 \quad K_n=\sum_j(2j+1)^2=\binom{n+3}3 .               \tag{8}
\]

The noise and its complement are covariant under this local collective
rotation. Therefore their orbit Holevo informations satisfy
`0<=chi_B,chi_E<=chi_A` by data processing, and

\[
 T_\lambda(\sigma)-T_\lambda(\rho)
 =\lambda(\chi_B-\chi_E)-(\lambda-1)\chi_A.
\]

In particular

\[
 T_\lambda(\rho)\le T_\lambda(\sigma)
                  +(2\lambda-1)\log K_n.              \tag{9}
\]

For any orthogonal input-sector mixture, not assuming output flags,
the general Holevo formula and data processing imply

\[
 T_\lambda(\sigma)\le
 \sum_jp_j T_\lambda(
    \pi_j\otimes\pi_j\otimes\tau_j,N^{\otimes2n})+H(p).
 \tag{10}
\]

Indeed its extra term is
`lambda chi_B-lambda chi_E-(lambda-1)H(p)<=H(p)`.
Thus an extensive dyadic gain cannot originate solely in fusion-label
coherence. It can remain in the logical state within a fixed `j`.

## 3. A free rank-controlled balanced cut

Let `Q_{>J}` be the orthogonal projector, within `H_{2n,0}`, onto
the summands of (1) with `j>J`. Its rank is
`sum_{j>J}m_{n,j}^2`. The physical permutation action on the singlet
space is the irreducible symmetric-group representation `[n,n]`.
Schur's lemma therefore gives the exact operator identity

\[
 \frac1{(2n)!}\sum_{\pi\in S_{2n}}U_\pi^\dagger Q_{>J}U_\pi
 =\beta_{n,J} I_{H_{2n,0}},\qquad
 \beta_{n,J}=
 \frac{\sum_{j>J}m_{n,j}^2}{\operatorname{Cat}_n}.        \tag{11}
\]

For every input state there consequently exists one physical permutation
whose high-half-spin mass is at most `beta_{n,J}`. Applying that one
permutation preserves its entropy and coherent information exactly.
There is no permutation-mixture entropy cost: the average is used only
to select a single relabeling.

For reference, a second exact averaged identity is

\[
 \frac1{\binom{2n}n}\sum_{|S|=n}J_S^2
 =\frac{3n^2}{4(2n-1)}I+
   \frac{n(n-1)}{2n(2n-1)}J_{[2n]}^2.                  \tag{12}
\]

On the global singlet, its second term is zero. Formula (11) controls
the entire tail and is stronger than the Markov estimate from (12).

There is also a simple explicit Gaussian tail. For `J<n/2`,

\[
 \begin{aligned}
 \beta_{n,J}
 &\le (n/2+1)(2n+1)(n+1)
       \exp[-4(J+1)^2/n]\\
 &\le2(n+1)^3\exp[-4(J+1)^2/n].                       \tag{13}
 \end{aligned}
\]

To prove (13), use
`m_{n,j}<=binom(n,n/2-j)<=2^n exp(-2j^2/n)` from the
binomial Chernoff bound, and
`Cat_n=binom(2n,n)/(n+1)>=4^n/[(2n+1)(n+1)]`.
For `J=n/2` the tail is exactly zero.
For example the entirely explicit choice

\[
 J_n=\min\left\{n/2,
 \left\lceil\sqrt{\frac n4\ln(2(n+1)^5)}\right\rceil\right\}
 \tag{14}
\]

satisfies `beta_{n,J_n}<=(n+1)^(-2)`.

### Coherent low-spin truncation

The same rank lemma also gives a stronger error statement if one retains
all coherence among the low-spin summands. Let `P_{<=J}=I-Q_{>J}` and,
after selecting the permutation in (11), normalize

\[
 \rho_{\le J}=\frac{P_{\le J}\rho P_{\le J}}
                         {\operatorname{Tr}(P_{\le J}\rho)}.
\]

Purifying the input before projection shows
`(1/2)||rho-rho_{<=J}||_1<=sqrt(beta_{n,J})`. Both channel outputs obey
the same trace-distance bound. For
`epsilon=sqrt(beta_{n,J})<=1/2`, elementary entropy continuity with input
and receiver dimensions at most `2^(2n)` and physical environment
dimension at most `4^(2n)` yields

\[
 |T_\lambda(\rho)-T_\lambda(\rho_{\le J})|
 \le(8\lambda-2)n\varepsilon
                   +(3\lambda-1)h_2(\varepsilon).     \tag{14a}
\]

Thus, if `a^{coh,J}_{2n,lambda}` denotes the optimized objective with
logical support restricted to `directsum_{j<=J} M_{n,j}^{tensor2}`, but
with every `j,j'` coherence retained, then, whenever `beta_{n,J}<=1/4`,

\[
 0\le a_{2n,\lambda}-a^{\mathrm{coh},J}_{2n,\lambda}
 \le(8\lambda-2)n\sqrt{\beta_{n,J}}
              +(3\lambda-1)h_2(\sqrt{\beta_{n,J}}).    \tag{14b}
\]

For example replace `5` by `7` in (14). Then
`beta<=(n+1)^(-4)` and the right-hand side of (14b) is `O_lambda(1/n)`.
This retains fusion coherence and is a controlled support truncation.
It does not assert that the low-spin multiplicity algebra has polynomial
dimension; its dimension remains exponential.

## 4. Quantified low-fusion-spin normal form

Define

\[
 \begin{aligned}
 b_{n,j,\lambda}
 &=\max_{\tau\in\mathcal D(M_{n,j}^{\otimes2})}
 T_\lambda(\pi_j\otimes\pi_j\otimes\tau,N^{\otimes2n}),\\
 c_{n,j,\lambda}
 &=\max_{\tau\in\mathcal D(M_{n,j}^{\otimes2})}
 T_\lambda(|\Omega_j\rangle\!\langle\Omega_j|\otimes\tau,
                                                    N^{\otimes2n}),\\
 E_{n,J,\lambda}
 &=(2\lambda-1)\log\binom{n+3}3
   +\log(n/2+1)+2n\beta_{n,J} .
 \end{aligned}
\]

For every even `n`, `0<=J<=n/2`, and fixed finite `lambda>=1`,

\[
 a_{2n,\lambda}-E_{n,J,\lambda}
 \le\max_{j\le J}b_{n,j,\lambda}
 \le a_{2n,\lambda}+2\log(2J+1),                       \tag{15}
\]

and

\[
 a_{2n,\lambda}-E_{n,J,\lambda}-2\log(2J+1)
 \le\max_{j\le J}c_{n,j,\lambda}
 \le a_{2n,\lambda}.                                  \tag{16}
\]

Proof of the first lower bound: take an optimizer, choose the permutation
in (11), apply (9), and then (10). Each high-spin term is at most `2n`
because `T<=Ic<=S<=2n`. The maximum over the low-spin set is nonnegative:
the `j=0` set contains pure inputs with `T=0`. This proves the bound after
discarding total probability at most `beta`.
For the other inequalities, twirling the carrier singlet in a fixed `j`
has input entropy gain exactly `2 log(2j+1)`, and hence

\[
 T_\lambda(\pi_j\otimes\pi_j\otimes\tau)
 \le T_\lambda(\Omega_j\otimes\tau)+2\log(2j+1).
 \tag{17}
\]

The last bound uses the *upper* sign in the exact Holevo expression, not
the looser absolute-value bound in (9).

With (14), `E=O_lambda(log n)`, while the retained fusion spin is
`O(sqrt(n log n))`. Thus (16) is a same-length, logarithmic-cost
restriction to a single, relatively small fusion-spin sector. It retains
the whole exponentially large multiplicity state and does not prove the
desired almost-additivity of the optimized objective.

## 5. True complements and local singlet completion

The one-half mixed-carrier channel is

\[
 G_{n,j}(\tau)=N^{\otimes n}
       [W_{n,j}(\pi_j\otimes\tau)W_{n,j}^\dagger].
\]

Its true complementary channel contains, besides the physical
environment `E`, a purifier `F` of the prepared spin carrier, of dimension
`2j+1`. For any two-half logical state, if `T_true` is computed for
`G_{n,j} tensor G_{n,j}` and `T_phys` is the corresponding `b` objective,

\[
 T_{\rm phys}-T_{\rm true}
 =\lambda S(F_A F_C\mid E_AE_C)-2(\lambda-1)\log(2j+1).
 \tag{18}
\]

Thus

\[
 -2(2\lambda-1)\log(2j+1)
 \le T_{\rm phys}-T_{\rm true}
 \le2\log(2j+1).                                     \tag{19}
\]

Dropping the spin-preparation purifier is therefore a logarithmic
boundary error, not an exact-complement identity.

To obtain exact physical singlets on each side, add `2j` physical
qubits to each half, purify its old spin carrier by the unique spin-`j`
singlet, and retain the same logical state `tau` across the halves.
The resulting state is supported in
`H_{n+2j,0} tensor H_{n+2j,0}`. The two-sided physical extension inequality
`|Delta Ic|<=4j` and its input entropy give

\[
 T_{\rm completed}
 \ge T_{\rm phys}-4\lambda j+2(\lambda-1)\log(2j+1).
 \tag{20}
\]

Let

\[
 \widetilde a_{m,\lambda}^{(2)}
 =\max_{\tau\in\mathcal D(M_{m,0}^{\otimes2})}
 T_\lambda(\tau,K_m\otimes K_m).
\]

Padding either half with a pure two-qubit singlet preserves its `T`, so
`tilde a_m^(2)` is nondecreasing along even `m`. Equations (15),(20) prove
the explicit unconditional reduction

\[
 \boxed{
 a_{2n,\lambda}
 \le\widetilde a_{n+2J,\lambda}^{(2)}
      +E_{n,J,\lambda}+4\lambda J .}
 \tag{21}
\]

For (14), the right-hand error and excess half-length are
`O_lambda(sqrt(n log n)+log n)`. The remaining input is an arbitrary
entangled state across the two exact multiplicity channels. The basic
relations are only

\[
 2a_{m,\lambda}\le\widetilde a_{m,\lambda}^{(2)}
                         \le a_{2m,\lambda}.           \tag{22}
\]

Replacing its first inequality by an upper bound is precisely a further
substantive quantum-information problem.

## 6. Exact correlation defect and a bounded-correlation sufficient condition

For any two input states joined as `omega_AC`, sent through any two
channels with complementary outputs `B,E` and `D,F`, entropy identities
give exactly

\[
 \begin{aligned}
 T_\lambda(\omega,N_1\otimes N_2)
 -T_\lambda(\omega_A,N_1)-T_\lambda(\omega_C,N_2)
 =\lambda[I(E:F)-I(B:D)]+(\lambda-1)I(A:C).
 \end{aligned}                                       \tag{23}
\]

Data processing bounds `I(E:F)<=I(A:C)`, hence

\[
 \Delta T_\lambda\le(2\lambda-1)I(A:C).                \tag{24}
\]

For the exact singlet channels this yields

\[
 T_\lambda(\tau,K_m\otimes K_m)
 \le2a_{m,\lambda}+(2\lambda-1)I(A:C)_\tau.            \tag{25}
\]

Consequently an optimizer, or an explicitly quantified near-optimizer,
with `I(A:C)<=h_m` would suffice to control
`tilde a_m^(2)-2a_m` by `(2lambda-1)h_m`, plus its optimization error.
No such correlation bound has been proved for the actual optimizers.
As a usable structural sufficient condition, if

\[
 \tau=\sum_zp_z|\psi_z\rangle\!\langle\psi_z|,
 \quad \operatorname{Schmidt\ rank}(\psi_z)\le r,
 \quad H(p)\le h,
\]

then

\[
 I(A:C)_\tau\le2\log r+h.                             \tag{26}
\]

Indeed each pure component has mutual information at most `2 log r`,
and mixture changes it by `chi_A+chi_C-chi_AC<=chi_AC<=H(p)`.
Schmidt number alone, or separability alone, does not imply a small
budget: the separable state
`d^(-1) sum_x |x x><x x|` has Schmidt number one and mutual information
`log d`, which is extensive for the singlet multiplicity dimension.
This observation does not assert that such states optimize the defect,
or that all separable inputs produce superadditivity. It rules out the
proposed inference from separability to a logarithmic correlation cost.

### A strict linear pointwise obstruction already in the `j=0` sector

The raw defect in (23) cannot be bounded by `O(log n)` uniformly over the
cone, even after both halves are exact local singlets. Let

\[
 d_n=\operatorname{Cat}_{n/2},\quad
 \ell_n=n-\log d_n=O(\log n),\quad
 \rho_n=P_{n,0}/d_n,
\]

and let the logical state across the halves be the pure maximally
entangled vector `|Phi_{d_n}>`. It is supported in
`H_{n,0} tensor H_{n,0}`. Its global `T` equals zero, and each marginal is
`rho_n`.

For the total-Pauli distribution `p=(4/5,1/15,1/15,1/15)`, write
`h=H(p)-1`. The reference maximally mixed input `pi_n` obeys

\[
 I_c(\rho_n,N^n)=-hn+
 D(N^{c\otimes n}(\rho_n)\Vert N^{c\otimes n}(\pi_n))
 -D(N^{\otimes n}(\rho_n)\Vert\pi_n).
\]

The environment reference is diagonal with Pauli-word probabilities,
and every input has those same environment diagonal entries; thus the
displayed identity is exact. Data processing bounds the positive
relative entropy by `D(rho_n||pi_n)=ell_n`. Consequently

\[
 T_\lambda(\rho_n,N^n)
 \le-[(\lambda-1)+\lambda h]n+(2\lambda-1)\ell_n,
\]

and this pure two-half input has

\[
 \boxed{\Delta T_\lambda
 \ge2[(\lambda-1)+\lambda h]n-2(2\lambda-1)\ell_n.}
 \tag{27}
\]

In particular, for `lambda=2` the leading coefficient is
`2+4h=2.155682380126...`. There is a simple fully exact finite threshold:

\[
 \Delta T_2>n\quad\text{for every even }n\ge64.         \tag{28}
\]

For completeness, `h>1/26` is equivalent to the integer inequality
`(15^5)^26 > 2^5 (2^5 12^4)^26`.
The inequality `d_n^26>2^(21n)` is checked at `n=64` with integers and
holds thereafter by induction: the Catalan ratio is
`d_{n+2}/d_n=(2n+2)/(n/2+2)>7/2`, and `7^26>2^68`.
Hence `ell_n<5n/26` and (27) gives (28).

This does **not** disprove the optimized dyadic statement: the pure
global input has value zero, whereas the optimal value is eventually
positive and extensive. It proves that a successful argument must use
the slack between the actual marginal objectives and their optimized
values, or an equally substantive optimizer restriction. Controlling
only the raw correlation expression on every input cannot establish
the proposed logarithmic defect. The small-mutual-information
sufficient condition (25) is also a nontrivial optimizer hypothesis,
not a consequence of singlet symmetry or of reliable coding.

## 7. What has and has not been closed

Proved here: the full coherent fusion CP kernel; logarithmic removal of
fusion-label coherence; a free rank-exact balanced cut; the explicit
Gaussian tail and low-fusion-spin normal form; an
`O_lambda(sqrt(n log n))` reduction to two exact singlet channels; and the
exact correlation defect plus a checkable sufficient condition.
Equation (28) additionally supplies a strict obstruction to any uniform
pointwise logarithmic correlation-defect bound, inside the `j=0` cone.

Not proved: `a_{2n,lambda}<=2a_{n,lambda}+c_lambda log(n+1)`, any
computable convergence modulus for `a_n/n`, a same-length comparison of
all spin sectors with `a_n`, a small-correlation theorem for optimizing
multiplicity states, or a new numerical capacity endpoint. A polynomial
number of spin labels and a small typical spin do not eliminate the
exponential logical algebra.
