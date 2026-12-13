# D22 primary-source audit

Read for the actual missing bridge, not as blanket substitutes for an actual
Pauli/singlet inequality. No priority claim is made for the present algebraic
constructions.

| Primary source | Actually inspected | Usable information and limitation |
|---|---|---|
| K. Kato and T. Kuwahara, *Clustering of Conditional Mutual Information via Quantum Belief-Propagation Channels*, [arXiv:2504.02235v2](https://arxiv.org/pdf/2504.02235), revised 2025-09-19 | Introduction incl. Conjecture3; Theorem1; Assumptions3–4, Theorems2–3; §VII | BP channels provide a route from local perturbation control to CMI. Gibbs and uniformity assumptions must be checked. General failure of absolute CMI cluster expansion is a conjecture in this version. This led us to prove the narrower, explicit D22.39 instead. |
| T. Cubitt et al., *Unbounded number of channel uses are required to see quantum capacity*, [arXiv:1408.5115](https://arxiv.org/pdf/1408.5115) | Main theorem, channel construction discussion, scope statement p.3; supplement theorem | For every prescribed use count there are constructed channels with zero coherent information to that count but positive capacity later. The channel family/dimension changes with the requested count; a dimension-uniform strengthening is left open. This is neither a no-go theorem for fixed qubit depolarizing noise nor a proof that our tail is ineffective. It warns against inferring a universal regularization modulus from generic channel axioms alone. |
| D. DiVincenzo, D. Leung and B. Terhal, *Quantum Data Hiding*, [arXiv:quant-ph/0103098](https://arxiv.org/pdf/quant-ph/0103098) | Definition/introductory Bell-state construction and secrecy question | Restricted-measurement distinguishability differs from full quantum mutual information. We retain the whole quantum bath and do not replace it by accessible information. Our parity input is diagonal in a product X basis; its relevance does not require entanglement or an LOCC data-hiding claim. |

## Primary versus inherited mathematical tools

- The actual Pauli replacement expansion, RLD Schur-complement contraction and
  Jensen entropy bound are reproved or explicitly derived in PROOFS.md.
- Constant-cost length reduction is inherited from the existing audited
  program. It is used with the conservative constant `32` per two spins.
- The K4 exact spectra are newly reconstructed and independently certified in
  rational arithmetic, including the full-reference output for environment
  entropy. The exact `q_X(1/8)` certificate does not rely only on prior Gram
  formulas.
- The pure-state local trap proposed during this round was already proved in
  Round13 and strengthened in Round18. It is audited as inherited structure,
  not included in the list of new results.

## Why the present obstruction is not a literature overclaim

D22.39 concerns a completely defined discrete subset-Mobius expansion of a
real noisy-channel entropy score. The state, all physical operations and all
coefficients are explicit. It shows exponential absolute mass with bounded
signed sum. It does not imply that a DHM-style grouped, signed, physically
weighted expansion fails, and it makes no assertion about convergence of the
Gibbs-state expansion conjectured to diverge in the BP-channel paper.
