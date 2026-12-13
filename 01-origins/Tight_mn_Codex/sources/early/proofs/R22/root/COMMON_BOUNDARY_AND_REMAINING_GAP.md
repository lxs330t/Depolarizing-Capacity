# R22.6–8 — a common physical boundary, the improved residual, and the unresolved quantum block

All logarithms are base 2 unless written `ln`. The channel is the actual
`F=K_(n,p) tensor K_(n,p)` on the complete two-block input `A_n tensor A_n`.
This chapter does not replace that domain by the larger complete `A_(2n)`.
The operational identification of the regularized score with the requested
one-way rate is inherited from the earlier reduction, not reproved here.

## R22.6. Align the joint optimizer and the external local optimizer before cutting

Fix exact optimizing states
\[
 t_F(\tau)=b_n,\qquad t_{K_n}(\alpha)=a_n,\qquad
 \sigma=\alpha\otimes\alpha,\qquad t_F(\sigma)=2a_n.
 \tag{R22.22}
\]
Neither factor of `sigma` is defined to be a marginal of `tau`. Let
\[
 P_0=\operatorname{supp}(\tau+\sigma).
 \tag{R22.23}
\]
Starting from this common subspace, form the physical-word filtration
\[
 \mathcal S_j^A=
 \operatorname{span}\{U_g\operatorname{ran}P_0:\ell(g)\le j\},
 \qquad 0\le j\le2(n-1),
 \tag{R22.24}
\]
where words use actual within-block transpositions in `S_n times S_n`.
Let `P_j^A` be its orthogonal increments. For the full true complement,
use the common initial environment support of `F^c(tau+sigma)` and the
same physical words to define `P_j^E`. B22.45 proves the exact relation
\[
 \mathcal S_j^E=T^\dagger(B\otimes\mathcal S_j^A).
 \tag{R22.25}
\]
Thus both inputs use the same projectors, the same lower-triangular `T`,
and the same shorted-Choi diagonal blocks. There are at most
\[
 r_n=2n-1
 \tag{R22.26}
\]
nonzero increments. Bob is faithful for every legal input at `p>0` and
needs no support filtration.

For `rho=tau,sigma`, let
\[
 \rho(t)=(\mathcal P_{n,t}\otimes\mathcal P_{n,t})(\rho),\quad
 q_{\rho,X,j}=\operatorname{Tr}P_j^X F_X(\rho(t)),\quad
 \rho_{X,j}(t)=\frac{P_j^XF_X(\rho(t))P_j^X}{q_{\rho,X,j}}.
 \tag{R22.27}
\]
Zero-weight terms are omitted. Define
\[
 \widehat S_X^\rho(t)=\sum_jq_{\rho,X,j}S(\rho_{X,j}(t)),\qquad
 \widehat t_\rho(t)=2S(F(\rho(t)))
                       -2\widehat S_E^\rho(t)-\widehat S_A^\rho(t).
 \tag{R22.28}
\]
For any state `zeta_X`, a purification `R_X X` and the selective projective
instrument with label `J_X` give the exact identity
\[
 S(\zeta_X)-\sum_jq_jS(\zeta_{X,j})
 =I(J_X:R_X)\in[0,H(q)]\subseteq[0,\log_2r_n].
 \tag{R22.29}
\]
Indeed every conditional purified branch is pure, so its two reduced
entropies agree; the nonselective reference state remains the initial
reference state. The Holevo formula then proves the equality and bounds.
Consequently
\[
 d_\rho(t):=\widehat t_\rho(t)-t_F(\rho(t))
 \in[0,3\log_2r_n],\qquad d_\rho(0)=0.
 \tag{R22.30}
\]
The factor 3 comes from one input entropy and twice the environment
entropy. These two projective instruments are entropy descriptions; no
claim that separately pinching A and E is one legal input operation is made.

