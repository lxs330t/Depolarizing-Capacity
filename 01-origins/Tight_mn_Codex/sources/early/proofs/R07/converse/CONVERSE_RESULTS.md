# Converse agent: frozen Round 7 deliverables

## Proved, actual channel

1. A fixed CPTP postprocessing of the actual complement is the
   probability-`4/15` perfect-copy erasure channel.  The construction
   preserves arbitrary reference and quantum conditioning memory.
2. Along one fixed purified input and honest physical hybrid sequence,
   `delta=beta(2S-M)+Z`, `Z>=0`, and hence
   `T2=-S/15+(8/15)M-2Z` exactly.  Positive-score inputs obey
   `M>=(15T2+S)/8>=2T2`; the physical-prefix correction therefore cannot
   universally be discarded as sublinear at positive rate.
3. The same local surplus is `zeta_i=I(R:X_i|M_i B_i)` for the actual
   identity/replacement mixture, with physical memory
   `M_i=B_<i A_>i`.  It is a quantum conditional-information convexity
   gap, not an assumed Markov term.
4. The exact two-block rewrite is
   `Gamma=I(A:C)/15+(8/15)Delta M-2Delta Z`, with the correct distinct
   purifiers for the joint input and its local marginals.
5. Complete singlet permutation irreducibility and fixed reference
   support give the exact mixed-sign relative-entropy identity (25).
   H is approximate tensorization of its optimized constant.

## Proved reductions / conditional closure

6. The shifted Dini theorem closes actual fusion length overheads for
   every explicit monotone remainder with the stated effective tail.
   It supplies explicit finite-window errors for `Cn^alpha`, `alpha<1`,
   and `Cn/log^p(n+1)`, `p>1`.  It uses no unproved singlet length
   Lipschitz property.
7. The separate exact flat-code normal form adds at most
   `2log_2(n+1)` to the two-block remainder, which stays summable in
   that shifted theorem.  The spectral problem is therefore separated
   from the remaining all-code geometry problem.
8. A steering-based local comparison interface uses genuine local
   states, automatically cancels pure and product input obstructions,
   and is sufficient (not necessary) for H if its stated all-code
   residual bound can be proved.

## Strict obstacles, with scope

9. The generic odd-dimensional erasure family has a flat-code steering
   residual linear in `log input dimension`; no generic entropy-only
   theorem establishes the desired sublinear interface.  This is not
   an actual-depolarizing H counterexample.
10. Conditional mutual information through the actual one-qubit
    depolarizer does not obey the unconditional-looking `eta^2`
    contraction for arbitrary quantum memory.  A biased-GHZ family
    has limiting ratio `121/195>121/225`; a flagged Pauli twirl also
    enforces one-site privacy without changing the ratio.  No claim
    is made that this particular state is an actual singlet-prefix
    hybrid.

## Not proved

No actual-channel all-code inequality linking the extensive memory
gain to the coherent surplus was proved.  H, its weaker effective
actual-channel substitutes, a direct matching converse, and the final
tight rate remain open.  Capacity endpoints are unchanged.

## Frozen files

- `ACTUAL_CHANNEL_MEMORY_AND_ENTROPY_DICTIONARY.md`: full actual-channel
  dilation, CMI proof, exact relative-entropy dictionary, and local
  contraction obstruction.
- `SHIFTED_DINI_AND_LOCAL_REOPTIMIZATION.md`: full shifted recursion
  proof, explicit summable envelopes, flat-code interface and legal
  local comparisons.
- `LITERATURE_AND_APPLICABILITY.md`: primary literature and precise
  applicability boundaries.
- `certify_actual_complement_memory.py`: exact SymPy matrix/radical
  proof checks; rerun with the available runtime package path.
- `actual_complement_memory_certificate.json`: its PASS certificate.
- `certify_shifted_dini_and_erasure.py`: standard-library integer and
  Fraction checks, including the exact erasure secret-sharing family.
- `shifted_dini_and_erasure_certificate.json`: PASS, 10,835 checks.

The independent adversarial agent reviewed both mathematical notes and
the new Bob-side / rare-prior extension and reported no mathematical
error.  Root's report mathematical chain was also read by this agent;
no error was found in its stated scope, quantifiers, purifier handling,
shifted Dini theorem, or CV reference-continuity interface.
