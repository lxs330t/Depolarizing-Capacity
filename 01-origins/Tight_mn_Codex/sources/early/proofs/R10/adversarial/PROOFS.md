# Round 10 E — independent audit and scope results

All logarithms are base two unless written `ln`. This branch retains the full
parameter `0 <= p <= 1/4`. No proof below uses a numerical check at `p=1/5`.
The following results do **not** prove the all-code structural bridge or a tight
capacity curve. They distinguish actual new bounds from reformulations and from
qualitative convergence that was already implied by inherited results.

## E1. Primary literature check and limits of import

The records/full text below were checked on 2026-10-19. A source's existence or
publication is not an independent validation of every assertion in it.

1. Bhattacharyya, Mehta, Zhao, *On the undecidability of quantum channel
   capacities*, arXiv:2601.22471v3,
   https://arxiv.org/html/2601.22471v3 . Theorem 1.1/Corollary 3.13 concerns
   circuit-described **variable channels**, with a `3/4` versus `1/4` quantum
   capacity promise; hardness already holds for degradable channels. Theorem
   1.2/Corollary 4.2 concerns a restricted entanglement-assisted, one-shot,
   zero-error classical capacity of c-q channels. Introduction Question 1 is
   explicitly unresolved for ordinary memoryless quantum capacity. Thus the
   paper supplies no undecidability obstruction for the fixed depolarizing
   family, and QMA-hardness does not rule out a very expensive effective
   approximation algorithm. An informal finite-level computability remark in
   Section 1.3 is not imported: for an explicitly computable finite-dimensional
   channel, each fixed-block entropy optimization is computable by compact nets
   and an explicit entropy modulus; exact threshold decision is a different
   question.
2. Leung and Smith, *Continuity of quantum channel capacities*,
   arXiv:0810.4931v2, https://arxiv.org/html/0810.4931v2 . Theorem 11 uses a hybrid
   argument with a reference-independent entropy modulus; Corollary 14 gives
   continuity of ordinary quantum capacity for finite output dimension. This
   suffices for E3 below, but continuity does not supply the missing block-length
   convergence rate.
3. Cubitt et al., *Unbounded number of channel uses are required to see quantum
   capacity*, arXiv:1408.5115,
   https://arxiv.org/abs/1408.5115 . The channel depends on the proposed finite
   cutoff. This does not construct one fixed depolarizer with a noncomputable
   modulus, nor rule out parameter-dependent effective approximation.
4. Junge, Renner, Sutter, Wilde, Winter, *Universal recovery maps and approximate
   sufficiency of quantum relative entropy*, arXiv:1509.07127v3,
   https://arxiv.org/html/1509.07127v3 . Theorem 2.1, Eq. (17), and Remark 2.2 give
   a rotated-Petz recovery fidelity remainder. Eq. (8) defines **unsquared**
   fidelity, so the term `-2 log F_root` is `-log F_squared`. E5 uses this theorem
   only for a four-dimensional dephasing calculation, without interpreting the
   recovery map as a legal physical decoder for the noisy-EPR problem.
5. Fawzi and Renner, *Quantum conditional mutual information and approximate
   Markov chains*, arXiv:1410.0664v3,
   https://arxiv.org/abs/1410.0664 . A recovery-fidelity conclusion cannot simply
   be replaced by an Umegaki-relative-entropy conclusion to the legal product
   output hull. Moreover a recovery acting on an inaccessible environment is not
   a legal encoder/decoder operation. Such a use would require a separate
   theorem with the required range and operation constraints.
6. Fawzi, Saunderson, Parrilo, *Semidefinite approximations of the matrix
   logarithm*, arXiv:1705.00812v2,
   https://arxiv.org/abs/1705.00812 ; Fawzi and Fawzi, *Efficient optimization of
   the quantum relative entropy*, arXiv:1705.06671,
   https://arxiv.org/abs/1705.06671 . These are useful finite-dimensional entropy
   approximation tools. They do not by themselves give convergent outer bounds
   for the capacity regularization or establish near-optimal-code coverage.

## E2. Exact operational content of a binary/isotropic comparison cost

### E2.1 Objects and receiver product theorem

Let `K_i:L(A_i)->L(B_i)` be finite-dimensional channels. Fix target dimensions
`M_i=dim R_i=dim C_i`, and put `M=M_1 M_2 >= 2`. A local legal preparation is an
arbitrary density operator on `R_i A_i`. Define

\[
 g_i=\max_{\xi_i,\mathcal D_i}
 \operatorname{Tr}\Phi_{M_i}
 (\operatorname{id}\otimes\mathcal D_iK_i)(\xi_i).
\]

No initial Alice–Bob shared entanglement is supplied. Mixed preparations can be
replaced by pure components for a fixed decoder and pure-target linear score.
All maxima exist by finite-dimensional compactness.

