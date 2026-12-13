# Round 13: near-optimality and external local comparison

Inherited authoritative archive: ../round13_inherited/research_round12/. Read TARGET.md, CURRENT_RESULTS.json, report/OVERVIEW.zh.md and relevant proofs before claiming inherited results.

Noise N_p=(1-p)id+(p/3)sum_{x,y,z}Ad sigma, p total Pauli error. General compact computable I subset (0,1/4); p=1/5 only auxiliary. A_n=M_{n,0}, d_n=Catalan(n/2), actual K=N_p^n AdV_n. Joint domain A_n tensor A_n, not full A_{2n}. Keep reference, actual complement, all degeneracy and multiplicity.

All logs base2, ln natural. t_K(tau)=2Ic-S=S-2I(R:E). a_n=maxmixed t, a2tilde=maxmixed t_{K tensor K}, G_n=a2tilde-2a_n. Inherited operational limit R=lim a_n/n=one-way rate; G_n/n already tends to zero qualitatively. Missing effective accumulated fusion-path tail, not qualitative sublinearity.

Candidate mechanism (UNPROVED): For relevant tau construct legal external local sigma_i, u=t(sigma_1)+t(sigma_2)<=2a_n, legal new joint input T(tau), nonnegative V, explicit C_n,r_n such that (1) t12(T(tau))-t12(tau)>=V; (2) t12(tau)-u<=C_n V+r_n. For epsilon-optimal tau: G_n<=r_n+(C_n+1)epsilon. Do not define V from unknown optimal gaps or T through a joint-optimizer oracle. Need actual construction and effective error/coverage.

First lawful family tau_s=(1-s)tau+s sigma_1 tensor sigma_2 is only a test; score is unflagged actual state with full purification. Mixed-state variations are legal: exact-KL is inherited normal form, not a mandatory physical constraint on all variations. Support/rank issues and global vs local optimum must be explicit.

Exact identity: t12(tau)-2a_n=I(A1:A2)-2I(B1:B2)+2I(E1:E2)-s1-s2, s_i=a_n-t(tau_i). Rewriting it alone is not progress. Round12 negative-marginal all-subcode family is paid by external local codes and not shown nearoptimal. Full compressed error algebra is M_D; weighted approximate/BKM structure is needed. Ordinary unweighted HS-to-entropy exponent route has rigorous counterexamples.

Search primary literature first, broadly: nonconvex information geometry, global optimality certificates, less-noisy comparisons, wiretap optimization, approximate additivity/potential capacities, functional inequalities, quantum statistical recovery. Technical claims must cite actual sources and check hypotheses. Distinguish literature result, reconstruction, genuinely established project result, conditional claim, failed proposal.

Branch ownership: variation/, entropy/, local/, audit/ respectively. Deliver PROOFS.md, LITERATURE.md, STATUS.json, and meaningful exact certificate if helpful; no unnecessary tests mirroring identities. No authoring outside branch directories. Agent conjectures are research material, not proof. Every candidate must identify coverage and effect on final R. Root integrates, cross-audits, produces report with exact symbol glossary and limitations.
