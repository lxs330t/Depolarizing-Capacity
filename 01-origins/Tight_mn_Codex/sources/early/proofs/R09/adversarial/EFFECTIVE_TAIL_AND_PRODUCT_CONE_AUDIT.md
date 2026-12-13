# Round 9 D: effective-tail and product-cone audit

Research draft, 19 October 2026. All logarithms are base 2. These results do **not** prove or refute H. The two new audit mechanisms are (i) qualitative geometric summability is already automatic but need not be effective, and (ii) small separable-input domination is not necessary for an exactly additive actual-channel code, even after optimizing the reference gauge. The latter was independently proposed by Agent C and is audited here; the fixed-gauge calibration in Section 3 is D's independent construction.

## 1. What capacity computability results do and do not say

The current primary source Bhattacharyya–Mehta–Zhao, *On the undecidability of quantum channel capacities*, arXiv:2601.22471v3, 30 March 2026, https://arxiv.org/html/2601.22471v3, must be distinguished from its title and from its older v2 (whose Section 4 had an error corrected in v3).

* Theorem 1.1 / Corollary 3.13 gives QMA-hardness of deciding whether the ordinary quantum capacity of a **circuit-described, variable-dimension channel** is at least 3/4 or at most 1/4. Hardness already holds for degradable channels.
* Theorem 1.2 / Corollary 4.2 gives RE-hardness for a restricted **one-shot, entanglement-assisted, zero-error classical capacity** of c-q channels. The restriction uses a maximally entangled shared state and projective decoding measurements.
* Introduction, Question 1 and Section 1.1 explicitly leave the computability of ordinary memoryless quantum capacity unresolved.

Therefore this paper supplies no undecidability obstruction to an effective convergence theorem for our one fixed depolarizing channel. QMA-hardness of finite optimization also does not prohibit an arbitrarily expensive, rigorously convergent calculation.

Cubitt et al., *Unbounded number of channel uses may be required to detect quantum capacity*, Nature Communications 6, 6739 (2015), https://arxiv.org/abs/1408.5115, construct for every proposed finite block cutoff a different channel whose positive coherent information appears later. This excludes a channel-independent finite exact cutoff. It does not exclude a dimension/noise dependent effective approximation modulus or prove ordinary quantum-capacity uncomputability.

## 2. Qualitative dyadic summability is automatic

### Proposition D1 (actual complete-singlet dyadic defect)

Let the frozen Round 9 model and inherited asymptotic identity hold. For every even n,

\[
0\le \mathcal G_n\le a_{2n}-2a_n.
\tag{D1}
\]

Consequently, for every even base length n,

\[
\boxed{\sum_{j=0}^{\infty}\frac{\mathcal G_{2^j n}}{2^{j+1}n}
\le R_*-\frac{a_n}{n}.}
\tag{D2}
\]

**Proof.** A product of two singlet inputs lies in the complete singlet at total length 2n, and the physical product channel agrees on that subspace with K_n tensor K_n. The product of two local maximizing inputs gives score 2a_n, proving the left side. Maximizing over the larger complete-singlet input space proves the right side. Summing (D1) after division by 2^{j+1}n telescopes:

\[
\sum_{j=0}^{J}\frac{\mathcal G_{2^j n}}{2^{j+1}n}
\le\frac{a_{2^{J+1}n}}{2^{J+1}n}-\frac{a_n}{n}.
\]

Take J to infinity and use the inherited capacity limit. Every summand is nonnegative. QED.

This is a diagnostic consequence, not the effective bound sought in H. Its right side contains the unknown answer. A claim of “some summable remainder” that supplies neither a computable envelope nor an effective tail has not crossed this barrier.

### Proposition D2 (even bounded-increment computable superadditivity does not give an effective rate)

There exists a computable rational sequence a_n satisfying

\[
a_0=0,\quad 0\le a_{n+1}-a_n\le1/3,\quad
a_{n+m}\ge a_n+a_m,
\]

such that a_n/n converges, its dyadic deficits are sublinear and geometrically summable, but its limit is not a computable real number. In particular no effective summable upper envelope for all its dyadic deficits exists.

**Construction and proof.** Fix an effective enumeration of Turing machines. Let H(e,i) be 1 if machine e has halted within i simulation steps, and 0 otherwise. Define

\[
r_i=\sum_{e=1}^{i}4^{-e}H(e,i),\qquad a_n=\sum_{i=1}^{n}r_i.
\]

Every r_i is an exactly computable rational, r_i is nondecreasing, and 0<=r_i<=1/3. Thus the increment bound follows. Moreover

