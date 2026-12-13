# Continuation: what remains open after Round 29

Read REPORT.zh.md first; all definitions and proofs needed below are there.

## Final task

Retain the original one-way noisy-EPR / actual depolarizing / complete-singlet model. R→=lim a_n/n and R→−a_n/n=T_f+Σ_j G_(2^j n)/(2^(j+1)n) are inherited operational reductions; T_f has an explicit vanishing bound. No effective modulus for the G tail has been proved.

## New tools now available

For physical permutation involution X, its actual weighted bath right lift satisfies TW=WX. The balanced instrument has Kraus c(I±εT)/√2 and cε√(M²−T†T). Both successes are K; failure probability is η=ε²(M²−1)/(1+ε²M²). Failure input is unchanged and Ff=(M²K−K Ad_X)/(M²−1). K=D_U Ff with D_U=((M²)id+Ad_U)/(M²+1), so same-input score gain, with any spectator, lies in [0,2h2(1/(M²+1))]. Raw Xi does not increase under this failure deconvolution, but its local optimized value also changes.

The same actual direction produces finite local success credit D1, exact steering credit D2 on block2, and joint success response D12. Xi_root−avgXi_success=D1+D2−D12. For joint gap Δ12=b_n−t_joint(root), −η e(M)/q_s <=D12<=Δ12. At an exact joint maximizer, −η e(M)/q_s<=D12<=0. No assumption of separately optimal marginals is made.

Finite first-failure trees allow all success signs and noncommuting directions. With M>=M0>1, I(fullreference:H)<=4/(M0²−1) P_fail. Each failure leaf returns to K at the same input, after absorbing the path polar unitary, with entropy cost e(M). Joint near-optimality and complete physical crossed-boundary stability follow without free memory collapse.

An iid finite family yields explicit return R_T=ηΣ_(j<T) S^j+S^T, S=c²(id+ε²P). Infinite return is (M²−1)(M²id−P)^−1, a geometric shuffle resolvent. Actual posterior ensemble score can be replaced by t_Q(R_Tρ) with error <=3[g(m_T)+m_T H(μ)+κP_fail], m_T=P_fail/(M²−1), for any fixed Q and arbitrary quantum spectator. This does not extend to external reoptimized σ_h.

## Precise missing bridge

The main object is the crossed physical increment θ_L=2S(B2|B1)−2S(E2|E1)−S(A2|B1E1). It equals a common-memory term plus 2I(B2:E1|B1)−2I(E2:B1|E1). The two boundaries are outputs of the same actual noise; do not replace them by arbitrary free memory.

Need a new actual weighted-kernel comparison/selection rule: when net positive joint benefit remains after explicit local comparisons, find finite probes or comparison inputs from the same error relation that pay it, or uniformly control the part they cannot select. The error must have a computable cumulative budget. Do not prescribe an unsupported power law.

Equivalently, under the known symmetry deconvolution, compare local reoptimization response a(Ff)−a(K) with joint response at the competing input, without leaving a(Ff) or G(Ff,K) as unknown terms in a claimed closed upper bound.

## Constraints that remain important

- Exact certificate cancellation: total bound equals root joint score minus selected legal local comparison scores plus explicit nonnegative conversion slack. More history by itself does not improve the bound.
- Returned average is close to identity: half diamond distance <=1/(M0²−1); expected shuffle count before stopping <=1/(M0²−1). Thus the resolvent is not the old fully mixed terminal channel.
- Rare selected comparators can have large improvements even when average record information is small. Do not use an average entropy bound to rule out deterministic best-leaf selection.
- No local Gibbs/gradient certificate gives global near-optimality: actual model has high-rank positive-score nonglobal local maxima; even fullrank Gibbs fixed points can be suboptimal.
- Ordinary raw Hermitian reconstruction variance cannot be paid only by a local score deficit; only a signed, score-calibrated joint comparison could work.
- Full quantum-memory observable extension has a nontrivial memory-algebra nullspace. Plain scalar variance coercivity does not lift unchanged.
- Even common-memory anchored complete relative-entropy order need not tensorize t=2Ic−S; crossed contexts matter. Erasure examples are method tests, not actual K_n counterexamples.
- Global cross-adaptive trees justify joint payment, not automatically a sum of two local deficit bounds.
- An O(log n) history replacement error is not a G_n bound; an o(N) pointwise bound need not give a summable dyadic upper envelope.
- No broad numerical scans, small-n envelopes or p=1/5 criterion were used. Next work should target the core comparison, not repeat these auxiliary results.
