# C22 — scale-adapted shuffle horizons, complete history truncation, and cumulative obstructions

All logarithms are base 2 unless written `ln`. The channel, full singlet domain, full reference, and complete true environment are those frozen in `../TARGET.md`. The effective actual gain tail remains **open**. This chapter proves legal reductions with explicit errors, strengthens a cumulative-cost obstruction, and states a quantitative conditional closure interface without pretending its missing hypotheses have been established.

## C22.1. Frozen quantities and the imported all-time estimate

For even n let A_n=M_(n,0), d_n=dim A_n, K=K_(n,p), and
\[
 t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\quad
 a_n=\max_\rho t_K(\rho),\quad
 b_n=\max_\tau t_{K\otimes K}(\tau),\quad G_n=b_n-2a_n.
\tag{C22.1}
\]
The joint input domain is A_n tensor A_n. Fix any exact local optimizer alpha and exact joint optimizer tau. Define
\[
 \mathcal T_n=\binom n2^{-1}\sum_{i<j}\operatorname{Ad}_{S_{ij}},\qquad
 \mathcal P_{n,t}=\exp[t(\mathcal T_n-\mathrm{id})],
\tag{C22.2}
\]
and
\[
 W_n(t)=\{b_n-t_{K\otimes K}[(\mathcal P_{n,t}\otimes\mathcal P_{n,t})\tau]\}
 -2\{a_n-t_K(\mathcal P_{n,t}\alpha)\}.
\tag{C22.3}
\]
Round21 Theorem C21.1 proves, for every t>=0,
\[
 |G_n-W_n(t)|\le 8\log_2d_n\,e^{-t/(n-1)}\le8n e^{-t/(n-1)}.
\tag{C22.4}
\]
Its physical inputs are the irreducibility of the singlet permutation representation, actual covariance of both K and Kc, and the complete random-transposition MLSI of Gao–Rouze, arXiv:2102.04146v3, Proposition 7.3 and Example 7.4. The normalization is total event rate 1 in (C22.2), hence entropy decay exp[-t/(n-1)]. No fixed-p test or approximate singlet is used.

## C22.2. An effective scale-adapted time reduction

Let psi(m)>=0 be any explicitly specified function and choose
\[
 u_m=(m-1)\psi(m),\qquad q_m=e^{-\psi(m)}.
\tag{C22.5}
\]
Write m_j=2^j n. Applying (C22.4) to a finite number of scales gives
\[
 \left|\sum_{j=0}^{J-1}\frac{G_{m_j}}{2m_j}
 -\sum_{j=0}^{J-1}\frac{W_{m_j}(u_{m_j})}{2m_j}\right|
 \le4\sum_{j=0}^{J-1}q_{m_j}.
\tag{C22.6}
\]
If the right-hand series has an explicit convergent bound, the inherited absolute convergence of the nonnegative G-tail and |W_m|<=G_m+8m q_m show that the W-series is also absolutely convergent. Taking the limit of these finite sums yields
\[
 \boxed{\left|T_G(n,p)-\sum_{j\ge0}\frac{W_{2^jn}(u_{2^jn})}{2^{j+1}n}\right|
 \le B_\psi(n):=4\sum_{j\ge0}e^{-\psi(2^jn)}.}
\tag{C22.7}
\]
This is a reduction of the unknown signed quantity with a controlled outer boundary. It is not an upper bound on that unknown signed sum.

### A simple O(log log n)-layer horizon

Set x_m=1+ln m and, for any fixed gamma>1,
\[
 \psi_\gamma(m)=\gamma\ln x_m,\qquad q_m=x_m^{-\gamma}.
\tag{C22.8}
\]
Since x_(2^jn)=x_n+j ln2, the decreasing-function integral test gives
\[
 \begin{aligned}
 B_\gamma(n)
 &\le4\left[x_n^{-\gamma}+\int_0^\infty(x_n+s\ln2)^{-\gamma}ds\right]\\
 &=\boxed{4\left[x_n^{-\gamma}+\frac{x_n^{1-\gamma}}{(\gamma-1)\ln2}\right]}\longrightarrow0.
 \end{aligned}
\tag{C22.9}
\]
Thus one can stop the same actual auxiliary shuffle at u_n=gamma(n-1)ln(1+ln n), instead of (n-1)ln n, while retaining an effective vanishing dyadic boundary. With slabs of length theta n the number of slabs is O(log log n), not O(log n). This reduces a real growing-time burden. It trades the original 8/n outer error for the slower explicit error (C22.9).

### Near-borderline horizon

