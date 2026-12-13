# Round 6 independent theory audit

Verdict: PASS for the results listed below, with their stated scopes. The
original tight one-way rate and the uniform hypothesis H remain open.
The parent owns the separate final report and visual-layout audit.

## 1. Frozen model and scope

The physical channel has total Pauli error 1/5, replacement probability
4/15, and Bloch multiplier 11/15. The resource task permits Alice-to-Bob
one-way LOCC and requires vanishing global error. The inherited original
capacity endpoints have not changed.

The complete K8 input has dimension 14. The local-singlet product K4^2
input has dimension 4. Hypothesis H at blocklength 8 has a joint input
of dimension 196. The 60-use K4 result concerns a product-singlet subspace
on 240 physical qubits; it is not a theorem about complete K240.

H asserts the existence of one finite G uniformly for all even blocklengths.
A positive finite-block gain alone cannot refute that existential assertion;
it only refutes exact additivity or an already specified smaller G. A
refutation of H would require an unbounded normalized gain along a growing
sequence. Superadditivity and convergence of normalized optima by themselves
do not supply H's explicit square-root convergence scale.

## 2. Entropy-dependent Singleton pairing loss

The proof in SINGLETON_PAIRING_LOSS.md is accepted. For a fixed fine
rank-one measurement record X_C, conditional purity and averaging ordered
disjoint erased subsets give

    average_E I(R:A_E X_C) >= [S-(j-2t) log2 d]_+.

Summing the nonnegative pairing weights yields

    Ic <= sum_(k>0) w_(l,k) min(S,k log2 d).

No input permutation symmetry, rank bound, product input, or classical
reference is assumed. The final Round-5 information-order comparison is
used only in its proved direction; no physical degrading map is asserted.

At l=60, the exact entropy envelope gives

    0 <= max T2(K4^60) <= 0.000019176985135745217... bits.

Any input with nonnegative T2 must have entropy at most
1.0008476629622358... bits. The exact value zero is not proved. If the
classical branch probability is positive, zero pairing loss forces input
rank at most d. The quantitative top-d eigenvalue-mass bound is valid but
has a coefficient that decays exponentially with l.

The exact scalar certificate passed 288 combinatorial/envelope checks.
The all-state entropy assertion is established by the analytic proof,
not by these finite arithmetic checks.

## 3. Nonlinear dephasing stability

The all-even entropy derivative expansion is accepted, including support
restriction, complex analyticity inside the unit disk, and endpoint
monotone convergence. The joint-minus-marginal derivative gap, rather
than two unrelated lower bounds, gives the positive kernel.

The root's final EXACT_DEPHASING_STABILITY_FRONTIER.md is accepted in full.
For C=F(1)-F(0), x=2^C-1, and arbitrary finite quantum memory,

    J_t >= Phi_t(C) >= [(ln2)^2/3] t^2(1-t^2) C^3,
    0 <= C <= 1,

with Phi_t as defined in that note. The negative-mass density cap, its
unit total mass, the tail-filling variational argument, the closed-form
integral, convexity derivatives, Bell endpoint, and the common- and
variable-strength weighted aggregation formulas are all correct.

The elementary 4(ln2)^2/27 result in DEPHASING_CUBIC_STABILITY.md remains
valid but is superseded by the root's stronger frontier. The final frontier
is exact for an enlarged capped-density optimization; physical realizability
for every intermediate C is not claimed.

The root's final symbolic certificate was freshly rerun in an isolated
copy and passed all 7980 rational checks. Source hashes, log, and certificate
are in independent_frontier/.

## 4. Conditional tensorization and rare-prior obstructions

CONDITIONAL_TENSORIZATION_CORRECTION.md is correct for trace-preserving,
self-adjoint conditional expectations forming a commuting square. Its exact
identity is

    L1+L2-L0 = k_RM-k_M.

The marginal correction cannot be dropped. The pure GHZ-Y three-qubit
witness has conditional mutual information 1, both X/Z measurement losses
zero, k_RM=0, and k_M=1. Tensor powers make the missing correction extensive.
The recovery trace-distance coefficient and approximate-tensorization
subtraction orientation are correct.

The original product-family scope issue was corrected: a product of binary
dephasings is not one binary-involution family. The quadratic obstruction
from taking many copies now applies to sums of hybrid deficits.