The true relative loss and its aligned representation are
\[
 \begin{aligned}
 W_n(t)&=[t_F(\tau)-t_F(\tau(t))]
          -[t_F(\sigma)-t_F(\sigma(t))],\\
 \widehat W_n(t)&=[t_F(\tau)-\widehat t_\tau(t)]
          -[t_F(\sigma)-\widehat t_\sigma(t)].
 \end{aligned}
 \tag{R22.31}
\]
The unpinched product mean factorizes exactly, so its second bracket is
`2 L_L`, without any marginal-optimizer assumption. Subtracting gives
\[
 \boxed{|W_n(t)-\widehat W_n(t)|
       =|d_\tau(t)-d_\sigma(t)|\le3\log_2(2n-1).}
 \tag{R22.32}
\]
This improves the asymmetric residual from using independent filtrations.

The inherited actual-shuffle estimate, with the rate-one random
transposition normalization, is
\[
 |G_n-W_n(t)|\le8n e^{-t/(n-1)}.
 \tag{R22.33}
\]
Therefore for `m_j=2^j n` and any nonnegative stopping function `psi`,
put `u_m=(m-1)psi(m)` and
\[
 B_\psi(n)=4\sum_{j\ge0}e^{-\psi(2^jn)}.
\]
Whenever the explicit series is finite, summing (R22.32)–(R22.33) gives
\[
 \boxed{\left|T_G(n,p)-
 \sum_{j\ge0}\frac{\widehat W_{m_j}(u_{m_j})}{2m_j}\right|
 \le B_\psi(n)+\frac{3\log_2n+6}{n}.}
 \tag{R22.34}
\]
For the logarithmic term use
\[
 \sum_{j\ge0}\frac{3\log_2(2^{j+1}n-1)}{2^{j+1}n}
 \le\frac{3}{2n}\sum_{j\ge0}\frac{\log_2n+j+1}{2^j}
 =\frac{3\log_2n+6}{n}.
\]
At `u_m=(m-1)ln m`, the mixing residual is `8/n`, so
\[
 \boxed{\left|T_G(n,p)-
 \sum_{j\ge0}\frac{\widehat W_{m_j}((m_j-1)\ln m_j)}{2m_j}\right|
 \le\frac{3\log_2n+14}{n}.}
 \tag{R22.35}
\]
The equality is first established for finite sums. Absolute convergence
of the new signed series follows from that of the known nonnegative
`G` series and the displayed summable residuals. No effective convergence
rate for `G` is used or concluded.

### A common filtration does not regularize each endpoint for free

The initial state `tau` need not be faithful on the larger common `P_0`,
and neither need `sigma`. Each one's leading coefficient within a
common birth block may therefore be singular. Their sum, and every
positive mixture `(1-q)sigma+q tau`, is faithful at the corresponding
leading order. At every positive time each endpoint is faithful on the
entire canonical support, because the Poisson walk gives positive weight
to every group element and the twirl is faithful. These facts do not
give a uniform analytic entropy expansion at zero time for each
individual common block. The individual-filtration analyticity assertion
in B22.35 must not be transplanted to (R22.24) without this qualification.

## R22.7. Full-rank near-exact optimizers can retain the entire problem in one block

There is a rigorous test of what the birth representation alone achieves.
Let `omega=I_(A_n)/d_n` and `epsilon=n^(-3)`, and set
\[
 \alpha_\epsilon=(1-\epsilon)\alpha+\epsilon\omega,\qquad
 \tau_\epsilon=(1-\epsilon)\tau+\epsilon\omega\otimes\omega.
 \tag{R22.36}
\]
Both are faithful. The inherited entropy-continuity bounds for the actual
scores, whose Bob dimensions are `2^n` and `2^(2n)`, give
\[
 \begin{aligned}
 |t_K(\alpha_\epsilon)-a_n|
     &\le7n\epsilon+5h_2(\epsilon),\\
 |t_F(\tau_\epsilon)-b_n|
     &\le14n\epsilon+5h_2(\epsilon).
 \end{aligned}
 \tag{R22.37}
\]
They follow from trace-distance contraction, a purifier of rank at most
the input dimension, and entropy continuity in the two output entropies
and input entropy. Their precise constants are conservative.
Score additivity on the product input then yields
\[
 \boxed{\left|
 [t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)]-G_n
 \right|\le28n\epsilon+15h_2(\epsilon)
 =O(n^{-2}).}
 \tag{R22.38}
