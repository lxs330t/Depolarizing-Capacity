# Round 9 D: independent mathematical audit and adversarial delivery

Date: 19 October 2026. **Branch-level and combined-report audit: PASS**, with the limitations below. This is internal independent mathematical review and exact arithmetic replay; no external review or proof-assistant claim is made.

## 0. Combined main report, mathematical freeze

The full `research_round9/report/round9.tex` was read in a read-only audit, including all sections, the decoder-aware interface, actual raw-output obstruction, explicit W0 tail, finite-M seed transfer, and scope statements. Two displayed decimal intervals were corrected to outward rounding; the g=0 flag branch was corrected to a non-strict bound with strictness for g>0. The normalized monotonicity and even N>=4096 fusion prerequisites are explicit. No remaining mathematical error was identified.

Audited source SHA-256:

`b785de0ef33f38c1b19eaa226490878f131e963dca0ae2b82c5e23e018b4afef`

The hash identifies that exact source byte sequence. Later typography-only changes would have a different source hash and should be recorded as such, not silently assigned this audit hash. No H or final tight-rate conclusion is certified by this PASS; those are explicitly open in the report.

## 1. D's new strict results and their implication

### Actual receiver entanglement obstruction

`ACTUAL_RECEIVER_ENTANGLEMENT_OBSTRUCTION.md` and `certify_receiver_entanglement_obstruction.py` give an actual-channel obstruction stronger than the raw-input robustness counterexample. A shared Bell state encoded in two four-spin singlets, then sent through the actual physical noise, yields an output theta with

\[
\inf_{\sigma\text{ separable}}D_2(\theta^{\otimes k}\Vert\sigma)>k/25.
\]

The source constants are independently reconstructed from N^{tensor4} in exact Q(sqrt3) arithmetic. The local spin-zero probability is p0=4457/10125>2/5. Conditioned on both local spin-zero flags, the Bell-diagonal state's correct probability exceeds 7/8 and its receiver-half coherent information exceeds 1/4; the entropy comparison is reduced to 3*8^6<7^7. A reduction-criterion/log-monotonicity proof then gives the all-k lower bound, without an asymptotic distillation assumption.

This pure factor has exactly zero reference score. Padding arbitrary active flat codes by k such factors preserves their score and admits an exact local comparison, but forces the raw output relative entropy to the legal product-output hull to be extensive, in every reference gauge. High-rank examples are obtained by high-rank active codes. Positive-score versions exist by the newly certified capacity positivity plus the inherited singlet regularization identity, although no explicit positive flat projector is provided.

**Scope:** a failure of the universal raw output-closeness hypothesis, not a failure of C's sufficient theorem and not H. The lower-bound calculation uses separability across Bob's two receiver halves only as mathematical geometry. It does not grant a two-way resource to the original Alice–Bob task. The central-shell analogue of this output relative-entropy obstruction has not been proved; the t/δ transport alone does not imply it.

### Effective-tail audit

`EFFECTIVE_TAIL_AND_PRODUCT_CONE_AUDIT.md` proves the actual telescoping consequence

\[
\sum_{j\ge0}\frac{\mathcal G_{2^jn}}{2^{j+1}n}\le R_*-a_n/n.
\]

Thus qualitative dyadic summability is already automatic. An effective upper envelope and a computable tail are the content still required. A fully proved Specker-sequence example has computable rational superadditive a_n, bounded increments, sublinear summable dyadic defects, and an uncomputable limit. This is an abstract-method obstruction, not a physical channel construction.

The current primary capacity-complexity paper arXiv:2601.22471v3 proves QMA-hardness for circuit-described variable channels and undecidability for a restricted entanglement-assisted zero-error classical capacity. It explicitly does not prove undecidability of ordinary memoryless quantum capacity. No impossibility claim for the fixed depolarizer is drawn from it.

### Fixed-gauge calibration

`certify_product_cone_obstruction.py` gives an exact rational cross-Bell/SWAP calibration. A noiseless code with fidelity one and zero deficit has both raw input and normalized product-decoder domination cost d^2 under a fixed crossed reference factorization. Its decoder upper certificate uses only legal local Bell-Choi tests. The later actual pure-spectator input obstruction from Agent C is stronger and survives reference gauges; D independently checked it.

## 2. Other branches independently audited

### A: actual split-enumerator ambiguity — PASS

Read the complete proof and script, then copied and reran the certificate in `independent_geometry/`. The physical rank-four P_C,P_D in A8 tensor A8 have exactly identical scalar split A/B enumerators at every physical weight, identical full E and RE purities and unwhitened weighted KL defect, but leakage gap in

\[
[0.0011658435113879,\ 0.0012171407588091].
\]

Checked the swap argument, split-distance histograms, third-loop sign, actual SU(2) multiplicity reduction, complementary Gram transpose, all 81 branch weights, signed 15-bit exact matrix multiplication, polar residual bound, and rational entropy allowances. Tensor powers have a linear leakage ambiguity; inherited pointwise transport gives the stated eventual central-shell ambiguity. This is a scalar-data method obstruction, not H; a one-sided enumerator bound is not ruled out, nor is a full auxiliary exact enumerator.

### B: cyclic normal form and all-input slope — PASS

Read all three branch proof files, copied and reran `certify_cyclic_entropy.py` in `independent_entropy/`. Verified the entropy-of-averaging identity, 3log|G| cost, invariant flattening, one-character selection, the local 4log n and joint 8log n costs, exact singlet cyclic-sector characters, and retained exponential multiplicity.

The matched output-charge branch entropy identity is valid, including the warning that a normalized branch may lie outside the channel image and is not an independently preparable code.

