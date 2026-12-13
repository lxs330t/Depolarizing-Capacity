# The actual depolarizing channel: a memory-versus-coherent-surplus identity

This note proves exact formulas for the full actual channel.  It does
not prove H.  Its purpose is to identify the specific extensive terms
that a correct all-code converse must compare, and to prohibit a false
entropy-accumulation shortcut that would discard their quantum memory.

All logarithms and entropies are base two.  The one-qubit physical map is

\[
\mathcal N(X)=\eta X+\beta\operatorname{Tr}(X)I/2,
\quad\eta=11/15,\quad\beta=4/15.
\tag{1}
\]

The original total nonidentity Pauli probability is `q=1/5`, not `beta`.
Let `A_1,...,A_L` be the physical input qubits.  A complete singlet
input is encoded isometrically in these qubits, and `R` purifies its
logical state.  Its entropy is `S=S(R)=S(A_1...A_L)`.

## 1. A genuine environmental postprocessing, retaining quantum memory

A possibly nonminimal Stinespring isometry of (1) is

\[
W|\psi\rangle
=\sqrt\eta\,|\psi\rangle_B|0\rangle_E
 +\sqrt\beta\,|\Phi_2\rangle_{B E_1}|\psi\rangle_{E_2},
\tag{2}
\]

where the second term occupies the orthogonal environmental sector
`E_1 tensor E_2`, of dimension four, and the first sector has dimension
one.  Orthogonality of these sectors makes `W^dag W=I`.  Tracing the
environment gives exactly (1).  This five-dimensional dilation is
isometrically equivalent to the minimal four-dimensional Pauli dilation
on its image; hence it gives the same `I(R:E)`.

Measure these two environmental sectors.  In the first sector output an
erasure symbol.  In the second sector discard `E_1` and retain `E_2`.
This is a fixed CPTP map `mathcal M:E->Y`, and

\[
(\mathcal M\circ\mathcal N^c)(X)
=\eta\operatorname{Tr}(X)|\perp\rangle\langle\perp|
 \oplus\beta X.
\tag{3}
\]

Thus the actual complement can simulate a flagged perfect input copy
with probability `beta`.  This statement is an exact physical
postprocessing, not a comparison of formal quadratic forms.

For *any* input `rho_RMA`, with arbitrary quantum memory `M`, the
flag in (3) is independent of `RM`, and consequently

\[
I(R:Y\mid M)=\beta I(R:A\mid M).
\tag{4}
\]

Let `U_M:E->Y L_env` be any Stinespring isometry for the postprocessing
`mathcal M`.  Invariance of conditional mutual information under that
isometry and its chain rule yield the stronger exact identity

\[
\boxed{
I(R:E\mid M)
=\beta I(R:A\mid M)
 +I(R:L_{\rm env}\mid MY).
}\tag{5}
\]

The final term is nonnegative.  It is the information lost when the
actual environment is reduced to the flagged erasure-copy environment.
Dropping it recovers a valid but generally loose heralded-erasure bound.

## 2. Physical-site chain rule with one fixed reference

Let `omega^(i-1)` be the state obtained by applying the physical noise
isometries to sites `1,...,i-1` of the *same* purified input.  Its systems
include `R,B_<i,E_<i,A_i,A_>i`.  Define

\[
u_i:=I(R:A_i\mid A_{<i})_{\rm initial},\qquad
v_i:=I(R:A_i\mid E_{<i})_{\omega^{(i-1)}}.
\tag{6}
\]

The two terms are evaluated in the stated states.  No copy of an
already consumed physical prefix is introduced.  Since the initial
`RA_1...A_L` is pure,

\[
\sum_{i=1}^L u_i=I(R:A_1...A_L)=2S.
\tag{7}
\]

Apply (5) at step `i` with memory `M=E_<i`, and write

\[
\zeta_i:=I(R:L_i\mid E_{<i}Y_i)\ge0.
\tag{8}
\]

Later trace-preserving noise on the remaining sites does not alter any
marginal in this expression.  The final environmental chain rule
therefore gives

\[
\begin{split}
\delta_L:=I(R:E_1...E_L)
&=\sum_i I(R:E_i\mid E_{<i})\\
&=\beta\sum_i v_i+\sum_i\zeta_i.
\end{split}\tag{9}
\]

Define the *physical-prefix memory replacement difference*

\[
\mathfrak M_L:=\sum_i(u_i-v_i),\qquad
\mathfrak Z_L:=\sum_i\zeta_i\ge0.
\tag{10}
\]

