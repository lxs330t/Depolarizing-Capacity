# A25 — support-safe curvature and a finite likelihood window

Date: 2026-10-23. All logarithms are base two; `ln` is natural logarithm.
This chapter proves localization and comparison theorems for the **actual**
complete-singlet channel. It does **not** prove an effective vanishing bound
on the gain tail. The soft-reference identity below is already implicit in
Rounds 22–23; the hard/soft kernel dictionary, the quantitative finite
testing band, and their connection to the product-root rank bound are the
present derivations. No claim of literature priority is made.

The product-root BKM bound in A25.3 was first communicated by agent D in
this round. A independently checked the proof below. A proposed its
conversion into an ultra-high testing cutoff; D independently checked the
noncommutative integral and the coefficient two. A25.4 was derived by A and
independently checked by D.

## A25.0. Definitions and scope

Let `n` be an even positive integer, let
\[
 d_n=\frac1{n/2+1}\binom n{n/2},\qquad A_n=\text{the complete physical singlet space},
\]
and let `V_n` embed `A_n` in `n` physical qubits. For
`p` in an arbitrary compact interval `I` contained in `(0,1/4)`, set
\[
 K=K_{n,p}=\mathcal N_p^{\otimes n}\circ\operatorname{Ad}_{V_n},\qquad
 \mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\]
`K^c` is a complete true complementary channel. Write
\[
 t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\quad
 a_n=\max_\rho t_K(\rho),\quad b_n=\max_\tau t_{K\otimes K}(\tau),\quad G_n=b_n-2a_n.
\]
For a state `tau` on `A_n tensor A_n`, define
\[
 \beta=\tau_1\otimes\tau_2,\quad X=\tau-\beta,\quad
 \rho_s=(1-s)\beta+s\tau,\quad
 \delta_i=a_n-t_K(\tau_i).
\tag{A25.1}
\]
The three actual channels from this two-block input will be denoted
\[
 M_A=\mathrm{id},\qquad M_E=K^c\otimes K^c,\qquad M_B=K\otimes K.
\]
For any `M`, put `tau_M=M(tau)`, `beta_M=M(beta)`, and
`X_M=M(X)`. Since `beta` is a product of the marginals of `tau`,
`supp tau` is contained in `supp beta`. Every output support has the same
property. All logarithms and inverses are restricted to these supports.
No lower bound on a nonzero eigenvalue is assumed.

The exact target is
\[
 \Xi(\tau)=D(\tau\|\beta)+2D(\tau_E\|\beta_E)-2D(\tau_B\|\beta_B),\qquad
 G_n=\sup_\tau[\Xi(\tau)-\delta_1-\delta_2].
\tag{A25.2}
\]
Here each divergence is also the ordinary mutual information between the
two corresponding blocks. No new flags or measurements are given to Bob.

The BKM form in bits is
\[
 J_\omega(Y)=\frac1{\ln2}\int_0^\infty
 \operatorname{Tr}\{Y(\omega+u)^{-1}Y(\omega+u)^{-1}\}\,du.
\tag{A25.3}
\]
All universal statements below hold for arbitrary finite-dimensional
endpoints and arbitrary CPTP maps, not only this physical model. In
particular they hold for `id_C tensor M` for **every** quantum memory `C`,
with constants independent of `dim C`. The product-root rank bound uses
the specified two-block marginal product and is explicitly distinguished
from those universal statements.

## A25.1. Binary preparation controls the whole late part of the path

**Theorem A25.1.** For arbitrary states `beta,tau`, arbitrary CPTP `M`,
and `0<s<1`,
\[
 0\le J_{M\rho_s}(M(\tau-\beta))\le\frac1{\ln2\,s(1-s)}.
\tag{A25.4}
\]
The statement does not require `supp tau` contained in `supp beta`.

