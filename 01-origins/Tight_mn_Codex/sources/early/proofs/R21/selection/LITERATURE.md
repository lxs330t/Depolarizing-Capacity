# A21 literature: trajectory comparison and externally optimizing centers

Read date: 2026-10-22. These readings precede the whole-tree construction. No priority is claimed for skew regularization, flagged-state relative-entropy identities, or relative-entropy data processing. Round21 combines those standard tools with the actual stopped-deletion interface and proves an actual singlet refactorization obstruction.

## A-L1. Quantum relative-entropy chain rule: what it does and does not close

Kun Fang, Omar Fawzi, Renato Renner, David Sutter, *Chain Rule for the Quantum Relative Entropy*, Physical Review Letters 124, 100501 (2020), arXiv:1909.05826.

Primary full paper read:
https://www.kunfang.info/pdfs/FFRS20-PRL.pdf

Actually checked Theorem 2, Eqs. (8)-(10), and the surrounding distinction between stabilized and regularized channel divergence. Theorem 2 uses a regularized channel relative entropy in the general case. Importing that unknown term would relocate the regularization problem rather than solve our effective \(G_n\) tail.

A21.1 instead uses only the exact direct-sum logarithm identity for the SAME physical instrument applied to BOTH states. It does not assert a general quantum conditional-relative-entropy chain rule, or compare two different optimizing channels. Source retrievals: turn1004view0 and turn1005view1.

## A-L2. Skew/telescopic support regularization

Koenraad M. R. Audenaert, *Quantum Skew Divergence*, Journal of Mathematical Physics 55, 112202 (2014), arXiv:1304.5935v2.

Primary full HTML and Theorem 1/proof read:
https://arxiv.org/html/1304.5935v2

The basic mixture-domination logarithmic bound is known. A21.2 places the mixture on the full quantum-memory state while retaining an almost optimizing local marginal. It additionally records the \(qI(Q:A)\) correlation bound from joint convexity. It does not claim that ordinary relative entropy satisfies a triangle inequality. A21.3 is an actual-domain demonstration that refactorizing the lifted comparator can still be expensive. Retrievals: turn1004view1 and turn1005view3.

## A-L3. Recovery from conditional mutual information

Omar Fawzi and Renato Renner, *Quantum conditional mutual information and approximate Markov chains*, Communications in Mathematical Physics 340, 575-611 (2015), arXiv:1410.0664v3.

Primary PDF read, including the introduction, Lemma 2.3/Remark 2.4 and Theorem 5.1:
https://arxiv.org/pdf/1410.0664

Theorem 5.1 gives fidelity recovery from small conditional mutual information. It concerns a reconstruction map for the declared tripartite state. We have not proved the required small conditional quantity for the optimizing deletion tree. Moreover, recovery alone does not prove a receiver-minus-environment score order or external local optimality. Lemma 2.3/Remark 2.4 emphasize normalization and postselection costs; A21.1 retains the unresolved branch in finite stopped truncations rather than dividing by a rare branch probability.

Retrievals: turn1004view2 and turn1005view2.

## Cross-field discovery not used as a theorem premise

Gonzalo Manzano, Rosario Fazio and Édgar Roldán, *Quantum Martingale Theory and Entropy Production*, Physical Review Letters 122, 220602 (2019), arXiv:1903.02925.

Primary paper identified:
https://arxiv.org/abs/1903.02925
https://doi.org/10.1103/PhysRevLett.122.220602

The trajectory/martingale perspective motivated treating the root reference as one budget rather than restarting it at each cut. An author-hosted full-PDF retrieval timed out. The source is therefore discovery only and no theorem from it is imported. In particular A21.1 is a finite instrument-tree proof, not an asserted quantum-jump fluctuation theorem or optional-stopping theorem.

## Transfer conclusions

The new whole-tree logarithmic comparison cost is available only when all cuts are marginals of ONE instrument tree. It applies to a chosen terminal actual channel, but does not turn changing-length noisy outputs into a quantum Markov chain. The actual inability to identify \(K_{k-2,p}\mathcal M_h\) with a postprocessing of \(K_{k,p}\) is retained.

The remaining difficult quantity is the signed actual-channel correlation response plus terminal external SCORE reoptimization deficit. A21.3 excludes eliminating it merely from small comparator mutual information and nearoptimal local marginals. No effective tail or capacity interval follows from the literature readings alone.

## Additional primary reading for the root complement-metric audit

Fumio Hiai and Milan Mosonyi, *Different quantum f-divergences and the reversibility of quantum operations*, arXiv:1604.03089v4.

https://arxiv.org/pdf/1604.03089

Actually checked the maximal-f definition, Theorem 3.34, and Section 4.2/Example 4.8. Preservation of a nonlinear maximal f-divergence is equivalent to quadratic/RLD preservation, and it need not imply CPTP reversibility. The root's actual full-Choi complement factorization directly verifies this condition. It does not prove standard Umegaki divergence preservation. The independent congruence and recovery-SDP audit is in `ROOT_AUDIT.md`. Source retrievals: turn1035view0 and turn1036view0.

## Additional primary reading for independent cross-audit of C

Li Gao and Cambyse Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3.

https://arxiv.org/pdf/2102.04146

Actually checked Eq. (2), Proposition 7.3 and Example 7.4. The entropy-decay convention and random-transposition generator normalization imply precisely the rate 1/(n-1) for C's normalized physical singlet shuffle. The transfer holds with untouched quantum memory and for the actual singlet representation. The resulting physical regularization controls its canonical-boundary error; it does not bound the difference of the extensive local/joint entropy-production integrals. Detailed independent audit is in `CROSS_AUDIT.md`.
