# Round 3 coding, saturation, and memory-reduction results

The target is one-way LOCC distillation of depolarizing Choi states, or
equivalently unassisted quantum capacity, at total Pauli error \(q=1/5\)
and Bloch multiplier \(11/15\). This work does **not** alter the previous
certified numerical interval

\[
7/187500000000<Q(\mathcal D_{1/5})<0.09719.
\]

The advances here are structural and include exact method-family
obstructions and a strictly certified four-qubit channel kernel.

| Result | Status | Proof / certificate |
|---|---|---|
| All-input pointwise increment with uniformly \(o(n)\) telescoping correction has best constant exactly one physical qubit/use | proved, independently cross-checked | `EXACT_TYPE_PURIFIER_OBSTRUCTION.md`, `certify_purifier_obstruction.py` |
| Using only an extensive scalar input-entropy correction cannot produce an upper bound below \((2-H_4)/(2+H_4)>0.3162568\) | proved for the stated template and terminal use | same proof note, rational entropy check in `certify_schur_tests.py` |
| Exact input-entropy window excludes almost-maximally mixed full Schur multiplicities as positive-rate inputs | proved all block lengths | `SCHUR_CODING_TESTS.md` |
| Collective SU(2) twirl plus one-sector selection loses only \(O(\log n)\) coherent bits, while retaining arbitrary multiplicity states | proved and shared with operator/root agents | same note |
| Permutation twirl can decrease coherent information; explicit two-qubit and four-qubit singlet examples | exact rational spectra and entropy certification | `certify_schur_tests.py` |
| Previous certified CV code has an explicitly defined global Schur-sector family with rate \(>37/10^{12}\) | proved conditional on previous M=750 certificate; not a new global lower bound | same note and certificate |
| Four-qubit spin-zero compressed channel has exact Pauli / noisy-trine / scalar instrument dictionary | exact matrix-element verification | `K4_NONANTIDEGRADABLE.md`, `certify_k4_instrument.py` |
| That four-qubit channel is not antidegradable | exact rational dual witness; independently fresh-verified | `certify_k4_nonantidegradable.py`, `k4_nonantidegradable_witness.json` |
| Its one-shot coherent-information maximum equals zero | **not proved**; numerical search found only pure-state value zero | `scan_k4_ic.py`, `k4_Ic_scan.json` |

## One command for the four small independent certificates

Run each command from the archive/workspace root. They use Python's
standard library only and trust neither an optimizer nor a floating
eigensolver.

```
python research_round3/codes/certify_purifier_obstruction.py
python research_round3/codes/certify_schur_tests.py
python research_round3/codes/certify_k4_instrument.py
python research_round3/codes/certify_k4_nonantidegradable.py
```

Discovery-only files are `explore_singlet.py`, `search_k4_antidegradable.py`,
`search_k4_dual.py`, `scan_k4_ic.py`, and their NumPy/JSON outputs. They
are not needed to verify the frozen conclusions. In particular the
negative numerical antidegradability margin is not the proof of
nonantidegradability: the proof is the independent rational dual
certificate.

## Consequence for the next main proposition

The useful memory correction must retain more than a scalar input-entropy
budget. The exact total-spin-zero multiplicity reduction preserves the
capacity rate, but does not justify replacing the multiplicity state by
its maximally mixed value or by finitely many classical sector weights.
Already the first nontrivial kernel, at four physical qubits, is not
antidegradable. A global converse needs a stable matrix inequality for
these multiplicity kernels and their fusion/reduction, together with
control of nonuniform, correlated code subspaces.

The root/operator thread develops the stronger exact total-spin-zero
capacity formula; that theorem is compatible with every coding test here.
