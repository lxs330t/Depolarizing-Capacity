# Round 7 D independent mathematical audit

Date: 2026-10-19. Auditor D read the frozen A and B manuscripts, checked their arguments independently, and reran their pure-Python certificates. This is an independent mathematical review and finite arithmetic check, not a formal proof-assistant certification.

## A: exact layered normal form — PASS

Files audited:

* `normal_form/EXACT_LAYERED_NORMAL_FORM.md`
* `normal_form/certify_layered_normal_form.py`

Theorem 1: the nested flat decomposition telescopes exactly, including zero/repeated eigenvalues. The scalar Gibbs identity with `z_k=(k−1)^(k−1)/k^k` gives the explicit optimal input mixing defect `log₂ Z_d`.

Theorem 2: for any ensemble, `T₂(ρ)−ΣpT₂(ρ_z)=2χ_B−2χ_E−χ_A`. Ordinary CPTP data processing gives `χ_B≤χ_A`, `χ_E≥0`. No reference system, singular endpoint, or nonorthogonal-ensemble issue invalidates the identity.

In particular, the purported concavity of the genuine leakage is correct:

`δ(ρ)−Σpδ(ρ_z)=χ_A−χ_B+χ_E≥0`.

Equation (14a) is therefore correct: nested decomposition makes `Λ` affine within that ordered spectral simplex, so `Λ(ρ)−2δ(ρ)≤Σq[T₂(π_k)]`, while a flat optimizer attains the reverse inequality. Thus `max(Λ−2δ)=b(K)`.

Theorem 3: `u_k=klog k−(k−1)log(k−1)` increases; the Ky Fan representation `Λ=u_d Tr−Σ(u_{k+1}−u_k)KyFan_k` proves spectral-function concavity for arbitrary noncommuting mixtures. Every flat projector has `Λ(π_P)=log rank P`; Jensen therefore proves the minimum-Holevo-cost statement for **all**, not only commuting, flat decompositions. Nested decomposition attains it.

Theorem 4: subtracting the two `a−b` inequalities gives exactly `F−2c_d≤G≤F+c_(d²)`. Product code projectors establish nonnegativity of `F`. The conversion of constants at square-root scale is safe.

Theorem 5: a uniform flat-code converse transfers with the explicit logarithmic error. No entropy-preservation claim for the selected flat component is required or made.

Certificate rerun: PASS, 200 exact rational spectra and positive-remainder atanh intervals. All-dimension proofs remain analytic; these finite checks are not represented as an all-n exhaustive search.

## B: full-code geometry and actual-noise Frobenius barrier — PASS

Files audited:

* `geometry/COMPLETE_CODE_GEOMETRY_AND_FROBENIUS_BARRIER.md`
* `geometry/certify_complete_code_geometry.py`

Equations (2.1)–(3.6): the transposed logical Gram matrix and its marginal are correct. Compression phases cancel in squared norms. The Pauli convolution is `(49/75,26/225,26/225,26/225)`, exactly the physical shrinkage `η²`. The weighted KL variance is `ε=D Tr B²−Tr E²`, while the actual Frobenius distance squared is `ε/D`; these factors of D must not be dropped.

Theorem 4.1: the physical normalized Schatten norm is used, with no ancillary reference. King's primary PDF arXiv:1210.8412, Corollary 2, Eq. (17), was independently opened and checked. It states the required contraction for `η≤sqrt((p−1)/(q−1))`. Here `p=1+η²=346/225`, `q=2`, and the exponent is exactly `2/p−1=52/173`. The resulting upper bound holds for every physical code projector, not only singlets. The separate one-error exponent is `2/13` and uses shrinkage `sqrt η`, consistently.

Section 5: the classical label Z is not obtained by dephasing the genuine E. The equality `δ=I(Z:R|B)` is an entropy identity of a different cq extension. Product-label chain-rule terms have the stated nonnegative sign. Conditioning on earlier errors makes those errors reversible on Bob; averaging the current label adds its physical noise while later sites are already noisy. The information increment direction is correct.

Section 6: the exact enumerators satisfy the normalized MacWilliams transform and both total-sum rules. The family has physical length `L=4ℓ`, rank `D=2^ℓ`, and lies inside the complete global singlet. Its defect is `(2b)^ℓ−g^ℓ`, with `2b=127927157/512578125<1/4` and `g=498449129/2562890625`. The replacement branch probability `β=1024/16875` is the sum of terms retaining zero or one physical site. On the complete 4-site singlet code those terms are constant reference-safely. A dilation of a constant channel carries all logical information in its environment; branch-label dephasing and DPI give `δ≥2β`. Tensor products therefore give `δ≥(2048/16875)ℓ` while `ε<4^−ℓ`.

Certificate rerun: PASS, all 256 four-site Paulis, 12 single-site zero compressions, both exact purities, and 128 tensor-power inequalities.

