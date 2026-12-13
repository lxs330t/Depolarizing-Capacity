# Round 30 common contract — 2026-10-25

Authoritative prerequisite: `prerequisites/Round29.md`. Earlier detailed reports remain at `/workspace/scratch/21532cc32238/tight_round29_20261024/agents/` and its prerequisites. Treat previous AI proofs as material to audit, not axioms beyond explicitly inherited operational reductions. All entropy logs base 2.

## Model

N_p=(1-p)id+(p/3)sum_{a=x,y,z}Ad_sigma_a, 0<p<1/4. A_n=Inv_SU(2)((C^2)^tensor n), even n, complete singlet multiplicity; K_n=N_p^tensor n Ad_V_n, W actual full Stinespring. t_F(rho)=2 I_c(F,rho)-S(rho)=2S(F rho)-2S(F^c rho)-S(rho). a_n=max t_K, b_n=max_{tau on A_n tensor A_n}t_{K tensor K}, G_n=b_n-2a_n. Xi=t_joint-t_1-t_2=I(A1:A2)+2I(E1:E2)-2I(B1:B2). delta_i=a_n-t_K(tau_i), g_n=Xi-delta_1-delta_2. Joint near-optimality does NOT imply marginal near-optimality.

Inherited goal: R-a_n/n=T_f+sum_{j>=0}G_{2^j n}/(2^(j+1)n), with explicit vanishing T_f. No effective G tail established. Do not guess exponents. Need concrete physical mechanism and full-scale closure or rigorous obstruction.

## New planning deductions to VERIFY and exploit

1. Success net bookkeeping: if D_i=average success local t minus original local t and D_12 analogously joint, then avg g(success)=g(root)+D_12. Thus Xi decrease from D1+D2 can cancel precisely against decreased marginal deficits. A raw Xi contraction is not a net G theorem.

2. Real-probe blind family: in a real singlet basis, permutation involutions X are real symmetric. Let H=iA for nonzero real antisymmetric A, ||H||<=1, tau_u=(I tensor I+u H tensor H)/d^2, |u|<1. Marginals pi=I/d. For every real symmetric effect E, Tr(E H)=0, hence no block2 steering from this family under real input filters. This is NOT a positive-G counterexample. Investigate whether it is harmless to net score or how complex probes repair visibility.

3. General permutation U (not necessarily involution), phase z in {1,i}, actual lift (I tensor T_U)W=WU. M>=||T_U||, M>1, 0<epsilon<1, c=(1+epsilon^2 M^2)^(-1/2). Balanced bath Kraus A_+/-=c/sqrt2 (I+/-epsilon z T_U), A_f=c epsilon sqrt(M^2 I-T_U^dag T_U). Complete; success input filters I+/-epsilon z U, failure effect eta I, eta=c^2 epsilon^2(M^2-1). F_U=(M^2 K-K Ad_U)/(M^2-1) actual CP. With output covariance K Ad_U=Ad_Uhat K, r=M^-2, D_U=(1-r)sum_{ell>=0}r^ell Ad_Uhat^ell returns K=D_U F_U. For U^L=I: q_j=(1-r)r^j/(1-r^L), j=0..L-1. Same-input with arbitrary actual spectator: 0<=t_(F_U tensor L')-t_(K tensor L')<=2H(q)<=2 hgeom(1/(M^2-1)). Probe observable X_(U,z)=(zU+bar z U^dag)/2. Original primitive basis has local branch scores t_K(rho), t_K(UrhoUdag)=t_K(rho), so same two-basis price/credit identities should extend. Positive success polar factors are not necessary if full filtered input states are retained; canonical input unitaries must be absorbed explicitly. Do NOT assume extension of all tree theorems without checking quantum references and conditioning.

## Research acceptance interface

Construct explicit legal sigma_i, with C_i=t_K(sigma_i)-t_K(tau_i)>=0; then g_n(tau)<=Xi(tau)-C1-C2. This is a tautological interface, NOT a result. Need new actual-weighted comparison, a finite move, a meaningful bound for residual, or counterexample to a specific candidate. Unknown a(F_U), G(F_U,K), or maximization over all inputs cannot be relabeled as a certificate.

Crossed boundary theta=2S(B2|B1)-2S(E2|E1)-S(A2|B1E1). Common-memory inequalities alone do not settle theta. Existing erasure counterexample is method-range only, not actual K_n.

## Workflow

- Begin with primary-literature search, including outside quantum capacity (operator algebra, entropy factorization, nonlinear optimization, observability, real/complex tomography, potential methods).
- Exact model; both actual channels; complete reference; all multiplicities; no free bath dephasing, no zero-noise block, no hidden conditioning/tiny-eigenvalue constants.
- Main effort analytic and general n. No low-n optimization scans, no envelopes/guessed rate power. One targeted numerical check permitted if it validates a concrete analytic identity; label double precision honestly.
- If proof stalls structurally, give exact failed implication and pivot promptly. Different-channel examples delimit a method; they do not refute the actual model.
- Write full definitions, quantified statements, detailed derivations, edge cases, citations and actual reading scope. No priority claims. Cross-check decisive statements with another agent.
- Each agent writes only its own `agents/<role>.md`; communicate results promptly. Do not edit other agents' files. Root owns consolidated report and artifacts. No sub-subagents (five workers plus root already).

