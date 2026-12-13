# Actual-channel canonical–microcanonical reduction and constructive local stitching

Date: 2026-10-19. All logarithms and entropies are base two.

**SUPERSEDED PRELIMINARY BOUND:** This note is retained as an elementary
complete proof and model-counterexample record. The final stronger result is
`SHARP_SHELL_TRANSPORT_AND_CONSTRUCTIVE_COMPARISON.md`, which exploits
predecessor multiplicities and preserves the original square-root-log H scale.

**Status.** The coupling, uniform entropy continuity, optimization-regret,
central-shell reduction, and finite-selection stitching theorems below are
proved for the actual Pauli noise, at every input rank and with an arbitrary
reference. The decisive all-code microcanonical comparison is **not proved**.
There is no improved capacity endpoint and no proof of H in this note.

## 1. Objects and what is being reduced

Let `n>=1`, `0<=k<=n`, and let

\[
\mathscr P_{n,k}=\{P\in\{I,X,Y,Z\}^{\otimes n}:|P|=k\},
\qquad m_{n,k}=\binom nk3^k.
\]

Define the exactly-`k` Pauli-error channel

\[
\mathcal E_{n,k}(X)=\frac1{m_{n,k}}
\sum_{P\in\mathscr P_{n,k}}PXP^\dagger.
\tag{1}
\]

The actual physical channel in the frozen problem is

\[
\mathcal N^{\otimes n}=\sum_{k=0}^np_k\mathcal E_{n,k},
\qquad
p_k=\binom nk(1/5)^k(4/5)^{n-k}.
\tag{2}
\]

Equation (2) follows by grouping the actual Kraus probabilities
`(4/5)^(n-k)(1/15)^k`: dividing this total weight by `p_k` gives
`1/(binom(n,k)3^k)`. No approximation, Gaussian limit, or removal of
within-weight environmental coherences is involved.

Let `V_n:M_(n,0)->(C^2)^tensor n` be the complete singlet embedding,
and write

\[
K_{n,k}=\mathcal E_{n,k}\circ\operatorname{Ad}_{V_n},\quad
K_n=\mathcal N^{\otimes n}\circ\operatorname{Ad}_{V_n}.
\]

The statements before Section 7 hold for **any** input embedding `V`,
not only for a singlet. We never optimize individual Gram entries or
change the given input state during a coupling.

For a state `rho` and its purification `psi_RA`, define

\[
T(\rho,K)=2I_c(\rho,K)-S(\rho),\quad
I_c(\rho,K)=-S(R|B)_{(\mathrm{id}\otimes K)\psi}.
\tag{3}
\]

This is exactly the frozen `T_2`; the shorter `T` is used only within
this note. The actual complementary environment is retained through
the identity `I_c=S(B)-S(E)=-S(R|B)`.

Set

\[
L_n=2\log_2(3n),\quad H_n=H(\operatorname{Bin}(n,1/5)),
\quad k_0=\lfloor n/5+1/2\rfloor,
\]
\[
\mu_n=\mathbb E|K-k_0|,\qquad
\nu_n=\mathbb E|K-J|,
\quad K,J\text{ independent }\operatorname{Bin}(n,1/5).
\tag{4}
\]

Useful fully explicit bounds are

\[
H_n\le\log_2(n+1),\quad
\mu_n\le\frac25\sqrt n+\frac12,\quad
\nu_n\le\frac{2\sqrt2}{5}\sqrt n.
\tag{5}
\]

The latter two follow respectively from the triangle inequality and
Cauchy–Schwarz, using `Var(K)=4n/25`, `|k0-n/5|<=1/2`, and
`Var(K-J)=8n/25`.

## 2. A flagged-mixture identity with a fixed reference

Let a channel be a convex mixture

\[
K=\sum_tp_tK_t,
\]

with probabilities independent of the input. For a fixed input
purification, form the classical-quantum extension

\[
\xi_{TRB}=\sum_tp_t|t\rangle\langle t|\otimes
(\mathrm{id}_R\otimes K_t)(\psi_{RA}).
\tag{6}
\]

Tracing `T` gives the original `RB` output. Since every `K_t` is
trace preserving, `xi_RT=psi_R tensor sum p_t|t><t|`. The chain rule
for conditional entropy gives

\[
\begin{aligned}
I_c(\rho,K)
&=-S(R|B)_\xi\\
&=-S(R|BT)_\xi-I(R:T|B)_\xi\\
&=\sum_tp_tI_c(\rho,K_t)-I(R:T|B)_\xi.
\end{aligned}
\tag{7}
\]

