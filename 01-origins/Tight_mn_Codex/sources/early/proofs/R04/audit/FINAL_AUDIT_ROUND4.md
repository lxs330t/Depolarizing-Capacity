# Round 4 independent adversarial audit

The newly proved finite and structural claims listed below pass
independent analytic review and fresh exact verification. The fixed
depolarizing capacity remains unclosed; no certified global numerical
endpoint changes in this round.

## Proved and audited

1. **The first nontrivial singlet channel is solved at one shot.**
   \(I_c(\rho,K_4)\le-S(\rho)/50\) on the full Bloch ball, including
   arbitrary low-rank limits. Thus \(C^{(1)}(K_4)=0\) and
   \(a_{4,\lambda}=0\) for all \(\lambda\ge1\). The 990 covering
   intervals and the separate analytic boundary argument are rigorous;
   this was not established by Round 3's numerical optimization.
2. **The all-input replacement leakage bound is strengthened.**
   \(\delta_n\ge2\beta_n(4/15)S\), with binomial-majority \(\beta_n\)
   and half the tied middle layer, follows from an actual complementary
   environment measurement and complementary-subset purity identities.
   It gives exact finite-block penalty zero regions, not an asymptotic
   zero-capacity conclusion.
3. **The representation reductions have explicit square-root-scale
   overhead.** The coherent fusion dictionary, rank-exact balanced cut,
   low-spin truncation, carrier-purifier correction, and physical
   completion are correct. Higher local moments improve the full-input
   singlet normal form to
   \(O_\lambda(\sqrt{n\log n}+\log^2n)\). Multiplicity states remain
   unrestricted and exponentially large.
4. **A generic logarithmic modulus is ruled out.** For the separate
   erasure channel \(p=1/4\),
   \(a_n^{\rm sing}\le n/2-\sqrt{n/8}+2n(\sqrt3/2)^n\), while
   its singlet density limit is \(1/2\). This contradicts any generic
   logarithmic dyadic fusion theorem for the shared covariant-channel
   class. On the full input cone the optimized erasure functional is
   actually bracketed within two bits of the exact binomial
   mean-absolute-deviation expression; its backoff has leading order
   \(\sqrt{3n/(2\pi)}\). An explicit square-root dyadic modulus is
   proved for that full-input worked model.
5. **Uniform pointwise correlation control is ruled out within local
   singlets.** The explicit physical logical-Bell construction gives a
   linear raw marginal defect already in \(j_A=j_C=0\). A stronger
   full-singlet construction gives \(\Delta T_2>n\) for all even
   \(n\ge64\). Positive clipping of marginal objectives also fails
   after adding pure logical-Bell padding to a positive block.

## Scope boundaries that must remain explicit

* The erasure counterexample does not falsify the fixed depolarizing
  channel's proposed logarithmic theorem. It proves that the latter,
  if true, requires additional channel-specific input.
* None of the finite K4 conclusions imply \(Q(K_4)=0\), nor do they
  establish zero unrestricted four-qubit coherent information for
  \(N^{\otimes4}\). K4 is the exact physical singlet-restricted channel.
* A raw pointwise defect is different from
  \(a_{2n,\lambda}-2a_{n,\lambda}\). The counterexamples use marginals
  that need not optimize their half-block objective.
* Fixed finite \(\lambda\) is essential. The family of capacities is
  equivalent only after the block-size limit; growing \(\lambda\)
  needs new quantitative control.
* Neither polynomially many spin labels, Gaussian spin tails, nor local
  flatness replaces the high-order logical input by a polynomial-size
  optimization. No classical or CV analogy proves a converse by itself.
* A numerical feasible input is a lower bound on an optimization. A
  strict superadditivity certificate needs an upper bound on the smaller
  optimization and a lower bound on the larger one.

## Reproduction and provenance

The auditor reran all nine Round-3 exact verifiers in an isolated copy;
all passed. Their fresh results are under
`audit/round3_reproduction/reproducibility/`. The previous global upper
and lower capacity endpoints were not recomputed in this round.

All new source proofs above were read independently. The new K4 tilt,
K4 zero coherent information, replacement-tail, fusion, and moment
verifiers were freshly rerun and passed. The auditor additionally wrote
and ran standalone exact verifiers for the physical pointwise
obstruction, complementary-subset tail weights, and erasure finite-block
sandwich. Finite arithmetic checks supplement the analytic all-block
proofs; none is presented as extrapolation from finite tests.