This confirms an **actual-channel, exponentially high-rank** obstruction to using the unwhitened Frobenius KL defect as a dimension-free surrogate for leakage. It neither proves H nor disproves H.

## D own certified deductions

`ADVERSARIAL_ROUND7.md` gives an all-input actual-channel relative-entropy identity and the explicit entropy exclusion window. Its finite constant, erasure-model calibration, and matched-moment model obstruction are checked by `certify_adversarial_bounds.py`; all checks PASS. The model examples are explicitly not transferred to actual complete K_n.

## A additional actual high-rank deferred leakage — PASS

Audited `normal_form/SINGLET_CONSTRAINT_AND_DEFERRED_LEAKAGE.md` and independently ran `certify_deferred_leakage.py`: PASS, 306 exact integer parameter cases.

The one-site singlet compression is a channel identity and is reference-safe. The label-chain suffix difference and true-environment prefix chain have the stated opposite ordering. For the high-rank family, a uniformly random isotropic stabilizer subspace of dimension `m−k` has `Pr[v∈S^perp]=(2^(m+k)−1)/(2^(2m)−1)` for every nonzero Pauli vector by symplectic transitivity. The union bound with `k=floor(m/2)`, `t=floor(m/100)` is strictly less than one for every `m≥100`; the all-length estimate uses `h₂(.01)+.01log₂3<.1`, proved by `e<3`.

Encoding each outer qubit into the four-site singlet makes any physical weight-one inner-block Pauli compress to zero. Every remaining physical operator of weight below `2d` hits fewer than d outer sites, so it compresses to a scalar. The concatenated distance is at least `2d`. For noise supported on a *known fixed subset* S, products of two Kraus operators remain supported on S; one must not double this support size. Hence `|S|<2d` indeed makes the true environment constant. The rank is `2^floor(m/2)`, exponential in the physical length `L=4m`. Aligning with the two complete local blocks requires `m` even, as stated in the note.

This family obstructs per-site or finite-subset coercivity. It is not asserted to transmit information under the full actual noise.

## B additional strict actual negative block synergy — PASS

Audited `geometry/SINGLET_ENVIRONMENT_SYNERGY_AND_NEGATIVE_CROSS_TERM.md` and independently ran `certify_negative_cross_synergy.py`: PASS.

The fidelity convention is the root fidelity `F=||sqrtρ sqrtσ||₁`. Bob's singlet-on-12 measurement has probability gap `η²`, so Fuchs–van de Graaf gives `F≤sqrt(1−η⁴)`. For pure Stinespring outputs the exact off-diagonal norm is `||Tr_B |φ_u><φ_v|||₁=F(B_u,B_v)`. In the two-block GHZ purification, the off-diagonal tensor power is of order `2ℓ`, so the half trace distance to reference dephasing is `.5 F^(2ℓ)≤.5(1−η⁴)^ℓ` — no lost square or factor two.

Each large half environment can reveal the common orthogonal logical bit whenever one of ℓ independent inner constant branches occurs. Its failure probability is `(1−β)^ℓ`, with the same actual `β=1024/16875` verified above. The RE and RF marginals are exactly cq; their leakages are at least `1−failure`. The joint reference remains a qubit with identical marginal after dephasing, so Winter's bound involves only `d_R=2`, and only one conditional entropy difference is needed. This gives `I(R:EF)≤1+2t+(1+t)h₂(t/(1+t))` and hence the stated strict `κ<−3/4` for `ℓ=64`, physical length `n=256` per half.

The base code rank is exactly two. This is a strict actual-channel counterexample to a block-synergy sign assumption, not an H witness.

The root's tensor extension is also correct. Taking t independent base codes gives a flat code of rank `2^t` with physical length `n=256t` per half, embedded into `(M_(256,0))^tensor t⊆M_(256t,0)`. All genuine R,E,F states factor across these t copies. Mutual-information additivity gives `κ_t=tκ_1<−3t/4=−3n/1024`. Thus even an actual-channel all-code lower bound `κ≥−o(n)` is false. Nevertheless `δ_joint≥I(R:E)>15t/16`, so its score satisfies `T₂<t−30t/16=−7t/8<0`. It cannot be an optimized-gain counterexample; this distinction survives the high-rank tensor extension.

## C shifted Dini theorem and local comparisons — PASS

Audited `converse/SHIFTED_DINI_AND_LOCAL_REOPTIMIZATION.md` and independently ran `certify_shifted_dini_and_erasure.py`: PASS, 10835 finite checks.

The inherited shifted fusion recursion is used with child `m∈[L/2,L/2+5φ(L)]`; its actual length overhead contributes `10φ(L)`, giving the displayed constant 37. `N≥4096` ensures parents `L>2N≥8192` have `m<3L/4`. Backward paths grow by at least `γ=4/3`, and monotonic f bounds the sum by the geometric Dini tail. The terminal child lies inside `[N,2N]`. No length-Lipschitz property for a_L is inserted.

