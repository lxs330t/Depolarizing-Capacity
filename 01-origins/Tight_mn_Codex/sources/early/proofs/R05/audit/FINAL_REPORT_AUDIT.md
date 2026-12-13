# Final Chinese report: independent mathematical audit

Verdict: PASS for theory, notation, units, and scope after the final source
corrections. There is no outstanding substantive mathematical objection.
This is not a proof of the original tight-capacity conjecture, and it is
not an independent visual-layout certification. The parent performed the
separate PDF visual check and controls the final rebuild.

## Material reviewed

The complete main source round5.tex and its included round5_remaining.tex
were read, together with the supporting theory notes, exact certificates,
the final comparison-optimality proof, and the parent's reproduction log.
The report's mathematical content was also checked against extracted PDF
text. Final source hashes are recorded in AUDIT_STATUS.json; the table of
contents was later limited to first-level headings without a mathematical
change.

## Accepted main statements

1. The operational target is Alice-to-Bob one-way LOCC with vanishing global
   error for the fixed physical depolarizing channel with total Pauli error
   1/5. The replacement parameter is 4/15 and the Bloch multiplier is 11/15.
2. The arbitrary-memory filtering bound and the conditional quadratic
   interpolation are valid. Frenkel's fourth-derivative formula is used for
   unnormalized matrices and allows nontraceless directions. Trace scalar
   terms cancel in the conditional application.
3. The conditional dephasing comparison is valid, including its nonzero
   baseline and evenness argument. Hybrid replacement works with correlated
   inputs because the conditional theorem allows arbitrary other outputs.
4. The final Q/C/E probabilities are exactly
   \[
   a_*=\frac{4826809}{13928125},\qquad
   c_*=\frac{3390140111}{9025425000},\qquad
   e_*=\frac{562601}{2025000}.
   \]
   Rank-one classical branches are self-complementary. Product-flag pairing
   yields the stated input-entropy coefficient.
5. The exact rational recurrence establishes the uniform theorem
   \[
   2I_c(\tau,K_4^{\otimes\ell})-S(\tau)
       \le-\frac{S(\tau)}{140},\qquad 1\le\ell\le59.
   \]
   The maximum is zero and exactly pure inputs maximize it. This concerns
   arbitrary states on the product of local four-qubit singlet spaces,
   including entanglement across logical blocks, rather than the complete
   236-qubit singlet space.
6. The 6-use physical-comparison result and the 25-use first entropic
   comparison remain correct baselines. They do not weaken or conflict
   with the final 59-use theorem.
7. The restricted capacity bound is
   \[
   Q(K_4)\le\frac{24810383}{361017000}.
   \]
   Dividing by four applies only to that restricted encoding strategy.
   It is not an improved unrestricted physical-channel capacity upper bound.
8. Weight-only flag-TV optimality is proved within the stated
   axis-dephasing/replacer comparison class. Its use-60 coefficient exceeding
   one half is a limit of that scalar certificate, not an activation theorem.
9. The sharpened near-pure ordinary coherent-information certificate and
   the independent SLD/signed-lift obstruction are correctly stated.
10. The complete BKM certificate uses the actual reference-retaining maps
    id_R tensor K4 and id_R tensor K4c. They are not a complementary pair
    on RA. Its exact rational and interval argument is sound, and the
    displayed decimal endpoints are strict outward bounds. Its finite
    relative-entropy and finite-ensemble consequences do not prove positive
    unassisted coherent information or capacity.

## Corrections checked in final source

- The constant-channel subscript and missing chi/quad TeX escapes are fixed.
- The Green-kernel expression explicitly uses bit units for E.
- Information-order replacement is distinguished from a physical
  postprocessing simulation. Its total comparison loss is not identified
  without proof with a single fixed-environment conditional mutual information.
- The filtering curvature receiver keeps only scalar outcome probabilities.
  The report gives an independent-memory example to rule out the proposed
  stronger replacement by reference-plus-outcome Fisher information.
- The window block length is L, and the physical capacity is R_*.

## Reproduction and remaining scope

All fifteen strict certificate scripts were independently rerun successfully
by this auditor. The parent additionally ran all fifteen in separate isolated
copies; the complete script list and hashes are preserved in the status JSON
and reproduction log.

The original strict physical capacity interval is unchanged:
\[
\frac7{187500000000}<Q(\mathcal D_{1/5})<0.09719.
\]
The uniform growing-full-kernel hypothesis H, the ordinary two-use zero
coherent-information statement, zero capacity of K4, and the unrestricted
tight physical rate remain open. The finite-window theorem is correctly
conditional on H with an explicit uniform constant. No part of the accepted
report turns the restricted finite plateau into an all-block converse.
