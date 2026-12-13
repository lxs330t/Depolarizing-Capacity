# Primary-source index and transfer limits

Read during Round23 on 2026-10-22. The list records mechanisms actually
checked, not an exhaustive literature review or a priority claim. All
Round23 mathematical results have their own proofs in the included
chapters. Original papers are linked, not redistributed in the archive.

## Potentials and resource accounting

1. Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted
classical communication and randomness distillation*,
[arXiv:2610.04831v1](https://arxiv.org/html/2610.04831v1).
Root read Sections3–4, Lemma4.1, Theorem4.2 and Section8.5; C checked
additional appendices. The applicable design principle is to compare
information and retained-entanglement increments in the SAME optimization.
A virtual decomposition record is paid rather than made a free resource.
The tasks concern classical feedback and net randomness, so no operational
rate is imported into our quantum-capacity score. The present tree price
is derived separately, not identified with formation entanglement.

2. Andreas Winter and Dong Yang, *Potential capacities of quantum channels*,
[arXiv:1505.00907v5](https://arxiv.org/pdf/1505.00907v5).
Root read Theorem17, the Hadamard-lifting proof and discussion; C also
checked Theorem10 and Proposition14. A Kraus-flag lift is a genuinely
different channel with extra receiver information. The strongly additive
Hadamard case does not give a cost-free reduction of a general channel.
The potential task need not be easier to compute merely because it has
been given that name. This motivated the explicit flag-information bill.

## Real flags, dilation and continuity

3. Howard Barnum, M. A. Nielsen and Benjamin Schumacher,
*Information transmission through a noisy quantum channel*,
[quant-ph/9702049](https://arxiv.org/abs/quant-ph/9702049), SectionXI.
A, B and D read the original environment-observer construction and its
Pauli example. Sending an observed bath record to a decoder is a resource
change. Round23's analysis flags are removed with the exact logical price;
the observed-channel capacity is never substituted for the original one.

4. Farzad Kianvash, Marco Fanizza and Vittorio Giovannetti,
*Bounding the quantum capacity with flagged extensions*, Quantum6,647(2022),
[arXiv:2008.02461v2](https://arxiv.org/html/2008.02461v2).
A, B and D checked Proposition3.1, its overlap hypotheses and dilation,
and the nonorthogonal quantum flags. The whole extension, not each
unqualified residual branch, must meet its stated structural conditions.
Our lower bound on I(P:F) applies to the precise error-controlled flag
class stated in B23, including arbitrary states conditional on P. It does
not claim to classify all coherent cross-error extensions.

5. Andreas Winter, *Tight uniform continuity bounds for quantum entropies:
conditional entropy, relative entropy distance and energy constraints*,
[arXiv:1507.07775v6](https://arxiv.org/pdf/1507.07775v6), Lemma2.
B and D read the original proof. For half trace distance epsilon the
general conditional-entropy bound uses the dimension of its unconditioned
system. Our approximate-degradability proof chooses the small reference R,
not the potentially large bath or flag. No infinite-dimensional or
energy-constrained statement is needed.

6. Igor Devetak and Peter W. Shor, *The capacity of a quantum channel for
simultaneous transmission of classical and quantum information*,
[quant-ph/0311131v3](https://arxiv.org/abs/quant-ph/0311131), AppendixB.
B read the degradability definition and coherent-information argument.
Only the direct DPI consequence Ic>=0 is used in the new obstruction and
is re-proved there. Coherent-information additivity is not additivity of
our different score 2Ic-S.

7. Maxim Raginsky, *Radon–Nikodym derivatives of quantum operations*,
[math-ph/0303056](https://arxiv.org/abs/math-ph/0303056), TheoremIII.1 and
CorollaryIII.2. A checked the original finite-dimensional environment
representation of CP maps dominated by a common channel. A23 reproves
the needed Choi version. This fixes a residual-channel class; it is not
an entropy or regret estimate.

## Transport, conditional information and optimization

8. Katalin Marton, *Logarithmic Sobolev inequalities in discrete product
spaces: a proof by a transportation cost distance*,
[arXiv:1507.02803v1](https://arxiv.org/abs/1507.02803), Introduction and
product-space hypotheses. A and D read the original text. The new iid
word bound is proved directly by maximal coupling, Pinsker and the KL
chain rule. The dependent-reference hypotheses in the paper do not
supply a quantum conditional tensorization theorem. The original 1996
article was identified but did not load; we do not claim to have read it.

9. Kun Fang, Omar Fawzi, Renato Renner and David Sutter,
*A chain rule for the quantum relative entropy*,
[arXiv:1909.05826v1](https://arxiv.org/pdf/1909.05826v1).
Root read the chain theorem and its regularization/nonadditivity remarks.
A general channel-relative-entropy term cannot be silently replaced by
a single-letter Umegaki divergence. The state-instrument DPI budget in
our proof is derived for the same actual instrument instead.

10. Giulio Gasbarri and Matt Hoogsteder-Riera,
*Single-letter Chain Rule for Quantum Relative Entropy*,
[arXiv:2510.16918v2](https://arxiv.org/pdf/2510.16918v2), Theorem1,
Corollary6 and their hypotheses. Root read the original May2026 version.
Its measurement-induced ensemble partitions depend on the input/reference
state, unlike a common physical Lüders instrument. The eigenstate
corollary also has a recovery-trace condition. Neither may be used to
discard our unpaid affine witness or to claim a common posterior for free.

11. Kerry He, James Saunderson and Hamza Fawzi,
*A Bregman Proximal Perspective on Classical and Quantum Blahut–Arimoto
Algorithms*, [arXiv:2306.04492v3](https://arxiv.org/pdf/2306.04492v3).
C read Definitions3.8–9, Proposition3.10, Theorem4.7 and Section6.1.
Those convergence results need stated convexity and relative-curvature
conditions. Our nonconcave t has a signed remainder. Numerical stationarity
or exponentiated-gradient iteration is not a certified global converse.
The new positive Bregman quantity belongs to the cut PRICE, not to t.

12. Chengkai Zhu, Hongyu Mao, Kun Fang and Xin Wang,
*Geometric optimization for quantum communication*,
[arXiv:2509.15106v2](https://arxiv.org/pdf/2509.15106v2), Section4.5,
Theorem2 and Remark4. Root checked the exact channel-divergence pair
and the unstabilized amortization convention. The result is not an
unrestricted quantum-memory increment identity for our score and does
not establish additivity of its joint optimization. No current-best-bound
claim from its numerical applications is needed here.

## Exact representation input, and what is newly derived from it

13. Laurent Manivel, *A note on certain Kronecker coefficients*,
[arXiv:0809.3710](https://arxiv.org/abs/0809.3710), Theorem1; and
Christine Bessenrodt and Christopher Bowman, *Multiplicity-free Kronecker
products of characters of the symmetric groups*,
[arXiv:1609.03596v1](https://arxiv.org/abs/1609.03596), Proposition3.3(ii).
The exact two-row rectangular-square formula is an inherited Round17
primary-source theorem; root/D previously read the original formula and
checked its application. This round reuses it explicitly. The new
consequence is the averaged class diamond bound with an elementary
effective reciprocal-degree estimate. Neither that consequence nor
centrality is advertised as a quantum-capacity formula.

14. Marek Mozrzymas, Michał Studziński and Nilanjana Datta,
*Structure of irreducibly covariant quantum channels for finite groups*,
[arXiv:1610.05657v2](https://arxiv.org/abs/1610.05657).
Root inspected the primary metadata/abstract as a related source, not its
full proof. No theorem is imported from it. The norm identity needed in
R23 has a self-contained Choi/order proof, and the actual heat bound has
a self-contained Fourier/tableau proof; no unverified cutoff constant is
borrowed.

## Earlier tree inspiration, with a strict limit

The Deng–Hani–Ma Boltzmann-history and Deng–Hani wave-turbulence papers
were read and indexed in Round22. This round retains the useful discipline:
group histories before taking absolute values, keep compatible filtrations,
and pay singular branches with their real weights. No kinetic recollision
estimate is asserted for our quantum process. In particular neither a
classical history count nor a terminal mixing result proves the missing
signed quantum curvature bound.