\[
a_{n+m}-a_n=\sum_{i=1}^{m}r_{n+i}\ge\sum_{i=1}^{m}r_i=a_m.
\]

Write r=infinity-limit r_i. Cesaro convergence gives a_n/n -> r. The base-four digits of r are 0 or 1 and encode the halting set. If r were computable, digit e could be recovered after the preceding digits: the remaining tail after that digit is at most 4^{-e}/3, leaving a gap between 0 and 1. Approximation to error less than 4^{-e}/6 decides that digit. This contradicts halting undecidability.

Put g_n=a_{2n}-2a_n>=0. Then g_n/n ->0 and

\[
\sum_{j=0}^{\infty}\frac{g_{2^j}}{2^{j+1}}=r-a_1<\infty.
\]

An effective tail bound for this series, combined with its computable rational summands, would compute r. Hence no such effective tail exists. QED.

This is an abstract sequence obstruction, **not** a construction of an actual quantum channel. It pinpoints the additional content required from the actual noise geometry.

## 3. Fixed-reference-gauge obstruction to a product cone

For a bipartite state xi on L:R define its separable domination cost

\[
\kappa(\xi)=\inf\{k:\xi\preceq k\sigma,\ \sigma\text{ a normalized separable state across }L:R\}.
\]

For a decoder from B=B1B2 to M=M1M2, its normalized test Q satisfies

\[
Q=(\mathrm{id}\otimes\mathcal D^\dagger)(\Phi_M),\qquad
Q\succeq0,\quad\operatorname{Tr}_{R_1R_2}Q=I_{B_1B_2}/M.
\]

The candidate product-decoder cone uses normalized local tests Q_i with Tr_{R_i}Q_i=I_{B_i}/M_i, and domination by their convex product mixtures. This normalization cannot be dropped.

### Proposition D3 (noiseless SWAP calibration)

Let local channels be identities on dimension d, R_i,A_i,B_i all dimension d, and M=d^2. Use

\[
|\xi_\times\rangle=|\Phi_d\rangle_{R_1A_2}|\Phi_d\rangle_{R_2A_1}
\]

and the Bob SWAP decoder. Its joint fidelity is one, and its local comparison is exactly additive. Nevertheless

\[
\boxed{\kappa(\xi_\times)=d^2=M,\qquad \gamma(Q_\times)=d^2=M.}
\tag{D3}
\]

**Proof of lower bounds.** Across (R1A1):(R2A2), xi_cross is a maximally entangled vector of Schmidt rank r=d^2. Its overlap with any separable density is at most 1/r. If xi_cross<=k sigma, taking its expectation gives 1<=k/r. The same argument applies to Q_cross across (R1B1):(R2B2), since the local dimensions equal the target dimensions and Q_cross is a normalized pure cross-Bell state.

**Decoder upper bound, with legal local normalization.** Let e_alpha, alpha=1,...,r, be any generalized Bell basis of R1B1, let S exchange the two d-dimensional coordinates in R2B2, and set f_alpha=S conjugate(e_alpha). Each e_alpha and f_alpha is maximally entangled in its own reference/receiver split, so its rank-one projection is a legal local decoder test. The Schmidt expansion is

\[
|\xi_\times\rangle=\frac1{\sqrt r}\sum_\alpha|e_\alpha\rangle|f_\alpha\rangle.
\]

Set sigma=(1/r)sum_alpha |e_alpha><e_alpha| tensor |f_alpha><f_alpha|. Its support projector is Pi=r sigma, and xi_cross<=Pi. Therefore gamma<=r, proving equality. The unrestricted separable input upper bound follows from the same Schmidt decomposition. QED.

This cost can therefore be an artifact of the chosen logical/reference factorization. A candidate necessary condition must minimize over that gauge. For the actual channel, reference-only unitaries do not alter P or any entropy score, and a compensating target-output unitary preserves generation fidelity. No claim that all optimized gauges have large cost follows from this example.

## 4. Stronger actual-channel obstruction: unused entangled singlet factors

The following mechanism was proposed by Agent C; D independently checked every step. It survives arbitrary reference gauge, unlike Proposition D3.

### Proposition D4 (large product-input cost on an exactly additive actual code)

Choose even m,q, n=m+q. Because products of singlets remain singlets,

\[
A_m\otimes A_q\subseteq A_n.
\]

Choose any two nonzero flat codes Q1,Q2 on A_m. Choose an r-dimensional subspace of A_q, r<=d_q, and a maximally entangled pure vector Phi_r on those two subspaces in the two halves. The projector

