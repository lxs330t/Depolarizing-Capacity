# Tight one-way rate — Round22 research package

Date: 2026-10-22. **Actual effective G-tail and final tight rate: OPEN.**

Read `report/OVERVIEW.zh.md` first for the Chinese mathematical synthesis,
then the four `PROOFS.md` chapters and root chapters. The PDF includes the
full derivations and selected independent audits. `TARGET.md` freezes the
actual physical model and the inherited reduction.

The key positive results are the actual support-birth entropy kernel,
the shorted-Choi/triangular dictionary, a common joint/external-local
boundary with explicit representation error, binary central-future
recovery, and the quantitative conditional stability-to-tail theorem.
The actual counterexamples identify why naive rare-probability, graph,
root-divergence, absolute-subset and inverse-normalization shortcuts fail.

Run all included finite certificates from the package parent:

```bash
python research_round22/verification/run_all.py
```

Dependencies: Python3, numpy, scipy, sympy, mpmath. The included
`research_round21/root/actual_k4.py` and
`research_round21/kernel/module_entropies.py` are compatibility dependencies
of the current actual-channel scripts; keep their paths.

PDF rebuild requires pandoc, XeLaTeX, xdvipdfmx, pdfinfo and fontTools:

```bash
python research_round22/report/build_report.py
```

The included CJK font subset suffices for unchanged text; extending the
report may require `--font /absolute/path/NotoSerifCJKsc-Regular.otf`.
The font license is preserved. `verification` distinguishes exact rational
certificates from floating diagnostics and visual PDF QA.

All derivation/code sources, citations and hypothesis audits are included.
Primary papers are linked in the source index rather than redistributed.
The report does not claim that the literature already proves the missing
physical inequality.
Selected earlier chapters in `inherited` are explicitly inherited, not
new Round22 results. No single tested noise probability establishes an
all-parameter bound.