Let
\[
 \mathfrak P_K=\operatorname{conv}\{
 (\operatorname{id}_{R_1}\otimes K_1)(\xi_1)
 \otimes(\operatorname{id}_{R_2}\otimes K_2)(\xi_2)\}.
\]
Every factor in this hull is an actual legal local channel output. For a fixed
joint Bob decoder `D:B_1B_2->C_1C_2`, define
\[
 q_D^*=\max_{\sigma\in\mathfrak P_K}
 \operatorname{Tr}\Phi_M(\operatorname{id}_R\otimes\mathcal D)(\sigma).
\]
The fixed-product-state decoder SDP, independently checked in Round 9, gives
\[
 f_M(\sigma_1\otimes\sigma_2)=f_{M_1}(\sigma_1)f_{M_2}(\sigma_2).
\]
Applying this termwise to the hull proves
\[
 \boxed{q_D^*\le g_1g_2=:g.}\tag{E2.1}
\]
Optimizing over `D` gives equality, because product-optimal preparations and
product-optimal decoders are jointly feasible:
\[
 \boxed{\max_D q_D^*=g.}\tag{E2.2}
\]
This does not identify the product-optimal decoder with a decoder that succeeds
on a particular correlated input.

For every fixed `D`, the interval of attainable overlaps contains
`q_0=1/M^2`: take `xi_i=I_(R_i)/M_i tensor alpha_i`. Then the decoded reference
is independent and maximally mixed, giving overlap `1/M^2` for any trace-one
Bob output. Thus `q_D^*>0` even if channel capacity is zero.

### E2.2 Binary comparison and isotropic coarse graining

Let `omega` be an actual joint output, `omega_D=(id tensor D)(omega)` and
`F=Tr Phi_M omega_D`. The target success measurement is
\[
 \mathcal M(X)=\bigl(\operatorname{Tr}\Phi_M X,
 \operatorname{Tr}(I-\Phi_M)X\bigr).
\]
The attainable comparison success probabilities form a compact interval
`[q_D^-,q_D^*]`, because the hull is convex and compact. Define its binary cost
\[
 C_D^{\rm bin}(\omega)
 =\min_{\sigma\in\mathfrak P_K}
 d_2(F\|q_D(\sigma)).
\]
The isotropic coarse-graining channel is
\[
 \mathcal T_M(X)=\operatorname{Tr}(\Phi_M X)\Phi_M
 +\frac{\operatorname{Tr}[(I-\Phi_M)X]}{M^2-1}(I-\Phi_M).
\]
Its two eigenspaces are the target and its orthogonal complement, hence
\[
 D_2(\mathcal T_M(\omega_D)\|
 \mathcal T_M((\operatorname{id}\otimes D)(\sigma)))
 =d_2(F\|q_D(\sigma)).\tag{E2.3}
\]
For `0<q<1`,
\[
 \partial_q d_2(F\|q)=\frac{q-F}{q(1-q)\ln2}.
\]
Therefore the minimizer is `F` clipped to the attainable interval. In
particular, if `F>=q_D^*`,
\[
 \boxed{C_D^{\rm bin}=d_2(F\|q_D^*).}\tag{E2.4}
\]
For `q<=F<=1`, convexity as a function of `F` on `[q,1]` gives
`d_2(F||q)<=log(1/q)`. The elementary entropy expansion gives
\[
 F\log(1/q)-1\le d_2(F\|q)\le\log(1/q).
\]
Thus, if `F>=f_0>0` and `F>=q_D^*`,
\[
 f_0\log(1/q_D^*)-1
 \le C_D^{\rm bin}\le\log(1/q_D^*).\tag{E2.5}
\]

**Scope.** This is a relaxation of the original Umegaki relative entropy to the
Bob-decoded legal hull. Data processing gives `C_bin<=C_full`, not the reverse.
The global isotropic map acts on the reference as well as Bob and must not be
silently identified with a Bob-only decoder. The target-preserving map can be
used explicitly as mathematical coarse graining; target overlap is unchanged.
Any claim of legal implementation or an unchanged original hull needs its own
operation/range statement. Equations E2.1–E2.5 do not prove full-cost coverage.

### E2.3 Decoder mixing makes the relaxed cost equivalent to product fidelity

Fix an actual `omega` admitting a legal decoder `D_good` with overlap at least
`f_0`. Define
\[
 C_*^{\rm bin}
 =\inf_{D:\,F_D(\omega)\ge f_0/2} C_D^{\rm bin}(\omega).
\]
Then the following two-sided statement is valid for arbitrary channels:
\[
 \boxed{
 \frac{f_0}{2}\log(1/g)-1
 \le C_*^{\rm bin}
 \le 1+\log(1/g),\qquad g=g_1g_2.
 }\tag{E2.6}
\]

