# D final independent integration audit

Outcome: **PASS within the explicitly stated actual-singlet / external-quantum-conditioning scopes.** Final tight rate and an effective bound on optimized G_n remain open. This audit checks algebra, domains, complement handling, and constants; same-model agreement is not itself evidence.

## 1. Main bridge M8: one COMPLETE finite noise increment

Let the initial rho_CYB be an actual K_(n,p) output of a singlet input with an external extension CY. Equivalently use B's required joint rotation-invariant direct-sum form. Define d_n=log2(n/2+1). The actual instrument gives

I(Y:B_p|C)-I(Y:B_q|C)=L_(p->q)(Y|C)+M_(p->q)(Y|C),

where L is the average CPTP multiplicity-channel loss and

M=I(Y:J_old|C J_new M_new).

Both terms are nonnegative. Since J_old is classical,

M=S(J_old|C J_new M_new)-S(J_old|Y C J_new M_new)
 <=S(J_old|C J_new M_new)<=H(J_old|J_new)<=d_n.

All steps hold for arbitrary-dimensional quantum C,Y. Thus L <= actual full conditional-information drop <=L+d_n. It is ONE finite interval p->q, not a sum of infinitesimal history errors. The stated O(log n) bound is correct.

Scope clarification sent to root: independence of the spin FLAG from CY alone would be insufficient for an arbitrary abstract state; the rotation-invariant block form / actual singlet-channel output must be retained. Current applications satisfy it. Conditioning on this block's own complete past environment is not automatically covered, because it can retain carrier correlations or inter-spin coherences.

## 2. M9/M10: insertion of the exact reference window

For single-block full purification R and q=f(p),

I(R:B_p)-I(R:B_q)=2S(tau)-2ell_p+C_p.

Take Y=R,C empty in the finite bridge. The internal multiplicity loss therefore lies in

[2S-2ell_p+C_p-d_n, 2S-2ell_p+C_p].

There is no missing factor2: the comparison is a mutual-information drop; t has the separate factor2 in its derivative. At an original o(n)-nearoptimizer, the inherited qualitative limit gives S/n->Q, ell_p/n->0 and C_p/n->0, hence L/n->2Q. This identifies the carrier of the known response area; it does not independently compute Q or supply an effective rate of convergence.

## 3. M11: folded cross-square error is d_n, NOT2d_n

On the actual joint domain tau_12 in S(A_n tensor A_n), fix second-block noise v and apply the first-block finite increment p->q. The systems CY=(B2(v),R) are external to block1. Its old spin branch effects are scalar on A_n, so the required rotation-invariant form holds and its branch probabilities are independent of the external extension.

The chain rule cancels the unchanged I(R:B2(v)), giving

F(p,v)-F(q,v)=I(R:B1(p)|B2(v))-I(R:B1(q)|B2(v))=L(v)+M(v).

Consequently the folded rectangle equals

F(p,p)-F(q,p)-F(p,q)+F(q,q)=L(p)-L(q)+M(p)-M(q).

By the independently checked complement-folding identity this rectangle is C_(p,q)-C_(p,p). Since BOTH M(p),M(q) belong to the SAME interval[0,d_n], their difference belongs to[-d_n,d_n]. Therefore

|L(p)-L(q)-[C_(p,q)-C_(p,p)]|<=d_n,

and L(p)-L(q)>=-ell_(p,p)-d_n. This is correct with no domain substitution or classicalization of B2(v). It does not establish pointwise monotonicity of L(v) or an optimized tensorization inequality.

## 4. O9b: allowing old-spin/external correlations

For a general joint B-rotation-invariant state, the direct-sum CMI contains an extra I(Y:J|C). The spin transition is a classical channel j->k independent of the conditional CY state, so I(Y:K|CJ)=0 and I(Y:JK|C)=I(Y:J|C). These terms cancel when the old flag is kept. Forgetting J still costs the same bounded CMI. O9b therefore is valid for arbitrary quantum C,Y under its stated joint invariance assumption.

## 5. O10: arbitrary common replacement components are exponentially small

Assume c>=0 and K_(n,p)-c R_sigma is CP. Trace preservation gives c<=1. For c<1, K=c R_sigma+(1-c)Lambda with Lambda CPTP; c=1 would make K constant and is excluded by the actual distinguishing measurement below.

On v0=s12 tensor s34 and the orthogonal triplet-pair singlet v1, swap12 eigenvalues are-1,+1. The actual two-qubit noisy swap satisfies

N_p^(*tensor2)(SWAP)=lambda² SWAP+(1-lambda²)I/2.

Thus a singlet-projector measurement on Bob's pair12 has probabilities a=(1+3lambda²)/4 and b=(1-lambda²)/4, difference lambda². For M=floor(n/4) product blocks (and an identical pure singlet pair if needed), both inputs lie in full A_n and the observation laws are independent Bernoulli products.

Their classical Bayes error is at most B(p)^M/2, B=sqrt(ab)+sqrt((1-a)(1-b)). The common replacement component bounds the output trace distance by1-c, so its Helstrom error is at least c/2. Since Helstrom error cannot exceed this explicit measurement's error,

c<=B(p)^M.

The classical Cauchy inequality TV²+B²<=1 gives B<=sqrt(1-lambda^4)<=exp(-lambda^4/2), yielding O54 exactly. The bound is uniform on the declared compact p range, but it concerns the WHOLE lawful input domain, not a maximizing support or nearoptimal family. It is a valid method barrier, not a capacity bound or a refutation of the desired conditional-information approach.

## 6. Previously completed independent checks retained

* A: three positive response measures, endpoint limits, physical local-response bounds, folded signed-square identity and local-reference leakage audit.
* B: actual rest-spin derivation of birth/death rates, CPTP multiplicity transitions and their composition, logarithmic history bound.
* C: finite Lipschitz constant4, average-to-pointwise lemma, complete shifted fusion with9/3/15 constants, geometric tail and finite Hadamard scope counterexample.
* Root: fixed-support relative-entropy/KKT/BKM quantifiers and controlled spin-CV generator/Gaussian scalar comparison.
* D: exact actual A4 tensor A4 mixed-reference sign certificates; full character/random-walk proof; nearoptimal sublinear-padding obstruction; exact128-group seed/walk/generator replay.

No remaining mathematical error was identified in these audited claims after the stated scope clarifications. The unresolved physical task remains a quantitative estimate of quantum multiplicity conditional losses that can pay lawful local reoptimization and bound optimized G_n effectively.
