# Round 12 C: effective capacity certificates and an avoidable uniform-envelope requirement

Status: the theorems below are proved as stated. The physical all-code compensation inequality is **not proved**. The countermodel in Section 5 is an abstract computable superadditive family; it is not asserted to be a depolarizing channel or a counterexample to the capacity target. All information logarithms are base two.

## 1. Exact physical objects and inherited interfaces

For even `n`, let `A_n=M_(n,0)`, `d_n=Cat_(n/2)`, and `V_n` be the complete singlet embedding. Set

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\tag{1}
\]

The joint input is `A_n tensor A_n`, not the full `A_(2n)`. References and the true complement are complete. Write

\[
t_K(\tau)=2I_c(\tau,K)-S(\tau)=S(\tau)-2I(R:E),\quad
a_n(p)=\max_{\tau\in\mathcal D(A_n)}t_{K_{n,p}}(\tau),
\tag{2}
\]

\[
\widetilde a_n^{(2)}(p)=\max_{\tau\in\mathcal D(A_n^{\otimes2})}
t_{K_{n,p}^{\otimes2}}(\tau),\qquad
\mathcal G_n(p)=\widetilde a_n^{(2)}(p)-2a_n(p).
\tag{3}
\]

The following facts were proved and audited in earlier rounds; they are premises here, not newly proved operational reductions:

\[
0\le a_n(p)\le n,\quad
a_{n+m}(p)\ge a_n(p)+a_m(p),\quad
R(p):=Q(\mathcal N_p)=\sup_{n\ {\rm even}}a_n(p)/n.
\tag{4}
\]

The middle inequality follows from the actual inclusion `A_n tensor A_m subset A_(n+m)` and product preparation; it must not be confused with equality of the two input spaces. For `0<=p<=q<=1/4`, with `h(p)=h_2(p)+p log 3`,

\[
0\le\frac{a_n(p)-a_n(q)}n\le2[h(q)-h(p)],\qquad
0\le R(p)-R(q)\le h(q)-h(p).
\tag{5}
\]

For each finite `n`, `a_n` is uniformly computable on a computable compact interval: the previous compact-net construction supplies rational feasible inputs and entropy enclosures. Previous Round 11 additionally supplies fixed-block exact-KL optimization with algebraic code witnesses. None of those finite computations supplies a blocklength modulus for `R`.

For the physical error class with

\[
k_n=\left\lfloor\frac{\sqrt n}{8\lceil\log_2(6n)\rceil}\right\rfloor,
\]

let `b_n^k` and `T_n^k` be local and two-half exact-KL flat maxima, and `F_n^k=T_n^k-2b_n^k`. The inherited reduction is

\[
\mathcal G_n(p)\le F_n^k(p)+\eta_n,\qquad
\eta_n\le\tfrac12\sqrt n+3\log_2(n+1)+3.
\tag{6}
\]

An all-code compensation bound `F_n^k(p)<=r_I(n)` with an explicit summable scalar envelope is sufficient. The next sections show that its scalar-uniform form is a stronger requirement than effective capacity approximation itself.

## 2. Primary literature inspected before the new derivations

