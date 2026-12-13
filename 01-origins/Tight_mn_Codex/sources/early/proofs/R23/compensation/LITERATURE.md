# B23 primary reading and assumption ledger

The entries identify the particular parts read, rather than asserting that every page of every paper was exhaustively checked. The B23 information-cost inequalities are derived in `PROOFS.md`; no priority claim is made. Local PDFs/texts are research reading checkpoints. Their metadata dates do not change the stated version of the source.

## 1. Exact amortization with retained quantum correlations

Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted classical communication and randomness distillation*, arXiv:2610.04831v1, 2026.

Primary source: <https://arxiv.org/html/2610.04831v1>.

Read Section 3.1, Lemma 4.1, Theorem 4.2 and its mixed-state refinement argument (especially equations 4.17–4.28). The useful proof operation is to choose a potential whose information and retained-entanglement terms are compared before being bounded; a refined virtual ensemble label is analyzed without being freely communicated. The relocation inequality includes a conditional entropy and thus keeps a sign that separate positive bounds would lose. This motivates B23's complete signed ledger. The operational theorems concern classical communication with feedback and net randomness distillation. They do not identify our quantum rate or bound our actual joint gain. In particular our two coding blocks are both initially at Alice, so their artificial bipartite entanglement may already be extensive; one cannot import a zero initial entanglement potential across that partition.

## 2. Real quantum flags and degradable extensions

F. Kianvash, M. Fanizza and V. Giovannetti, *Bounding the quantum capacity with flagged extensions*, arXiv:2008.02461v2, 2022.

Primary source: <https://arxiv.org/html/2008.02461v2>.

Read Sections 1–3, particularly Proposition 3.1, its Kraus/flag overlap condition (equation 10), and dilation proof (equations 11–16); also the remarks on orthogonally flagged degradable components. The paper treats the WHOLE flagged channel, including nonorthogonal quantum flags, rather than simply exposing an error label for free. Its commutation condition is sufficient, not necessary. This led us to test what information any such whole extension must carry, rather than applying a branchwise degradability assumption. B23.5–6 use only the explicitly stated error-controlled extension `sum_P w_P Ad_(PV)(rho) tensor sigma_P` and prove its Holevo information cost from first principles. Those results do not assert an equivalent description of arbitrary coherent cross-error extensions. A compact tensor description of a large flag is also not excluded by a total flag-dimension lower bound.

## 3. Conditional-entropy continuity without bath dimension

A. Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775v6, 2016.

Primary source: <https://arxiv.org/pdf/1507.07775>.

Read Section II, Lemma 2 and its proof. For half trace distance `epsilon`, the general conditional-entropy bound depends on the dimension of the unconditioned subsystem, with leading term `2 epsilon log dim A` and remainder `(1+epsilon) h_2(epsilon/(1+epsilon))`. In B23.5, that subsystem is the input reference `R`, not the complete bath. Both compared states have the same `R` marginal, and the approximate degrading map is tested with this reference retained. This gives B34 with no environment- or flag-dimension factor. The classical-quantum improvement of Lemma 2 is not used, since the input reference and bath are quantum. The source's energy-constrained infinite-dimensional results are not imported here.

Local reading checkpoints: `sources/1507.07775.pdf`, `sources/1507.07775.txt`.

## 4. Degradability and what it actually proves

I. Devetak and P. W. Shor, *The capacity of a quantum channel for simultaneous transmission of classical and quantum information*, arXiv:quant-ph/0311131v3, 2004; published 2005.

Primary source: <https://arxiv.org/abs/quant-ph/0311131>.

Read Appendix B's definition of degradability and its conditional-entropy proof of coherent-information additivity. The proof relies on a CPTP map from the receiver output to the COMPLETE complementary output. In B23.5 only the immediate consequence `I_c>=0` is needed, and it is re-proved directly from `I(R:B)>=I(R:E)` by data processing. Additivity of coherent information does not automatically establish additivity of the different score `t=2 I_c-S`. Thus even a useful degradable extension would still require a separate signed comparison to our score. This assumption distinction is retained throughout the report.

Local reading checkpoints: `sources/quant-ph_0311131.pdf`, `sources/quant-ph_0311131.txt`.

## 5. Environment observations are an extra operational resource

H. Barnum, M. A. Nielsen and B. Schumacher, *Information transmission through a noisy quantum channel*, arXiv:quant-ph/9702049v1, 1997; Physical Review A 57, 4153 (1998).

Primary source: <https://arxiv.org/abs/quant-ph/9702049>.

Read the abstract and Section XI, especially equations 11.1–11.12 and the observed-channel construction. A classical observer's environment measurement is explicitly transmitted to the decoder, and can change the capacity. The completely depolarizing example illustrates why conditioning a random unitary channel on the full error word can turn the branches into perfect channels while providing no converse for the unobserved task. B23 keeps such flags as analysis devices and pays their information; a dilation-specific mixture flag used to LOWER-bound existing bath information is never supplied to the receiver. The paper's observed-channel capacities are not substituted for the one-way task frozen in `TARGET.md`.

Local reading checkpoints: `sources/quant-ph_9702049.pdf`, `sources/quant-ph_9702049.txt`.

## Inherited mathematical input and scope of the new inference

The physical displacement-entropy mechanism and deterministic fixed-weight Pauli-shell comparison were already proved in Round 18, `root/ENTROPIC_ERROR_TRANSPORT.md`, including full reference information. A23.3–4 give the arbitrary low-information flag adaptation, using an elementary sequential maximal coupling and the relative-entropy chain rule. B23.3 derives the corresponding signed gain ledger and simultaneously paid external local/joint regrets. These are not reported as a new deterministic-shell theorem.

The substantive further inference is B23.6's explicit actual-state witness: a fixed four-spin module has negative coherent information near a pure logical input because a positive replacement component already transfers that input to the bath. Legal product tiling yields an extensive witness on the COMPLETE singlet. Combined with the whole quantum-flag CMI payment, this gives a uniform linear information cost to exact or asymptotically accurate degradability. This is a theorem about one possible structural simplification and does not bound `G_n`; the true signed compatibility estimate remains open.
