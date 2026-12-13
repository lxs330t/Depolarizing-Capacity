# Round 8 final independent mathematical audit

Date: 2026-10-19. Auditor: D (`adversarial_round8`). Status: **PASS**, with the explicit historical dependencies and open problems below. This is independent mathematical review and exact arithmetic replay, not formal proof-assistant certification.

## 1. Audited main source

- File: `research_round8/report/round8.tex`
- SHA-256 at mathematical freeze: `0cc557699cc7906a5a9f36a7f9e7463c598db1d5f303993abd5fb6265eb07acd`
- Reviewed source length: 1146 lines.
- The parent may subsequently make typography-only edits. A different final hash must be disclosed as a later source revision, not silently identified with this audited byte sequence.

The entire main source was read, including the added operational section. The last corrections explicitly preserve equal reference marginals in the CV continuity bound, restrict success thresholds to `0<p<=1`, distinguish the original image vector from its possibly out-of-image smoothing candidate, and evaluate the joint amplification overhead at physical length `2n` with normal-form constant `c_(d_n^2)`.

## 2. Main theorem audit

### Sharp adjacent and nonadjacent shell transport — PASS

The counted word transitions have the exact uniform shell marginals. The auxiliary flag is correlated with the old word; the proof does not assume independence. The exact before/after cq Markov chains permit the two bounds on conditional mutual information. The asymmetric score interval has the correct signs and constants:

`-2 log[3n/(k+1)] <= f_(k+1)-f_k <= 2 log[n/(n-k)]`.

The direct nonadjacent counting formula is consistent with the adjacent case. Arbitrary references and correlated other noisy blocks are kept throughout.

### All-length square-root transport and H equivalence — PASS

Integer central windows, binomial variance, both Hoeffding tails, and small-n exceptions are all included. Changing one noisy coordinate of a correlated joint input costs at most `4n`, by the range `[0,2n]` of its conditional mutual information; the proof does not incorrectly apply the full joint input entropy bound.

The scalar estimates `u_n<=24 sqrt n`, `v_n<=40 sqrt n` hold at every positive integer. They give

`|F_n-F_n^0| <= 96 sqrt n+4 log(n+1)`

and, after the previously proved input normal form,

`|G_n-F_n^0| <= 96 sqrt n+6 log(n+1) <=102 sqrt[n log(n+1)]`.

Thus existence of an explicit original square-root H constant is equivalent to existence of the corresponding central-shell flat constant, with the stated constant transfer. This theorem does **not** bound `F_n^0` itself.

### Type-dependent local-code stitching — PASS

The comparison applies a uniform score inequality to each type-dependent candidate before averaging. The final pair is selected by its actual canonical score from two finite supplied lists. No global local-code optimizer oracle and no type-informed encoding protocol is inserted. The error `80 sqrt n+4 log(n+1)` and the optimization-order corollary are valid.

### Full-spectrum relative-entropy certification and common P — PASS

The universal operator order `Omega<=D^2 sigma` is valid with singular environmental marginals. The Frenkel/hockey-stick integral uses the two different weights `1/gamma` and `1/gamma^2`; the forward cutoff and nonvanishing reverse singular tail are correctly handled. The geometric-grid error telescopes independently of its spectral range.

The logarithmic-loss finite projective witness uses true same-code matrices. The universal likelihood-ratio cap, one low-ratio group, binary ratio groups, and finite smoothing have the stated directions and constants. Generic low-environment-mass extensions are not presented as special singlet geometry.

The physical-reference projector construction retains `P=P^dagger=P^2` and the separate half-singlet annihilation equations. Invertible Kraus-weight congruence preserves every actual weight in the objective and removes only the square roots. Positive-part matrix auxiliaries admit the explicit compact bound. The resulting fixed-size problem is nonconvex polynomial semidefinite optimization, not an efficient convex SDP or an all-length hierarchy estimate.

### Substate, generation coding, and same-singlet amplification — PASS

Jain--Nayak uses squared-fidelity smoothing; Morgan--Winter Proposition 20 gives entanglement **generation**, not a silently flat-reference transmission code. The parameter choices are consistent:

`T2=t => log M>=t-16, F>=15/64`.

The SU(2) Haar multiplier has operator-infinity projective norm at most one, commutes with every local physical image projection, and preserves both interpolation identities, approximation error, and projective bound. The vector in the exact image is the original top eigenvector; the smoothed vector is used only to certify min-entropy. The generated input therefore stays inside the complete singlet domain without environmental access.

