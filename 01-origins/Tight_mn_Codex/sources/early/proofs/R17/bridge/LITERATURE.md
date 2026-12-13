# C17 primary literature and exact transfer scope

This is a targeted cross-field search, not an exhaustive census. Only primary documents are used for mathematical claims. No result below is asserted to imply the missing effective gain bound. Direct quotes are avoided.

## 1. Quantum Brascamp–Lieb duality

Mario Berta, David Sutter, Michael Walter, *Quantum Brascamp–Lieb Dualities*, arXiv:1909.02383v3.

Primary full text: https://arxiv.org/html/1909.02383v3

Actually read: §II.1 Theorem II.1, Fact II.2 and proof, Remark II.4 support conditions, Corollary II.5; §II.3 tensorization; §III.4 minimum-output-entropy formulation.

Useful: entropy comparisons have matrix-exponential duals via the Gibbs/relative-entropy variational principle. This offers a route to certificates that avoids interpreting every comparison as an explicit code construction. Limits: the stated theorem has nonnegative entropy/divergence weights in a specified arrangement. Our objective contains a difference between two channel-output entropies and an input entropy. Rewriting it does not automatically fit those hypotheses. The paper explicitly explains why general quantum tensorization can fail. A dual formulation relocates the hard constant; it does not bound it.

Retrieval references: turn772view1, turn774view3, turn775view3. Root should open the primary URL before any user-facing citation.

## 2. Potential capacity and strong contextual additivity

Andreas Winter, Dong Yang, *Potential Capacities of Quantum Channels*, arXiv:1505.00907v5.

Primary full text: https://arxiv.org/html/1505.00907v5

Actually read: §II definitions; §IV-C Definition12, Definition13, Proposition14 with proof, Corollary15, lifting discussion.

Useful: distinguishes ordinary regularization from an arbitrary contextual channel, and shows why a suitable additive extension can upper-bound contextual usefulness. The Hadamard proof supplies a legal common classical condition through measure-and-prepare degradation. Limits: the theorem concerns optimized coherent information, not t=2Ic-S. Round16 already supplies a strict generic counterexample to transferring that additivity to t. Our real multiplicity kernels have not been shown Hadamard, and a free measurement of their quantum memory is not legal. Arbitrary-context potential optimization can be harder than the original problem.

Retrieval references: turn772view2, turn774view4, turn788view1.

## 3. A recent amortization collapse has a narrower meaning

Chengkai Zhu, Hongyu Mao, Kun Fang, Xin Wang, *Geometric optimization for quantum communication*, arXiv:2509.15106v2.

Primary full text: https://arxiv.org/html/2509.15106v2

Actually read: §4.5 Definitions6–7, Lemmas14–15, Remark4, Theorem2 and its proof, plus the methods overview.

Useful: the proof writes the change of a particular channel divergence as ordinary coherent information plus D(output marginals)-D(inputs), then applies data processing. This is a precise example of legitimate amortization cancellation. Limits: their quantity is an unstabilized relative-entropy amortization with two input states. Remark4 explicitly distinguishes another operational side-information definition. It does not prove our tilted entropy objective tensorizes, does not replace the three different causal conditioning systems, and does not select a lawful local state pair. Numerical extension searches in the paper are independent bounds, not a global certificate for our finite objective.

Retrieval references: turn774view1, turn775view0, turn788view0.

## 4. Quantum information combining / Mrs. Gerber mechanisms

Christoph Hirche, David Reeb, *Bounds on Information Combining With Quantum Side Information*, arXiv:1706.09752v2.

Primary full text: https://arxiv.org/html/1706.09752v2

Actually read: introduction and §IV setup, §V/VI proof architecture, §VII conjecture/saturation overview.

Useful: entropy-constrained mixing with quantum memory can demand a separate noncommutative inequality; scalar conditional averaging is insufficient. Their use of fidelity, recoverability, and cq channel duality suggests ways to test a local entropy/leakage frontier. Limits: binary cq input combining and its independence structure are not the arbitrary quantum multiplicity transition problem. Neither the conjectured optimal bound nor the proved cq bounds can be assumed for our internal causal memory. This source motivates C17.26c–g, not a theorem transfer.

Retrieval references: turn787search1, turn788view2.

## 5. Tuned semigroups and supporting lines: a particularly relevant recent lead

Kun Fang, *Entanglement cost of quantum depolarization*, arXiv:2610.00187v1.

Primary PDF: https://arxiv.org/pdf/2610.00187 ; abstract: https://arxiv.org/abs/2610.00187 . Full HTML retrieval failed; the PDF was read instead.