No sign of `mathfrak M_L` is assumed.  In general, a channel on the
conditioning memory does not monotonically change conditional mutual
information, so its individual terms cannot be omitted merely by data
processing.  Equations (7)--(10) prove

\[
\boxed{\delta_L=\beta(2S-\mathfrak M_L)+\mathfrak Z_L.}\tag{11}
\]

For the actual parameter, the exact score identity is

\[
\boxed{
T_2=S-2\delta_L
=-\frac1{15}S+\frac8{15}\mathfrak M_L-2\mathfrak Z_L.
}\tag{12}
\]

This equation holds for every physical input, and hence for every full
singlet code, at every input rank.  It never changes the purifier from
one prefix to the next.

### Consequence: the memory difference is necessarily extensive on positive-rate optimizers

Since `mathfrak Z_L>=0`,

\[
\boxed{\mathfrak M_L\ge\frac{15T_2+S}{8}.}\tag{13}
\]

For any input with `T_2>=0`, also `S>=T_2`, because the environmental
mutual information is nonnegative.  Hence

\[
\mathfrak M_L\ge2T_2.\tag{14}
\]

In particular, the inherited `a_L/L->R_*>0` implies that optimizing
complete-singlet inputs have `mathfrak M_L=Omega(L)`.  It is therefore
impossible to replace the actual quantum prefix correction by an
all-input `o(L)` cost.  Combining that false replacement with the valid
erasure-copy inequality would incorrectly prove `R_*=0`.

This is a rigorous reason that entropy accumulation cannot be invoked
merely by observing independent physical noise.  A valid accumulation
theorem must retain the large quantum preparation memory or prove a
tradeoff between that memory difference and the positive surplus
`mathfrak Z_L`.

## 3. What the singlet constraints do and do not remove

For the complete singlet encoder `V_L`,

\[
V_L^\dagger\sigma_i^aV_L=0
\quad(i=1,...,L;\ a=x,y,z).
\tag{15}
\]

Indeed the compressed vector operator is invariant under collective
SU(2), while the only invariant three-vector is zero.  Applying (15)
coefficientwise on an arbitrary logical reference shows

\[
\rho_{RA_i}=\rho_R\otimes I/2.
\tag{16}
\]

Thus `I(R:A_i)=I(R:E_i)=0` at every site.  The first term of the chain
vanishes, but the conditional terms `v_i` with `i>1` need not vanish.

If `H(w)=H(4/5,1/15,1/15,1/15)`, every one-site Pauli environment has
that fixed spectrum.  Define total correlation, also with quantum
conditioning, by

\[
\begin{split}
\operatorname{TC}(E^L)&=\sum_i S(E_i)-S(E^L),\\
\operatorname{TC}(E^L\mid R)&=\sum_i S(E_i\mid R)-S(E^L\mid R).
\end{split}\tag{17}
\]

Equation (16) then implies the exact reference-synergy identity

\[
\boxed{\delta_L=
\operatorname{TC}(E^L\mid R)-\operatorname{TC}(E^L).}\tag{18}
\]

For a joint code supported in `M_(n,0) tensor M_(n,0)`, all one-site
compressions in the first half vanish even with the *whole second
logical block* in the reference.  Therefore, after applying the actual
second-block environment map,

\[
\rho_{R E_i F^n}=\rho_{R F^n}\otimes\rho_{E_i}.
\tag{19}
\]

The same chain and TC identities remain valid conditional on `F^n`.
They still contain an arbitrarily large quantum conditioning memory.
Small one-site information is therefore not small collective leakage,
and it also gives no lower bound on collective leakage without a
quantitative all-code synergy theorem.

There are higher exact linear singlet constraints.  For example,

\[
\sum_{j\ne i}V_L^\dagger
 (\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)V_L=-3I,
\tag{20}
\]

obtained by applying the total-spin operator to the code.  Such linear
relations constrain moments of the same input code.  They do not
control the conditional logarithms in (8), (10), or (18).  Deriving a
uniform entropy comparison from these simultaneous relations is the
remaining nontrivial task.

### A Bob-side form of the same positive surplus

In the pure step-`i-1` hybrid, let
`M_i=B_<i A_>i` be all other remaining physical sites.  Conditional
mutual-information duality on the pure state gives

\[
v_i=I(R:A_i\mid M_i).
\tag{20a}
\]

The single-site information loss, using purity before and after the
isometry, is

