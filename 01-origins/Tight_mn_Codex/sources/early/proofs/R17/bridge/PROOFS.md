# C17: fixed-witness positive excursions and lawful local reoptimization

All entropies are in bits. The final tight rate and the preferred effective noise-buffer inequality remain **OPEN**. Sections C17.1–C17.8 are finite-dimensional theorems proved below. Their physical hypotheses are the frozen depolarizing/singlet model and the audited Round16 finite-increment theorem. None uses unknown capacity convergence. These are new research interfaces derived here, not a claim of priority or an achieved physical gain bound.

## C17.1 Objects and the exact Lipschitz constant

Let n be even, A_n=M_(n,0), K_(n,p)=N_p^tensor n Ad_Vn, and
\[
t_{n,p}(\sigma)=2I_c(\sigma,K_{n,p})-S(\sigma),\quad
a_n(p)=\max_{\sigma\in\mathcal S(A_n)}t_{n,p}(\sigma),
\]
\[
T_{n,p}(\tau)=t_{K_{n,p}^{\otimes2}}(\tau),\quad
b_n(p)=\max_{\tau\in\mathcal S(A_n\otimes A_n)}T_{n,p}(\tau),
\quad G_n(p)=b_n(p)-2a_n(p).
\tag{C17.1}
\]
The joint domain is A_n tensor A_n, not full A_(2n). All maxima exist: the state domains are compact and von Neumann entropy is continuous.

Use the increasing entropy coordinate
\[
x=h_4(p)=h_2(p)+p\log_2 3,\quad
p=p(x),\quad 0<p<1/4.
\tag{C17.2}
\]
Write a(x), b(x), T_tau(x), and t_sigma(x) for these functions. The actual finite-noise inequalities proved in Round16 are
\[
0\le t_\sigma(x)-t_\sigma(y)\le2n(y-x),\quad
0\le T_\tau(x)-T_\tau(y)\le4n(y-x),\quad x<y.
\tag{C17.3}
\]
Maximizing over fixed legal input domains preserves the same bounds for a and b. In particular, the two differences T_tau(x)-T_tau(y) and 2a(x)-2a(y) lie in the SAME interval [0,4n(y-x)]. Thus
\[
f_\tau(x):=\frac{T_\tau(x)-2a(x)}n
\quad\text{satisfies}\quad
|f_\tau(x)-f_\tau(y)|\le4|x-y|.
\tag{C17.4}
\]
The constant is 4, not 8. The same argument gives G/n=max_tau f_tau a 4-Lipschitz function. Lawful product maximizers give G>=0.

There is also a useful finite nearoptimality tube. Define
\[
\Delta_\tau(x)=b(x)-T_\tau(x)\ge0.
\]
Subtracting two numbers in [0,4n|x-y|] gives
\[
|\Delta_\tau(x)-\Delta_\tau(y)|\le4n|x-y|.
\tag{C17.5}
\]
Hence a witness that is epsilon-nearoptimal at x0 remains (epsilon+4n|x-x0|)-nearoptimal at x. This does not use Q or nQ-a_n.

## C17.2 A fixed-input positive-part area is sufficient

