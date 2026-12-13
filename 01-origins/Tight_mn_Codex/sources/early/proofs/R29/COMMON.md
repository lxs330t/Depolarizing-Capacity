# Round 29 shared contract — 2026-10-24

Actual channel: N_p=(1-p)id+(p/3)sum_{x,y,z}Ad_sigma, 0<p<1/4. A_n=Inv_SU2((C^2)^tensor n), all multiplicities. K_n=N_p^tensor n Ad_Vn. Full actual complementary bath retained; both blocks actually noisy.

t_F(rho)=2S(F rho)-2S(F^c rho)-S(rho)=S(rho)-2I(R:E), with complete purifier. a_n=max t_K; b_n=max t_(K tensor K) on A_n tensor A_n; G_n=b_n-2a_n. Do NOT confuse A_n tensor A_n with A_2n.

Xi_(F1,F2)(omega)=t_joint(omega)-t_F1(omega1)-t_F2(omega2)=I(A1:A2)+2I(E1:E2)-2I(B1:B2). g_n(tau)=Xi_KK(tau)-delta1-delta2; delta_i=a_n-t_K(tau_i) need not small for competitors.

For finite actual block-local bath instrument history T, leaf q_h, canonical omega_h, product channel F1h tensor F2h: t_joint(root)=sum_h q_h t_joint,h(omega_h)-P_T, P_T=I(R:H)+2I(R:H|B1B2). Full reference required.

Construct branch local inputs sigma_ih and legal root singlet comparisons zeta_ih with t_Fih(sigma_ih)<=t_K(zeta_ih)+e_ih. Define c_ih=t_Fih(sigma_ih)-t_Fih(omega_ih) (can choose >=0 by including original posterior). Then proven certificate g_n(tau)<= E_T+U_T, E_T=sum q(e1h+e2h), U_T=sum q[Xi_h-c1h-c2h]-P_T.

MAIN NEW TARGET: actual weighted error structure supplies a constructive common T and sigma,zeta so U_T has an explicit uniformly controlled remainder; do not insert a guessed power of n. Finite history payment alone is not a G_n upper bound. If candidate fails, change general mechanism rather than extensive toy numerics.

Prerequisites folder contains current authoritative readbacks of R27/R28 and latest focused exploration. Inherited R27 comparison: any actual k-site bath branch, whole input support max t_F<=a_n+C_k, C_k<=3k+11log2(k+1), with constructive Schur completion. Latest weak filter: positive invertible SU2-invariant L=I+eps X (||X||<=1), T_L=D R_L D^-1, (I tensor T_L)W=WL, ||T_X||<=r_p^k, r_p=sqrt(3(1-p)/p). Actual success A_s=cT_L, c=(1+eps r_p^k)^-1, failure A_f=sqrt(I-A_s^dag A_s). Success canonical channel K; failure input effect D_f=I-c^2L^2>0. Failure prob eta, e_success=0, e_failure<=C_k. Root payment bar_delta+P<=delta+eta C_k.

First-failure-stop finite histories: depth-free leaf comparison, record I(full reference:H)<=2 per block. Two-block record entropy reduction <=4 bits and each invertible branch preserves rank. This does NOT control conditional quantum boundary, terminal U_T, or arbitrary histories. Larger support costs eps r_p^k; vanishing eps alone not progress.

Inherited exact mutual information pencil: beta=tau1 tensor tau2, H=tau-beta, omega_s=beta+sH. Xi=(1/ln2)int_0^1 (1-s)[Q_A(s)+2Q_E(s)-2Q_B(s)]ds with BKM quadratic form Q_rho(X)=int_0^infty Tr X(rho+u)^-1 X(rho+u)^-1 du; A=id, E=(K^c)^tensor2, B=K^tensor2. Endpoint/singular supports must be retained. RLD/maximal f likelihood preservation NOT Umegaki recovery. Hermitianized algebraic lift has an explicit extra positive variance term, not known to be optimal or paid.

Known no-go: fixed maximum physical support cannot extract a fixed fraction of all raw curvature (protected parity); fixed protected backgrounds can nevertheless be excluded by explicit local credit. Whole-channel diamond degradability defect does not vanish with n. Do not reprove these as new results. Generic channel examples are method-range tests, not actual K_n counterexamples.

All logs base2. Keep proven/conditional/conjectural separate. Search primary literature FIRST, beyond capacity (quantum statistics, operator inequalities, entropy variational, control/stopping, convex duality). Read source theorem assumptions and proof segments. Reports need exact formulas and complete proofs for own claims, source URLs and reading scope, failure criteria, relation to MAIN TARGET. No large numerical envelopes, low-n scans or auxiliary constant optimization. Small verification only if needed to refute/check a specific step. Save your result to agents/<role>.md and tell root key conclusions promptly. Do not spawn further agents.
