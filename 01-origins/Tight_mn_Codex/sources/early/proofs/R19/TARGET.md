# Round19 — stopped deletion, full signed credit, and actual joint-gain control

Final-status note: this file is the opening contract and records candidate constants before the sharp binary-SWAP proof. The initial 32/64 bounds below are superseded by proved 8/16 bounds. CURRENT_RESULTS.json, report/OVERVIEW.zh.md and audit/FINAL_AUDIT.md give the final proven statements and OPEN conclusions.

Date: 2026-10-21 Asia/Shanghai. User explicitly authorizes sustained four-agent research, PRIMARY LITERATURE FIRST across fields, complete rigorous formula derivations, independent attack, and readable symbols. Do the actual derivations, not only a plan. The final one-way noisy-EPR tight sup(m/n) is OPEN. Do not claim effective convergence merely from a renamed exact objective.

## Frozen model and inherited results

All entropy logs base2 unless ln. N_p=(1-p)id+(p/3)sum_a Ad_sigma_a, p TOTAL nonidentity probability, p in arbitrary declared compact I inside(0,1/4). n,m even. A_n=M_(n,0) COMPLETE singlet, K_(n,p)=N_p^tensor n Ad_Vn. Full input purifier R; true WHOLE environment E.
t_K=2Ic-S=S-2I(R:E)=2I(R:B)-3S(R).
a_n=max t on A_n; b_(n,m)=max t on A_n tensor A_m; b_n=b_(n,n); G_n=b_n-2a_n.
A_n tensor A_n is a proper subspace of A_(2n). Input inclusion gives a_(2n)>=b_n>=2a_n.

Read research_round18/CURRENT_RESULTS.json, RESUME.md, root/INTEGRATED_FINITE_REDUCTION.md, bridge/PROOFS.md C18.27–28, audit/FINAL_AUDIT.md. Prior full foundations in research_round17 and research_round18.

Inherited: R(p)=Q(N_p)=lim a_n/n; original nearmax leakage=o(n) with NO EFFECTIVE MODULUS. Dyadic G summability already follows from exact nonnegative telescoping, not a new result. gamma_n=min(2H_n,32(n-1)/(n+2)), Delta a<=gamma_n, Delta b<=2gamma_n. Same-length fusion f_n=a_(2n)-b_n in[0,D_n], D_n/(2n)<=72sqrt(log2(n+1)/n). Same-length ordinary score gap u_n-a_n<=80sqrt(nlog2(n+1)). Gaussian COUNT channel keeps full operator shells and has |t-tG|<=Z_n=7log2(3n)+2log2(n+1), |G-GG|<=4Z_n. All technical tails explicit; actual gain tail OPEN.

## Common proposed mechanism to formalize/check first

Uniform random physical pair C. P_C=(I-Swap_C)/2, Q_C=I-P_C. On full A_n, sum_C P_C=c_n I, c_n=n(n+2)/8, M_n=binom(n,2), pi_n=c_n/M_n=(n+2)/(4(n-1)). Success P: remove pure pair singlet and enter A_(n-2). Failure Q: spin1 completion returns exactly the triplet-projected input in same A_n, up to canonical pair relabeling (pair irrep multiplicities are1).
Proposed stopped input-comparison instrument repeats fresh uniform random pairs until success. For ANY conditional input the coarse success chance is pi_n, hence T geometric and ET=1/pi_n<=4. Keep COMPLETE pair/outcome transcript, full conditional R and original actual N_p evaluation. This is a comparison of legal inputs, NOT a repeated free Bob measurement protocol.