1. H. Boche, Y. Böck, C. Deppe, *On Effective Convergence in Fekete's Lemma and Related Combinatorial Problems in Information Theory*, arXiv:2010.09896v5, Sections 3–5, especially Theorem 27. Theorem 27 states the equivalence of effective normalized convergence and computability of the limit for a nonnegative computable superadditive sequence. The results do not assert uncomputability of this fixed physical channel family. https://arxiv.org/html/2010.09896v5
2. R. G. Ahmed et al., *Single-letter one-way distillable entanglement for non-degradable states*, arXiv:2603.23417, 21-page PDF, Definition III.1, Propositions III.2–III.3, Section IV and conclusion. Regularized less-noisy ordering already quantifies over all blocklengths; informational degradability imposes a reference-complete information ordering. Generalized direct-sum applications invoke a spin-alignment assertion whose all-copy von Neumann version remains open. No isotropic/depolarizing equality is supplied. https://arxiv.org/pdf/2603.23417
3. X. Wang, *Pursuing the fundamental limits for quantum communication*, arXiv:1912.00931v3, Sections II.1–II.4, Propositions 1 and 3, Corollary 4. Flagged approximate-degradable extensions give valid computable upper bounds. No theorem states that successively enlarging the flag ansatz converges to the unassisted depolarizing capacity. https://arxiv.org/html/1912.00931v3
4. M. Tomamichel, *A strong converse for stabilizer codes over Pauli channels via the blowing-up lemma*, arXiv:2607.23450v1, Sections 1.1 and 6–7. The scope is full stabilizer syndrome subspaces, and the paper explicitly identifies an encoder-side obstruction beyond that class. It does not remove regularization of the stabilizer capacity or prove its equality to unrestricted capacity. https://arxiv.org/pdf/2607.23450
5. A. Krohn-Grimberghe, *A certified lower bound on the quantum-capacity threshold of the depolarizing channel*, arXiv:2608.15870, abstract and PDF inspected. Its exact finite witness and interval certification improve an achievability benchmark; they do not supply an upper-semicomputability theorem. Its quoted probability is per Pauli, whereas our `p` is the total nonidentity probability. https://arxiv.org/pdf/2608.15870
6. O. Fawzi, A. Shayeghi, H. Ta, *A hierarchy of efficient bounds on quantum capacities exploiting symmetry*, arXiv:2203.02127, scope screened via the primary abstract and publication record. Convergence for regularized channel divergence and applications to assisted capacities cannot be replaced by a convergence statement for unrestricted one-way `Q` without a new theorem. https://arxiv.org/abs/2203.02127
7. *From Permutation Symmetry to Communication Bounds and Additivity*, arXiv:2610.02176v1, Theorem 2, Corollary 3 and Section III scope checked. Its coherent-information conclusion restricts the entire input to the permutation-invariant sector/class specified there; its mixed-encoder discussion explicitly retains the classical decomposition label rather than permitting free unflagged averaging. It supplies no reduction of arbitrary full singlet-multiplicity code inputs to that class. https://arxiv.org/html/2610.02176v1

The formulae below are derived directly. No current source is used as a black box for the missing physical compensation theorem.

## 3. An alternative upper hierarchy is sufficient; scalar M is not logically necessary

### Theorem C12.1 (computable semiconverse equivalence)

Fix a computable compact interval `I subset [0,1/4]`. Given the inherited finite-block algorithms and modulus (5), the following are equivalent:

1. `R:I->R` is uniformly computable as a function.
2. There is a uniform algorithm producing computable upper values `U_s(p)>=R(p)` at every computable `p`, with `inf_s U_s(p)=R(p)` pointwise. Monotonicity of `s -> U_s` is unnecessary.
3. The finite-block sequence `a_n(p)/n` has a computable modulus of convergence uniform on `I` (even `n`).
4. For any fixed even `n_0`, the exact dyadic gains

\[
D_j(p)=\frac{a_{2^{j+1}n_0}(p)-2a_{2^jn_0}(p)}{2^{j+1}n_0}\ge0
\tag{7}
\]

have a computable uniformly vanishing tail, with the supremum over `p` **outside** the sum:

\[
\sup_{p\in I}\sum_{j\ge J}D_j(p)\le\epsilon_J,\qquad
\epsilon_J\longrightarrow0\quad\hbox{effectively}.
\tag{8}
\]

Here a computable upper value means one can enclose it to any rational precision; an exact equality test is not required. An upper hierarchy must be accompanied by its completeness theorem `inf_s U_s=R`. Merely knowing `U_s>=R` is insufficient.

#### Proof of 1 => 2

For requested precision `2^-s`, compute a rational-valued enclosure of `R(p)` to error at most `2^(-s-1)` and add that error to its midpoint. This produces an upper value converging to `R`, uniformly. The construction is formal; it is not useful before the capacity algorithm is actually known.

#### Proof of 2 => 1

Replace the possibly nonmonotone hierarchy by its finite running minimum

\[
V_s(p)=\min_{1\le j\le s}U_j(p)\ge R(p).
\]

Define the computable finite lower envelope

\[
L_s(p)=\max_{1\le m\le s}a_{2m}(p)/(2m)\le R(p).
\tag{9}
\]

