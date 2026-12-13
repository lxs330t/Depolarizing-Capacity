# A25 primary literature: information geometry, skew divergence and testing

Accessed 2026-10-23. Only primary papers are used for mathematical claims.
The principal new calculation is the exact kernel transform in PROOFS
A25.18–20. The effective actual `G_n` tail remains open.

1. **Andrew Lesniewski and Mary Beth Ruskai**, *Monotone Riemannian metrics
   and relative entropy on noncommutative probability spaces*, J. Math.
   Phys. 40, 5702–5724 (1999).
   [arXiv:math-ph/9808016](https://arxiv.org/abs/math-ph/9808016),
   [author-hosted original PDF](https://lesniewski.us/papers/papers_2/MonotoneRiemannianMetrics.pdf).
   Cross-domain input: relative-entropy Hessians as monotone quantum
   information metrics. We use only BKM monotonicity, and give the needed
   data-processing differentiation proof in A25.1. A generic monotone
   metric theorem does not control the sign of `J_A+2J_E-2J_B`.

2. **Koenraad M. R. Audenaert**, *Quantum Skew Divergence*, J. Math. Phys.
   55, 112202 (2014).
   [arXiv:1304.5935](https://arxiv.org/abs/1304.5935).
   Full text read: `sources/1304.5935.txt`, definition and Theorem 1,
   Section 3; derivative-of-logarithm tools in subsequent sections.
   A skewed reference `(1-epsilon) beta+epsilon tau` bounds
   `D(tau||reference)` by `-log epsilon`, including singular endpoints.
   This is established theory, not a new present-round gain bound.
   It explains the R22 soft-reference construction and A25.7–9.

3. **Péter E. Frenkel**, *Integral formula for quantum relative entropy
   implies data processing inequality*, Quantum 7, 1102 (2023).
   [arXiv:2208.12194](https://arxiv.org/abs/2208.12194),
   [published DOI](https://doi.org/10.22331/q-2023-09-07-1102).
   Full original provided at `../literature/2208.12194.pdf` and `.txt`.
   Theorem 6 expresses Umegaki relative entropy through positive/negative
   parts of affine matrix pencils. It supplies the noncommutative
   justification behind the testing integral used below; no classical
   diagonalization of the two states is assumed.

4. **Christoph Hirche and Marco Tomamichel**, *Quantum Rényi and
   f-divergences from integral representations*, Commun. Math. Phys.
   (2024), DOI 10.1007/s00220-024-05087-3.
   [arXiv:2306.12343](https://arxiv.org/abs/2306.12343).
   Full original read at `../literature/2306.12343.txt`: Eq. (1.6),
   Section 2.3 for the forward/reverse hockey-stick formula; Eq. (1.7)
   and Section 2.6, Eq. (2.60)–(2.63) for integral/BKM chi-square;
   Section 2.2 for the testing variational formula and data processing.
   These identities are decisive: a soft BKM layer becomes a positive
   weighted testing cutoff; rank-bounded BKM chi-square also caps the
   ultra-high likelihood tail. In particular this is **not** the Petz
   Pearson `Tr tau^2 beta^(-1)-1`. The present exact soft/hard kernel
   weights are derived from their known representation.

5. **Mario Berta, Ludovico Lami and Marco Tomamichel**, *Continuity of
   entropies via integral representations*, IEEE Trans. Inf. Theory
   (2025), DOI 10.1109/TIT.2025.3527858.
   [arXiv:2408.15226](https://arxiv.org/abs/2408.15226),
   [HTML original](https://arxiv.org/html/2408.15226v2).
   Full original at `../literature/2408.15226.txt`, introduction Eq. (1),
   Theorem 1 and its proof. This develops dimension-independent
   one-sided entropy continuity from the testing representation. The
   equal-marginal applications are relevant to our fixed-marginal chord.
   They do not supply the physical signed-curvature/deficit inequality:
   their domination parameter cannot simply be made polynomial for all
   product-marginal input pairs.

6. **Dénes Petz**, *Sufficient subalgebras and the relative entropy of
   states of a von Neumann algebra*, Commun. Math. Phys. 105, 123–131
   (1986).
   [author-hosted original PDF](https://math.bme.hu/~petz/pdf/29suff.pdf).
   Cross-domain interpretation checked: equality of statistical
   distinguishability corresponds to sufficiency/coarse graining.
   This motivates measuring which high-likelihood tests survive into
   actual `B` and `E`, rather than estimating three unrelated norms.
   No recovery or sufficiency hypothesis is asserted for the actual
   depolarizing singlet channel; none is used in the current proof.

## Relationship to earlier rounds

`research_round22/history/PROOFS.md`, A22.54–58 already pays a root
relative-entropy ledger with the soft comparator. Its joint regret
retains `(1-q)G_n`, an explicit obstruction to declaring closure.
`research_round23/regret/PROOFS.md`, C23.3–9 already establishes the
fixed-channel and conditional-memory Bregman identities and the constants
`[-D,3D]`. A25.7–9 are recognized as these mechanisms in the marginal
product chord. The present contribution is the exact operational cutoff
dictionary, its quantitative two-ended localization, and the genuine
actual-channel obstruction to dropping deficits.

All literature inputs survive arbitrary finite quantum memory because
they apply to `id_C tensor M`. The product-root rank estimate has its own
explicit domain and is not silently extended to a nonexistent quantum
conditional product state.