**Proof.** The classical preparation channel `P` sending the Bernoulli
distribution `(1-s,s)` to `(1-s)M(beta)+sM(tau)` is CPTP. Data processing
gives, for sufficiently small signed `h`,
\[
 D(M\rho_{s+h}\|M\rho_s)
 \le D((1-s-h,s+h)\|(1-s,s)).
\]
Both sides have zero first derivative at `h=0`. Their second derivatives
are respectively `J_(M rho_s)(MX)` and `1/[ln2 s(1-s)]`.
The interior support is the support of `M(beta)+M(tau)`, on which the
interior state is faithful. This proves (A25.4), including singular
endpoints and arbitrary retained memory. QED.

Metric data processing follows in exactly the same way by differentiating
relative-entropy data processing. Thus
\[
 0\le J_{M_E\rho_s}(X_E),J_{M_B\rho_s}(X_B)\le J_{\rho_s}(X).
\]
For
\[
 q_s=J_{\rho_s}(X)+2J_{\rho_{s,E}}(X_E)-2J_{\rho_{s,B}}(X_B),
\]
one obtains the **signed**, pointwise bounds
\[
 -J_{\rho_s}(X)\le q_s\le3J_{\rho_s}(X),\qquad |q_s|\le3J_{\rho_s}(X).
\tag{A25.5}
\]
Consequently for every `0<epsilon<1`,
\[
 \int_\epsilon^1(1-s)|q_s|\,ds
 \le3\log_2(1/\epsilon).
\tag{A25.6}
\]
In particular the last cap `[1-epsilon,1]` costs at most
`-3 log_2(1-epsilon)=O(epsilon)`, independent of `n` and quantum memory.
There is no uncontrolled endpoint at `s=1`.

**Conditional-memory version.** If an untouched memory `C` is included,
put `J_tilde_A=J_CA-J_C`, and similarly `J_tilde_B,J_tilde_E` using maps
which both retain `C`. Metric data processing gives
`0<=J_tilde_B,J_tilde_E<=J_tilde_A<=J_CA`.
The conditional score curvature is
`q_C=J_tilde_A+2J_tilde_E-2J_tilde_B`, so (A25.5)–(A25.6) hold with the
same constants. This does not assert that `CB` and `CE` are complementary
channels on `CA`, nor that a raw conditional cut penalty has a fixed sign.

## A25.2. The initial layer is exactly an old soft-reference remainder

For `supp tau` contained in `supp beta`, define
\[
 L_\epsilon(M)=\int_0^\epsilon(1-s)J_{M\rho_s}(X_M)\,ds.
\]
Taylor's formula for `D(M rho_s||M beta)`, whose first derivative at zero
is zero, gives
\[
\begin{aligned}
 L_\epsilon(M)
 &=D(M\rho_\epsilon\|M\beta)
 +(1-\epsilon)\operatorname{Tr}X_M
                [\log_2(M\rho_\epsilon)-\log_2(M\beta)]\\
 &=\operatorname{Tr}\tau_M[\log_2\rho_{\epsilon,M}-\log_2\beta_M]\\
 &=D(\tau_M\|\beta_M)-D(\tau_M\|\rho_{\epsilon,M}).
\end{aligned}
\tag{A25.7}
\]
The second line uses
`rho_epsilon+(1-epsilon)X=tau`. Hence
\[
 R_\epsilon(M):=\int_\epsilon^1(1-s)J_{M\rho_s}(X_M)\,ds
 =D(\tau_M\|\rho_{\epsilon,M})\le\log_2(1/\epsilon).
\tag{A25.8}
\]
One can justify Taylor's formula up to the possibly singular endpoint by
convexity and continuity: for the nonnegative convex function
`D(M rho_s||M beta)`, `(1-s)D'(s)` tends to zero, bounded above by
`D(M tau||M beta)-D(M rho_s||M beta)`. Alternatively (A25.7), first on
closed interior intervals, gives the same limit by (A25.8).

Set `L_epsilon^sgn=L_epsilon(A)+2L_epsilon(E)-2L_epsilon(B)`.
Because (A25.8) has the same input comparator and actual channels, DPI
gives
\[
 -\log_2(1/\epsilon)\le\Xi-L_\epsilon^{\rm sgn}
 \le3\log_2(1/\epsilon).
\tag{A25.9}
\]

