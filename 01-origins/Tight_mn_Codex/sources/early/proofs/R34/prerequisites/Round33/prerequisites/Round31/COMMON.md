# Round 31 common contract — 2026-10-25

## Model and goal

N_p=(1-p)id+(p/3)sum_{a=x,y,z}Ad_sigma_a, fixed arbitrary 0<p<1/4. Full singlet A_n=Inv_SU(2)((C^2)^tensor n), even n; d_n=Catalan(n/2), K_n=N_p^tensor n Ad_V_n, full actual Stinespring. t_K(rho)=2Ic(K,rho)-S(rho)=S(rho)-2 ell_K(rho), ell=I(R:E), R complete purification. a_n=max t_K, b_n=max_{tau on A_n tensor A_n}t_KK, G_n=b_n-2a_n. Both blocks actually noisy; all multiplicities retained. Inherited R-a_n/n=T_f(n)+sum_{j>=0}G_{2^j n}/(2^(j+1)n), explicit T_f only. No effective original G tail, no known new certified operational rate. Previous AI proofs are auditable research material, not externally verified axioms.

## Authoritative prerequisites and use

Main: prerequisites/Round30.md; all Round30 derivations available at /workspace/scratch/21532cc32238/tight_round30_20261025/agents/{finite,physics,entropy,scales,audit}.md. Round29 and older at their same workspace directories. Read relevant proofs, do not repeat all known lemmas. Root and agents write only their assigned files. No sub-subagents; root plus five workers.

## Exact current interfaces to VERIFY before use

1. For joint tau, local complete references include the other input and R. delta_i=a_n-t_K(tau_i), g=t_KK(tau)-2a_n=-I(A1:A2)+2(ell_1+ell_2-ell_12)-delta_1-delta_2. Joint near-optimality does NOT imply marginal near-optimality.

2. For output-unitary orbit K^U=Ad_U K, sigma=(id_R tensor K)psi, beta=Tr_R sigma, J_U=D(sigma^U||sigma)-D(beta^U||beta)>=0. Intrinsic m=inf{m:K^U<=CP mK}. Affine F_s=(1+s)K-sK^U, 0<=s<=1/(m-1), L=t_Fs-t_K. For interior: 0<=L-2sJ<=[max(1,m-1)^2/((1-s(m-1))ln2)]s^2, all input ranks/references/spectators. Boundary price integrable. Full support not a free uniform-in-n optimizer stability theorem.

3. Same actual instrument packing: w_j>=0, sum w_j K^Uj<=CP K, q=1-sum w>0, residual F=(K-sum w K^Uj)/q. Scalar input effects imply I(R:H)=0, q(t_F-t_K)=2I(R:H|B), hence sum w_j J_Uj<=I(R:H|B)<=ell_K. Same-input joint J<=local J with complete local reference. These facts do NOT compare different optimizer sets or yield lower observability. Arbitrary feasible dual gives packing UPPER bound, not leakage lower bound.

4. Actual Pauli identity theta=p/(3-p), q=(3-4p)/(3-p): N_p=theta sum Ad_sigma_a N_p+q id. For K^[j]=(N_p^tensor j tensor id^tensor(n-j))Ad_V, ell_j-ell_(j-1)=I(R:E_j|E_<j), [p/(3-4p)]sum_a J_ja(rho;K^[j])<=ell_j-ell_(j-1). Sum gives actual ordered response budget. Different profiles must remain different. Intermediate clean coordinates are paid comparison branches, not extra free communication. Output-Pauli response need not have same-K input-filter normal form.

5. Noise path u: p(u)=3(1-exp(-4u))/4, u_p=-ln(1-4p/3)/4, K_(n,u)=N_p(u)^tensor n Ad_V. Define mathscr J_n(u,rho)=sum_{j,a}J_ja and mathscr J_nn(u,tau) over 2n outputs. Fixed input d/du t=-2 mathscr J. Define underline J_n(u)=min_{rho in global Opt(a_n(u))}mathscr J_n(u,rho). Expected envelope a'_n=-2 underline J_n a.e. (forward noise uses MIN, not MAX). Starting a_n(0)=log d_n, t_K0K0(tau)=S(tau) yields candidate EXACT identity to audit:
g_n(tau;p)=-D(tau||pi_n tensor pi_n)+2 int_0^u_p[2 underline J_n(u)-mathscr J_nn(u,tau)]du.
Tau fixed through integral; local global optimizing state may vary. p=0 endpoint improper, CP Pauli ratio m<=3(1-p)/p gives integrable O(n log(1/u)) bound. This is reformulation, not an upper bound. Preserve sign cancellations; do not interchange infinite signed sums freely.

6. History tree: Q=K tensor K, average leaf bartau, C_T actual failure score costs, Q_T=sum reach probability I(R:Z_v|B_v,h_v), dS=S(bartau)-S(tau), chi_B/E Holevo for same leaf ensemble through fixed Q. Exact t_Q(tau)-t_Q(bartau)=C_T+dS+2(chi_E-chi_B)-2Q_T. For explicit legal local omega_i and C_loc=sum[t_K(omega_i)-t_K(bartau_i)], g(tau)<=C_T+dS+2(chi_E-chi_B)-2Q_T+Xi(bartau)-C_loc. Writing this is not progress without an actual comparison. Rank-opening local comparison allowed and must be paid/defined; efficient filters alone cannot open rank. Restart may require nonlocal bath identification; full final Bob CMI cannot replace sum of pre-return CMIs.

7. c_n=max Ic, beta_n=c_n-a_n, Gamma_n=c_nn-2c_n; G_n=Gamma_n+2beta_n-beta_nn, beta_n=min_rho[c_n-Ic(rho)+ell(rho)]. Alternative closure R-a_n/n=(R-c_n/n)+beta_n/n. No effective bound on either term known. Different flagged model F=(id directsum Delta_X)/2 has exact all-N A_N=N/2-sqrt(N/(2pi))+O(N^-1/2), G_N=(2-sqrt2)sqrt(N/(2pi))+O(N^-1/2). Auxiliary model only; no imported exponent.

## Work policy and deliverables

- Start with broad primary-literature retrieval across info theory, mathematical physics, operator algebras, nonconvex variational problems, sequential entropy and information spectrum. Read relevant theorem/proof assumptions, record exact scope.
- Main focus: integrated signed response comparison WITH external local reoptimization and quantum boundaries. General n analytic effort. No low-n optimizer scans, no arbitrary G_N<=CN^(1-eta) guesses, no extensive envelopes/special-case collections. One targeted diagnostic only if needed to falsify/check a concrete analytic step.
- Structural stall: state exact failed implication and pivot to a general mechanism; do not spend long on constants or corner cases.
- Each result: full model/quantifiers, proof formulas, edge/rank cases, source attribution (do not claim priority). Distinguish original model versus method-range counterexample. No p=1/5 criterion.
- Output agent file with definitions, new proved results, useful obstructions, precise remaining gap, literature actual reading scope. Send concise substantive progress to root; cross-check decisive statements with another worker.
- Closure acceptance: computable G_N envelope whose normalized dyadic tail is explicitly summable/vanishing; OR effective direct rate c/beta bounds; OR rigorous original-model obstruction to a specified mechanism. Mere renaming of unknown global maxima is not a certificate. o(N) alone is insufficient for a summable envelope.
