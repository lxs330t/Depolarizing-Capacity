# A22 — central future histories, binary coherence and explicit recovery witnesses

All logarithms are base 2. The physical channel and optimization domains are
those frozen in `../TARGET.md`. This file proves all-block **interfaces** for
the actual histories, including arbitrary retained quantum memory. It does
not prove an effective upper bound for `G_n` or its tail.

## A22.1. The actual central convolution removes noncommutative order corrections

Let `G=S_n` (or `S_n x S_n` on two blocks), and let `U_g^X` be its actual
physical representation on `X=A,B,E`. The full true complement is included:
permuting physical sites permutes the entire Pauli error-label bath and
preserves the physical weights. Tensor an untouched quantum memory `C` into
`X` if needed; then every unitary below is `U_g^X tensor I_C`.

Let `mu` be a conjugation-invariant probability distribution on `G` and set

\[
 P_X(Z)=\sum_g\mu(g)U_g^X ZU_g^{X\dagger}.
 \tag{A22.1}
\]

For each `h`, substitution `g -> h^-1 g h` gives

\[
 P_X\operatorname{Ad}_{U_h^X}
 =\operatorname{Ad}_{U_h^X}P_X.
 \tag{A22.2}
\]

Fix one actual transposition `e`, write `U=U_e^X` with `U^2=I`, and define the
binary pinching

\[
 M_e(Z)=\tfrac12(Z+UZU^\dagger),\qquad \sigma=M_e\rho.
 \tag{A22.3}
\]

Introduce a fair bit `F` and an independent future history `Y~mu`, preserving
the full output `X`:

\[
 \Omega_{FYX}=
 \frac12\sum_{f,g}\mu(g)|fg\rangle\langle fg|
 \otimes U_gU^f\rho U^{f\dagger}U_g^\dagger.
 \tag{A22.4}
\]

No requirement is made that `U_g` commute with `U` for a particular history.
Evaluate the four entropies in `I(F:Y|X)`. Conditional on `Y=g`, undo `U_g`,
so `S(YX)=H(Y)+S(M_e rho)`. Conditional on `F=f`, averaging `Y` gives
`P(U^f rho U^f dagger)=U^f P(rho)U^f dagger` by (A22.2), and hence
`S(FX)=H(F)+S(P rho)`. Finally,
`S(FYX)=H(F)+H(Y)+S(rho)` and `S(X)=S(P M_e rho)`. Therefore

\[
 \boxed{
 Q_X(\rho;e,P):=I(F:Y|X)_\Omega
 =S(M_e\rho)+S(P\rho)-S(PM_e\rho)-S(\rho).
 }
 \tag{A22.5}
\]

This holds even with the complete additional quantum memory included in `X`.
It does not measure that memory or invoke a Markov approximation.

For the actual score `t=2S(B)-2S(E)-S(A)`, substitution yields

\[
 \boxed{
 t(PM_e\rho)-t(P\rho)-t(M_e\rho)+t(\rho)
 =Q_A+2Q_E-2Q_B.
 }
 \tag{A22.6}
\]

Thus a binary root event can be retained while the whole noncommuting future
is resummed into the actual central channel. The full quantum boundary state
still appears in (A22.5); only the explicit future history list has been
eliminated from the calculation.

### Why this applies to the real shuffle and its legal topology cutoff

The uniform-transposition walk has a conjugation-invariant one-step law.
Every convolution power, its Poisson mixture, and thus `P_(n,t)` are central.
For the short-slab cutoff in the root plan, the bad event "support graph has
a component of size >=k" is invariant under relabeling physical sites.
Mapping each bad word to the identity consequently preserves conjugation
invariance of the resulting permutation law. This does not make the
conditioned good histories independent; it only establishes (A22.2).

### Failure if centrality is dropped

For a general random-unitary future `P`, direct cq entropy evaluation gives

\[
 Q_X=S(M_e\rho)+\tfrac12\sum_{f=0}^1S(P(U^f\rho U^{f\dagger}))
 -S(PM_e\rho)-S(\rho).
 \tag{A22.7}
\]

The difference between the average middle entropy and `S(P rho)` is the
order correction. It can have either sign. One cannot drop it after
conditioning on a selected graph component or an adaptive history unless
the remaining law still satisfies the required covariance. The finite
verifier below gives an actual noncentral K4-input correction of about
`-0.327129792` bit.

## A22.2. A one-bit rooted relative-entropy ledger, including singular states

For any binary pinching, `rho <= 2 sigma`. Its entropy identity is

\[
 D(\rho\Vert\sigma)=S(\sigma)-S(\rho)=:C_e(\rho),
 \qquad 0\le C_e(\rho)\le1.
 \tag{A22.8}
\]

The first equality follows from `M_e(log sigma)=log sigma`; the upper bound
is the binary Holevo bound. All inverses and logarithms are restricted to the
actual support. No full-rank repair or lower eigenvalue is required.

Because `P M_e=M_e P`, the same identity after the future channel converts
(A22.5) into

\[
 \boxed{
 Q_X=D(\rho\Vert\sigma)-D(P\rho\Vert P\sigma)
 =C_e(\rho)-C_e(P\rho),\qquad 0\le Q_X\le1.
 }
 \tag{A22.9}
\]

