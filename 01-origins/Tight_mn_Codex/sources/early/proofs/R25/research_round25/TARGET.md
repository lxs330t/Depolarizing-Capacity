# Round25 — actual G tail via signed entropy curvature

Date 2026-10-23. User authorizes sustained four-agent work, broad PRIMARY literature first, rigorous derivations and independent certificates. Main target: explicit effective vanishing bound on T_G, not merely identities or terminal mixing. Do not invent success if the main inequality stays open.

## Frozen physical model
p is TOTAL nonidentity Pauli probability: N_p=(1-p)id+(p/3)sum_a Ad_sigma_a, p in an arbitrary declared compact I inside (0,1/4). Even n; A_n is the COMPLETE n-qubit singlet, dim Catalan. V_n embeds it physically. K=K_(n,p)=N_p^tensor n Ad_Vn, with a fixed COMPLETE true complement Kc. Full purifier retained.
t_K(rho)=2S(B)-2S(E)-S(rho)=S(rho)-2I(R:E)=2I(R:B)-3S(rho).
a_n=max_rho t_K; b_n=max_tau t_(K tensor K); G_n=b_n-2a_n>=0; f_n=a_(2n)-b_n>=0.
Inherited operation reduction R=lim a_n/n and exact R-a_n/n=T_f+T_G, T_G=sum_j G_(2^j n)/(2^(j+1)n). T_f has an explicit vanishing bound. Qualitative T_G->0 is inherited; a computable convergence modulus independent of unknown R remains OPEN.

## Support-safe common master statement
For tau on A_n tensor A_n, tau_i its marginals, delta_i=a_n-t_K(tau_i), beta=tau_1 tensor tau_2, X=tau-beta, rho_s=beta+s X, F=K tensor K.
Xi(tau)=I(A1:A2)+2I(E1:E2)-2I(B1:B2).
EXACT G_n=sup_tau[Xi(tau)-delta_1-delta_2]. Target Xi<=delta_1+delta_2+h_n; or Xi<=(1+eps_n)(delta_1+delta_2)+h_n with explicit eps,h/n tending to zero sufficiently for dyadic summation. Since delta_1+delta_2<=8n, latter gives G<=8n eps+h. Uniform all tau and p in I unless restrictions and their coverage errors proved.

BKM metric in BITS: J_omega(Y)=(1/ln2) integral_0^infinity Tr[Y(omega+u)^-1 Y(omega+u)^-1]du on common supports.
Signed kernel q_s=J_(rho_s)(X)+2J_(Fc rho_s)(Fc X)-2J_(F rho_s)(F X).
EXACT Xi=integral_0^1(1-s)q_s ds. At s<1 input faithful on supp(tau1) tensor supp(tau2); output supports fixed. First derivative vanishes because partial traces X=0 and beta product. Endpoint singularities require proof, not lambda_min assumptions.
Important: this exact integral alone is not a new upper bound. Need actual K weighted structure to bound its excess, or a physically meaningful obstruction and revised path.

## What remains known and forbidden shortcuts
Read research_round23/root/INTEGRATED_RESULTS.zh.md (especially sections 2-5,7-9); TARGET.md; relevant path conditioning/, kernel compensation/, regret/, audit/ PROOFS.
R23 logical-price Bregman inequality is equivalent support-safe master; gradients positive but curvature tensorization not controlled. Quantum-memory boundary cut price P_R-P_C has NO fixed sign. Nonlocal quantum cut of one-bit entropy can create extensive correlations. Full reveal has zero input tilt but extensive conditional optimizer regret. Low-information Pauli flags pay actual logical price AND external optimizer adaptation at O(sqrt(n I) log n), but remaining conditional G is unknown. A flag depending only on Pauli error needs linear I(P:F) to make actual singlet channel degradable. No free flags to Bob, no substituting original K for conditional residual channels. No pointwise positivity from ordinary DPI of signed combination. Purely positive input/receiver/environment terms separately can be extensive. Retain common-root compatibility and signed cancellation. p=1/5 is ONLY a diagnostic.

## New terminal result R24 (not a converse)
See output/Singlet_Class_Randomization_Sharp_20261023.md and research_round24/root/certificate.py.
Class shuffle P_[g] covariant: diamond distance = trace norm Choi /d, MEI attains. Average over uniform permutations ~0.7414897623/n. Long cycles: P_(n)=T-Pi_(n-3,1^3)/r3, exact finite diamond gamma_n~sqrt(8/pi)n^-3/2. Independent k times gives r3^(1-k)gamma_n. Type(n-3,3) has sparse 3-mode residual and O(n^-2) upper bound. These are different laws from the original Poisson swap walk; do not replace paths for free. Terminal flattening only makes W(t)=G+small, never bounds initial G. Do not spend main compute optimizing randomization further.

## Roles and deliverables
A path/: support-safe curvature, exact length reduction preserving physical channel and memory, whole-path integration and boundary errors.
B kernel/: actual Pauli weighted operator/BKM comparison exploiting full singlet, all-n structure; numerical candidates only if certificated and parameter scope clear.
C regret/: relate positive integrated curvature to legal EXTERNAL local comparisons; amortized potentials with no hidden G/R. Constrained approximate tensorization and pathwise root compatibility.
D audit/: attack candidates with actual high-rank, near-singular, cross-block entangled states; independent analytic/rigorous finite certificates. Literature scope and inherited equivalences also audit.
Each: PROOFS.md, LITERATURE.md, STATUS.json; code/certificates as meaningful. Own only your folder; shared root files by root. No Library uploads from agents. Send useful findings promptly, then continue deeper. No additional agents without coordination; four roles already authorized. Primary literature first, cross-domain mechanisms encouraged. Separate existing theorem, current derivation, conjecture and numerical evidence. Negative result on a stronger candidate is not a counterexample to T_G. Main success: explicit effective T_G; else precise first remaining physical inequality and substantive new positive/negative theorems.