Let J_x=[u,v] be a closed coordinate interval inside h4((0,1/4)), and I_x a closed interior interval with
\[
d=\operatorname{dist}(I_x,\partial J_x)>0.
\]
Let W be any family of joint states containing at least one epsilon-nearoptimizer for b(x0) for every x0 in I_x. An exact maximizing family corresponds to epsilon=0. Assume the independently established estimate
\[
\sup_{\tau\in W}\int_{J_x}[f_\tau(x)]_+\,dx\le A_n,
\qquad [z]_+=\max(z,0).
\tag{C17.6 OPEN PHYSICAL HYPOTHESIS}
\]
Then, whenever A_n<=4d^2,
\[
\boxed{\sup_{x\in I_x}\frac{G_n(p(x))}n
\le\frac\epsilon n+2\sqrt{A_n}.}
\tag{C17.7}
\]
**Proof.** Fix x0 and choose tau in W with T_tau(x0)>=b(x0)-epsilon. Put
\[
z=[G_n(p(x0))/n-\epsilon/n]_+.
\]
If z=0 the claim is immediate. Otherwise f_tau(x0)>=z, so C17.4 gives
\[
[f_\tau(x0+t)]_+\ge[z-4|t|]_+.
\]
For any 0<r<=d the integral of this tent is
\[
\Phi_r(z):=\int_{-r}^r[z-4|t|]_+dt
=\begin{cases}z^2/4,&0\le z\le4r,\\2rz-4r^2,&z\ge4r.\end{cases}
\tag{C17.8}
\]
Set r=d. If z>4d then A_n>=Phi_d(z)>4d^2, a contradiction. Thus A_n>=z^2/4, proving z<=2sqrt(A_n). This proof selects one state at the queried point and follows THAT SAME state throughout J_x. It never interchanges a maximum with an integral. QED.

Without the smallness threshold, the universally valid bound for every 0<r<=d is
\[
G_n(p(x0))/n\le\epsilon/n+A_n/(2r)+2r.
\tag{C17.9}
\]
Indeed the integral of the possibly negative affine tent is 2rz-4r^2 and is no larger than its positive-part integral. The sharper piecewise inverse of C17.8 can also be used.

This is strictly a weaker sufficient target than bounding integral_J max_tau f_tau: pointwise [f_tau]_+<=G/n, but a small area for EACH fixed witness need not bound the integral of the optimized envelope by the same number. It is still a physical hypothesis requiring proof, not a capacity bound obtained in this round.

### Why the positive part cannot be omitted

On [-1,1], f(x)=1-2|x| has Lipschitz constant2<=4, maximum1, and signed integral zero. Therefore a bound on integral f_tau alone cannot control its positive excursion. One must bound a positive part, a localized positive contribution, or another quantity that prevents cancellation. This is an elementary functional counterexample, not a claim that this profile is realized by an actual singlet input.

## C17.3 Localized and one-sided versions

It is enough that C17.6 holds on [x0-r,x0+r] for the selected nearmaximizer at each query x0. The bound is the inverse of Phi_r in C17.8, plus epsilon/n. The witness need only be controlled in its finite nearoptimality tube C17.5, not along the whole noise domain.

If only one side of length r is available, the exact tent area is
\[
\Psi_r(z)=\int_0^r[z-4t]_+dt
=\begin{cases}z^2/8,&0\le z\le4r,\\rz-2r^2,&z\ge4r.\end{cases}
\tag{C17.10}
\]
Consequently an area bound A_n<=2r^2 implies
\[
G_n(p(x0))/n\le\epsilon/n+\sqrt{8A_n}.
\tag{C17.11}
\]
This handles boundary queries or allows different lawful comparison states on the two sides. It costs a square-root factor sqrt2 relative to a symmetric interval. All thresholds are explicit.

## C17.4 Entropy-coordinate noise buffer

Fix delta>0 with J_x-delta contained in the lawful coordinate domain and define
\[
f^\delta_\tau(x)=\frac{T_\tau(x)-2a(x-\delta)}n.
\tag{C17.12}
\]
Again this is4-Lipschitz: each of the two unnormalized decreasing differences belongs to [0,4n(y-x)]. If the positive-part area for the selected nearmax witnesses is at most A_n(delta), then on the same interior interval, provided A_n(delta)<=4d^2,
\[
b(x0)\le2a(x0-\delta)+\epsilon+2n\sqrt{A_n(\delta)}.
\tag{C17.13}
\]
The corresponding same-noise gain obeys
\[
\boxed{G_n(p(x0))\le4n\delta+\epsilon+2n\sqrt{A_n(\delta)}.}
\tag{C17.14}
\]
Suppose, independently, A_n(delta)<=C n^(-alpha) delta^(-beta), with alpha>0, beta>=0, explicit thresholds. Set delta=n^(-alpha/(beta+2)); then
\[
G_n\le(4+2\sqrt C)n^{1-\alpha/(\beta+2)}+\epsilon.
\tag{C17.15 CONDITIONAL}
\]
The exponent differs from the direct remainder tradeoff of Round16 because an area budget enters through a square root. Delta tending to zero is essential. The probability-coordinate buffer is p_delta=p(h4(p)-delta), with delta=h4(p)-h4(p_delta); on a declared compact interval its conversion to p-p_delta has explicit derivative bounds. No information is lost by using this parameterization.

