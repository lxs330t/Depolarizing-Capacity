# Final Chinese report: independent mathematical audit

Status: **PASS**. The complete final source `report/round6.tex` was read and
checked against the workstream proof notes and exact certificates. This is a
mathematical audit, distinct from the parent controller's rendered-PDF checks.
The latter are recorded in `report/pdf_qa.json`.

## Object and quantifier checks

- The report explicitly inherits the operation/normal-form equivalence and old
  rate endpoints; it does not present them as new proofs or rerun the old
  750-qubit construction.
- The one-way Alice-to-Bob model, complete 14-dimensional singlet input,
  restricted 4-dimensional input, and arbitrary 196-dimensional two-use input
  remain distinct throughout.
- Reference systems, cross-fusion coherences, Gram metrics, independent flags,
  and the genuine complementary channel are retained where required.
- The report states that the original tight rate, global hypothesis H, and
  complete K8 zero theorem remain open. Neither a finite positive raw gain nor
  one finite zero case is misidentified with a resolution of the all-block H.
- The exact AD-component SDP and its zero-gain consequence are conditional on
  feasible channel decompositions. No such feasible points are claimed.

## Mathematical checks

1. The complete Schur kernel, Choi coordinate/spectrum certificates, spin-factor
   entropy cancellation, high-spin EB decomposition, and correlation-order
   commutant proof agree with the frozen fusion notes.
2. The lazy-walk flags, exponential edge weight, objective error, moment, and
   Maxwell weak limit are correct. The Gaussian limit is a classical flag
   statement, with no quantum-channel or entropy-rate approximation inferred.
3. The dephasing negative-part integral, capped-density minimization, explicit
   frontier, cubic constant, and weighted aggregation are correct for arbitrary
   finite quantum memory. Physical sharpness at intermediate C is not claimed.
4. The conditional tensorization correction and rare-prior obstruction are
   valid. The pure-RMA three-Pauli observability bound correctly uses conditional
   entropy continuity in the qubit dimension; its final coefficient is
   8 t^2(1-t^2)/(729 ln 2). Its restriction to pure RMA is explicit.
5. The Singleton leakage theorem conditions on the complete rank-one classical
   record and averages disjoint subsets correctly. The l=60 entropy threshold,
   the strict 1/50000-bit bound, and the rank-at-most-d saturation implication
   have the stated scope. They do not resolve the small-entropy remainder.
6. The pure-boundary replacement minorization is stated for the full physical
   receiver channel, then transferred using reversible receiver equivalence.
   The complete input domain and joint two-use boundary radius are correct.
7. The spin-1 strict private-gap witness excludes antidegradability. The full
   same-ensemble branch compensation and T2 differences are certified finite
   examples only. Neither ordinary capacity positivity nor physical
   superactivation is inferred from the auxiliary erasure construction.
8. General self-complementary pairing, the g2 budget, physical enhancement,
   Choi two-output extension SDP, and the necessary theta1 > .0398 bound are
   correct. A failed budget would refute that enhancement route only.
9. For p=3/10 erasure, Ic=(1-2p)S for either one or two uses, with the appropriate
   respective input domain. The three-qutrit threshold-code witness has
   Ic=(71/125)log2(3) and T2=(17/125)log2(3)>0. The example is a method
   obstruction, not a counterexample for the physical singlet-channel H.

## Decimal, formula, and metadata checks

All interval endpoints in the branch table, full-channel private gap, T2 gap,
spin-1 witness, and maximally mixed input are outward endpoints of their strict
certificates. The true decimal prefixes for delta and w60,1 were corrected.
The malformed line-broken roman commands, the misleading local-support wording
in the correlation-order proof, and the full-versus-compressed replacement
output notation were corrected before final acceptance.

Primary-source title/author/range checks include the September-30 paper,
Frenkel, Grassl--Huber--Winter, Cleve--Gottesman--Lo, Bardet--Capel--Rouze,
Myhr--Lutkenhaus, Winter--Yang, Peccati--Pycke, and the quantum-channel
intertwiner references. Cubitt et al.'s published title was matched to the
Nature Communications record. In particular, Myhr--Lutkenhaus is used for the
general AD/two-output extension equivalence, not for a dimension-specific
spectral sufficiency assertion.

## Reproduction and final disposition

All 16 strict scripts were independently rerun in isolated copies; the two
final root additions received a second isolated execution after final review.
All current strict-script hashes match the audited records. The wording-only
update to the flag proof note has its final hash recorded in AUDIT_STATUS.json.
The parent independently reran all 16 scripts and completed the PDF QA.

There are **no remaining mandatory mathematical corrections** to the final
report. The unresolved research goals and conditional results are accurately
identified.