For a genuine sequence of central future channels `P_1,...,P_L`, let
`rho_l=P_l ... P_1 rho_0` and `sigma_l=M_e rho_l`. Then the nonnegative
increments

\[
 q_l=D(\rho_{l-1}\Vert\sigma_{l-1})-
 D(\rho_l\Vert\sigma_l)
 \tag{A22.10}
\]

obey the exact depth-free identity

\[
 \sum_{l=1}^Lq_l=C_e(\rho_0)-C_e(\rho_L)\le1.
 \tag{A22.11}
\]

This is one retained root bit, read through an actual channel prefix at fixed
physical block length. It is not a license to charge one bit only for an
arbitrary number of newly created roots or for changing-length channel
readouts. The latter obstruction from Round21 remains in force.

For continuous future `P_t`, `C_e(P_t rho)` is nonincreasing and defines a
positive Stieltjes measure

\[
 \nu_{X,e}((s,t])=C_e(P_s\rho_X)-C_e(P_t\rho_X).
 \tag{A22.12}
\]

Its total mass is at most one, including possible singular behavior at time
zero. The actual score kernel is the signed measure
`nu_A+2nu_E-2nu_B`, of total variation at most five. This is a bounded
root-coherence representation of the rank boundary, not an entropy Taylor
expansion. It does not bound the number or common realizability of roots in
the optimized joint-minus-local comparison.

## A22.3. Uniform continuity of binary coherence needs no boundary dimension

For states `rho,rho'` on any finite-dimensional system, let
`delta=||rho-rho'||_1/2` and

\[
 g(\delta)=\delta+(1+\delta)h_2\!\left(\frac{\delta}{1+\delta}\right).
 \tag{A22.13}
\]

Then

