# Round 11 C: exact finite-block certificates and limits of generic converse tools

Date: 2026-10-20. All information logarithms are base 2. This file gives new finite-dimensional consequences and explicit method obstructions. It does **not** prove the uniform effective all-code compensation theorem M, a new depolarizing capacity formula, or a new asymptotic numerical capacity interval.

## 1. Objects and the exact interface to the main problem

For even n, A_n=M_(n,0), d_n=dim A_n=Cat_(n/2), and V_n is the complete singlet isometry. The physical channel is

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]

The joint input is A_n tensor A_n, not the whole A_(2n). Complete references and genuine complementary outputs are retained. Write

\[
t_K(\tau)=2S(K\tau)-2S(K^c\tau)-S(\tau)
          =S(\tau)-2I(R:E).
\]

For a fixed physical error budget k, impose the exact Knill--Laflamme equations for every Pauli error of weight <=k, including degenerate codes. Local and joint restricted flat optima are b_n^k and T_n^k. Their defect is F_n^k=T_n^k-2b_n^k.

The Round 10 reduction, already derived in root/COMBINED_RESIDUAL_REDUCTION.md, states

\[
F_n^k-2g(B_{n,k})-2c_{d_n}
\le \mathcal G_n
\le F_n^k+g(B_{2n,k})+c_{d_n^2},
\tag{1}
\]

where B_(L,k)=sum_(w<=min(2k,L)) 3^w binom(L,w), g(s)<=2log s+log e, and c_d<=log(1+ln d). Thus an effective uniform bound on F_n^k is sufficient. Merely observing F_n^k=o(n), without an effective tail, is not the missing theorem.

For k_n=floor(sqrt(n)/(8ceil(log(6n)))), the known expurgation bound implies the convenient all-n upper estimate

\[
g(B_{2n,k_n})+c_{d_n^2}
\le \tfrac12\sqrt n+3\log(n+1)+3.
\tag{2}
\]

Indeed, when k_n>0, g(B_(2n,k_n))<=sqrt(n)/2+2log(2k_n+1)+log e; also 2k_n+1<=n+1 and c_(d_n²)<=log(1+2n ln2)<=1+log(n+1). When k_n=0, g=0 and the same larger bound holds.

## 2. Primary literature inspected and precise scope

The following are tools or obstructions, not claims that existing literature solves M.

