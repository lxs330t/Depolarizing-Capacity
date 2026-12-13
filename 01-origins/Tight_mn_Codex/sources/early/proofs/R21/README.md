# Round21: actual gain-tail research

Read `report/OVERVIEW.zh.md` first, then `report/round21.pdf` for all proofs.

**The fixed-positive-noise actual G_n effective tail and final tight rate remain OPEN.**
The report distinguishes all-block analytic theorems, inherited reductions,
known literature applications, exact finite certificates, floating diagnostics,
and comparison models that are not the actual Pauli channel.

The four research branches are selection (A), kernel (B), scale (C), and audit(D).
Root contains independent full-reference physical implementations and proofs.
Literature ledgers record primary-source locations and limits of applicability.

To replay the finite checks after installing requirements.txt:

    python3 research_round21/verification/run_all.py

This runs thirteen scripts. The analytic all-block theorems are proved in the
chapters; finite tests are not a substitute for those proofs or the open converse.

To rebuild the PDF, also install pandoc and XeLaTeX:

    python3 research_round21/report/build_report.py

The included licensed Noto font subset rebuilds the unchanged sources.
For new Chinese characters pass --font /path/to/full/NotoSerifCJKsc-Regular.otf.

To rerender the report for visual review:

    python3 research_round21/verification/review_pdf.py

That script intentionally resets visual_review to PENDING. A final visual check
is required before packaging. Selected baseline files in the delivery archive
are inherited interfaces, not a claim that every prior project proof was rerun.
