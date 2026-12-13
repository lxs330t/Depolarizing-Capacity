# A28 primary-source reading and relevance audit

Date: 2026-10-24. Primary papers were selected by mechanism (measurement information gain, restricted discrimination, influence/junta structure, CP-order simulation) rather than only quantum capacity keywords. No literature-priority claim is made.

## 1. Measurement entropy reduction

- M. E. Shirokov, *Entropy reduction of quantum measurements*, J. Math. Phys. 52, 052202 (2011), https://arxiv.org/abs/1011.3127 . Browser source `turn1284view1`; abstract and version information read. The source states the entropy-reduction/purifying-reference information identity for efficient measurements and its concavity. A28.5--7 prove the finite-dimensional identity needed here directly, including the full purifier. This is established literature, not a claimed new information measure.
- Kurt Jacobs, *Efficient measurements, purification, and bounds on the mutual information*, Phys. Rev. A 68, 054302 (2003), https://arxiv.org/abs/quant-ph/0306039 . Search/abstract source `turn1275academia25`, publisher primary abstract `turn1275search2`. Read at abstract level only. Useful as independent provenance for efficient-measurement entropy reduction; no unexamined theorem is imported into the physical extraction bounds.

## 2. Information exclusion and unlocalizable entanglement

- Francesco Buscemi, Gilad Gour, Jeong San Kim, *Polygamy of Distributed Entanglement*, Phys. Rev. A 80, 012324 (2009), https://arxiv.org/abs/0903.4413 . Search primary-author PDF text `turn1276search23`, publisher abstract `turn1276search0`; direct author PDF fetch returned 502. Search text includes the rank-one POVM definition of one-way unlocalizable entanglement. A28.26--28 provide a self-contained relative-entropy DPI proof of the explicit two-basis half-information-loss bound, so no unverified theorem or full-PDF reading is claimed. Its information-exclusion mechanism is established prior art.
- Harold Ollivier, Wojciech H. Zurek, *Quantum Discord: A Measure of the Quantumness of Correlations*, Phys. Rev. Lett. 88, 017901 (2001/2002), https://arxiv.org/abs/quant-ph/0105072 . Primary abstract `turn1275search0`, arXiv abstract `turn1275academia24`. Read at abstract level. Disturbance under a fixed measurement is related to discord, but maximizing disturbance is not the usual discord minimization; A28 does not identify them.

## 3. Restricted measurements and why ordinary data hiding is insufficient here

- William Matthews, Stephanie Wehner, Andreas Winter, *Distinguishability of quantum states under restricted families of measurements with an application to quantum data hiding*, Commun. Math. Phys. 291 (2009), https://arxiv.org/abs/0810.2327 . Source `turn1251view2`; abstract read. Restricted measurement norms quantify outcome bias. They do not by themselves compare the two different complete purifiers in the price-curvature functional.
- Oren Akresh, Jacob Beckey, Felix Leditzky, *Tight Universal Bounds on Quantum Data Hiding with Multipartite Werner States*, https://arxiv.org/html/2609.40332v1 . Sources `turn1251view1`, `turn1270view3`; introduction, proof sketch and Theorem IV.1 read. That theorem controls bias of PPT-BOTH tests for Werner pairs under the condition 3n(n-1)<2d. The channel images and retained-reference price in our problem do not automatically satisfy that comparison. Agent D's actual parity computation explicitly shows that identical local records can coexist with nonzero reference-sensitive curvature.

## 4. Quantum influence and juntas

- Cambyse Rouze, Melchior Wirth, Haonan Zhang, *Quantum Talagrand, KKL and Friedgut's Theorems and the Learnability of Quantum Boolean Functions*, Commun. Math. Phys. 405, 95 (2024), https://link.springer.com/article/10.1007/s00220-024-04981-0 . Sources `turn1269view2`, `turn1270view2`; introduction and Theorems 3.1, 3.6, 3.9, 3.11 read, including the junta dependence on both L1 and L2 influences. These are normalized Schatten/uniform-reference statements. No bound on the requisite influences of our actual weighted likelihood effects has been established, and no conversion to physical support at the entropy-cost metric is claimed. Therefore the theorem is a conditional candidate, not a local-extraction proof.

## 5. CP-order replacement coefficients

- Ian George, Christoph Hirche, Theshani Nuradha, Mark M. Wilde, *Quantum Doeblin Coefficients: Interpretations and Applications*, Quantum 10, 2115 (2026), https://arxiv.org/html/2503.22823v3 . Sources `turn1269view0`, `turn1270view0`, `turn1270view1`; definitions/SDP section 3.1, alternative coefficients, reverse max-information interpretation and example discussions read. CP-order replacer domination is the relevant language for heralded input copying, but the paper's main coefficient allows a Hermitian replacer parameter. It should not be silently identified with the positive-output recovery SDP inherited from Round 25. A28.15--18 derive a different task-specific POVM-simulation SDP explicitly.

## 6. Internal authoritative originals used

- Round 25: `research_round25/kernel/PROOFS.md`, sections 1 and 3: actual Gram congruence, full-input heralded recovery primal/dual and exponential limitation. Exact recovery is inherited, not new.
- Round 27: `output/Tight_Rate_Round27_20261023.md`, full report: true efficient bath cuts, physical-support external regret payment, product-reference curvature and same-experiment history support accounting.
- Round 21: `research_round21/kernel/HARD_PARITY.md`, sections on all mixed exact optimizers: explicit parity gain and the fact that it does not directly certify G_m>0.
- Round 26: `research_round26/REPORT.zh.md`, relevant arbitrary-memory obstruction: no free complete quantum-memory lifting is assumed.

All actual new finite-dimensional derivations are written in `PROOFS.md`. The numerical diagnosis of a flat parity instrument belongs to Agent D; A did not run an independent optimizer or numerical tail fit.
