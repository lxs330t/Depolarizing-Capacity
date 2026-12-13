# Independent C22 audit of the actual born kernel and common filtration

This is an independent algebraic and entropy audit of root R22.1--21 and
kernel B22.25--75, with the common-filtration improvement communicated by
root. It does **not** prove an effective actual `G` tail. All logarithms in
entropies are base two. All claims below are finite dimensional unless an
explicit all-`n` bound is given.

## CA22.1. Vectorization, the true bath, and the Schur complement

Let `A_mu:A_r -> B_d` be a minimal set of `dr` Kraus operators of a
full-Choi-rank channel. Fix the row index `(b,a)` and the convention

\[
 T_{(b,a),\mu}=\overline{(A_\mu)_{b,a}}.
\]

For an arbitrary matrix `X`, direct multiplication, with no assumption
that `X` is real, gives

\[
 [T^\dagger(I_B\otimes X)T]_{\mu\nu}
 =\sum_{b,a,c}(A_\mu)_{ba}X_{ac}
                \overline{(A_\nu)_{bc}}
 =\operatorname{Tr}A_\mu X A_\nu^\dagger.
 \tag{CA22.1}
\]

Consequently `H=TT^dagger=bar J`, in this fixed ordering, and
`Tr_B H=I_A`. The conjugation in root R22.10 and kernel B22.43 is correct.
It cannot be dropped by assuming the density matrix is real.

For a true, possibly nonminimal bath, Stinespring uniqueness supplies a
fixed isometry `J:E_min -> E_true`, independent of the input and of its
purification. For every joint input `rho_RA`,

\[
 (\mathrm{id}_R\otimes K^c_{\rm true})(\rho_{RA})
 =(I_R\otimes J)(\mathrm{id}_R\otimes K^c_{\min})(\rho_{RA})
                  (I_R\otimes J^\dagger).
 \tag{CA22.2}
\]

Thus this minimal representation preserves all reference correlations,
coherences and nonzero bath spectra. It is not Pauli-label dephasing.
Kernel projectors must be interpreted on the **common canonical bath
support**. Permanently unused directions in an oversized true bath never
get populated and are excluded from inverses.

Take `P=supp rho`, `Q=I-P`, and let `iota_Q:B tensor Q -> B tensor A`
be the inclusion. When `Q=0` all newborn terms are zero and the following
construction has its empty-space interpretation. Otherwise

\[
 M_Q=\iota_Q^\dagger H^{-1}\iota_Q,\quad
 S_Q=M_Q^{-1},\quad
 W_Q=T^{-1}\iota_Q,\quad
 J_Q=W_QM_Q^{-1/2}.
\]

Then `W_Q^dagger W_Q=M_Q` and `J_Q` is an isometry. Since `rho_P>0`,

\[
 \ker K^c(\rho)=\{v:(I_B\otimes P)Tv=0\}
               =T^{-1}(B\otimes Q).
\]

For every matrix `sigma`,

\[
 J_Q^\dagger K^c(\sigma)J_Q
 =S_Q^{1/2}(I_B\otimes Q\sigma Q)S_Q^{1/2}.
 \tag{CA22.3}
\]

Block inversion of `H` proves

\[
 S_Q=H_{QQ}-H_{QP}H_{PP}^{-1}H_{PQ}.
 \tag{CA22.4}
\]

The signs, inverse placements and side on which the square roots occur in
R22.11--19 are therefore correct. The map
`Psi_Q(X)=S_Q^(1/2)(I_B tensor X)S_Q^(1/2)` is CP and trace
nonincreasing, because (CA22.3) is a compression of a CPTP complement.
Equivalently `Tr_B S_Q<=I_Q`. If `H>=c I/d_B`, the inverse order gives
`S_Q>=c I/d_B`, hence `c I_Q<=Tr_B S_Q<=I_Q`. For the actual physical
channel `c=(4p/3)^n` is valid. The exponentially small lower bound is not
a dimension-independent information inequality.

For the newborn source ambiguity
`Omega(C,D)=H(C)+H(D)-H(C+D)`, the two actual bath matrices are fixed
isometric copies of `Psi_Q(C_A,e)` and `Psi_Q(C_A,f)`. Therefore R22.19
is an exact identity. Trace bounds or Schur-complement associativity do
not by themselves compare the resulting conditional entropies at two
different supports.

## CA22.2. The triangle direction and the finite-time terms

From Stinespring covariance `W U_A=(U_B tensor U_E)W`, coefficient
comparison in the convention (CA22.1) yields

