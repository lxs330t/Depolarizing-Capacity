# Complete-channel converse: shifted Dini theorem and an operational local reoptimization interface

Status: the reduction theorems in Sections 1--4 are proved.  The all-block
depolarizing entropy inequality in Section 5 remains open.  Nothing here
improves the numerical endpoints of the original capacity.

All entropies are base two.  The physical channel, its complete singlet
restriction, and its *true* complement are exactly those in
`../ROUND7_TARGET.md`.  In particular no spin-carrier preparation purifier
is discarded, and no pinching of an input code is assumed harmless.

## 1. An effective remainder must survive the shifted fusion recursion

Put `phi(x)=sqrt(x log_2(x+1))` for real `x>=2`.  Let `a_L` be the
complete-singlet maximum of `T_2`, for even `L`.  The inherited properties
are

\[
0\le a_L\le L,\quad a_{L+2}\ge a_L,\quad
\lim_{L\to\infty,\,2\mid L}a_L/L=R_*.
\tag{1}
\]

Suppose, conditionally, that an explicit function `h` bounds the
optimized two-block defect:

\[
\widetilde a_m^{(2)}\le 2a_m+h(m)\qquad(2\mid m).
\tag{2}
\]

The already proved fusion theorem, with its actual spin-completion
overhead, gives for every even `L>=2` a computable even child `m=m(L)`
such that

\[
\begin{split}
 a_L&\le2a_m+27\phi(L)+h(m),\\
 L/2&\le m\le L/2+5\phi(L),\\
 0&\le2m-L\le10\phi(L).
\end{split}\tag{3}
\]

These are the `lambda=2` constants in Round 4, and are not a
same-length recursion.  In particular we do **not** assume
`a_(m+s)-a_m<=s`.

### Theorem 1 (shifted Dini finite-window bound)

Let `h:[2,infinity)->[0,infinity)` be nondecreasing on `[N,infinity)`.
Suppose

\[
f(x):=37\phi(x)/x+h(x)/x
\tag{4}
\]

is nonincreasing for `x>=2N`, with even `N>=4096`, and has an effectively
summable geometric tail.  Write `gamma=4/3` and

\[
R_N=\max_{N\le r\le2N,\,2\mid r}a_r/r,\qquad
E_N:=\sum_{j=0}^{\infty}f(2N\gamma^j).
\tag{5}
\]

Then

\[
\boxed{R_N\le R_*\le R_N+E_N.}\tag{6}
\]

In particular, an explicit upper bound for

\[
f(2N)+\frac1{\ln\gamma}\int_{2N}^{\infty}\frac{f(x)}x\,dx
\tag{7}
\]

is an upper bound for `E_N`.  If it tends effectively to zero, (6)
is an effective regularization theorem.

**Proof.**  First, `phi(x)/x` is decreasing for `x>0`, because
`ln(x+1)-x/(x+1)>0`.  For `L>=8192`,

\[
\phi(L)/L\le\sqrt{\log_2(8193)/8192}
<\sqrt{14/8192}<1/20.
\tag{8}
\]

Thus every child of a parent `L>2N` obeys
`L/2<=m<3L/4`.  Normalize (3), use `a_m/m<=1`, and use
`h(m)<=h(L)`:

\[
\begin{split}
\frac{a_L}L
&\le\frac{a_m}m
  +\frac{2m-L}L\frac{a_m}m
  +\frac{27\phi(L)+h(m)}L\\
&\le\frac{a_m}m+f(L).
\end{split}\tag{9}
\]

Starting at any even parent `L>2N`, descend using (3) until the first
child in `[N,2N]`.  Such a child exists: the length strictly decreases
by a factor at most `3/4`, and a child of a parent larger than `2N`
is at least `N`.  Read this finite path backwards.  Its smallest
nonterminal parent is larger than `2N`; earlier parents are at least
`gamma` times the next one.  Since `f` is nonincreasing, their total
cost is at most the series in (5).  Hence `a_L/L<=R_N+E_N` for every
`L>2N`.  Taking the limit proves (6).  Finally, for `j>=1`,

\[
 f(2N\gamma^j)\le\frac1{\ln\gamma}
 \int_{2N\gamma^{j-1}}^{2N\gamma^j}\frac{f(x)}x\,dx,
\tag{10}
\]

which proves (7).  No regularity of `a_L` under a length increase was
used. QED.

### Explicit envelopes

Set `x=2N`, `A=log_2(x+1)`, and `gamma=4/3`.  The universal fusion
part of (5) is bounded by