1. D. Sutter, V. B. Scholz, A. Winter, R. Renner, *Approximate Degradable Quantum Channels*, arXiv:1412.0980v3, https://arxiv.org/pdf/1412.0980. Full definitions, Lemma 3.3 and Theorem 3.4 were inspected. The additive auxiliary quantity U_Xi and the approximate coherent-information capacity bounds concern coherent information. They do not imply additivity of 2I_c-S(input). Section 5 below gives a self-contained obstruction even for exactly degradable channels.
2. M. Christandl, R. Koenig, R. Renner, *Post-selection technique for quantum channels with applications to quantum cryptography*, arXiv:0809.3019, https://arxiv.org/pdf/0809.3019. Theorem 1 and its proof were inspected. It bounds the diamond norm of a fixed covariant linear map using a purified de Finetti state and a polynomial factor. Our score is nonlinear, the code and decoder are optimized, and a genuine reference must be retained. This theorem does not license replacing an optimizing singlet code by its unflagged permutation average. Section 4 quantifies the actual-channel loss of that replacement.
3. O. Fawzi, A. Shayeghi, H. Ta, *A hierarchy of efficient bounds on quantum capacities exploiting symmetry*, arXiv:2203.02127, https://arxiv.org/abs/2203.02127. Abstract/scope screening only: convergence results include regularized channel divergences; capacity applications include classical and two-way assisted quantum capacity upper bounds. It is not asserted to converge to unassisted Q for this family.
4. G. Smith, J. A. Smolin, A. Winter, *The quantum capacity with symmetric side channels*, quant-ph/0607039, https://arxiv.org/abs/quant-ph/0607039. Abstract/scope screening: an additive convex assisted upper bound, exact for degradable channels, not an all-channel equality to unassisted Q.
5. M. M. Wilde, M.-H. Hsieh, *The quantum dynamic capacity formula of a quantum channel*, arXiv:1004.0458, https://arxiv.org/abs/1004.0458. Scope screening: specific tradeoff formula additivity for Hadamard and erasure channels. A theorem for that formula cannot be transferred to a different entropy functional merely because both contain coherent information.
6. T. Metger, O. Fawzi, D. Sutter, R. Renner, *Generalised entropy accumulation*, arXiv:2203.04989, https://arxiv.org/abs/2203.04989. Abstract/scope screening: a sequential process with a non-signalling constraint and a suitable single-step entropy tradeoff. Arbitrary encoded inputs are not made IID by the theorem; an applicable local tradeoff and reference condition remain to be proved.
7. S. Basu, *Algorithms in Real Algebraic Geometry: A Survey*, arXiv:1409.1534, https://arxiv.org/pdf/1409.1534. Sections 2.1 and 2.5, Theorems 2.1, 2.16 and 2.27 were inspected for effective quantifier elimination and algebraic sample points. They are used in Section 3 only for fixed finite dimensions; no complexity efficiency is claimed.
8. R. Laflamme, C. Miquel, J. P. Paz, W. H. Zurek, *Perfect Quantum Error Correction Code*, quant-ph/9602019, https://arxiv.org/abs/quant-ph/9602019. The existence of the five-qubit code is standard; Section 5 supplies its own stabilizer check and complete information calculation.
9. A. Bhattacharyya, A. Mehta, Y. Zhao, *On the undecidability of quantum channel capacities*, arXiv:2601.22471v1, https://arxiv.org/html/2601.22471v1. Introduction, Theorems 1.1--1.2 and scope discussion were inspected. The stated quantum-capacity result is QMA-hardness for circuit-described general channels, not a proof of uncomputability of ordinary Q. The undecidability theorem concerns a maximal-entanglement-assisted one-shot zero-error classical capacity. Neither conclusion proves a noncomputability result for fixed qubit depolarizing channels.
10. C. Zhu, X. Wang, *Quantum incapacity from observable shadows*, arXiv:2607.24693v3 (2026-10-05), https://arxiv.org/html/2607.24693v3. The latest version changes the title used in v1. Main definitions and equations (1)--(5) were inspected; further supplementary verification is recorded in Section 6. It offers a genuinely complete-reference algebraic comparison criterion. The actual qutrit result and its application to depolarizing K_n are distinct issues.

No checked source is being claimed to supply M as a black box.

## 3. Exact-KL fixed-block optimization is computable, with algebraic code witnesses

### Theorem C1 (fixed n and k)

For fixed finite n and k and algebraic p, b_n^k(p) and T_n^k(p) are computable real numbers. Given any rational accuracy epsilon>0, an algorithm returns an algebraic code projector satisfying all exact physical KL equations and whose score is within epsilon of the corresponding optimum. The algorithm can be astronomically expensive. The entropy-maximizing projector itself need not be algebraic.

For an interval I with algebraic endpoints, the value

\[
\sup_{p\in I}F_n^k(p)
\tag{3}
\]

is computable, without replacing exact KL equations by a floating-point tolerance.

#### Proof: the exact feasible sets

Choose a computable algebraic V_n, as in Round 10 (rational Casimir projector followed by algebraic Gram--Schmidt). Let H_1,...,H_s be a Hermitian algebraic basis of the physical error-product system compressed to the logical input. For a Hermitian projector P of prescribed rank r, KL is equivalent to

\[
P^2=P,\quad P=P^\dagger,\quad\operatorname{Tr}P=r,
\qquad
PH_aP=\frac{\operatorname{Tr}(PH_a)}rP\quad(1\le a\le s).
\tag{4}
\]

