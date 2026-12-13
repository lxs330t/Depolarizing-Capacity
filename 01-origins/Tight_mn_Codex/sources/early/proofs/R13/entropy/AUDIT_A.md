# B independent mathematical audit of branch A

Audited source: `../variation/PROOFS.md`, after the branch's first complete delivery. This is an internal derivation check, not external peer review. I did not treat re-running the author's finite script as an independent proof.

## Checks passed

1. **Exact score remainder.** Expanding each entropy difference gives the input sign \(+D_A\), Bob sign \(-2D_B\), environment sign \(+2D_E\). The gradient is \(G=\log\rho-2K^*\log B+2(K^c)^*\log E\), up to a scalar. Its expectation equals the score. All three signs are consistent.
2. **Noncommuting mirror gain.** The logarithm of \(T_\gamma\propto2^{\log\rho+G/\gamma}\) gives \(\operatorname{Tr}(T-\rho)G=\gamma[D(T\Vert\rho)+D(\rho\Vert T)]\) without commutativity. Substitution yields A8; DPI yields the claimed finite gain. The orientation of the reverse relative entropy \(D(\rho\Vert T)\) in the certified residual is correct.
3. **Support safety.** A positive input on a fixed face dominates a multiple of every other state on that face, so both output supports contain all required directions. The true-environment rank/support theorem in B10 independently supplies the actual support for the Pauli channel. The mirror step preserves the input face.
4. **Smoothing loss and scaling.** The unflagged mixture entropy identity gives a score loss no larger than \(4\lambda\log d_A+3h_2\lambda\). Taking \(\lambda=(n+1)^{-3}\) on the joint input gives the asserted \(17/(n+1)^2\) loss. This controls normalization cost only, not the unknown compensation residual.
5. **External-product mixing direction.** Nearoptimality plus the mixture identity indeed gives A20 in the lower-bound direction. It cannot be turned into the desired joint-advantage upper bound without a separate estimate of the signed Holevo combination.
6. **Degradation curvature monotonicity.** With the degrading isometry \(B_1\to B_2F\), the loss is exactly \(2[S(F|B_2)+S(F|E_1)]\). Both conditional entropies are concave in the linearly varying output state, so the loss is concave and the later noisy score has larger second derivative. This proves whole-interval continuation of an endpoint curvature bound, including the complete true environment.
7. **K4 environment BKM formula.** With the Kraus/reshape convention B6, \(H=M^\dagger M=2\Gamma^T\). For the real physical singlet basis and real Choi state this is \(2\Gamma\); the Y direction's optional transpose changes its sign and leaves the quadratic form unchanged. The factor four in A28 follows from the two factors of two in the environment perturbation. The divided-log kernel and bit/natural-log normalization are consistent.
8. **Symmetry.** The two-dimensional singlet representation factors through the real standard representation of \(S_3\). Its conjugation action splits the real Bloch space into \(XZ\) and \(Y\); the former is irreducible and the latter carries the sign representation. Thus the two stated scalar checks cover all tangent directions.

## Limits retained

The exact real-branch definition of a score comparison is a mathematical map. A numerical routine must use certified intervals and deduct its declared evaluation tolerance; neither exact equality nor an eigenvalue threshold should be claimed uniformly decidable for all computable-real inputs. Branch B's buffered pruning B19a--B19e supplies one such careful implementation distinction.

The positive K4 curvature witness is a strict optimizer-geometry obstruction, not a capacity result. Mirror residual control, smoothing and a priori total trajectory improvement do not certify a global score gap. A12a also correctly shows that reliable flat codes can have negligible support-internal improvement while leaving the external-reencoding problem open.

Conclusion: the audited derivations are compatible with the shared model and with branch B's complete Gram representation. No proof of the missing external-local comparison or effective fusion-tail bound is present, and none is inferred from these checks.