For delta>0 put y_m=ln(e x_m)=1+ln x_m and
\[
 \psi_\delta(m)=\ln x_m+(1+\delta)\ln y_m,
 \qquad q_m=\frac1{x_m y_m^{1+\delta}}.
\tag{C22.10}
\]
Again the integral test, now using dy/dx=1/x, gives
\[
 \boxed{B_\delta(n)\le4\left[\frac1{x_n y_n^{1+\delta}}
 +\frac{y_n^{-\delta}}{\delta\ln2}\right]}\longrightarrow0.
\tag{C22.11}
\]
The horizon has leading growth (n-1)ln ln n, with an extra (1+delta)(n-1)ln ln ln n needed in this summability estimate. An additive constant c>=0 in either psi simply multiplies B by e^(-c), at an extra O(c) slabs.

### A sharp boundary for this particular budgeting method

Suppose, along a dyadic ray m_j=2^jn, that
\[
 \psi(m_j)\le\ln(1+\ln m_j)+C
\tag{C22.12}
\]
for all sufficiently large j. Then
\[
 q_{m_j}\ge\frac{e^{-C}}{1+\ln n+j\ln2},
\tag{C22.13}
\]
whose sum diverges. Therefore a nonnegative per-scale budget based only on the upper estimate (C22.4) cannot stop this early and still obtain a summable outer error. This does not prove divergence of the true signed residuals, nor rule out additional cancellations beyond (C22.4).

## C22.3. The same late-flow reduction retains arbitrary quantum memory

For an arbitrary finite quantum memory C and rho_AC, keep C untouched by physical permutations and K. Define the helper score
\[
 t_{K|C}(\rho)=2S(B|C)-2S(E|C)-S(A|C).
\tag{C22.14}
\]
This is a boundary helper; it is not a replacement for the operational full-purifier score (C22.1).

Let omega=I_A/d_n and sigma_X=K_X(omega), where K_A=id, K_B=K, K_E=Kc. The complete physical twirl maps rho_XC to sigma_X tensor rho_C. Since log sigma_X is fixed by this twirl, on the support of rho_C we have
\[
 D_X^C:=D(\rho_{XC}\|\sigma_X\otimes\rho_C)
 =S(\sigma_X)-S(X|C)_\rho.
\tag{C22.15}
\]
Consequently
\[
 F_{K|C}:=t_{K|C}(\rho)-t_K(\omega)
 =D_A^C+2D_E^C-2D_B^C,
 \qquad -D_A^C\le F_{K|C}\le3D_A^C.
\tag{C22.16}
\]
Here data processing gives D_B^C,D_E^C<=D_A^C. Also
\[
 D_A^C=\log_2d_n-S(A|C)\le2\log_2d_n.
\tag{C22.17}
\]
Complete MLSI therefore gives, with q=e^(-t/(n-1)),
\[
 D_A^C[(\mathcal P_{n,t}\otimes\mathrm{id}_C)\rho]
 \le2q\log_2d_n,
 \qquad |F_{K|C}(\rho_t)|\le6q\log_2d_n.
\tag{C22.18}
\]
For a joint domain A_n tensor A_n, the corresponding initial bound is 4log d_n. Comparing a joint helper with twice a local helper, the two-sided range in (C22.16) yields the dimension-free-in-C bound
\[
 |F_{K\otimes K|C_J}(\tau_t)-2F_{K|C_L}(\rho_t)|
 \le16q\log_2d_n.
\tag{C22.19}
\]
This allows late shuffle evolution to be discarded without measuring or bounding the dimension of a carried quantum boundary. It does not bound the earlier signed contributions.

## C22.4. Poisson history and a complete short-slab truncation

Let theta=1/(8e). A slab has length Delta<=theta n. The actual shuffle has the Poisson expansion
\[
 \mathcal P_{n,\Delta}=e^{-\Delta}\sum_{r\ge0}\frac{\Delta^r}{r!}\mathcal T_n^r.
\tag{C22.20}
\]
It is the mean of the ordered word U_H=S_(e_r)...S_(e_1), where r is Poisson(Delta) and the e_i are independent uniform unordered pairs. Poisson thinning makes the event counts on all pairs independent Poisson(Delta/M), M=binom(n,2). Its support graph is therefore exactly G(n,q), with
\[
 q=1-e^{-\Delta/M}\le\frac{\Delta}{M}\le\frac{2\theta}{n-1}.
\tag{C22.21}
\]
For k>=2 and k<=n, any connected component of at least k vertices contains a connected k-set and hence a spanning tree. Union-bound over a distinguished vertex, its k-1 partners and Cayley trees gives
\[
 \begin{aligned}
 \Pr\{\max|\mathrm{component}|\ge k\}
 &\le n\binom{n-1}{k-1}k^{k-2}q^{k-1}\\
 &\le n\frac{k^{k-2}(2\theta)^{k-1}}{(k-1)!}\\
 &\le en(2e\theta)^{k-1}=en4^{1-k}.
 \end{aligned}
\tag{C22.22}
\]
The last inequality follows from (k-1)!>=((k-1)/e)^(k-1) and (k/(k-1))^(k-1)<=e. For k>n the probability is exactly zero.