For classical `T`, strong subadditivity and nonnegativity of classical
conditional entropy yield

\[
0\le I(R:T|B)=S(T|B)-S(T|RB)\le H(T).
\tag{8}
\]

Consequently,

\[
\boxed{
0\le\sum_tp_tT(\rho,K_t)-T(\rho,K)\le2H(p).
}
\tag{9}
\]

The difference is exactly `2I(R:T|B)`. This is a receiver-flag
extension used to compare scores, not an operational authorization
to give the unknown physical noise realization to the encoder.

For two independent mixtures, use the pair of flags. Equation (9)
then has `2H(T1T2)=4H_n` for the present binomial weights.

The same argument also holds with arbitrary additional Bob systems
and arbitrary correlated channel inputs; the reference in (6) is
always a purification of the whole input. This observation will be
used for the two-block adjacent-shell comparison.

## 3. Exact adjacent-shell coupling

Fix `0<=k<n`. Choose `P` uniformly from `mathscr P_(n,k)`; conditional
on `P`, choose a zero position `i` uniformly among its `n-k` identity
positions and choose `a` uniformly from `{X,Y,Z}`. Put

\[
T=(i,a),\qquad P'=a_iP.
\tag{10}
\]

There is no phase ambiguity in this construction because `P_i=I`.
The joint probabilities are

\[
\Pr(P,T=(i,a))=
\begin{cases}
[m_{n,k}\,3(n-k)]^{-1},&P_i=I,\\
0,&P_i\ne I.
\end{cases}
\tag{11}
\]

Every fixed word `P'` of weight `k+1` has exactly `k+1` predecessors:
remove any one of its nonidentity entries and choose that removed
entry as `a`. Since

\[
m_{n,k+1}=m_{n,k}\frac{3(n-k)}{k+1},
\]

its total probability is `(k+1)/[m_(n,k)3(n-k)]=1/m_(n,k+1)`.
Thus the marginal `P'` is exactly uniform at weight `k+1`.

Moreover

\[
\Pr(T=(i,a))=
\frac{\binom{n-1}k3^k}{m_{n,k}3(n-k)}=\frac1{3n}.
\tag{12}
\]

The flag is uniform over `3n` values, but **is not independent of
`P`**. No argument below assumes their independence.

For any fixed purification `psi_RA` (after any input embedding),
define the before and after states

\[
\xi^-_{TRB}=\sum_t\Pr(t)|t\rangle\langle t|\otimes
\mathbb E[ (I_R\otimes P)\psi(I_R\otimes P^\dagger)\mid T=t],
\]
\[
\xi^+_{TRB}=U\xi^-U^\dagger,
\qquad U=\sum_{t=(i,a)}|t\rangle\langle t|\otimes I_R\otimes a_i.
\tag{13}
\]

The unflagged `RB` marginals are the outputs of `E_(n,k)` and
`E_(n,k+1)`. The conditional states for each `t` are related by an
output unitary, so

\[
S(R|BT)_{\xi^-}=S(R|BT)_{\xi^+}.
\tag{14}
\]

Apply the identity `S(R|B)=S(R|BT)+I(R:T|B)` separately to the two
states and subtract. Each conditional mutual information belongs
to `[0,log_2(3n)]`; therefore

\[
\boxed{
|I_c(\rho,K_{n,k+1})-I_c(\rho,K_{n,k})|
\le\log_2(3n).
}
\tag{15}
\]

The input entropy is the same in both scores, hence

\[
\boxed{
|T(\rho,K_{n,k+1})-T(\rho,K_{n,k})|\le L_n.
}
\tag{16}
\]

Summing adjacent differences proves, uniformly for every input,

\[
\boxed{
|T(\rho,K_{n,k})-T(\rho,K_{n,l})|\le L_n|k-l|.
}
\tag{17}
\]

This is an actual-channel theorem with no minimum eigenvalue,
reference-dimension, code-rank, or singlet-dimension dependence.
The independent adversarial agent verified the coupling and the
conditional-entropy proof; the factor two improvement over separately
bounding the two output entropies is essential to the stated constant.

### Joint inputs and a channel on the other block

For any joint logical input `rho_AC`, leave the second block channel
fixed at `K_(n,l)` and use the same controlled unitary on the first
block's Bob output. Equation (14) still holds, with both Bob outputs
in the conditioning system. Hence, writing

\[
t_{kl}(\rho)=T(\rho,K_{n,k}\otimes K_{n,l}),
\]

