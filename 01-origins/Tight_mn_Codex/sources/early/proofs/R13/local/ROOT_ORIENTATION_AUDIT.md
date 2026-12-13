# Independent C audit of root/ORIENTATION_NORMAL_FORM.md

Audit scope: R1–R4 positive-spectrum model, R6–R13 support rotations and self-consistent optimum conditions. Spectral cleaning R5 is explicitly sourced from entropy branch; it was not independently reconstructed in this C audit. No numerical test is used as proof.

1. **Complement and Choi indices pass.** With M_{μ,(a,b)}=(F_μ)_{ba}, the μν matrix element of M(X⊗I)M† is Σ_{a,c,b}(F_μ)_{ba}X_{ac}overline{(F_ν)_{bc}}=Tr(F_μXF_ν†). The resulting H=M†M is the globally transposed Choi matrix under the displayed index ordering. Transpose, factor permutation, and isometric compression preserve the lower eigenvalue bound β=(2p/3)^L. Tr H=d follows from trace preservation. The CP lower comparison K−βTr(·)I_b is correctly normalized.

2. **Actual environment rank pass.** H≥βI makes M injective. C=M(W√s⊗I_b) is injective on its rb-dimensional domain. Thus E=CC† has rank rb and its positive spectrum equals that of C†C≥β(s⊗I_b). The rank-moving environment entropy is legitimately evaluated through this fixed-size positive matrix. No physical environment operation is claimed.

3. **Derivative constants pass.** Bob has ||B′||_1≤2h, ||B″||_1≤4h² and floor β. Environment spectral model has ||F′||_1≤2C h, ||F″||_1≤4C h² with C=db and floor β³ conditional on s≥β². The BKM quadratic form bound is ≤α^{-1}||Y||_2². Therefore the Bob part of |t″| is bounded by 8[ℓ+β^{-1}/ln2]h², and the environment part by 8[3Cℓ+C²β^{-3}/ln2]h², exactly matching R9.

4. **Legal gain pass.** The first derivative equals Tr[Z i[τ,H_τ]]. Its Hermitian trace-norm maximizing choice is Z=sign(i[τ,H_τ]). The all-θ bound R9 justifies a finite Taylor step θ=Γ/L, with score increase ≥Γ²/(2L). Logical unitary rotations remain inside the full actual singlet input domain, even though the physical error-correction normal form need not be preserved along the variation.

5. **Self-consistent condition pass.** For support-internal traceless changes, the omitted entropy derivative constant is proportional to identity and vanishes against the variation. The scalar in log τ+PH_τP=cP equals t(τ) after taking its τ expectation. The vanishing full commutator implies P is H_τ-invariant. Hence τ=2^{t(τ)}P2^{-H_τ}P and t(τ)=−log Tr(P2^{-H_τ}), as stated.

6. **Scope pass.** These conditions are necessary for an actual global maximum; they are not sufficient. The exponentially large smoothness constant is not presented as an asymptotic residual, and all flat hard inputs already pass the spectral-floor cleanup. The report explicitly retains the missing external comparison and accumulated-tail theorem.

Conclusion: PASS for the audited algebra and conclusions, conditional on the separately proved entropy-branch cleaning lemma where invoked.