Divide any chosen horizon u_n>0 into L_n=ceil[u_n/(theta n)] slabs, all of length <=theta n. For each slab replace its word by the identity if its support graph has a component >=k. This is an actual random physical permutation channel, denoted \(\widetilde P_n\) after all slabs. The bad event is permutation invariant; the modified word law remains invariant under relabeling the n physical sites. It preserves A_n and intertwines with both K and Kc. No trace over the true bath or its coherences is involved.

Couple the original and modified words by using the same underlying Poisson events. They agree unless a bad slab occurs. For one block the failure probability is <=L_n en4^(1-k). For two independent blocks it is <=
\[
 \epsilon_n^{\rm graph}=\min\{1,2L_nen4^{1-k}\}.
\tag{C22.23}
\]
For every input with an arbitrary untouched memory C,
\[
 \frac12\left\|[(\mathcal P_{n,u_n}\otimes\mathcal P_{n,u_n})\otimes\mathrm{id}_C](\rho)
 -[(\widetilde P_n\otimes\widetilde P_n)\otimes\mathrm{id}_C](\rho)\right\|_1
 \le\epsilon_n^{\rm graph}.
\tag{C22.24}
\]
Indeed the two output states are convex mixtures of coupled histories; on agreement they are identical and on disagreement trace distance is at most 1. The argument is dimension independent in C. Equivalently the diamond-norm channel difference is at most 2epsilon. It does not compare old purifiers of different means.

### A cutoff with particularly simple global constants

Choose
\[
 k_n=1+\left\lceil\log_4(2eL_n n^5)\right\rceil.
\tag{C22.25}
\]
Then (C22.23) is <=n^(-4), or zero if k_n>n. For the coarse horizons above, k_n=O(log n) and L_n=O(log log n). The extra log L_n compared with the preliminary cutoff in TARGET.md buys a simpler uniform error bound.

## C22.5. Score and dyadic errors of the graph truncation

At trace distance epsilon, the entropy continuity estimate on a d-dimensional system is
\[
 |S(\rho)-S(\sigma)|\le\epsilon\log_2d+\bar h_2(\epsilon),\quad
 \bar h_2(x)=h_2(\min\{x,1/2\}).
\tag{C22.26}
\]
This slightly loose form is valid for every 0<=epsilon<=1 and d>=1. It follows from the sharp finite-dimensional entropy continuity bound, or the elementary mixture proof with the same loose dimension factor. Since dim A_n<=2^n, dim B=2^n and the actual Pauli bath has dim E=4^n, data processing and (C22.26) give
\[
 |t_K(\rho)-t_K(\sigma)|\le7n\epsilon+5\bar h_2(\epsilon).
\tag{C22.27}
\]
On the joint domain the first term is 14n epsilon. Thus if \(\widetilde W_n\) is (C22.3) with the truncated endpoint shuffles,
\[
 |W_n(u_n)-\widetilde W_n|
 \le28n\epsilon_n+15\bar h_2(\epsilon_n).
\tag{C22.28}
\]
For (C22.25), epsilon_n<=n^(-4)<=1/16, hence
\[
 \eta_n:=28n^{-3}+15h_2(n^{-4})
 \le28n^{-3}+15n^{-4}(4\log_2n+\log_2e).
\tag{C22.29}
\]
The scalar inequality h_2(x)<=x log_2(e/x) follows from -(1-x)ln(1-x)<=x. Summing the geometric and arithmetico-geometric series exactly gives
\[
 \boxed{
 \sum_{j\ge0}\frac{\eta_{2^jn}}{2^{j+1}n}
 \le E_{\rm graph}(n):=
 \frac{224}{15n^4}
 +\frac{240(4\log_2n+\log_2e)}{31n^5}
 +\frac{960}{961n^5}.}
\tag{C22.30}
\]
For example, the first term is 14n^(-4)/(1-2^(-4)); the last term uses sum_j j r^j=r/(1-r)^2 with r=2^(-5). Combining finite sums first, then passing to the absolutely convergent limit, proves
\[
 \boxed{
 \left|T_G(n,p)-\sum_{j\ge0}\frac{\widetilde W_{2^jn}}{2^{j+1}n}\right|
 \le B_\psi(n)+E_{\rm graph}(n).}
\tag{C22.31}
\]
This is an explicit, all-block, all-p reduction to O(log log n) short layers with O(log n) support components. Its remaining relative signed sum is still unknown.

