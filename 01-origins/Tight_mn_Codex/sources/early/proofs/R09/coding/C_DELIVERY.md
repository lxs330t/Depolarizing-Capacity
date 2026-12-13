# C delivery to root: legal local generation extraction

Status: proved finite-dimensional extraction theorems and explicit restricted-domain converses; main all-code H still open. Internal independent audit by D: PASS, including normalizations and constants. Main detailed proof: `LEGAL_LOCAL_EXTRACTION.md`. Rational validation: `certify_legal_extraction.py`; `python -S ...` PASS, certificate `legal_extraction_certificate.json`.

## Main proved statement

For fixed normalized output sigma_RB, dim R=M, the optimal LEGAL Bob-decoder overlap is

    f_M(sigma)=max_{Q>=0,Tr_R Q=I_B/M} Tr Q sigma
              =min_{Y>=0,I_R tensor Y>=sigma} Tr Y/M.

Product primal and dual give EXACT tensorization on fixed product output states, with ARBITRARY entangling joint Bob decoder included. This does not tensorize after joint encoder optimization.

Let a legal joint generation output omega have F>=f0=15/128 and target M=M1M2. If there is an explicit sigma in the convex hull of PRODUCT LEGAL local channel outputs with D2(omega||sigma)<=u, binary relative entropy gives q>=2^{-(u+1)/f0}. Tensorization and selecting an actual product-input term give two legal local generation schemes with product success>=q and each success>=q. Input factors may be made pure by selecting a preparation component before channel use.

The MAIN, weaker decoder-aware version applies this relative entropy comparison AFTER the SAME actual joint decoder D: compare omega_dec to (id tensor D)(the legal product-output hull). Its points can be entangled across R1C1:R2C2, but an explicit preimage mixture of product LEGAL local inputs is required. Binary target testing plus the PRE-decoder product SDP proves the same local extraction. This handles irrelevant pure factors whenever D discards them. Uniform coverage remains open and the cone definition alone is not new progress toward H.

For pure input xi, its Schmidt-diagonal separable state has D2(xi||sigma_in)=S(xi_(R1A1)). This is a sufficient certificate by data processing. Do not assume that minimizing this entanglement entropy over reference decompositions is easy or that every actual good code has small entropy.

The ordered-domination variant xi_tilde<=kappa sigma_sep, trace distance<=epsilon, gives product local success>=(F-epsilon)/kappa and better constants when a max-relative certificate is available. A small decoder robustness/factorization is NOT needed.

## Connecting a flat score to the interface

Round 8 gives log M>=t-16 and F>=15/64. A completely proved shortening lemma maps arbitrary M to L=2^floor(log M), losing <1 bit and retaining F>=15/128. It uses initial-state selection, not post-channel conditioning. Factor L into two near-balanced powers of two. Thus sum log M_i>=t-17.

Applying the inherited local amplifier and root's new B*_n(p) gives

    t<=2b_n+35+v+4B*_n(2^-v)+8log(2n)+2c_(d_n),
    v=(u+1)/(15/128).

Every structural class with u<=C n^alpha, ANY fixed alpha<1, has an explicit effectively summable score converse, using root's discrete image polynomial. This is a conditional class theorem, NOT the all-code converse.

For max-relative kappa<=n^c with epsilon<=15/256, the simpler expression is

    t<=2b_n+17+2A_s(n), s=ceil(c)+3.

## Why the raw normalization is too strong

On physically disjoint singlet factors, pad arbitrary active codes by a PURE entangled singlet spectator |Phi_r>. It contributes zero t under every channel, so product pure local padding gives EXACT comparison. Nevertheless every purification has raw cross-cut kappa>=r; at trace smoothing epsilon, kappa>=r(1-epsilon), independent of the reference basis/factorization. Positive-score versions follow if a positive flat active seed is established; algebraic obstruction itself needs no positivity assumption.

D strengthened this: actual 4-qubit singlet EPR spectators retain OUTPUT relative entropy of entanglement at a positive extensive rate. So even the raw output legal-hull relative-entropy cost cannot be o(n) uniformly on all flat codes. See D's actual Pauli/filter certificate.

It is legitimate to weaken the C2 comparison by passing BOTH actual omega and legal product-output hull through the SAME joint decoder D before comparing relative entropy. The binary target test still implies the same local extraction. This ignores spectators whenever D ignores their noisy outputs. The post-decoder hull need not be separable, but its explicit product-LEGAL-input preimages must be certified. This refinement is a possible bridge, not uniform coverage; no mere cone definition proves H.

Do not strip an abstract logical pure factor after arbitrary local logical unitaries: K_n need not commute with those unitaries. Exact stripping proved here needs physical disjoint-factor memorylessness, or an explicit decoder-discard equivalence.

## Additional rigorous class

If P is an orthogonal direct sum of r PRODUCT local flat-code subspaces, t_joint(pi_P)<=2b_n+H(relative ranks)<=2b_n+log r. Trace-distance epsilon perturbation adds at most14 epsilon n+5h2(epsilon). This is a generic entropy expansion, not actual-noise special geometry, and does not cover entangled flat subspaces in general.

## Primary provenance

- Koenig-Renner-Schaffner0807.1338v2, Theorem2 (decoder min-entropy), independently reproved normalization.
- Steiner quant-ph/0304009v2, Theorem3; Vidal-Tarrach quant-ph/9806094 (pure robustness), independently reproved phase-average/witness.
- Jain-Sen-Radhakrishnan0807.1267 Theorem1 and Anshu-Devabathini-Jain1410.3031v4: direct-sum/compression are ENTANGLEMENT ASSISTED, no free import.
- Beigi-Tomamichel2609.11771 current v2, no withdrawal in checked record; used through audited inherited Round8 amplifier, not as a finite-block capacity modulus.

All source URLs and full scope are in the detailed note. No originality-priority claim for generic entropy/SDP ingredients.