For commuting endpoints, writing `lambda=tau/beta`, the initial layer is
the soft likelihood cutoff
\[
 L_\epsilon(M)=\mathbb E_{\tau_M}
       \log_2[(1-\epsilon)+\epsilon\lambda_M].
\tag{A25.10}
\]
For noncommuting endpoints, replacing the right side by a naive logarithm
of `beta^(-1/2) tau beta^(-1/2)` is generally invalid. A25.4 below gives the
correct operational cutoff without such a commutativity assumption.

There is also the exact identity
\[
 L_\epsilon(M)=\frac{D(\rho_{\epsilon,M}\|\beta_M)}\epsilon
 +\frac{1-\epsilon}{\epsilon}D(\beta_M\|\rho_{\epsilon,M}),
\tag{A25.11}
\]
so the second term lies between zero and `1/ln2`. In the physical
product-root path, the first divergence is the mutual information of the
weakly correlated state `rho_epsilon`, divided by its mixture weight.
This division is essential: small trace distance or small unamplified
mutual information does not make the initial layer small.

**Comparison with R22/R23, not a new gain bound.** R22 A22.54–57 already
used `beta_q=(1-q)(alpha tensor alpha)+q tau`, root domination and
`D(tau||beta_q)<=log(1/q)`. R23 C23.3–4 already proved the signed
relative-entropy remainder in the range `[-D,3D]`. Equations (A25.7)–9 are
that same support-safe soft-reference mechanism written along the
fixed-marginal chord. The comparator here is `tau_1 tensor tau_2`, so its
local deficits remain exactly the same along the path, but they need not
be zero. There is no stationarity or small-regret conclusion at
`rho_epsilon`. Calling (A25.9) an independent bound on `G_n` would repeat
the R22 circularity. Its legitimate use is to locate the unpaid quantity.

## A25.3. Product marginals control the very first layer without a gap

Let `r_i=rank tau_i`, `r=r_1 r_2`, and use the support product of these
marginals. The following sharp scale was first established by D this round.

**Theorem A25.3.**
\[
 J_\beta(X)\le\frac{r-1}{\ln2},\qquad
 J_{\rho_s}(X)\le\frac{J_\beta(X)}{1-s}.
\tag{A25.12}
\]
The first bound is attained by the uniformly maximally entangled state on
equal marginal ranks. It has no minimum-eigenvalue dependence.

**Proof of the first bound.** In an eigenbasis of `beta`, the logarithmic
mean inequality
\[
 \frac{\ln a-\ln b}{a-b}\le\frac1{\sqrt{ab}}
\]
implies
\[
 \ln2\,J_\beta(X)+1
 =\operatorname{Tr}\tau\,\mathcal T_\beta(\tau)
 \le\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2,
\]
where `T_beta` is the Frechet derivative of the natural logarithm.
For the positive matrix `Y=beta^(-1/4) tau beta^(-1/4)`,
`Tr Y^2<=(Tr Y)^2`. Cauchy–Schwarz in the state `tau` gives
\[
 \operatorname{Tr}Y
 =\operatorname{Tr}\tau(\tau_1^{-1/2}\otimes\tau_2^{-1/2})
 \le\sqrt{\operatorname{Tr}\tau_1\tau_1^{-1}
                 \operatorname{Tr}\tau_2\tau_2^{-1}}
 =\sqrt{r_1r_2}.
\]
Combining proves the first assertion.

For the second assertion prepare a flagged state whose flag-zero branch
has probability `1-s` and state `beta+hX/(1-s)`, and whose flag-one branch
has probability `s` and state `tau`. Erasing the flag produces
`rho_s+hX`. Relative-entropy data processing relative to the flag state
with `h=0`, differentiated twice, yields
\[
 J_{\rho_s}(X)\le(1-s)J_\beta(X/(1-s))=J_\beta(X)/(1-s).
\]
No noncommutative inverse-order inequality is used. QED.

