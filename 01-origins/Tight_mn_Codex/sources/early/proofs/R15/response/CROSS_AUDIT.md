# B independent cross-check record

2026-10-20. Same-model agreement is not a proof; this record identifies the equations and independently reconstructed reasons.

## C: actual physical orientation intervention

Read exact_four.py, verify_exact_four.py, certify_four_entropy.py and their retained outputs. Independently executed the two standard-library checkers. Both PASS:18 actual-channel characteristic blocks over Q(sqrt3,i) reconstructed, actual ordinary Pauli enumerators checked, rational Sturm/log-series entropy intervals checked. The exact Pauli action on the R-qubit-plus-four-spin state preserves the reference and applies noise only to the four physical bits. SU2 Mz=0 compression uses J_-J_+=J² on that sector; spin-J carrier multiplicities2J+1 restore the full spectra.

The crucial pair is x/z, NOT y/z. x/z have the same ordinary input enumerators A=[1,0,3,0,6] and the same input eigenvalues3/4,1/4. Thus both complete Bob and full-reference RB purity curves agree at ALL p, by the independent formulas

    Tr B_p² =2^-n sum_k A_k (1-4p/3)^(2k),
    Tr (RB_p)²=sum_k A_k (1-p2)^(n-k)(p2/3)^k,
    p2=2p-4p²/3.

The second identity follows by expanding RB as a mixture of pure Pauli branches, whose squared overlap is|Tr(tau P†Q)|², then convolving the two actual Pauli error laws. Equal quadratic curves do not imply equal vonNeumann entropy; the certified positive x-minus-z tilted-score difference lies strictly between0.000717782879 and0.000717782880 atp=1/16. Product-singlet repetition amplifies this discrepancy linearly while preserving all stated quadratic data. It does not certify either input as a global nearmaximizer or rule out a conservative bound from that data.

## A: physical complementary filtering and memory

- A1 full-reference Pauli diagonal factorization is exact. It is basis-specific and cannot justify throwing away a newly introduced measurement environment.
- A2 uniform-Pauli complement is exactly input tensor maximally mixed ancillary system, up to the displayed Bell-vector unitary. Positive weights are an invertible local congruence, so PPT and separability types agree. No trace-preserving physical equivalence or uniform quantitative strength is implied.
- A3 success d²minw is attained by the displayed diagonal Kraus filter. The matching upper is valid because a successful exact recovered Choi marginal is pure, forcing a product with Bob; its Bob subchannel is a replacer below the original Pauli channel in CP order. Each Bell expectation gives s/d²<=w_P. The scope is arbitrary original physical input, not optimal logical-subsystem recovery on a restricted code.
- A4 singleton/pair/triple statements follow from multiplicities1;(1,1);(1,2). Pair references can be noncommuting conditioned states, yet the joint R:Qpair remains separable. The three-site logical Bell factor gives negativity1/2; paid filtering yields r³/2. The complete-Omega_n multiplicity ratio(n+2)/[4(n-1)] is correct.
- A5 both true environmental information and lawful erased-subset information have errors in[-2c,0] from their respective baselines. Their difference therefore has error at most2c, not4c. The coefficienth4(p)-8p/3 is strictly positive by strict concavity and endpoint zeros. This all-input calibration does not describe actual nearmaximizers, which root/B/D show have sublinear leakage.
- A6 the FR/Fuchs/negativity chain has correct root-fidelity exponents and reference dimension2. Its scope is product Omega4 witnesses, not a converse for original optimizers.
- A8 the memory bound is sound in its declared *joint-state reconstruction* task. Arbitrary classical size does not raise Schmidt number above quantum memory dimensionD. The same physical extraction instrument preserves the Schmidt-number bound in every approximate-state branch. The proof correctly does not assign the true Bin(M,s) flag law to the approximate state. On each branch K>=k0 the Bell acceptance is at mostD/2^K, and summing yields the test bound. Final Bell testing need not be LOCC for a trace-distance witness; no additional resource is asserted for the original one-way protocol. The result does not exclude inequalities uniform in arbitrarily large auxiliaries.

## D: folded response and scope

- Actual output degradation makes Bob distinguishability D_B nonincreasing and whole-environment distinguishability D_E nondecreasing; the latter uses the cascade environment before partial trace, not a guessed comparison of canonical Kraus matrices.
- Bell complement F1 is exactly N_f(p); Ic_p+Ic_f=-CMI discarded-half. Subtracting physical deficit identities gives2Ic_p=n(Hf-Hp)-DeltaE-DeltaB-C with all three signs correct.
- The anti-clone F2 marginal is transpose-depolarizing with coefficient2beta(alpha-beta) in[0,1/3]; the six-state measure-and-prepare realization proves EB without a dimensional PPT shortcut. EB marginal does not make its conditional contribution free.
- D12's explicit interior positive discarded-half coefficient follows from an actual negative-part DPI integrand. For t=-u the measured pencil remains positive on0<u<m, while the orthogonal projection to the pure input gives premeasurement negative trace>=uA. The exact integral gives A m/[(1+m)ln2].
- Noise entropy-coordinate regularity is inherited pointwise under maxima on the SAME allowed input set; it is an effective modulus, not computable capacity values.
- Root's nearmax inference is valid with standard finite-block Ic<=nQ and the inherited singlet tilted-score limit. It gives leakage=o(n), not o(1), and its unknown finite deficit cannot circularly serve as the desired effective tail.

No all-n tight-capacity or new best bound is certified by this audit. B's own diagnostic uses floating point and is explicitly separate from these exact finite certificates and quantified analytic proofs.
