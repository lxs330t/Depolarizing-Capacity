# Independent mathematical audit of the Chinese Round 12 synthesis

Auditor: B (local reoptimization). Date: 2026-10-20.

Audited source: `research_round12/report/OVERVIEW.zh.md`.

**Frozen SHA256:**
`db96cce1986951c32428f4749ba644b77642fdb9e529c595db4f6e23f5c810ab`.

**Status: PASS**, after the domain, normalization and quantifier clarifications
listed below were incorporated. This audit concerns the mathematical
synthesis source, not PDF rendering, publication priority or external peer
review. The appended branch proofs retain their separate detailed audits.

## 1. Target and quantifiers

- The operational problem is explicitly one-way Alice to Bob. The joint
  input is the complete `A_n tensor A_n`, not all of `A_(2n)`.
- The full reference, actual complement, physical total-Pauli probability,
  and exact growing `k_n` are retained.
- Equation (O1) has the correct factor two and sign. For a flat projection,
  `t=log rank-2I(R:E)` follows from a pure `RBE` output.
- The general target M now explicitly has the quantifier order
  `forall p in I, forall P, exists Q1,Q2`; the local comparisons may depend
  on the noise and input while `r_I` is uniform. The report does not assert
  a common comparison code for arbitrary inputs.
- The normal-form cost definitions and the inherited status of (O3) are
  stated. No historical operational reduction is presented as newly proved.

## 2. Actual all-partition obstruction and external reoptimization

- The length condition `n=4m`, integer `m>=2^24`, is consistent with the
  independently audited D construction. Both joint and external local
  codes can be chosen once at the stronger noise endpoint and then used
  uniformly on the full compact interval.
- Converting D's `m/16<=t<=m/8` into (O4) gives exactly
  `n/64<=t<=n/32`. D's external pair `2t(Q)>=m/8` gives (O7).
- The all-vector entropy property survives exact-KL subspace extraction,
  and entropy concavity extends it to every state on every nonzero
  subprojection. Product `S_4^m` irreducible covariance gives (O10) on the
  correct seed input subspace; the resulting negative marginal scores are
  valid for every subprojection.
- The complete signed partition identity (O6) is exact. Its gap is claimed
  only for `u_j^mar` (and the specified coarsened templates), while arbitrary
  external code scores explicitly escape the obstruction. The same family
  satisfies M with zero remainder. Thus no capacity counterexample is
  incorrectly inferred.
- The actual seed interval (O8) is supported by B's exact all-parameter
  spectrum, strict rational entropy endpoints and physical degradation;
  it is not a sampled-noise proof criterion.
- The Haar second-moment bound (O9), rates, complete-reference error and
  support requirements match D3. Typical projections are only proof tools.

## 3. Complete entropy certificate

- Coefficient (O11), leakage lower bound (O12), and the joint-rank screen
  (O15) agree with A's derivation, including the denominator `3-2c_p`.
- The noncommutative order lemma now states its proper domain: states
  `rho,sigma`, `C>1`, and `0<=eta<=1`. This removes an undefined `C=1`
  quotient without changing the physical application `C=4`.
- Complete reset tensorization retains the untouched quantum systems.
  The encoded-purification relative entropy is `L+log D`, and Bob/true
  environment mutual informations sum to `2log D`, so (O12) follows with
  the correct constants.
- The report explicitly distinguishes this new-to-project certificate
  from a best-known capacity bound and does not claim that the remaining
  rank window is empty.

## 4. Exact all-order kernels and norm barrier

- Equations (O16)–(O18) use Hermitian phase-free Pauli strings with
  `Tr(U^dagger V)=2^L delta_UV` and unnormalized Hilbert--Schmidt norms.
  Under that convention, the factors `1/(2^L D^2)` and `1/D^2` are correct.
- The environmental kernel is the actual independent-Pauli difference
  distribution with `s_p=2p-4p^2/3`. The same full compressed code supplies
  all `C_w`; no independent fake enumerators or discarded reference are
  introduced.
- The overview correctly limits these identities to second moments and
  does not identify Umegaki entropy from that single polynomial.
- The norm recipe around (O19) now explicitly assumes `D>=2`, `k>=1`,
  `L>=4k`, uses a balanced flat-spectrum traceless logical difference,
  and is **without** an extra reference. The odd-dimensional variant is
  correctly described by rank `D-1`. This avoids applying Singleton's
  nontrivial-code statement to rank-one codes or promoting ordinary
  hypercontractivity to a complete inequality.
- The lower bound on the logarithmic factor and its strict positivity
  reduce to `32>27`, as in A. Its scope is the stated norm chain, not every
  CV or entropy-sensitive hypercontractive method.
- The full compressed error span (O20) is exactly `M_D`; it does not yield
  a nontrivial center-based decomposition or a weighted extensive entropy
  inequality.

## 5. Effective tails, alternative converses and assistance gap

- The report distinguishes the exact full-singlet dyadic gain from
  `mathcal G_n`, whose input is only the two-half product space. The
  denominator in (O21) is correct, and its parameter supremum remains
  outside the accumulated sum.
- The abstract countermodel is identified as nonphysical. It proves that
  separate-scale worst-parameter summability is not logically necessary;
  it does not refute that stronger bound for the actual channel.
- Equations (O22)–(O24) use the actual shifted fusion child, divide the
  comparison cost by its parent length and keep one parameter along the
  whole path. The terminal-window formula (O23) matches C12.2. The report
  says that the sufficient implication is proved but that a physical
  certificate/potential satisfying it has not been constructed.
- The four computability/convergence statements retain the inherited
  finite-block algorithms and uniform parameter modulus as assumptions.
  The overview does not turn that equivalence into a capacity algorithm.
- The explicit two-way/one-way gap (O25) matches C's reconstructed
  BBPSSW+hashing calculation. Its compact interval is inside `(0,1/4)`,
  `1-4p<=1/2000` there, and `1/400-1/2000=1/500`.
  Applicability is restricted to hierarchies known to upper-bound
  two-way distillation, rather than every SDP-based method.

## 6. Final scope

The synthesis consistently states that the final tight rate and all-code
effective M remain open and that no new best capacity interval has been
obtained. It separates a proved obstruction to one proof template, a new
leakage certificate, exact operator dictionaries, and a weaker sufficient
tail interface from the still-missing physical global compensation.

No further mathematical correction is required for this frozen source.

## 7. Final scope clarification reviewed

The final revision adds an explicit paragraph immediately after (O7): the
constructed family is a conservative low-rate family, is not proved near
capacity-optimal, and is already paid by external local code baselines.
Accordingly the theorem does not rule out first screening out low-score
inputs with such baselines and then using a partition argument only on
the remaining high-score inputs. This is mathematically accurate and an
essential limitation on claims of progress toward the near-optimizer
converse. The revision changes no theorem or formula and strengthens the
report's scope accounting. **PASS remains valid** for the updated frozen
SHA256 above; the earlier overview hash is retired.