we obtain

\[
\boxed{
|t_{kl}(\rho)-t_{k'l'}(\rho)|
\le L_n(|k-k'|+|l-l'|).
}
\tag{18}
\]

This step retains the whole global reference; it is not a marginal
input estimate silently reused on an entangled pair.

## 4. Central-shell reduction of the actual all-code target

Let `f(rho)=T(rho,K_n)`, `f_k(rho)=T(rho,K_(n,k))`, and
`bar f(rho)=sum p_k f_k(rho)`. Equations (9) and (17) give

\[
f\le\bar f\le f+2H_n,\qquad
|\bar f-f_{k_0}|\le L_n\mu_n.
\]

Combining the one-sided inequalities gives the useful precise form

\[
\boxed{
-(L_n\mu_n+2H_n)
\le f(\rho)-f_{k_0}(\rho)\le L_n\mu_n.
}
\tag{19}
\]

For arbitrary joint inputs, exactly the same argument using (18)
and the pair of binomial flags proves

\[
\boxed{
-(2L_n\mu_n+4H_n)
\le T(\rho,K_n^{\otimes2})-t_{k_0k_0}(\rho)
\le2L_n\mu_n.
}
\tag{20}
\]

Define the complete flat-code optima

\[
b_n=\max_Q f(\pi_Q),\quad b_n^0=\max_Qf_{k_0}(\pi_Q),
\]
\[
\widetilde b_n=\max_P T(\pi_P,K_n^{\otimes2}),\quad
\widetilde b_n^0=\max_Pt_{k_0k_0}(\pi_P),
\]

where every nonzero local or joint projector on the complete singlet
logical space is allowed. All maxima exist by compactness of the
finite union of Grassmann manifolds and continuity of finite-dimensional
entropy. Let `F_n=tilde b_n-2b_n` and `F_n^0=tilde b_n^0-2b_n^0`.
Taking maxima in (19) and (20) and using the appropriate side of each
bound yields

\[
\boxed{|F_n-F_n^0|\le e_{\rm can}(n):=4L_n\mu_n+4H_n.}
\tag{21}
\]

By (5), a closed envelope is

\[
\boxed{
e_{\rm can}(n)
\le\frac{16}{5}\sqrt n\log_2(3n)
 +4\log_2(3n)+4\log_2(n+1).
}
\tag{22}
\]

The same conclusion holds for the constructive comparison target.
If for each joint `P` one constructs **legal local flat** projectors
`Q1(P),Q2(P)` satisfying

\[
t_{k_0k_0}(\pi_P)
\le f_{k_0}(\pi_{Q_1})+f_{k_0}(\pi_{Q_2})+h_0(n),
\tag{23}
\]

then the identical two projectors satisfy

\[
\boxed{
T(\pi_P,K_n^{\otimes2})
\le T(\pi_{Q_1},K_n)+T(\pi_{Q_2},K_n)
 +h_0(n)+e_{\rm can}(n).
}
\tag{24}
\]

Proof: use the upper side of (20), then (23), and use
`f_(k0)(pi_Q)<=f(pi_Q)+L_n mu_n+2H_n` twice. Reversing actual and
central roles with the other one-sided inequalities proves the
converse implication with the **same** error envelope. Thus the
all-code constructive comparison problem is equivalent, up to an
explicit Dini-summable error, to one exactly-weighted Pauli shell.

This does **not** prove the desired comparison for that shell.
The exponential within-shell error multiplicities and coherent Gram
structure remain. In particular the result does not replace `K_(n,k0)`
by a Gaussian channel or make its high-rank inputs independent.

## 5. Type-dependent local comparisons can be stitched without an oracle

The following theorem closes a potential optimization loophole while
allowing local comparison codes to depend on a branch during their
construction.

### Theorem (finite-selection local stitching)

Fix a joint projector `P`. Suppose that for **every** pair
`0<=k,l<=n` a construction from that same `P` gives two legal local
flat projectors `Q_1^(kl),Q_2^(kl)` and a real remainder `h_kl(P)` with

\[
t_{kl}(\pi_P)
\le f_k(\pi_{Q_1^{kl}})+f_l(\pi_{Q_2^{kl}})+h_{kl}(P).
\tag{25}
\]

For `i=1,2`, choose a projector in the explicitly generated finite list
by

\[
Q_i^*(P)\in\operatorname*{argmax}_{0\le k,l\le n}
T(\pi_{Q_i^{kl}},K_n).
\tag{26}
\]