If a boundary helper t_(K|C) is required, Winter's conditional-entropy continuity bound (arXiv:1507.07775, Lemma 2) gives
\[
 |t_{K|C}(\rho)-t_{K|C}(\sigma)|
 \le14n\epsilon+5g(\epsilon),\quad
 g(x)=(1+x)h_2(x/(1+x)).
\tag{C22.32}
\]
The analogous relative joint-minus-two-local error is <=56n epsilon+15g(epsilon), independent of dim C. This variant does not discard quantum boundary memory.

## C22.6. An event-count cutoff for future cut-error budgets

Graph component size does not bound repeated events within that component. If a diagram expansion introduces a term per event, a separate event-count cutoff is needed.

For one block across the whole horizon u_n, the total event count R is Poisson(mu), mu=u_n. Its generating function at 2 is E 2^R=e^mu. Hence for any a>=0,
\[
 \Pr\{R\ge2\mu+a\}
 \le e^\mu 2^{-2\mu-a}
 =e^{-(2\ln2-1)\mu}2^{-a}\le2^{-a}.
\tag{C22.33}
\]
Taking
\[
 R_{\max}(n)=\left\lceil2u_n+7\log_2n\right\rceil
\tag{C22.34}
\]
makes the failure probability for one block <=n^(-7), and for either of the two blocks <=2n^(-7)<=n^(-6). Apply this replacement separately in each block, so the two endpoint shuffles remain independent channels and the baseline alpha tensor alpha remains a product of their local means. Relabel replaced words by the empty word when counting effective events. Merging these records does not change any Holevo information because all their conditional output states are identical for every input. Replacing such full histories by identity is again a legal covariant random permutation. It can be coupled after the graph truncation with additional trace-distance error <=n^(-6). The extra relative score error is <=28n^(-5)+15h_2(n^(-6)); its dyadic tail is explicitly bounded by
\[
 E_{\rm event}(n)=\frac{896}{63n^6}
 +\frac{960(6\log_2n+\log_2e)}{127n^7}
 +\frac{5760}{16129n^7}.
\tag{C22.35}
\]
The calculation is the same as (C22.30), with powers 6 and 7. On the good histories a proposed expansion with at most c cuts per event has at most
\[
 N_n\le2cR_{\max}(n)=O(n\log\log n)
\tag{C22.36}
\]
cuts for the horizons (C22.8)/(C22.10). It remains a proof obligation to show a particular expansion uses O(R) cuts: enumerating all pairs of events would instead introduce O(R^2) terms and can destroy a sublinear error budget.

## C22.7. Extensive optimizer loss already occurs at a linear horizon

The prior obstruction can be strengthened from t~n ln n to a fixed number of macroscopic slabs. For p in [1/8,1/4), Round21 gives
\[
 t_K(\omega_n)\le-n/4+6\log_2(n+1),\qquad a_n,b_n\ge0.
\tag{C22.37}
\]
The canonical score estimate and MLSI imply, for q=e^(-t/(n-1)),
\[
 \begin{aligned}
 L_J(n,p,t)&\ge n/2-12\log_2(n+1)-6nq,\\
 L_L(n,p,t)&\ge n/4-6\log_2(n+1)-3nq.
 \end{aligned}
\tag{C22.38}
\]
Choose s_n=(n-1)ln64, so q=1/64. For n>=1024, log_2(n+1)/n is decreasing and log_2(1025)<11. Therefore
\[
 \begin{aligned}
 L_J(n,p,s_n)/n
 &\ge1/2-132/1024-6/64=71/256>1/4,\\
 L_L(n,p,s_n)/n
 &\ge1/4-66/1024-3/64=71/512>1/8.
 \end{aligned}
\tag{C22.39}
\]
Thus
\[
 \boxed{L_J(n,p,s_n)\ge n/4,\qquad L_L(n,p,s_n)\ge n/8}
\tag{C22.40}
\]
for every exact joint/local optimizer, every p in that interval and every even n>=1024. There are only O(1) short slabs of length <=theta n up to s_n; small history components do not make either optimizer's individual loss sublinear, even over that early interval. Any argument paying these two positive costs separately therefore misses an essential cancellation already at a linear time horizon.