For every fixed `p`, `V_s(p)-L_s(p)->0`. To compute `R` uniformly to error `epsilon`, choose a finite computable noise grid `{p_i}` with `h`-coordinate covering radius at most `epsilon/8`. Such a grid is computable from continuity of the explicit scalar function `h`; endpoints and rational spacing suffice with a certified modulus. Dovetail finite evaluations until every grid point has certified upper/lower interval width below `epsilon/2`. More explicitly, at stage `s` approximate all finitely many `V_s(p_i),L_s(p_i)` to error at most `epsilon/32`, and stop when

\[
\widehat V_s(p_i)-\widehat L_s(p_i)+\epsilon/16<\epsilon/2
\quad\hbox{for every }i.
\tag{10}
\]

For each grid point the gap tends to zero, so the finite simultaneous strict test eventually passes. If `p_i` is within the stated `h`-radius of `p`, (5) gives the certified enclosure

\[
L_s(p_i)-\epsilon/8\le R(p)\le V_s(p_i)+\epsilon/8.
\tag{11}
\]

Its width is less than `3epsilon/4`; numerical tolerances can be included as in (10). The midpoint gives the requested approximation. This proof requires a **uniform** algorithm for the upper values, not the bare statement that every rational `R(p_i)` happens to be a computable real.

#### Proof of 1 => 3, with a direct tiling modulus

First do one fixed parameter. By nonnegative superadditivity and (4), for every `epsilon>0` there is some even `m` with

\[
\frac{a_m(p)}m>R(p)-\epsilon/4.
\tag{12}
\]

With algorithms for both sides one can search for a strict certified instance of (12). It terminates. For even `n=qm+r`, `0<=r<m`, superadditivity gives `a_n>=q a_m`, since `a_r>=0` (define `a_0=0`). Because `a_m/m<=1`,

\[
R-\frac{a_n}n
\le R-\frac{a_m}m+\frac rn\frac{a_m}m
<\epsilon/4+m/n.
\tag{13}
\]

Therefore every even `n>=4m/epsilon` has error less than `epsilon/2`. For uniformity choose a finite grid with `h`-radius `epsilon/24`, and search simultaneously for a block `m_i` at each grid point satisfying (12) with `epsilon/2` in place of `epsilon`. Set `M` above all the resulting tiling thresholds. At every grid point the error is below `epsilon/4`; for a nearby parameter, (5) adds at most `3epsilon/24`. The total is below `epsilon`. All searches and thresholds are effective.

#### Proof of 3 => 1

Choose the block from the uniform modulus, compute `a_n(p)/n` to the remaining finite precision, and use the certified error interval. This gives a uniform algorithm for `R`.

#### Equivalence with 4

Each gain in (7) is nonnegative and computable. Telescoping gives exactly

\[
\sum_{j=J}^{J+M}D_j(p)
=\frac{a_{2^{J+M+1}n_0}(p)}{2^{J+M+1}n_0}
 -\frac{a_{2^Jn_0}(p)}{2^Jn_0}.
\]

Taking `M->infinity` yields

\[
\boxed{\sum_{j\ge J}D_j(p)
=R(p)-\frac{a_{2^Jn_0}(p)}{2^Jn_0}.}
\tag{14}
\]

Thus 3 implies 4, and 4 plus one finite-block evaluation computes `R`. Equation (14) is the exact relation; it cannot be replaced by a sum of separate parameter suprema. This proves the theorem.

**Consequence for the research objective.** A complete computable upper hierarchy could bypass M. The missing assertion would then be the hierarchy's convergence to the **same unrestricted one-way capacity**. Existing PPT, separable, two-way assisted, degradable-extension, or symmetry relaxations are upper bounds; their completeness for `R` is a separate theorem. Solving their finite SDPs more accurately does not prove that theorem.

## 4. A weaker sufficient target that respects shifted singlet fusion

The actual shifted fusion has a computable even child `m=m(L)` such that, for every sufficiently large even `L`,

\[
a_L(p)\le2a_{m(L)}(p)+27\phi(L)+\mathcal G_{m(L)}(p),
\quad
\phi(L)=\sqrt{L\log_2(L+1)},
\tag{15}
\]

\[
L/2\le m(L)\le L/2+5\phi(L),\qquad
2m(L)-L\le10\phi(L).
\tag{16}
\]

