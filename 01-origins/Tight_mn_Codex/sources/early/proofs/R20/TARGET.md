# Round20: actual conditional correlation, local reoptimization, and the gain tail

Date: 2026-10-22. User explicitly authorizes sustained four-agent research, broad primary literature first, rigorous derivations, independent checks, and readable symbols. Complete actual work, not a plan. Effective actual G tail and analytic tight rate remain OPEN unless proved.

## Frozen model

All entropy logs base2. N_p=(1-p)id+(p/3)sum_a Ad_sigma_a; p is TOTAL nonidentity Pauli probability, p in declared compact I subset (0,1/4). n even. A_n=M_(n,0) COMPLETE physical singlet; K_(n,p)=N_p^tensor n Ad_Vn. Whole true bath E and full input purifier R.
t=2Ic-S=S-2I(R:E); a_n=max on A_n; b_n=max on A_n tensor A_n; G_n=b_n-2a_n>=0. A_n tensor A_n is not A_(2n). f_n=a_(2n)-b_n>=0. Inherited R=Q(N_p)=lim a_n/n.

Exact tail R-a_n/n=sum_j (G_(2^j n)+f_(2^j n))/(2^(j+1)n). Fusion tail explicit O(sqrt(log n/n)); full quantum Gaussian COUNT error explicit O(log n/n). G_n/n->0 qualitative already known; need an EFFECTIVE tail, not qualitative Fekete again.

Exact fixed-input correlation contribution Xi=I(A1:A2)-2I(B1:B2)+2I(E1:E2), evaluated in each legitimate experiment. With delta_n(rho)=a_n-t_K(rho), G_n=max_tau[Xi-delta_n(tau1)-delta_n(tau2)]. This is a shared interface, not a proof.

Read research_round19/CURRENT_RESULTS.json, report/OVERVIEW.zh.md, audit/FINAL_AUDIT.md and relevant PROOFS.md. Existing stopped actual pair deletion: pi_n=(n+2)/(4(n-1)), mean steps<=4, Delta a<=8, Delta b<=16. For untouched Y,Z, I(Y:H|Z)<=g_n=h2(pi)/pi<3.246; does NOT condition on terminal Bob. Global weighted deficits survive each stop with O(1) cost, not each history and not marginal nearmax. Bayes branches eta_h and physical shortened sigma_h isospectral; their polar isometry is NOT free noise covariance.

Actual pair bath envelope chi_p(s) positive; stopped cost C=kappa_(n,p)-F(tau), F>=0. For exact independent local and joint optimizers: Delta G=2(F_loc+D_loc)-(F_joint+D_joint). Common scalar pair cost cancels. Need RELATIVE comparison/cumulative budget, not improve kappa or say each F>=0.

Optimizer-support relative-entropy gap identity is exact but variational; no automatic quantum-memory amplification or external optimizing-center transport. Common-center W/J legality already closed, but their separate lower bounds cannot be subtracted and variational W bound saturates.

Actual-domain no-gos: unrestricted retained-n restart eigenvalue r_n=(n^2-2n+4)/(n^2+6n-4)->1; probes not nearmax certified. All-o(n)-nearmax absolute O(log n) memory fails by padding; does NOT refute exact/constant-deficit selection. Pure entangled A4 inputs refute raw joint-to-marginal reward domination without local deficits, but not capacity. No fixed p=1/5 proof criterion.

## Main acceptance

Prove actual tail T_G(n,p)<=eps_G(n,p)->0, all constants/onset explicit; or a new useful actual physical inequality which connects to it. One sufficient (not required) target: G_(2n)<=theta G_n+C n^beta with 0<=theta<2,beta<1 and explicit uniform compact-I constants. Then T_G<=G_n/((2-theta)n)+C n^(beta-1)/((2-theta)(2-2^beta)). A direct summable potential or noise-buffered closure also counts. Analytic closed capacity additionally needs matching saturation.

Do NOT hide G or R or unknown nQ-a_n in a potential/error. Do NOT confuse raw small commutators/HS defects, classical error count, stationarity, or exact kernels with a physical converse. No universal all-input mixing/weak-memory hypothesis. Try at most two physical candidate mechanisms at once; attack promptly, then repair precisely or move on.

## Ownership

A selection/: reachable conditional family, weighted nearoptimal/deficit stability, lawful optimizer selection; seek a NEW lemma beyond previous O(1) mean deficit. Keep arbitrary quantum memory and small support/rare-branch costs. Can study optimizer re-centering if needed.
B kernel/: actual weighted conditional receiver/bath comparison on that family, response/noise-window and same-shell coherence; seek a relative bound beyond variational tautology. Preserve complete multiplicities and full bath.
C scale/: external local reoptimization and cross-scale budget, connect candidate from A/B/root to explicit G tail; explore amortization/decomposition/variational duality across fields. Do not merely restate G.
D audit/: independent counterexample search and proof audits, actual high-rank/nearmax/padding/slow modes, certify parameter ranges and quantifiers. Independently investigate one promising mechanism, not only objections.
Root root/: literature across quantum channel comparison, entropy production, statistical mechanics, computability/variational duality; derive independent candidate, integrate and verify. Own literature/, verification/, report/ and final packaging.

Agents own only their subdirectories. Each delivers PROOFS.md, LITERATURE.md (primary theorem actually read, exact scope and applicability), STATUS.json and reproducible checks where warranted. All numerical discovery distinguished from rigorous proof. Send substantive interim result before final; persist past first obstruction. Ask root early if a different branch's lemma is needed. No uploads by agents.
