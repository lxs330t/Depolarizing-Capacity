# Round 26 continuation package

Read `REPORT.zh.md` first. It defines the model and gives the complete proofs.

**Not proved:** an effective vanishing bound on the actual optimized dyadic
tail `T_G`, a new numerical capacity interval, or the final tight `m/n`.

**Proved in the report:**

- An exact signed formula for arbitrary quantum-memory processing, including
  a depth-free telescoping identity when the channel and input system remain
  fixed. Its universal constants `-1` and `3` are sharp.
- A full-Choi complementary channel preserves the leading mutual information
  of a rare coherent qubit memory. The fixed-input-marginal quantum
  mutual-information contraction coefficient of that complement is `1`.
- A mixed globally optimal input cannot satisfy a lossless extension of its
  score bound to arbitrary quantum memories. The counterexample can be
  separable and has unchanged input and memory marginals.
- A finite, constructive BKM certificate of the same lifting obstruction,
  including support treatment and explicit parameter choices.
- An exact coupling of memory processing, the two true output boundaries,
  and conditional external local reoptimization. Its remaining estimate is
  explicitly identified as open.

There is no claim of publication priority for general entropy tools or for
matrix amplification. The all-block physical application and the scope of
the obstruction are proved directly, and related primary literature is
listed with applicability limits in the report.

## Reproduce

Python 3 with `numpy`, `scipy`, and `mpmath`:

```bash
python code/verify_boundary.py
python code/certify_qubit_entropy.py
```

The first output is a floating diagnostic of the actual complete four-spin
singlet channel and its coherent bath. It does not certify an optimized
value. The second output contains directed interval certificates for a
closed-form physical one-qubit example. It also certifies the positive
four-spin canonical lower benchmark at `p=1/100`; it does not identify that
canonical input with the global optimizer.

Serialized interval endpoints are rounded outwards to an exact rational
decimal grid and include their integer numerators and common denominator.

No environment flags are supplied for free, no low-order moment estimate is
used as a universal converse, and `p=1/5` is not a proof criterion.

The conditional tail-transfer formulas rely on the previously established
operational and fusion reductions, whose role is separately stated. The new
finite-dimensional theorems do not rely on an unproved capacity identity.