Proof of the lower bound: every comparison has `q<=g`, so for every allowed D,
\[
 d_2(F\|q)
 \ge F\log(1/q)-h_2(F)
 \ge(f_0/2)\log(1/g)-1.
\]
Take the two infima. The bound can be negative, which is harmless.

Proof of the upper bound: choose product-optimal `D_prod=D_1 tensor D_2` and
product input `sigma_prod` achieving `g`. Let
\[
 D'=\tfrac12D_{\rm good}+\tfrac12D_{\rm prod}.
\]
This is a legal Bob CPTP decoder; it uses local receiver randomness only.
Its actual overlap is at least `f_0/2`. The same product input has comparison
overlap
\[
 q'=\tfrac12q_{D_{\rm good}}(\sigma_{\rm prod})+\tfrac12g
 \ge g/2.
\]
The attainable interval also contains `q_0=1/M^2<=1/4`. If `q'<=1/2`, use `q'`;
otherwise mix this comparison with the baseline to obtain `q=1/2`. In both
cases there is a legal product-hull comparison with
\[
 g/2\le q\le1/2.
\]
For every `0<=F<=1` and `q<=1/2`,
\[
 d_2(F\|q)
 =F\log(1/q)+(1-F)\log(1/(1-q))-h_2(F)
 \le\log(1/q)\le1+\log(1/g).
\]
This proves E2.6.

Consequently, for constant `f_0`, a sublinear **binary/isotropic relaxed** cost
after permitted decoder reoptimization is equivalent, up to constant factors
and additive constants, to a sublinear product-generation exponent
`-log(g_1g_2)`. Calling this cost a new structural invariant does not make the
main converse easier. A useful bridge must constrain `g_1g_2` from actual common
code geometry, or prove the stronger full relative-entropy statement by a
separate construction. No property special to depolarizing channels has been
used in E2.

## E3. Uniform qualitative convergence is already automatic

Assume the inherited, separately audited regularization identity
`a_n(p)/n -> R_*(p)=Q(N_p)` along even `n`. Fix an even `n_0` and define
\[
 u_j(p)=\frac{a_{2^j n_0}(p)}{2^j n_0}.
\]
Products of complete singlets are complete singlets, so
`a_(2n)(p)>=2a_n(p)`. Hence `u_j` increases pointwise to `R_*`.
Every finite-block `a_n` is continuous in `p`: its objective is continuous on
the product of a compact input state space and a compact parameter interval,
and taking a maximum preserves continuity. `R_*` is continuous by the
finite-output capacity continuity theorem of Leung–Smith.

For any compact `I subset [0,1/4]`,
\[
 \boxed{\sup_{p\in I}[R_*(p)-u_j(p)]\longrightarrow0.}\tag{E3.1}
\]
This is Dini's conclusion, with an elementary proof: for each epsilon>0 the
sets `U_j={p:R_*(p)-u_j(p)<epsilon}` are open, nested, and cover I. Compactness
gives a finite subcover; nesting makes its largest index cover I.

For the actual two-half net gain,
\[
 0\le\mathcal G_n(p)\le a_{2n}(p)-2a_n(p).
\]
Thus
\[
 \sup_{p\in I}\frac{\mathcal G_{2^j n_0}(p)}{2^j n_0}
 \le2\sup_{p\in I}[R_*(p)-u_j(p)]\to0.\tag{E3.2}
\]
For each p, the tail also obeys
\[
 \sum_{j\ge J}
 \frac{\mathcal G_{2^j n_0}(p)}{2^{j+1}n_0}
 \le R_*(p)-u_J(p).
\]
Taking the supremum yields a qualitative uniform tail tending to zero.
This does **not** exchange `sup` and `sum`: it does not automatically prove
summability of `sum_j sup_p G_(2^j n_0)(p)/(2^(j+1)n_0)`.
Most importantly, the compactness proof gives no computable J(epsilon).

## E4. Explicit endpoints and uniform Lipschitz continuity still do not force an effective rate

This is an abstract sequence obstruction, not a construction of a physical
quantum channel. It shows which *formal* properties cannot replace a new actual
channel theorem.

Enumerate Turing machines `T_e`, `e>=1`, and define the computable rational
nondecreasing sequence
\[
 r_i=\sum_{\substack{1\le e\le i\\T_e\text{ halts within }i\text{ steps}}}
 4^{-e},\qquad 0\le r_i\le1/3.
\]
Its limit `r=sum_(e halts)4^(-e)` is noncomputable. To see this, suppose r were
computable and the earlier halting digits were known. The remaining base-four
tail after digit e is at most `4^(-e)/3`, while digit e contributes either zero
or `4^(-e)`. Approximation to error less than `4^(-e)/6` separates these cases,
deciding the halting set recursively.

