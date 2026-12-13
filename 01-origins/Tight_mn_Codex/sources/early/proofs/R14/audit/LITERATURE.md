# D branch primary literature and exact scope

Search and inspection date: 2026-10-20. Searches covered flagged channels, conditional entropy continuity, quantum statistical ensembles, channel-capacity continuity, and transport/coupling comparisons. The proofs in PROOFS.md are self-contained reconstructions for the present finite Pauli model. No priority claim is made; a search does not establish novelty.

## 1. Flagged extensions

Graeme Smith and John A. Smolin, *Additive Extensions of a Quantum Channel*, arXiv:0712.2471v1.

Primary text inspected: https://arxiv.org/html/0712.2471v1 , Section II, Theorem 3; Section III-A, Lemma 4 and equations (9)--(13).

Relevant content: tracing out a flag recovers the original convex mixture, and flagged mixtures of degradable branches admit a degrading map. The source explicitly optimizes one common input before bounding by separate branch optima. Our D1 flag identities do not require degradability. Our actual fixed-weight branches have not been proved degradable; importing the source's single-letter quantum capacity conclusion would therefore be unjustified. Even coherent-information additivity would not establish tilted-score additivity, as Round13's erasure benchmark shows.

Farzad Kianvash, Marco Fanizza and Vittorio Giovannetti, *Bounding the Quantum Capacity with Flagged Extensions*, arXiv:2008.02461v2; Quantum 6, 647 (2022).

Primary text inspected: https://arxiv.org/html/2008.02461v2 , Introduction, Sections 3--5, and Section 7.

Relevant content: sufficient degradability conditions for flagged mixtures, including Pauli channels, and the possibility of extensions of tensor powers. Section 7 explains that optimizations and Kraus choices remain nontrivial. We use flagging as a finite entropy comparison, not as a claim that coarse error-weight flags satisfy those degradability conditions or close the capacity.

## 2. Continuity and tensor spectators

Debbie Leung and Graeme Smith, *Continuity of Quantum Channel Capacities*, arXiv:0810.4931v2; Communications in Mathematical Physics 292, 201--215 (2009).

Primary PDF inspected: https://arxiv.org/pdf/0810.4931 , Section III, Theorem 11; Section IV, Lemma 12; regularized coherent-information formula in Theorem 6.

Relevant content: a telescoping argument bounds output entropy changes linearly in the number of uses, uniformly over a complete reference, and transfers such bounds to regularized capacities. D2/D7 use the same logical need for spectator-uniform estimates, but obtain their one-step estimate by a classical coupled-error mark and controlled receiver unitaries. They do not assume diamond closeness; D9.3 shows a case where that distance tends to its maximum.

Koenraad Audenaert, Bjarne Bergh, Nilanjana Datta, Michael G. Jabbour, Angela Capel and Paul Gondolf, *Continuity Bounds for Quantum Entropies Arising from a Fundamental Entropic Inequality*, arXiv:2408.15306v3.

Primary text inspected: https://arxiv.org/html/2408.15306v3 , Introduction and Section 2.

Relevant content: entropy and conditional-entropy continuity, including the case of a shared conditioning marginal. These results are useful if a later candidate witness is given only approximately. They are not a substitute for our coupled-unitary identity, and no small trace distance of an entire microcanonical and canonical channel is assumed.

## 3. Statistical-mechanical ensemble equivalence: a useful warning

Fernando G. S. L. Brandao and Marcus Cramer, *Equivalence of Statistical Mechanical Ensembles for Non-Critical Quantum Systems*, arXiv:1502.03263v1.

Primary text inspected: https://arxiv.org/html/1502.03263v1 , Theorem 1, Proposition 2, and Section III.

Relevant content: finite correlation length and finite-range assumptions give local-state equivalence on restricted regions; Section III explicitly distinguishes this from global closeness. The arbitrary high-rank singlet encodings in the present capacity problem have not been shown to satisfy those spatial assumptions. We therefore do not import its local-state theorem as a global reference-preserving capacity converse. Our D4 equivalence is a uniform comparison of a specified entropic functional, proved directly by error coupling.

Hal Tasaki, *On the Local Equivalence between the Canonical and the Microcanonical Distributions for Quantum Spin Systems*, arXiv:1609.06983.

