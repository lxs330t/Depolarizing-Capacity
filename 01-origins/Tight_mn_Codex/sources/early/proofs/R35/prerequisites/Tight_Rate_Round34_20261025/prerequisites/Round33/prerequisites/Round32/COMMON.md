# Round 32 common contract — 2026-10-25

## Model and inherited target

Fixed arbitrary 0<p<1/4, Np=(1-p)id+(p/3)sum Ad_sigma_a. Even n, full singlet A_n, d_n=Catalan(n/2), K_n=Np^tensor n Ad_Vn; E=K_n^c actual full bath; Q=K tensor K. R full purification, both physical blocks actually noisy, all multiplicities. c_n=max Ic(K,rho), c_nn=max Ic(Q,tau), Gamma_n=c_nn-2c_n. a_n=max[2Ic-S], b_n=max[2Ic(Q)-S], G_n=b_n-2a_n. Old inherited R=lim a_n/n=Q(Np), old explicit f tail; not re-audited from original resource task in this round. New Round31 uniform conversion: a_kn/(kn)>=c_n/n-15/sqrt(k)-1/(kn). Thus main target effective global converse R-c_n/n, not independently same-block beta. Coherent-info nearoptimal inputs need NOT have o(n) leakage; do not import t-nearoptimal window without proof.

## Prerequisites

prerequisites/Round31.md is authoritative consolidated prior report (read). Root is materializing full Round31 ZIP; detailed agents will become available under prerequisites/extracted/Tight_Rate_Round31_20261025/. Read relevant proofs, don't repeat all known results. Prior AI proofs are auditable material, no external/formal verification. No G tail or tight rate proved, no new original operational numeric bounds.

## Common mathematical interfaces to VERIFY

1. kappa_i=c_n-Ic(K,tau_i), gamma(tau)=Ic(Q,tau)-2c_n=I(E1:E2)-I(B1:B2)-kappa1-kappa2. Gamma=max gamma. Full A_2n versus A_n tensor A_n gives f_c=c_2n-c_nn>=0; cannot assume old t-fusion error applies to Ic without proof. If both are controlled, R-c_n/n=sum_j[f_c(2^j n)+Gamma_(2^j n)]/(2^(j+1)n). Direct effective U_n>=R is also valid route.

2. Actual output sigma_RB=(idR tensor K)psi, beta=TrR sigma; J_U=D(sigma^U||sigma)-D(beta^U||beta)>=0. Fixed-input d Ic/du=-sum_{j,a}J_ja. Forward finite Pauli flag Z gives Ic(root)-Ic(next)=I(R:Z|B'), and finite reoptimization Pi_c=min[kappa_root+d_c]. Under adding noise only on block1: (d_loc-d_joint)=I(B2:Z|B1')+I(E2:Z|R B1'B2), net gamma drift=C_Z-(kappa_plus-kappa_root). Same-input comparisons do NOT compare different optimizers. Single-direction positive pinching kernel is established in Round31, not a blocklength tail.

3. BKM natural-log Q_omega(X,Y)=int_0^infty ReTr X(omega+s)^-1 Y(omega+s)^-1 ds. For SAME base sigma and physical tangents X_alpha, M_ab=Q_sigma(Xa,Xb)-Q_beta(TrR Xa,TrR Xb) is PSD (DPI every linear combination); local minus joint matrix similarly PSD for a common physical map. But product noise coordinates are NOT jointly affine: partial_ij Ic=M_ij/ln2+Tr[(partial_ij sigma)(log2sigma-I_R tensor log2beta)]. Keep the real product-noise second derivative and shared input. PSD does not give positive offdiagonal entries or global optimizer compatibility.

4. NEW c-only finite anchor interface (planning derivation, must rigorously audit): for arbitrary tau,0<nu<1, sigma_nu=(1-nu)tau+nu*pi tensor pi; eta=(E tensor E)sigma_nu, eta_i its marginals. All logs on fixed actual E(pi) support. Concave F_i(rho)=S(Krho)+Tr Erho log2eta_i; M_i=max F_i; omega_i an optimizer; beta_i=Komega_i; Z_i=M_i I-E^dag log2eta_i+K^dag log2beta_i>=0. Exact F_i(rho)=M_i-Tr rho Z_i-D(Krho||beta_i); Ic(K,omega_i)=M_i+D(Eomega_i||eta_i). C_eta=(E tensor E)^dag[log2eta-log2(eta1 tensor eta2)]; Zhat=Z1 tensor I+I tensor Z2. Then
gamma(tau)<= -log2(1-nu)+Tr tau(C_eta-Zhat)-D(Qtau||beta1 tensor beta2)-sum_i D(Eomega_i||eta_i).
This is an interface, not an effective bound. Root gap D((E tensor E)tau||eta)<=-log2(1-nu). Full expression retains Bob divergence and finite local credits; do not discard them for an unweighted norm estimate unless paid. eta restricted to actual physical image matters. Try proving actual multidirectional payment of this expression. Unknown global maxima cannot be renamed certificates.

## Team workflow

Root+five agents; no sub-subagents. Each writes only its own agents/<role>.md. Start broad PRIMARY literature search across entropy factorization, quantum Shannon, operator convexity, nonconvex variational theory, statistical mechanics/renormalization and information spectrum; record exact reading scope and failed assumptions. Then main work general n analytic.

No guessed G/Gamma power law, no optimizer scans, no long low-order envelopes/special-code catalogue, no p=1/5 criterion. One targeted identity/falsification diagnostic only if needed. If a proof structurally stalls, state failed implication and pivot to plausible general mechanism. Auxiliary-channel counterexamples delimit methods, not original fixed-p Kn.

Full proofs, ranks/boundaries, reference systems, actual weights, normalization, computable errors and attribution are mandatory. Cross-check decisive results with E/another worker. Output new proved results, precise remaining bridge, literature actual scope. Preserve current task even if unable to close final conjecture.

Success: effective global U_n approaching c_n/n; or computable dyadic-summable f_c/Gamma comparison; or rigorous actual-model obstruction to an explicit candidate bridge. o(n) without effective summability not enough; no unknown future tail or capacity as potential. Final response/report must clearly state any final target still open.
