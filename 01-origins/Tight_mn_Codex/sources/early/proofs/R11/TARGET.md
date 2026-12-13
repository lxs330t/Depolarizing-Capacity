# Round 11: actual-noise global leakage and local reoptimization

All entropy logarithms are base 2. n>=4 is even. p is TOTAL nonidentity Pauli probability, N_p=(1-p)id+(p/3)sum_a Ad(sigma_a). Work uniformly on any compact I=[p_-,p_+] strictly inside (0,1/4). No special internal point is a proof criterion.

A_n=M_(n,0), full singlet embedding V_n, K_(n,p)=N_p^tensor n Ad(V_n). The joint domain is A_n tensor A_n, NOT all of A_(2n). References and true complements are complete. Local physical code Q and joint physical code P satisfy exact Knill-Laflamme for ALL Pauli errors of weight <=k_n, including degeneracy, k_n=floor(sqrt(n)/(8 ceil(log2(6n)))).

t_p(Q)=log(rank Q)-2 delta_p(Q), delta=I(R:E) for its flat code purification. Same definition on the joint channel. The central UNPROVED target M is: for every such joint P, there exist legal local Q1,Q2 with

 2 delta_p(P)+t_p(Q1)+t_p(Q2) >= log(rank P)-r_I(n).

r must have a computable effective normalized geometric tail, uniformly in p. An explicit power saving r<=C_I n^(1-gamma_I), gamma_I>0, suffices but is not a required shape. All-n qualitative o(n) and uniform convergence were already established, without a computable modulus.

Equivalent constrained flat gain F^k=T^k-2b^k<=r. Already proved G_n<=F^k+g(B_(2n,k_n))+c_(d_n^2), where B_(L,k)=sum_(w<=2k)3^w binom(L,w), g(s)=s^2 h2(1/s^2), g(1)=0, c_d<=log2(1+ln d). The explicit normal-form overhead is O(sqrt n).

Proof-certificate interface: A supplies ell(P,p)<=delta(P,p); B supplies legal local codes and u_i(P,p)<=t(Q_i). C must cover all joint P and prove log D-2ell-u1-u2<=r. A weak lower certificate does NOT establish genuinely small leakage. D independently attacks each implication and audits final results.

Canonical physical channel is the main object. Good-spin normalized channel is only a comparison with explicit optimized-score error <=24n epsilon, epsilon<=(n+1)^-4 for the specified cutoff. Never treat postselection or input selection after observing flags as free. Image amplifiers for canonical channel do not automatically transfer to normalized good-spin.

Desired deliverables: rigorous new inequalities/constructive local codes or certified obstructions, explicit relation to M, proof with quantified errors, primary-source applicability notes, independently replayable verification, and honest open-gap separation. A reformulation or finite p/n experiment is not a completed converse.

Inherited source: research_round10/root/COMBINED_RESIDUAL_REDUCTION.md and branch PROOFS.md; full historical package in output/Tight_Rate_Round10_General_Parameter_20261019.zip. Each branch owns only its directory and may communicate interfaces directly. Root owns integration and saving.
