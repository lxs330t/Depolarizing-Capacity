# D23 primary-source audit ledger

Primary originals were consulted before and during the independent
proof checks on 2026-10-22. A source's task and resource convention are
kept separate from our actual one-way quantum-capacity score. Statements
in `PROOFS.md` are proved there; this list does not substitute an analogy
or a paper abstract for a missing argument.

| Primary original and passages read | What is transferable | What is not imported |
|---|---|---|
| Howard Barnum, M. A. Nielsen, Benjamin Schumacher, *Information transmission through a noisy quantum channel*, [quant-ph/9702049](https://arxiv.org/abs/quant-ph/9702049), Section XI, equations (11.1)–(11.12), original PDF pp. 20–21. Full original also available in `../compensation/sources/quant-ph_9702049.pdf`. Web original retrievals include `turn1120view1`, `turn1122view2`, `turn1145view2`. | Revealing a channel-environment measurement record to the decoder changes the operational resource. The explicit random-Pauli example has zero unobserved transmission capacity and perfect conditional unitary branches. This prevents treating our environment flags or independent conditional optima as free. | The historical observation itself is not a new result of this round. Our actual full-singlet terminal-regret and quantum-memory examples specialize and quantify the obstruction for the current score; the observed-channel capacity is not our capacity. |
| Farzad Kianvash, Marco Fanizza, Vittorio Giovannetti, *Bounding the quantum capacity with flagged extensions*, [2008.02461v2](https://arxiv.org/abs/2008.02461), Quantum 6, 647 (2022). Sections 3–5, in particular Proposition 3.1, the flagged channel/complement definitions, nonorthogonal flags, and Pauli applications. Primary full PDF retrievals `turn1120view0`, `turn1122view3`, `turn1122view4`, `turn1146view1`. | The extension really is a different receiver channel. Degradability requires additional operator conditions; nonorthogonal quantum flags are a legitimate improvement over full orthogonal noise revelation. This motivates independently auditing the entire error-dependent quantum-flag class, rather than only diagonal rank conditions. | No theorem says a low-information flag is sufficient to make our complete-singlet channel degradable. D23.8 independently proves a lower bound on the Holevo information of any flags of the stated form which do make it degradable. This is not a comparison with a claimed current best capacity bound. Noise conventions must be converted before numerical comparisons. |
| Andreas Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, [1507.07775v6](https://arxiv.org/abs/1507.07775), Lemmas 1 and 2, including the proof and the dimension of the conditioned system. Original PDF read locally from `../compensation/sources/1507.07775.pdf`; web full PDF `turn1146view3`, metadata `turn1145view1`. | Half trace-distance epsilon gives the conditional-entropy error `2 epsilon log d_R+(1+epsilon)h2(epsilon/(1+epsilon))`. Applying it on the small purifying reference, rather than on a possibly very large true bath, proves the approximate-degradability obstruction without a hidden environment dimension. | A continuity statement does not prove a small actual degradation error. The target must be the flagged channel's correct full complement. Approximation to the original unflagged complement is a different task. |
| Katalin Marton, *Logarithmic Sobolev inequalities in discrete product spaces: a proof by a transportation cost distance*, [1507.02803v1](https://arxiv.org/abs/1507.02803), Introduction, product-space definitions, W2 distance and Theorem 1 assumptions on pp. 1–4. Original PDF retrievals `turn1126view1`, `turn1146view2`. | Coupling a conditioned word to a product reference converts relative entropy to a number of changed coordinates; this suggests the actual Pauli-displacement transport proof. The needed iid bound is derived directly in D23.5 from sequential maximal coupling, Pinsker and the KL chain rule. | The paper's general dependent-reference theorem has additional local-specification hypotheses. No quantum conditional tensorization theorem, or contraction of our optimized signed score, follows from this classical result. The inaccessible 1996 Marton original is not represented as having been read. |
| Mark M. Wilde, *Entanglement-of-formation potentials for feedback-assisted classical communication and randomness distillation*, [2610.04831v1](https://arxiv.org/abs/2610.04831), Sections 4.1–4.2 including Theorem 4.2 and its proof, and Section 8.5. Original HTML/text saved by root in `../root/sources/2610.04831.*`; full-original retrievals `turn1116view0`, `turn1120view2`, `turn1120view3`, `turn1122view0`, `turn1122view1`. A later metadata re-fetch failed and was not used to replace the saved original. | The useful structural lesson is an exact amortized potential increment with a genuinely paid resource and an explicitly compatible optimization. Its Section 8.5 explicitly shows that revealing a damping Kraus event can make a classical transmission extension trivial. | The theorem concerns classical messages/feedback and a randomness-distillation task. It is not a quantum-capacity theorem for our t, nor a proof that one-way and two-way LOCC have the same rate. Adopting its proof architecture still requires proving the correct signed increment for the present whole-bath score. |

## Independent additions and audit disposition

D23.5 proves the low-information *classical diagonal* transcript bound
with `I(P:J)`, not an unjustified bound on the entropy of a randomized
record. It retains both branch regret and the matched logical price in
one ledger. D23.7 is a new actual geometric stress test of unrestricted
global bath cuts: one binary exposed record, a full-singlet product
root, constant success probability, and extensive Lueders-posterior
mutual information. The use of a linear erasure code is an explicit
counterexample construction; it is not a proposal to enumerate all
capacity-achieving codes. No priority claim is made for that general
measurement mechanism.

B/root's D23.8 rare-mixture degradability obstruction and C's adapted
operator certificate were independently rederived. The full quantum
flag result assumes a fixed state conditional on each classical Pauli
error. It does not cover every coherent extension of the true bath.
The corresponding quantum flag Holevo cost is not the same quantity as
the classical transcript budget used in D23.5.

No consulted primary result closes the actual effective G-tail. The
correct remaining task is a low-cost reduction which simplifies the
same residual joint optimization, or a new optimizer-sensitive signed
potential which pays the remaining geometry and external adaptation.
