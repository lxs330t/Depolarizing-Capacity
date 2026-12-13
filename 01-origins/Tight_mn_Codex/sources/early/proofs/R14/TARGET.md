# Round 14 frozen target: fixed error weight and a common local comparison

Status at start: final one-way tight sup m/n OPEN; no new capacity bracket is inherited from Round 13. The historical operational reduction is an inherited premise, not a fresh proof in this round.

All information is in bits; log=log_2, ln is natural. Total nonidentity Pauli probability p lies in any declared computable compact I inside (0,1/4). No point such as p=1/5 is a proof criterion.

\[
\mathcal N_p=(1-p)\operatorname{id}+(p/3)\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\quad
A_n=M_{n,0},\quad d_n=\mathrm{Cat}_{n/2},\quad
K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\]
The two-block input domain is A_n tensor A_n, not all A_{2n}. R is a complete purification and E the genuine whole complement. Define
\[
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),\quad
a_n=\max_\tau t_{K_{n,p}}(\tau),\quad
b_n^{(2)}=\max_\tau t_{K_{n,p}^{\otimes2}}(\tau),\quad
\mathcal G_n=b_n^{(2)}-2a_n.
\]
Inherited: R(p)=sup m/n=lim a_n/n=Q(N_p). Already G_n/n tends to zero qualitatively. Needed: an effective accumulated residual, not that qualitative limit alone.

## Shared fixed-weight construction to audit first

\[
N_{n,k}=\binom nk3^k,\quad q_k=\binom nkp^k(1-p)^{n-k},\quad
\mathcal C_{n,k}(X)=N_{n,k}^{-1}\sum_{|P|=k}PV_nXV_n^\dagger P^\dagger,
\quad K_{n,p}=\sum_kq_k\mathcal C_{n,k}.
\]
\[
\overline K_{n,p}(X)=\sum_kq_k\mathcal C_{n,k}(X)\otimes|k\rangle\langle k|_Z.
\]
Claim to verify, not merely quote: for every input,
\[
0\le t_{\overline K}(\tau)-t_K(\tau)
=2I(R:Z|B)\le2H(q)\le2\log(n+1),
\quad t_{\overline K}(\tau)=\sum_kq_kt_{\mathcal C_{n,k}}(\tau).
\]
The two-block flag costs at most 4H(q). The optimized gaps obey |G_n-Gbar_n|<=4H(q). These identities retain all within-weight quantum coherence, multiplicities, and a single common input across weights. They do not prove degradability or additivity. The original stationary/spectral normal form must not automatically be assigned to flagged-channel maximizers.

## Main target

For each ORIGINAL joint maximizer tau_* not already paid by explicit original local baselines, construct lawful local inputs sigma_1,sigma_2 from an explicit finite procedure/list, without an unknown local-optimizer oracle, such that
\[
t_{\overline K^{\otimes2}}(\tau_*)
\le t_{\overline K}(\sigma_1)+t_{\overline K}(\sigma_2)+r_n(p).
\tag{F}
\]
It is enough to prove this on an explicit necessary-condition class containing original maximizers, with paid exclusions. Need an explicit, uniform, effective fusion budget
\[
\sup_{p\in I}\sup_{\text{actual fusion paths}}\sum_i r_{m(L_i)}(p)/L_i\le E_r(N)\to0.
\]
Sufficient test scale: r_n<=C_I n^{1-alpha}, alpha>0, known threshold; this is a target, not a prediction. Merely existential reformulations of G<=r or more accurate kernels do not count as global converse progress.

## Prior results and exclusions

Read research_round13/root/BRIDGE_AND_TAIL.md, report/OVERVIEW.zh.md, root/ORIENTATION_NORMAL_FORM.md, entropy/SECOND_PASS.md, local/SECOND_PASS.md and audit/FINAL_ROUND13_AUDIT.md as relevant. The final archived source is output/Tight_Rate_Round13_Entropy_Geometry_20261020.zip.

- Lossless spectral pruning and lawful finite updates are proved for the original positive-Choi physical embedding. Their constants may be exponential.
- Fixed-actual-marginal BS correlation =log sum_i 1/lambda_i and its difference from target leakage is >=2t. This excludes o(n) fixed-marginal BS replacement on all positive-rate nearoptimizers, not all Renyi or RLD/BKM tools.
- Pure-core external comparison has residual <=4log chi; mixed core keeps a full-reference J0. No universal small-core normal form.
- Positive extensive original stationary traps are real and externally paid. Small gradients do not certify global optimality.
- A degradable erasure benchmark has strictly nonadditive finite tilted score; ordinary Ic additivity does not imply tilted-score additivity.
- Whenever a certified local baseline is >=cn, an unpaid input has rank>2^{2cn}; high-rank structures matter.
- Actual shifted fusion uses L/2<=m(L)<=3L/4 for L>2N, N>=4096. Technical e_n<=(n+1)^-2 costs <=108/(37N^3). Flag cost 4log(n+1) has tail <=(4/N)[3log(N+1)+12log(4/3)].

## Branch ownership and deliverables

A operator: research_round14/operator. Actual fixed-weight/full-singlet representation and a nontrivial inequality feeding F; retain all multiplicities, not scalar moments alone.
B entropy: research_round14/entropy. True Umegaki/BKM signed finite comparison, preserve all noncommutative defects; audit support singularities introduced by flagging.
C local: research_round14/local. Construct common local candidates and coverage or a finite obstruction; no separate input per error weight.
D audit: research_round14/audit. Attack all claims including the shared reduction, high-rank coverage, uniform p and accumulated tails; distinguish a candidate-list counterexample from a capacity converse counterexample.

Each branch must FIRST search broad PRIMARY literature in and outside the usual field, read relevant primary text, record exact applicability and gaps in LITERATURE.md, then give detailed self-contained formulas in PROOFS.md. Include STATUS.json with PROVED / CONDITIONAL / OPEN / FALSE claims. Numerical samples only suggest, certified finite tests do not prove all n,p. Send early significant findings, especially errors, to the root and affected branches. Internal model agreement is not a mathematical proof or a priority claim.

Use common symbols. No branch edits outside its directory without coordination. Root owns integration and final delivery. Concrete new results or well-scoped obstructions are welcome; never assert closure without all quantifiers and the effective tail.
