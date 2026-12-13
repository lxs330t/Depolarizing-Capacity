# C19 — Primary-source review and exact transfer limits

Primary papers were read before committing to the comparison route. The technical results in `PROOFS.md` are derived there directly; no abstract slogan about amortization, conditional entropy, or quantum Bayes is used as a replacement for its hypotheses. Retrieval references are included for the root's verification; stable paper links are the reusable references. No secondary source is used for a technical conclusion.

## 1. Fang, Fawzi, Renner, Sutter — quantum relative-entropy chain rule

**Primary source:** [A chain rule for the quantum relative entropy, arXiv:1909.05826](https://arxiv.org/abs/1909.05826). Read the full theorem statements and surrounding proof in Theorem 3.5, Corollary 3.7, Remarks 3.8–3.9. Tool references: `turn892view3`, `turn897view4`.

The theorem bounds `D(Eρ||Fσ)` by input relative entropy plus a **regularized** channel relative entropy. With arbitrary quantum reference, Corollary 3.7 identifies amortized divergence with the regularized stabilized divergence. The paper explicitly exhibits failure of the general single-letter version. Its special single-letter cases require specific channel structure; the Belavkin–Staszewski relaxation changes the divergence.

**Use here:** this identifies the exact price of keeping full quantum side information. We do not infer a single-letter joint/local leakage bound for the complete singlet channel. Mere covariance under physical permutations does not establish the full-unitary covariance exception, and substituting a different divergence would need an independently controlled gap.

## 2. Gasbarri, Hoogsteder-Riera — Bayesian partitions and a conditional chain rule

**Primary source:** [Single-letter Chain Rule for Quantum Relative Entropy, arXiv:2510.16918v1](https://arxiv.org/abs/2510.16918). Read Section 2, Theorem 1 and Remarks 2–3, Section 3, Corollary 6, and Appendix B's stated counterexample scope. Tool references: `turn892view0`, `turn897view3`, `turn898view2`, `turn904view1`.

Equation (33) uses the normalized partition `(√τ G_j √τ)^T/Tr G_jτ`. These are barycentric reference posteriors, rather than the physical Lüders states `G_j^{1/2}τG_j^{1/2}`. The basis-projector chain rule in Corollary 6 requires an explicit trace condition on a twisted rotated-Petz expression. The paper explains why an unconditional version fails.

**Use here:** the partition suggests C19.2. Its normalization, spectrum pairing, support polar map, and physical stopped-channel cost are proved independently in our finite setting. The source does not supply noise covariance for the polar map or guarantee its trace condition on the actual singlet channel. We do not import either claim.

## 3. Zhu, Mao, Fang, Wang — coherent-information amortization scope

**Primary source:** [Geometric optimization for quantum communication, arXiv:2509.15106v2](https://arxiv.org/abs/2509.15106). Read Section 4.5, Definitions 6–7, Lemmas 14–15, Remark 4, Theorem 2 and its proof. Tool references: `turn892view1`, `turn898view1`, `turn897view2`, `turn904view2`.

Theorem 2 proves `I_c^A(N)=I_c(N)` for the quantity defined using an **unstabilized two-input channel divergence** in Definitions 6–7. Remark 4 explicitly distinguishes the version obtained by amortizing over a pre-existing entanglement partition.

**Use here:** this rules out conflating different meanings of “amortized coherent information.” It does not permit deleting arbitrary correlated quantum memory from our stopped joint input or paying the resulting cost by one optimized local score. Our Bayesian coupling keeps the original complete reference and all external local deficits instead.

## 4. Fang, Hamza Fawzi, Omar Fawzi — effective regularized relative entropy

**Primary source:** [Efficient approximation of regularized relative entropies and applications, arXiv:2502.15659v2](https://arxiv.org/abs/2502.15659). Read Assumption 9, Theorem 10, and the definitions in Sections 2.2–3.1. Tool references: `turn892view2`, `turn897view0`, `turn897view1`, `turn898view0`.

The framework concerns an infimum of relative entropy between two set sequences. Its assumptions include convex compact sets, permutation invariance, tensor closure, **positive-polar tensor closure**, a linear max-relative-entropy bound, and suitably symmetric semidefinite descriptions. Under these hypotheses it gives an explicit finite-block approximation and polynomial symmetry-reduced programs.

**Use here:** it is a substantive model for what an effective regularization theorem requires. Our difference-of-output-entropies maximization has not been embedded into such a set pair with the required polar closure. Symmetry alone therefore does not transfer its convergence rate. Constructing such an embedding would be a separate route needing proof and tightness validation.

## 5. Bardet, Capel, Rouzé — noncommuting entropy tensorization

**Primary source:** [Approximate tensorization of the relative entropy for noncommuting conditional expectations, arXiv:2001.07981v3](https://arxiv.org/abs/2001.07981). Read the main-results formulation, Sections 3.2–3.4, and the state-dependent clustering discussion surrounding equation (3.14). Tool references: `turn899view0`, `turn904view0`.

The paper bounds relative entropy to an intersecting algebra by two conditional relative entropies with multiplicative and additive errors. The coefficients depend on conditional-expectation geometry and clustering; the discussion notes that a state-dependent `L1→L∞` coefficient can diverge near singular states. Noncommuting algebras can leave a genuinely quantum additive correction.

**Use here:** this points toward proving an actual weighted algebra/intertwining estimate rather than assuming a classical chain rule. Our stopped comparison is not a conditional expectation onto two commuting algebras. No size-independent tensorization coefficient follows merely from the pair symmetry or geometric stopping. The explicit physical polar obstruction in C19.7 further prevents silently identifying the two compared algebras.

## 6. Schumacher–Westmoreland; Watanabe — variational geometry and less-noisy order

**Primary author analysis:** [Relative entropy in quantum information theory, quant-ph/0004045](https://arxiv.org/abs/quant-ph/0004045), Section 6, equations (70)–(77). Tool references: `turn907view0`, `turn908view1`. Their own coherent-information analysis expresses optimizer conditions using receiver/environment relative-entropy differences. This is the appropriate historical scope for our tilted-score variational dictionary C19.10; no novelty claim is made for the optimization principle. Our exact deficit identity includes the additional input-entropy term and a support-complete finite proof.

**Primary channel-order paper:** [Watanabe, Private and Quantum Capacities of More Capable and Less Noisy Quantum Channels, arXiv:1110.5746v3](https://arxiv.org/abs/1110.5746). Read Definitions 1–2 and the all-block ensemble conditions in Section III. Tool references: `turn907view1`, `turn908view0`. Those classes require channel-wide conditions across all block lengths and inputs. Our fixed optimized mean and support do not establish membership in them. The distinction matters before any single-letter or tensorization theorem can be applied.

## 7. Buscemi; Shmaya — complete quantum statistical comparison

**Primary:** [Buscemi, arXiv:1511.08893v2](https://arxiv.org/abs/1511.08893), Definition 4, Proposition 1, Lemma 2, Corollary 4. Tool references: `turn911view0`, `turn913view0`, `turn915view0`, `turn915view1`. The CPTP criterion uses conditional min-entropy with a quantum ancilla. C19.11 records the missing amplification and the invertible-noisy-ancilla exception.

**Primary:** [Shmaya, quant-ph/0410233v2](https://arxiv.org/abs/quant-ph/0410233), Theorem 2 and Section 6. Tool references: `turn911view1`, `turn913view3`. Quantum-environment decision games are essential to its CPTP order; comparisons with trivial environments can miss complete positivity. This is a limitation on importing a theorem, not a proof that full Blackwell comparison is necessary for our narrower goal.

## Result/transfer map

| Source idea | What C19 actually proves | What remains unproved |
|---|---|---|
| Bayesian partitions | A normalized barycentric ensemble paired isospectrally to every efficient-instrument branch | Physical covariance of the state-dependent polar map |
| Entropy/Holevo chain rules | Constant averaged Bayesian credit and its full signed cross-block CMI identity | Summable joint/local physical leakage compensation |
| Amortization | Explicit source-scope exclusion of an invalid side-information collapse | A useful amortization theorem for these actual noisy unravelings |
| Effective regularization | Concrete hypothesis list for any proposed import | A tight set-pair embedding with positive-polar tensor closure |
| Noncommuting tensorization | The appropriate algebraic obstruction and error types | A verified coefficient for the actual weighted `K_n` |

The finite comparison theorem is useful even though none of the reviewed papers solves the remaining physical cancellation. It avoids the two invalid moves most tempting in this task: replacing the physical posterior by a barycentric posterior for free, and treating a source's restricted amortization statement as a theorem about arbitrary correlated input memory.