On `0<=p<=1/4`, set
\[
 b(p)=1-4p,\qquad c(p)=p(1-4p),\qquad
 A_n(p)=n b(p)+c(p)\sum_{i=1}^n r_i.
\]
Then all finite `A_n` are computable rational polynomials and:

* `A_(n+m)>=A_n+A_m`, because `r_(n+j)>=r_j`.
* `0<=A_n(p)<=n`; each increment `A_n-A_(n-1)=b+c r_n` lies in `[0,1]`.
* `A_n(0)=n`, `A_n(1/4)=0` exactly.
* `A_n(p)/n` decreases in p: its derivative is
  `-4+(1-8p)(1/n)sum_i r_i`, which lies in `[-13/3,-11/3]`.
* The normalized functions and their limit are uniformly `13/3`-Lipschitz.
* `A_n(p)/n` increases in n to
\[
 L(p)=1-4p+r p(1-4p).
\]

At every computable interior p, `c(p)>0`, so a computable value L(p) would
compute r. Hence no effective uniform convergence modulus exists, even on any
nonempty rational compact interval in the interior. A pointwise effective
modulus at one computable interior point also cannot exist.

Dyadic deficits telescope exactly:
\[
 \sum_{j\ge0}
 \frac{A_{2^{j+1}n}(p)-2A_{2^j n}(p)}{2^{j+1}n}
 =L(p)-A_n(p)/n.
\]
Every finite summand is computable and nonnegative. A computable tail would
therefore compute L(p), a contradiction. Thus even superadditivity, bounded
increments, exact endpoint values, noise monotonicity, and a known uniform
Lipschitz modulus do not alone produce the required effective error tail.

## E5. Independent audit of the all-parameter shared-loss obstruction

This reconstructs the entropy branch proof independently. It is an actual
channel input family, and does not depend on capacity positivity.

### E5.1 Four-dimensional recovery calculation

For `0<p<=1/4`, put
\[
 q=(1-p,p/3,p/3,p/3),\quad
 |a\rangle=\sum_{j=0}^3\sqrt{q_j}|j\rangle,\quad
 \rho=|a\rangle\langle a|,\quad \sigma=\operatorname{diag}q.
\]
Let H be the real character Fourier matrix of `Z_2^2`, with entries `+/-1/2`,
and let Delta_F be dephasing in the Fourier basis. Mutually unbiasedness gives
`Delta_F(sigma)=I/4`. The eigenvalues of `x=Delta_F(rho)` are
\[
 1-f(p),\quad f(p)/3,\quad f(p)/3,\quad f(p)/3,
\]
where
\[
 f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]
Indeed the repeated eigenvalue is
`(sqrt(1-p)-sqrt(p/3))^2/4=f(p)/3`. Hence
\[
 D(\rho\|\sigma)-D(x\|I/4)
 =h_4(p)+h_4(f(p))-2=:c(p).
\]

For this dephasing map the rotated Petz reconstruction of x has form
\[
 r_t=4\sigma^{1/2-it}x\sigma^{1/2+it},\qquad t\in\mathbb R.
\]
Since `x>=f(p)I/3`,
\[
 r_t\ge\lambda\sigma,\qquad\lambda=4f(p)/3\le1.
\]
It has trace one because
`Tr r_t=4 Tr(sigma x)=4 Tr(Delta_F(sigma)rho)=1`.
For lambda<1, `(r_t-lambda sigma)/(1-lambda)` is a density operator; the
lambda=1 limit is immediate. Therefore
\[
 \langle a|r_t|a\rangle
 \le\lambda\sum_jq_j^2+1-\lambda
 =1-f(p)(1-\eta_p^2),\qquad \eta_p=1-4p/3.
\]
The same bound holds for any mixture of the r_t. The primary recovery theorem
uses root fidelity, which for pure rho satisfies
`F_root(rho,r_t)^2=<a|r_t|a>`. Its `-2log F_root` remainder is therefore bounded
below by `-log[1-f(1-eta^2)]`. Either Theorem 2.1's integrated logarithm or
Remark 2.2's averaged recovery yields
\[
 \boxed{c(p)\ge-\log[1-f(p)(1-\eta_p^2)].}\tag{E5.1}
\]
No reversal of data processing or conversion to Umegaki recovery distance is
used. All supports are full for sigma on the declared parameter domain.

For `0<p<=1/4`, f(p)>=1/4. One elementary verification is that
`1-p>=sqrt(3p(1-p))`, equivalent after squaring positive sides to `1-p>=3p`.
Also
\[
 1-\eta_p^2=\frac{8p}3-\frac{16p^2}9\ge\frac{20p}9.
\]
Consequently
\[
 \boxed{c(p)\ge-\log(1-5p/9)>0.}\tag{E5.2}
\]
This is a strict analytic bound over the full parameter interval, not an
interpolation from p=1/5.

