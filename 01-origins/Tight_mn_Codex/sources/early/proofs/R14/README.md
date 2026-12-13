# Tight sup m/n: Round 14 reproducible research package

Date: 2026-10-20. Direction: one-way Alice-to-Bob noisy-EPR rate. Noise parameter p is the TOTAL probability of a nonidentity Pauli error. No isolated p value is a final proof criterion.

**Main F, fixed-density physical compensation, an effective physical fusion tail, and the final tight rate remain OPEN.** This package does not contain a newly closed quantum-capacity formula or a new optimized final capacity bracket. PROVED, CONDITIONAL, and OPEN statements are separated throughout. No novelty or priority claim is made.

## Read first

- `report/round14.pdf`: complete readable report, with Chinese integration, explicit notation, detailed A/B/C proofs, independent final audit, and primary literature applicability checks.
- `report/OVERVIEW.zh.md`: short research synthesis and exact boundary of the progress.
- `root/GLOBAL_INTERFACE_AND_TAIL.md`: original-maximizer bridge and the actual conditional rate interface.
- `root/ENTROPY_DEFICIT_AND_NEXT_TARGET.md`: exact Pauli entropy-deficit identity, the actual Omega baseline, and necessary entropy window for original nearoptimizers.
- `CURRENT_RESULTS.json`: machine-readable claim and open-problem ledger.
- `RESUME.md`: precise continuation target and failure modes to avoid.

The report includes all main mathematical proofs. Additional independent reconstructions are preserved in `audit/PROOFS.md`, `audit/SECOND_PASS_AUDIT.md`, and `audit/FINAL_AUDIT.md`. Local STATUS files state scope and qualifications. Full original-article and historical operational reductions were not all re-proved this round; the inherited Round13 archive is retained byte-for-byte under `inherited/`.

## What is proved

1. Full-reference random-unitary comparison by entropy of the coupled error difference, stable under an arbitrary tensor spectator; its regularized-capacity consequence compares potentially unknown capacities.
2. Actual fixed-weight Pauli-shell score transport and an effective common-input selection cost. Central-shell optimized gap conversion costs at most 16 sqrt(n) log2(3n), with an explicit actual-fusion tail.
3. A controlled Gaussian conversion of the CLASSICAL total error count, preserving every actual quantum shell kernel. Its optimized-gap error is at most 28 log2(3n), and its conversion tail is O(log(N)/N). This is not a bosonic Gaussian channel approximation.
4. A universal finite canonical-purification local-candidate construction, exact signed score residual with matched selection bonuses, and effective buffered implementation. PERFORMANCE of that list on all original maximizers is OPEN.
5. Sharp actual singlet-subsystem reference leakage, all-length one-error comparisons, and quantitative NPT/PPT-distance obstructions for actual fixed-density shell complements.
6. Exact actual Omega baseline asymptotics and an asymptotic necessary entropy-deficit window, using the explicitly inherited rate limit and standard coherent-information achievability. This provides no new effective block threshold.
7. Extensive gaps for one precisely defined Bob-reference entropy relaxation, and for one direct antidegradable-anchor mechanism. These are scoped route obstructions, not impossibility theorems for every entropy method or for F.

## Replay exact certificates

From the package's parent directory:

```bash
python3 research_round14/verification/run_all.py
```

Four scripts use only Python standard-library integer/Fraction or Gaussian-rational arithmetic. They check actual finite physical projectors/compressions, spin-sector probabilities and partial-transpose witnesses, Fourier columns, Catalan induction constants, formal full-reference entropy identities, matched bonuses and exact filtering constants. These are finite/symbolic certificates. The all-n,p theorems rely on the analytic proofs, and no script optimizes the unknown capacity.

Optional explicitly noncertifying numerical diagnostics:

```bash
python3 research_round14/verification/run_all.py --diagnostics
```

Those also need NumPy/SciPy. A finite actual K4 check and identity-channel candidate search are diagnostics only. Passing does not prove original-maximizer coverage, all-parameter inequalities, or the final rate.

## Rebuild the report

Requires Python `fontTools`, pandoc, XeLaTeX with standard Latin Modern fonts, and Poppler `pdfinfo`. The included Noto Serif CJK SC font subset and license suffice for unchanged sources. To add previously unused CJK characters, provide a full compatible font via `--font`.

```bash
python3 research_round14/report/build_report.py
```

The source files are authoritative; the builder normalizes purely typographic display tags, dash characters and Latin extended glyph rendering without changing mathematical statements. The final PDF was checked for LaTeX warnings and visually inspected. The font license is retained in `report/assets/`.

## Integrity and archive replay

`MANIFEST_SHA256.json` lists package members and their SHA256 hashes. The manifest itself is the sole member not self-hashed. The included Round13 archive is expected to have SHA256:

`ce1fc8c45e9c1fc62322ac6de3ef1fdc8d11281d2b6d6855480dcba6d02a94a3`

```bash
python3 research_round14/verification/verify_package.py /absolute/path/to/Tight_Rate_Round14_Transport_Compensation_20261020.zip --replay
```

This verifies bytes before extracting into an isolated temporary directory and replaying the four exact scripts. It does not recursively execute historical code. Archive replay results and the original six-check replay are recorded under `verification/`. Replay scripts regenerate their declared output JSON; timing fields can differ, so integrity verification is intentionally performed before replay.

External papers are linked in the literature notes rather than redistributed. Internal multi-agent agreement and certificate success do not substitute for the open signed physical compensation theorem.
