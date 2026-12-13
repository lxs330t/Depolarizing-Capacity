# Agent B · Primary-source screening and provenance

Date: 2026-10-24. Only the first two sources below enter the erasure example as provenance for known channel/code structures. The score calculations and switching-channel theorem in PROOFS.md are fully derived there. No literature-priority claim is made.

## Read and used for established structures

1. C. H. Bennett, D. P. DiVincenzo, J. A. Smolin, **Capacities of Quantum Erasure Channels**, quant-ph/9701015, PRL 78, 3217 (1997).
   - Primary PDF: https://arxiv.org/pdf/quant-ph/9701015
   - Retrieved web reference: `turn1278view1`.
   - Reading scope: original channel definitions and capacity discussion on the first two PDF pages; full retrieved text available, not every later derivation independently audited.
   - Use: erasure and complement structure and distinction of one-/two-way capacities. The score `2 Ic-S` formulas used here are calculated directly rather than attributed as a theorem from this paper.

2. R. Cleve, D. Gottesman, H.-K. Lo, **How to share a quantum secret**, quant-ph/9901025, PRL 83, 648 (1999).
   - Primary PDF: https://arxiv.org/pdf/quant-ph/9901025
   - Retrieved web reference: `turn1278view0`.
   - Reading scope: Eq. (1), the explicit three-qutrit encoding and reconstruction, and its one-erasure property on PDF pages 1–2. The report supplies the missing normalization explicitly and proves the reduced-state identity.
   - Use: known code, not a newly discovered code. The resulting score superadditivity calculation is reconstructed here without a priority assertion.

## Read for possible transfer, not imported as proofs for the actual singlet channel

3. C. Hirche, **Quantum estimation, channel orders, and private capacity**, arXiv:2610.03706v1.
   - https://arxiv.org/html/2610.03706v1
   - Retrieved web reference: `turn1277view2`.
   - Reading scope: abstract, §§1–1.1, complete-versus-regularized order and single-letter consequence around Eqs. (1.9)–(1.12).
   - Limitation: actual score-optimal-reference comparison has mixed coefficients and lacks a free complete lift; R26 already proves an obstruction. This source does not establish the needed actual-channel certificate.

4. F. Kianvash, M. Fanizza, V. Giovannetti, **Bounding the quantum capacity with flagged extensions**, arXiv:2008.02461 / Quantum 6, 647 (2022).
   - https://arxiv.org/abs/2008.02461
   - https://quantum-journal.org/papers/q-2022-02-09-647/
   - Retrieved references: `turn1250academia47`, `turn1250search4`.
   - Reading scope in this agent run: primary abstract / journal summary; no complete new audit of its optimized bound.
   - Transfer: a degradable extension supplies an ordinary coherent-information converse. It does not imply additivity of our different score; B28.1 proves the distinction independently.

5. G. De Palma, M. Marvian, D. Trevisan, S. Lloyd, **The Quantum Wasserstein Distance of Order 1**, arXiv:2009.04469.
   - https://arxiv.org/abs/2009.04469
   - Retrieved reference: `turn1279academia36`.
   - Reading scope: primary abstract only. Screened as a possible quantum extension of R23's classical Marton coupling.
   - Missing bridge: a quantum transport estimate on conditional Choi states is not, by itself, a uniform score-stability theorem over arbitrary logical inputs; the required channel/input/reference lifting was not established. No quantum-transport result is used in PROOFS.md.

6. **Entanglement cost of nonlocal measurements**, PRA 80, 012313 (2009).
   - https://journals.aps.org/pra/abstract/10.1103/PhysRevA.80.012313
   - Retrieved reference: `turn1271search15`.
   - Reading scope: primary abstract. Screened for charging a nonproduct environmental test by entanglement consumed by its implementation.
   - Limitation: implementation cost of the test alone does not pay external branch optimization. B28.2 exhibits an unbounded such deficit even for a classical two-outcome instrument.

7. F. Dupuis, O. Fawzi, R. Renner, **Entropy Accumulation**, CMP (2020), and T. Metger et al., **Generalised Entropy Accumulation**, CMP (2024).
   - https://link.springer.com/article/10.1007/s00220-020-03839-5
   - https://link.springer.com/article/10.1007/s00220-024-05121-4
   - Retrieved references: `turn1250search13`, `turn1250search20`.
   - Reading scope in this agent run: primary summaries only; detailed applicability was not established.
   - Limitation: a valid sequential tradeoff premise and its memory condition must first be proved for the present signed score; an accumulation theorem cannot supply that missing premise.

8. Harjas Sandhu (manuscript contact), **Complete information orders of quantum channels: equivalence and undecidability**, author webpage / Zenodo deposit, October 2026.
   - https://harjassand.github.io/publications/complete-information-orders/
   - Retrieved reference: `turn1277view3`.
   - Reading scope: author/contact provenance page only.
   - Not used: the page explicitly discloses an AI-generated manuscript with specialist review and priority assessment pending. No unverified theorem from this source is assumed.

## Existing internal proof provenance

- Round 23 `regret/PROOFS.md` §§C23.4–7: Pauli disclosure, diagonal exogenous flags, exact operator dual and its quantifier order.
- Round 25 `kernel/PROOFS.md` §§2a–2b: full-complement congruence, maximal-divergence/RLD preservation, signed testing penalties.
- Round 26 `REPORT.zh.md` §§6–9: quantum-memory lifting barrier and actual two-sided residual identity.
- Round 27 full report: actual support payment and remaining price curvature.

The old input-steering external-credit identity was identified by the root agent in Round 16 `reoptimization/PROOFS.md` C32–33. It is not relabeled as a Round 28 discovery.

## Additional primary sources for robust extraction

9. A. Winter, **Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints**, arXiv:1507.07775v6.
   - https://arxiv.org/pdf/1507.07775
   - Retrieved primary reference `turn1285view1`; read Lemma 2 and the Jordan/common-mixture proof, PDF pp. 2–3.
   - Use: established continuity proof mechanism. ROBUST_EXTRACTION.md proves the exact equal-average cq-CMI specialization needed here directly.

10. M. E. Shirokov, **Tight continuity bounds for the quantum conditional mutual information, for the Holevo quantity and for capacities of quantum channels**, arXiv:1512.09047v7.
   - https://arxiv.org/pdf/1512.09047
   - Retrieved `turn1285view0`; specifically Proposition 5B Eq. (61) and the equal-average clause read in `turn1286view1`, with contextual §3 and §4.1 located.
   - Use: the established equal-average Holevo modulus `epsilon log m+g(epsilon)`; no claim to have discovered it here. The actual complement-effect-to-price-curvature transfer is the application constructed in this round.

## Internal provenance correction after root review

- The general degradable/Hadamard score-nonadditivity barrier was already proved in **Round 16**, `reoptimization/PROOFS.md` C8, and checked in `audit/PROOFS.md` near line 195. Its finite phase-flip/Hadamard example is stronger in structural class than the new erasure illustration. B28.1 is an illustration/reconstruction, not a new barrier discovery.
- Round 23 `regret/PROOFS.md` C23.4 already proves scalar-effect branch adaptation can have extensive unpaid regret; `audit/PROOFS.md` D23.7 proves one-bit actual cuts can create extensive posterior quantum geometry. B28.2 isolates a one-bit/zero-price/all-input generic-channel example with an exact branch-regret value. It is distinct in that precise property but is not advertised as a new actual-channel obstruction or as a literature first.
- Root and independent audit both verified the robust effect-certificate transfer, including the state-specific R7a/R21a version. The known continuity lemma has been attributed to the primary literature rather than counted as a new theorem of this project.
