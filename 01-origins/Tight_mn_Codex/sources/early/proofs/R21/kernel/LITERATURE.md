# B21 primary-literature readings and theorem scope

Read date: 2026-10-22. These are primary papers actually opened and read during this branch. The first two readings preceded the construction. No priority is claimed for stabilizer parity codes, quadratic-metric data processing, or standard relative-entropy bounds. The branch's contribution to this project is the actual-singlet interface, exact weighted four-spin coefficients, and explicit scale limitation.

## B-L1. Complete entropy production and conditional expectations

Li Gao and Cambyse Rouzé, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3.

Primary full PDF:
https://arxiv.org/pdf/2102.04146

Read the introduction, Theorems 1.1–1.6 and the definitions of complete MLSI/SDPI and approximate tensorization; the scale branch independently checked the random-transposition specialization in Section 7.1, Proposition 7.3/Example 7.4. Retrieval in this branch: `turn996view0`.

The relevant hypotheses include a declared GNS-symmetric quantum Markov semigroup, its fixed-point conditional expectation, an invariant state, and quantitative spectral/index data. Completeness handles arbitrary quantum reference dimension for the stated entropy contraction. Approximate tensorization concerns the specified conditional expectations and their relative entropies.

These results do not order the signed quantity receiver-minus-environment after subtracting two lower entropy-production bounds. They also do not assert that an external local optimizer follows the same physical deletion history as a joint optimizer. Consequently no complete-MLSI constant is used as a proof of an effective optimized gain tail here.

## B-L2. Exact qubit hypercontractive tensorization

Dong, Gao, Ou, Yao and Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, arXiv:2606.17729v3.

Primary full PDF:
https://arxiv.org/pdf/2606.17729

Read the introduction and Theorems 1.1–1.4, together with the stated PODS and weighted-norm setup. Retrieval in this branch: `turn1011view0`; root independently retrieved and checked the full paper as `turn1003view1`.

Theorem 1.3 gives the stated exact qubit PODS tensorization. The norms and invariant reference state are part of the theorem's hypotheses. A usual Schatten/Kosaki hypercontractive inequality cannot be converted into a strict contraction after blindly adding an unprocessed identity ancilla: a test supported wholly on that ancilla already prevents that conclusion. No such unsupported complete-reference step is used in B21.

The paper suggests studying actual weighted modes rather than ordinary unweighted enumerators. It supplies neither the sign of the receiver-versus-environment comparison nor an external optimizing-input comparison. B21.3 instead proves its particular quadratic contraction directly from the actual replacement term and a Schur complement.

## B-L3. Quantum chi-square metrics and mixing

K. Temme, M. J. Kastoryano, M. B. Ruskai, M. M. Wolf and F. Verstraete, *The chi-square divergence and mixing times of quantum Markov processes*, arXiv:1005.2358.

Primary full PDF:
https://arxiv.org/pdf/1005.2358

Actually read Section II, Eq. (7), the family ordering around Eq. (20), Theorem 4 and its proof, Proposition 6 and its proof, and the spectral setup of Theorem 9. Retrievals: `turn1021view0`, `turn1022view0`, `turn1022view1`.

Theorem 4 and Proposition 6 give monotonicity of the stated quantum quadratic forms/divergences under CPTP maps. The endpoint alpha=0 or 1 form agrees, on Hermitian perturbations, with the inverse-state quadratic form used in B21.3. Theorem 9 is a fixed-state mixing statement with its declared weighted singular value; it does not provide a uniform gap over every growing encoded module.

B21.3 gives a self-contained block-matrix proof of the needed endpoint monotonicity, including support issues, and a self-contained proof of the entropy upper bound. Therefore the finite-module amplification does not depend on an unverified literature transfer. Its strict coefficient uses the actual channel's positive all-replacement term. It is **not** asserted as a strict complete SDPI for arbitrary reference-supported perturbations. Full reference systems are kept separately in the exact score/leakage identities B21.10–B21.12.

B21.6 provides an actual growing-module family with its weighted coefficient tending to one. This explains why fixed-state mixing intuition alone does not close the effective scale problem.

## B-L4. The global-parity outer code is standard

Daniel Gottesman, *Stabilizer Codes and Quantum Error Correction*, PhD thesis, arXiv:quant-ph/9705052.

Primary full PDF:
https://arxiv.org/pdf/quant-ph/9705052

Actually read Section 8.1, especially Eqs. (8.1)–(8.2) and the two-generator distance-two construction. Retrievals: `turn1021view1`, `turn1022view2`.

For every even number of logical qubits the familiar two global X/Z checks define a distance-two code with two stabilizer generators. B21.1 applies the product of these checks to each logical bit of an arbitrary flat singlet module; choosing a multiple of four avoids phase signs in the compact Pauli expansion. The existence of the outer code is not new.

The facts needed for this task are proved directly: exact all-module marginals, decoupling of the whole quantum purifier from every one-module input and bath, the fixed entropy loss, and the actual score/whole-bath identities. The physical four-spin inner module then raises the displayed certificate's exact physical distance to four. None of this proves that a globally optimizing input is flat or of stabilizer form.

The later construction in HARD_PARITY.md uses only one spectral parity check on an arbitrary exact mixed optimizer. Its marginal generally moves. The exact support-face first variation of the entropy score cancels that movement, producing the constant same-score gain. The stabilizer literature above is not being cited as a theorem proving this optimizer-sensitive entropy identity.

## Qualitative nonsaturation is not a priority claim

The hard-parity theorem has the global consequence that a positive limiting rate cannot be attained by a finite normalized t-score. This qualitative consequence can also be obtained from the inherited equality with ordinary quantum capacity, the usual coherent-information achievable rate, and positive actual leakage for a mixed finite-block input. The contribution recorded here is the constructive parity input and explicit constant improvement of the **same** score, with its exact support-face stationarity and weighted nontraceless coefficient. No new-priority claim is made for qualitative capacity nonsaturation or degenerate coding.

## Inherited rather than new readings/results

Complete output spin flags and input-independent spin probabilities are already in Round16. Ordinary Shor–Laflamme/MacWilliams enumerators and their inability to determine these full entropies were already studied in Rounds12/15. Their rediscovery is not counted as a Round21 result. The exact stopped-deletion identity and physical length-reduction constant in B21.45 are inherited assumptions checked in the round's frozen target; B21 does not reprove them or present them as new.

## What the cross-field reading permits

It supports studying a weighted operator Gram relative to the actual noisy state and treating high-order correlations explicitly. It does not license a uniform growing-block contraction, a universal sum of unconditional local leakage terms, a subtraction of lower entropy-production inequalities, or a change of optimizer inside a common physical-history identity. Those are precisely the limitations recorded in PROOFS.md B21.5–B21.7.
