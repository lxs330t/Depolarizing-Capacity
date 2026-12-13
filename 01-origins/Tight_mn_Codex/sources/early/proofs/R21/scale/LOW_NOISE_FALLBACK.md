# C21 supplemental check: a fully explicit low-noise fallback

This is a conservative plug-in of existing approximate-degradability theory, not closure of the fixed-positive-noise `G_n` tail. The low-noise literature was already identified in earlier rounds, but its explicit constants had not been imported. The bound below has an explicit range and can be paired with any certified finite singlet lower benchmark. It also explains which finite-length achievability statement would be needed to obtain the sharper small-noise residual.

## F1. Imported primary results and conventions

Leditzky--Leung--Smith, _Quantum and private capacities of low-noise channels_, [arXiv:1705.04335v3](https://arxiv.org/pdf/1705.04335), Theorem 6, bounds the capacity of a channel with diamond degradability error at most `e` by
\[
 Q(\mathcal N)\le I_c(\mathcal N)+F_1(e),\quad
 F_1(e)=\frac e2\log_2 3+2e+h_2(e/2)
 +(1+e/2)h_2\!\left(\frac e{2+e}\right)
\tag{F1}
\]
when the environment has dimension four. The same diamond-error convention and formula were independently checked in the original Sutter--Scholz--Winter--Renner paper, [arXiv:1412.0980v3](https://arxiv.org/pdf/1412.0980), Definition 3.1 and Theorem 3.4(i). Their proof of Theorem 13 uses the actual degrading channel `M=N_s^c`, `s=p+8p^2/3`; we retain that choice but derive a simpler explicit error estimate instead of importing a Taylor remainder. Audenaert, [quant-ph/0610146](https://arxiv.org/pdf/quant-ph/0610146), Theorem 1, gives
\[
 |S(\rho)-S(\sigma)|\le v_4(T):=T\log_2 3+h_2(T),\quad
 T=\tfrac12\|\rho-\sigma\|_1.
\tag{F2}
\]

## F2. An explicit degrading error, with no unspecified onset

For `0<p<=1/64`, put
\[
 \eta=1-4p/3,\qquad s=p+8p^2/3,\qquad M=\mathcal N_s^c.
\tag{F3}
\]
Use the same Pauli-label basis for both four-dimensional complementary channels. Let `Phi=N_p^c-M N_p`, `delta=s-p`, and
\[
 c(p)=\frac{\sqrt{p(1-p)}-\eta\sqrt{s(1-s)}}{\sqrt3},
 \qquad g(p)=\frac{p-\eta s}{3}.
\tag{F4}
\]
Its trace-functional part is `delta diag(1,-1/3,-1/3,-1/3) Tr X`, of diamond norm `2delta`. Each of its three Pauli-functional terms has one Hermitian off-diagonal `0,a` matrix of trace norm `2|c|` and one Hermitian error/error matrix of trace norm `2|g|`. Since the completely bounded trace norm of `X -> Tr(sigma_a X)` is `||sigma_a||_infinity=1`, triangle inequality gives
\[
 \|\Phi\|_\diamond\le2\delta+6|c(p)|+6|g(p)|.
\tag{F5}
\]
This functional norm statement also follows by duality: the adjoint sends a scalar to that scalar times `sigma_a`, so its completely bounded operator norm equals one.

The cancellation in `c(p)` is exact. Expanding its difference of squares yields
\[
 \begin{aligned}
 p(1-p)-\eta^2s(1-s)
 &=p^3\left(8-\frac{272}{27}p-\frac{256}{27}p^2+\frac{1024}{81}p^3\right).
 \end{aligned}
\tag{F6}
\]
For `0<p<=1/4`, the bracket is positive and at most 8. Positivity follows by dropping its last, positive term and substituting `p=1/4` in the negative terms, which gives lower bound `44/9>0`. For the upper bound, the net negative correction has coefficient at least `272/27-64/81>0`. Also `s<1`, `eta>0`, and the rationalizing denominator is at least `sqrt(p(1-p))>=sqrt(3p/4)`. Thus
\[
 0\le c(p)\le\frac{16}{3}p^{5/2}.
\tag{F7}
\]
Furthermore
\[
 |g(p)|=\frac49p^2(1-8p/3)\le\frac49p^2.
\tag{F8}
\]
Combining (F5)--(F8) gives
\[
 \boxed{
 \|\mathcal N_p^c-\mathcal N_s^c\mathcal N_p\|_\diamond
 \le8p^2+32p^{5/2}\le12p^2=:e_p,
 \qquad 0<p\le1/64.
 }
\tag{F9}
\]
The final inequality uses `sqrt p<=1/8`. The constants are intentionally conservative; no claim of the optimal degradability constant is made.

## F3. Removing an unnecessary assumption about the one-shot optimizer

A direct use of a claimed exact formula for the depolarizing one-shot coherent-information optimizer is unnecessary. Fix any qubit input `rho` and average its four Pauli conjugates. Their average is `I/2`. Denote their output Holevo informations by `chi_B`, `chi_E` for the actual channel and complement, and by `chi_(E')` for the degraded output `E'=M B`. Pauli covariance makes each orbit have constant conditional output entropy. Therefore, with `H_4(p)=h_2(p)+p log_2 3`,
\[
 \begin{aligned}
 I_c(I/2,\mathcal N_p)-I_c(\rho,\mathcal N_p)&=\chi_B-\chi_E,\\
 \chi_E-\chi_{E'}
 &=H_4(p)-H_4(s)+S(M\mathcal N_p\rho)-S(\mathcal N_p^c\rho).
 \end{aligned}
\tag{F10}
\]
Data processing gives `chi_(E')<=chi_B`. Since `p<s<3/4`, `H_4(s)>=H_4(p)`. The last entropy difference in (F10) is at most `v_4(e_p/2)` by (F2) and (F9); this modulus increases on the relevant tiny interval. Consequently
\[
 I_c(\rho,\mathcal N_p)\le1-H_4(p)+v_4(e_p/2).
\tag{F11}
\]
This holds for every input, so maximizing is legitimate. The function `F_1` is increasing for `0<=e<=1` (each entropy term is increasing there; the prefactored last term has derivative `log_2((2+e)/e)/2>0`). Combining (F1) and (F11) gives the explicit capacity upper bound
\[
 \boxed{
 Q(\mathcal N_p)\le U(p):=\min\{1,1-H_4(p)+C(12p^2)\},
 \quad0<p\le1/64,
 }
\tag{F12}
\]
where
\[
 C(e)=e\log_2 3+2e+2h_2(e/2)
 +(1+e/2)h_2\!\left(\frac e{2+e}\right)
 =O(e\log(1/e)).
\tag{F13}
\]
The small-noise order is thus `O(p^2 log(1/p))`. This independently justified conservative constant is weaker than the sharpest published low-noise expansion. Its purpose is a certified fallback without an unspecified asymptotic constant or onset.

## F3a. A preferred, sharper specialization of the original conditional-entropy bound

The original Sutter--Scholz--Winter--Renner Theorem 3.4(ii) gives an even cleaner plug-in. For the specified degrading map `M`, its Eq. (5) defines
\[
 U_M(\mathcal N_p)=\max_\rho S(F\mid\widetilde E),
\tag{F13a}
\]
where an isometry `W:B->widetilde E F` dilates `M`, after the actual channel. The scored marginal is `W N_p(rho) W^dag`, so its entropy difference is exactly
\[
 S(F\mid\widetilde E)=S(\mathcal N_p\rho)-S(M\mathcal N_p\rho).
\tag{F13b}
\]
This conditional entropy is concave in `rho` by strong subadditivity. For `M=N_s^c`, both terms are invariant under Pauli input conjugations, by their actual covariance. Averaging those four inputs therefore proves, without a stationary-point assumption,
\[
 U_M(\mathcal N_p)=S(\mathcal N_p(I/2))-S(\mathcal N_s^c(I/2))=1-H_4(s).
\tag{F13c}
\]
The original theorem with the explicit witness (F9) consequently yields the preferred upper bound
\[
 \boxed{\begin{aligned}
 Q(\mathcal N_p)&\le U_*(p):=\min\left\{1,1-H_4(s)+C_0(12p^2)\right\},\\
 C_0(e)&=2e+(1+e/2)h_2\!\left(\frac e{2+e}\right),\\
 s&=p+8p^2/3.
 \end{aligned}}
\tag{F13d}
\]
It is valid throughout `0<p<=1/64`. The conditional-entropy theorem and its additivity are existing results, now specialized explicitly; no claim of a new or best literature capacity bound is made. The earlier Pauli-twirl argument is retained as an independent, weaker check of the convention and optimizer issue.

Since `H_4(s)>=H_4(p)`, one also has `U_*(p)<=1-H_4(p)+C_0(12p^2)`, and `C_0(12p^2)=O(p^2 log(1/p))` is a fully given function.

## F4. What this actually implies for the gain tail

The inherited exact identity has nonnegative fusion tail `T_f`:
\[
 Q(\mathcal N_p)-a_n/n=T_G(n,p)+T_f(n,p),\qquad T_f\ge0.
\tag{F14}
\]
Therefore every true certified legal finite-block lower bound `A_n^low<=a_n` yields
\[
 \boxed{T_G(n,p)\le U(p)-a_n/n\le U(p)-A_n^{\rm low}/n.}
\tag{F15}
\]
The preferred `U_*` from (F13d) may replace `U` in (F15) everywhere. A numerically optimized legal input with a rigorous score lower certificate suffices for `A_n^low`; no certificate of global optimality is required. This is a direct plug-in of the old identity and an existing type of capacity bound, not a new fixed-noise convergence theorem. For fixed positive `p`, even using the exact `a_n`, the right side converges to `U(p)-Q(N_p)`, which need not be zero.

There is an unconditional explicit finite singlet benchmark. For the legal canonical input `omega_n`, random-unitary noise gives `S(B)>=log_2 d_n`. Dephasing the full Pauli bath only increases entropy and has independent error probabilities, so `S(E)<=nH_4(p)`. Hence
\[
 a_n\ge t_K(\omega_n)\ge\log_2d_n-2nH_4(p).
\tag{F16}
\]
Use (F12) without the optional minimum with 1, together with (F15)--(F16), to obtain the actual joint-parameter bound
\[
 \boxed{
 T_G(n,p)\le H_4(p)+C(12p^2)+\frac{n-\log_2d_n}{n}
 \le H_4(p)+C(12p^2)+\frac{2\log_2(n+1)}n,
 \quad0<p\le1/64.
 }
\tag{F17}
\]
It vanishes along any sequence with `n->infinity` and `p->0`. Its residual is `O(p log(1/p))`, because the elementary finite singlet benchmark loses an extra `H_4(p)`. It does not attain the sharper `O(p^2 log(1/p))` residual by itself.

If a separate **effective finite-length** singlet construction certifies
\[
 a_n/n\ge1-H_4(p)-\varepsilon_n(p),
\tag{F18}
\]
then one may instead conclude
\[
 \boxed{T_G(n,p)\le C(12p^2)+\varepsilon_n(p).}
\tag{F19}
\]
The inherited asymptotic hashing lower bound `Q>=1-H_4(p)` does not imply (F18) with an explicit `n` and error. The project files explicitly distinguish those scopes. Without a proved effective finite singlet conversion, (F19) remains conditional. At fixed positive noise it still has the stated nonzero small-noise remainder rather than solving the requested `n`-tail problem.

The preferred bound (F13d) likewise sharpens (F17)--(F19) by replacing `C` with `C_0`; for example,
\[
 \boxed{T_G(n,p)\le H_4(p)+C_0(12p^2)+2\log_2(n+1)/n,}
 \qquad
 T_G(n,p)\le C_0(12p^2)+\varepsilon_n(p)
 \ \text{under (F18)}.
\tag{F20}
\]
The exact expression using `U_*` additionally retains the favorable difference `H_4(p)-H_4(s)` when a finite hashing benchmark is available.

## F5. Novelty and scope accounting

- Existing theory supplies low-noise approximate degradability and the capacity-continuity theorem. This is not presented as a new capacity discovery.
- This supplement makes a conservative `p<=1/64`, `e_p=12p^2` witness and its finite-singlet plug-in completely explicit.
- The plug-in algebra follows immediately from the inherited exact tail identity.
- The actual fixed-positive-noise effective `G_n` tail is still open.