Proposed exact one-step ledger for a full pure input R A_n (or R A_n A_m), B_- denotes all Bob outputs except current pair; J in{0,1} is virtual INPUT spin flag on pair; B'_C is newly completed pair in j1:
 t(tau)=sum_j p_j t(tau_j)+Lambda_C,
 Lambda_C=2I(R:B_C|B_-)-I(R:J)-2I(R:J|B_-)-2p1 I(R:B'_C|B_-,J=1).
The FIRST CMI is evaluated on original output; flag/completion terms on their own compatible extensions of the common RB_- marginal. Do NOT put all these systems into a fictitious simultaneous state. Each tau_j is a legal pure-reference branch. Bounds claimed: -11<=Lambda<=8.
Stopping should give t(tau)=E t(tau_out)+C(tau), C=E sum_(r<=T)Lambda_r<=8/pi<=32; finite truncation has geometric tail, full transcript entropy O(log n). Uniform coarse success/failure flags can be coupled across inputs; detailed conditional pair records cannot be assumed identical.

For local optimal input define Dloc=a_(n-2)-E t(out)>=0, hence Delta a=Cloc-Dloc. For joint optimal input delete one pair from each block to output A_(n-2)^tensor2; Djoint=b_(n-2)-E t(out)>=0, Delta b=Cjoint-Djoint. Then Delta G=(Cjoint-Djoint)-2(Cloc-Dloc). This is ACCOUNTING, not yet a physical bound. Weighted output nearmax deficit should be <=epsilon+32 locally and epsilon+64 jointly; no claim each branch nearmax.

## Main research burden

Can actual depolarizing weights/full quantum shell structure force useful compensation in stopped JOINT cost versus lawful external LOCAL reoptimization? Find new physical inequality, not only a more precise representation. Global nearoptimality is available; marginal nearoptimality is NOT.
Acceptable substantial outputs: an actual internally reachable finite theorem paying strong-correlation credit; a rigorous actual-domain obstruction that identifies a missing state variable; or a full effective gain/noise-buffer theorem. A fixed theta<2 in G_(2n)<=theta G_n+C n^beta(beta<1) is a sufficient acceptance criterion, NOT an assumed mechanism or a necessary target. Logarithmic summable budgets also count. A buffered b_n(p)<=2a_n(q_delta)+r_I with explicit summable r also counts; total multiscale noise drift must be budgeted. Analytical tight formula needs a matching achievable construction in addition to effective regularization.

## Ownership and workflow

A renewal/: formal stopped CP instrument, reference/history bookkeeping, signed ledger and nearmax deficit propagation. Then identify one genuinely useful consequence beyond constant increments.
B physical/: actual weighted kernel/conditional information compensation. Use renewal instrument as common object; at most2 candidate physical estimates. Primary source search first (entropy tensorization/complete MLSI, amortized info, recoverability, operator intertwiners). Must state any divergence/source restrictions.
C bridge/: lawful local comparator rules and potential/cross-scale closure; test actual mechanism supplied by A/B or root, derive explicit tail only when its physical premise is proved.
D audit/: independent proof and counterexamples, actual internal high-rank/rare branches, full signed budgets, exact certificates. Prioritize verifying stopped ledger before attacking an actual candidate.
Root root/literature/verification/report/: independent operator/restart mechanism, integration, source verification and final reproducible artifacts.

Each agent owns only its subdirectory; no uploads. Deliver PROOFS.md, LITERATURE.md (theorem/section actually read, transfer limitations), STATUS.json, exact certificates where useful. Broad PRIMARY literature FIRST. Send first substantive findings promptly; continue past a first obstruction, but avoid unrelated extra projects. Every theorem: all quantifiers, support, p interval, explicit constants, norm and finite error. Keep rare branches weighted. Independent agreement alone is not evidence. Final capacity, effective physical gain/buffer, new numerical interval stay OPEN unless independently proved.

## Known pitfalls

Do not use unknown nQ-a_n or unknown leakage modulus for effective errors. No fixed p=1/5 criterion. No input ensemble from Bob posterior without proof. No fixed-cut universal spin weights (only averaged-cut then choose ONE score-preserving permutation). Flat quantum memory not classical/weak; external flat-memory linear counterexamples are not internal nearmax examples. Canonical cross-p E support may rotate; pinching has log information cost and correct paired channel. BS is not Umegaki. Petz no poly(n) uniform reference stability, fixed-n continuity preserved. Pointwise vanishing Delta G may be overstrong; allow signed multi-step cancellation.
