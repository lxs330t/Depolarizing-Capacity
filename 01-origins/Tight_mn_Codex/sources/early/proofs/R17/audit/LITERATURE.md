# D17 primary-literature audit

This is a focused applicability audit, not an exhaustive literature review. No priority claim is made for the identities reconstructed in PROOFS.md. URLs are primary sources; tool refs are included for root traceability. No theorem from a search snippet is imported.

## 1. Andreas Winter — tight continuity and mixtures

- Primary: https://arxiv.org/html/1507.07775v6 ; arXiv1507.07775v6, 12Jan2016.
- Read: Introduction Lemma1; SectionII mixture Eq(1), Lemma2 statement and coupling proof from Eq(2), in HTML lines39–61,85–119. Refs turn784view0, turn790view1, turn792view0.
- Exact useful content: entropy mixing is between average entropy and average plus H(label); conditional-entropy continuity depends on the unconditioned system dimension, not the conditioning dimension.
- Transfer: the mixture property underlies D1/D8 directly, with elementary proofs included. Our rare-admixture score certificate is sharper than summing three generic entropy-continuity inequalities because it preserves the shared ensemble Holevo quantities.
- Does not transfer: small absolute or sublinear score deficit does not automatically give trace-distance proximity to a particular maximizing state, nor control every rare conditioned branch. No converse continuity or strong concavity is assumed.

## 2. Fawzi–Renner — recoverability, with the correct smallness scale

- Primary: https://arxiv.org/html/1410.0664v3 ; arXiv1410.0664v3, 21Jan2015.
- Read: introduction, main result Eqs(2)–(6), tightness Eqs(7)–(10), Theorem5.1 statement Eqs(102)–(103). Refs turn784view1, turn790view2.
- Exact theorem: some recovery map on the conditioning system attains fidelity at least 2^(-I(A:C|B)/2), with unsquared fidelity convention stated in the paper.
- Transfer: if an actual CMI is an explicit SMALL absolute number, it supplies a recovery certificate. The theorem is useful only after deriving that hypothesis from the physical problem.
- Does not transfer: I=o(n) can diverge; the fidelity lower bound can then tend to zero. The theorem neither turns an entropy-rate statement into global trace decoupling nor classicalizes arbitrary quantum conditioning, and a recovered state need not be an exact Markov state.
- Our proofs do not invoke this theorem to infer an effective r_I(n,eta).

## 3. Ibinson–Linden–Winter — exact Markov approximation is a distinct task

- Primary: https://arxiv.org/pdf/quant-ph/0611057 ; 14pages, 5Nov2006.
- Read: introduction, Theorem4 Eq(51) and proof pages9–10; Example6 Eqs(66)–(72). Refs turn784view2, turn790view3/4.
- Exact scope: minimum relative entropy to the set of exact quantum Markov chains is at least CMI, and example families separate the two scales.
- Transfer: forbids silently replacing small CMI by closeness to an exact block-Markov decomposition. This is consistent with Fawzi–Renner's different reconstructed-state guarantee.
- Does not transfer: these generic states are not actual singlet-channel nearoptimizers. They are not an actual-model counterexample to the desired buffered comparison.

## 4. Koashi–Winter — measurement loss is tied to a complementary entanglement problem

- Primary: https://arxiv.org/pdf/quant-ph/0310037 ; 7pages, 6Oct2003; PRA69,022309(2004).
- Read: definitions of entanglement of formation and one-way classical correlation, Theorem1 Eqs(2)–(5) and complete proof pages2–3; Corollary2. Refs turn790view0, turn792view1/2/3.
- Exact theorem: for complementary bipartite reductions of a pure tripartite state, E_f plus the optimized one-way classical correlation equals the shared marginal entropy.
- Transfer with symbols UAW: sup_measurement I(X:A)=S(A)-E_f(A:W), hence min discarded alpha=I(U:A)-S(A)+E_f(A:W). Full reconstruction given in D9.
- Does not transfer: E_f itself can be extensive and difficult; no sublinear estimate for actual U=B2 is supplied by this equality. The same-input and same-measurement constraints cannot be removed by optimizing the separate terms independently.

## 5. Earlier channel-order literature retained as scope guard

- Primary checked by root/A: Hirche–Rouzé–StilckFrança, https://arxiv.org/html/2011.05949v4 , Section2.1 and Lemma3.1.
- D uses only the reported quantifier distinction as a guard: a fixed-reference or classical-ensemble test is not a uniform quantum-reference comparison. No new tensorization theorem is imported by D.

## Newly derived here vs inherited

- Inherited from Round16: actual spin/multiplicity instrument, finite conditional-information loss with log history cost, static top-spin probability formula, and entropy-coordinate finite regularity. D independently reconstructs the top-spin probability and rechecks kernel scopes.
- Newly derived/reorganized for this round: weighted epsilon+chi_A nearmax stability and tail; actual absolute-epsilon rare-branch theorem with integer low-noise certificate; signed memory dual-Bob identities and their zero-history formula (shared root/A/D derivation); actual full-purifier and top-spin calibrations; optimization-order toy envelope certificate.
- Known structural identity reconstructed: D9 Koashi–Winter. No declaration of novelty is made.
