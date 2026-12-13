# A20 primary literature and transfer checks

Read on 2026-10-22. Every source below is primary. All novel-to-this-round applications are proved directly in PROOFS.md; no literature priority claim is made.

## 1. Audenaert: skew/telescopic regularization

- Koenraad M. R. Audenaert, *Quantum Skew Divergence*, J. Math. Phys.55,112202(2014), arXiv:1304.5935v2.
- Full primary text: https://arxiv.org/html/1304.5935v2 ; retrieved as `turn962view0`. Read Section3, Definition1 and Theorem1, and the operator-log/BKM definitions in Section4. Earlier related source: *Telescopic Relative Entropy*, arXiv:1102.3040v2, https://arxiv.org/html/1102.3040v2 (`turn962view1`).
- The skew center is `q rho+(1-q)alpha`; its rho-relative entropy is bounded by `-log q` even for incompatible original supports. This is a standard support-regularization device. Our additional use is its combination with an external tilted-score optimizer, weighted actual branch ensembles, and a summable choice of q across lengths. The source alone does not tensorize a receiver-minus-environment inequality or supply a gain-tail theorem.

## 2. Belzig, Gao, Smith, Wu: relative BKM comparison

- *Reverse-type Data Processing Inequality*, Commun.Math.Phys.406,295(2025), arXiv:2411.19890v3.
- Primary full text https://arxiv.org/html/2411.19890v3 ; `turn935view1`, `turn948view0`, `turn948view1`. Read Section4.1, Lemmas4.1–4.2, Section4.2, Lemma4.3 and its warning, and the depolarizing formulas in Section5.1.
- Lemma4.1 compares relative-entropy inequalities with their BKM quadratic forms only when the inequalities hold along every relevant center/direction. Lemma4.2 gives the inverse metric order under state domination. Section4.2 explicitly warns that CP map order alone does not imply positive semidefinite order of the corresponding quadratic-form operators. Those facts explain why our polynomial domination of rho by beta does not automatically transplant exact optimizer-centered inequalities. Their qubit formulas also do not directly treat a full singlet code with conditional quantum memory.

## 3. Schumacher–Westmoreland / inherited optimizer dictionary

- *Relative entropy in quantum information theory*, arXiv:quant-ph/0004045, https://arxiv.org/abs/quant-ph/0004045 . Inherited R19 bridge/LITERATURE.md identifies Section6 equations70–77 as the coherent-information relative-entropy optimizer analysis.
- We do not claim a new optimization principle: A20.21 is a direct entropy expansion. Our task is to keep the drift when the comparator is merely nearoptimal, rather than replacing it by exact stationarity. The actual-domain failure of such a replacement is proved independently by audit branch D.

## 4. Recent discovery, not an imported theorem

- Search found Christoph Hirche, *Quantum estimation, channel orders, and private capacity*, arXiv:2610.03706 (2026-10-02), abstract retrieved in `turn930academia2`.
- Abstract suggests complete measured-chi-square / relative-entropy comparisons and activation obstructions, potentially relevant to quantum-memory amplification. Full PDF/HTML requests were disabled (`turn931view0`, `turn933view0`, `turn935view0`); no theorem from this paper is used. Root was notified of this discovery and access limitation.

## 5. Conditional contraction and tensorization: exact hypothesis distinction

- Hirche, George, Nuradha, Wilde, *Conditional contraction coefficients and their applications to quantum networks*, arXiv:2608.27171v1, https://arxiv.org/html/2608.27171v1 . Read Sections3.5 and4.1–4.2, Proposition6, Theorems4–5, and the stated counterexample scopes in Corollary11/AppendixC. Retrieved as `turn975view1`, `turn979view0`–`turn979view2`.
- Ordinary fixed-center SDPI needs an extra mutual-information correlation coefficient for tensorization. Product-reference contraction tensorizes (Theorem4). Stabilized conditional/CMI contraction tensorizes for fixed product full reference/input means (Theorem5). The optimizer-support dictionary provides neither stronger hypothesis automatically. These distinctions identify the missing amplification, rather than establish it for K_n.
- Search also discovered Cao, arXiv:2608.13204, and Gao–Zhao, arXiv:2608.19685. Their full requested pages were disabled; no theorem is imported directly from those papers. The Hirche et al. full primary text itself states the relevant ordinary tensorization failure and contrasts the coefficient definitions.

## Transfer summary

Support repair: standard skew divergence plus our explicit tilted-score and aggregate-ensemble proof.

Nearoptimality accuracy: explicit and summable, all actual p without a numerical criterion.

Remaining transfer gap: a controlled first-variation/conditional quantum-memory inequality. Neither skew regularization nor ordinary BKM map comparison proves it.