\[
 U_E T^\dagger=T^\dagger(\overline{U_B}\otimes U_A).
 \tag{CA22.5}
\]

No conjugation belongs on `U_A` in this formula. The receiver's physical
permutation matrices happen to be real; the singlet's adapted input basis
need not be real.

For the actual word-birth subspaces,

\[
 \mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A),\qquad
 \dim P_j^E=d_B\dim P_j^A.
 \tag{CA22.6}
\]

If `i<j`, vectors in `P_j^E` are orthogonal to
`T^dagger(B tensor S_(j-1)^A)`, so

\[
 (I_B\otimes P_i^A)TP_j^E=0.
\]

Thus `T`, with input-birth rows and environment-birth columns, is **lower
triangular**; `T^dagger` is upper triangular. Its square diagonal blocks
`T_j` are invertible. Cholesky elimination on the prefix through `j`
gives

\[
 T_jT_j^\dagger
 =H_{jj}-H_{j,<j}H_{<j,<j}^{-1}H_{<j,j}.
 \tag{CA22.7}
\]

An empty eliminated prefix for `j=0` contributes zero. This verifies
B22.47--52 analytically, independent of the finite diagnostic scripts.

Let `A_A,j` be the leading input birth matrix on an individual's own
filtration. Projection of the Poisson series gives

\[
 A_{E,j}=T_j^\dagger(I_B\otimes A_{A,j})T_j.
 \tag{CA22.8}
\]

This is a leading-order formula only. With
`T_ij=(I_B tensor P_i^A)TP_j^E`, the exact positive-time formula is

\[
 P_j^E K^c(\rho(t))P_j^E
 =\sum_{i,k\ge j}T_{ij}^\dagger
 (I_B\otimes P_i^A\rho(t)P_k^A)T_{kj}.
 \tag{CA22.9}
\]

Both higher diagonal blocks and higher off-diagonal coherences matter.
They are not generally positive summands separately. Deleting them is
not a channel approximation justified by positivity. In particular the
nearest-neighbor property below is a property of the physical generators,
not of `T`: the latter may have every lower block nonzero.

The normalized map of B22.55 is also correct. If
`R_j=Tr_B(T_jT_j^dagger)>0`, then

\[
 \widetilde\Psi_j(X)
 =T_j^\dagger[I_B\otimes(R_j^{-1/2}XR_j^{-1/2})]T_j
\]

is CPTP, and the normalized birth input is tilted to
`R_j^(1/2) A_A,j R_j^(1/2)/Tr(R_j A_A,j)`. It is not generally
`A_A,j/Tr A_A,j`. Its positive inverse on its image does not assert a
trace-preserving physical recovery on the whole environment.

The actual cat construction in B22.60--75 gives the appropriate warning:
the first-birth effect can be superpolynomially small even for inputs
whose score deficit is only polylogarithmic. Its quadratic data-processing
step is valid for the displayed possibly non-Hermitian cross operator:
apply the measurement to the full positive `2 by 2` operator block and
take its Schur complement. Probability weighting must remain present.
This does not contradict a properly weighted amortized bound.

## CA22.3. Faithfulness and exactly what the entropy residual proves

For an individual's own filtration, every nonzero birth increment is
spanned by actual words of length exactly `j` after projection. All
permitted physical rates are strictly positive. Therefore the positive
sum defining `A_X,j` is faithful on `P_j^X`. For every `t>0`, the Poisson
series gives

\[
 P_j\rho_X(t)P_j\succeq e^{-\lambda t}t^j A_{X,j}>0.
\]

The normalized block has a faithful analytic limit at zero on that
individual filtration. The entropy expansion is a fixed-dimensional
statement. There is no uniform bound on its derivatives, inverse minimum
eigenvalue, radius, or dependence on a rank-repair parameter.

For **any** projectors summing to the full support, put
`q_j=Tr P_j rho`, `rho_j=P_j rho P_j/q_j`. Pinching gives

\[
 S(\rho)-\sum_jq_jS(\rho_j)
 =H(q)-D(\rho\|\sum_jP_j\rho P_j)
 =I(J:R_\rho)\in[0,\log_2r].
 \tag{CA22.10}
\]

The last equality uses an auxiliary full purifier of `rho`; after the
projective outcome each conditional bipartite pure state has equal
entropies. An original reference before an unrecorded shuffle need not be
that purifier. This representation does not implement a simultaneous
legal input pinching for both the channel and its complement.