To see the last equivalence, if PH_aP=c_aP, taking traces gives c_a=Tr(PH_a)/r. Conversely the displayed equation is scalar compression. Since P is a Hermitian projection, positivity is automatic, and its entries are bounded by one in modulus. Splitting entries into real and imaginary parts makes (4) a compact semialgebraic set over the real algebraic numbers. Empty rank strata can be detected by quantifier elimination. Rank-one strata are nonempty. There are only finitely many r, from 1 to the logical input dimension.

For the two-half problem the input dimension is d_n², the physical embedding is V_n tensor V_n, and the error products range over 2n physical sites. The same argument applies without discarding multiplicities or restricting to product projectors.

#### Proof: a uniform rational polynomial entropy approximation

Put phi(x)=-x log_2 x, with phi(0)=0. For x in (0,1],

\[
\phi(x)=\frac{x}{\ln2}\sum_{j=1}^\infty\frac{(1-x)^j}{j}.
\]

For M>=1 the omitted tail satisfies

\[
0\le\phi(x)-\frac{x}{\ln2}\sum_{j=1}^M\frac{(1-x)^j}{j}
\le\frac{(1-x)^{M+1}}{(M+1)\ln2}
\le\frac{2}{M+1}.
\tag{5}
\]

The first bound follows by replacing 1/j by 1/(M+1) and summing the geometric series. At x=0, both phi and the partial polynomial vanish, so the uniform inequality extends to zero. The elementary inequality ln2>1/2 gives the last bound.

Choose a rational c with |c-1/ln2|<=zeta/2 and M with 2/(M+1)<=zeta/2. Since x sum_(j<=M)(1-x)^j/j<=-x ln x<=1, the rational polynomial

\[
q_M(x)=cx\sum_{j=1}^M\frac{(1-x)^j}{j}
\]

satisfies sup_(x in [0,1])|q_M(x)-phi(x)|<=zeta. Therefore a density matrix Y of dimension d obeys

\[
\left|\operatorname{Tr}q_M(Y)-S(Y)\right|\le d\,\zeta.
\tag{6}
\]

This approximation is uniform at rank-deficient outputs; no spectral-gap assumption or exact zero-eigenvalue decision is used.

For rank r, local score is 2S(K(P/r))-2S(Kc(P/r))-log r. Output matrices depend linearly on P, with algebraic coefficients when p is algebraic. Thus Tr q_M(output) is a polynomial in the real coordinates of P. Approximate log r by a rational with a prescribed error. If each output entropy approximation uses zeta<=z/[4(d_B+d_E)] and the log approximation error is <=z/2, one obtains a rational/algebraic-coefficient polynomial f_r(P) with

\[
\sup_{P\text{ feasible}}|f_r(P)-t_K(P/r)|\le z.
\tag{7}
\]

The dimensions may be exponentially large, but are finite and explicit.

#### Proof: global optimization and witness extraction

For a polynomial f on a nonempty compact semialgebraic set S, the statement exists x in S: f(x)>c is decidable by effective quantifier elimination for rational c. Bisection computes max_S f. Moreover, a nonempty semialgebraic superlevel set has a computable algebraic sample point. Choose z<=epsilon/4, compute each polynomial maximum to error <=epsilon/4, select a rank stratum within the required global tolerance, and extract an algebraic feasible point whose polynomial score is within epsilon/2 of the largest polynomial maximum. Equation (7) then gives an epsilon-optimal exact-KL code. The constants can be tightened; only a finite tolerance budget is needed.

#### Proof: uniform noise intervals and the optimized difference

For variable p, introduce real variables a,b satisfying

\[
a\ge0,\quad b\ge0,\quad a^2=1-p,\quad b^2=p/3.
\tag{8}
\]

The physical Kraus matrices and true complementary matrices then have polynomial entries in a,b and P. All entropy approximations above are uniform in p. The KL feasible sets do not depend on p.