All explicit power-law and logarithmic envelopes (11)–(15) have the correct integral/geometric constants. In particular, `h(n)=Cn/log^p n` with `p>1` remains Dini-summable after the true length shift, whereas merely `o(n)` does not suffice for this sufficient argument. The normal-form addition `2log₂(n+1)` is summable with the stated budget. A control character in the source's fraction command was found and corrected by C.

The steering construction is legal as a mathematical choice of local comparison inputs, and its pure/product input baselines are correct. It is a sufficient, potentially stronger interface; the high-dimensional erasure model demonstrates that it cannot be a generic sublinear theorem.

## C actual memory and relative-entropy dictionary — PASS

Audited `converse/ACTUAL_CHANNEL_MEMORY_AND_ENTROPY_DICTIONARY.md`. The five-dimensional branch dilation is an exact nonminimal Stinespring of the actual physical channel and is isometrically equivalent to the four-dimensional Pauli complement on its image. Branch measurement and partial trace yield an erasure-copy postprocessing with success `β=4/15`; this is different from the total Pauli error rate `q=1/5` and from the inner-block branch β used above.

For arbitrary quantum conditioning M the flag is independent of RM. The exact postprocessing chain rule therefore gives `I(R:E|M)=β I(R:A|M)+ζ`, with `ζ≥0`. Applying it with one fixed purifier throughout the physical prefix yields the stated exact identity `T₂=−S/15+(8/15)M_L−2Z_L`. Thus `M_L≥(15T₂+S)/8≥2T₂` whenever the score is nonnegative. There is no unjustified monotonicity claim for CMI under processing its conditioning memory.

The full `S_n` input representation is irreducible; fixed reference supports are invariant, and all channel outputs lie inside them. Schur's lemma therefore justifies the pullback of each logarithm and the exact mixed-sign relative-entropy functional. Its product representation is irreducible for `S_n×S_n`, so the reference terms cancel exactly in the two-block excess. No positive-coefficient Brascamp–Lieb theorem is silently applied to its negative Bob coefficient.

The added Bob-side form was also checked: pure-state CMI duality changes the memory from the previous environments to all other remaining physical sites; channel-isometry chain rules give `loss=v_i−I(R:B_i|M_i)`. The flagged identity/replacement receiver has conditional information `η v_i`, so `ζ_i=I(R:X_i|M_iB_i)` exactly. The rare-prior GHZ calculation has the stated two uncoupled eigenvalues and 2×2 block; its two small eigenvalues have total linear slope `1−η²/a`, giving conditional-information ratio `η²/a=121/195>η²=121/225`. Flagged Pauli twirling forces the unconditioned RA marginal to be a product while preserving both conditional mutual informations. The example is not claimed to satisfy full actual singlet-prefix compatibility. The expanded SymPy certificate independently PASSes.

The optional actual-erasure-postprocessing method barrier is detailed in D's `ERASURE_POSTPROCESSING_RATE_BARRIER.md`. Its rational inner success probability is `1331/1875`, effective outer erasure probability `544/1875`, and physical coding-rate lower approximations `r<787/7500`. These codes hide from the actual complement's postprocessed Y, rather than from the full actual E. The displayed vanishing normalized Y leakage follows from the ordinary erasure-channel coding theorem plus finite-reference Winter continuity. The global E-to-Y loss is not identified with the prefix sum `Z_L`.

## Root coherent-error/CV interface — PASS

Audited `root/LEAKAGE_COHERENCE_AND_CV_BRIDGE.md`. The full AQEC relative entropy is correctly attributed to Zhao–Liu rather than presented as a new metric. The environmental coherence difference equals the true leakage, and, on singlet codes, the two separate coherences equal conditioned/unconditioned total correlations. The lower coherence budget uses only `S(B)≤L` and is correct.

For equal finite reference marginals, Winter continuity cancels `S(R)` and depends only on `log dim R`. It applies when the environment is embedded into a common bosonic space; no finite environmental dimension is required. The joint `T₂` error `8nε+2f(ε)` is correct for `dim R≤2^(2n)`. A full optimized net-gain transfer must also pay uniform local error budgets and requires product-consistent model channels; a single chosen-state approximation alone is insufficient.

The k-mode maximum-entropy bound `log D≤k g(E/k)` follows from positivity of relative entropy to the product thermal reference. The inversion `E≥k(D^(1/k)/e−1)` is correct, including the separately handled vacuum boundary. It is a necessary dimension/energy budget for the stated isometric uniform-code encoding, not an impossibility theorem for CV methods.

No all-block net-gain bound, true H counterexample, or capacity endpoint improvement has been established by these audited results.
