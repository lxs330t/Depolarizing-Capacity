# C route: primary literature checked and precise applicability

Date: 2026-10-19. Literature was searched before developing the new
shell-coupling and local-stitching proofs. No paper below is asserted
to solve the actual all-code converse. The literature checks include
source coding/privacy funnels, operator-algebra tensorization,
assisted entanglement, and adversarial-channel coding.

| Primary source, opened in this round | Relevant content | What can and cannot be imported |
|---|---|---|
| F. Kianvash, M. Fanizza, V. Giovannetti, **Bounding the quantum capacity with flagged extensions**, [arXiv:2008.02461](https://arxiv.org/pdf/2008.02461), Sections 3–5 | Receiver-flag extensions of convex channel mixtures; degradability conditions; Pauli applications | Receiver flags legitimately upper-bound coherent information at a fixed input. The exact difference `Ic(flagged)-Ic(unflagged)=I(R:T|B)` is derived in our note directly from conditional entropy. Their degradability results do not prove T2 additivity, nor that exactly-k Pauli shells are degradable. |
| N. Datta, C. Hirche, A. Winter, **Convexity and Operational Interpretation of the Quantum Information Bottleneck Function**, [arXiv:1810.03644v3](https://arxiv.org/pdf/1810.03644), Theorem 1; Proposition 3; Section V; Appendix | A fixed-source optimization over processing channels; convexification by receiver flags; privacy-funnel nonadditivity warning | The convex flag construction motivates keeping the flag and the same input/source explicit. The variable in our problem is the code input subspace for a fixed physical channel. Their bottleneck convexity does not interchange max over local codes with averaging over unknown noise types; the paper itself cautions about privacy-funnel additivity. |
| M. Hayashi, Y. Yang, **Efficient algorithms for quantum information bottleneck**, [arXiv:2208.10342v2](https://arxiv.org/html/2208.10342v2), Sections 2, 6 | Iterative optimization of mixed entropy/mutual-information objectives over classical-quantum processors with proven convergence under specified hypotheses | Potential finite numerical search machinery. Its stated c-q source and channel-variable problem is not a global upper certificate for arbitrary full-singlet code projectors. We do not claim its algorithm globally solves our nonconvex Grassmannian optimization. |
| I. Bardet, A. Capel, C. Rouzé, **Approximate tensorization of the relative entropy for noncommuting conditional expectations**, [arXiv:2001.07981](https://arxiv.org/pdf/2001.07981), Definition AT(c,d), Theorem 2; Sections 3–5 | Relative-entropy comparison for compatible conditional expectations onto intersecting algebras; constants depend on the algebraic and reference-state structure | This is a plausible language for a future Gram-algebra proof. Actual complement/receiver maps are not automatically such conditional expectations, and the mixed-sign functional `Dinput+2Denv-2Dbob` does not satisfy the theorem just by being written with relative entropies. We have not constructed the needed expectations or bounded their constants at an all-code Dini scale. |
| N. LaRacuente, **Quasi-factorization and Multiplicative Comparison of Subalgebra-Relative Entropy**, J. Math. Phys. 63,122203(2022), [arXiv:1912.00983v6](https://arxiv.org/abs/1912.00983) | Quasi-factorization and comparable-density entropy estimates for subalgebra restrictions | Highlights the importance of actual reference comparability rather than unweighted Frobenius proximity. It does not supply the needed Gram reference comparison or local-code construction. Only its primary abstract was opened, so no detailed theorem from it is used. |
| J. S. Kim, **General polygamy inequality of multi-party quantum entanglement**, Phys. Rev. A 85,062302(2012), [arXiv:1202.2184](https://arxiv.org/pdf/1202.2184) | Entanglement-of-assistance polygamy in arbitrary dimensions | Organizes the noiseless steering comparison. R7's strict secret-sharing/erasure counterfamily shows why replacing the entropy roof by the noisy T2 roof needs a new channel-specific theorem. No such extension is imported. |
| H. Boche, C. Deppe, J. Nötzel, A. Winter, **Fully Quantum Arbitrarily Varying Channels: Random Coding Capacity and Capacity Dichotomy**, [arXiv:1801.04572](https://arxiv.org/pdf/1801.04572) | Random coding, permutation symmetry and de Finetti reduction for a quantum jammer; logarithmic shared randomness | Reminds us to distinguish informed encoders, receiver-only flags, and common randomness. Its randomized-code operational model differs from our fixed-input type averaging; logarithmic shared randomness does not justify optimizing the encoder after observing unknown physical error weight. |

## New derivation versus prior tools

The flagged-mixture identity is a standard chain-rule consequence,
and we do not claim receiver flags, coherent-information data processing,
or canonical–microcanonical terminology as new. The Round 8 specific
derivation is the exact adjacent uniform Pauli-shell coupling, its
reference-uniform `2log2(3n)` T2 continuity, and its combination with
the physical binomial law to control type-adaptive **local-code**
optimization at a Dini-summable scale. No published priority claim is
made for these corollaries; they are rigorously derived research notes.

The partial-trace example in Section 6 of the main note is a model
obstruction to an unjustified generic entropy-of-type regret bound.
It is not an actual depolarizing counterexample, and is not used to
claim a capacity bound.

## Retrieval references for the parent report

Parent must open a cited agent source before using its retrieval ref:

- `turn316view1`: full primary PDF arXiv:2008.02461.
- `turn316view0`: full primary PDF arXiv:1810.03644v3.
- `turn311search9`: full HTML arXiv:2208.10342v2.
- `turn316view2` / `turn327view2`: full primary PDF arXiv:2001.07981;
  the latter has explicit AT(c,d) and reference-condition-number text.
- `turn313view3`: primary abstract arXiv:1912.00983v6.
- `turn327view0`: full primary PDF arXiv:1202.2184.
- `turn327view1`: full primary PDF arXiv:1801.04572.

