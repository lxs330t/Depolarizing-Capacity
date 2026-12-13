# A22 primary-literature audit

Date: 2026-10-22. These entries distinguish imported results, the exact parts
read, and assumptions not available for the present optimizing inputs.

## 1. Kato--Kuwahara: arXiv:2504.02235v2

Current title: *Clustering of Conditional Mutual Information via Quantum
Belief-Propagation Channels*, version dated 19 September 2025.

Primary PDF: https://arxiv.org/pdf/2504.02235 . Downloaded original text in
`sources/2504.02235.txt`. Read introduction, III.A--C, IV, relevant V
perturbative/localization mechanism, VII and Appendix-C discussion of the
operator logarithm. Web references include `turn1075view0`, `turn1086view2`.

Theorem 1 assumes quasi-local CPTP belief-propagation channels for every
specified subset-Hamiltonian update, not just a small norm of correlations.
It constructs a local recovery across a geometric separator. Theorem 2
supplies update channels under uniform rapid mixing and locality assumptions;
Theorem 3 uses uniform clustering plus further Gibbs-state input. Their
decay constants depend on the microscopic geometry/temperature data.

The transferable primitive is the reverse recoverability implication:
a constructed CPTP recovery with trace error `epsilon` bounds the CMI using
continuity of conditional entropy. A22.5 derives the exact binary-flag
version without a Gibbs assumption and without paying the quantum boundary
dimension. The actual optimizer family has neither a supplied local modular
Hamiltonian nor the BP update assumptions. One must construct its recovery
independently.

**Important correction of the abstract-level reading:** v2 explicitly calls
non-absolute convergence of the relevant CMI cluster expansion at any fixed
nonzero temperature **Conjecture 3**, and says a rigorous proof requires
additional analysis. Section VII gives a BCH/Bernoulli growth mechanism,
rough estimate (176), and numerical discussion. We must not cite it as an
established universal impossibility theorem for all quantum cluster
expansions. In particular it does not rule out our central, physically
weighted, grouped history expansion.

## 2. Fawzi--Renner: arXiv:1410.0664v3

*Quantum conditional mutual information and approximate Markov chains*.
Primary PDF: https://arxiv.org/pdf/1410.0664 . Read introduction, main theorem
statement, and especially the `Tightness` discussion with Eqs. (7)--(10).
Web source `turn1087view0`.

The main theorem gives a recovery with root fidelity at least
`2^(-I/2)`. The converse upper bound on CMI from a specified accurate recovery
uses ordinary data processing plus conditional-entropy continuity. It does
not follow by reversing the main fidelity inequality. This distinction is
important for certificate directions: a particular error upper-bounds the
best recovery error, while a dual SDP point can lower-bound that optimum.

In A22.5 the untouched root register is classical binary and its marginal
does not change under recovery. The classical-side conditional entropy lies
in `[0,1]`, yielding the better Jordan constant with no boundary dimension.

## 3. Winter: arXiv:1507.07775v6

*Tight uniform continuity bounds for quantum entropies: conditional entropy,
relative entropy distance and energy constraints*.
Primary PDF: https://arxiv.org/pdf/1507.07775 . Read Lemma 2, its Jordan
decomposition proof, and the convex-relative-entropy-distance framework.
Web source `turn1102view0`.

For trace distance `delta`, Lemma 2 bounds the quantum conditional-entropy
difference by `2delta log d_A+(1+delta)h2(delta/(1+delta))`; for cq/qc states
the coefficient two improves to one. A22.3 uses the same Jordan argument
directly for binary pinching coherence, whose range is `[0,1]` and whose
mixture convexity defect lies in `[0,h2]`. This is a specialization/reconstruction
of the method, not a claim of first discovery of continuity of coherence.

## 4. Junge--Renner--Sutter--Wilde--Winter: arXiv:1509.07127v3

*Universal recovery maps and approximate sufficiency of quantum relative
entropy*.
Primary PDF: https://arxiv.org/pdf/1509.07127 . Read Theorem 2.1, Remark 2.2,
and Corollary 4.1 (strong subadditivity). Web source `turn1077view1`.

Their recovery depends on the comparison state and channel and is a mixture
of rotated Petz maps; it fixes the comparison state. This does not establish
the analogous robust lower fidelity bound for the ordinary unrotated Petz
map. A22.4 only uses ordinary Petz as an explicit **upper-error witness** and
proves the direction needed for a CMI upper bound by data processing and
binary-coherence continuity. No unproved ordinary-Petz robustness conjecture
is used.

## 5. Bardet--Capel--Rouze: arXiv:2001.07981v3

*Approximate tensorization of the relative entropy for noncommuting
conditional expectations*.
Primary PDF: https://arxiv.org/pdf/2001.07981 . Read definitions of the
conditional expectations, Lemma 1 and Corollary 1 of Section 3, and the
surrounding clustering discussion. Web source `turn1086view1`.

The theorem compares a state's relative entropy to its projections onto two
intersecting sigma-preserving subalgebras, with multiplicative/additive
constants. The relevant additive constant depends on an overlap/order
quantity. Our finite-time shuffle is not itself a conditional expectation;
the local optimum is not necessarily invariant under the individual physical
pinches. The canonical full twirl is an expectation, but changing to that
center can lose extensive score (Round21). Moreover positive relative-entropy
estimates do not automatically control `D_A+2D_E-2D_B` by subtraction.

This literature motivates retaining an actual root pinching and an explicit
Petz comparison, but does not supply the required signed optimizer budget.

## 6. Watanabe: arXiv:1110.5746

*Private and Quantum Capacities of More Capable and Less Noisy Quantum
Channels*.
Primary PDF: https://arxiv.org/pdf/1110.5746 . Read Definitions 1--2,
relative-entropy order Eq. (8), and proof of Theorem 2.

The relevant less-noisy/divergence condition is explicitly imposed on every
tensor power. Its additivity proof uses that regularized order. It cannot be
imported from a one-copy optimizer-face stationarity identity. Round21's
exact regret identity gives a fixed-comparison inequality only on the
optimizer support; upgrading it to a stable complete/tensorized order is a
substantive missing theorem, not a routine tensorization fact.

## 7. DHM/wave comparison

The original planning read of DHM arXiv:2408.07818, Props. 5.16,8.14,9.7 and
Deng--Hani arXiv:2311.10082, Secs. 2.1,7.3,9.2 is retained in
`../../research_next_plan/wave/NOTES.md`. The lesson used here is to retain
the root/initial correlation and resum a covariant future before estimating.
A22.1 is a direct finite-group/quantum-entropy calculation on the actual
channel; no classical hard-sphere integral inequality is applied to a
quantum density matrix by analogy.
