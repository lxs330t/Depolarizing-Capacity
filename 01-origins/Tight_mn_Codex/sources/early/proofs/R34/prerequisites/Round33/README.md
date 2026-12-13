# Round33 research handoff

Read REPORT.zh.md first, then KNOWN_GAPS.md. The target is the original one-way tight m/n rate. The target is NOT solved.

- agents/boundary.md: actual hybrid quantum-memory universality and pointwise no-go.
- agents/certificates.md: canonical EOF certificates, all-degradable extension fixed-Choi reduction, private/symmetric-side-channel boundaries.
- agents/prices.md: same-input h+t prices, weighted bath, recovery lowerprice and strict finite-n gap.
- agents/composition.md: all-m bath-splitting ledger, squashed entanglement, actual Q2 certificate obstruction.
- agents/audit.md: independent audits, exact constants, method-scope checks.
- root/irreversibility.md: independently derived Pauli-projector, teleportation simulation and all-n Q2 method no-go, including collective canonical/EC.
- prerequisites/Round32.md and Round31.md plus their source directories: inherited fusion and uniform conversion proofs.
- verification/verify_round33_exact.py: exact standard-library rational/Pauli algebra; run python verification/verify_round33_exact.py from this directory.
- STATUS.json and SHA256SUMS.txt: final scope and file integrity.

COMMON.md was the initial research contract; final reports supersede research expectations. Each report distinguishes literature theorems, self-contained project derivations, unproved candidates, and method-class counterexamples. Fixed p arbitrary in (0,1/4); no p=1/5 criterion and no numerical optimization scan.

For continuation, study the actual fixed-Choi bath-allocation CP constraint (REPORT §6) and the same-input h+t or cumulative negative-payment mechanism (§7/§4), with a certificate that respects the original one-way task. Do not try to make Q2-valid upper certificates tight in the excluded high-noise interval.