For completeness the same extensive bounds hold at the coarse gamma=2 horizon u_n=2(n-1)ln(1+ln n), n>=1024. Indeed ln2>2/3 gives q<9/529; the required rational comparisons are 33/256+54/529<1/4 and 33/512+27/529<1/8. Both sides of (C22.40) consequently remain extensive after replacing n ln n by n ln ln n.

## C22.8. Small slab components do not stay small across layers

The cumulative support graph through horizon t has independent edge absence probability exp[-t/M]. At t_n=(n-1)ln n it is exactly
\[
 G\big(n,1-e^{-2\ln n/n}\big).
\tag{C22.41}
\]
For a set S of k<=n/2 vertices, the probability it has no edge to its complement is exp[-2k(n-k)ln n/n]. A disconnected graph has such an S. Split the union bound at k=n/4. For k<=n/4,
\[
 \binom nk e^{-2k(n-k)\ln n/n}
 \le\frac{n^k}{k!}n^{-3k/2}=\frac{n^{-k/2}}{k!}.
\tag{C22.42}
\]
For n/4<k<=n/2, k(n-k)>=3n^2/16. Summing binomial coefficients by 2^n proves
\[
 \Pr\{G\text{ disconnected}\}
 \le e^{n^{-1/2}}-1+e^{n\ln2-(3/8)n\ln n}
 \le2n^{-1/2}\quad(n\ge64).
\tag{C22.43}
\]
The last step follows from e^x-1<= (8/7)x for 0<=x<=1/8, and the second term <=(6/7)n^(-1/2) for n>=64; the exponential term is decreasing faster thereafter (these elementary monotonicities can also be checked by differentiation).

There is a stronger separator obstruction that also applies to the shorter coarse horizons. At t=(n-1)psi(n), any partition A,B,C with |A|,|B|>=n/4 has no A--B edge with probability at most exp[-psi(n)n/8]. There are at most 3^n such labeled partitions, so
\[
 \boxed{\Pr\{\exists A,B,C:\ |A|,|B|\ge n/4,\ E(A,B)=\emptyset\}
 \le\min\{1,\exp[n\ln3-n\psi(n)/8]\}.}
\tag{C22.44}
\]
If C has size <n/4 and every component of \(G\setminus C\) has size <=n/2, its components can be grouped into two sets A,B of size >=n/4: choose a component of size in [n/4,n/2] if one exists; otherwise accumulate components until first reaching n/4, giving total <n/2. The remaining vertices have size >=n/4. Therefore (C22.44) also bounds the probability of a 1/2-balanced vertex separator of size <n/4. Whenever psi(n)->infinity, that probability tends to zero. In particular this holds at the O(n ln ln n) and near-borderline horizons above.

Coupling with graph/event truncation only adds the corresponding bad-history probability to (C22.43)/(C22.44). Thus bounding component size within each slab does not supply a persistent small component representation of the whole history. These are statements about the literal support graph, not lower bounds on every possible representation or on the actual signed gain. The special permutation algebra, quantum recovery, or signed cancellation may allow a different compression; this proof does not rule it out.

## C22.9. A quantified, genuinely conditional error aggregation interface

This subsection connects the dimension-free binary-flag estimates developed by A/B to the event count. It is a conditional theorem; its common-tree divergence and comparison hypotheses are not proved here for the actual optimizers.

Let c indexed cut states live on a common probability space (possibly a recorded tree). Suppose each cut has a nonnegative relative-entropy charge d_i, in bits, and a comparison trace distance
\[
 \delta_i\le\min\{1,\sqrt{(\ln2)d_i/2}\}.
\tag{C22.45}
\]
This is quantum Pinsker, provided d_i is the relative entropy of the two actual states being compared at that cut. Assume the total expected charge is <=D and the total expected cut count is <=N. By Cauchy--Schwarz on the measure space of all cuts, followed by Jensen for the concave increasing function g(x)=(1+x)h_2(x/(1+x)),
\[
 \sum_i\mathbb E\delta_i\le\sqrt{(\ln2)ND/2},\qquad
 \sum_i\mathbb E[\delta_i+g(\delta_i)]
 \le N[x+g(x)],\quad x=\min\{1,\sqrt{(\ln2)D/(2N)}\}.
\tag{C22.46}
\]
For random cut count <N one may pad with zero-cost cuts; or directly use a measure of mass N. The bound also follows when a deterministic cutoff N is available. The formulas are interpreted as zero when N=0.