## C17.5 One lawful local pair: physical usefulness and a selection burden

Fix one joint input tau and two arbitrary lawful local inputs sigma1,sigma2, all held fixed as noise varies. Define
\[
\Theta(x)=T_\tau(x)-t_{\sigma1}(x)-t_{\sigma2}(x),\quad
D_\sigma(x)=2a(x)-t_{\sigma1}(x)-t_{\sigma2}(x)\ge0.
\tag{C17.16}
\]
Both Theta/n and D_sigma/n are4-Lipschitz, and
\[
\Theta/n=f_\tau+D_\sigma/n\ge f_\tau.
\tag{C17.17}
\]
Thus the existence, for every needed joint nearmax witness, of ONE legal local pair with a small integral [Theta/n]_+ implies C17.7. This eliminates the local envelope from the physical integrand and allows direct use of actual noise trajectories. It is a SUFFICIENT, potentially stronger requirement. Selection of such a pair is not free.

In fact
\[
\int[f_\tau]_+\le\int[\Theta/n]_+
\le\int[f_\tau]_++\int D_\sigma/n.
\tag{C17.18}
\]
If D_sigma(x0)<=epsilon_loc, then C17.3 gives
\[
D_\sigma(x)/n\le\epsilon_{loc}/n+4|x-x0|,
\]
and over a symmetric radius r,
\[
\int_{x0-r}^{x0+r}D_\sigma(x)/n\,dx
\le2r\epsilon_{loc}/n+4r^2.
\tag{C17.19}
\]
The r^2 drift term is the SAME order as the tent area that detects a height of order r. Thus simply choosing local optimizers at x0 does not by itself establish a useful area bound. Stronger stability, a localized construction, or explicitly retained reoptimization credit is needed.

### Strict generic selection example, outside the frozen model

Let E_e be a qubit erasure channel, with erasure probability e. Its orthogonal flag formulas are
\[
S(B)=h_2(e)+(1-e)S(\rho),\quad
S(E)=h_2(e)+eS(\rho),
\]
so t_(E_e)(rho)=(1-4e)S(rho). For two independent uses, the both-kept and both-erased branches have weights (1-e)^2,e^2; the one-erasure entropy differences S(rho1)-S(rho2) cancel. Hence
\[
I_c(\tau,E_e^{\otimes2})=(1-2e)S(\tau),\quad
t_{E_e^{\otimes2}}(\tau)=(1-4e)S(\tau).
\]
Therefore a(e)=[1-4e]_+ and b(e)=2[1-4e]_+, so G(e)=0 for every e. At e0=1/4 EVERY state maximizes its objective. Choose tau=I4/4 and pure sigma_i. All three choices are optimal at the anchor, but Theta(e)=2(1-4e)>0 for e<1/4. A fixed-pair positive excursion can therefore be nonzero even when the actual optimized gain is identically zero. This does not refute the depolarizing/singlet bridge; it proves the exact scope of the pair-selection burden.

## C17.6 Exact finite-window comparison of one joint and two local trajectories