\]
There is a sharper independent check using the exact binary mixture
identity proved below. With `h=h_2(epsilon)`, its two mixture corrections
`Delta_L,Delta_J` lie in `[-3h,h]`. Additivity of the flat product score gives
\[
 t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)
 =(1-\epsilon)G_n+\Delta_J-2\Delta_L.
\]
Since `0<=G_n<=b_n<=2 log_2 d_n<=2n`, this improves (R22.38) to
\[
 \boxed{\left|[t_F(\tau_\epsilon)-2t_K(\alpha_\epsilon)]-G_n\right|
 \le2n\epsilon+7h_2(\epsilon).}
 \tag{R22.38a}
\]
Yet their common starting support is already all of `A_n tensor A_n`.
The birth filtration therefore has only `j=0`, `r=1`, `d_rho=0`, and no
off-diagonal birth-neighbor restrictions. The same is true in the complete
canonical environment support. Nearly the whole original optimization
gap can thus remain in the only quantum block, even at vanishing absolute
score deficit, not merely a vanishing per-spin deficit.

This is not a counterexample to a small `G_n`. It proves that the small
number of birth labels, their entropy bound, and the birth-neighbor
algebra do not alone constitute the missing gain-tail estimate. A new
inequality for the real within-block quantum states is still necessary.
Rank repair remains useful only with a separately controlled spectral
or weighted comparison estimate.

## R22.8. A near-product soft reference can hide the very gain being bounded

For `sigma` and `tau` in (R22.22), take
\[
 \beta_q=(1-q)\sigma+q\tau,\qquad0<q<1.
 \tag{R22.39}
\]
For the binary input ensemble let `chi_X=I(J:X)`, `X=A,B,E`, after the
actual corresponding map. Direct entropy mixing gives
\[
 t_F(\beta_q)=(1-q)2a_n+qb_n+\Delta_q,\qquad
 \Delta_q=2\chi_B-2\chi_E-\chi_A.
 \tag{R22.40}
\]
Each `chi_X` is in `[0,h_2(q)]` and data processing gives `chi_B<=chi_A`.
Hence
\[
 -3h_2(q)\le\Delta_q\le h_2(q).
 \tag{R22.41}
\]
In particular the exact joint regret is
\[
 \boxed{b_n-t_F(\beta_q)=(1-q)G_n-\Delta_q.}
 \tag{R22.42}
\]
Although `beta_q` is trace-close to the external product `sigma` and
`D_max(tau||beta_q)<=log_2(1/q)`, its joint regret can be essentially the
unknown `G_n`. A proposed proof which pays that joint regret without
an independent estimate is circular. Its marginals may still be close to
the locally optimizing `alpha`; that is a different statement.

At time `t`, write the analogous mixture term as `Delta_q(t)` and let
`L_rho=t_F(rho)-t_F(rho(t))`. An exact additional ledger is
\[
 L_{\beta_q}=(1-q)L_\sigma+qL_\tau
                 +\Delta_q(0)-\Delta_q(t).
 \tag{R22.43}
\]
Dividing by a small `q` to solve this identity for the desired relative
loss incurs `1/q`; the binary entropy bound alone does not rescue it.
Together with R22.38, this identifies a precise failure test for the next
bridge: it must control the weighted quantum comparison within a common
physical block and charge actual external local regret, without
substituting a joint deficit which already contains `G_n`.

The common-filtration residual and its constants were independently
checked by both the history and scale branches. The full-rank diagnostic
was proposed independently in the scale audit and checked again here.
