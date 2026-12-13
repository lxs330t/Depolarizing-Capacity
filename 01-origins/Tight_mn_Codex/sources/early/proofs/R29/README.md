# tight m/n — Round 29 research checkpoint

Start with `REPORT.zh.md`. It contains the fixed physical model, the new balanced-filter mechanism, full proofs for the main claims, exact limitations, and the still-open route to a computable G_n tail.

## Main status

- Actual complete singlet input, all multiplicities, total nonidentity Pauli error probability 0<p<1/4.
- No final tight m/n, no new certified rate number, no effective G_n tail proved.
- New central construction: two balanced success branches preserve the original channel exactly; failure is O(epsilon²).
- For physical permutation involutions, failure is explicit symmetry deconvolution. A binary random-unitary output channel restores K, giving same-input comparison cost 2h2(1/(M²+1)), including any actual spectator. No Schur charge is needed for this family.
- Finite adaptive sign-branching / first-failure histories have dimension-free payment and record budgets. An iid subfamily has an exact shuffle-resolvent return channel and an O_p(log n), memory-dimension-free replacement bound for actual posterior scores.
- The missing theorem is a uniform constructive comparison/selection law relating net cross-boundary benefit to local credit. A guessed decay exponent, more small-n envelopes, or another stationary metric identity does not supply it.

## Files

- `REPORT.zh.md`: consolidated Chinese report, final strongest versions and careful scope.
- `COMMON.md`: initial shared research contract. Some generic C_k bounds were subsequently sharpened for covariant involutions; see the main report and later sections of agent notes.
- `agents/physical.md`: weighted lifts, balanced actual instrument, optimal observable geometry, CP domination and failure amplification.
- `agents/credit.md`: exact finite score improvements, same-direction steering/two-basis credit, binary entropy return, finite-history extension. Later §§15–16 sharpen earlier generic completion bounds.
- `agents/terminal.md`: certificate cancellation, spectator-stable completion, joint near-optimality, actual crossed boundary, resolvent and nonlinear posterior-score closure. Later §§14–16 contain the strongest covariant results.
- `agents/entropy.md`: finite and quadratic full-reference prices, support/rank barriers, crossed-context tensorization obstacle.
- `agents/audit.md`: independent analytic checks, state-weighted coercivity, scope qualifications and failure-degrader proof.
- `prerequisites/`: authoritative current readbacks of R27, R28, and the preceding focused exploration; not the entire historical archive.
- `verification/verify_round29.py`, `verification/results.json`: one model-point diagnostic of formulas and a depth-two returned tree. No capacity optimization, broad scans, envelope fits or interval certification.
- `KNOWN_GAPS.md`: exact continuation target and prohibited shortcuts.
- `SHA256SUMS.txt`: hashes of packaged files.

Run diagnostics with Python, NumPy and SciPy:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verification/verify_round29.py
```

Source reading and attribution are recorded in the main report and individual notes. Existing quantum BA, random-unitary entropy bounds, CP Radon–Nikodym and entropy singularity techniques are not claimed as new. Multi-agent agreement is not external peer review or formal proof certification.
