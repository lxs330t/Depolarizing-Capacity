# Round20 complete research record

Date: 2026-10-22. Scope: asymptotic one-way noisy-EPR rate, actual total-Pauli depolarizing noise, full physical singlet inputs, complete reference and environment.

Read report/OVERVIEW.zh.md first, then CURRENT_RESULTS.json. Full proofs are in selection/, kernel/, scale/, root/, and audit/. The PDF appends the proofs and literature transfer checks. Main actual G tail, physical buffered local-reoptimization inequality, analytic tight rate, and matching saturation remain OPEN. No new capacity interval is claimed.

Positive progress: summable-score soft local support repair; common-mean drift cancellation; fixed-conditioning positive response measures with sharp dimension-free mass and common-source joint/marginal measure order; actual positive-noise linear transport; and a common-bath chain correction that telescopes once. Exact full-singlet/full-reference counterexamples delimit changing-conditioning and approximate-stationarity shortcuts.

## Reproduce finite checks

Use Python3.10+ and install requirements.txt, then run:

    python3 research_round20/verification/run_all.py

The scripts distinguish exact Fraction/SymPy algebra from floating diagnostics. The derive scripts establish complete rational spectra/projectors before interval-log certification. The all-block proofs are analytic and are not replaced by finite checks.

In this workspace the runner can use already installed historical SymPy dependencies if they exist. They are not required by a fresh installation and are not bundled.

## Rebuild the PDF

Requires pandoc, XeLaTeX, xdvipdfmx, Python fontTools and the included font subset. Run:

    python3 research_round20/report/build_report.py

The font subset rebuilds the unchanged text. To add new CJK characters, pass --font /absolute/path/NotoSerifCJKsc-Regular.otf. Its license is retained.

## Evidence grades

- Proved: analytic full-quantifier theorem, plus independent audit.
- Exact finite certificate: rational matrices, polynomials, Sturm root intervals and rigorous log series.
- Diagnostic: floating matrix identities, quadrature and numerical reconstruction.
- Conditional: explicit tail theorem whose physical premise is unproved.
- Open: no proof or certified capacity claim.

The optional baseline/ folder in the delivery archive contains selected inherited interface/reduction sources. It is not a claim that every older project artifact has been rerun in this round.