For `0<eta<1`, metric DPI and (A25.5) now show
\[
 -\frac{\eta(r-1)}{\ln2}\le
 \int_0^\eta(1-s)q_s\,ds
 \le\frac{3\eta(r-1)}{\ln2}.
\tag{A25.13}
\]
Choose `epsilon=1/(n^c+1)`, `eta=epsilon/d_n^2`, for a fixed `c>0`.
Combining (A25.6) and (A25.13) leaves only
\[
 \boxed{\frac1{d_n^2(n^c+1)}\le s\le\frac1{n^c+1}}
\tag{A25.14}
\]
with a possible extensive signed curvature contribution. The omitted
early contribution has magnitude at most `3/[(n^c+1)ln2]`; the late
contribution has magnitude at most `3 log_2(n^c+1)`. The interval has
length `2 log d_n=Theta(n)` in logarithmic mixture coordinates. This is
a localization, not a proof that its net excess above the deficits is small.

## A25.4. Exact quantum soft/hard cutoff dictionary

For states `u,v`, the hockey-stick testing function is
\[
 E_\gamma(u\|v)=\operatorname{Tr}(u-\gamma v)_+
 =\max_{0\le T\le I}\{\operatorname{Tr}Tu-\gamma\operatorname{Tr}Tv\},
 \qquad \gamma\ge1.
\tag{A25.15}
\]
It is the optimal binary-test tradeoff, is between zero and one, and
contracts under CPTP maps. The tests are mathematical witnesses, not a
new physical operation or free side information. Frenkel's representation,
in the form of Hirche–Tomamichel Eq. (1.6), reads
\[
 D(u\|v)=\frac1{\ln2}\int_1^\infty
 \left[\frac{E_\gamma(u\|v)}\gamma
             +\frac{E_\gamma(v\|u)}{\gamma^2}\right]d\gamma.
\tag{A25.16}
\]
This is valid for noncommuting quantum states.

Fix `Gamma>=1` and put `epsilon=1/(Gamma+1)`. Define
\[
 H_\Gamma(M)=\frac1{\ln2}\int_\Gamma^\infty
                 \frac{E_t(\tau_M\|\beta_M)}t\,dt.
\tag{A25.17}
\]
Applying (A25.16) to the two divergences in (A25.7) gives the exact identity
\[
\boxed{\begin{aligned}
 L_\epsilon(M)=\frac1{\ln2}\int_1^\infty\!\Bigg[
 &\frac{1-(1+t/\Gamma)^{-2}}t E_t(\tau_M\|\beta_M)\\
 &+\left(\frac1{t^2}-\frac{\Gamma^2}{(1+\Gamma t)^2}\right)
                  E_t(\beta_M\|\tau_M)\Bigg]dt.
\end{aligned}}
\tag{A25.18}
\]

**Change of variables, including both directions.** Before substitution,
the forward term of `D(tau||rho_epsilon)` vanishes for `gamma>=1/epsilon`.
For smaller gamma it is
\[
 E_\gamma(\tau\|\rho_\epsilon)
 =(1-\epsilon\gamma)
 E_{\gamma(1-\epsilon)/(1-\epsilon\gamma)}(\tau\|\beta).
\]
Set `t=gamma(1-epsilon)/(1-epsilon gamma)`. Then the forward integration
weight `d gamma (1-epsilon gamma)/gamma` becomes
\[
 \frac{(1-\epsilon)^2}{t(1-\epsilon+\epsilon t)^2}\,dt
 =\frac{(1+t/\Gamma)^{-2}}t\,dt.
\]
For the reverse term,
\[
 E_\gamma(\rho_\epsilon\|\tau)
 =(1-\epsilon)E_{(\gamma-\epsilon)/(1-\epsilon)}(\beta\|\tau).
\]
Set `t=(gamma-epsilon)/(1-epsilon)`. Its weight becomes
\[
 \frac{(1-\epsilon)^2}{[\epsilon+(1-\epsilon)t]^2}\,dt
 =\frac{\Gamma^2}{(1+\Gamma t)^2}\,dt.
\]
Subtracting from (A25.16) proves (A25.18).