THREE_PAULI_RARE_PRIOR_OBSTRUCTION.md is accepted. Even all three Pauli
measurements do not provide uniform linear conditional coercivity. The
rare-prior family obeys the exact upper bound 32/[7 log2(1/p)] on the ratio.
Its pure-state nonlinear modulus is also correct: the Pauli block expansion,
Pinsker constants, dimension-two conditional-entropy continuity, inverse
modulus, and resulting sixth-power lower bound all have the stated factors.
The pure-state qualification is essential; noisy receiver hybrids are
usually mixed. The expanded exact certificate freshly reran PASS.

## 5. Complete fusion channel and uniform representation structure

The complete K8 construction is accepted. SU(2) covariance holds on every
operator coefficient, hence with arbitrary references. Discarding or
appending the spin carrier is reversible on the channel's complete image.
Spin entropies cancel in B and RB, so the genuine complementary entropy
is not replaced by a classical measurement record.

The input-independent spin probabilities follow from permutation
irreducibility. The character recurrence uses the triplet weight per basis
state, not the total triplet probability. All listed probabilities sum to 1.
The full 4+9+1 input fusion decomposition and its cross-sector coherences
are retained. The Hilbert--Schmidt injectivity bound is valid; it is not an
entropy inequality or a converse by itself.

The exact Choi conversion uses the positive Gram metric Gj tensor G0.
The input Gram inverse is necessary and correct. The denominator 3*15^8,
root tables, and multiplicities agree with branch traces 14 p_j. Distinct-root
annihilation and trace moments determine multiplicities. Bounded CRT with
explicit residual bounds proves exact identities; all int64 stages now
have no-overflow checks. The highest-weight weight and raising-operator
checks identify complete multiplicity spaces.

The full spectral/TP certificate was freshly rerun in an isolated tree,
including its later exact NPT witnesses for branches 0,1,2. Both the spectral
certificate and spin-3 EB certificate passed. Real nonorthogonal basis
partial transpose is related to the physical partial transpose by congruence,
so the negative 2x2 principal minors are valid NPT witnesses. NPT excludes EB,
but does not by itself exclude antidegradability.

HIGH_SPIN_EB_AND_CORRELATION_ORDER.md is accepted for all even lengths.
The two-site commutant is two-dimensional; evaluating paired and unpaired
singlet products fixes the full operator, rather than assuming those inputs
are general. The balanced rank-one frame has the stated normalization and
swap coefficient. Thus the j=k-1 branch is exactly an EB mixture for every
allowed eta whenever that branch probability is positive.

The 2r-site correlation-order theorem follows from the rest-permutation
commutant and the surjective compression of the selected-site SU(2)-invariant
algebra. It is reference-safe and does not construct simultaneous overlapping
marginals. The exact total-spin moment and Markov bound correctly show that
fixed-order edge branches do not capture the bulk probability.

The pair-swap tangent geometry is also correct: quotienting the unordered-pair
module by the row identities leaves the single irreducible [n-2,2] component.
The frame eigenvalue and BKM contraction coefficient follow from its trace.
These are local unreferenced statements, not global or complete SDPIs.
The high-spin, direct physical-channel, and tangent certificates all freshly
reran PASS.

## 6. Complete pure-boundary theorem and finite branch private information

COMPLETE_FUSION_BOUNDARY.md is accepted. Singlet invariance makes every
one-site operator marginal constant. The replacement expansion therefore
gives the exact CP minorization beta_n R+(1-beta_n)M. Measuring the branch
flag of a genuine mixture complement yields chi_E>=beta_n S; no artificial
flag is given to Bob. Donald's identity and the receiver floor give
chi_B<=k epsilon. Hence Ic<=k epsilon-beta_n S. The stated K8 and K8^2
boundary radii and exact margins are correct. Their certificate reran PASS.

The maximally mixed full-K8 entropy benchmark is accepted and freshly
reran PASS. It is one exact input, not a global sign certificate.

NON_AD_PRIVATE_ACTIVATION.md and its strict interval certificate are accepted.
Exact Q(i) Gram-Householder inputs, normalized branch reconstruction,
rational purification products, polar-unitary repair, Frobenius-to-trace
bounds, entropy continuity, and rational logarithm intervals are all valid.
The positive Jensen gap exceeds 0.00228516 bits. Antidegradability would make
coherent information convex by Holevo data processing, so the normalized
spin-1 branch is not antidegradable and has positive one-shot private
information. The explicit four-dimensional 50% erasure-assisted construction
has coherent information equal to half that gap.

This auxiliary assistance is not in the original resource model. The branch's
unassisted quantum capacity is not proved zero or positive, so this is not
claimed as superactivation. A non-antidegradable branch also does not by
itself prove that the complete flagged channel is non-antidegradable.
The certificate was freshly rerun in an isolated tree; hashes, witness,
intervals, and log are in independent_j1/.