The explicit Chebyshev construction has the stated error. Both approximate and exact image projectors are available; choosing the smaller norm upper bound in `B_n(p)` is legitimate. Its exact fallback covers all even `n>=4`. Schmidt-number, Winter continuity, and the input normal form return a legal flat score with loss at most eight plus the stated normal-form cost. This proves the operational sandwich with `Lambda_n(p)` and an explicitly Dini-summable eventual envelope.

For the two-block operational excess, the physical approximation length is `2n` and the input domain remains `M_(n,0) tensor M_(n,0)`, not the larger complete singlet at `2n`. The two-sided constants are correct:

`F_n-16-2 Lambda_n(p0) <= X_n <= F_n+Lambda_n^(2)(p0)+32`.

The optional generation-to-transmission conversion with the same dimension and fidelity at least `F^2/16` was independently proved. No same-fidelity identification is assumed.

### Conditional finite-window closure — PASS AS A CONDITIONAL THEOREM

The fusion recursion keeps its actual child-length shift. The additional normalized fusion cost is `10 phi(L)/L`, giving total `37 phi(L)/L`. The terminal window and backward geometric path are valid. The explicit transfer tails are summable. This produces an effective tight-rate interval **if** the remaining actual central-shell/localization defect has a suitable explicit summable bound. No such bound has been established in this round.

## 3. Actual-channel barriers and their scopes

- High-distance singlet codes are locally private for arbitrary correlated Pauli distributions, including every conditioned weight shell. Diagonal global type projections do not rescue a low-locality Gibbs Hamiltonian.
- Given any actually certified positive flat seed, padding can keep the total score positive while producing a linear low-order certificate gap. The bad-factor leakage uses the separately proved Round-5 restricted `K4` receiver enhancement. This is a parameterized method counterexample, not an H violation.
- A single support-only Gibbs witness loses more than `1/16` bit per four-site actual flat factor, even with the exact noncommuting partition function. This gap tensorizes. The strict entropy and rational constants pass independent checks. A richer full-spectrum witness is not ruled out.
- Negative block synergy can persist at positive score after the explicitly conditional good-code padding. Local optimization slack must therefore be retained.
- Marginal-support-only local comparators are unstable under arbitrarily small rank-preserving perturbations. Given a positive flat seed, C's full-rank marginal construction yields a linear gap for that comparator, not for the optimized local benchmark.
- The nontrivial `r=n-2` Pauli multiplier formula is correct, including its nonconstant singlet compression. It excludes only a coefficientwise physical-envelope argument; absolute coefficients remain small and no entropy-transfer counterexample is claimed.

## 4. Historical dependencies and positivity provenance

The original operational model, its equivalence to regularized complete-singlet `a_n/n`, the full input normal form, and the fusion theorem are inherited proved dependencies supplied in earlier-round materials. Their entire proofs were not rederived in this audit.

The old 750-qubit positive coherent-information certificate is not currently independently recoverable/verified in this round. Public threshold results below total Pauli error `q=1/5` do not fill that gap. Therefore positive-padding conclusions are stated as theorems **given an actually positive flat seed**, and any existence inference from the earlier claim `R_*>0` remains an explicit historical dependency. No new numerical lower code or endpoint is certified here. All new shell transport, full-spectrum certification, and operational sandwich theorems are independent of that positivity claim.

## 5. Independent strict replay

Copies of each script were run in D's `independent_checks` directory, so no old-round artifacts were overwritten.

- A witness grouping: 96 exact rational instances; exact complex Pauli Gram/order calibration — PASS.
- B entropy grid: singular classical and noncommuting actual one-qubit Gram, 448 thresholds each; product-reference contraction/slack constants — PASS.
- B singlet amplification: three exact `Q(i,sqrt3)` covariance axes; 21 Chebyshev/exact-fallback cases, including all relevant finite eigenvalues, Newton coefficients, and scalar costs — PASS.
- C shell transport: 28 adjacent couplings, 83 direct couplings, 16 binomial cases and exact sharp scalar constants — PASS.
- C marginal-support comparator: 512 binomial cases, 512 Catalan cases, 24 exact rational full-Schmidt perturbations — PASS.
- D support/synergy barrier certificate: rational log intervals and 256 tensor amplification inequalities — PASS.
- D high-weight multiplier: 8,382 exact `(n,k)` checks and 94 central multiple-of-ten checks — PASS.

These finite checks validate arithmetic and normalization. The universal statements rely on the analytic proofs, not numerical extrapolation.

## 6. Explicitly open conclusions

H, a uniform summable actual optimized net-gain bound, the central-shell all-code leakage inequality, and operational half-block localization remain open. No finite local maximizer has been promoted to a local upper certificate. No numerical capacity endpoint, analytic closed-form rate, or complete solution of the original tight `sup m/n` problem has been obtained.