This is a finite comparison of known input candidates, **not** an
oracle for the globally optimizing local code. Then

\[
\boxed{
T(\pi_P,K_n^{\otimes2})
\le T(\pi_{Q_1^*},K_n)+T(\pi_{Q_2^*},K_n)
 +\sum_{kl}p_kp_lh_{kl}(P)+e_{\rm stitch}(n),
}
\tag{27}
\]

where

\[
\boxed{
e_{\rm stitch}(n)=2L_n\nu_n+4H_n
\le\frac{8\sqrt2}{5}\sqrt n\log_2(3n)
 +4\log_2(n+1).
}
\tag{28}
\]

**Proof.** For any fixed input `sigma` and any `k`, (9) and (17)
give

\[
\begin{aligned}
f_k(\sigma)
&\le\sum_jp_jf_j(\sigma)+L_n\sum_jp_j|k-j|\\
&\le f(\sigma)+2H_n+L_n\mathbb E_J|k-J|.
\end{aligned}
\tag{29}
\]

The inequality is uniform in `sigma`, so it may be used at each of
the already constructed `Q_i^(kl)` without requiring that they be
independent of `k,l`. First apply the lower score inequality from
the pair-flag extension, then the assumed branch comparison:

\[
\begin{aligned}
T(\pi_P,K_n^{\otimes2})
&\le\sum_{kl}p_kp_l t_{kl}(\pi_P)\\
&\le\sum_{kl}p_kp_l
[f_k(\pi_{Q_1^{kl}})+f_l(\pi_{Q_2^{kl}})+h_{kl}(P)].
\end{aligned}
\tag{30}
\]

Apply (29) to each of the two score terms. The first penalty averages
to `L_n E_(K,J)|K-J|`; the second has the same value. The two `2H_n`
costs add to `4H_n`. Finally each weighted average of the actual
candidate scores is at most its finite maximum (26). This proves
(27), and (5) proves (28). QED.

If a finite numerical procedure selects the candidates with a score
tolerance `epsilon_i`, add `epsilon_1+epsilon_2` to the final right
side. There is no claim that this finite comparison is efficient in
physical block length: the theorem controls the rate error, not the
runtime of exact entropy evaluation.

### Exact optimization-regret corollary

Set

\[
b_{n,k}=\max_Q f_k(\pi_Q),\qquad
\bar b_n=\max_Q\sum_kp_kf_k(\pi_Q).
\]

Then the order-of-optimization gap satisfies

\[
\boxed{
0\le\sum_kp_kb_{n,k}-\bar b_n\le L_n\nu_n,
}
\tag{31}
\]

and therefore

\[
\boxed{
0\le\sum_kp_kb_{n,k}-b_n\le L_n\nu_n+2H_n.
}
\tag{32}
\]

Proof of the nontrivial side: for an optimizer `Q_k` of branch `k`,
equation (17) gives

\[
\sum_jp_jf_j(\pi_{Q_k})\ge b_{n,k}-L_n\mathbb E_J|k-J|.
\]

Average over `k`; the weighted average of the left sides is at most
`bar b_n`. This proves (31). Equation (9), maximized over `Q`, yields
`b_n<=bar b_n<=b_n+2H_n`, proving (32).

Consequently a legitimate microcanonical inequality

\[
t_{kl}(\pi_P)\le b_{n,k}+b_{n,l}+h_{kl}(P)
\tag{33}
\]

would imply the original all-code target with remainder
`sum p_kp_l h_kl+e_stitch`. Equation (33) alone is an existence
statement; theorem (27) is the stronger constructive version when
the comparison projectors themselves have been supplied.

## 6. Why the entropy of the type flag alone is insufficient

The control in Sections 3–5 uses actual neighboring-shell geometry.
It cannot be replaced by the generic assertion that an optimization
regret is at most `O(H(type))`.

For a strict model counterexample, take input `A_1A_2`, each of
dimension `d>=2`, and channels `K_0=Tr_(A2)`, `K_1=Tr_(A1)` (identify
their output spaces). For every state `rho_12`, their genuine
complements give

\[
f_0(\rho)=2S(\rho_1)-2S(\rho_2)-S(\rho_{12}),
\]
\[
f_1(\rho)=2S(\rho_2)-2S(\rho_1)-S(\rho_{12}).
\tag{34}
\]

Hence `(f_0+f_1)/2=-S(rho_12)<=0`, with maximum zero at any pure
input. On the other hand, Araki–Lieb gives

