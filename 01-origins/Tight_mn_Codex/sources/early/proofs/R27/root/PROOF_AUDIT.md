# Proof audit and limitations

This is a root-agent mathematical audit, not an independent-agent review or
formal proof-assistant certificate.

1. **References:** The old marginal input has purifier RT; the constructed
   completed input has purifier R. Their difference is explicitly paid by
   log(dim T), and R:T independence is verified in the construction. They are
   different legal comparison tasks, not a free reference replacement.
2. **Physical noise:** The removed-sites bath operation is on the true local
   Stinespring environment. All remaining and all appended physical spins
   receive the true noise. A noiseless C is introduced only for an upper
   bound via Bob data processing.
3. **Polar normalization:** M_j^{-1/2} acts on supp M_j. The physical filter
   sqrt(D_j) acts on C, and the normalized embedding is isometric on the
   entire branch input face. Therefore branch optimization is covered.
4. **Representation:** The remaining spins have s <= min(k,n-k)/2, retain
   every multiplicity, and may retain arbitrary spin coherences before an
   explicitly paid twirl. No maximally mixed full-singlet assumption occurs.
5. **Entropy coefficients:** Noiseless-site deletion costs at most 3k.
   Carrier twirling costs 3[H(v)+2 average log(2s+1)]. Direct-sum
   recombination costs at most H(v). Actual singlet completion costs at
   most average log(2s+1). Total: 3k+4H(v)+7 average log(2s+1).
6. **Joint payment:** First prove u_j <= a_n+C_k for every branch input;
   then combine branch regret and actual price before bounding. No
   branch is assumed near-optimal merely because the root is.
7. **Scope of novelty:** Price alone has an elementary O(k) dimension bound.
   The additional content is the external-reoptimization budget and its
   explicit legal-singlet comparisons. The existing matched-price identity,
   concavity and product-gradient facts are attributed to Round 23.
8. **Histories:** Union-of-sites charging applies to a single actual bath
   experiment. It does not merge independent optimizers or changed-block
   experiments across scales. Variable-support full-leakage prices retain
   the information of the support label.
9. **Residual:** The remaining curvature in (27.45) is retained with all
   signs and local branch deficits. No decay rate or sufficiently effective
   low-cost cut has been proved for it.
10. **Verification:** The code checks actual K4/K6 carrier completions,
    coherent cuts, and two-copy product-cut curvature decompositions. All
    numerical outputs are floating diagnostics; the all-n proof is analytic.

No original capacity interval, new optimized G_n value, or effective
vanishing full tail is claimed in this package.