For the score, Bob is faithful at positive physical noise and no Bob birth
decomposition is needed. With `hat S_X=sum q_j S(rho_j)`,

\[
 d_\rho(t):=\widehat t_\rho(t)-t(\rho(t))
 =[S(\rho_A)-\widehat S_A]
   +2[S(\rho_E)-\widehat S_E]\in[0,3\log_2r].
 \tag{CA22.11}
\]

This proves the claimed error estimate but provides no sign for the
resulting hat loss or hat joint-minus-product comparison.

## CA22.4. Common filtration: the sharper bound and its limitation

Use the joint channel `F=K_n tensor K_n`, exact optimizers `tau,alpha`,
and the external legal product `sigma=alpha tensor alpha`. Construct one
filtration from

\[
 P_0^A=\operatorname{supp}(\tau+\sigma),\qquad
 \mathcal S_j^A=\operatorname{span}_{\ell(g)\le j}U_gP_0^A,
 \quad \mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).
 \tag{CA22.12}
\]

No marginal condition relating `alpha` and `tau` is required. There are
at most `r=2n-1` nonzero increments. Initially both states are entirely in
the same `j=0` layer. Define

\[
 \widehat L_\rho(t)=t_F(\rho)-\widehat t_\rho(t),\quad
 \widehat W_n=\widehat L_\tau-\widehat L_\sigma.
\]

The physical product shuffle obeys
`t_F(sigma(t))=2t_K(P_t alpha)`, so these are the same actual comparison
and external local optimizer as before. From (CA22.11),

\[
 W_n(t)-\widehat W_n(t)=d_\tau(t)-d_\sigma(t),\quad
 |W_n(t)-\widehat W_n(t)|\le3\log_2(2n-1).
 \tag{CA22.13}
\]

For any modified horizon `u_m=(m-1)psi(m)` with
`B_psi(n)=4 sum_j exp[-psi(2^j n)]<infinity`,

\[
 \boxed{\left|T_G(n)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(u_{2^jn})}{2^{j+1}n}\right|
 \le B_\psi(n)+\frac{3\log_2n+6}{n}.}
 \tag{CA22.14}
\]

Indeed `log(2m-1)<=log m+1`, `sum 2^-j=2`, and `sum j2^-j=2`.
At `psi(m)=ln m`, `B_psi=8/n`, giving
`(3log_2 n+14)/n`. Finite sums first, then the inherited actual gain
summability and the summable displayed errors, justify convergence. In
particular the hat series is absolutely convergent. These constants and
the symmetry of the error were independently checked.

**The common-filtration tradeoff:** individually `A_tau,j` or
`A_sigma,j` need not be faithful on a common `P_j`. Only their sum, or a
positive soft mixture's leading matrix, is automatically faithful there.
Already on the two-dimensional actual `A_4`, a common `P_0=I` may contain
two different pure starting states. Each one's `j=0` block is initially
rank one and gains an internal eigenvalue under a physical swap. Its
entropy can contain a `t log(1/t)` term *within the common block*.
Thus common alignment does not preserve the individual's zero-time
analytic entropy conclusion of B22.35. At strictly positive time all
states are faithful on their full canonical supports, so the finite-time
block formulas remain valid. The common residual theorem (CA22.14)
uses no zero-time analyticity assumption and is unaffected.

## CA22.5. The exact nearest-neighbor dynamics retain quantum blocks

For an actual transposition, `U_e=U_e^dagger=U_e^-1` and
`U_e S_j subset S_(j+1)`. Taking adjoints proves

\[
 P_i^XU_e^XP_j^X=0\quad(|i-j|>1),\qquad X=A,E.
 \tag{CA22.15}
\]

Taking the adjoint of (CA22.5), and using that the transpositions are
Hermitian, gives `TU_e^E=(bar U_e^B tensor U_e^A)T`. Let the latter
operator's birth blocks be `D_ij^e`. In its `(j,j+1)` block, lower
triangularity and tridiagonality leave exactly one term on each side:

\[
 D_{j,j+1}^eT_{j+1}
 =T_j(P_j^EU_e^EP_{j+1}^E).
 \tag{CA22.16}
\]

B22.59 has the correct upper-neighbor direction. General other blocks
of the identity have more terms and cannot be simplified in this way.

To see the actual dynamic burden, define every operator block
`X_jk=P_j rho_X(t)P_k` and `U_e,ji=P_j U_e P_i`. The exact generator is