**Dimension-free error.** Let
\[
 c_-=1-\frac1{2\ln2},\qquad c_+=1+\frac1{2\ln2}.
\]
Then, for every `M`,
\[
 \boxed{-c_-\le L_\epsilon(M)-H_\Gamma(M)\le c_+.}
\tag{A25.19}
\]
Indeed the negative contribution comes only from `t>=Gamma`, and its
absolute integral is at most
\[
 \frac1{\ln2}\int_1^\infty\frac{du}{u(1+u)^2}
 =\frac{\ln2-1/2}{\ln2}=c_-.
\]
The positive forward part on `[1,Gamma]` is bounded by
\[
 \frac{\ln2+1/2-\ln(1+1/\Gamma)-1/(\Gamma+1)}{\ln2}.
\]
The reverse kernel is nonnegative and has total mass
`1/(Gamma+1)`. Its contribution pays the last negative term and proves
the upper bound `c_+-log_2(1+1/Gamma)<=c_+`.

For the physical signed combination, define
`H_Gamma^sgn=H_Gamma(A)+2H_Gamma(E)-2H_Gamma(B)`. Then
\[
 -(5-1/(2\ln2))\le L_\epsilon^{\rm sgn}-H_\Gamma^{\rm sgn}
 \le5+1/(2\ln2)<6.
\tag{A25.20}
\]
Thus the BKM initial layer and the high forward quantum-test tail are
the **same physical obstruction up to fewer than six bits**, uniformly
over all ranks, all block lengths, all `p`, and arbitrary retained memory.
This is a precise dictionary, not a smallness theorem.

## A25.5. Product roots also remove the ultra-high likelihood tail

The noncommutative BKM chi-square identity of Hirche–Tomamichel,
Eq. (1.7), Section 2.6, says
\[
\begin{aligned}
 \chi^2_{\rm BKM}(\tau\|\beta)
 &:=\operatorname{Tr}\tau\mathcal T_\beta(\tau)-1
   =\ln2\,J_\beta(X)\\
 &=2\int_1^\infty
       [E_\gamma(\tau\|\beta)+\gamma^{-3}E_\gamma(\beta\|\tau)]\,d\gamma.
\end{aligned}
\tag{A25.21}
\]
The factor two in **both** integrands is from the second derivative of
`f(x)=x^2-1`. This is the integral/BKM chi-square, not the generally
different Petz Pearson divergence `Tr tau^2 beta^(-1)-1`.

From positivity, testing DPI, and A25.3, for every `Lambda>=1`,
\[
 \boxed{H_\Lambda(M)\le\frac{r_1r_2-1}{2\Lambda\ln2}.}
\tag{A25.22}
\]
This remains true when the max-relative entropy is arbitrarily large.
For example a two-Schmidt-coefficient pure state with one coefficient
tending to zero has unbounded `D_max(tau||tau_1 tensor tau_2)`; (A25.22)
does not need to exclude it.

Set `Lambda=Gamma d_n^2`. The actual signed ultra-tail obeys
\[
 -\frac{d_n^2-1}{2\Gamma d_n^2\ln2}
 \le H_\Lambda^{\rm sgn}
 \le\frac{3(d_n^2-1)}{2\Gamma d_n^2\ln2}.
\tag{A25.23}
\]
Hence all possible extensive obstruction lies in the **finite** testing
band `Gamma<=gamma<=Gamma d_n^2`, not at unbounded likelihood. The scale
matches the logarithmic mixture window (A25.14).

## A25.6. An equivalent banded master inequality with explicit tail error