\[
f_0\le S(\rho_1)-S(\rho_2)\le\log_2d,
\]

and the upper bound is achieved by `I_(A1)/d tensor |0><0|_(A2)`,
a legal flat code. The other branch has the analogous optimum.
Thus with a fair two-valued type,

\[
\boxed{
\frac12\max_Qf_0(\pi_Q)+\frac12\max_Qf_1(\pi_Q)
-\max_Q\frac{f_0(\pi_Q)+f_1(\pi_Q)}2
=\log_2d,
}
\tag{35}
\]

while `H(type)=1`. The regret is extensive in the logical input size.
This is **not** a counterexample for the actual Pauli shells. It
identifies exactly the extra ingredient supplied by the coupling.

## 7. Explicit Dini budget after the honest fusion shifts

The canonical reduction remainder (22) is `O(sqrt(n) log n)`.
It is larger than the originally proposed `O(sqrt(n log n))` but is
still Dini-summable and therefore sufficient for effective
regularization under the Round 7 shifted theorem.
Thus even a zero central-shell defect, combined only with this transfer,
would not by itself prove the original **specific square-root-log H**;
it would prove the broader Dini-remainder converse sufficient for the
finite-window goal. In this note, “original target” refers to that
Round 8 explicitly broadened comparison target, not to an assertion
that the sharper remainder scale has been preserved.

For completeness, the additional geometric-tail budget can be written
in closed form. Let `gamma=4/3`, `x=2N`,

\[
r=\gamma^{-1/2},\quad s=\gamma^{-1}=3/4,\quad
A=\log_2(3x),\quad B=\log_2(x+1),\quad c=\log_2\gamma.
\]

The central-shell transfer plus the inherited spectral-normal-form
penalty is bounded by

\[
h_{\rm can}(t)
=\frac{16}{5}\sqrt t\log_2(3t)
 +4\log_2(3t)+6\log_2(t+1).
\tag{36}
\]

For `t=x gamma^j`, use `log_2(t+1)<=B+jc`. The sum of the normalized
transfer costs obeys

\[
\boxed{
\begin{aligned}
\sum_{j\ge0}\frac{h_{\rm can}(x\gamma^j)}{x\gamma^j}
\le{}&\frac{16}{5\sqrt x}
\left[\frac A{1-r}+\frac{cr}{(1-r)^2}\right]\\
&+\frac1x
\left[\frac{4A+6B}{1-s}
+\frac{10cs}{(1-s)^2}\right].
\end{aligned}}
\tag{37}
\]

This follows only from `sum z^j=1/(1-z)` and
`sum j z^j=z/(1-z)^2`. The normalized envelope is decreasing for
all sufficiently large computable `t`; for the square-root part,
`d[ln(3t)/sqrt t]/dt<0` when `ln(3t)>2`, in particular at every
Round 7 window `N>=4096`. The unnormalized envelope is increasing.
Thus it meets the monotonicity assumptions of the shifted Dini
theorem. Its universal fusion cost is still added separately as in
Round 7. No same-length recursion or unproved Lipschitz estimate for
`a_(n+2)-a_n` is assumed.

For the sharper stitching envelope (28), replace the square-root
coefficient `16/5` in (37) by `8sqrt(2)/5`, omit `4A` from the
second line, and replace `10c` by `6c`. This includes the same
`2log(t+1)` spectral-normal-form budget.

## 8. What remains and how this interfaces with the witness route

The main unresolved statement can now be posed either on the central
shell as (23), or as a family of branch inequalities (25) with an
effectively summable averaged remainder. Both are sufficient for the
actual original target; the rate cost of passing back to the physical
binomial channel is explicitly controlled above.

An equivalent conditional branch witness goal is

\[
2\mathcal W_{kl,P}(H_{kl,P})
+f_k(\pi_{Q_1^{kl}})+f_l(\pi_{Q_2^{kl}})
\ge\log_2\operatorname{rank}P-h_{kl}(P).
\tag{38}
\]

Since each variational witness is at most the genuine branch leakage,
(38) implies (25), then (27). All witnesses and all comparison
projectors must still come from the same original joint code `P`.
No theorem here supplies the missing inequality (38).

The positive new information is that the binomial fluctuation of the
actual Pauli weight, and the consequent type-dependent local-code
selection, **need not be the final bottleneck**. Uniform coupling
turns both costs into an explicit Dini-summable term. The hard part
left inside a single shell is the full exponentially large code-Gram
relative spectrum and its comparison with legal local codes.