\[
 \dot X_{jk}
 =\sum_e r_e\!\sum_{\substack{|i-j|\le1\\|l-k|\le1}}
 U_{e,ji}X_{il}U_{e,kl}^{\dagger}-\lambda X_{jk}.
 \tag{CA22.17}
\]

This is nearest-neighbor evolution on the **two indices** of a block
matrix. The diagonal equations depend on the off-diagonal blocks
`X_il`; the numbers `q_j=Tr X_jj` do not form a closed classical birth
chain. The within-block dimensions can still be exponential.

For `t>0`, differentiation of the entropy perspective gives

\[
 \widehat{\mathcal E}_X(\rho(t))
 :=\frac{d}{dt}\widehat S_X(t)
 =-\sum_j\operatorname{Tr}\dot X_{jj}
                      \log_2(X_{jj}/q_j).
 \tag{CA22.18}
\]

The `1/ln 2` and `dot q_j` contributions cancel inside each normalized
block; (CA22.17) is to be substituted without dropping its coherences.
The exact common-filtration signed flux is

\[
 \widehat{\mathcal J}_F(\rho(t))
 =\widehat{\mathcal E}_A+2\widehat{\mathcal E}_E
                         -2\mathcal E_B,
\]
\[
 \widehat W_n(v)-\widehat W_n(u)
 =\int_u^v[\widehat{\mathcal J}_F(\tau(t))
           -\widehat{\mathcal J}_F(\sigma(t))]dt.
 \tag{CA22.19}
\]

Use improper limits if `u=0`; finite entropy and the exact endpoint
representation ensure the limit exists. The individual hat productions
are not asserted nonnegative or nonincreasing: pinching generally does
not commute with the shuffle. For the unpinched entropy, in contrast,
centrality and DPI give the valid shape constraint

\[
 \mathcal E_X(\rho_s)
 =\sum_er_eD(U_e\rho_sU_e^\dagger\|\rho_s)\ge0,
 \qquad \mathcal E_X(\rho_{s+t})\le\mathcal E_X(\rho_s).
 \tag{CA22.20}
\]

This also holds with arbitrary quantum memory. It does not order the
signed combination, or its differences at two independently optimized
inputs.

## CA22.6. A strict diagnosis: almost the whole gain can remain in one block

The inability of birth counts alone to close the converse can be made
quantitative within the actual complete-singlet model. Set

\[
 \alpha_\epsilon=(1-\epsilon)\alpha+\epsilon\omega_n,\quad
 \tau_\epsilon=(1-\epsilon)\tau
                   +\epsilon(\omega_n\otimes\omega_n),\quad
 \sigma_\epsilon=\alpha_\epsilon\otimes\alpha_\epsilon.
 \tag{CA22.21}
\]

All three states are full rank on their legal domains. The common root
span of `tau_epsilon,sigma_epsilon` is the entire joint input, so the
word-birth filtration has exactly **one** layer, `P_0=I`, at A and E.
The entropy residual is zero, and all nearest-neighbor statements become
vacuous. No state has been replaced outside the legal complete singlet.

The actual dimension bounds are `log dim A<=n`, `log dim B=n`,
`log dim E<=2n` for one block, giving the score continuity bound
`|t(rho)-t(eta)|<=7n delta+5h_2(delta)`. For the joint channel replace
`n` by `2n`. Therefore

\[
 \boxed{\left|[t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)]-G_n\right|
 \le28n\epsilon+15h_2(\epsilon).}
 \tag{CA22.22}
\]

For `epsilon=n^-3` the right side is `O(n^-2)` (the binary entropy term
is smaller, `O(log n/n^3)`). Thus almost the entire original optimizing
gap can reside in the unique within-birth block of legal almost
optimizers. This is not a counterexample to a vanishing `G` tail. It
proves that counting birth layers, or imposing only their adjacency,
does not remove the substantive signed within-block entropy problem.

## CA22.7. First missing inequality and the horizon consequence

A once-paid binary-root information budget is useful only for comparisons
of the **same full** terminal cq experiment on a common tree. It does not
automatically compare the actual two-state flux (CA22.19). C22.57--66
already provide a legal actual-noise example where root divergence is
`O(log n)` but the accumulated difference of actual flag information and
signed score loss is extensive. That example has extensive comparator
regret and a selected disjoint-pair law, so it does not refute a correctly
regret-sensitive, physically weighted uniform-shuffle inequality.

