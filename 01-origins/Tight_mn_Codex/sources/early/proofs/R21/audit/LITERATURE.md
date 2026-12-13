# D21 primary literature actually consulted

This ledger distinguishes imported facts, methodological inspiration, and facts that do not apply to the frozen target. All files are derivations for the total-Pauli parameter p. No literature priority is asserted for the derived statements. The effective tail for the actual Pauli/singlet gain remains open.

## 1. Frenkel: relative entropy and negative-trace matrix pencils

Péter E. Frenkel, *Integral formula for quantum relative entropy implies data processing inequality*, Quantum 7, 1102 (2023), arXiv:2208.12194v4.

Primary full text read: https://arxiv.org/html/2208.12194v4

Read scope: introduction equation (1), negative-trace variational facts, the relative-entropy integral representation and its data-processing application. The imported ingredient is the integral of the negative trace of an affine Hermitian pencil. R20 had already applied it to the fixed-quantum-conditioning response. D21.1 derives, rather than attributes to the paper, the continuous response density and its probability-potential/convex-order representation, Lipschitz bound and curvature variation bound. The paper does not give the actual Pauli gain-tail converse, nor an external optimizing-input comparison.

## 2. Smith–Smolin: true Pauli degeneracy, rather than scalar classical-error surrogates

Graeme Smith and John A. Smolin, *Degenerate Quantum Codes for Pauli Channels*, Phys. Rev. Lett. 98, 030501 (2007), arXiv:quant-ph/0604107.

Primary full text read: https://arxiv.org/pdf/quant-ph/0604107

Read scope: regularized coherent information, cat-code construction and its syndrome/logical-error accounting, including equations (5)-(6). The relevance is that physically coherent degenerate error sectors can change achievable coherent information; error counts alone do not preserve the coding problem. The results are achievability examples and do not prove a universal converse. Their input code families are not automatically the complete singlet optimization domain used here. This literature supports retaining actual weighted Pauli operator geometry, not replacing it by a flagged erasure channel in the target proof.

## 3. Grassl–Beth–Pellizzari: known-location erasure and the four-qubit boundary

Markus Grassl, Thomas Beth and Thomas Pellizzari, *Codes for the Quantum Erasure Channel*, Phys. Rev. A 56, 33 (1997), arXiv:quant-ph/9610042v2.

Primary full text consulted: https://arxiv.org/pdf/quant-ph/9610042

Read scope: the known-position error model and the four-qubit one-erasure code/minimality discussion. This distinguishes correction of a known erasure from correction of an unlocated Pauli error. D21.2 verifies the relevant complete-singlet isometry and all six pair projectors independently; it does not identify the paper's particular code with the singlet code by assumption. The erasure-channel literature is used as a comparison model and a compatibility check, not as a solution for the actual depolarizing channel.

## 4. Leditzky–Leung–Smith: clean analytic models can have genuine joint gain

Felix Leditzky, Debbie Leung and Graeme Smith, *Dephrasure channel and superadditivity of coherent information*, Phys. Rev. Lett. 121, 160501 (2018), arXiv:1806.08327v3.

Primary full text consulted: https://arxiv.org/pdf/1806.08327

Read scope: channel and regularized coherent-information definitions, the analytic weighted repetition family, and the separate threshold limitation discussed with Appendix F. The paper provides a simple noisy-channel setting where nonadditivity is substantial and exactly analyzable for specified inputs. This motivates auditing a candidate universal local-response argument against a clean comparison channel. Its objective is coherent information, while the frozen finite-block objective here is 2 I_c minus input entropy; its channel and code domain differ too. No dephrasure threshold or coding rate is imported into a Pauli/singlet bound.

## 5. Cubitt–Elkouss–Matthews–Ozols–Pérez-García–Strelchuk: delayed detection is real in general channel families

Toby Cubitt, David Elkouss, William Matthews, Maris Ozols, David Pérez-García and Sergii Strelchuk, *Unbounded number of channel uses may be required to detect quantum capacity*, Nature Communications 6, 6739 (2015), arXiv:1408.5115.

Primary full text consulted: https://arxiv.org/pdf/1408.5115

Read scope: the stated arbitrarily delayed coherent-information positivity result and its erasure/private-state switched-channel mechanism. It cautions against deriving a uniform finite-length conclusion from generic quantum-channel regularization alone. Its channel family varies with the requested delay and uses a much richer structure than the fixed qubit depolarizing family. It does not establish undecidability for the present channel, nor an actual delayed-singlet gain example. D21.3 is an independent scalar-relaxation construction with an explicitly narrower constraint set, not an application of this theorem to N_p.

## 6. Nutz–Wang–Zhang: convex order and martingale couplings

Marcel Nutz, Ruodu Wang and Zhenyuan Zhang, *Martingale Transports and Monge Maps*, Annals of Applied Probability (2024), arXiv:2209.14432v2.

Primary full text consulted: https://arxiv.org/pdf/2209.14432

Read scope: the convex-order definition, Theorems 2.1 and 2.3, the refinement of Strassen's theorem in Theorem 3.1, and the distinction between matching marginal laws and retaining a specified underlying random-variable representation. The relevance is D21.1's newly derived pair of mean-zero probability measures in convex order. Classical martingale coupling is a possible language for organizing scalar compatibilities across cuts. A classical coupling of separately obtained measures is not a physical quantum instrument, does not preserve the actual Pauli bath coherences, and does not compare external optimizer histories. No martingale-transport theorem is required in the proofs: the convex-order statement is proved directly from hinge potentials.

## Research consequence

The literature supports two distinct moves: exploit actual signed operator-pencils more deeply, and explicitly test the boundary of what their scalar images retain. D21.1 makes the scalar image stricter. D21.2 shows that even individually realizable actual response shapes plus full-singlet erasure compatibility can belong to a different global channel with joint gain. A successful next bridge must couple the **same actual Pauli error geometry** across the relevant cuts and lawful optimizer comparisons, rather than merely collecting more independently feasible scalar kernels.