This section directly uses the actual Round16 multiplicity kernels. Let u<v denote two probability parameters. For a full purification R_tau of tau, first increase block1 from u to v, conditioned on the unchanged external B2(u); then increase block2 conditioned on B1(v). The chain rule gives
\[
I(R_\tau:B1(u)B2(u))-I(R_\tau:B1(v)B2(v))
=L_{12}(u,v)+M_{12}(u,v),
\tag{C17.20}
\]
where L12 is the SUM of the two genuine internal multiplicity losses and
\[
0\le M_{12}\le2d_n,\quad d_n=\log_2(n/2+1).
\]
For each local input sigma_i with its OWN full purifier R_i,
\[
I(R_i:B_i(u))-I(R_i:B_i(v))=L_i(u,v)+M_i(u,v),
\quad0\le M_i\le d_n.
\tag{C17.21}
\]
For ANY fixed input, t=2I(R:B)-3S(input), so its score drop is exactly twice the mutual-information drop. Consequently
\[
\Theta(v)-\Theta(u)
=-2[L_{12}(u,v)-L_1(u,v)-L_2(u,v)]
-2[M_{12}(u,v)-M_1(u,v)-M_2(u,v)].
\tag{C17.22}
\]
Both M12 and M1+M2 lie in the SAME interval [0,2d_n], so
\[
\boxed{|\Theta(v)-\Theta(u)+2[L_{12}-L_1-L_2]|\le4d_n.}
\tag{C17.23}
\]
It would be unnecessarily loose to add their separate absolute upper bounds and obtain8d_n. All external conditions are opposite-block Bob systems, so the actual joint-invariance scope of the finite-increment theorem is respected. No same-block past environment is inserted as free conditioning.

The buffered version is identical with local windows u_delta->v_delta instead of u->v, where p_delta=p(h4(p)-delta). Each local window remains an actual finite noise increment; the same4d_n comparison holds.

This is an exact physical representation of the witness-triple profile. Positivity of each L separately does NOT fix the sign or size of L12-L1-L2. The needed bound on the positive excursion is still absent.

### Integrated form and an entropy-matched anchor

Fix a left anchor u and an interval of coordinates [h4(u),v_x]. C17.23 and the 1-Lipschitz property of positive part give
\[
\int[\Theta(p(x))/n]_+dx
\le\int\left[\frac{\Theta(u)-2(L_{12}(u,p(x))-L_1(u,p(x))-L_2(u,p(x)))}n\right]_+dx
+\frac{4d_n(v_x-h4(u))}n.
\tag{C17.24}
\]
Each value inside this integral uses ONE COMPLETE finite increment from u, not an accumulating infinitesimal history. Its entire representation error is O(log n/n).

At u=0 the channel is a singlet isometry, so t_0(sigma)=S(sigma). For every joint tau there exist legal sigma1,sigma2 with
\[
S(\sigma1)+S(\sigma2)=S(\tau),
\tag{C17.25}
\]
because S(tau)<=2log(dim A_n) and the continuous path (1-r)|0><0|+r I/d attains every entropy between0 and log d. This is an existence statement with no claim that the pair has good noisy scores. For an entropy-matched pair Theta(0)=0, and C17.24 becomes
\[
\int[\Theta/n]_+dx
\le\frac2n\int[-(L_{12}(0,p(x))-L_1(0,p(x))-L_2(0,p(x)))]_+dx
+\frac{4d_n|J_x|}n.
\tag{C17.26}
\]
The finite-increment theorem includes the noiseless singlet branch J=0; it does not require differentiating entropy at p=0. If only a subinterval J is desired, the same anchored formula restricts the integrals to J and retains the same complete-increment constant.