Let f_J(P,p) and f_L(Q,p) approximate joint and local scores to uniform error z, across the finite rank strata. Define the polynomial-objective optimized difference

\[
F_{\rm poly}(p)=\max_P f_J(P,p)-2\max_Q f_L(Q,p).
\]

Uniformly,

\[
|F_n^k(p)-F_{\rm poly}(p)|\le3z.
\tag{9}
\]

For rational c, the condition sup_(p in I) F_poly(p)<=c is the first-order real-algebraic statement

\[
\forall p\in I\ \forall P\in\mathfrak C_{n:n}\ 
\exists Q\in\mathfrak C_n:
f_J(P,p)-2f_L(Q,p)\le c.
\tag{10}
\]

The maxima are attained, so the existential formulation is valid. Finite rank strata are handled by finite disjunctions. Quantifier elimination and bisection compute sup F_poly, and (9) computes (3).

For merely computable p, approximate it by rationals and use the inherited parameter modulus, since the code class is p-independent. This extends computability of the optimized values. Algebraic witness extraction at the rational approximant still gives an exactly feasible code; its score transfers with the same modulus.

**Limit.** This is a fixed-dimension algorithm. It supplies neither an efficient optimizer nor a stopping blocklength for the asymptotic capacity. Strict inequalities with a known positive margin are certifiable; no claim is made that equality of arbitrary entropy expressions is decidable.

## 4. Actual singlet symmetry averaging loses a linear score

### Theorem C2 (score of the full singlet state)

Put

\[
\Omega_n=I_{A_n}/d_n,\qquad
c_n=n-\log d_n,\qquad
h(p)=h_2(p)+p\log3.
\]

For every 0<p<1, define D_B and D_E as below. Then

\[
t_p(\Omega_n)
=n[1-2h(p)]+c_n-2D_B+2D_E,
\qquad0\le D_B,D_E\le c_n.
\tag{11}
\]

Consequently,

\[
n[1-2h(p)]-c_n
\le t_p(\Omega_n)
\le n[1-2h(p)]+3c_n,
\tag{12}
\]

and c_n<=log[(n/2+1)(n+1)]<=2log(n+1).

#### Proof

Let omega_phys=I/2^n, and let rho_phys=V_n Omega_n V_n^dagger=P_singlet/d_n. Directly,

\[
D(\rho_{\rm phys}\Vert\omega_{\rm phys})=n-\log d_n=c_n.
\]

The Bob reference output is I/2^n, so

\[
D_B:=D(\mathcal N_p^{\otimes n}(\rho_{\rm phys})\Vert I/2^n)
=n-S(B)\in[0,c_n],
\tag{13}
\]

by data processing. In the canonical Pauli environment, the output for omega_phys is diag(w_mu), since distinct Pauli strings are Hilbert--Schmidt orthogonal. For any trace-one input, the diagonal environment entries are w_mu. Hence

\[
\begin{aligned}
D_E&:=D((\mathcal N_p^c)^{\otimes n}(\rho_{\rm phys})
\Vert\operatorname{diag}(w_\mu))\\
&=-S(E)-\sum_\mu w_\mu\log w_\mu
=n h(p)-S(E)\in[0,c_n].
\end{aligned}
\tag{14}
\]

Again the upper bound is data processing from the same physical input pair. Substitute S(B)=n-D_B, S(E)=nh-D_E and S(Omega_n)=n-c_n into t=2S(B)-2S(E)-S(input), giving (11). Formula (12) follows from the intervals for D_B and D_E.

For n=2m, the largest binomial coefficient obeys binom(2m,m)>=4^m/(2m+1), because the 2m+1 coefficients sum to 4^m. Since d_n=binom(2m,m)/(m+1), this proves the c_n bound.

### Corollary C2a (a fully explicit permutation-averaging obstruction)

The S_n representation on the full singlet multiplicity space A_n is irreducible. Therefore Schur's lemma gives