Primary abstract inspected: https://arxiv.org/abs/1609.06983 . The attempted HTML version did not load, so no detailed theorem from it is used. Its local-state and high-temperature setting reinforces the scope distinction above, but contributes no assumed step to our proof.

## 4. What these sources do not resolve

None of these primary results proves a signed finite comparison between the true two-block shell optimum and two legal local inputs on the complete singlet multiplicity space. The all-input error-layer transport theorem removes one common-input relaxation cost, but the same-shell cross-block quantity remains a separate unknown. Neither a small flag, statistical-mechanical terminology, nor a continuity modulus gives its effective blocklength tail.

## 5. Second-pass primary sources and exact imported statements

Nathan Ross, *Fundamentals of Stein's Method*, arXiv:1109.1880v1.

Primary PDF inspected: https://arxiv.org/pdf/1109.1880 , Proposition 2.4, Lemma 2.5(2), printed pages 8--9, and the following independent-sum section.

The specific imported statement is the normal Stein solution bound \(\|f_h''\|_\infty\le2\|h'\|_\infty\). Root and D directly derive the third-moment Wasserstein estimate used in this round. The source's different fourth-moment Theorem 3.2 is not misidentified as that estimate. This classical approximation acts on the error-count coordinate only; it supplies no bosonic Gaussian-channel optimizer theorem.

Benjamin Schumacher and Michael D. Westmoreland, *Relative Entropy in Quantum Information Theory*, arXiv:quant-ph/0004045v1.

Primary PDF inspected: https://arxiv.org/pdf/quant-ph/0004045 , Section 4, maximal-distance characterization and equations (44)--(52), especially the minimax relative-entropy radius in (52).

This supports the one-use Holevo information radius used in B's exact identity \(U(K)=2\chi(K)\). B also reconstructs the necessary finite-dimensional argument. The old text's subsequent additivity discussion is not imported as a current theorem, and one-use Holevo information is not identified with regularized classical capacity. The actual singlet extensive gap is established by the independent entropy argument, not assumed from the radius formula alone.

Michal Horodecki and Pawel Horodecki, *Reduction Criterion of Separability and Limits for a Class of Protocols of Entanglement Distillation*, arXiv:quant-ph/9708015v3.

Primary PDF inspected: https://arxiv.org/pdf/quant-ph/9708015 , reduction criterion and Appendix A's decomposition of the reduction map through transposition.

For the exact one-error complement, A/B/D use the directly checked CP map \(\mathcal R\circ T\), whose Choi matrix is \(I-F\succeq0\), to derive \(\rho_{RE}\preceq I_R\otimes\rho_E\) from PPT. This gives its conditional-entropy consequence. The positive-density shells are independently shown NPT; no PPT simplification is carried to them from the one-error theorem.

Reinhard F. Werner, *Optimal Cloning of Pure States*, arXiv:quant-ph/9804001v1.

Primary PDF inspected: https://arxiv.org/pdf/quant-ph/9804001 , equation (3.3), its trace-preserving normalization, and the reduced-clone visibility formula.

At \(d=2,N=1,M=2\), the map is exactly \((2/3)P_{\rm sym}(X\otimes I)P_{\rm sym}\). B's direct marginal calculation then proves antidegradability at total-Pauli probability \(p=1/4\). Optimality of cloning is not needed in the audit; only the explicit CP two-output extension and its identical marginals are used.

Igor Devetak, *The Private Classical Capacity and Quantum Capacity of a Quantum Channel*, arXiv:quant-ph/0304127v6.

Primary PDF independently inspected: https://arxiv.org/pdf/quant-ph/0304127 , Theorem 5, its direct coding proof, and Proposition 7.

These supply the standard coherent-information achievable rate and its regularized identification with unassisted quantum capacity. The audited consequence is \(Q(\mathcal N_p)\ge\max\{0,1-h_4(p)\}\), combined with the explicitly inherited singlet-rate limit in the root's entropy-window argument. No new achievable coding theorem or effective singlet blocklength threshold is inferred from this source. The operational identification of the historical noisy-EPR task remains an inherited premise, not something re-proved by this citation.