There is an important tightening at this particular anchor: every old spin label is J=0 deterministically, in both joint sequential updates and in both local updates. Hence every history CMI is EXACTLY ZERO. In fact
\[
L_{12}(0,p)=I(R_\tau:A_1A_2)-I(R_\tau:B_1(p)B_2(p))=\ell_{12,p}(\tau),
\quad L_i(0,p)=\ell_{n,p}(\sigma_i).
\tag{C17.26a}
\]
The equality to leakage follows from purity: I(R:input)=2S(input) and I(R:B)+I(R:E)=2S(input). The arbitrary-size opposite Bob condition in the second joint update does not change the fact that its own old label is deterministic. Thus an entropy-matched triple obeys the stronger EXACT formulas
\[
\boxed{\Theta(p)=-2[L_{12}(0,p)-L_1(0,p)-L_2(0,p)],}
\]
\[
\boxed{\int_{J_x}[\Theta/n]_+dx
=\frac2n\int_{J_x}[-(L_{12}(0,p(x))-L_1(0,p(x))-L_2(0,p(x)))]_+dx.}
\tag{C17.26b}
\]
The 4log error in C17.26 is therefore unnecessary at the noiseless anchor. This sharpening is an exact identification, not a new lower bound on leakage.

C17.26b identifies an explicit remaining mechanism: select lawful local entropy allocations for which the joint input cannot have a large UNPAID CUMULATIVE INFORMATION-RETENTION ADVANTAGE under the actual quantum kernels. A generic entropy-matched selection alone does not control it.

### Entropy-constrained minimum leakage makes the selection problem precise

Let d=dim A_n. For0<=s<=log2 d define
\[
\lambda_n(p,s)=\min_{\sigma\in\mathcal S(A_n):S(\sigma)=s}\ell_{n,p}(\sigma).
\tag{C17.26c}
\]
The constraint is nonempty by the entropy path in C17.25, compact by continuity of entropy, and the minimum is attained because leakage is a continuous entropy expression. Exactly,
\[
a_n(p)=\max_{0\le s\le\log_2d}[s-2\lambda_n(p,s)].
\tag{C17.26d}
\]
For a joint witness tau with S(tau)=S, the following is a SUFFICIENT physical extraction hypothesis:
\[
\min_{s_1+s_2=S}
[\lambda_n(p-\eta,s_1)+\lambda_n(p-\eta,s_2)]
\le\ell_{12,p}(\tau)+r/2.
\tag{C17.26e OPEN}
\]
One can equivalently minimize over the compact set of actual legal state pairs with entropy sum S, so attainment requires no unproved continuity of lambda. The minimizing states sigma_i satisfy
\[
t_{n,p-\eta}(\sigma_1)+t_{n,p-\eta}(\sigma_2)
=S-2[\ell_{n,p-\eta}(\sigma_1)+\ell_{n,p-\eta}(\sigma_2)]
\ge T_{n,p}(\tau)-r.
\tag{C17.26f}
\]
If tau is epsilon-nearoptimal, this yields b_n(p)<=2a_n(p-eta)+r+epsilon. The local states are fully external reoptimizations, not marginal states or their postselected components. No classical label is made free.

This requirement is STRONGER than the preferred score comparison: entropy matching could be unnecessary, and a counterexample to C17.26e would not refute buffered tensorization. It is useful because it exposes exactly what globally small ell fails to provide: a legal local entropy allocation at which low leakage is achievable. The local marginal's purifier is RA_other, not just the global reference R; its leakage can be much larger.

Defining lambda is not itself new physical control and does not remove an optimization over states. A proof must bound this frontier using actual kernels/nearoptimality, or find a weaker extraction relation allowing a paid entropy mismatch. The exact mismatch formula is
\[
T_{n,p}(\tau)-\sum_i t_{n,p-\eta}(\sigma_i)
=[S(\tau)-\sum_i S(\sigma_i)]
-2\ell_{12,p}(\tau)+2\sum_i\ell_{n,p-\eta}(\sigma_i).
\tag{C17.26g}
\]

## C17.7 Optimized response envelopes without assuming smooth optimizer paths