\[
\frac1{n!}\sum_{\pi\in S_n}U_\pi\tau U_\pi^\dagger=\Omega_n
\tag{15}
\]

for every input tau on A_n. If h(p)>=1/2+kappa with kappa>0, then

\[
t_p(\Omega_n)\le-2\kappa n+6\log(n+1).
\tag{16}
\]

Pure inputs have t=0, so even the elementary optimum a_n>=0 implies

\[
a_n(p)-t_p(\Omega_n)
\ge2\kappa n-6\log(n+1).
\tag{17}
\]

For even n>=max(32,36/kappa²), the right-hand side is at least kappa n: log_2(n+1)<=sqrt(n) for n>=32. Thus unflagged input symmetrization can lose a linear amount of the actual score. A rank-one input already satisfies every scalar-compression KL condition, so adding exact low-weight KL constraints does not repair this argument.

This does not contradict the postselection theorem for a fixed covariant linear map. That theorem retains a purification and controls a linear-map norm. It does not state monotonicity of the nonlinear optimized score under (15).

### Corollary C2b (the obstruction persists at arbitrarily small positive noise)

Using the inherited rate faithfulness a_n(p)/n->Q(N_p) and coherent-information achievability Q(N_p)>=max(0,1-h(p)), (12) gives, whenever 0<h(p)<1,

\[
\liminf_{n\to\infty}
\frac{a_n(p)-t_p(\Omega_n)}n\ge h(p)>0.
\tag{18}
\]

This is an asymptotic consequence, not an effective starting blocklength. The explicit result (17) needs neither positive capacity nor a coding modulus.

### Corollary C2c (rank window, combined with branch B's entropy-deficit theorem)

Branch B proves, for a joint projector P of rank D,

\[
t_p^{12}(P)\le2t_p(\Omega_n)+3\Delta_P,
\qquad\Delta_P=2\log d_n-\log D.
\tag{19}
\]

Given any verified finite-block benchmark t_p^(12)(P)>=v_n(p), (12) and (19) imply

\[
\boxed{\Delta_P\ge
\frac{v_n(p)-2n[1-2h(p)]-6c_n}{3}.}
\tag{20}
\]

For h(p)>1/2, every nonnegative-score joint code satisfies

\[
\Delta_P\ge\frac23 n[2h(p)-1]-2c_n.
\tag{21}
\]

If an actual finite-block coding certificate supplies v_n>=2n[1-h(p)]-epsilon_n, then

\[
\Delta_P\ge\frac23nh(p)-\frac{\epsilon_n+6c_n}{3}.
\tag{22}
\]

Equation (22) is conditional on the stated benchmark. Rate faithfulness alone supplies only a non-effective o(n) version; it must not be used to invent an effective epsilon_n. In particular, a near-full-rank comparison with Delta=o(n) excludes an easy region but does not cover capacity-scale near-optimal codes at fixed positive noise.

## 5. Exact degradability does not make the tilted score additive

### Theorem C3 (an open-interval obstruction from a five-qubit code)

Let E_epsilon be a qubit erasure channel: Bob receives the input with probability 1-epsilon and a flag otherwise. It is degradable for 0<=epsilon<=1/2. Nevertheless, on the entire parameter interval epsilon in [1/4,1/3],

\[
\max_\tau t_{E_\epsilon}(\tau)=0,
\qquad
\max_\tau t_{E_\epsilon^{\otimes5}}(\tau)\ge13/81>0.
\tag{23}
\]

Thus even exact degradability does not imply single-letter additivity of max(2I_c-S). This is a method counterexample for a different channel, not a counterexample to the depolarizing M.

#### Proof: one use and degradability

An erasure isometry is

\[
|\psi\rangle\mapsto
\sqrt{1-\epsilon}|\psi\rangle_B|e\rangle_E
+\sqrt\epsilon|e\rangle_B|\psi\rangle_E.
\]

