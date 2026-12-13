# C23 primary-source audit

Read on 2026-10-22. The analytic C23 identities are derived in PROOFS.md;
the following sources supply mechanisms and hypothesis checks, not a
claim that a cited result closes the actual gain tail.

## Formation potentials

Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted
classical communication and randomness distillation*, arXiv:2610.04831v1:
https://arxiv.org/html/2610.04831v1 . Primary full text read, concentrating
on Lemma4.1, Theorem4.2, Sections3--5 and9, and AppendixF. The one-step
potential combines message mutual information and conditional formation
entanglement; the mixed-ensemble proof retains its preparation cost.
Resource assumptions concern classical feedback or net randomness, not
the present quantum-capacity score. We import that design principle,
not its operational bound. Source refs: turn1113view0, turn1119view0,
turn1119view1. Parent's local source: `../root/sources/2610.04831.html`.

Andreas Winter and Dong Yang, *Potential capacities of quantum channels*,
arXiv:1505.00907v5:
https://arxiv.org/pdf/1505.00907 . Primary text read at Theorem10,
Proposition14, Theorem17 and the Hadamard-lifting proof. Strong additivity
uses an entanglement-breaking complement; general channels are lifted by
revealing a Kraus label. This is an upper resource comparison, not a
cost-free identification with the original channel. Their contextual
capacity optimization does not become computable merely by naming a
potential. Source refs: turn1115view0, turn1119view2--4. Local PDF and text
are in `../root/sources/1505.00907.*`.

## Relative entropy as the natural local geometry

Kerry He, James Saunderson and Hamza Fawzi, *A Bregman Proximal Perspective
on Classical and Quantum Blahut--Arimoto Algorithms*, arXiv:2306.04492v3:
https://arxiv.org/pdf/2306.04492 . Primary text read at Definitions3.8--9,
Proposition3.10, Theorem4.7 and Section6.1. The convergence theorem needs
the stated nonnegative relative-curvature inequality and convexity.
Section6.1 treats classical, cq and entanglement-assisted capacities.
Our two-sided remainder C23.3 is not that convexity hypothesis; applying
its algorithm to t would not certify a global optimum. Source refs:
turn1137view1, turn1138view2, turn1140view0.

## Hypothesis checks supplied by the parent

The parent read primary arXiv:2510.16918v2 at Theorem1 and Corollary6.
Its reference-dependent ensemble partitions are not a common input
Lueders instrument. The same-eigenbasis corollary has a specified
recovery-trace condition. We do not use it to omit C23.12.

The parent read primary arXiv:2509.15106 at Section4.5, Theorem2 and
Remark4. The amortization statement is for an unstabilized, specific
channel divergence, not an unrestricted memory increment for our score.
Neither result is invoked as a single-letter theorem here.

## Searches not promoted into theorem citations

Marton's original transport article was identified at DOI
https://doi.org/10.1214/aop/1039639365 , but the primary full text and
author's ISIT2013 slides did not load through the retrieval tool. We do
not claim a full-text reading or import its theorem. C23.30 proves the
needed product-source coupling directly, including its bit/nat constant.

The BSST primary abstract quant-ph/0106052 was inspected, not its full
proof. C23.19 instead gives a self-contained mutual-information chain
bound; C23.25--26 use the inherited operational equality. No generic
entanglement-assisted additivity theorem is needed for those derivations.

## Relation to existing internal reductions

The actual quantum-memory error-transport proof and fixed-weight/Gaussian
count reductions were read in
`../../research_round18/root/ENTROPIC_ERROR_TRANSPORT.md` and
`../../research_round18/root/GAUSSIAN_NOISE_COUNT_REDUCTION.md`.
They already isolate the coherent within-shell problem with explicit
summable approximation errors. C23.35 is a whole-flag payment of external
regret plus logical price, and C23.40--45 identify a distinct operator
certificate and a failed rigid choice. We make no new count-reduction or
canonical/microcanonical priority claim.
