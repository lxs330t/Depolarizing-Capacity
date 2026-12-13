# C21 primary literature and exact transfer limits

Read on 2026-10-22. The research question is effective cumulative comparison, not merely existence of an asymptotic limit. The first search covered quantum/classical entropy mixing, conditional expectations, amortization, and nearly subadditive sequences. The actual new bridge uses physical permutation mixing; the other results delimit which generic shortcuts are valid.

1. **Li Gao and Cambyse Rouze, _Complete entropic inequalities for quantum Markov chains_, arXiv:2102.04146v3; Archive for Rational Mechanics and Analysis 245 (2022).** [Primary PDF](https://arxiv.org/pdf/2102.04146). Read the CMLSI convention and tensorization on pp. 2--3, Section 6.2 transference, Proposition 7.3 and Example 7.4 on pp. 44--46. The unnormalized random-transposition generator has complete entropy-decay constant at least `n/2`; normalization by `binom(n,2)` yields `1/(n-1)`. Its group-representation transfer applies to the singlet irrep with arbitrary quantum memory. Used in C21.2 and C21.5. Individual positive divergence decay does not imply decay of a signed score, and the continuous-time theorem does not automatically supply a sharp constant for a stopped discrete instrument.

2. **Ivan Bardet, Angela Capel and Cambyse Rouze, _Approximate tensorization of the relative entropy for noncommuting conditional expectations_, arXiv:2001.07981v3.** [Primary PDF](https://arxiv.org/pdf/2001.07981). Read Eq. (1.2), Theorem 2 and Sections 3.2--3.4. A commuting square gives exact entropy tensorization; noncommuting expectations require explicit clustering/additive controls. In particular, the conditional `L1 -> L_infinity` norm is a real hypothesis, and a state-dependent alternative may diverge at boundary states. The physical stopped-deletion operations are not automatically conditional expectations preserving one faithful center. No required clustering estimate for the actual joint/local optimizer comparison was established, so this paper is not imported as a gain bound.

3. **Kun Fang, Omar Fawzi, Renato Renner and David Sutter, _Chain Rule for the Quantum Relative Entropy_, Physical Review Letters 124, 100501 (2020).** [Primary author PDF](https://www.kunfang.info/pdfs/FFRS20-PRL.pdf). Read Proposition 1, Theorem 2 and Corollary 3. General channel-relative-entropy amortization collapses to its regularization, while an unregularized chain bound can fail. This prohibits treating a general amortization identity as an effective finite-block closure. No special theorem in that paper was verified to control the signed three-divergence expression for `K_(n,p)`.

4. **Zoltan Furedi and Imre Z. Ruzsa, _Nearly subadditive sequences_, arXiv:1810.11723v1.** [Primary PDF](https://arxiv.org/pdf/1810.11723). Read the abstract, comparable-length Theorem 1, and the nearly subadditive discussion/Theorem 5. Summability of a monotone error through `sum f(n)/n^2` is the relevant general threshold; divergent errors permit severe failures. This supports looking for logarithmic summable normalized scale budgets rather than insisting on a power law. The theorem does not produce the missing physical error function or an effective convergence modulus from qualitative convergence alone.

5. **Sharad Goel, _Modified logarithmic Sobolev inequalities for some models of random walk_, Stochastic Processes and their Applications 114 (2004), 51--79.** [Primary author PDF](https://5harad.com/papers/log-sob.pdf). Read generator normalization, MLSI definitions and the random-transposition treatment. Classical ordinary MLSI identifies a useful physical walk, but does not by itself justify arbitrary quantum-reference entropy contraction. The complete result in item 1 supplies that missing amplification requirement.

6. **Charles H. Bennett, Peter W. Shor, John A. Smolin and Ashish V. Thapliyal, _Entanglement-Assisted Capacity of a Quantum Channel and the Reverse Shannon Theorem_, arXiv:quant-ph/0106052v2.** [Primary PDF](https://arxiv.org/pdf/quant-ph/0106052). Read Theorem 1 and the entropy formula in Section II. The maximized channel mutual information is the entanglement-assisted capacity. For the needed depolarizing identity, C21.7 independently proves concavity/covariant optimality and its Bell-diagonal evaluation, then uses a direct chain rule for arbitrary multipartite inputs. This gives an obstruction to score-preserving canonical mixing; it is not a tight converse for the original task.

## Discovery not used as a premise

The 2026 paper titled _Quantum entropy contraction and factorization from hypercontractivity_ (arXiv:2609.20753) appeared in searches, but PDF and HTML retrieval failed. No theorem from it is claimed or used. Search snippets and secondary summaries were not treated as mathematical premises.

## Evidence map for integration

- Physical covariance and Schur canonical score identity: inherited structural facts, explicitly not counted as a new converse.
- Imported complete permutation entropy decay: item 1, with normalization proved in C21.2.
- New finite-time relative-loss comparison and its `8/n` dyadic boundary: C21.5, analytic derivation.
- New actual all-optimizer extensive-loss obstruction: C21.7, analytic derivation plus integer checks.
- Actual effective `G_n` tail: still open.

## Additional focused fallback requested during integration

7. **Felix Leditzky, Debbie Leung and Graeme Smith, _Quantum and private capacities of low-noise channels_, arXiv:1705.04335v3.** [Primary PDF](https://arxiv.org/pdf/1705.04335). Read Theorem 6 and Eq. (9)'s diamond-error convention; the complement matrices and proof of Theorem 13; and Theorem 14's small-noise scope. Existing capacity continuity is imported in `LOW_NOISE_FALLBACK.md`. Its actual degrading map is reused with a conservative explicit remainder-free witness. The finite-singlet plug-in is an immediate consequence of the inherited tail identity, not a new capacity theorem or a fixed-noise convergence modulus.

8. **Koenraad M. R. Audenaert, _A Sharp Fannes-type Inequality for the von Neumann Entropy_, quant-ph/0610146.** [Primary PDF](https://arxiv.org/pdf/quant-ph/0610146). Read Theorem 1 and the `T=||rho-sigma||_1/2` convention. Used only on the actual four-dimensional complementary outputs to make the approximate Pauli-twirl comparison explicit.

9. **David Sutter, Volkher B. Scholz, Andreas Winter and Renato Renner, _Approximate Degradable Quantum Channels_, arXiv:1412.0980v3.** [Original primary PDF](https://arxiv.org/pdf/1412.0980). Independently checked Definition 3.1, Eq. (5), Lemma 3.3, and Theorem 3.4(i)--(ii) to verify the exact diamond-norm and entropy-continuity constants imported through Leditzky--Leung--Smith. This avoids a factor-of-two convention inference from an abstract or search snippet.