For every input tau,

\[
S(B)=h_2(\epsilon)+(1-\epsilon)S(\tau),\quad
S(E)=h_2(\epsilon)+\epsilon S(\tau).
\]

Hence I_c=(1-2epsilon)S(tau) and t=(1-4epsilon)S(tau), whose qubit maximum is max(0,1-4epsilon). To simulate E from B, pass a non-erased Bob input through with probability epsilon/(1-epsilon) and erase otherwise; Bob's preexisting erasure flag maps to the environment erasure flag. This is physical for epsilon<=1/2.

#### Proof: a self-contained five-qubit code

Use the commuting, independent stabilizers

\[
g_1=XZZXI,\quad g_2=IXZZX,\quad
g_3=XIXZZ,\quad g_4=ZXIXZ.
\]

Their common +1 projector is Pi=product_(i=1)^4(I+g_i)/2 and has rank two. The 15 weight-one nonidentity Paulis have pairwise distinct nonzero four-bit syndromes. Therefore every nonidentity Pauli of weight at most two has a nonzero syndrome: a weight-two Pauli is a product of two weight-one errors on distinct sites, so its syndrome is their nonzero difference. Such a Pauli anticommutes with some stabilizer and satisfies Pi U Pi=0. This proves that every region of at most two physical qubits is a logical replacement channel. The exact syndrome check appears in certify_converse.py; the general argument is algebraic and does not depend on numerical optimization.

Prepare the rank-two flat input Pi/2 and a complete logical reference qubit R. Before erasures, R plus the five code qubits form a pure state. If S is the erased set, the environment branch has mutual information I(R:A_S). For |S|<=2 it is zero. If |S|>=3, its complement has at most two qubits, so purity yields

\[
I(R:A_S)+I(R:A_{S^c})=2S(R)=2,
\]

and the second term vanishes. Thus I(R:A_S)=2. Erasure flags are independent of the logical reference, giving the exact leakage

\[
\delta_\epsilon=2\Pr\{\operatorname{Bin}(5,\epsilon)\ge3\}
=2[10\epsilon^3-15\epsilon^4+6\epsilon^5].
\]

Consequently

\[
t_5(\epsilon)=1-4[10\epsilon^3-15\epsilon^4+6\epsilon^5].
\tag{24}
\]

The bracket has derivative 30epsilon²(1-epsilon)²>=0 and value 17/81 at epsilon=1/3. This proves t_5>=13/81 throughout the claimed interval; one-use optimum is zero there. No isolated numerical parameter is a proof criterion.

More generally, for arbitrary channels the exact score-correlation identity is

\[
t_{12}(\tau)-t_1(\tau_1)-t_2(\tau_2)
=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
\tag{25}
\]

It follows just by expanding all three entropies. Degradability only gives I(E1:E2)<=I(B1:B2), leaving an input-correlation term. Local reoptimization slack is therefore genuinely needed.

### A quantitative check on an approximate-degradability route

For any finite channel K, put q_1(K)=max_tau I_c(tau,K), a(K)=max_tau[2I_c-S], and G(K)=a(K tensor K)-2a(K). Since I_c<=S(input), one has 2I_c-S<=I_c. The coding theorem also gives max I_c(K tensor K)<=2Q(K). Consequently

\[
G(K)\le2[Q(K)-a(K)].
\]

If a checked approximate-degradability theorem supplies Q(K)<=q_1(K)+d_AD(K), then

\[
\boxed{G(K)\le2[q_1(K)-a(K)]+2d_{\rm AD}(K).}
\tag{26a}
\]

There are two distinct deficits, not one. At exact degradability d_AD=0, the gap q_1-a can still be nonzero, as the erasure example shows. Moreover, on a block K_(n,p) the environment dimension is at most 4^n; an approximate-degradability error epsilon_n gives continuity terms proportional to epsilon_n n and binary-entropy terms. Fixed physical p does not establish epsilon_n->0, and making d_AD=o(n) still leaves q_1-a to control. This precisely locates the missing hypotheses if that literature is used.

