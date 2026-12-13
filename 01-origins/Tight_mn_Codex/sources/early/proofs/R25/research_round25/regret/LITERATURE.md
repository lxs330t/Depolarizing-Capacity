# C25 literature and hypothesis audit

Read/rechecked 2026-10-23. Primary technical sources only. This file
distinguishes a mechanism suggested by a source from an imported theorem.
The actual \(G_n\) tail is not proved by any cited source.

## 1. Channel-context and amortized potentials

Andreas Winter and Dong Yang, *Potential capacities of quantum channels*,
IEEE Transactions on Information Theory 62, 1415--1424 (2016),
[arXiv:1505.00907v5](https://arxiv.org/abs/1505.00907).
The local full text `../../research_round23/root/sources/1505.00907.txt`
was reread at the potential definitions and Hadamard lifting/strong
additivity arguments. The contextual supremum alone is not a computable
tail bound. Hadamard lifting is an upper resource comparison and changes
what is available to the receiver; it is not a free replacement of the
physical singlet channel. Our Gibbs witness instead compares legal
finite-block input states of the original channel. Original full text is available locally from R23.

The recent *Geometric optimization for quantum communication*,
[arXiv:2509.15106](https://arxiv.org/abs/2509.15106), was reread in the
local full text at Section 4.5, Definitions 6--7, Theorem 2 and Remark 4.
Its amortization collapse concerns the unstabilized divergence of a
specific pair of channels. Remark 4 explicitly distinguishes the
arbitrary boundary-memory increment. We do not apply that collapse to
the present score, to arbitrary conditional channels, or to the physical
joint-gain tail. Source:
`../../research_round23/root/sources/2509.15106.txt`, lines 2211--2370.

Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted
classical communication and randomness distillation*,
[arXiv:2610.04831](https://arxiv.org/abs/2610.04831), was already audited in
R23. Its preparation cost is a useful design principle. Its feedback and
formation-entanglement operational setting is not an upper-bound theorem
for our quantum score. We do not claim a new full rereading this round;
see the R23 source audit for the exact sections previously read.

## 2. Convex analysis and Bregman methods

Kerry He, James Saunderson and Hamza Fawzi, *A Bregman Proximal Perspective
on Classical and Quantum Blahut--Arimoto Algorithms*, IEEE Transactions
on Information Theory 70, 5710--5730 (2024),
[arXiv:2306.04492v3](https://arxiv.org/abs/2306.04492).
Primary PDF read at Definitions 3.8--3.9, Proposition 3.10, Theorem 4.7,
Section 6 and the nonconvex discussion near the conclusion. The standard
global rates use convexity and the stated relative-curvature assumptions.
C25.9 is only a minorization and supplies monotonic improvement; it does
not prove convexity or global convergence. C25.14--16 give a physical
symmetry obstruction to relying on a first-order stationary point.


The Gibbs variational step and the two-sided Holevo mixture calculation
in PROOFS.md are proved directly. They do not rely on importing an
unverified global-convergence result from this paper.

## 3. Quantum approximate tensorization and noncommutative conditioning

Ángela Capel, Angelo Lucia and David Pérez-García, *Quantum conditional
relative entropy and quasi-factorization of the relative entropy*,
Journal of Physics A 51, 484001 (2018),
[arXiv:1804.09525v2](https://arxiv.org/html/1804.09525v2).
The primary full-text HTML was read at Theorems 2, 3, 5 and 7 and their
hypotheses. The conditional relative entropy is a difference of full and
marginal relative entropies; quasi-factorization uses a specified
reference-state interaction coefficient. In our support-safe master the
three references are already products across the two channel blocks.
Applying their product-reference tensorization separately to A, E and B
does not compare those channels with the required signs. The outstanding
issue is a cross-channel, common-root weighted inequality, not a missing
ordinary reference tensorization. 

Giulio Gasbarri and Matt Hoogsteder-Riera, *Single-letter Chain Rule for
Quantum Relative Entropy*,
[arXiv:2510.16918v2](https://arxiv.org/abs/2510.16918), was reread in the
local text for its setting and checked against the earlier R23 audit.
Reference-dependent ensemble partitions do not automatically give one
common state-independent instrument that simultaneously preserves both
roots. C25.23--24 make a different, elementary incompatibility explicit
for local spectral shells. No chain rule is used to identify an HJW
preparation with a changed-channel bath branch.

## 4. Hypothesis-testing integrals and the finite signed band

Péter E. Frenkel, *Integral formula for quantum relative entropy implies
data processing inequality*, Quantum 7, 1102 (2023),
[arXiv:2208.12194v4](https://arxiv.org/abs/2208.12194).

Christoph Hirche and Marco Tomamichel, *Quantum Rényi and f-divergences
from integral representations*, Communications in Mathematical Physics
(2024), [arXiv:2306.12343v3](https://arxiv.org/abs/2306.12343).
The shared local primary full text
`../literature/2306.12343.txt` was read at Equations 1.3, 1.6, 1.7 and the
support convention, with the root's derivation checked in
`../root/TESTING_BAND.md`. Equation 1.6 is the quantum relative-entropy
testing integral; the \(\alpha=2\) case and Equation 1.7 give the BKM
testing-mass budget. We use these as existing theorems, then prove the
external preparation and spectral transfer estimates ourselves. The
integral does not make the signed physical compensation automatic.
Primary complete local copies of both sources were read in the shared literature folder.

## 5. Scope of the present contributions

C25's rigorous negative statements use the actual full-singlet channel:
its symmetric maximally mixed state has zero equivariant first-order
improvement despite linearly large external regret, and converting it
to near-optimal branch inputs in a true preparation costs linear Holevo
information. The same-channel ensemble transport and finite-band
closure interface are positive auxiliary results. No source search or
these results establishes a new numerical capacity value, closes the
physical band payment, or establishes literature novelty of the
auxiliary theorems.