For fixed tau, the function T_tau(p) is differentiable for every p>0. Bob output is strictly positive. A canonical complement has form D_p G_tau D_p with D_p diagonal invertible and analytic and G_tau fixed positive semidefinite; its rank is constant as p varies in a neighborhood of any p>0. Its positive spectrum is locally separated from zero, so entropy on this fixed-rank analytic curve is differentiable. The same holds for each local input.

The optimized values a,b are locally Lipschitz by C17.3 and hence absolutely continuous and differentiable almost everywhere. At a differentiability point p, EVERY exact active maximizer sigma obeys
\[
a_n'(p)=\partial_p t_{n,p}(\sigma).
\tag{C17.27}
\]
Indeed a(q)-t_q(sigma)>=0 with equality at q=p, so the differentiable difference has a local minimum and derivative zero. This argument also proves the analogous statement for b and avoids any assumption of a differentiable or unique maximizing state.

Define physical responses kappa_sigma(p)=-partial_p I(R_sigma:B_p)>=0. Then partial_p t=-2kappa. Thus, at almost every point, all active local maximizers share one response kappa_a(p)=-a'(p)/2, and all active joint maximizers share kappa_b(p)=-b'(p)/2. Consequently
\[
G_n'(p)=-2\kappa_b(p)+4\kappa_a(p)
\quad\text{a.e.}
\tag{C17.28}
\]
At p*=1/4, the inherited exact environment folding has f(p*)=p*, so the complement can reproduce Bob; the channel is antidegradable. For any input I_c<=0 (DPI between complementary outputs gives I(R:B)<=I(R:E), and their difference is2I_c), hence t<=-S<=0. Pure inputs have t=0. Thus a_n(p*)=b_n(p*)=0 and
\[
\boxed{G_n(p)=2\int_p^{1/4}[\kappa_b(u)-2\kappa_a(u)]du.}
\tag{C17.29}
\]
The responses are those of active finite-block maximizers, not a single physical input continued through the interval. No extra optimizer-drift term is required in this value identity, but the integrand need not have a universal sign. Applying the actual kernel theorem to one fixed input does NOT automatically bound this optimized integral. C17.2 is one way to reduce the requisite control to fixed witnesses instead.

## C17.8 Causal measurement comparison and indispensable compensation

This section checks a candidate interface proposed by root and derives a universal conditional inequality from it. It does not assume a measurement makes the whole state classical.

Fix tau_A1A2, a full purifier R, and two copies of K=K_(n,p). Process block2 first: A2->B2 E2. Quantities involving A1 are evaluated BEFORE block1 is processed; those involving B1 or E1 are evaluated AFTER its Stinespring isometry. They belong to this one compatible causal experiment; no copy of A1 is retained alongside its outputs. For any finite POVM {M_x} on B2, take a Stinespring isometry B2->X F for the classical measurement channel. For example
\[
W|\psi\rangle=\sum_x |x\rangle_X|x\rangle_{F_0}\sqrt{M_x}|\psi\rangle_{F_1},\quad F=F_0F_1.
\tag{C17.30}
\]
The marginals XA1, XE1 and XB1 are classical on X after discarding F; the full XFA1 state need NOT be classical on X. Conditional mutual informations involving F below must not be converted to a classical average without further justification.