\[
P=Q_1\otimes Q_2\otimes\Phi_r
\]

is a legal joint flat code (with the tensor factors regrouped by physical halves). The actual product noise gives

\[
\boxed{t_{K_n^{\otimes2}}(\pi_P)
=t_{K_m}(\pi_{Q_1})+t_{K_m}(\pi_{Q_2}).}
\tag{D4}
\]

Legal local comparison codes Q_i tensor |s_q><s_q|, with any pure singlet s_q, attain the same two local scores. Yet for **every purification of pi_P and every reference factorization R=R1R2**, its product-input domination obeys

\[
\boxed{\kappa\ge r.}
\tag{D5}
\]

If a normalized approximation xi_tilde is within trace distance epsilon=(1/2)||xi_tilde-xi||_1 of such a purification, then

\[
\boxed{\kappa(\widetilde\xi)\ge r(1-\epsilon).}
\tag{D6}
\]

**Proof.** Every purification factors as xi_active tensor Phi_r because the unused factor is pure. Under the actual physical noise the joint output/reference state factors the same way. The unused pure input has a trivial reference and score zero. Entropies and mutual informations add, proving (D4), including for negative active scores. The same argument proves the local pure-padding equality.

Across the cut (R1 A_n,1):(R2 A_n,2), Phi_r contributes a uniform Schmidt factor of size r, whatever reference unitary/factorization is used on the active purification. The largest squared Schmidt coefficient is therefore at most 1/r. Every separable state sigma satisfies <xi|sigma|xi><=1/r. Domination xi<=k sigma yields k>=r. For a nearby normalized state, <xi|xi_tilde|xi>>=1-epsilon, so domination xi_tilde<=k sigma yields 1-epsilon<=k/r. QED.

Taking r=d_q=Cat_{q/2} makes log r=q-(3/2)log q+O(1). For q proportional to n, this cost is extensive. Taking active Q_i of exponential rank makes P of exponential rank as well. No positive-rate seed is needed for this obstruction. If positive-score examples are desired, they require a separately verified positive active seed.

This is not an H counterexample. In fact (D4) exhibits an exact legal local comparison. It refutes the route that would try to prove uniformly small separable-input cost for every good candidate without first removing irrelevant pure entangled factors or proving a more flexible comparison theorem. A product decoder may ignore the unused outputs, so the decoder domination cost need not compensate the large input cost.

## 5. Independent audit of Agent C's sufficient product-cone lemma

Let E_i=id_{R_i} tensor K_n. Suppose normalized xi and a legal joint test Q obey

\[
\xi\preceq\kappa\sum_yq_y\rho_{1y}\otimes\rho_{2y},\qquad
Q\preceq\gamma\sum_xp_xQ_{1x}\otimes Q_{2x},
\]

where p_x,q_y are probability distributions, each rho_iy is a normalized state on R_i A_n, and every Q_ix has the exact local decoder normalization above. Complete positivity and positivity of all pairings give

\[
F=\operatorname{Tr}Q(E_1\otimes E_2)(\xi)
\le\kappa\gamma\sum_{xy}p_xq_y F_{1xy}F_{2xy}.
\]

Here F_ixy=Tr Q_ix E_i(rho_iy) is an actual squared entanglement fidelity and lies in [0,1]. Some pair therefore satisfies F1 F2>=F/(kappa gamma), which implies each Fi>=F/(kappa gamma). A mixed local preparation can be replaced by one of its pure ensemble components with no smaller fidelity, since the score used at this stage is linear in its prepared state. This is a choice before transmission, not postselection of an unannounced after-channel event.

For normalized xi_tilde and a legal Q_tilde with half trace distance epsilon_1 and operator norm distance epsilon_2, respectively, 0<=Q<=I gives |F-F_tilde|<=epsilon_1+epsilon_2. The same argument holds with numerator F-epsilon_1-epsilon_2 if it is positive.

**Verdict:** the sufficient lemma is correct. Propositions D3 and D4 explain why its needed small-cost hypothesis is a substantial extra assumption, not a consequence of the code being valid or of the net-gain objective being small.

## 6. Stronger decoder theorem: no product-decoder domination cost is needed

Agent C subsequently proved a stronger sufficient theorem. D independently audited it. The preceding two-cost theorem is retained only to record its precise scope; gamma is unnecessary for the best current sufficient statement.

For any normalized state sigma_RB with dim R=M, define

\[
f_M(\sigma)=\max\{\operatorname{Tr}Q\sigma:Q\succeq0,\ \operatorname{Tr}_R Q=I_B/M\}.
\]