## 7. Generic degradable-erasure obstruction

DEGRADABLE_ERASURE_T2_OBSTRUCTION.md is accepted. The p=3/10 qutrit erasure
channel is degradable and has optimized T2 exactly zero for one and two uses.
Its three-use secret-sharing input has T2=(17/125) log2 3>0. The exact code
marginals and all single-site coherence conditions were verified. This
shows that degradability and additive ordinary coherent information do not
imply additivity of 2 Ic-S. It is not a counterexample to physical H.

## 8. Open conclusions

No accepted result proves a8=0, ordinary max Ic(K4^2)=0, Q(K4)=0, uniform H,
a new unrestricted physical-capacity endpoint, or tight R*. Floating searches
are labeled discovery. Every all-state theorem above has an analytic proof;
finite arithmetic certificates verify its stated constants or finite kernels.

## 9. Final same-ensemble compensation and enhancement target

The branch-private compensation proof is accepted. Input-independent flags
make coherent information affine over normalized branches for the same input;
therefore the same mixed-ensemble private gap is the exact weighted sum of
branch gaps. The certified spin-0 and spin-1 positive contributions are more
than offset by the remaining branches. For this witness the complete-K8
private gap is strictly negative, approximately -0.0021967 bits. Its full
T2 Jensen gap is also negative, although the normalized spin-0 branch has a
strict positive T2 Jensen gap. This is a concrete one-ensemble cancellation,
not all-state compensation or a proof of global convexity.

The physical Q/C/E enhancement lower bound is valid: private information
cannot increase under receiver postprocessing with the genuine enlarged
complement. Self-complementary middle branches have zero private gap, so
q-e is at least the private gap divided by the input Holevo quantity. The
certified ratio is greater than 0.0398689587 for the normalized spin-1 branch.
It is not imposed on a comparison proved only to upper-bound pointwise Ic.

Both strict private verifiers now load the same frozen exact Q(i) witness;
the imported certificate is linked by a checked witness SHA256. Their final
versions were freshly rerun in an isolated tree. Regenerating numerical
proposal vectors is no longer part of strict verification.

ANTIDEGRADABLE_COMPONENT_TARGET.md gives a valid exact SDP for the maximal
AD component of this branch, with a conditional finite-K8 threshold. That
SDP has not been solved or certified. It defines a future construction and
adversarial search target, rather than an attained enhancement or H.

## 10. Final root additions: full flags, Maxwell limit, and AD budget

SINGLET_FLAGS_LOW_ORDER_WEIGHT_AND_GAUSSIAN_LIMIT.md is accepted. The exact
character-difference formula p_j=(2j+1)(c_j-c_(j+1)) is normalized correctly.
The binomial bound on almost-all-positive walk paths and its fixed-r
exponential corollary are valid. Replacing those branches by constants is a
physical postprocessing, giving the stated nonnegative objective change at
most 4 P_(k,r) S. The half-diamond bound is another valid consequence of the
same branch replacement.

The Maxwell weak-limit proof is correct. Summation by parts is exact; its
bracket converges uniformly on the scaled compact support. The scalar lazy
walk has variance 2a and an aperiodic characteristic function. Its CLT gives
the half-line Gaussian test integral, and integration by parts gives the
radial density x^2 exp(-x^2/(4a))/(2 sqrt(pi) a^(3/2)). The possible test
jump at zero has zero Gaussian limiting mass. The exact second moment gives
tightness. No local-CLT rate or quantum-channel Gaussian approximation is
asserted. The fixed-r operator branches have exponentially small probability;
the input-independent Gaussian spin label cannot substitute for the bulk
logical operator channel.

FULL_K8_ZERO_REDUCTION_TO_ANTIDEGRADABLE_COMPONENTS.md is accepted as a
conditional theorem. Generic self-complementary middle channels suffice for
flag pairing; the rank-one Singleton refinement is not silently imported.
The AD-component SDP is exactly equivalent to the specified channel mixture,
and covariance averaging acts on maps rather than restricting input states.
The rational residual budget theta1<=1/10, theta2<=9/100 yields the stated
strict two-use entropy margin above 1/200. Neither component is constructed.
The positive private witness excludes theta1=0 but not this budget. The
finite versus all-block H quantifiers are stated correctly.

Both new scripts were freshly run in isolated copies and passed. The current
AUDIT_STATUS.json lists 16 strict scripts; all final script SHA256 values
match the audited source files. The separate final report audit remains to be
completed after the parent's TeX is frozen.