\[
E_{\rm fus}(N)
=37\sqrt{\frac{A}{x}}
\left[1+\frac{2}{\ln\gamma}
\left(1+\frac1{\ln(x+1)}\right)\right].
\tag{11}
\]

Indeed, after `t=xe^u`,

\[
\begin{split}
\int_x^\infty\frac{\sqrt{\log_2(t+1)}}{t^{3/2}}\,dt
&\le x^{-1/2}\int_0^\infty e^{-u/2}
 \sqrt{A+u/\ln2}\,du\\
&\le x^{-1/2}\left(2\sqrt A+\frac{2}{\ln2\sqrt A}\right),
\end{split}\tag{12}
\]

using `t+1<=(x+1)t/x`, concavity of the square root, and the exact
integrals `integral exp(-u/2)du=2`,
`integral u exp(-u/2)du=4`.

For `h(t)=Ct^alpha`, with `C>=0`, `0<=alpha<1`, the extra cost is
exactly bounded by

\[
\boxed{E_h(N)\le
 \frac{C(2N)^{\alpha-1}}
 {1-(3/4)^{1-\alpha}}.}\tag{13}
\]

For `h(t)=Ct/[log_2(t+1)]^p`, `p>1`, take also
`N>=ceil(e^p)` to ensure `h` is nondecreasing on the path.  Then

\[
\boxed{E_h(N)\le C\left[
 [\log_2(2N+1)]^{-p}
 +\frac{\ln2}{(p-1)\ln(4/3)}
 [\log_2(2N)]^{1-p}\right].}\tag{14}
\]

The integral uses `log_2(t+1)>=log_2 t`.  Thus a valid actual-channel
bound of order `n/log^p n`, `p>1`, would still close effective
regularization, even if every fixed power-law remainder failed.
For `p<=1`, this sufficient series argument diverges.  Its divergence
does not prove the capacity sequence has no other effective modulus.

If `h(t)=D log_2(t+1)`, the geometric series gives the slightly sharper
closed form

\[
 E_h(N)\le\frac D{2N}
 [4\log_2(2N+1)+12\log_2(4/3)].
\tag{15}
\]

The assumptions can be imposed only beyond a computable threshold;
enlarge the finite window accordingly.  They are convenient sufficient
conditions, not necessary conditions for effective regularization.

### A sharper optional square-root window constant

If a certified capacity upper bound `U<=1` is already available, then
`a_m/m<=U` and the coefficient `37` in (4) may be replaced by
`27+10U`.  This uses an established upper bound, not an oracle for the
unknown optimum.  For H itself, `h(m)=G phi(m)`, one can also retain the
actual contraction factor at the bottom of the path.  Put

\[
x=2N,\quad \epsilon_N=5\phi(x)/x,\quad
\gamma_N=(1/2+\epsilon_N)^{-1},\quad r_N=\gamma_N^{-1/2}.
\tag{15a}
\]

The proof of Theorem 1 applies with `gamma_N` because `phi(L)/L`
decreases.  Summing the geometric moments and using square-root
concavity gives the fully explicit bound

\[
\boxed{
R_*-R_N\le (27+10U+G)\sqrt{\frac{\log_2(x+1)}x}
\left[\frac1{1-r_N}
+\frac{\ln\gamma_N}{2\ln(x+1)}
 \frac{r_N}{(1-r_N)^2}\right].
}\tag{15b}
\]

Indeed `log_2(gamma_N^j x+1)<=log_2(x+1)+j log_2 gamma_N`, and
`sqrt(1+y)<=1+y/2`.  The coefficient of
`sqrt(log_2(N+1)/N)` in (15b) tends to

\[
(1+\sqrt2)(27+10U+G).
\tag{15c}
\]

For example the inherited certified `R_*<0.1` allows the rational
choice `U=1/10`.  These improved constants remain conditional on H;
they are not an unconditional improvement of the capacity upper
endpoint.

## 2. Interface with the exact uniform-subspace normal form

The independently proved Round 7 normal form supplies, for logical input
dimension `d_n=Cat_(n/2)`, the complete-code maxima

\[
 b_n=\max_{\mathcal C\subseteq M_{n,0}}T_2(\pi_{\mathcal C},K_n),
 \qquad
 \widetilde b_n^{(2)}=
 \max_{\mathcal C\subseteq M_{n,0}^{\otimes2}}
 T_2(\pi_{\mathcal C},K_n^{\otimes2}),
\tag{16}
\]

and an explicit `c_d<=log_2(1+ln d)` such that

\[
0\le a_n-b_n\le c_{d_n},\quad
0\le\widetilde a_n^{(2)}-\widetilde b_n^{(2)}\le c_{d_n^2}.
\tag{17}
\]