### E5.2 Actual singlet input and linear shared-loss defect

Let `d_n=dim A_n=Cat_(n/2)`,
`tau_0=V_n I_(A_n)V_n^dagger/d_n`, and `r_n=n-log d_n`.
The elementary Catalan bound `d_n>=2^n/(n+1)^2` gives
`r_n<=2log(n+1)`. Also
\[
 D(\tau_0\|I/2^n)=r_n.
\]
At the maximally mixed full physical input, the true environment state is the
diagonal product Pauli distribution with entropy `n h_4(p)`. For every input,
its environment diagonal is that same distribution. Relative-entropy data
processing therefore gives
\[
 n h_4(p)-r_n\le S(E_p)\le n h_4(p),
\]
and likewise for f(p). Since `S(B_p),S(B_f)<=n`, the local conditional loss
`M=delta_p+delta_f-2S` satisfies
\[
 M(\tau_0)=S(E_p)+S(E_f)-S(B_p)-S(B_f)
 \ge n c(p)-2r_n.
\]
Now prepare the pure maximally entangled state between the two complete
singlet input spaces. Its two local marginals are tau_0, while its global
purification reference is trivial. Thus the global conditional loss M_12 is
zero. The shared-loss defect obeys
\[
 \boxed{D_M=M_1+M_2-M_{12}
 \ge2n c(p)-8\log(n+1).}\tag{E5.3}
\]
On every compact interval `I=[p_-,p_+] subset (0,1/4]`, c(p) is uniformly
bounded below by `-log(1-5p_-/9)>0`, making the obstruction uniformly linear.
The joint input is pure, so its total t-score is exactly zero. Hence this is
**not** an H counterexample; it disproves the auxiliary route that would
control D_M alone by a sublinear remainder and confirms that local
reoptimization/cancellation terms cannot be discarded.

## E6. Independent audit of finite-block compact-net computation

The root's `FINITE_BLOCK_COMPUTABILITY.md` has the following verified parts.

For half trace distance at most epsilon<=1/2, the input, Bob, and padded true
environment dimensions are at most `2^n,2^n,4^n`. Applying entropy continuity
to `t=2S(B)-2S(E)-S(A)` gives
\[
 |t(\tau)-t(\sigma)|\le7n\epsilon+5h_2(\epsilon).
\]
No spectral gap is needed. The dimensions of the two-half problem are obtained
by replacing n by 2n.

Every input density has a purification x in C^(d^2). Rounding each real and
imaginary coordinate to multiples of 1/m, with
`m>=ceil(sqrt(2d^2)/epsilon)`, gives v with `||v-x||_2<=epsilon/2`.
After normalization y, `||y-x||_2<=epsilon`; the associated pure-state half
trace distance is at most that Euclidean distance. Partial trace produces an
epsilon-net of legal input densities. Its entries are rational, since
`y_i conjugate(y_j)=k_i conjugate(k_j)/sum_l |k_l|^2` for Gaussian integers k.
The finite net size bound `(2m+1)^(2d^2)` is valid.

An explicit algebraic singlet isometry is available: the total-spin Casimir has
rational physical-basis entries, and for even n the singlet projector is
\[
 P_0=\prod_{j=1}^{n/2}
 \left(I-\frac{J^2}{j(j+1)}\right).
\]
Select independent rational columns and apply algebraic Gram–Schmidt. Thus V_n
can be chosen with computable algebraic entries. For rational p and a rational
input in this basis, **both** Bob and environment states have computable
algebraic entries. Bob's entries need not be rational; this correction was
sent to root. Algebraic eigenvalue isolation or gap-free scalar polynomial
entropy approximations then yield arbitrarily accurate fixed-block optima.
For arbitrary computable p, approximate by rational p and apply the already
proved parameter continuity modulus; algebraic root isolation is not directly
applied to arbitrary computable entries.

This proves finite-block computability, not exact zero-threshold decidability,
efficient computation, or an effective modulus for the infinite regularization.

## E7. Independent check of scalar compression and entropy-expurgation

Let an operator system S have Hermitian dimension at most s on a D-dimensional
code. A known operator-system/Tverberg argument gives an S-anticlique of rank
at least `ceil(D/s^2)`. The exact rounding can be reconstructed without an
asymptotic estimate: greedily choose `r=ceil(D/s)` orthonormal vectors with
`<v_i,H_a v_j>=0` for every Hermitian basis element and i!=j. At stage r the
forbidden dimension is at most `s(r-1)<D`. Their expectation vectors lie in
R^(s-1). Classical Tverberg produces
`k=ceil(r/s)=ceil(D/s^2)` disjoint weighted combinations with the same
expectation vector, because `s(k-1)+1<=r`. Their spans are scalar compressions.