If each signed two-flag kernel error is <=10[delta_i+g(delta_i)], their cumulative error is <=10N[x+g(x)]. This count-free-in-boundary-dimension estimate remains meaningful for complete quantum side information. Since
\[
 g(x)\le x\log_2(2e/x)\quad(0<x\le1),
\tag{C22.47}
\]
the error is O(sqrt(ND)[1+log(N/D)]) when D<=N. In particular N=O(n ln ln n) and D=O(log n) would give O(sqrt(n ln n ln ln n) ln n), which is sublinear and yields a summable dyadic tail. A bounded initial boundary potential and separately summable comparison-state regret would have to be added.

Three cautions are mathematical hypotheses, not bookkeeping preferences:

1. A root relative-entropy budget cannot be charged afresh at every cut. The d_i must form an actual nonnegative common-tree information ledger.
2. A recovery/DPI decrement is not automatically D(rho_i||sigma_i) for the desired physical comparison. This connection must be proved, for example by a compatible recovery construction and the correct trace/fidelity bound.
3. Comparison states must retain the actual K/Kc output relation and external local reoptimization costs. Independent recoveries on A,B,E need not come from one physical input.

This isolates a sufficient scale of error without assuming the missing physical estimate. It does not establish the D=O(log n) or comparator hypotheses.

## C22.10. Coarse stopping tolerates fixed amplification per time layer

There is a useful consequence of the shortened horizon beyond reducing an event count. A physically proved layer estimate need not have a stability constant uniform over all layers: any fixed amplification per layer becomes only polylogarithmic in n.

Here is a precise conditional closure theorem. Suppose an actual boundary-complete expansion of the graph/event-truncated process at the gamma>1 horizon gives nonnegative, independently defined defects E_(n,l) such that
\[
 \widetilde W_n\le E_{n,L_n},\qquad
 E_{n,0}\le C_0n^\beta,\qquad
 E_{n,\ell}\le A E_{n,\ell-1}+C_1n^\beta,
\tag{C22.48}
\]
where 0<=beta<1, A>1, C_0,C_1 are explicit and uniform on a declared p-interval. The defects must come from the actual boundary/comparator estimate, not be defined as the unestimated future signed gain.

The recurrence gives
\[
 E_{n,L_n}\le A^{L_n}\left(C_0+\frac{C_1}{A-1}\right)n^\beta.
\tag{C22.49}
\]
Since L_n<=1+(gamma/theta)ln x_n, put
\[
 r=\left\lceil\frac{\gamma\ln A}{\theta}\right\rceil,
 \qquad C_*=A\left(C_0+\frac{C_1}{A-1}\right).
\tag{C22.50}
\]
Then \(A^{L_n}\le A x_n^r\) and hence \(\widetilde W_n\le C_* n^\beta x_n^r\). Let rho=2^(beta-1), which is strictly less than 1. The dyadic sum is explicitly
\[
 \begin{aligned}
 \sum_{j\ge0}\frac{C_* (2^jn)^\beta(x_n+j\ln2)^r}{2^{j+1}n}
 &=\frac{C_*n^{\beta-1}}2
 \sum_{k=0}^{r}\binom rk x_n^{r-k}(\ln2)^k M_k(\rho),\\
 M_k(\rho)&=\left(\rho\frac d{d\rho}\right)^k\frac1{1-\rho}.
 \end{aligned}
\tag{C22.51}
\]
Every M_k is a specified rational function of rho; the displayed finite expression is computable and tends to zero after multiplication by n^(beta-1). Therefore (C22.48) would imply the genuine effective tail
\[
 \boxed{T_G(n,p)\le
 \frac{C_*n^{\beta-1}}2\sum_{k=0}^{r}\binom rk x_n^{r-k}(\ln2)^k M_k(2^{\beta-1})
 +B_\gamma(n)+E_{\rm graph}(n)+E_{\rm event}(n).}
\tag{C22.52}
\]
Unlike a requirement of uniform stability as L grows, this permits an arbitrary fixed A on each compact p-interval. At the older L~ln n horizon the same A^L can become a power of n and consume the entire sublinear gain. The price here is a slower but explicit logarithmic outer error B_gamma.

Two limitations are essential. First, (C22.48) is still a missing physical estimate, not a theorem about the actual optimizer established by this branch. Second, A is allowed per **whole slab**, not per elementary event; amplification A^(number of events) would still be exponentially large and is not rescued by coarse stopping. Cancellation or a local gain must control the O(n) events inside a slab before this lemma applies.