Write c=I(A1:A2), delta_i=a_n-t_K(tau_i), and define the single-block quantum debt
\[
d_1(U)=I(U:A1)+2I(U:E1)-2I(U:B1)
\]
for U=B2 or its measured marginal X. Define the causal mismatch
\[
T_{\rm caus}=c-I(A1:B2)+2[I(E1:E2)-I(E1:B2)].
\tag{C17.31}
\]
The exact score interaction Xi=c+2I(E1:E2)-2I(B1:B2) satisfies Xi=d1(B2)+T_caus by direct cancellation. Isometric invariance and the CMI chain rule give
\[
r_1:=d_1(B2)-d_1(X)
=I(F:A1|X)+2I(F:E1|X)-2I(F:B1|X).
\tag{C17.32}
\]
Let p_x sigma1x be the lawful steered input on A1 obtained by applying the CP functional Tr[M_x K(.)] to A2. Its average is tau1, and the conditional B1/E1 outputs are K(sigma1x)/K^c(sigma1x). The cq entropy identity therefore gives
\[
d_1(X)=\sum_xp_x t_K(\sigma1x)-t_K(\tau1),
\]
\[
C_X:=\delta_1-d_1(X)=a_n-\sum_xp_x t_K(\sigma1x)\ge0.
\tag{C17.33}
\]
This uses only lawful local scores, not a free physical side-information resource. It follows that
\[
\boxed{T_{n,p}(\tau)-2a_n(p)=r_1+T_{\rm caus}-\delta_2-C_X.}
\tag{C17.34}
\]
Root's causal-debt identity is thus exact. Controlling r1 alone leaves T_caus unaccounted for.

### An exact conditional form of the combined residual

Define
\[
A_X:=c-I(A1:X)=I(A1:F E2|X)\ge0,
\tag{C17.35}
\]
where the equality follows from the actual isometry A2->XFE2 and the chain rule. Then
\[
\boxed{
r_1+T_{\rm caus}
=A_X+2I(E1:E2|X)-2I(E1:X|E2)-2I(B1:F|X).
}
\tag{C17.36}
\]
**Proof.** Expanding r1+T using C17.31–32 cancels I(A1:B2) and I(E1:B2), leaving
\[
c-I(A1:X)+2[I(E1:E2)-I(E1:X)]
-2[I(B1:B2)-I(B1:X)].
\]
The bracket in the final term equals I(B1:F|X) by the B2->XF isometry. The environment bracket equals I(E1:E2|X)-I(E1:X|E2) by evaluating I(E1:XE2) in the two orders. Substitution proves C17.36. QED.

The full actual causal structure now gives a nontrivial inequality:
\[
I(E1:E2|X)\le I(A1:E2|X)\le I(A1:F E2|X)=A_X.
\tag{C17.37}
\]
The first inequality is conditional DPI for the complementary channel A1->E1; the second discards F. Therefore
\[
\boxed{r_1+T_{\rm caus}\le3A_X,}
\]
\[
\boxed{T_{n,p}(\tau)-2a_n(p)\le3A_X-\delta_2-C_X.}
\tag{C17.38}
\]
This theorem applies to arbitrary finite-dimensional product channels with their actual whole complements. It is consequently valid in the frozen model. It introduces no rank, trace-decoupling, classical-memory, or optimizer-smoothness assumption.

### A restricted-class theorem and its exact limitation

Define, using a supremum over finite POVMs,
\[
\kappa_2(\tau,p)=I(A1:A2)-\sup_{B2\to X\,{\rm measurement}}I(A1:X)\ge0.
\tag{C17.39}
\]
No attainment assumption is needed: apply C17.38 to an arbitrarily accurate maximizing sequence and drop delta2,C_X. The symmetric construction defines kappa1. Thus
\[
\boxed{T_{n,p}(\tau)-2a_n(p)\le3\min\{\kappa_1(\tau,p),\kappa_2(\tau,p)\}.}
\tag{C17.40}
\]
If tau is epsilon-nearoptimal and min kappa_i<=k_n, then
\[
G_n(p)\le3k_n+\epsilon.
\tag{C17.41}
\]
This is an effective gain theorem for an explicitly described restricted input class. It is NOT proved that all actual nearmaximizers belong to that class. A positive gain requires correlations that are lost by the other block's noise or that cannot be made classical by measuring its output:
\[
\kappa_2=[I(A1:A2)-I(A1:B2)]
+[I(A1:B2)-\sup_X I(A1:X)].
\tag{C17.42}
\]
The two summands are nonnegative by data processing. Kappa can nevertheless be large when optimized gain is zero, because the discarded negative terms and local reoptimization credits can cancel it. C17.36–38 are the stronger statements to retain in a general proof.