These are inherited audited inequalities. They are not an exact recurrence `a_(2n)=tilde a_n^(2)`. For `L>2N`, even `N>=4096`, they imply `L/2<=m(L)<3L/4`.

### Theorem C12.2 (accumulated-path certificate)

Suppose `g(n,p)>=0` is an explicit upper certificate for `mathcal G_n(p)`. For each starting even `L_0>2N`, descend along `L_(i+1)=m(L_i)` until the first terminal `L_q in [N,2N]`. Assume a proved, computable upper bound

\[
\sup_{p\in I}\ \sup_{L_0>2N}\
\sum_{i=0}^{q-1}\frac{g(m(L_i),p)}{L_i}\le E_g(N),
\quad E_g(N)\longrightarrow0\ \hbox{effectively}.
\tag{17}
\]

Then, for `R_N(p)=max_(N<=r<=2N, r even) a_r(p)/r`,

\[
\boxed{R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}(N)+E_g(N),}
\tag{18}
\]

where, with `x=2N`,

\[
E_{\rm fus}(N)=37\sqrt{\frac{\log_2(x+1)}x}
\left[1+\frac2{\ln(4/3)}\left(1+\frac1{\ln(x+1)}\right)\right].
\tag{19}
\]

No separate-scale supremum over `p`, monotonicity of `g`, or monotonicity of `g(n,p)/n` is required.

#### Proof

Normalize (15), use `a_m/m<=1`, and retain `g` at its actual child and parameter:

\[
\frac{a_L}L\le\frac{a_m}m
 +\frac{2m-L}L\frac{a_m}m
 +\frac{27\phi(L)+g(m,p)}L
\le\frac{a_m}m+37\phi(L)/L+g(m,p)/L.
\tag{20}
\]

Iterating to the terminal window bounds the last term by (17). In reversed order the nonterminal parents increase at least geometrically by `4/3`. The function `phi(L)/L` is decreasing, so their universal costs are bounded by `sum_(j>=0)37phi(2N(4/3)^j)/(2N(4/3)^j)`. The elementary integral estimate from the inherited fusion proof gives (19): substitute `t=xe^u`, use `log_2(t+1)<=log_2(x+1)+u/ln2` and square-root concavity, and integrate `e^(-u/2)` and `u e^(-u/2)`. Thus every `a_(L_0)/L_0<=R_N+E_fus+E_g`. Take `L_0->infinity`. The lower bound is (4). This proves (18).

In particular `g(n,p)=F_n^k(p)+eta_n` is allowed by (6). The known `eta_n` contributes an explicit effective fusion tail, so the remaining structural target can be the accumulated costs `F^k` along actual fusion paths. It need not first be enlarged to one scalar envelope at each scale.

### Potential form of the new sufficient condition

A useful checkable way to establish (17) is to produce an explicit nonnegative function `W(n,p)` with a known uniform decay bound `W(n,p)<=w(N)` for every `n>=N`, where `w(N)->0` effectively, and prove

\[
\frac{g(m(L),p)}L\le W(m(L),p)-W(L,p).
\tag{21}
\]

The right side telescopes along each descending path:

\[
\sum_{i<q}g(m(L_i),p)/L_i
\le W(L_q,p)-W(L_0,p)\le w(N).
\tag{22}
\]

This is a **sufficient certificate interface**, not a constructed potential for the physical channel. Choosing `W` from the unknown rate gap would be circular. A genuine proof must construct it from known channel/code quantities and prove (21).

## 5. Strict abstract countermodel: a computable limit need not admit a summable scalar uniform gain envelope

### Theorem C12.3

There is a uniformly computable family `a_n(x)`, `n>=1`, `x in [0,1]`, such that:

* `0<=a_n(x)<=n` and `a_(n+m)(x)>=a_n(x)+a_m(x)`;
* each normalized `a_n(x)/n` decreases in `x`, is uniformly Lipschitz, and has exact endpoint values `1` and `0`;
* `a_n(x)/n` converges uniformly and effectively to the explicit polynomial `R(x)=1-x+x(1-x)/4`;
* nevertheless on the fixed compact interior interval `I_0=[1/4,3/4]`,

\[
\boxed{\sum_{j=0}^\infty\sup_{x\in I_0}
\frac{a_{2^{j+1}}(x)-2a_{2^j}(x)}{2^j}=+\infty.}
\tag{23}
\]

