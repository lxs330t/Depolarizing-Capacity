# Round 8 A delivery, frozen

## Files

- `TYPE_AND_SPECTRAL_WITNESSES.md`: exact coarse type pinching, legitimate Bob side-information interpretation, Gibbs witness pullback, typical-weight linear-degree cutoff, finite global spectral witnesses, and central-shell full-spectrum interface.
- `COMMON_PROJECTOR_POLYNOMIAL_CERTIFICATE.md`: physical-reference common-projection Gram, quadratic signed pencils, removal of square-root probabilities, rational weighted polynomial positive-part optimization, compactness, and finite entropy-grid connection.
- `certify_witness_grouping.py` / `witness_grouping_certificate.json`: passing strict rational finite checks, with explicit scope.

## Proved result inventory

1. For any error partition with input-independent probabilities, \(0\le\delta-\sum_tp_t\delta_t\le H(p)\). Applied to the two half-block weights: \(|F_n-\bar F_n|\le4H(\mathrm{Bin}(n,1/5))\).
2. A block-diagonal Gibbs witness pulls back with \(Z_\sigma(H)\le Z_{\mathcal P\sigma}(H)\), so normalized type witnesses remain actual-channel lower certificates.
3. An explicit \(O(\log L)\)-leakage reduction retains all compressed Pauli products of weight at most \(2L/5+2\sqrt{L\ln(L+1)}\), capped at \(L\). This is linear degree and exponential size.
4. For actual product noise, a constructive global spectral witness with at most \(\lceil2\log_2D\rceil+2\) projective outcomes and \(-I\preceq H\preceq2\log_2D\,I\) satisfies \(\delta-\log_2J-4\le W(H)\le\delta\), with \(J=\lceil\log_2D+L\log_2(15/2)\rceil+1\).
5. A generic low-environment-mass version applies directly to central exact-weight channels with \(O(\log n)\) error, avoiding an unjustified conditional spectral floor. This shows item 4 is an entropy-certification tool rather than already a special physical converse.
6. Every actual spectral pencil \(\Omega(P)-\gamma\sigma(P)\) is quadratic in a **single** physical code projection \(P\). An invertible weighted congruence makes its positive-part SDP have rational Pauli constraints and actual rational noise weights in the objective. Adding \(Y\preceq D15^L I\) changes no optimum and makes the fixed-block matrix-polynomial domain compact.

## What remains open

None of these statements bounds the worst-code central-shell full-spectrum test sum by legal local reoptimizations. The local-comparison or leakage bound with a Dini-summable all-block remainder is still unproved. The actual code geometry is retained exactly by item 6; its conversion into a uniform analytic certificate is the remaining issue.

The resulting research target should be the arbitrary-code central-shell full-spectrum inequality, using C's \(O(\sqrt n)+O(\log n)\) actual/central transport, not more low-order intuition.

## Independent audit

Agent D audited the spectral construction, supplied the sharper likelihood-ratio grouping, and approved the common-projector polynomial derivation. Root supplied the \(\Omega\preceq D^2\sigma\) improvement of the outcome count. A independently audited the Gibbs pullback and B's full-threshold entropy grid. No audit turns the open uniform inequality into a theorem.
