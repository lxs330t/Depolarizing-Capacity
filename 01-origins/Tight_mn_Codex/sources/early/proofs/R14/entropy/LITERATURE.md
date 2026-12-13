# B: primary literature audit and its exact usable scope

Research date: 2026-10-20. The search covered operator spaces, quantum probability, statistical mechanics, entropy-production methods, signal-ensemble geometry, and canonical purification. Entries distinguish a theorem whose assumptions were inspected from a connection identified only at abstract level. No result below is silently imported as the missing finite signed compensation theorem.

## 1. Information radius: a usable theorem and a proved obstruction

**Benjamin Schumacher and Michael D. Westmoreland, “Optimal signal ensembles,”** [quant-ph/9912122v1](https://arxiv.org/html/quant-ph/9912122v1), Sections 3–5, especially equations (8), (17), and (19). The full relevant argument was read.

For finite-dimensional output ensembles, the optimized Holevo quantity equals a minimum relative-entropy radius. An optimal mean output has maximal support and is a radius center. The paper uses the identity expressing the ensemble-average divergence to another state as its Holevo quantity plus the mean-output divergence.

This is directly applicable to B29–B34. It identifies the proposed one-Bob-state cross-entropy relaxation exactly as \(2\chi(K)\). B35–B41 then prove an extensive relaxation gap for the actual complete singlet channel on a whole positive-rate interval. This does not concern the regularized classical capacity, and does not obstruct every variational entropy method.

## 2. Quantum Brascamp–Lieb duality: a precise dictionary, not the desired inequality

**Mario Berta, David Sutter, and Michael Walter, “Quantum Brascamp-Lieb Dualities,”** [1909.02383v3](https://arxiv.org/html/1909.02383v3), Theorem II.1 and Fact II.2. The statements and proof were inspected.

Theorem II.1 assumes positive reference operators and positive coefficients, and makes a relative-entropy inequality for positive trace-preserving maps equivalent to a trace-exponential inequality. This supplies a genuine noncommutative dual language. It does not prove its best constant for our physical kernels.

The target \(2I_c-S\) has signed entropy terms and a reference constrained to purify the input. A valid application must preserve those features or account for every relaxation. B29–B41 show that one seemingly natural choice of optimization order instead yields a macroscopically loose Holevo-radius quantity. Coupled reference choices and a dual retaining the signed structure remain possible.

## 3. Multi-index operator norms: check the free auxiliary and linear constraints

**Omar Fawzi, Jan Kochanowski, Cambyse Rouzé, and Thomas Van Himbeeck, “Additivity and chain rules for quantum entropies via multi-index Schatten norms,”** [2502.01611v2](https://arxiv.org/html/2502.01611v2), Theorems 4.11, 4.13, 4.16; Definitions 4.14–4.15. These statements and their nearby explanations were inspected.

The paper proves multiplicativity of specified completely bounded multi-index norms for CP maps, sequential-composition bounds, and versions under linear input constraints. The restricted state space imposes
\[
(\otimes_i\mathcal N_i)(\operatorname{Tr}_E\rho)
  =(\otimes_i\tau_i)\operatorname{Tr}\rho,
\]
and the norm maximizes over an arbitrary auxiliary \(E\).

This is promising for a correctly formulated shell-kernel bound. It does not identify the \(2I_c-S\) optimization, or its canonical-purification constraint, with one of those CB norms. Discarding that distinction could change the optimizer problem. No tilted-objective additivity theorem was inferred from the paper.

## 4. Microcanonical channels: distinguish channel postselection from one-copy thermality

**Philippe Faist and Sumeet Khatri, “Maximum channel entropy principle and microcanonical channels,”** [2508.03994v1](https://arxiv.org/html/2508.03994v1), Theorems 6.1 and 6.8, Section 6 and nearby proofs. These statements were read, including the input and reduction scope.

Theorem 6.1 is a genuine general CP-order postselection theorem for permutation-invariant channels, involving reference filters, a de Finetti purification, fidelity factors, and polynomial prefactors. It is not merely a theorem about iid inputs.

Theorem 6.8 compares a one-copy averaged output, obtained from a specified full-rank iid purification input to an approximate microcanonical channel, with a thermal-channel output. Its hypotheses include input eigenvalue bounds and explicit microcanonical tolerances.

Neither conclusion currently gives our all-encoded-input signed score comparison. One-copy closeness cannot replace a global entropic estimate. CP domination alone is also insufficient to control the needed signed entropy. In Round14 the separately proved Pauli coupling and root's Stein transport yield direct all-input weight conversions; the hard within-shell quantum kernel is retained.

## 5. Quasifactorization: strong hypotheses that shell channels do not automatically satisfy

**Nicholas LaRacuente, “Quasi-factorization and Multiplicative Comparison of Subalgebra-Relative Entropy,”** [1912.00983v6](https://arxiv.org/html/1912.00983v6), Theorems 1.1 and 1.3 and their hypotheses. These statements were inspected.

The exact conditional-expectation inequality uses a commuting square. Multiplicative comparison of relative entropies requires explicit two-sided Loewner comparability, with constants depending on the comparison. Complete quasifactorization retains arbitrary auxiliary systems.

Our shell channels are not given as commuting conditional expectations, and distinct weight-shell Choi supports differ. The physical \(p>0\) Bob floor does not create a uniform floor for every shell, nor dimension-independent comparison constants. A new theorem identifying suitable algebras and controlling their actual constants would be needed before applying this machinery.

**Ángela Capel, Angelo Lucia, and David Pérez-García, “Quantum conditional relative entropy and quasi-factorization of the relative entropy,”** [1804.09525](https://arxiv.org/abs/1804.09525). This round inspected the abstract; no exact theorem from this source was used.

## 6. Conditional entropy power inequalities: an informative analogy with a missing channel dictionary

**Giacomo De Palma and Stefan Huber, “The conditional entropy power inequality for quantum additive noise channels,”** [1803.00470v2](https://arxiv.org/abs/1803.00470). This round inspected the primary abstract.

The result concerns additive noise and requires input and noise to be conditionally independent given the memory. Its Gaussian saturation and noise-interpolation perspective motivate looking for a finite fresh-noise identity. B17–B18 provide that identity directly for Pauli noise.

No bosonic Gaussian representation of the complete singlet multiplicity channel was established. Gaussianizing the classical total error count does not satisfy the channel assumptions of a bosonic EPI. The fresh conditional-information loss also has a signed joint-versus-local excess that the EPI analogy alone does not control.

## 7. Canonical purification and quantum correlation tradeoffs

**Souvik Dutta and Thomas Faulkner, “A canonical purification for the entanglement wedge cross-section,”** [1905.00577](https://arxiv.org/abs/1905.00577). The primary abstract and definition-level context were inspected; no holographic theorem was imported.

The entropy of one side of the canonical purification is reflected entropy. This identifies the quantity in C31 exactly; its elementary comparison with input mutual information is rederived in C32–C34. General singlet-channel inputs have no holographic, approximate Markov, or small-reflected-entropy-gap hypothesis.

**Masato Koashi and Andreas Winter, “Monogamy of entanglement and other correlations,”** [quant-ph/0310037](https://arxiv.org/abs/quant-ph/0310037). The primary abstract was reread this round. Its quantum-versus-classical correlation tradeoff motivates studying the actual ensemble Jensen gains in C29, but no bound on those specific gains was derived here.

**John A. Smolin, Frank Verstraete, and Andreas Winter, “Entanglement of assistance and multipartite state distillation,”** [quant-ph/0505038](https://arxiv.org/abs/quant-ph/0505038). The primary abstract was inspected. Its regularized assistance theorem and environment-assisted channel task do not provide a finite local witness without additional measurements/resources. The task and quantifiers differ from target F.

## 8. What the search changed

The literature supports retaining genuine conditional entropy, full auxiliary systems, and the original order of optimization. It suggests useful dual languages and canonical-purification bookkeeping, but does not supply the missing signed constant for fixed-density physical errors.

The rigorous new conclusions of this branch are a uniform finite-noise modulus, an actual-maximizer obstruction to one direct antidegradable anchor, and the precisely scoped extensive gap of one Bob-reference relaxation. The final global compensation inequality and its effective fusion tail remain unproved.
