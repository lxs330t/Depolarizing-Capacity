# B22 primary-literature and scope ledger

Read date: 2026-10-22. This branch searched entropy singularities,
conditional contraction/channel comparison, recovery, and quantum cluster
expansions before selecting the actual support-birth mechanism. Sources
already used in older project rounds are not presented as new discoveries.
The all-block propositions in `PROOFS.md` are derived there; none follows
merely from a paper's abstract or from a generic covariance assumption.

## Sources inspected in full text

1. **Vikesh Siddhu, _Entropic singularities give rise to quantum
   transmission_, arXiv:2003.10367v2**, Nature Communications 12, 5750
   (2021). [Primary PDF](https://arxiv.org/pdf/2003.10367v2).
   Read the entropy-log-singularity mechanism, the definitions and examples
   in Section 2, and the perturbative discussion in Section 4. Newly born
   eigenvalues `epsilon lambda` create `epsilon log(1/epsilon)` entropy
   terms; the sign and multiplicity of input/output births matter for
   coherent information. This general mechanism is established literature,
   not a priority claim of this round. B22.2 derives the full matrix
   expansion and its exact two-event ambiguity coefficient for the actual
   singlet channel. The paper does not give a uniform effective tail bound
   for our joint-minus-local score.

2. **Andreas Winter, _Tight uniform continuity bounds for quantum
   entropies: conditional entropy, relative entropy distance and energy
   constraints_, arXiv:1507.07775v6**, Communications in Mathematical
   Physics 347, 291--313 (2016).
   [Primary PDF](https://arxiv.org/pdf/1507.07775v6).
   Read Section II and the conditional-entropy continuity arguments. The
   common-state/Jordan-decomposition proof permits continuity costs
   depending on a small classical flag rather than a large quantum
   boundary. B22.4 supplies the exact cq orientation and its proof; A22
   independently sharpens the coherent binary-sector variant. A
   dimension-free continuity modulus does not prove that a suitable
   recovery map has small error on actual optimizing states.

3. **Mark M. Wilde, _Optimal uniform continuity bound for conditional
   entropy of classical--quantum states_, arXiv:1909.01755v2**,
   Quantum Information Processing 19, 61 (2020).
   [Primary PDF](https://arxiv.org/pdf/1909.01755v2).
   Read Proposition 1 and its conditional-entropy orientation. Its sharp
   result scores the quantum system conditional on a classical register;
   our required `H(classical root | quantum boundary)` has the opposite
   orientation. Its sharp dimension term is therefore not directly
   imported. The branch's binary cq bound is proved independently.

4. **Kohtaro Kato and Tomotaka Kuwahara, _Clustering of Conditional
   Mutual Information via Quantum Belief-Propagation Channels_,
   arXiv:2504.02235v2** (updated 2025-09-19).
   [Primary PDF](https://arxiv.org/pdf/2504.02235v2).
   Read the revised introduction, Conjecture 3, and the BP-channel
   recovery mechanism and its locality/clustering hypotheses. In this
   version the broad statement that the CMI series never converges
   absolutely is explicitly a conjecture. It must not be cited as a
   general theorem. The useful transferable idea is to resum history into
   a channel/recovery problem before estimating entropy. Its Gibbs-state,
   locality and rapid-mixing premises have not been proved for arbitrary
   capacity-optimizing singlet inputs. The actual A4 and soft-parity
   obstructions here are proved directly and do not rely on that
   conjecture.

5. **Christoph Hirche, Cambyse Rouze, Daniel Stilck Franca,
   _On contraction coefficients, partial orders and approximation of
   capacities for quantum channels_, arXiv:2011.05949v4**.
   [Primary full text](https://arxiv.org/html/2011.05949v4).
   Read relative-entropy contraction, less-noisy channel orders and the
   role of complete orders/quantum amplification. A one-system order or
   a local measurement contraction does not automatically survive a
   retained quantum boundary. This source does not establish the
   needed actual `K_n` comparison. Much of this order framework was
   already reviewed in earlier project rounds.

6. **Christoph Hirche, _Quantum estimation, channel orders, and private
   capacity_, arXiv:2610.03706v1**.
   [Primary full text](https://arxiv.org/html/2610.03706v1).
   Read the Hermitian-smoothed variance/channel-order formulation and
   its common-linear-observable-lift requirement. A state-dependent
   estimator selected separately at each state does not supply the
   required complete order. No such lift has been proved for the
   actual signed birth comparison. This is a recent primary lead, not
   an imported proof of our target.

7. **Felix Leditzky, Debbie Leung, Graeme Smith,
   _Quantum and private capacities of low-noise channels_,
   arXiv:1705.04335v3**, Physical Review Letters 120, 160503 (2018).
   [Primary PDF](https://arxiv.org/pdf/1705.04335v3).
   Read the low-noise approximate-degradability capacity bounds and the
   qubit depolarizing example. Its depolarizing convention agrees with
   total nonidentity probability `p`. Approximate degradability gives
   a noise-dependent residual rate; a fixed positive residual is not
   an effective blocklength-vanishing `G_n` tail. The complement's
   transmission properties also prevent a naive universal less-noisy
   shortcut. The project already treated this fallback in Round21.

## Version qualification

**Chengkai Zhu and Xin Wang, arXiv:2607.24693v2**, inspected under its v2
title _Quantum Incapacity beyond No-Cloning and PPT Mechanisms_,
[v2 full text](https://arxiv.org/html/2607.24693v2). Read the
variance-dominating observable-lift/BKM comparison mechanism. Parent
identified a newer v3 with title _Quantum incapacity from observable
shadows_; the v3 endpoint failed to retrieve in this branch. Accordingly no
claim about v3 theorem numbering or its precise scope is made, and no new
proof here relies on that paper. The common-lift requirements are useful
as a warning against independently optimized boundary estimators.

## Mathematical transfer actually used

- Entropic singularities motivate keeping support births before any
  Taylor estimate. The mixed-event first-order coefficient and its
  actual shorted-Choi realization are explicitly proved.
- Small classical flags, rather than the dimension of the whole true
  environment, control the continuity interface. A boundary/locality
  estimate is still required to make a recovery witness accurate.
- A CP map with state-dependent acceptance should be kept unnormalized
  until the branch probability is charged. B22.10 shows an actual local
  root with exponentially small normalization effect; B22.11 gives
  the matching probability-weighted ambiguity bound.
- Resummation into a central future channel is valid for the actual
  shuffle, whereas per-history commutativity and uniform Gibbs
  clustering are not assumed.

No literature search supplies the missing signed cumulative comparison
between the jointly optimal input and the external local optimizer. This
round's effective `T_G` target remains open.