A known dual interpretation follows from Koashi–Winter's theorem (quant-ph/0310037, Theorem1). Before block1, A1 B2 W with W=R E2 is pure. Rank-one POVMs on B2 generate the pure-state decompositions of A1W, so the minimal average S(A1|X=x) is E_F(A1:W). Refining a POVM can only lower this average by entropy concavity. Hence
\[
\sup_X I(A1:X)=S(A1)-E_F(A1:R E2),
\quad
\kappa_2=S(A2)-S(\tau)+E_F(A1:R E2).
\tag{C17.42a KNOWN DUALITY}
\]
This does not make the problem small: the entanglement cut is generally high dimensional. Making kappa small requires an upper control on this formation quantity; a lower bound on two-qubit entanglement cost is not that control.

### Actual-family endpoint tests: why compensation cannot be dropped

These tests lie OUTSIDE the declared compact0<p<1/4 target, and hence do not refute it. They are exact checks of the proposed physical mechanism.

Let d=dim A_n>=2 and choose the pure maximally entangled LOGICAL input tau=Phi_d on A_n tensor A_n. Then c=2log2 d, tau_i=I/d, and the full global reference is trivial. At p=3/4 the actual physical depolarizing channel is a replacement channel. Its complement contains an isometric copy of the input; for every sigma,
\[
I_c(\sigma,K)=-S(\sigma),\quad t_K(\sigma)=-3S(\sigma).
\]
Hence a_n=b_n=0, tau is an EXACT joint maximizer, and global ell=0. B2 is independent of A1, so d1(B2)=d1(X)=r1=0 and all steered sigma1x equal tau1. The residuals and credits are
\[
T_{\rm caus}=3c=6\log_2d,\quad
\delta_2=3\log_2d,\quad C_X=3\log_2d.
\tag{C17.43}
\]
Thus a large causal mismatch is cancelled EXACTLY by local credits even though the quantumization residual and global leakage both vanish. In C17.36, A_X=c, I(E1:E2|X)=c, and both negative CMIs vanish, saturating the coefficient3 in the upper bound for r1+T_caus. This proves that coefficient3 cannot be universally improved for that combined residual without retaining further compensation.

At p=1/4 the actual channel is antidegradable as proved in C17.7. Thus again a_n=b_n=0 and EVERY pure joint input is an exact maximizer. For Phi_d, every classical measurement outcome obeys I(A1:X)<=S(A1)=log2 d, so
\[
\kappa_i\ge\log_2d.
\tag{C17.44}
\]
Since d=Cat_(n/2)>=2^n/(n+1)^2, this is extensive in n. No theorem claiming kappa=o(n) for all nearmaximizers can extend uniformly to this boundary. The compact target may still admit a valid compensated estimate. The correct conclusion is to retain the negative conditional terms and local score credits, not to infer that the tight rate problem is false.

## C17.9 What has and has not been closed

Established here: fixed-witness positive-part area suffices (with sharp tent constants); finite-nearmax tubes; localized and one-sided interfaces; entropy-coordinate buffer tradeoff; one legal triple and its exact pair-selection burden; actual finite-window loss representation with4log error and ZERO history error at the noiseless anchor; entropy-matched cumulative-loss criterion; optimized response envelope identities without assuming smooth maximizing states; and an exact causal comparison yielding a restricted-class gain theorem plus sharp endpoint compensation tests.

Not established: any decaying A_n or A_n(delta) for the actual nearoptimal physical family; a legal pair-selection theorem with small cumulative loss advantage; an explicit r_I(n,eta); any new numerical or analytic final capacity interval. The all-n quantum information inequality needed for those remains open.

The most useful next physical target is C17.26 or its localized buffered version, together with an actual finite-nearoptimality restriction supplied by A/B. The positive-part interface genuinely removes adaptive optimizer quantification from one sufficient route, but does not solve the remaining common-input noncommutative constraint.
