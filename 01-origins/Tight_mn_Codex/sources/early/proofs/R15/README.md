# Round 15: actual noise response, quantum memory, and nearoptimal windows

Final tight one-way noisy-EPR sup m/n remains OPEN. There is no claim of a new best literature capacity bound or of an effective physical fusion tail.

Read `report/OVERVIEW.zh.md` first, then `root/NEAROPTIMAL_RESPONSE_WINDOW.md`. Complete derivations and bibliography are in mechanism/, response/, intervention/, audit/, and root/. `CURRENT_RESULTS.json` records exact status and scope. `TARGET.md` preserves the initially neutral mechanism-oriented brief; the final focus was selected after literature and discriminating tests, rather than frozen in advance.

## Reproduce finite certificates

From the folder containing research_round15:

    python3 research_round15/verification/run_all.py

Five exact check scripts need only the Python standard library. The separately classified response diagnostic uses NumPy. Exact checks verify finite matrix identities, 18 true physical output characteristic blocks, and rational root/entropy intervals; they are not a certificate of all-n channel capacity optimization. Analytic universal statements are proved in the mathematical files.

Optional `audit/verify_exact.py` and `intervention/exact_four.py` use SymPy for a duplicate symbolic check/generation route; they are not needed for the standalone certificates. The exploratory NumPy/SymPy optimizer is retained only as research code, not a proof. Temporary vendored dependencies and exploration outputs are excluded from the package.

`verification/replay_results.json` distinguishes exact checks from floating diagnostics and retains the hashes of executed scripts. The C checker was replayed after its final added exact Hermiticity/cubic-spectrum checks. Mathematical and scope checks from independent branches are in `audit/FINAL_AUDIT.md`, the branch CROSS_AUDIT files, and `mechanism/AUDIT_AND_FREEZE.md`.

## Rebuild the report

    python3 research_round15/report/plot_response_band.py
    python3 research_round15/report/build_report.py

Rebuilding requires NumPy/Matplotlib for the optional scientific figure, fontTools, pandoc, XeLaTeX, and pdfinfo. The already generated figure and font subset are included, so an unchanged report does not require regenerating the figure. The included font subset covers the unchanged sources; extending Chinese text may require `--font /path/to/NotoSerifCJKsc-Regular.otf`. Its SIL font license is retained. Report generation uses native LaTeX mathematics for clarity; figures show only proved necessary bands, not an asserted actual capacity or code curve.

## Important premises and limits

- Original target p is total nonidentity Pauli probability, on any declared compact interval inside (0,1/4). No p=1/5 numerical criterion.
- Complete singlet A_n=M_(n,0); two-block domain A_n tensor A_n, not arbitrary A_(2n). Full reference and genuine whole complement always retained.
- Historical operational equality R(p)=sup m/n=D_to(rho_p)=Q(N_p)=lim a_n/n is explicitly inherited. This round does NOT re-prove that project-specific reduction. Standard coding/regularization theorems are external established inputs, with primary references.
- The all-input finite physical response theorem is independent of that inherited operational premise. The strongest nearoptimizer conclusions depend on it.
- I(R:E)=o(n) is zero leakage RATE, not trace-distance decoupling. Unknown nQ-a_n is not an effective error certificate.
- All-input memory/second-moment counterexamples are not counterexamples on true nearoptimizers. Some are certified asymptotically linearly suboptimal.
- The current-scope converse is explicit and applies to arbitrary inputs, but its scalar function already appears in recent stabilizer work and is not claimed best known.
- All priorities and novelty claims are withheld; independent reconstruction is distinguished from imported literature.

The original 9.30 paper's main Theorems1--6 were read this round. Its complete numerical threshold certificate and every supplemental bound were not re-proved. Earlier GBS/architecture files are background, not silently promoted to verified premises of this round.
