# Round15 independent mathematical and scope audit

Verdict: the focused conditional entropy-production theorem, all-input noise-response/folding results and stated finite certificates pass the checks below. The final tight one-way sup m/n and an effective physical fusion tail are NOT proved.

**The nearoptimizer/rate-interface verdict is conditional on the explicitly inherited operational equality and singlet rate limit. This round does not re-prove those premises.** The all-input finite-dimensional inequalities and actual-channel certificates do not need that inherited equality.

## 1. Focused theorem

B's dimension-independent comparison is valid. With rho, sigma mutually dominated by a sigma<=rho<=b sigma, Frenkel's shared negative-part kernel gives b^-1 g_forward<=g_reverse<=a^-1 g_forward. The swapped kernel ratio is |t-1|/|t|; domination deletes the central interval where this ratio would be uncontrolled. All integrands have the same nonnegative DPI-defect, so this is not subtraction of unrelated lower bounds.

For an actual locally noised qubit, a=4p/3 and b=4(1-p) follow in CP order directly from the physical Pauli coefficients. They remain true with arbitrary quantum reference and all other-site channels. The two entropy-production defects are finite on their common support, and their forward part is exactly I(R:B_j|B_rest). The bounds are therefore valid for every finite n and all p in the declared compact interval, with explicit constants. Positive semigroup time makes the full joint state faithful on the input-reference support. Zero time is treated by a finite/integrated identity; no infinity-minus-infinity is used. Entropies in bits and ds=4dp/(3-4p) are consistent.

B's legal product-singlet repetition family is a genuine all-input failure of sum_j conditionalMI>=c(p) globalMI. Its full-reference coherences are bounded, not discarded for free; CPTP trace-norm contraction applies to arbitrary off-diagonal operators. Binary discrimination and both conditional-entropy continuity factors are correct. The actual score tends to -1, so this family is paid by pure zero-score inputs and cannot refute a nearoptimizer-only inequality. A small transpose mismatch in B's canonical-purification display was reported to B and corrected there; the scalar-support conclusion is unaffected.

## 2. All-input response and folding

D1--D5 retain the same full physical maximally mixed reference. Bob distinguishability decreases under extra real Pauli noise, while its whole complementary distinguishability increases. Their opposite monotonicities give 0<=Delta leakage<=Delta physical error entropy, not an entropy-of-independent-error-increment cost. This includes arbitrary correlated input states and site-dependent noise, with zero-weight endpoints treated by support restriction/continuity.

Bell complementary marginals and their phases were checked independently on all four Pauli basis operators by exact polynomial arithmetic. The retained clone is N_f(p), with f an actual involution, not an analogy. The other marginal is transpose depolarizing with kappa in[0,1/3], explicitly measure-and-prepare. Full-reference chain rules yield the exact three-defect budget. No part of E is discarded from the original leakage. The scalar upper matches the recent paper's formula but is not claimed best known or tight.

D12 proves the flat-input discarded-half coefficient is strictly positive throughout the interior using the same positive kernel and a finite interval of negative pencil eigenvalues; no numerical p=1/5 test or unproved equality classification is needed. This extensive calibration does NOT apply to actual nearoptimizers automatically.

## 3. Nearoptimizer upgrade

Root's strongest new necessary condition passes independent checking. The ordinary coherent-information coding theorem gives Ic_n<=nQ for every physical input. Together with the explicitly inherited singlet limit a_n/n->Q and t=Ic-leakage, every o(n)-nearoptimizer has leakage<=nQ-a_n+o(n)=o(n) and S/n->Q. Its Bell discarded-half CMI and information in the retained complementary clone are each o(n). The joint domain uses total2n, without replacing A_n tensor A_n by all A_2n.

This is asymptotic structure, not an effective converse. The unknown deficit nQ-a_n is precisely an uncomputed convergence error. Using its qualitative smallness as a computable fusion tail would be circular. o(n) MI may diverge, so it is not vanishing trace-distance decoupling or o(1) conditional MI. The area below the operating noise is sublinear, and the window to f(p) carries 2nQ+o(n); no immediate sharp threshold at p or pointwise small derivative is inferred.

## 4. Real interventions and memory

A's all-positive Pauli filter, separability/PPT equivalence, 1/2/3-fragment onset and maximal herald success d^2 min_P w_P are mathematically valid in the stated full-physical-input scope. The herald optimum does not constrain a code-specific or logical-only recovery optimum. NPT does not prove positive complement capacity or an extensive optimized gap.

A's quantum-memory lower bound uses a Schmidt-number bound and a final joint Bell measurement as a trace-distance witness. The herald operation is local; the final Bell test is not asserted to be an LOCC decoder. The simulated state's flag distribution is arbitrary, while the binomial model is used only for the real product input. Its scope is all-input state reconstruction; the product inputs are not certified original nearoptimizers.

C's analytic Pauli decompositions and norms pass an independent exact construction. Its standard-library checker reconstructs all18 physical output characteristic blocks and enumerators; its second checker uses rational root isolation and rigorously bounded logarithms. Both pass. Equal whole Bob/environment purity curves follow for every noise parameter from the equal ordinary A enumerator. The positive entropy/score separation at p0=1/16, its certified interval extension and legal singlet tensor amplification rule out universal o(n) score reconstruction from the listed quadratic/spectral data. They do not rule out conservative upper bounds, higher correlations or nearoptimizer-only performance.

Root's classical-flag-plus-small-quantum-memory bound t<=logD and its Winter-continuity error pass. The CV entropy budget Lg(E/L) is correct when E is the total average energy including the classical-flag average. Fixed modes with polynomial energy cannot simulate a positive linear score input class with vanishing reference-preserving error. This does not exclude uniform inequalities with arbitrary large auxiliaries, growing mode count, or local CV analyses.

## 5. Verification and outstanding obligations

Executed successfully: audit/verify_bell_stdlib.py (19 exact polynomial identities), audit/verify_intervention_algebra.py (nine independent exact operator identities), intervention/verify_exact_four.py (18 actual-channel blocks plus enumerators), intervention/certify_four_entropy.py (rational entropy intervals). Optional SymPy cross-check also passed but is not needed by the standalone checks. Finite checks support the finite examples and displayed algebra, not a global capacity optimization.

Final OPEN obligations: effective necessary conditions on original nearoptimizers with computable error; physical restrictions on their whole response profiles relative to legal locally reoptimized inputs; a summable physical fusion remainder or a matching all-code converse. This round supplies a real uniform conditional-information bridge and stronger asymptotic optimizer structure; it does not supply those final obligations or prove a new best capacity bracket.

Final root-document check: `root/NEAROPTIMAL_RESPONSE_WINDOW.md` W1--W21 passes the same premise-qualified audit, including the exact outer-window budget, the interpretation of preparation-structure distinguishability in W20b, the finite bound from any certified upper U in W20c and the positive-rate earlier-noise mixing obstruction W21. `root/QUANTUM_MEMORY_AND_CV.md` passes with energy understood as the classical-flag-averaged total energy; the depolarizing f-degradation paragraph is restricted to the stated [0,3/4] noise family. These are mathematical and quantifier checks, not floating-point diagnostics.