### Optimizing the prefactor of n ln n gives a stronger polynomial conclusion

The root agent proposed the following sharper tradeoff, independently checked here. Assume the actual recurrence (C22.48) is valid for all slabs of duration <=theta n, with explicit C0,C1 and a fixed nonnegative amplification A (not necessarily >1). Put
\[
 A_*:=\max\{2,A\},\quad
 \kappa:=\frac{\ln A_*}{\theta},\quad
 C':=A_*\left(C_0+\frac{C_1}{A_*-1}\right),\quad
 c:=\frac{1-\beta}{1+\kappa}>0.
\tag{C22.53}
\]
Choose the horizon
\[
 v_n=c(n-1)\ln n,\qquad L_n\le1+(c/\theta)\ln n.
\tag{C22.54}
\]
Replacing A by the larger A_* is harmless for nonnegative defects. The recurrence and layer count give
\[
 \widetilde W_n\le C'n^{\beta+\kappa c},
 \qquad |G_n-W_n(v_n)|\le8n^{1-c}.
\tag{C22.55}
\]
The chosen c solves beta+kappa c=1-c, so both terms have the same sublinear exponent. Graph/event cutoffs can be selected as in (C22.25)/(C22.34) at this horizon. Therefore the conditional theorem strengthens to
\[
 \boxed{T_G(n,p)\le
 \frac{(C'+8)n^{-c}}{2-2^{1-c}}
 +E_{\rm graph}(n)+E_{\rm event}(n).}
\tag{C22.56}
\]
If C0=C1=C then C'=C A_*^2/(A_*-1). This makes explicit that any fixed per-layer amplification is compatible with a polynomial effective tail once a genuine n^beta, beta<1, physical defect recurrence is available: shorten the prefactor of n ln n rather than insist on the full mixing horizon. The exponent c may be small; it is nevertheless explicit and positive.

This conclusion is stronger than (C22.52) under its power-law recurrence hypothesis. The O(n ln ln n) horizon remains useful as an unconditional representation reduction and when only a slower sublinear defect estimate is available. Neither result proves that the actual recurrence (C22.48) holds. In particular (C22.56) must never be cited as an established actual G-tail bound.

## C22.11. An actual-singlet obstruction to substituting root divergence for the missing per-cut comparison

There is a fully explicit reason the common-tree hypothesis in (C22.45) cannot be dropped. This construction concerns legal physical histories and arbitrary legal inputs; no optimizer claim is made.

Use n=4m physical spins, grouped into m four-spin singlet modules. In each module let
\[
 |0_L\rangle=|s_{12}s_{34}\rangle,\quad
 |1_L\rangle=|(t_{12},t_{34})_{J=0}\rangle,\quad
 |\pm_L\rangle=(|0_L\rangle\pm|1_L\rangle)/\sqrt2.
\tag{C22.57}
\]
The physical swap S12=diag(-1,+1) maps |+_L> to -|-_L> and conversely. Independent fair bits h_1,...,h_m control these disjoint physical swaps. Starting from rho=|+_L><+_L|^tensor m, their conditional states |h><h| form an orthonormal basis of a D=2^m-dimensional code subspace of the COMPLETE A_n. All support-graph components have only two physical sites. Write omega_code=I_code/D and
\[
 \beta=(1-q)\omega_{\rm code}+q\rho,\qquad0<q<1.
\tag{C22.58}
\]
Both input history means equal omega_code, while
\[
 D(\rho\|\beta)=-\log_2[q+(1-q)2^{-m}]\le\log_2(1/q).
\tag{C22.59}
\]
If only k of the history bits are retained, the rho conditional input is uniform on the D/2^k matching basis states. The beta conditional input is (1-q)omega_code plus q times that state, so the relative entropy of the partially recorded cq states is exactly
\[
 D_k=-\log_2[q+(1-q)2^{-k}],\qquad D_0=0.
\tag{C22.60}
\]
The increments D_k-D_(k-1) are nonnegative and sum to <=log2(1/q). Nevertheless
\[
 \chi_A(\rho)-\chi_A(\beta)=S(\beta)\ge(1-q)\log_2D=(1-q)m.
\tag{C22.61}
\]
The inequality is ordinary entropy concavity applied to (C22.58). Every reverse-chain bit contribution for rho is 1, whereas every beta contribution lies in [0,1]. Hence the sum of absolute bitwise differences also equals S(beta), not a sublinear quantity. With q=n^(-3), there are N=m flags and total root divergence <=3log2 n, but their actual-reference flag-information difference is Theta(n). This disproves the universal inference that a root divergence ledger itself provides the comparisons required in (C22.45).

The same construction can produce an extensive difference of actual signed score losses, uniformly on an interior interval of physical p. To see this without numerical bath diagonalization, first consider p=1/4. The symmetric cloner
\[
 \mathcal C(\zeta)=\frac23 P_{\rm sym}(\zeta\otimes I_2)P_{\rm sym}
\tag{C22.62}
\]
is CPTP: Tr[P_sym(zeta tensor I)]=3/2, and both marginals equal (2/3)zeta+I_2/6=N_(1/4)(zeta). Thus N_(1/4) is antidegradable, since the complement of one clone can recover the other by tracing out the cloner ancilla. Products and input restrictions preserve antidegradability. For every rho, I(R:B)<=I(R:E), while purity gives their sum 2S(rho); hence Ic<=0 and t<=-S(rho). In particular, for omega_4=I_(A4)/2,
\[
 t_{K_{4,1/4}}(\omega_4)\le-1.
\tag{C22.63}
\]
For p within delta of 1/4, couple each Pauli error distribution. The four-use Bob output, including a rank-two input purifier R, has trace distance <=4delta. Since dim B=16 and dim RB=32, entropy continuity in t=2I(R:B)-3S(R) gives, for epsilon=4delta,
\[
 |t_{K_{4,p}}(\omega_4)-t_{K_{4,1/4}}(\omega_4)|
 \le18\epsilon+4h_2(\epsilon).
\tag{C22.64}
\]
For 0<=delta<=1/1024, epsilon<=1/256 and h_2(epsilon)<=epsilon log2(e/epsilon)<10/256. Therefore the right side is <=29/128, and
\[
 t_{K_{4,p}}(\omega_4)\le-99/128
 \quad\text{for }p\in[1/4-1/1024,1/4].
\tag{C22.65}
\]
The endpoint was used only to prove an inequality; every compact subinterval below 1/4 satisfies the same bound. The actual n-spin omega_code is the product omega_4^tensor m, so its score is at most -(99/128)m. The rho in (C22.57) is pure, hence its score is exactly zero for every p. The actual input scores of beta and omega_code differ by at most 7nq+5h_2(q), from (C22.27), because their trace distance is <=q. Both physical history means are omega_code. Thus their actual score losses satisfy
\[
 \boxed{L_K(\rho,H)-L_K(\beta,H)
 =-t_K(\beta)
 \ge(99/128)m-7nq-5h_2(q).}
\tag{C22.66}
\]
For q=n^(-3), this lower bound is >=n/8 for every n=4m>=8. Indeed the subtracted terms are decreasing with n and at n=8 are at most 7/64+55/512=111/512, using log2(e)<2 and h2(1/512)<11/512; whereas the gap between (99/512)n and n/8 is at least 280/512. Thus the signed loss difference is extensive despite the logarithmic root divergence, disjoint binary history flags, complete singlet legality, and actual noisy K/Kc. What fails is nearoptimal comparison: the product center omega_4^tensor m has an extensive score deficit relative to a_n>=0. This construction does not refute an inequality that explicitly pays external local regret, and is not a G_n counterexample. Nor does this disjoint-pair history law equal the full uniform random-transposition law; it refutes a universal cut/comparator inference that would be applied to arbitrary such physical histories.

The recovery interpretation is also precise: a beta-based recovery acting on a coarse rho marginal need not generate the actual beta history state. Rare beta branches can be typical under rho. The recovered comparison can retain strong correlations even when beta is close to a product center. A proof must bound the recovered state's external score regret, rather than infer it from the reference beta's trace closeness alone.

## C22.12. What has and has not advanced

The branch establishes an effective early stopping of the actual shuffle at O(n ln ln n), with complete-memory versions; a legal O(log n)-component history truncation and explicit dyadic error; an event cutoff supporting O(n ln ln n) cut budgets; earlier extensive optimizer losses; and a rigorous cumulative support-graph/separator obstruction. None depends on p=1/5. The potential flag-error aggregation theorem explains precisely why a once-paid small common-tree divergence budget would be powerful. The conditional layer theorem shows that a fixed per-layer stability loss is compatible with an effective tail at the coarse horizon, provided the missing actual sublinear defect estimate can be proved.

The actual signed early-history sum in (C22.31), or an equivalent external-reoptimized boundary inequality, remains uncontrolled. The branch does not claim a new capacity interval or a vanishing upper bound for T_G.