This is known machinery, not a newly discovered anticlique theorem. Primary
sources independently located are Helge Tverberg, *A Generalization of Radon's
Theorem*, JLMS41 (1966),123–128, DOI
https://doi.org/10.1112/jlms/s1-41.1.123 ; Nik Weaver, *The quantum Turan problem
for operator systems*, arXiv:1802.07394,
https://arxiv.org/abs/1802.07394 , Lemma2.9 and Theorem2.10. The latter gives a
closely related, slightly sharper rank criterion.

Recursively apply the compression theorem to the remainder, obtaining a full
orthogonal partition `P=sum_j Q_j`. If `d_j` is the remaining rank before step
j and `r_j=rank Q_j`, then `r_j/d_j>=a=1/s^2`. For
`lambda_j=r_j/D`, the distribution of the step index has survival probability
at most `(1-a)^(j-1)` and mean at most `1/a`. Comparing with the geometric
distribution of hazard a gives
\[
 H(\lambda)\le a^{-1}h_2(a)
 \le 2\log s+\log e=:h_s\qquad(s\ge2).
\]
For s=1 the partition is just P and H=0. An independent proof is the chain
identity `H(lambda)=sum_j(d_j/D)h2(r_j/d_j)` together with the fact that
`h2(x)/x` decreases for x>0, since its derivative has numerator `log(1-x)<0`.

Orthogonality of the input subspaces and the Holevo mixture identities give,
for every finite channel,
\[
 t(P)=\sum_j\lambda_jt(Q_j)+2\chi_B-2\chi_E-H(\lambda)
 \le\max_jt(Q_j)+H(\lambda).
\]
Thus some S-anticlique Q obeys `t(Q)>=t(P)-h_s`. The fixed partition is
independent of p; the selected maximizing piece may vary with p. This is an
actual optimization reduction with a dimension-only score budget.

**Important separate quantifiers.** The first greedy piece has rank at least
`ceil(D/s^2)`. The near-score piece selected from the entire partition need not
be that piece. The proof does not give both claims for the same Q. The valid
rank consequence of the score estimate is only
`rank Q>=2^[t(P)-h_s]`, using `t(Q)<=log rank Q`, when this exceeds one.
The root's final combined statement explicitly retains this distinction.

For the actual n-spin singlet, rotational invariance gives
`P0 sigma_i^a P0=0` and, for i!=j,
\[
 P_0\sigma_i^a\sigma_j^bP_0
 =\frac{\delta_{ab}}3(2S_{ij}-I)P_0.
\]
The total-spin-zero relation implies
`sum_(j!=i)S_ij=(n-4)I/2`. The n formal edge relations are linearly independent
for n>=3: if their coefficients obey `alpha_i+alpha_j=0` on every edge, three
vertices force all alpha to vanish. Therefore the local operator-system
dimension is at most `(n-1)(n-2)/2`. In two singlet halves, cross-half weight-two
operators vanish and the local systems share identity, giving dimension at
most `n^2-3n+1`. Hence both local and joint flat optimizers can be restricted to
exact one-Pauli-error-correcting codes with O(log n) score loss for every p.

For correction of all errors of weight<=k, the product error system is spanned
by the Pauli ball through weight2k. Its dimension is at most
\[
 B_{L,k}=\sum_{w\le\min(2k,L)}3^w\binom Lw.
\]
The rank-partition argument gives score loss at most `g(B_(L,k))`, where
`g(s)=s^2 h2(1/s^2)`. For `q=2k/L<=3/4`, every individual Pauli string of
weight<=2k has q-distribution probability at least `2^[-Lh4(q)]`.
Summing these probabilities proves the useful exact count
\[
 B_{L,k}\le2^{Lh_4(2k/L)}.
\]
This improves the coarse `(2k+1)(3L)^(2k)` bound. If k=o(L), the score loss is
o(L), but a specific effective k(L) is still needed for a certified tail.

This reduction does not guarantee useful actual-noise performance: on every
compact positive-noise interval, the event of weight<=k=o(L) is exponentially
rare. It does not prove higher-weight errors uncorrectable; it proves only
that the guaranteed correction property does not yet cover typical errors.

## E8. Independent check of the combined residual theorem