\[
I(R:E_i\mid E_{<i})
=v_i-I(R:B_i\mid M_i).
\tag{20b}
\]

Attach a classical branch flag `X_i`, equal to `0` for the identity
branch of probability `eta` and `1` for the replacement branch of
probability `beta`.  The flag is independent of `RM_i`; conditioned on
the replacement branch, `B_i=I/2` is independent of that memory and
reference.  Consequently

\[
I(R:B_iX_i\mid M_i)=\eta v_i.
\tag{20c}
\]

Forgetting `X_i` produces the actual physical depolarizing output.
The chain rule and (8), (20b) give another exact description of its gap:

\[
\boxed{
\zeta_i=\eta v_i-I(R:B_i\mid M_i)
=I(R:X_i\mid M_iB_i)\ge0.
}\tag{20d}
\]

Thus the positive term to be used in an all-code converse is a
conditional-information convexity gap for the *actual* depolarizing
mixture.  It is not obtained by replacing the quantum memory with a
classical record.

### A strict obstacle to substituting a quadratic contraction coefficient

It is invalid, for arbitrary quantum memory, to strengthen (20c) to
`I(R:N_eta(A)|M)<=eta^2 I(R:A|M)`.  This remains invalid if one only adds
the constraint `rho_RA=rho_R tensor I/2`.

To prove this, first take the three-qubit pure state

\[
|\psi_p\rangle_{RMA}
=\sqrt{1-p}|000\rangle+\sqrt p|111\rangle,
\quad0<p<1/2.
\tag{20e}
\]

Its input conditional mutual information is `h_2(p)`.  Put
`a=(1+eta)/2`, `b=(1-eta)/2`.  The depolarized joint state has two
uncoupled eigenvalues `b(1-p),bp`, and a two-by-two block

\[
\begin{pmatrix}
 a(1-p)&\eta\sqrt{p(1-p)}\\
 \eta\sqrt{p(1-p)}&ap
\end{pmatrix}.
\tag{20f}
\]

The block trace is `a` and determinant
`(a^2-eta^2)p(1-p)`.  Its small eigenvalue is

\[
\lambda_-(p)=\frac{a-\sqrt{a^2-4(a^2-\eta^2)p(1-p)}}2
=\frac{a^2-\eta^2}{a}p+O(p^2).
\tag{20g}
\]

The marginal `MA` is classical on `M`, with conditional pure-input
output entropy `h_2(a)`.  Therefore

\[
I(R:B\mid M)=h_2(p)+h_2(a)-S(RMB).
\tag{20h}
\]

The small eigenvalues in (20f) and the uncoupled `bp` contribute
`[1-eta^2/a]p log_2(1/p)+O(p)` to the entropy above `h_2(a)`; the two
eigenvalues with positive limits contribute only `O(p)` corrections.
As `h_2(p)=p log_2(1/p)+O(p)`, this proves

\[
\boxed{
\lim_{p\downarrow0}\frac{I(R:B\mid M)}{I(R:A\mid M)}
=\frac{2\eta^2}{1+\eta}
=\frac{121}{195}>\frac{121}{225}=\eta^2.
}\tag{20i}
\]

This limiting strict inequality is an analytic counterexample, with no
numerical entropy evaluation required.

Finally append a uniform four-valued classical flag `K` to the
conditioning memory and conditionally conjugate `A` by the four Pauli
operators.  The Pauli average gives exactly
`rho_RA=rho_R tensor I/2`.  Conditioning on `K` preserves both input
and output conditional mutual information, because depolarization is
Pauli covariant and each conditioned state is unitarily equivalent to
the original one.  Hence (20i) survives this single-site privacy
constraint.  This example is **not claimed to be a physical prefix
hybrid of a complete singlet code**.  It proves that single-site privacy
and a fixed one-site marginal alone do not supply the desired stronger
contraction.  The full actual-code compatibility remains essential.

## 4. An exact mixed-sign relative-entropy dictionary on the complete input

Let `d=dim M_(n,0)` and `pi=I/d`.  Set

\[
\sigma_B=K_n(\pi),\qquad\sigma_E=K_n^c(\pi).
\tag{21}
\]

All input states obey `rho<=d pi`.  Complete positivity gives

\[
K_n(\rho)\le d\sigma_B,\quad K_n^c(\rho)\le d\sigma_E.
\tag{22}
\]

Thus their supports are contained in the corresponding reference
supports, including when the environmental reference is singular.
All logarithms below are taken on these fixed supports; the relative
entropies are finite.