## 6. Complete observable comparison: a useful type of certificate, with an unresolved adaptation

The v3 criterion of arXiv:2607.24693 compares channels N:A->B and M:A->E using a fixed complex-linear adjoint-preserving observable map J:L(B)->L(E). Its exact unbiasedness condition is J^dagger M=N. Writing L_sigma(X)=sigma X on Hilbert--Schmidt space, the outer defect is

\[
\Delta_J(\tau)=L_{N(\tau)}-J^\dagger L_{M(\tau)}J.
\tag{26}
\]

The paper proves that complete positivity of this outer map, together with unbiasedness, gives reference-complete variance domination and then relative-entropy domination for every support-compatible input pair. An algebraic CP factorization therefore controls an infinite family of reference-assisted inequalities.

This is a potentially relevant bridge for the function--operator perspective: it is stronger than checking observables one at a time or checking only unextended inputs. However:

* Complete anti-less-noisy domination by the actual complement gives Q=0, and cannot hold for every p in a positive-capacity interval.
* The paper's exact certificate concerns a qutrit channel with a specified signed observable lift. It is not a certificate for K_(n,p).
* Replacing its conclusion by a scaled or additive-defect version requires a new proof. Tensorization of the exact complete order cannot be assumed for an arbitrary variance inflation factor.
* Ordinary coherent-information additivity does not settle our tilted score, by Theorem C3.

The unresolved adaptation is a **compensated**, code-sensitive comparison: any defect not paid by environment information must be paid by verified local code scores, with a uniform effective residual. No such adapted CP-defect factorization is proved in this file.

The physically relevant **one-site unmodified shadow comparison** has nevertheless been solved exactly in this round: see [SHADOW_CURVE.md](SHADOW_CURVE.md). For every 0<p<=1/4, among every unbiased adjoint-preserving observable map with a CP outer defect, the least noisy depolarizing target is exactly the already known physical clone at r_*(p)=[3-2p-2sqrt(3p(1-p))]/4. The proof handles every map by automatic unitality and Choi-level convex twirling, reduces the full certificate to two scalar quadratic inequalities, and gives an exact dual sum-of-squares upper certificate. Thus the source's observable relaxation does not strengthen this particular physical comparison. The robust unnormalized-Choi statement is eta<=eta_*(p)+(4/7)epsilon when exact unbiasedness/unitality are retained and C_Delta>=-epsilon I. These are closed actual-channel subproblem results, not the missing code-sensitive compensation.

## 7. What this branch closes and what it does not

Proved here:

1. Exact-KL constrained fixed-block optima and uniform finite-interval optimized defects are computable, with algebraic near-optimal code witnesses (C1).
2. The actual full-singlet score has the explicit all-parameter estimate (12), yielding rigorous linear-loss obstacles to unflagged permutation averaging (C2).
3. Combining the actual score with B's rank-deficit theorem locates a high-rank easy region and an extensive-deficit region that still contains the capacity-scale problem (20)--(22).
4. Exact degradability does not imply additivity of the tilted score; the five-qubit erasure counterexample holds on a full parameter interval (C3).
5. The known expurgation cost can be carried into a convenient explicit all-n upper envelope (2).
6. The actual one-site complete-observable-shadow optimization is exactly solved, including all maps and a quantitative approximate-CP bound; its optimum coincides with the physical clone (SHADOW_CURVE.md).

Still open:

\[
\forall p\in I\ \forall P\in\mathfrak C_{n:n}\quad
2\delta_p(P)+t_p(Q_1)+t_p(Q_2)\ge\log\operatorname{rank}P-r_I(n)
\]

for suitable legal local Q1,Q2 and an effective summable r_I. Finite-block computability and exact-reference comparison templates clarify how to certify a candidate proof; they do not supply the missing all-blocklength estimate.