This optimizes over exactly all CPTP Bob decoders to an M-dimensional target. The reference marginal need not be flat. The feasible set is nonempty and compact: its trace equals dim(B)/M and it is closed. The Lagrange dual is

\[
f_M(\sigma)=\min\{\operatorname{Tr}Y/M:I_R\otimes Y\succeq\sigma\}.
\tag{D7}
\]

Every feasible Y is positive semidefinite: evaluate I_R tensor Y>=sigma>=0 in a product vector |r>|b>. A sufficiently large positive scalar multiple of I_B is strictly feasible, so Slater strong duality applies. The primal also has the strictly positive feasible point I_RB/M^2. In the decoder interpretation Q<=I; this also follows algebraically from Q<=M I_R tensor Tr_R Q=I.

### Proposition D5 (exact product theorem for optimized decoders)

For arbitrary normalized sigma_i on R_iB_i, dim R_i=M_i,

\[
\boxed{f_{M_1M_2}(\sigma_1\otimes\sigma_2)
=f_{M_1}(\sigma_1)f_{M_2}(\sigma_2).}
\tag{D8}
\]

**Proof.** The product of two primal tests is a feasible joint test, proving >=. If I_Ri tensor Y_i>=sigma_i are feasible positive dual operators, then

\[
(I_{R_1}\otimes Y_1)\otimes(I_{R_2}\otimes Y_2)
\succeq\sigma_1\otimes\sigma_2.
\]

Indeed A1 tensor A2 - sigma1 tensor sigma2=(A1-sigma1) tensor A2+sigma1 tensor(A2-sigma2)>=0. The dual product objective equals the product of the two dual objectives. Taking optimal duals proves <=. QED.

Suppose now that a normalized approximation xi_tilde to the actual joint pure preparation satisfies half trace distance epsilon and

\[
\widetilde\xi\preceq\kappa\sum_yq_y\rho_{1y}\otimes\rho_{2y}.
\]

For **any joint decoder** having original fidelity F,

\[
\begin{aligned}
F-\epsilon
&\le f_{M_1M_2}((E_1\otimes E_2)(\widetilde\xi))\\
&\le\kappa\sum_yq_y f_{M_1M_2}(E_1(\rho_{1y})\otimes E_2(\rho_{2y}))\\
&=\kappa\sum_yq_y f_{M_1}(E_1(\rho_{1y}))f_{M_2}(E_2(\rho_{2y})).
\end{aligned}
\]

Thus some pair of actual local preparations and optimized local decoders has each local fidelity at least (F-epsilon)/kappa. Mixed preparations may again be replaced by a pure pre-channel component. No entanglement assistance, environment operation, flat-reference assumption, or two-way communication is introduced.

This removes an entire decoder-normalization difficulty from the sufficient route. Proposition D4 remains a strict obstruction to proving polynomial kappa for all candidate preparations, even after any reference gauge, and even for codes whose local comparison is already exact.

## 7. Positivity provenance correction from the actual uploaded 9.30 primary

The exact user-uploaded arXiv:2609.39747v2, *A depolarizing choir sings in Gaussian harmony*, is materialized as `literature/2609_39747v2.pdf` (Library identity preserved). Its page 1 defines total Pauli error p and eta=1-4p/3. Page 5 reports a numerical rank-two mod-3 Gaussian-channel input at eta=.7294452, i.e. p=.2029161, whose coherent information is approximately 10^{-12}. Thus the primary paper **does report** a threshold above our p=1/5. The earlier-round blanket phrase that public thresholds are below .2 is stale.

The published numerical positivity claim exists above .2. Subsequently in this round, Agent seed_round9 independently constructed and interval-certified a different exact rank-two input at our precise eta=11/15, rather than trusting that tiny threshold eigenentropy difference. The paper's Theorem 6 rigorously transfers any certified fixed-cutoff positive Gaussian coherent information to sufficiently large finite-copy depolarizing input. The emergent channel at our eta=11/15 is exactly

\[
G_{11/15}=\mathcal A_{13/11}\circ\mathcal L_{121/195}.
\]

The new strict certificate and D's independent replay give a truncated-Gaussian coherent-information lower bound greater than 2^-25+2^-29. The explicit finite transfer at M=2^192 has error below 2^-29, hence Q(N)>2^-217. Details, every large-M hypothesis, and exact replay are audited in `SEED_AND_NOISE_SLOPE_AUDIT.md`. Thus existence of some positive flat singlet seed follows unconditionally from the inherited identity lim b_n/n=Q(N), although no explicit positive flat singlet projector has been built. None of D1–D6 relies on the published threshold numerics.