Consequently no scalar nonnegative majorant of these dyadic gains can have a summable normalized dyadic tail. This holds despite a simple computable limit and an explicit uniform convergence modulus. The construction does not assert physical channel realizability.

#### Step 1: a positive partition of unity

For `k>=1`, put `N_k=2^k`, `h_k=1/N_k`, and define the standard linear hat functions on `[0,1]`

\[
\phi_{k,i}(x)=\max\{1-N_k|x-i/N_k|,0\},\qquad 0\le i\le N_k.
\tag{24}
\]

The endpoint hats are simply truncated by the interval. For `x in [i/N_k,(i+1)/N_k]`, only hats `i` and `i+1` are nonzero, and

\[
\phi_{k,i}(x)+\phi_{k,i+1}(x)=1.
\]

Hence `sum_i phi_(k,i)=1` on the whole interval. For every prefix of hats, its sum lies in `[0,1]` and is Lipschitz with constant at most `N_k`: it is a plateau of height one, at most one descending linear edge, and zero after that edge (the empty prefix is zero).

#### Step 2: enumerate positive increments

Enumerate pairs `(k,i)` lexicographically, first increasing `k`, then `i=0,...,N_k`. Let

\[
J_K=\sum_{k=1}^K(N_k+1)=2^{K+1}-2+K,\quad J_0=0.
\tag{25}
\]

Write `(k_j,i_j)` for the `j`th pair, `j>=1`, and set

\[
f_0(x)=0,\qquad
f_j(x)=\sum_{\ell=1}^j h_{k_\ell}\phi_{k_\ell,i_\ell}(x).
\tag{26}
\]

Each completed level contributes exactly the constant `h_k`. Therefore

\[
f_{J_K}(x)=\sum_{k=1}^K2^{-k}=1-2^{-K}.
\tag{27}
\]

At intermediate steps, only the current partial level varies with `x`; its Lipschitz constant is at most `h_k N_k=1`. It follows that

\[
0\le f_j\le1,\quad f_j\le f_{j+1},\quad\operatorname{Lip}(f_j)\le1,
\quad\sup_x[1-f_j(x)]\le2^{-K}\quad(j\ge J_K).
\tag{28}
\]

All these functions are rational piecewise linear and uniformly computable.

#### Step 3: make the parameter dependence decrease with fixed endpoints

Put `alpha=1/4` and define

\[
r_j(x)=1-x+\alpha x(1-x)f_j(x).
\tag{29}
\]

Then `r_j(0)=1`, `r_j(1)=0`, and `r_j` increases with `j`. At every point of differentiability,

\[
r_j'(x)=-1+\alpha[(1-2x)f_j(x)+x(1-x)f_j'(x)].
\]

The bracket has absolute value at most `1+1/4=5/4`, so

\[
-21/16\le r_j'(x)\le-11/16.
\tag{30}
\]

Piecewise absolute continuity transfers the derivative bounds to all finite differences. Thus `r_j` is decreasing, `0<=r_j<=1`, and `Lip(r_j)<=21/16`. Its explicit limit and uniform tail are

\[
R(x)=1-x+\alpha x(1-x),\qquad
0\le R(x)-r_j(x)\le\alpha2^{-K}/4=2^{-K}/16
\quad(j\ge J_K).
\tag{31}
\]

#### Step 4: impose superadditivity in the blocklength

For `n>=1`, set

\[
a_n(x)=n\,r_{\lfloor\log_2 n\rfloor}(x).
\tag{32}
\]

The integer `floor(log_2 n)` is computed by binary length, so no transcendental comparison is needed. If `q=floor(log_2(n+m))`, then `q>=floor(log_2 n)` and `q>=floor(log_2 m)`. By monotonicity in `j`,

\[
a_{n+m}=(n+m)r_q
\ge n r_{\lfloor\log_2 n\rfloor}+m r_{\lfloor\log_2m\rfloor}
=a_n+a_m.
\tag{33}
\]

All claimed range, endpoint and parameter properties follow from (29)–(30). For every `n>=2^(J_K)`, its normalized error is at most `2^(-K)/16`. This is an explicit computable, although enormous, uniform blocklength modulus.

#### Step 5: divergence after taking a separate parameter supremum at each scale