Actually read: pp.1–6, §3.1 Lemma2, Lemma3 and Theorem1 proof; theorem scope and construction in §3.2. Not independently audited: every assertion in the rest of the17-page paper.

Useful mechanism: tune the reference state and a reversible qubit generator so its entropy/Dirichlet bound matches a supporting line of the desired one-pair entanglement curve; tensorization then supplies the many-pair statement. This suggests searching for a supporting-line certificate of the relevant entropy/leakage frontier, instead of applying an untuned positive entropy inequality. Limits: the operational quantity is entanglement COST. Equality with formation cost is not equality with one-way distillation or channel capacity. The relevant capacity inequality has signed output entropy terms and arbitrary quantum causal conditions. Those require a new argument. Its isotropic depolarizing parameter is4p/3 in our total-Pauli convention.

Retrieval references: turn796view0, turn797view0.

## 6. Exact qubit hypercontractive tensorization: applicability must be earned

Yangjing Dong, Li Gao, Fengning Ou, Penghui Yao, Haigang Zhou, *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*, arXiv:2606.17729v3.

Primary full text: https://arxiv.org/html/2606.17729v3

Actually read: introduction, precise Theorems1.1–1.3 and PODS discussion, qubit specialization overview; not a full independent proof audit of all1389HTML lines.

Useful: genuine dimension-independent inequalities and exact qubit tensorization require structural hypotheses such as a fixed full-rank invariant state, reversibility, and positive off-diagonal scaling in one basis. Limits: a trace-constant instrument on changing multiplicity spaces is not automatically a qubit PODS semigroup. Classical spin birth–death form does not verify PODS for the full noncommutative algebra. Even an ordinary log-Sobolev inequality is not yet the signed quantum-conditioned comparison required here.

Retrieval reference: turn796view2.

## 7. Why a general regularization slogan is not an effective modulus

Toby Cubitt et al., *Unbounded number of channel uses are required to see quantum capacity*, arXiv:1408.5115.

Primary abstract read: https://arxiv.org/abs/1408.5115 . No detailed theorem imported.

Scope: for every prescribed number of uses, the source constructs channels whose coherent information vanishes through that blocklength but whose capacity is positive. This warns against extrapolating a generic finite-block criterion into a universal finite cutoff. It is not an obstruction proved for fixed qubit depolarizing channels or our complete singlet restriction, and it is not by itself an undecidability theorem for ordinary quantum capacity. C17 therefore seeks explicit actual-family constants rather than a general-channel convergence assertion.

Retrieval reference: turn791academia35.

## Search-only lead, not imported

arXiv:2609.11771, *Strong Converse for Quantum Capacity via a Fully Quantum Blowing-Up Lemma*, surfaced in a search result. Its proof was not read and no theorem is used. Even a converse threshold stated using an unknown regularized Q would need additional quantitative input to supply our finite gain modulus. It was communicated to root only as a lead for independent scrutiny.

## 8. A symmetry-restricted recent result is not an unrestricted singlet theorem

Zahra Baghali Khanian, Debbie Leung, Graeme Smith, *From Permutation Symmetry to Communication Bounds and Additivity*, arXiv:2610.02176v1.

Primary full text: https://arxiv.org/html/2610.02176v1

Actually read: introduction, precise symmetry restriction and normalized coherent-information statement; not a complete proof audit.

Scope: its controlled coherent-information excess assumes FULL permutation invariance of the entire physical input, not merely collective SU(2) singlet invariance. It explicitly distinguishes a code built from symmetric blocks from an entirely permutation-invariant input. Arbitrary quantum states in the singlet multiplicity space do not satisfy this restriction. Averaging over all S_n would erase the logical multiplicity and has the exponential cost already audited in Round16. Consequently the result cannot be transferred to a_n,b_n or G_n as defined here. Its postselection architecture is a methodological comparison only.

Retrieval references: turn805search0, turn806view0.

## 9. Classical correlations and the complementary entanglement cut

Masato Koashi, Andreas Winter, *Monogamy of entanglement and other correlations*, arXiv:quant-ph/0310037v1.

Primary full text: https://arxiv.org/html/quant-ph/0310037v1

Actually read: §II, definition of optimized one-way classical correlation, Theorem1 and HJW/rank-one-refinement proof.

Useful: for a pure A1 B2 W state, the classical correlation extracted by a POVM on B2 equals S(A1)-E_F(A1:W). C17.42a applies it with W=R E2 to interpret the residual kappa in C17.39. Limits: the formation cut is not a single pair of physical qubits. Its regularization or a cost theorem does not supply the required upper bound. The causal comparison C17.36 must also retain the local score credits, since kappa alone can be extensive at exact boundary nearmaxima.

Retrieval reference: turn806view1.