For clarity, the first missing layer estimate can now be stated on
explicit operators, rather than only on a scalar `G`. For common birth
blocks of the actual joint and external product trajectories, substitute
the exact block generator (CA22.17), including its coherences, in

\[
 \begin{aligned}
 \mathcal F_n(s,\Delta)
 &:=\int_s^{s+\Delta}
 [\widehat{\mathcal J}_F(\tau_t)
  -\widehat{\mathcal J}_F(\sigma_t)]\,dt,\\
 \widehat{\mathcal J}_F(\rho_t)
 &:=-\sum_{X=A,E}c_X\sum_j
 \operatorname{Tr}\dot X^{\rho}_{jj}
                  \log_2(X^{\rho}_{jj}/q^{\rho}_j)
       -2\mathcal E_B(\rho_t),\\
 c_A&=1,\qquad c_E=2.
 \end{aligned}
 \tag{CA22.23}
\]

The environment blocks in this expression must satisfy the actual
triangular relation (CA22.9), its tilted leading map, and (CA22.16).
What is **not known** is a sublinear, compatible amortized bound on the
positive signed flux in (CA22.23), including external local
reoptimization regret. Neither tridiagonality nor a trace bound on
`R_j` supplies it. Replacing (CA22.23) by its absolute summands incurs
extensive costs already before the long mixing time.

An acceptable closure would construct an independently defined,
nonnegative retained-boundary defect `V_l` on this common physical cut
tree, and prove, for each whole slab of duration at most `theta n`,

\[
 V_l\le A V_{l-1}+C_1n^\beta,\quad
 V_0\le C_0n^\beta,\quad
 \widehat W_n(u_n)\le V_{L_n},\qquad \beta<1.
 \tag{CA22.24}
\]

`V_l` cannot be defined as an unknown future gain or obtained by charging
the same root divergence afresh at each cut. It must pay the actual
within-block log terms and comparator regret in (CA22.23). Equation
(CA22.24) is the **missing** operator/entropy bridge, not a theorem proved
by this audit. No `beta<1` has been established for the actual optimizer.

Once such a physical defect theorem exists, the earlier scale calculation
has a sharp explicit consequence. Put `theta=1/(8e)`,

\[
 A_*:=\max\{2,A\},\quad
 \kappa=\ln A_*/\theta,\quad
 c=\frac{1-\beta}{1+\kappa},\quad
 C'=A_*\left(C_0+\frac{C_1}{A_*-1}\right).
\]

At `u_n=c(n-1)ln n`, `L_n<=1+(c/theta)ln n`, so
`V_L<=C'n^(1-c)` and the true-shuffle mixing error is at most
`8n^(1-c)`. Consequently, **conditionally** on the actual defect
theorem, the explicit effective bound is

\[
 T_G(n)\le
 \frac{(C'+8)n^{-c}}{2-2^{1-c}}
 +E_{\rm graph}(n)+E_{\rm event}(n)
 +\frac{3\log_2n+6}{n}.
 \tag{CA22.25}
\]

The last term is needed when the recurrence bounds the common-filtration
hat score rather than the true score; it is absent if it directly bounds
the true score. Every fixed finite per-**slab** amplification `A` is
allowed. An amplification per elementary event is not covered. This
conditional implication has been checked independently; the actual
sublinear forcing hypothesis has not been proved.

## Audit disposition

* Pass: actual newborn Schur complement, the full-reference minimal-bath
  representation, vectorization conjugations, lower triangle, leading
  and finite-time environment formulas, normalized spectral tilt, and
  upper-neighbor covariance recurrence.
* Pass with the stated scope: individual-filtration leading faithfulness,
  fixed-path support entropy asymptotics, logarithmic entropy residual,
  and the common-filtration symmetric error improvement.
* Required limitation: common alignment can reintroduce internal support
  births in an individual block; positive-time validity does not imply
  uniform zero-time analytic control.
* Still open: actual signed within-block/coherence flux and compatible
  external reoptimization. The new algebra is a precise representation
  of this missing mechanism, not a converse by itself.

`verify_cross_audit.py` supplies an independent finite convention check
using genuinely complex Kraus operators, density matrices and adapted
bases: 12 generic full-Choi cases, three complex-basis covariant qutrit
cases, and the actual `A_4` common-root singularity example. The maximum
generic algebra error was below `2.1e-14`; all checks passed. These are
convention diagnostics, not physical all-`n` certificates. In particular
the generic channels are not claimed to be singlet depolarizing channels.
The all-`n` content is the analytic argument above.

