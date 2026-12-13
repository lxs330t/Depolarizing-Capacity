# Round 25 reproduction package

This package contains the integrated Chinese report, complete derivations,
source/hypothesis ledgers, and executable checks. The actual effective G_n
tail and the final tight operational rate remain OPEN.

The main Markdown is self-contained for this round's finite-dimensional
theorems and contains all proof appendices. Its operational rate equality,
fusion tail and constant-cost length reduction are explicitly inherited
dependencies, not reproved by these scripts.

Run from this package's top directory, using Python 3.10+ with NumPy,
SciPy and SymPy:

```bash
python research_round25/path/verify_path.py
python research_round25/kernel/derive_k4_gram.py
python research_round25/regret/verify.py
python research_round25/audit/verify_audit.py
python research_round25/root/verify_hs_sharp.py
```

The three small files in research_round21/ and research_round22/ are
included because the independent physical audit imports their direct
four-spin implementations. No previous project checkout is needed to run
these checks. The source-literature ledgers sometimes cite prior project
proofs as inherited context; external papers are available through their
primary links and are not bundled as full texts.

Verification categories:

* `kernel/derive_k4_gram.py`: exact rational/sqrt(3) Gram and SDP polynomial
  certificates on the entire stated noise interval; exact chirality weight.
* `root/verify_hs_sharp.py`: exact integer/rational six-spin witness,
  spin-zero support, trace and Pauli-weight identities. This supplements
  the analytic all-n optimal HS theorem; it is not a capacity computation.
* `audit/verify_audit.py`: exact rational bounds for the explicit full-rank
  curvature witnesses, plus separately labelled floating matrix checks.
* `path/verify_path.py`: exact symbolic cutoff/Schmidt identities plus
  separately labelled floating noncommuting integral checks.
* `regret/verify.py`: exact integer constants plus separately labelled
  floating ensemble, Gibbs and symmetry checks.

Floating residuals are diagnostics, not interval-arithmetic proofs or
certificates of global optimization over inputs. No script claims a new
capacity interval or proves the still-open deficit-paid finite band.

`root/STATUS.json` is the integrated status ledger. Each role also has its
own `STATUS.json`, `PROOFS.md`, literature ledger and certificate output.
The SHA-256 manifest records the delivered bytes before archiving.