Consequently, with
`F_n=tilde b_n^(2)-2b_n>=0` and
`G_n=tilde a_n^(2)-2a_n`,

\[
\boxed{F_n-2c_{d_n}\le G_n\le F_n+c_{d_n^2}.}\tag{18}
\]

The nonnegativity of `F_n` uses product uniform code inputs, which are
again uniform code inputs.  Therefore any **complete-code** inequality

\[
F_n\le h_0(n)
\tag{19}
\]

can enter Theorem 1 using

\[
h(n)=h_0(n)+2\log_2(n+1),\tag{20}
\]

because `d_n<=2^n` and

\[
c_{d_n^2}\le\log_2(1+2n\ln2)
\le2\log_2(n+1).
\tag{21}
\]

For a power-law `h_0`, combine (11), (13), and (15) with `D=2`.
Thus the normal-form penalty remains summable after the *honest shifted*
fusion recursion.  In particular, it cannot be the bottleneck at
sqrt(n log n) scale.

Equation (17) is an input from the normal-form agent, not an independent
proof in this note.  Its original classical layered-entropy antecedent
is identified in that agent's source note.

## 3. Local reoptimization by steering, with a pure-state baseline

This section supplies actual legal local comparison inputs without
assuming that the original marginal inputs optimize `a_n`.  It is an
interface, not a proof of its final small-remainder property.

For any bipartite logical state `tau_AC`, let a finite rank-one POVM
`M={M_x}` on `C` induce

\[
p_x\rho_A^x=\operatorname{Tr}_C[(I_A\otimes M_x)\tau_{AC}].
\tag{22}
\]

Define

\[
\begin{split}
\mathfrak F_A(\tau)
&=\max\left\{0,\sup_{\mathsf M_C}
 \sum_xp_xT_2(\rho_A^x,K_n)\right\},\\
\mathfrak F_C(\tau)
&=\max\left\{0,\sup_{\mathsf M_A}
 \sum_yp_yT_2(\rho_C^y,K_n)\right\}.
\end{split}\tag{23}
\]

The zero branch is a legal comparison input: every pure local input has
`T_2=0`.  Every conditional state in (22) is a legal density matrix on
the *complete* local singlet logical space.  Thus

\[
0\le\mathfrak F_A(\tau),\mathfrak F_C(\tau)\le a_n.
\tag{24}
\]

For a finite POVM, choosing its best conditional state gives a single
legal input with `T_2>=sum p_x T_2(rho_A^x)`.  If only a supremum is
available, any positive tolerance gives such a local comparison up to
that tolerance.  This construction therefore does not invoke an oracle
for the unknown optimizing local input.

Define the residual

\[
\mathfrak W_n(\tau):=
T_2(\tau,K_n^{\otimes2})
-\mathfrak F_A(\tau)-\mathfrak F_C(\tau).
\tag{25}
\]

Then

\[
\boxed{G_n\le\sup_{\tau}\mathfrak W_n(\tau).}\tag{26}
\]

The stronger operational statement

\[
\mathfrak W_n(\tau)\le e_n\quad\hbox{for every }\tau
\tag{27}
\]

would prove H with that remainder.  It keeps the actual same global
state in all induced ensembles; it does not optimize their branches
independently before they are generated.

### Theorem 2 (the steering interface cancels all pure input obstructions)

For every pure bipartite input `tau_AC=|psi><psi|`,

\[
\mathfrak W_n(\tau)=0.\tag{28}
\]

**Proof.**  An isometric channel dilation applied to a pure input
produces a pure receiver-environment state, so `I_c=0`, `S(tau)=0`, and
the joint `T_2` is zero.  A rank-one measurement on the other half
leaves a pure conditional local state for every nonzero outcome.
Each local `T_2` is also zero, so both quantities in (23) vanish. QED.

For a product state `tau=rho_A tensor rho_C`, each conditional input
is the unchanged local marginal, whence

\[
\mathfrak F_A=\max\{0,T_2(\rho_A,K_n)\},\quad
\mathfrak F_C=\max\{0,T_2(\rho_C,K_n)\},\quad
\mathfrak W_n(\tau)\le0.\tag{29}
\]

Thus both pure logical Bell inputs with extensive raw correlation
defects, and product inputs, are automatically treated.  A possible
counterexample to (27) must use a genuinely mixed correlated input.
This is a statement about the stronger steering interface; H itself
does not require that this particular interface work.