For `Gamma>=1`, define the finite-band quantity
\[
 \mathcal H_\Gamma(\tau)=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
 \frac{E_\gamma(\tau\|\beta)+2E_\gamma(\tau_E\|\beta_E)
                       -2E_\gamma(\tau_B\|\beta_B)}\gamma\,d\gamma.
\tag{A25.24}
\]
Set
\[
 C_n(\Gamma)=\log_2\Gamma+\frac1{\ln2}
                    +\frac{d_n^2-1}{2\Gamma d_n^2\ln2}.
\tag{A25.25}
\]
Then
\[
 \boxed{-C_n(\Gamma)\le\Xi(\tau)-\mathcal H_\Gamma(\tau)
                                      \le3C_n(\Gamma).}
\tag{A25.26}
\]
To see this directly, the discarded positive divergence for each channel
is the sum of its low forward integral `[1,Gamma]`, entire reverse
integral, and ultra-high forward integral `(Gamma d_n^2,infinity)`.
It is nonnegative and contracts under the same physical channel, because
each hockey-stick function does. At input the three pieces are bounded by
`log_2 Gamma`, `1/ln2`, and `(d_n^2-1)/(2Gamma d_n^2 ln2)`.
The signed coefficients therefore put the total between minus the input
discarded quantity and three times it. This proof preserves the common
input root and the complete physical complement.

Let
\[
 B_n(\Gamma)=\sup_\tau[\mathcal H_\Gamma(\tau)-\delta_1-\delta_2].
\tag{A25.27}
\]
The supremum is attained: the finite-band testing objective and all
entropy scores are continuous on the compact state space, including its
rank boundary. Product local optimizers show `B_n(Gamma)>=0`. Equation
(A25.26) implies
\[
 \boxed{B_n(\Gamma)-C_n(\Gamma)\le G_n
                  \le B_n(\Gamma)+3C_n(\Gamma).}
\tag{A25.28}
\]
In particular choose the completely explicit `Gamma_n=n^c`, `c>0`.
The inherited dyadic gain tail differs from the banded tail by at most
\[
\boxed{
 \left|\sum_{j\ge0}\frac{G_{2^jn}-B_{2^jn}((2^jn)^c)}{2^{j+1}n}\right|
 \le\frac{3c(\log_2n+1)+3/\ln2}{n}
 +\frac{3}{4\ln2\,[1-2^{-c-1}]\,n^{c+1}}.
}
\tag{A25.29}
\]
The estimate follows from `sum 2^(-j-1)=sum j 2^(-j-1)=1` and the
geometric sum for `n^(-c-1)`; it is uniform over every compact `I` above.

The main open physical statement can therefore be written without
endpoint singularities or unknown limiting rates as
\[
 \mathcal H_{n^c}(\tau)
 \le(1+\varepsilon_n)(\delta_1+\delta_2)+h_n,
\tag{A25.30}
\]
with effective dyadically summable `epsilon_n` and `h_n/n`. This has not
been proved. A25.29 only transfers such a future bound to the original
gain tail. Universal testing DPI alone gives the range `[-E_A,3E_A]` and
does not pay the deficits. Actual weighted `K_n` information must enter
precisely in (A25.30).

## A25.7. Saturation and an actual-channel extensive-layer obstruction

**Universal binary saturation.** Orthogonal endpoints achieve equality
in (A25.4). They do not satisfy the physical product-marginal support
condition, so the next example is more relevant.

**Legal full-singlet saturation.** Let `tau=|Phi_d><Phi_d|` be maximally
entangled between two complete `A_n` spaces, `d=d_n`, and set `m=d^2`.
Then `beta=I/m`, and direct diagonalization gives
\[
 J_{\rho_s}(X)=\frac{m-1}{\ln2\,(1-s)[1+(m-1)s]},\quad
 L_\epsilon(A)=\log_2[1+(m-1)\epsilon].
\tag{A25.31}
\]
It attains `J_beta=(m-1)/ln2`. For polynomially small epsilon, the
initial input layer remains `2 log_2 d-O(log n)=Theta(n)`.
Moreover
\[
 E_\gamma(\tau\|\beta)=(1-\gamma/m)_+,\quad
 H_\Gamma(A)=\frac{\ln(m/\Gamma)-1+\Gamma/m}{\ln2}
 \quad(1\le\Gamma<m),
\tag{A25.32}
\]
and `H_Gamma(A)=0` for `Gamma>=m`. Thus the exponential likelihood range
cannot be replaced by only polynomial thresholds using rank information
alone.