\[
 \boxed{|C_e(\rho)-C_e(\rho')|\le\min\{1,g(\delta)\}.}
 \tag{A22.14}
\]

Here is a direct proof, including the cq/coherent support issue. If
`omega=p rho+(1-p)eta`, the mixing correction is exactly

\[
 pC_e(\rho)+(1-p)C_e(\eta)-C_e(\omega)
 =\chi(\{p,\rho;1-p,\eta\})-
 \chi(\{p,M_e\rho;1-p,M_e\eta\})\in[0,h_2(p)].
 \tag{A22.15}
\]

The lower inequality is data processing; the upper uses `chi<=h2(p)`.
For `delta>0`, let
`rho-rho'=delta(tau_+-tau_-)` be the Jordan decomposition into normalized
positive parts. The common state

\[
 \omega=\frac{\rho+\delta\tau_-}{1+\delta}
 =\frac{\rho'+\delta\tau_+}{1+\delta}
 \tag{A22.16}
\]

has two decompositions. Apply (A22.15) to each. Since the two convexity defects
each belong to `[0,h2(delta/(1+delta))]` and every `C_e(tau)` belongs to
`[0,1]`, subtraction gives (A22.14). The case `delta=0` is immediate.

An equivalent coherent-sector description uses
`W=Pi_+ tensor |0>+Pi_- tensor |1>`. Its marginal on the old system is
`M_e rho`, and `H(flag|old)_(W rho Wdagger)=-C_e(rho)`. The Jordan parts
remain in the isometric image of `W`, on which this conditional entropy lies
in `[-1,0]`, explaining the coefficient one rather than the generic quantum
conditional-entropy coefficient two. This is an analytical isometry, not a
measurement of the boundary.

More generally an `r`-outcome pinching replaces the first term of `g` by
`delta log r`. No dimension of the retained quantum boundary appears.

## A22.4. An explicit ordinary-Petz witness for the resummed actual future

Continue with `sigma=M_e rho` and a central physical future `P`. Put
`bar_sigma=P sigma`. On its support define

\[
 R_{\sigma,P}(Z)=\sigma^{1/2}P^\dagger(
 \bar\sigma^{-1/2}Z\bar\sigma^{-1/2})\sigma^{1/2}.
 \tag{A22.17}
\]

It is completely positive, trace preserving on the relevant support, and
`R(P sigma)=sigma`. Extend it arbitrarily to a CPTP map outside that support,
using an output state commuting with the root involution. Since `sigma`
and `bar_sigma` commute with `U`, and `Pdagger` is also covariant, `R`
intertwines the root involution. Therefore for

\[
 \rho'=R(P\rho),\qquad
 \delta_X=\tfrac12\|\rho-R(P\rho)\|_1,
 \tag{A22.18}
\]

we have

\[
 M_e\rho'=R(P M_e\rho)=R(P\sigma)=\sigma.
 \tag{A22.19}
\]

Data processing under `R` supplies

\[
 \begin{aligned}
 Q_X
 &=D(\rho\Vert\sigma)-D(P\rho\Vert P\sigma)\\
 &\le D(\rho\Vert\sigma)-D(\rho'\Vert\sigma)\\
 &=C_e(\rho)-C_e(\rho')
 \le\min\{1,g(\delta_X)\}.
 \end{aligned}
 \tag{A22.20}
\]

This is a rigorous upper bound on the actual full-memory history CMI from
the error of an explicit, state-dependent recovery map. It avoids listing the
entire future flag register, does not require a Gibbs-state ansatz, and is
well defined at rank-deficient inputs.

It does **not** claim that ordinary Petz recovery is always accurate whenever
CMI is small, nor that these recovery maps act only on a small spatial
boundary. If an untouched memory is included in `X`, the map may depend on
and act on that full conditioning system. Thus a dimension-free continuity
constant is not a compression/locality theorem.

### Genuine depth-free composition of compatible recovery witnesses

For (A22.10), let `R_l` be (A22.17) for `(sigma_(l-1),P_l)` and let
`delta_l=||rho_(l-1)-R_l rho_l||_1/2`. The composition

\[
 R_{1:L}=R_1R_2\cdots R_L
 \tag{A22.21}
\]

fixes the comparator path backwards and is root-covariant. Contractivity and
a telescoping sum give

\[
 \tfrac12\|\rho_0-R_{1:L}\rho_L\|_1\le\sum_{l=1}^L\delta_l.
 \tag{A22.22}
\]

Because `rho_l<=2sigma_l`, every recovered intermediate state remains on
the correct support: positivity and `R_l(sigma_l)=sigma_(l-1)` preserve that
domination. Apply (A22.20) to the composite recovery to obtain

\[
 \boxed{
 \sum_l q_l\le
 \min\!\left\{1,
 g\!\left(\min\{1,\sum_l\delta_l\}\right)\right\}.
 }
 \tag{A22.23}
\]

Thus it is unnecessary to sum a separate continuity logarithm for every
future revisit of one root. Small total witness error still has to be proved
from the actual physical structure; deriving it only from the already
unknown CMI would be circular.

## A22.5. Direct full-cq recovery and an optional semidefinite lower certificate

For any state `Omega_FYX` with `F` a classical binary register, take any CPTP
map `R:X->XY`, set `zeta=(id_F tensor R)(Omega_FX)`, and write
`delta=||Omega-zeta||_1/2`. The `F` marginals agree exactly. Data processing
gives `I(F:XY)_zeta<=I(F:X)_Omega`, so

\[
 I(F:Y|X)_\Omega
 \le I(F:XY)_\Omega-I(F:XY)_\zeta
 =H(F|XY)_\zeta-H(F|XY)_\Omega
 \le\min\{1,g(\delta)\}.
 \tag{A22.24}
\]

The last step is the same Jordan proof as above, now using
`0<=H(classical F|quantum XY)<=1`. This is the precise dimension-free
recoverability-to-history-CMI implication underlying the use of BP channels
in Kato--Kuwahara; their Gibbs/locality hypotheses are needed to construct
the recovery, not for this continuity implication.

Conversely, the Fawzi--Renner existence theorem gives

\[
 Q_X\ge r_X^2/\ln2,\qquad
 r_X=\inf_R\tfrac12\|\Omega-(id_F\otimes R)\Omega_{FX}\|_1.
 \tag{A22.25}
\]

For proof, their recovery has fidelity at least `2^(-Q_X/2)`, hence its trace
distance squared is at most `1-2^(-Q_X)<=ln2 Q_X`; the infimum only reduces
that distance. Minimizing this trace norm over a Choi matrix `J_R>=0` with
`Tr_out J_R=I_X` is an SDP, so a feasible dual point certifies a lower bound
on `r_X`. A particular recovery error is an **upper**, never a lower, bound
on `r_X`.

Consequently explicit witnesses for A and E plus a certified lower recovery
distance for B produce the finite-kernel upper certificate

\[
 \Gamma\le
 \min\{1,g(\delta_A)\}+2\min\{1,g(\delta_E)\}
 -\frac{2r_B^2}{\ln2}.
 \tag{A22.26}
\]

The ordinary-Petz witnesses in A22.4 can replace the positive terms, using
their directly proved upper bound. This does not establish a uniform
optimizer recovery budget. It is a concrete witness-based relaxation, not an
effective `G_n` converse.

### A22.5a. Biased/rare roots: an exact mean-compatible recovery balance

The fair pinching comparator is convenient but not necessary. This variant
handles the rare-root probabilities of a Poisson/subset expansion without
an unjustified analytic Taylor expansion. Let

\[
 \rho_0=\rho,\quad\rho_1=U\rho U^\dagger,\quad
 \sigma_q=(1-q)\rho_0+q\rho_1,\quad0<q\le\tfrac12.
 \tag{A22.30}
\]

For an arbitrary CPTP channel `Phi`, take any shared recovery `R` satisfying
`R Phi(sigma_q)=sigma_q`; ordinary Petz supplies an explicit such map. Put
`rho'_f=R Phi(rho_f)` and `d_f=||rho_f-rho'_f||_1/2`. Linearity gives the
operator identity

\[
 (1-q)(\rho'_0-\rho_0)=-q(\rho'_1-\rho_1).
 \tag{A22.31}
\]

Therefore the trace distance of the original and recovered cq ensembles is
exactly

\[
 \delta_{\rm ens}=(1-q)d_0+qd_1=2qd_1.
 \tag{A22.32}
\]

Their classical root marginals are the same. Holevo data processing through
`R` and the binary classical-side conditional-entropy continuity give

\[
 \boxed{
 Q_{q,\Phi}:=\chi_q(\{\rho_f\})-\chi_q(\{\Phi\rho_f\})
 \le\min\{h_2(q),g(2qd_1)\}.
 }
 \tag{A22.33}
\]

Indeed `chi_output>=chi_recovered`, so the loss is at most
`chi_original-chi_recovered`; that difference is a single conditional-entropy
change at trace distance `delta_ens`. The bound `Q<=h2(q)` is the direct
root-entropy bound. This proof neither assumes that `sigma_q` is invariant
under `U` nor that recovered members remain a unitary orbit.

For a root-covariant random-unitary future `P`, the direct cq calculation
in A22.1 works with biased probabilities as well. It identifies `Q_(q,P)`
with `I(root:future|output)`, and the corresponding rare-map score mixed
difference is still `Q_A+2Q_E-2Q_B`.

The compatible-map composition proof applies to this shared ensemble mean:
all members satisfy `rho_f<=p_f^-1 sigma_q`, so their support remains legal
through the backward recovery maps. If the total ensemble recovery error
along a genuine future prefix is at most `epsilon`, the whole root loss is
at most `min{h2(q),g(epsilon)}`, paying one continuity term after resummation.

This is a proper mean-compatible comparison **within one root ensemble**.
It does not identify the external optimizer input with the mean of a joint
optimizer ensemble. In particular `d_1` can remain of order one as `q` tends
to zero at a rank boundary. Equation (A22.33) does not imply a `q^2` gain;
the nonuniform rare-event rank effects found by the root branch are allowed.

## A22.6. External optimization remains a separate, precise burden

For the exact joint optimizer `tau` and external local optimizer `alpha`,
the same central future can be used for `tau` and `alpha tensor alpha`.
Their initial states, root coherences, Petz maps and recovery errors need
not be close. At the initial cut,

\[
 t_{K\otimes K}(\tau)-2a_n
 =I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2)-\delta_1-\delta_2,
 \tag{A22.27}
\]

where `delta_i=a_n-t_K(tau_i)>=0`. Every further cut must retain those
initial correlations and the external reoptimization deficits.

A22.11/A22.23 control revisits of **one common root**. They do not prove that
the total number/weight of newly exposed roots is sublinear, or that the
positive root measures for the joint optimizer cancel those of the external
local optimizers at a controlled rate. The actual counterexamples in
`../audit/PROOFS.md` demonstrate why qualitative nearoptimality or bounded
history components alone cannot supply that claim.

The remaining possible closure is now more operational: construct, for the
actual reachable optimizer boundary family, compatible recovery witnesses
whose **signed joint-minus-local** aggregate errors or root-coherence costs
admit an explicitly sublinear budget after initial correlations and actual
regret are charged. That statement has not been proved in this branch.

### A22.6a. Actual nearoptimality does not make every recovery cut accurate

The certified actual gadget D22.2 has, for `p in [1/8,1/4)`,
`Gamma_(e,f)(rho_r)>1/8`, with two disjoint commuting physical lazy swaps.
Apply A22.4 to its root `e` and future `M_f`. Since `Q_B>=0`,

\[
 1/8<\Gamma\le g(\delta_A)+2g(\delta_E).
 \tag{A22.34}
\]

For `0<delta<=1/512`, the elementary binary-entropy bound gives

\[
 g(\delta)\le g(1/512)
 \le\frac{1+\log(513e)}{512}<13/512.
 \tag{A22.35}
\]

For the last strict bound it suffices that `e<4` and `4*513<4096`.
Consequently both `delta_A,delta_E<=1/512` would imply
`Gamma<39/512<1/8`, a contradiction. Thus every such gadget satisfies

\[
 \boxed{\max\{\delta_A,\delta_E\}>1/512.}
 \tag{A22.36}
\]

These are errors of the explicit mean-compatible ordinary-Petz witnesses;
the same argument applies to any valid mean-fixing root-covariant witnesses
used in A22.4. The independent full-cq recovery witnesses in A22.5 obey the
same lower obstruction when substituted in the positive terms.

D22.2 pads `m` such independent actual gadgets beside an exact core
optimizer, giving score deficit below `65m`. With a product future acting on
the gadget pairs, the individual rooted quantities and witnesses factor from
the other modules, so there are `m` cuts of this kind. One may choose any
`m=o(N)`, or choose `m=O(log N)` for an explicit logarithmic global deficit.
Thus a theorem that every cut becomes accurate merely because the input is
rate-nearoptimal is false. An allowed proof must use an actual weighted or
amortized error budget, or genuinely stronger optimizer restrictions.

The selected gadget future is not the uniform all-pair Poisson future. This
result does not lower-bound its probability in that process and does not
refute a correctly physically weighted gain-tail estimate.

## A22.7. Finite actual-channel check and scope

`verify_central_petz.py` independently constructs the actual K4 channel from
the physical Pauli noise. Its full Choi rank is 32; the complete bath is
represented by its minimal 32-dimensional isometric copy, retaining every
environment coherence. It builds all 24 physical S4 permutations, the actual
uniform-transposition heat-kernel distribution, and corresponding A/B/E
representations. No optimizer search is performed.

The script checks 18 cases: `p=1/8,1/5,6/25`, future times `0.2,1.3`, pure
input with no extra memory, pure input with an additional quantum memory
qubit, and a rank-four input on input+memory. It verifies the central cq
identity, Petz support/marginal identities and upper bounds for all A/B/E
outputs. The maximum reported identity error is below `4.3e-10`.

It separately exhibits a nonzero order correction when the future is a
single genuinely noncommuting lazy physical swap. These are floating-point
convention checks over their stated finite instances. The all-n conclusions
are the analytic proofs A22.1--A22.5, not an extrapolation of these tests.

### A22.7a. Additional actual-noise order constraint for one retained root

For a fixed input and root involution, define `C_B,e(p)` and `C_E,e(p)` as
the binary flag Holevo informations through the actual receiver and full
complement. If `0<=p_1<=p_2<3/4`, put

\[
 r=\frac{p_2-p_1}{1-4p_1/3}.
 \tag{A22.28}
\]

Then `N_(p2)=N_r N_(p1)`. Receiver postprocessing and data processing give
`C_B,e(p2)<=C_B,e(p1)`. Dilate that postprocessing after the first physical
Stinespring isometry. Its full environment consists of the old environment
and the newly generated one; tracing the new part gives the old complementary
channel. Complementary-channel uniqueness up to isometry therefore gives
`C_E,e(p2)>=C_E,e(p1)`, with no Pauli-label dephasing. Consequently

\[
 \ell_e(p):=t_p(\rho)-t_p(M_e\rho)
 =C_A+2C_{E,e}(p)-2C_{B,e}(p)
 \quad\text{is nondecreasing in }p.
 \tag{A22.29}
\]

At zero noise its value is `-C_A`; at full depolarization `p=3/4`, the
receiver is constant and its complementary channel preserves the whole
input up to an independent factor, so its value is `3C_A`. At an exact
optimizer for the specified `p`, global optimality imposes `ell_e(p)>=0`.
This is a root-level cross-noise order constraint. It does not assert that
`Q_X`, their signed combination, or the difference between responses of
different optimizing inputs is monotone in `p`.

## A22.8. Cross-audit of D22.3--D22.4

The specified unweighted subset expansion in `../audit/PROOFS.md` has been
checked analytically. Any nonempty chosen lazy-swap subset kills the retained
parity tensor, hence all nonempty set-function values equal one amplitude.
The binomial identity gives exactly alternating Mobius coefficients and an
absolute sum `(2^m-1)c`.

The amplitude formula `c=d+2D_E-2D_B` is valid because all proper module
marginals equal their canonical comparison states. The upper bound
`D_B<=log Tr rho_B^2 sigma_B^-1` follows directly from concavity of logarithm
in the spectral double sum, and its tensor-product evaluation gives
`D_B<=log(1+delta^2 q_X^m)`. The RLD quadratic form decreases under extra
physical depolarization by a positive-block Schur-complement argument. The
constant-length-reduction padding has no hidden unknown `G` contribution.

Two scope boundaries are essential: the parity state is full rank in the
embedded module code `A4 tensor ... tensor A4`, not in the complete physical
singlet `A_(4m)`; and the absolute expansion is a specified unweighted subset
expansion, not the whole actual Poisson-shuffle expansion. For illustration,
if that commuting submodel independently applies each `M_i` with probability
`q`, the signed expansion is `c[1-(1-q)^m]`, while its absolute mass is
`c[(1+q)^m-1]`. The physical weights can change summability, and the central
future resummation proved above is not ruled out by this obstruction.

## A22.9. Closing audit: a common birth filtration and its exact comparison budget

This section audits the root/B22 integration and makes explicit what exact
global optimality does, and does not, add. It uses the **same** physical
two-block domain throughout. Write

\[
 F=A_n\otimes A_n,\quad K=K_{n,p}\otimes K_{n,p},\quad
 \sigma=\alpha\otimes\alpha,\quad
 P_0=\operatorname{supp}(\tau+\sigma),\quad
 \beta_q=(1-q)\sigma+q\tau\quad(0<q<1).
 \tag{A22.37}
\]

Here `alpha` and `tau` are exact local and joint optimizers. In particular
`supp beta_q=P_0`; this support does not depend on `q`.

### A22.9a. The improved common-filter tail representation is valid

Let `G=S_n x S_n`, and let word length count actual within-block physical
transpositions. Its diameter is `D=2(n-1)`. Define

\[
 \mathcal S_j^A=\operatorname{span}_{\ell(g)\le j}U_g^A P_0F,
 \qquad P_j^A=\Pi_{\mathcal S_j^A}-\Pi_{\mathcal S_{j-1}^A}.
 \tag{A22.38}
\]

Discard empty increments and let their number be `r<=2n-1`. Use the whole
minimal isometric copy of the physical bath, with the actual full-Choi
representation

\[
 K^c(X)=T^\dagger(I_B\otimes X)T,\qquad
 H=TT^\dagger>0,\qquad \operatorname{Tr}_B H=I_F.
 \tag{A22.39}
\]

Since the range of a positive sum is the span of its ranges, actual
covariance gives

\[
 \mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).
 \tag{A22.40}
\]

Thus the A/E filtrations are fixed jointly by `tau,sigma`, with the same
triangular `T` and actual weighted Schur blocks as in B22.8. In particular
this construction does not demand equal codes or equal marginal states.

For either `rho=tau` or `rho=sigma`, set `rho_t=P_t rho`, where `P_t`
denotes the actual two-block physical shuffle. For `X=A,E`, define

\[
 q_{X,j}^\rho(t)=\operatorname{Tr}P_j^X\rho_{X,t},\qquad
 \widehat S_X(\rho_t)=\sum_jq_{X,j}^\rho(t)
  S\!\left(P_j^X\rho_{X,t}P_j^X/q_{X,j}^\rho(t)\right).
 \tag{A22.41}
\]

Terms of zero probability are zero. Projective entropy decomposition gives

\[
 S(\rho_{X,t})-\widehat S_X(\rho_t)
 =H(q_X^\rho)-D\!\left(\rho_{X,t}\middle\|
                 \sum_jP_j^X\rho_{X,t}P_j^X\right)
 \in[0,\log r].
 \tag{A22.42}
\]

For completeness, purify `rho_(X,t)` by `Z`. After measuring these
projectors, each conditional `XZ` state is pure; therefore the right side
is `S(Z)-sum_j q_j S(Z_j)=I(J:Z)`. Its bounds are `0` and `H(J)<=log r`.
The purifying system here is the purifier of the shuffled state; the old
unshuffled reference alone is not incorrectly declared to purify it.

Bob's actual output is faithful for positive `p` and needs no birth
filtration. Define

\[
 \widehat t(\rho_t)=2S(B_t)-2\widehat S_E(\rho_t)
                         -\widehat S_A(\rho_t),\qquad
 d_\rho(t)=\widehat t(\rho_t)-t(\rho_t).
 \tag{A22.43}
\]

Both initial states lie wholly in common level zero on A and E. Hence

\[
 d_\rho(0)=0,\qquad 0\le d_\rho(t)\le3\log r.
 \tag{A22.44}
\]

The comparison uses two states in the **same joint domain**, rather than
one joint compensation minus two separately filtered local compensations.
Consequently, for

\[
 \begin{split}
 W_n(t)&=[t(\tau)-t(\tau_t)]-[t(\sigma)-t(\sigma_t)],\\
 \widehat W_n(t)&=[t(\tau)-\widehat t(\tau_t)]
                  -[t(\sigma)-\widehat t(\sigma_t)],
 \end{split}
 \tag{A22.45}
\]

one has the sharper symmetric bound

\[
 W_n(t)-\widehat W_n(t)=d_\tau(t)-d_\sigma(t)
                  \in[-3\log r,3\log r].
 \tag{A22.46}
\]

At `t_n=(n-1) ln n`, combine this with `|G_n-W_n(t_n)|<=8`.
Since `sum_j 2^(-j-1)=sum_j j 2^(-j-1)=1`, it follows that

\[
 \boxed{\left|T_G(n,p)-\sum_{j\ge0}
 \frac{\widehat W_{2^jn}(t_{2^jn})}{2^{j+1}n}\right|
 \le\frac{3\log n+14}{n}.}
 \tag{A22.47}
\]

Indeed `log(2m-1)<=log m+1`; the entropy compensation contributes
`3(log n+2)/n`, and the old endpoint contributes `8/n`.
The signed series is absolutely convergent: its summands are bounded in
absolute value by `[G_m+8+3 log(2m-1)]/(2m)`. Equation (A22.47) is an
improved representation error, not an upper bound for the remaining sum.

The later refinement B22.13 has also been independently checked: the
common compensation is continuous with modulus
`3[delta log r+(1+delta)h2(delta/(1+delta))]`. Reading the endpoint at
`t'_m=3(m-1) ln m` therefore improves the explicit dyadic representation
error in (A22.47) to `O(log n/n^2)`, with the constants in (B22.91).
That improvement uses cancellation of the two common compensators and
needs no separate A/E physical-dimension continuity cost. It still leaves
the signed comparison sum unbounded.

**Regularity limitation.** `beta_q` is faithful on the common `P_0`, so its
leading matrix at each nonempty common birth increment is faithful. Neither
`tau` nor `sigma` need fill `P_0`. Their corresponding leading matrices can
be singular or zero, and additional rank birth can occur **inside** a
common increment, including level zero. Thus the state-specific assertion
that all normalized birth blocks have analytic faithful limits at zero
cannot be imported for both states into this common construction. The
entropy identities and bound (A22.47) do not require that assertion.

### A22.9b. A complete physical birth POVM and its Bayes transport

The entire bath projectors give an actual POVM on the legal input:

\[
 E_j=K^{c\dagger}(P_j^E)
     =\operatorname{Tr}_B(TP_j^ET^\dagger),\qquad
 E_j\succeq0,\qquad \sum_jE_j=I_F.
 \tag{A22.48}
\]

It is the **full** bath column, rather than only the leading diagonal
Schur block. For `v in S_(j-1)^A`, relation (A22.40) gives
`P_j^E T^dagger(B tensor v)=0`. Positivity then implies

\[
 E_j\mathcal S_{j-1}^A=0,\qquad
 P_j^A E_jP_j^A=R_j
 =\operatorname{Tr}_B(T_jT_j^\dagger).
 \tag{A22.49}
\]

In particular, with `Q_(>=j)^A=I-Pi_(S_(j-1)^A)`,

\[
 0\preceq\sum_{k\ge j}E_k\preceq Q_{\ge j}^A.
 \tag{A22.50}
\]

The first inequality is positivity; the second follows because the sum is
an effect, bounded by `I`, whose support is in `Q_(>=j)^A`. Therefore for
every input, including all coherences,

\[
 \Pr_\rho\{J_E\ge j\}\le\Pr_\rho\{J_A\ge j\}.
 \tag{A22.51}
\]

This is stochastic domination of two output distributions. It does not
assert a physical joint measurement of the noncommuting A and E birth
instruments.

The efficient input instrument
`L_j(rho)=sqrt(E_j) rho sqrt(E_j)` has the same bath-birth probabilities
and legal input posteriors. On `supp E_j` define the CPTP map

\[
 \widetilde\Psi_j(X)=P_j^E K^c(E_j^{-1/2}XE_j^{-1/2})P_j^E.
 \tag{A22.52}
\]

Inverses are supported inverses. Complete positivity is immediate and
`Tr tildePsi_j(X)=Tr X` on this support by (A22.48).
Moreover

\[
 \boxed{P_j^EK^c(\rho)P_j^E
   =\widetilde\Psi_j(\sqrt{E_j}\rho\sqrt{E_j}).}
 \tag{A22.53}
\]

To check this also for inputs with coherence against `ker E_j`, write
the left CP map with Kraus operators `C_(j,b)`. Their squared sum is
`E_j`, hence each `C_(j,b)` annihilates `ker E_j`, proving (A22.53).
This is an exact finite-time version of the leading Bayes tilt. It includes
all higher input birth layers and their coherences. The residual channel
`tildePsi_j` generally differs from the actual original complement `K^c`.
Consequently the entropy of the actual conditional E branch is not the
original `K^c` entropy of the legal tilted input posterior.

### A22.9c. What a common instrument really amortizes

Set `tau_t=P_t tau`, `beta_t=P_t beta_q`. Root domination and DPI give

\[
 \tau\preceq q^{-1}\beta_q,\qquad
 D(\tau\|\beta_q)\le\log(1/q),\qquad
 D(\tau_t\|\beta_t)\le D(\tau\|\beta_q).
 \tag{A22.54}
\]

For the common instrument (A22.48), let `p_j,r_j` be its probabilities
under `tau_t,beta_t`; let `eta_j,zeta_j` be its normalized **input**
Luders posteriors. Let `epsilon_j,xi_j` be the corresponding normalized
actual bath outputs in (A22.53). The direct-sum logarithm identity and DPI
prove the complete, noncommutative ledger

\[
 \begin{split}
 \log(1/q)&\ge D(\tau_t\|\beta_t)\\
 &\ge D(p\|r)+\sum_jp_jD(\eta_j\|\zeta_j)\\
 &\ge D(p\|r)+\sum_jp_jD(\epsilon_j\|\xi_j).
 \end{split}
 \tag{A22.55}
\]

No marginal optimizer hypothesis or equal-code assumption is used.
There is a separate valid ledger for the common projective A birth
instrument. The two ledgers are not a license to identify their branch
states or to skip the residual channels in (A22.53).

A genuinely specified sequential instrument tree also has the Round21
root-budget telescope. Merely evaluating the fixed endpoint birth
measurement at several times does not make those measurements the
successive nondisturbing observations of one tree. Repeated use requires
declaring the actual sequential instruments and retaining their changes
to subsequent states.

### A22.9d. The soft comparator's joint regret still contains the unknown gain

For a binary mixture of legal inputs, put
`Delta=2 chi_B-2 chi_E-chi_A`. Input/output DPI gives

\[
 -3h_2(q)\le\Delta\le h_2(q),\qquad
 t(\beta_q)=(1-q)2a_n+qb_n+\Delta_q.
 \tag{A22.56}
\]

Thus the exact comparator joint deficit is

\[
 \boxed{b_n-t(\beta_q)=(1-q)G_n-\Delta_q.}
 \tag{A22.57}
\]

Although its local marginal deficits obey

\[
 a_n-t_K((\beta_q)_i)\le q[a_n-t_K(\tau_i)]+3h_2(q),
 \tag{A22.58}
\]

and `I(A1:A2)_(beta_q)<=h2(q)+2q log dim A_n`, its joint deficit need
not be small independently of `G_n`. Taking a polynomially small `q`
gives small local marginal deficits and logarithmic root divergence but
leaves almost the whole unknown joint gain in (A22.57).

For any compatible terminal instrument and declared legal terminal
channel, the valid Round21 transfer inequality is

\[
 \mathbb E_{P}\,[a_h-t_h(\rho_h)]
 \le q^{-1}\mathbb E_R\,[a_h-t_h(\beta_h)]
       +q^{-1}h_2(q).
 \tag{A22.59}
\]

At the initial joint cut, substituting (A22.57) into such a bound returns
the unknown `G_n`; it does not estimate it. At later cuts the comparator
posteriors need not be optimizers. A small root divergence proves neither
that their weighted terminal score deficit is small nor that the Bayes
residual channel in (A22.53) has the original channel's optimum.

### A22.9e. Exact joint optimality: the usable face theorem and its boundary

Let `rho_*` be any exact optimizer of the declared actual score, and let
`eta` have support inside `supp rho_*`. Stationarity on that face and exact
entropy expansion yield

\[
 \begin{split}
 t(\eta)-t(\rho_*)={}&D(\eta\|\rho_*)
   +2D(K^c\eta\|K^c\rho_*)-2D(K\eta\|K\rho_*),\\
 0\le t(\rho_*)-t(\eta)&\le D(\eta\|\rho_*).
 \end{split}
 \tag{A22.60}
\]

The last inequality uses `D(K eta||K rho_*)<=D(eta||rho_*)`.
This theorem applies if the **terminal** reference is an exact optimizer
and the tested posterior lies in its support. It cannot be applied with
the soft `beta_q` substituted for that optimizer.

There is a useful precise special case. If an efficient terminal input
instrument has nonselective channel `Lambda` with
`Lambda(rho_*)=rho_*`, then positivity implies that every posterior is
supported in `supp rho_*`, and

\[
 \sum_jp_j[t(\rho_*)-t(\eta_j)]
 \le\sum_jp_jD(\eta_j\|\rho_*)
 =S(\rho_*)-\sum_jp_jS(\eta_j)
 \le H(p)\le\log r.
 \tag{A22.61}
\]

The last bound follows from efficient-instrument information gain, by
purifying the input and retaining the classical outcome. This is an
actual sufficient condition for logarithmic regret. The common birth
dictionary does not prove nondisturbance at later flowed cuts, nor that
their reference states are exact optimizers. At the initial level-zero
cut the instrument is indeed trivial, making (A22.61) true but conveying
no control of the joint-versus-product initial score difference.

There is no missing outward first-order KKT inequality. If `eta` leaves
the optimizer's support, the actual receiver is faithful, and direct
support-birth expansion gives

\[
 t((1-s)\rho_*+s\eta)=t(\rho_*)
 -s\log(1/s)\,[\operatorname{Tr}Q_A\eta
            +2\operatorname{Tr}Q_EK^c(\eta)]+O(s).
 \tag{A22.62}
\]

Here `Q_A=ker rho_*`, `Q_E=ker K^c(rho_*)`. The coefficient is strictly
positive when the input support increases. Thus the outward directional
derivative is already minus infinity from the rank boundary. Exact
optimality alone supplies no finite linear estimate for these new
directions, while ordinary face stationarity applies only inside the old
support. This identifies precisely why adding `sigma` to a common support
does not make the soft comparator stationary.

### A22.9f. A full-rank diagnosis, with a sharper explicit error

The scale branch's regularization test is correct and admits a particularly
short mixture proof. Write `omega=I_(A_n)/dim A_n` and set

\[
 \alpha_\epsilon=(1-\epsilon)\alpha+\epsilon\omega,
 \qquad
 \tau_\epsilon=(1-\epsilon)\tau+\epsilon\omega\otimes\omega.
 \tag{A22.63}
\]

Both `tau_epsilon` and `sigma_epsilon=alpha_epsilon tensor alpha_epsilon`
are faithful on the whole complete two-block domain. Their common birth
filtration has only `j=0`, `r=1`, and compensation `d=0`. Nevertheless,
with `h=h2(epsilon)`, (A22.56) gives corrections
`Delta_J,Delta_L in [-3h,h]` and the exact cancellation

\[
 t(\tau_\epsilon)-2t(\alpha_\epsilon)
 =(1-\epsilon)G_n+\Delta_J-2\Delta_L.
 \tag{A22.64}
\]

The canonical terms cancel since
`t(omega tensor omega)=2t(omega)`. Since `a_n>=0` (every pure input
has score zero) and `b_n<=S(tau)<=2n`,

\[
 \boxed{\left|t(\tau_\epsilon)-2t(\alpha_\epsilon)-G_n\right|
 \le\epsilon G_n+7h_2(\epsilon)
 \le2n\epsilon+7h_2(\epsilon).}
 \tag{A22.65}
\]

For `epsilon=n^-3` this is `O(log n/n^3+1/n^2)`. The separate regularized
optimizer deficits are also small: the mixture identity and
`-3S(rho)<=t(rho)<=S(rho)` give

\[
 a_n-t(\alpha_\epsilon)\le4n\epsilon+3h_2(\epsilon),\qquad
 b_n-t(\tau_\epsilon)\le8n\epsilon+3h_2(\epsilon).
 \tag{A22.66}
\]

Thus the birth dictionary can become vacuous on states within vanishing
absolute score deficit of the exact optima, while retaining nearly the
entire unknown gain. This is not a counterexample to an exact-optimizer
physical inequality: it proves that counting birth layers and controlling
their classical entropy cannot by themselves supply that inequality.

### A22.9g. The first remaining estimate

Established by this common construction: a single support/filter for both
optimizer inputs, exact physical Bayes instruments, a once-paid root
relative-entropy comparison, and an improved `O(log n/n)` representation
error. The first unproved step is a bound on the **signed within-block
score/regret flux** after applying the actual normalized residual channels
and performing the external local reoptimization. A proof must control
that flux for the actual reachable exact-optimizer family; neither
(A22.55), the triangular recurrence, nor the root's global stationarity
does it alone. In particular, replacing the true residual channel by the
original `K^c`, treating all conditional comparator states as optimizers,
or declaring the level-zero initial joint information free would omit an
unpaid term.

The full-rank test locates this remaining content in the within-level
spectrum and quantum correlations, rather than in the number of birth
labels. Effective vanishing `T_G`, and hence the requested final tight
rate, remain open at exactly this physical entropy/regret estimate.
