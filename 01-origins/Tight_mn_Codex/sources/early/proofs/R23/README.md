# Tight one-way rate — Round23

This archive contains the complete Round23 proofs, a Chinese integrated
overview, primary-source ledgers, independent mathematical audit notes,
and finite rerunnable diagnostics. **The actual effective G-tail and
final tight m/n remain OPEN. No new certified capacity interval is claimed.**

Start with `root/INTEGRATED_RESULTS.zh.md` or `report/round23.pdf`.
The PDF contains the Chinese overview followed by detailed mathematical
chapters A/B/C/D and the root class-randomization proof. The individual
agent literature records and JSON test results remain available here.

## New results and exact limitations

- An arbitrary low-information classical Pauli-error transcript pays
  both external branch regret and the full logical reveal price, at an
  explicit sublinear cost and without a tree-depth factor.
- A true matched-cut price is nonnegative and concave. Its PSD modular
  gradient has a depth-free root pullback sum along a genuinely composed
  efficient history tree. Its nonlinear Bregman remainder is an explicit
  sum of DPI deficits. Gradient payment does not bound joint curvature.
- The full singlet's averaged conjugacy-class shuffle has diamond distance
  bounded by sqrt(sum 1/f^Lambda)=O(1/n) from the complete twirl, retaining
  arbitrary quantum memory. The actual full-group Poisson walk has an
  explicit n log n mixing bound, giving O(1) endpoint-score error. These
  are endpoint theorems, not a bound on the initial root gain.
- Any error-controlled quantum-flag extension which makes the whole
  actual K_n degradable must carry a linear Holevo amount of information
  about the Pauli error, uniformly on any fixed positive compact noise
  interval. The explicit constant may be very small. The theorem does
  not classify arbitrary cross-error coherent extensions.
- Actual all-n and exact K4 obstructions specify why free branch
  reoptimization, a fixed Bob logarithm, or an unrestricted global binary
  cut cannot replace the missing signed curvature theorem.

The all-input outstanding criterion is C23.68/O23.26b, with local
deficits retained. The optimizer-face version C23.67 has an explicit
support restriction. Neither is proved here.

## Reproduce finite verification

From the ROOT of the extracted archive (the directory containing the
`research_round23` folder), run:

```bash
python research_round23/run_verification.py
```

Python packages needed for tests: NumPy and SymPy. Exact integer/rational
certificates and floating diagnostics are distinguished in their JSON
outputs. All-block statements are proved analytically; the diagnostics
do not certify a global input optimizer or a capacity.

The three inherited physical-channel Python helpers are included at their
original relative paths. Selected inherited proof chapters are included
to show proof ancestry. They are dependencies, not newly counted results.
Original third-party papers are linked and not copied into the archive.

## Rebuild the mathematical PDF

```bash
python research_round23/report/build_report.py
```

This requires pandoc, xelatex, xdvipdfmx, pdfinfo, and Python fontTools.
The included licensed Noto CJK subset can rebuild unchanged sources.
If adding new Chinese characters, supply a full Noto Serif CJK SC font
with `--font /absolute/path/NotoSerifCJKsc-Regular.otf`. Font licensing is
in `report/assets/LICENSE_NotoSerifCJK.txt`.

`report/BUILD_INPUTS.json` records source hashes. `VERIFICATION_SUMMARY.json`
records the current finite test results. `PACKAGE_MANIFEST.json` records
packaged byte hashes. `CURRENT_RESULTS.json` separates proved results,
inherited dependencies and open targets. No credentials or downloaded
third-party full texts are included.

