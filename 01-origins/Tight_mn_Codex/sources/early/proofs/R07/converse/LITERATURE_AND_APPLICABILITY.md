# Primary literature reviewed for the complete-K_n converse round

The items below were searched and opened during Round 7.  They are tools
or limitations, not substitutes for a depolarizing all-code converse.
No source here is claimed to prove H.

| Primary source | Relevant theorem or method | Precise application / missing premise |
|---|---|---|
| C. Bény and O. Oreshkov, *General conditions for approximate quantum error correction and near-optimal recovery channels*, PRL 104,120501(2010), [arXiv:0907.5391v4](https://arxiv.org/html/0907.5391v4), Theorem 1 and Corollary 2 | Worst-case entanglement-fidelity recovery is dual to approximating the complement by a constant channel; approximate Knill--Laflamme operators | Organizes the exact compressed Pauli overlaps. Its worst-case channel distance does not directly lower-bound our von Neumann mutual information for every high-rank input at a rate-tight scale. |
| F. Dupuis, O. Fawzi, R. Renner, *Entropy accumulation*, CMP 379,867–913(2020), [arXiv:1607.01796v2](https://arxiv.org/html/1607.01796v2), main theorem, Sec.4 and Appendix C | Sequential quantum entropy bounds with conditional-memory optimization and Markov assumptions | Independent physical channel uses do not make an entangled preparation state iid or its conditioning memory negligible. Our exact memory difference is extensive on positive-rate optimizers. A valid application must retain it, or prove the required memory tradeoff. |
| F. Dupuis, O. Fawzi, *Entropy accumulation with improved second-order term*, [arXiv:1805.11652](https://arxiv.org/abs/1805.11652) | Better second-order terms, divergence-variance control | A square-root remainder in an accumulation theorem is not a proof of H: the single-step entropy tradeoff, memory model and all-code compatibility still have to be established. |
| D. Sutter, V. Scholz, A. Winter, R. Renner, *Approximate degradable quantum channels*, IEEE TIT 63,7832–7844(2017), [arXiv:1412.0980v3](https://arxiv.org/html/1412.0980v3) | SDP approximation to degrading maps and capacity upper bounds | Useful computable outer bounds, but a fixed approximation error need not vanish per physical qubit. More importantly, additive ordinary coherent information does not establish additivity of the mixed-sign T2 objective; the erasure counterexample proves that inference false. |
| M. Berta, D. Sutter, M. Walter, *Quantum Brascamp–Lieb Dualities*, CMP 401,1807–1830(2023), [arXiv:1909.02383](https://arxiv.org/abs/1909.02383), [publisher full text](https://link.springer.com/article/10.1007/s00220-023-04678-w), Theorem 2.1 | Equivalence between a class of quantum relative-entropy inequalities and matrix-exponential Young inequalities | Suggests operator certificates for entropy bounds. Our exact complete-singlet dictionary has mixed coefficients D_input+2D_environment−2D_receiver. The positive-coefficient theorem and Gaussian extremality examples do not automatically apply to this expression. |
| E. Carlen, E. Lieb, *Brascamp–Lieb inequalities for non-commutative integration*, [arXiv:0808.1060](https://arxiv.org/abs/0808.1060) | Noncommutative integration / entropy duality | Potential source of operator inequalities after identifying an actual suitable algebraic structure. It does not imply tensorization for an arbitrary difference of output entropies. |
| P. Brown, H. Fawzi, O. Fawzi, *Computing conditional entropies for quantum correlations*, Nature Communications12,575(2021), [arXiv:2007.12575v2](https://arxiv.org/abs/2007.12575) | Variational / Rényi methods and semidefinite relaxations for conditional-entropy optimization | Could provide finite-block upper certificates once channel-state consistency constraints are encoded. Increasing a finite relaxation level is not itself an all-block convergence modulus. |
| Y. Ouyang, C.-Y. Lai, *Linear programming bounds for quantum channels acting on quantum error-correcting codes*, [arXiv:2108.04434](https://arxiv.org/abs/2108.04434) | Kraus-adapted quantum enumerators and approximate-code feasibility LPs | Keeps actual noise and error degeneracy. To close the original problem, one must still pass from those enumerator constraints to the logarithmic spectra entering environmental mutual information. |
| E. Rains, *Quantum Weight Enumerators*, [arXiv:quant-ph/9612015](https://arxiv.org/abs/quant-ph/9612015) | Enumerator dualities and code constraints | Gives an established coding-theory language for the same full code projector; fixed low moments cannot be assumed to determine its environmental entropy. |
| M. Tomamichel, M. Berta, J. Renes, *Quantum coding with finite resources*, Nature Communications7,11419(2016), [publisher](https://www.nature.com/articles/ncomms11419) | Finite-resource one-shot achievability/converse and second-order coding analysis | Quantifies a finite code performance. An error term involving an unknown regularized capacity, or a single-copy achievability expansion, is not the effective upper approximation of that capacity sought here. |
| T. Cubitt, D. Elkouss, W. Matthews, M. Ozols, D. Pérez-García, S. Strelchuk, *Unbounded number of channel uses may be required to detect quantum capacity*, Nature Communications6,7739(2015), [arXiv:1408.5115](https://arxiv.org/abs/1408.5115) | Channels can require arbitrarily many uses before positive coherent information appears | A warning against a universal finite-block cutoff. It is not a counterexample to an explicit modulus for our one fixed depolarizing channel. |
| J. S. Kim, *General polygamy inequality of multi-party quantum entanglement*, [arXiv:1202.2184](https://arxiv.org/abs/1202.2184) | Entanglement-of-assistance polygamy | Motivates the local steering interface in the noiseless case. Replacing its entanglement roof by the noisy T2 roof requires a new theorem and is generically obstructed by our erasure family. |

Two recent search results purported to describe general strong converses
under arXiv IDs `2609.11771` and `2609.16608`.  The retrieved listings were
secondary sites and the primary arXiv pages could not be fetched.  They
are therefore **not used as verified sources or mathematical premises**.

## What was actually carried into proved results

The exact environment-to-erasure postprocessing and the memory/surplus
identity are derived directly from the actual Stinespring dilation, not
imported from a literature analogy.  The shifted Dini theorem is proved
directly from the previously certified fusion recursion.  The all-code
uniform-subspace spectral normal form is provided by the separate
normal-form agent, with its layered-entropy antecedent acknowledged in
that agent's note.  The high-dimensional erasure obstruction is checked
by explicit finite-field code construction.