For a purification `|Psi>_RAC`, every rank-one measurement on `C`
produces a pure ensemble on `RA`.  Accordingly (23) is a channel-noise
modification of the usual entanglement-of-assistance roof.  For the
identity channel, the two roofs are the ordinary entanglements of
assistance `E_a(R:A)` and `E_a(R:C)`, and (25) becomes their polygamy
defect `S(R)-E_a(R:A)-E_a(R:C)`.  Any use of a polygamy theorem for the
identity case must not silently extend it through the noisy channel.

## 4. A strict generic obstruction, preserving the code's full rank

The adversarial agent independently identified the following family;
its elementary verification is included so that the operational
interface is not advertised as a generic entropy theorem.

Let `E_(p,d)` be the d-dimensional erasure channel with `p=3/10`, and
let `L_d=E_(p,d) tensor E_(p,d)`.  For every two-site input `rho_12`,
its erasure flags give

\[
\begin{split}
I_c(\rho_{12},L_d)
&=[(1-p)^2-p^2]S(\rho_{12})\\
&\quad+p(1-p)[S(\rho_1)-S(\rho_2)
                 +S(\rho_2)-S(\rho_1)]\\
&=(1-2p)S(\rho_{12})=\tfrac25S(\rho_{12}).
\end{split}\tag{30}
\]

Consequently `T_2(rho,L_d)=-S(rho)/5<=0`, `a(L_d)=0`, and both
local roofs (23) vanish for **every** input.

For every odd prime `d`, the isometry

\[
V|s\rangle=d^{-1/2}\sum_{x\in\mathbb Z_d}
 |x,x+s,x+2s\rangle\tag{31}
\]

is a `[[3,1,2]]_d` quantum secret-sharing code.  Any one share is
decoupled from a logical reference, and any two shares recover the
logical information, by the invertibility over `Z_d` of the relevant
two-by-two linear transformations.  Equivalently, for the maximally
entangled logical-reference input, the three individual shares are
maximally mixed and uncorrelated with the reference.  A pure-state
Schmidt argument then gives erasure recovery from their complements.

For its uniform code state `pi_C`, all one-share entropies are `log d`,
all two-share entropies are `2 log d`, and its full entropy is `log d`.
Summing receiver-minus-environment entropies over the eight flags gives

\[
\begin{split}
I_c(\pi_C,E_{p,d}^{\otimes3})
&=[(1-p)^3+3p(1-p)^2
       -3p^2(1-p)-p^3]\log_2d\\
&=(1-6p^2+4p^3)\log_2d=\tfrac{71}{125}\log_2d,\\
T_2&=\tfrac{17}{125}\log_2d>0.
\end{split}\tag{32}
\]

Append a pure fourth input; its coherent information and entropy are
zero.  This gives a flat-code input to `L_d tensor L_d` with

\[
\boxed{\mathfrak W(\pi_C\otimes|0\rangle\langle0|)
=\frac{17}{125}\log_2d.}\tag{33}
\]

Since `log_2 dim input(L_d)=2 log_2 d`, the residual is extensive in
logical input size along odd primes.  The obstruction survives the
uniform-code normal form.  It is **not** a counterexample to H for the
actual fixed qubit-depolarizing singlet family.  It proves that a
successful bound on (25), if pursued, must use its actual weighted
error geometry beyond general entropy identities, degradability, or
finite dimensionality.

## 5. The remaining actual-channel bridge, stated without hidden spectral assumptions

The most economical sufficient target now is:

For every even `n` and every projector
`P` onto any nonzero subspace of `M_(n,0) tensor M_(n,0)`, construct two
legal local density matrices `sigma_1(P),sigma_2(P)` with

\[
\boxed{
T_2(P/\operatorname{Tr}P,K_n^{\otimes2})
\le T_2(\sigma_1(P),K_n)+T_2(\sigma_2(P),K_n)+h_0(n).
}\tag{34}
\]

It suffices for `h_0` to be any explicit remainder covered by Theorem 1,
after adding the normal-form term (20).  The comparison inputs need
not equal the original marginals, have the same rank, or preserve the
input spectrum.  They must be valid complete-singlet states, and every
bound used in constructing them must arise from the *same* projector
`P` and the actual depolarizing weights.

A concrete optional construction is (22)--(25).  If this is too strong,
its failure is only a failure of that construction.  The original H
still allows other local reoptimizations.  Likewise, if the square-root
scale fails, a larger but Dini-summable `h_0` still closes effective
regularization.  If all such local comparisons retain an extensive
method gap, one must instead prove a direct physical-channel converse

\[
I(R:E)\ge\tfrac12[S(\rho)-nr-e_n],\qquad e_n=o(n),
\tag{35}
\]

and construct a matching-rate code family.  No such unconditional
actual-channel theorem is established in this note.