Independently proved root's all-input Pauli-convolution entropy slope using cq conditional-entropy concavity and group translations. Audited Bell-complement signs, folding, all three nonnegative slack terms and their opposite tensor signs. The full-singlet maximally entangled pure input gives a linear conditional-environment-slack deficit but joint score zero, hence a method obstruction. The exact shell Fourier mean/variance also checks through the rotated Dicke-state formula, with variance 3L/16+3k(L-k)/8.

The resulting capacity upper bound about 0.16394642 is valid for arbitrary inputs but is not asserted to improve the best published numerical upper bound. It is not a net-gain estimate.

### C: legal local extraction and decoder-aware hull — PASS

Audited the exact SDP

\[
f_M(\sigma)=\max_{Q\ge0,\operatorname{Tr}_R Q=I_B/M}\operatorname{Tr}Q\sigma
=\min_{I_R\otimes Y\ge\sigma}\operatorname{Tr}Y/M.
\]

The dual forces Y>=0, strict feasibility gives strong duality, and primal/product dual feasibility proves exact product-state decoder multiplicativity. No flat-reference assumption is needed. This removes any need to bound joint decoder robustness.

Both sufficient extraction routes are valid: ordered separable input domination, and relative entropy to the hull of actual legal product outputs. Binary relative-entropy data processing gives local product success at least 2^{-(u+1)/f0}. The factors must really be achievable local outputs. Arbitrary separable states or arbitrary post-decoder states cannot replace that condition.

The random coordinate shortening proof, F/2 success loss, <1 bit dimension loss, f0=15/128, polynomial success exponent ceil(c)+3, and aggregate constant 35 in the score bound were checked. The decoder-aware hull uses the same actual decoder and an explicit preimage in the legal product-output hull; it avoids discarded spectators in the verified factorized example. Uniform actual-code coverage remains open.

### Root: explicit discrete image polynomial — PASS

Read `root/DISCRETE_PROJECTOR_POLYNOMIAL.md` and independently replayed its exact certificate: 162 cases, 2,976 grid points. Checked exact low-weight zeros, Chebyshev normalization, the fact that only the integer grid is required, Newton coefficients bounded by 2^j, local B-space matrix-unit projective norm <=4^j, entropy bound on the binomial sum, and all-n exact fallback.

The improved norm cost tolerates a structural log-success cost C n^alpha for any fixed alpha<1 on a covered class, with effectively summable normalized tail. No assertion of such coverage for every actual input has been proved.

## 3. New actual positivity: independent exact replay — PASS

`SEED_AND_NOISE_SLOPE_AUDIT.md` records full details. Agent seed_round9 supplied an exact integer-amplitude rank-two K90 input for the Gaussian channel A_(13/11) composed with L_(121/195), and a directed integer eigenentropy certificate at output cutoff 140. D copied the exact input/candidate bases to `independent_seed/` and reran the pure-standard-library verifier with `python3 -S`.

The truncated coherent information is strictly greater than 17*2^-29. The full Gaussian coherent information is at least that; the truncated upper endpoint is not a full-channel upper endpoint. Every term of primary 2609.39747v2 Supplemental IV.32, IV.43, IV.48 and every explicit sufficiently-large hypothesis was independently checked at M=2^192. The transfer error is below 2^-29. Hence

\[
I_c(\rho_M,N^{\otimes M})>2^{-25},\qquad Q(N)>2^{-217}.
\]

The certificate is independent of the previous unrecovered 750-qubit claim and of the original paper's unprovided codeword amplitudes. The uploaded primary already claimed a stronger numerical threshold p>=.2029161, so positivity is not claimed as a literature threshold record. The finite M here is enormous and the bound is only a reproducibility/existence result.

Through the inherited identity Q(N)=lim b_n/n, existence of a positive flat singlet seed is now unconditional. That is distinct from having an explicit positive flat singlet projector or a practical lower-rate construction.

## 4. Exact replay record

* D product-cone calibration: pure standard library, exact Bell-Choi normalization and projection residual; PASS.
* D actual receiver obstruction: pure standard library, direct physical four-qubit channel, exact Pauli convolution and entropy integer inequality; PASS.
* A actual enumerator: independent copy, 324 certified matrix blocks, strict gap; PASS.
* B cyclic/slope: independent copy, all even n<=256, four complementary Pauli basis cases, 20 shell cases; PASS.
* C legal extraction: independent copy, exact SDP product calibrations, coordinate shortening, pure robustness, threshold constants, and spectator witness dimensions; PASS.
* Root image polynomial: independent copy, 162 cases / 2,976 grid points; PASS.
* Seed: independent copy, six exact source blocks plus tail flags, integer orthogonality/residual/log checks, explicit finite transfer; PASS.

Finite scripts validate arithmetic and normalization. Universal statements are supplied by the analytic proofs, not numerical extrapolation.

## 5. What remains open

The all-code central leakage/local-reoptimization bridge, an effective uniform sublinear G_n bound, the sharp sqrt(n log n) scale, and the final tight rate remain open. No certificate gives an actual violation of H. No best numerical capacity endpoint or closed-form rate has been improved. Conditional structural-class converse theorems are not a coverage theorem.

The most useful mechanism exposed by the obstructions is that total inter-block entanglement, scalar second-order error data, and qualitative convergence each omit a different needed ingredient. A successful proof must control the logical-reference-relevant part of actual common-code geometry while allowing legitimate local input reoptimization. The decoder-aware product-output comparison is a precise sufficient interface, but bounding it uniformly remains a substantive problem.