At dyadic blocklength `2^j`, the normalized gain is exactly

\[
\frac{a_{2^{j+1}}-2a_{2^j}}{2^j}
=2[r_{j+1}-r_j]
=2\alpha x(1-x)h_{k_{j+1}}\phi_{k_{j+1},i_{j+1}}(x).
\tag{34}
\]

For `k>=2`, there are at least `N_k/2` grid centers `i/N_k` in `[1/4,3/4]`. At each such center, its hat is one and `x(1-x)>=3/16`. Thus the sum of the separate suprema over the `k`th level is at least

\[
\frac{N_k}2\cdot2\alpha\cdot\frac3{16}\cdot\frac1{N_k}
=\frac{3\alpha}{16}=\frac3{64}.
\tag{35}
\]

Summing the positive constant over all levels proves (23). On the other hand, without interchanging supremum and sum, the exact telescope is

\[
\sum_{j\ge J}\frac{a_{2^{j+1}}(x)-2a_{2^j}(x)}{2^j}
=2[R(x)-r_J(x)]\le2^{-K}/8\quad(J\ge J_K),
\tag{36}
\]

uniformly in `x`. The uniform accumulated tail is therefore effective while every scalar per-scale majorant is nonsummable. This proves the theorem.

#### The same example satisfies an effective shifted-path certificate

This separation is not confined to exact dyadic paths. In the abstract model define

\[
G_m(x)=a_{2m}(x)-2a_m(x)=2m\,[r_{j+1}(x)-r_j(x)],
\qquad j=\lfloor\log_2m\rfloor.
\tag{37}
\]

The abstract `a_n` is nondecreasing in `n`: both the prefactor and the nonnegative `r` increase. Hence for every allowed child `m(L)>=L/2`,

\[
a_L(x)\le a_{2m(L)}(x)=2a_{m(L)}(x)+G_{m(L)}(x).
\tag{38}
\]

Thus the fusion inequality holds even with zero universal overhead. Along any descent with `L/2<=m(L)<3L/4`,

\[
\frac{G_{m(L)}(x)}L
\le\frac32\,[r_{\lfloor\log_2m(L)\rfloor+1}(x)
                    -r_{\lfloor\log_2m(L)\rfloor}(x)].
\tag{39}
\]

There can be at most three child lengths in a single dyadic band `[2^j,2^(j+1))`, since four successive lengths in that band would force the last to be less than `(3/4)^3*2^(j+1)<2^j`. Every child on a path stopped at `[N,2N]` is at least `N`. Summing (39) therefore gives

\[
\sup_x\sup_{\rm paths}\sum_{L>2N}\frac{G_{m(L)}(x)}L
\le\frac92\sup_x[R(x)-r_{\lfloor\log_2N\rfloor}(x)].
\tag{40}
\]

The right side has the explicit effective modulus (31). Consequently an effective accumulated-path certificate exists in this countermodel, even though the scalar-envelope requirement fails by (23). This proves strictness of the weaker path target within the abstract inherited recurrence architecture, without asserting a physical realization.

**Scope.** This does not prove that the actual physical `F_n^k` or `mathcal G_n` behaves in this way. It proves that the inherited structural facts—nonnegative superadditivity, known parameter modulus, monotone noise dependence, exact endpoint values, and even a computable analytic limit—do not justify demanding a separately optimized scalar envelope. A proof of such an envelope for the channel would remain sufficient and valuable; it is simply not a necessary logical route.

## 6. How the research target should change

Three distinct deliverables must be kept separate:

1. A scalar theorem `F_n^k(p)<=r_I(n)` with an explicit summable envelope would close the effective regularization through the known fusion theorem.
2. A parameter-dependent, accumulated-path theorem (17) is a strictly less restrictive sufficient interface. A constructive potential (21) is one possible way to prove it.
3. An independent complete upper-semicomputable hierarchy would compute the same capacity by Theorem C12.1, even without proving the chosen scalar compensation ansatz. Its completeness, not finite SDP optimization, is the missing new theorem.

None has been proved here for the actual channel. The concrete contribution is to remove an avoidable proof requirement and state a weaker route with all shifted length and parameter quantifiers preserved. An analytic closed formula additionally requires a matching achievability family; effective numerical bracketing alone does not identify that formula.