**The signed initial layer can be extensive for the actual channel.**
Retain the same pure legal `tau`; write `omega=I/d_n` for its marginals.
For every pure input the channel score is zero, so
\[
 \Xi(\tau)=-2t_K(\omega),\qquad
 \Xi(\tau)-\delta_1-\delta_2=-2a_n\le0.
\tag{A25.33}
\]
Put `H_4(p)=h_2(p)+p log_2 3`. Each physical spin of every singlet input
has marginal `I/2`. The chain rule and local data processing yield
\[
\begin{aligned}
 I(R:B^n)&=\sum_i I(R:B_i|B_{<i})
 \le\sum_i I(RB_{<i}:B_i)\\
 &\le\sum_i I(RA_{\ne i}:B_i)=n[2-H_4(p)].
\end{aligned}
\tag{A25.34}
\]
The last reference before local processing purifies the maximally mixed
physical spin; its channel output is a Bell-diagonal state with
eigenvalues `1-p,p/3,p/3,p/3`. Since `t_K=2I(R:B)-3S(input)`,
\[
 \Xi(\tau)\ge6\log_2d_n-4n[2-H_4(p)]
 \ge[4H_4(p)-2]n-6\log_2[(n+1)(n/2+1)].
\tag{A25.35}
\]
For every `p in [1/8,1/4)`, `H_4(p)>11/16`: at `1/8` use
`7^7<2^20` and `9>8`, and then use monotonicity of `H_4`. Thus
\[
 L_\epsilon^{\rm sgn}(\tau)
 >\frac{3n}4-6\log_2[(n+1)(n/2+1)]-3\log_2(1/\epsilon).
\tag{A25.36}
\]
For `epsilon=1/(n^c+1)` the signed layer remains linear for all
sufficiently large even `n`, uniformly on that entire noise interval.
By (A25.26) the finite testing band is also extensive up to logarithmic
error. This is an obstruction **inside the actual physical family** to
proving an unbudgeted `L^sgn=o(n)` or `H=o(n)` for all inputs.
It is not a counterexample to the gain bound: the local deficits pay the
whole contribution exactly, as (A25.33) shows. Near-optimality and legal
external local reoptimization cannot be omitted from the desired bridge.

## A25.8. Fixed-input band certification uses only monotone test curves

For a fixed state `tau`, put `u=ln gamma`. Each
`e_M(u)=E_(exp u)(tau_M||beta_M)` is decreasing and lies in `[0,1]`.
Let `u_0<...<u_L` partition `[ln Gamma,ln Gamma+2ln d_n]`, with mesh at
most `h`. Rectangle sums bracket each integral with width at most `h`,
because the total variation of each `e_M` is at most one. For the signed
combination, use left rectangles for the positive terms and right
rectangles for the negative term to get an upper certificate; reverse
them for a lower certificate. The resulting bracket width is at most
\[
 \frac{5h}{\ln2}.
\tag{A25.37}
\]
Thus `O(log d_n / accuracy)=O(n/accuracy)` values of optimal binary-test
trace norms suffice to certify the **one-dimensional integration for a
specified input**, with no condition number or tail truncation assumption.
This does not make evaluating the exponentially large matrices or
optimizing over all inputs efficient, and it is not an effective gain
tail bound. It is a concrete independent-certificate interface.

## A25.9. What has and has not closed

* Closed: all-rank endpoint safety; dimension-free late-path variation;
  the exact quantum soft/hard likelihood dictionary; a rank-only
  ultra-high testing tail; a finite `Theta(n)` logarithmic likelihood
  band with explicit dyadic transfer error; an actual-channel obstruction
  to dropping local deficits; a certified fixed-input integration rule.
* Inherited and re-expressed, not newly closed: the soft-reference
  remainder and the Bregman/master equivalence from R22/R23.
* Still open: controlling the excess of the **actual** banded test area
  over `delta_1+delta_2` uniformly in `n` and `p`, by an explicit
  dyadically summable budget. None of the universal localization results
  uses the detailed Pauli weights strongly enough to prove it.
* No counterexample to the desired effective `T_G` tail or tight `m/n`
  conclusion is claimed.