The physical permutation group `S_n` acts irreducibly on the complete
singlet multiplicity as the Specht representation `[n/2,n/2]`.  The
Pauli dilation is permutation covariant, with physical permutations on
Bob and permutation of equal-weight Pauli words on the environment.
Both reference states in (21) commute with their output group actions.
Their supports and their logarithms are therefore invariant.  Pulling
back each logarithm through the covariant channel gives an operator
commuting with the irreducible input group.  Schur's lemma proves

\[
K_n^*(\log_2\sigma_B)=-S(\sigma_B)I,\quad
(K_n^c)^*(\log_2\sigma_E)=-S(\sigma_E)I.
\tag{23}
\]

The scalar is fixed by taking expectation in `pi`.  It follows that
the cross entropy against either reference output is input independent:

\[
\begin{split}
S(K_n\rho)&=S(\sigma_B)-D(K_n\rho\Vert\sigma_B),\\
S(K_n^c\rho)&=S(\sigma_E)-D(K_n^c\rho\Vert\sigma_E),\\
S(\rho)&=\log_2d-D(\rho\Vert\pi).
\end{split}\tag{24}
\]

Hence

\[
\boxed{
T_2(\rho,K_n)-T_2(\pi,K_n)
=D(\rho\Vert\pi)
 +2D(K_n^c\rho\Vert\sigma_E)
 -2D(K_n\rho\Vert\sigma_B).
}\tag{25}
\]

The product input representation of `S_n tensor S_n` is irreducible,
so the same argument holds for `K_n tensor K_n` with reference
`pi tensor pi`.  Define the mixed-sign functional

\[
\mathfrak B_n(\rho)=D(\rho\Vert\pi)
 +2D(K_n^c\rho\Vert\sigma_E)
 -2D(K_n\rho\Vert\sigma_B),
\quad C_n=\max_\rho\mathfrak B_n(\rho).
\tag{26}
\]

Then

\[
a_n=T_2(\pi,K_n)+C_n,\qquad
\boxed{G_n=C_n^{(2)}-2C_n.}\tag{27}
\]

H is exactly approximate tensorization of this *particular*
mixed-sign relative-entropy functional.  The linear reference terms
really cancel, but there is no resulting convexity, concavity, or
general tensorization theorem.  Positive-coefficient quantum
Brascamp--Lieb duality cannot be applied by silently moving the
negative receiver term to an allowed positive coefficient.

## 5. The actual two-block excess in the new dictionary

For a joint logical state `tau_AC`, use its single global purifier `R`
to compute `mathfrak M_AC,mathfrak Z_AC` along all `2n` physical sites,
in first-block-then-second-block order.  Compute the corresponding
local quantities `mathfrak M_A,mathfrak Z_A` with the canonical local
purifier `RC`, and `mathfrak M_C,mathfrak Z_C` with local purifier `RA`.
These are precisely the purifiers required for the *local marginal*
coherent informations.  They are not silently identified with `R`.

Define the differences

\[
\Delta\mathfrak M=\mathfrak M_{AC}-\mathfrak M_A-\mathfrak M_C,
\qquad
\Delta\mathfrak Z=\mathfrak Z_{AC}-\mathfrak Z_A-\mathfrak Z_C.
\tag{28}
\]

Apply (12) to these three inputs and subtract.  The exact result is

\[
\boxed{
\Gamma_n(\tau)
=\frac1{15}I(A:C)
 +\frac8{15}\Delta\mathfrak M-2\Delta\mathfrak Z.
}\tag{29}
\]

Consequently H is exactly the actual-channel tradeoff

\[
\boxed{
\frac8{15}\Delta\mathfrak M-2\Delta\mathfrak Z
+\frac1{15}I(A:C)
\le s_n(\tau_A)+s_n(\tau_C)+e_n.
}\tag{30}
\]

Each individual `mathfrak Z` is nonnegative, but their difference
`Delta mathfrak Z` need not be dropped as if it had a proved favorable
sign.  Likewise the local and joint memory terms have different, stated
purifiers.  Equation (30) identifies the precise additional tradeoff
that must be proved, beyond the one-site erasure-copy inequality and
the singlet moment identities.  It has not been proved here.

Equations (12), (18), (25), and (29) are complementary exact descriptions
of the same actual-channel problem: memory accumulation and coherent
surplus, environmental reference synergy, a mixed-sign relative entropy
constant, and its optimized two-block excess.  Their derivation is
rigorous; bounding the last excess by an effective sublinear remainder
remains open.