The root defines restricted local/joint flat maxima `b^k,T^k` on exact-k
error-correcting code subspaces and `F^k=T^k-2b^k`. Let
`g_l=g(B_(n,k))`, `g_j=g(B_(2n,k))`. Product local constrained codes belong to
the joint constrained class: each error pair of total weight<=k restricts to
local pairs of weight<=k, and their scalar compressions tensorize. Thus
`F^k>=0`. Entropy-expurgation gives
\[
 0\le b-b^k\le g_l,\qquad0\le T-T^k\le g_j,
\]
and hence
\[
 -2g_l\le F-F^k\le g_j.
\]
Combining the inherited flat-normal-form comparison gives
\[
 F^k-2g_l-2c_{d_n}\le\mathcal G_n
 \le F^k+g_j+c_{d_n^2}.
\]
Both directions and constants were independently checked.

The actual singlet spin flag has input-independent law
`p_(n,j)=(2j+1)(a_j-a_(j+1))`, where a_j is a mean-zero {-1,0,1} random-walk
probability with m=n/2 increments. For a cut retaining j<J, telescoping gives
\[
 \epsilon=(2J+1)a_J+2\sum_{j>J}a_j
 \le(n+1)\Pr(\textstyle\sum X_i\ge J)
 \le(n+1)e^{-J^2/n}.
\]
All constants follow from the interval length2 of each increment. The good
channel is a normalized mathematical comparison channel. For each input with
entropy S, every normalized branch has the same reference marginal, so its
coherent information lies in [-S,S]. Flagged averaging therefore gives
\[
 |t_K(\tau)-t_{K^{\rm good}}(\tau)|\le4\epsilon S.
\]
Local optimized scores change by at most `4n epsilon`; two-half scores change
by at most `16n epsilon`, since the two flags are independent even for
entangled inputs and the total bad probability is at most2epsilon. Thus
\[
 |\mathcal G_n-\mathcal G_n^{\rm good}|\le24n\epsilon.
\]
Apply entropy-expurgation to the **same good comparison channel**, imposing the
same physical code subspace conditions. It is not necessary or legitimate to
pretend its Kraus errors are canonical Paulis. The resulting residual
`F_(n,k,J)^good` obeys
\[
 \boxed{
 F_{n,k,J}^{\rm good}-2g_l-2c_{d_n}-24n\bar\epsilon
 \le\mathcal G_n(p)
 \le F_{n,k,J}^{\rm good}+g_j+c_{d_n^2}+24n\bar\epsilon.
 }
\]
This is valid for every p in [0,1/4]. For
`k_n=floor(sqrt(n)/(8log(6n)))`, the coarse joint expurgation budget is at most
`sqrt(n)/2+2log(2k_n+1)+log e` when k_n>0, and zero at k_n=0. For
`J_n=min(n/2+1,ceil(sqrt(5n ln(n+1))))`, `bar epsilon<=(n+1)^(-4)`.
The normalized dyadic spin tail is
`sum_j24/(2^j N+1)^4<=128/(5N^4)`. On a general geometric scale x_j=x_0 rho^j,
use the separate valid bound `24/[x_0^4(1-rho^(-4))]`; the dyadic constant
cannot be reused unchanged at another ratio.

For a constrained common-code isometry W, the reference-correlated block
\[
 \Xi_{\mu\nu}=L_{\nu\mu}^{T}
 -\frac{\operatorname{Tr}L_{\nu\mu}}D I_D
\]
vanishes whenever `U_nu^dagger U_mu` has weight<=2k. Indeed every such Pauli
can be factored into an error pair of weights<=k. This includes pairs of
typical high-weight errors at Hamming distance<=2k; it is stronger than a claim
only about the rare absolute low-weight error event. Pauli expansion of the
maximally entangled code purification shows that, for every physical subset S
of size<=2k, `rho_(RA_S)=I_R/D tensor rho_(A_S)`. Applying the actual local
Stinespring isometry therefore gives exact
`I(R:B_S)=I(R:E_S)=I(R:B_S E_S)=0` at every p. All other sites are traced out.
This is local reference privacy; it does not bound leakage stored in global
secret-sharing-type correlations. The remaining weighted
operator matrix is still constrained by the same W. No entropy bound on its
typical-weight and cross-weight blocks has been proved. Good-spin truncation
is obtained by the exact flag decomposition, not by deleting selected Pauli
rows. These facts prevent the residual reduction from being mistaken for a
completed converse.

## E9. Further independent branch checks

### Actual high-rank public-classical code family

The entropy branch's four-spin singlet/triplet-pair alphabet is physically
legal. Measuring singlet on its first pair gives success probabilities
`u0=(1+3eta^2)/4`, `u1=(1-eta^2)/4`. On any compact positive-noise interval,
both p and the clone parameter f(p) have `eta>=eta_*>0`. Repetition
`m eta_*^4>=8` gives inner error at most `exp(-4)<1/16` by Hoeffding.
A binary Gilbert code of length g and distance g/4 has message count at least
`2^[g(1-h2(1/4))]` and decodes whenever fewer than g/8 inner errors occur.
Independent, not necessarily identically distributed, inner errors give
message error at most `delta=exp(-g/128)`. For g>=128, delta<1/2, so Fano
gives error `e=h2(delta)+g delta` for Bob and both true environments, which
contain the opposite receiver clones.

