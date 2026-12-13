# A independent submission: what first carries quantum information?

Submitted before reading response/ proposals. No tight-rate claim.

## Mechanism E: interference between indistinguishable physical error branches

For the canonical physical Pauli Stinespring W=sum_P sqrt(w_P) P V tensor |P>, every diagonal environment branch equals w_P rho_R. Thus dephasing the canonical error label gives rho_R tensor diag(w), whereas the full state can carry extensive I(R:E). The candidate causal structure is not classical error-label information but off-diagonal compressed overlaps V^dagger Q^dagger P V weighted by the real w. This explains why revealing a classical Pauli label and learning logical information are different tasks, and why a flag/dephasing changes resource accounting. It does not distinguish singlet from a general random-isometry channel.

Prediction E1: a mechanism retaining only the physical classical label loses all reference information even where full leakage is extensive. Prediction E2: equal physical noise law and input spectrum need not yield equal leakage if lawful logical rotations change compressed overlap geometry. Falsifier of a stronger closure: two lawful mixed isospectral inputs with matched proposed coarse moments but differing actual responses, amplified by product singlet embeddings. A proof must use complete reference, not only an environment marginal.

## Mechanism S: fusion multiplicities, not a classical total-spin history

On a k-site subset of a global singlet, SU(2) invariance forces the joint reference/subset state to be direct-sum of maximally mixed SU(2) carriers tensored with states on R and the multiplicity spaces M_(k,j). For k=1 there is one carrier and no multiplicity, so all reference information is absent. For k=2 all multiplicities are one: only a classical j=0/1 branch can correlate with R. For k=3 the j=1/2 multiplicity is two, permitting genuine reference entanglement. This predicts a sharp qualitative change at three physical environment fragments under the actual iid complement.

Proposed discriminatory prediction, to prove before using: R:E_S is separable for all legal singlet inputs when |S|<=2, but for |S|=3 there are legal inputs with NPT R:E_S for every p>0. The mechanism is retained quantum multiplicity, not simply a count of errors or total-spin sectors.

Potential physical bridge: write N_p=(1-r)id+r T with r=4p/3 and T completely depolarizing. A legitimate measurement of a sufficiently large complement dilation can herald a branch of probability r which contains the original physical qubit perfectly. Its outcome is independent of the input, and the entire measurement environment must be retained. For three sites this could transfer a multiplicity-entangled state to the environment with a rigorous r^3 negativity witness. This is an actual processing lower bound on leakage, not free erasure of coherence or a new channel.

Failure boundaries: fixed small subsets alone cannot give extensive capacity converse; heralding every k-site carrier has exponentially small r^k weight. NPT does not prove positive complement capacity, an optimized gap, or failure on original nearmaximizers. A classical total-spin sufficient statistic is predicted to fail exactly when nontrivial multiplicity correlations must be represented, but an inequality uniform over arbitrary quantum memory may still close.

## Comparison and criterion

E and S are compatible exact representations but compete as economical predictive descriptions. E organizes error-pair phases; S predicts which physical subset first admits nonclassical reference correlations and how a lawful intervention can reveal them. The actual first-onset test should select whether a classical reduction is even structurally adequate, without prescribing CMI, finite memory or a specific converse residual.

Primary literature searches started in quantum privacy/error correction, quantum secret sharing, no-hiding and reference-frame/superselection theory. Full applicable sources and exact scope will be recorded in LITERATURE.md before final claims; search snippets are not premises.
