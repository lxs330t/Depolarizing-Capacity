# Entropy workstream: frozen status

## Rigorous conclusions

1. **Zero-leakage axis theorem.** Every reliable rate-r original-channel code has normalized parent slack coordinates (A_n/n,Z_n/n)→(u−r,0). The closed attainable zero axis is exactly [u−Q(N),u]×{0}. The proof includes an explicit Winter conditional-entropy error and has been independently audited. File: `zero_leakage_axis.md`.
2. **No circular tradeoff claims.** The hinge f_R(a)=(u−R−a)_+ is equivalent to Q(N)≤R. Any uniform o(1) remainder in an all-input/all-block tradeoff can be removed by repeating one fixed block. Therefore such a remainder cannot rescue a false finite-block assertion. Same file.
3. **A finite all-reference certificate bridge.** A Hermiticity-preserving signed observable lift with exact reconstruction and a CP outer variance defect implies complete relative-entropy ordering, all-block coherent-information comparison, and a single-letter upper bound from an independently single-letter parent. The fixed-parent feasibility test is a small SDP. Self-comparison H≽H^c yields additivity and concavity without physical degradability. File: `complete_operator_comparison.md`.
4. **Exact nonpositive-lift test case.** At eta=11/15, erasure transmission 121/185 completely dominates D_eta through a nonpositive lift. Exact Fraction arithmetic proves its Choi defect has rank four and spectrum {0,2/15}. This yields only the weak bound 57/185≈.308108; it does NOT improve .10698. Files: `certify_erasure_signed_comparison.py`, `erasure_signed_certificate.json`. Fresh independent audit passed.
5. **Minimal single-copy/pure-reference obstruction.** Complete Z-dephasing dominates D_.2 on mutual information for every single-use pure reference input because C1(D_.2)=0, but it has zero quantum capacity while D_.2 has positive capacity. A mixed cq reference encoding |±> already violates the required order. Thus single-use pure-reference comparison is insufficient; the reference-complete CP test is material.

## Joint results reviewed with the audit agent

`research_round2/audit/finite_markov_strictness.md` proves that each mixed finite-block input has strictly positive leakage for every exact-degradable physical receiver parent, with an explicit but exponentially weak bound. The qualitative claim also extends to all physical parents with nonnegative coherent information on every input. This is consistent with, and sharpens the interpretation of, the nontrivial asymptotic zero axis above.

## Numerical candidates, not certified results

- Exact-degradable F2 parents with source q>.2 were tested under the larger signed-lift comparison to D_.2; no improved feasible parent found in the finite grid.
- F2 physical receiver parents tested under signed self-comparison H≽H^c show a small possible enlargement: at x=.5218,y≈.7627743555, cost≈.119854558 and numerical PSD feasibility. These candidates are not interval/exact certified and are weaker than .10698. Physical nondegradability is not proven by a positive optimizer residual.
- Scripts `search_signed_parent.py`, `signed_degradability.py`, `check_physical_degrader.py` and JSON outputs are exploratory. They are not used to set a rigorous capacity interval.

## Material limitation

This workstream did not establish a new all-block tradeoff improving the previous capacity upper bound, nor a sharp boundary matching a code. The main progress is a rigorous diagnosis of the actual asymptotic target and a finite operator certificate class that can be searched without hiding the unknown capacity in a definition. If a signed self-comparison parent remains a physical receiver extension, it still obeys the private-capacity floor. Only direct information comparison without a physical parent map potentially changes that limitation; no such low-cost witness was certified here.

## Third-party local reading copies

The four arXiv HTML files in this folder are temporary reading copies. Exclude them from a user-facing research ZIP; retain the primary-source URLs in the proof note instead.

6. **Leakage concavity and private-information identity.** For every physical parent (degradable or not), Z(rho)=S(F|B)+S(F|E) is concave, and its ensemble concavity gap equals I(U:F|B)+I(U:F|E), exactly the private-information loss on discarding F. The F2 covariance gives 0≤Z_n≤n[u−1+H4(.2)], with maximally mixed input saturating the upper endpoint. This is a structural identity, not a new capacity converse. Full proof: `zero_leakage_axis.md`, final section.