For the common-message input projector, I_A=log D is extensive. Conditional
outputs are products, so each output mutual information is
`2chi_local-chi_joint` in `[log D-2e,log D]`. The exact defect identities give
`0<=D_A,D_J<=2e`, `0<=D_M<=4e`. Pure conditional codewords also give
`|Ic|<=e` locally and jointly, hence `t=-log D+O(e)` and
`s_i>=a_n+log D-2e`. All signs and constants were checked. The large
correlation is harmless precisely because the local reoptimization slacks pay
for it. This excludes a strict all-block MI contraction coefficient, not a
tight-rate conjecture.

### All-p cubic spectra beyond quadratic enumerators

For `C={0,1,6,14}` and `D={0,1,5,14}`, independently counting all64 triples gives
the numbers of coordinates where all three bits agree:

| Number of agreeing coordinates |0|1|2|3|4|
|---|---:|---:|---:|---:|---:|
| C triple count |18|24|6|12|4|
| D triple count |24|12|12|12|4|

If a is the common single-output third moment and b the common mixed moment,
this yields `-6b^2(a-b)^2/64=-3b^2(a-b)^2/32` for the cubic spectral difference.
At every positive interior p, Bob's states are distinct and full-rank by
physical Pauli invertibility and the full replacement branch. The true
environment states are also distinct because their identity/Pauli Gram entries
recover all input Pauli expectations. Their overlap is positive since
`Tr(E0 E1)=||N_p^4(|0><1|)||_2^2>0`. Thus b>0 and
`a-b=Tr[(rho0-rho1)^2(rho0+rho1)]/2>0`. This proves actual spectral differences
for all p in the domain despite equal scalar quadratic data. It does not
automatically prove different von Neumann entropy or different leakage.

### Parameter slopes and coding interval baselines

The parameter branch's same-input drop inequalities
`0<=Ic_p1-Ic_p2<=L[h4(p2)-h4(p1)]` and
`0<=t_p1-t_p2<=2L Delta h4` follow from the Pauli convolution conditional
entropy argument and receiver postprocessing. Optimized maxima preserve these
one-direction drops. Therefore the difference of joint and twice local drops
has modulus `4n Delta h4`, not the looser `8n Delta h4`. The capacity modulus,
one-sided grid envelopes and shrinking-grid interpolation budgets were checked.
No finite fixed noise grid gives an all-n sublinear defect certificate by itself.

The coding branch's A4 success map is a degree-four polynomial in eta with
coefficients in Q(sqrt3). Exact agreement at five distinct rational eta nodes
for all four matrix units is a polynomial identity certificate. It is not a
statistical interpolation argument. Its output weights are
\[
 a_I=(1+10\eta^2+8\eta^3+13\eta^4)/32,\quad
 a_X=a_Z=(1-\eta)^2(5\eta^2+2\eta+1)/32,
\]
\[
 a_Y=(1-\eta)^3(1+3\eta)/32,
 \qquad a=\sum a_\ell=(1+2\eta^2+5\eta^4)/8.
\]
Failure is erased to a fixed orthogonal flag and has input-independent
probability; hence its coherent-information contribution is -(1-a) and
`Ic_flag=a[1-H(a_l/a)]-(1-a)`. For p<=p0, Bob can append physical noise of
parameter `s=(3/4)(1-eta(p0)/eta(p))>=0`, obtaining `N_p0=N_s N_p`, before the
fixed endpoint decoder. This proves the whole interval bound without assuming
that the already decoded flagged family is monotone. The strict endpoint
certificate is only a lower-bound baseline and supplies no converse premise.

## E10. Status and exact open quantifier

Proved here: E2 (all finite channels), E3 (conditional on inherited regularized
identity), E4 (abstract computable sequences). Independently reconstructed and
checked: E5 (actual input family and all 0<p<=1/4, using the cited recovery
theorem), the finite-block computation E6, and the structural reductions and
branch results E7–E9.

Still OPEN: an effective, all-n, all-code near-optimal low-cost representative
or compensated converse, uniformly over each compact parameter interval. A
strict counterexample to the proposed near-optimal coverage must compare an
actual high-scoring joint code against **all** permitted low-cost representatives,
not just exhibit a high-cost input. The pure spectator and E5 examples refute
specific overstrong intermediate statements, not that optimization-level
coverage or the final tight-rate program.

All checks in this branch are internal mathematical cross-review. They are not
external peer review or proof-assistant certification.
