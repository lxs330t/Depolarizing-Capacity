# Sharp Pauli-shell transport: square-root transfer and constructive local comparison

Date: 2026-10-19. This is the **final, stronger C-route theorem**;
it supersedes the weaker `O(sqrt(n)log n)` transfer in
`CANONICAL_MICROCANONICAL_AND_LOCAL_STITCHING.md`.

**Proved:** exact asymmetric shell transport; reference-uniform
canonical–central-shell comparison; finite-list stitching of type-dependent
local comparison codes; explicit `O(sqrt n)+O(log n)` error envelopes.

**Not proved:** the remaining central-shell all-code inequality; H;
the exact capacity. No numerical endpoint is improved.

All logarithms are base two. Set `q=1/5` and

\[
\mathscr P_{n,k}=\{P\in\{I,X,Y,Z\}^{\otimes n}:|P|=k\},
\quad m_{n,k}=\binom nk3^k,
\quad p_k=\binom nkq^k(1-q)^{n-k}.
\]
\[
\mathcal E_{n,k}(X)=\frac1{m_{n,k}}\sum_{P\in\mathscr P_{n,k}}PXP^\dagger,
\qquad \mathcal N^{\otimes n}=\sum_kp_k\mathcal E_{n,k}.
\tag{1}
\]

Compose either channel with the same complete singlet embedding `V_n`
to obtain `K_(n,k)` and `K_n`. For any input and genuine channel
complement, write

\[
f_k(\rho)=T_2(\rho,K_{n,k})=2I_c(\rho,K_{n,k})-S(\rho),
\quad f(\rho)=T_2(\rho,K_n).
\tag{2}
\]

The proofs remain valid for any input subspace, not just a singlet;
the important new ingredient is the **actual uniform Pauli-shell
geometry**, not a restriction on the code.

## 1. General classical-flag identity

For `K=sum_t p_tK_t`, any purification `psi_RA` gives a cq extension

\[
\xi_{TRB}=\sum_tp_t|t\rangle\langle t|\otimes
(\mathrm{id}\otimes K_t)\psi.
\]

Conditional entropy directly gives

\[
I_c(\rho,K)=\sum_tp_tI_c(\rho,K_t)-I(R:T|B)_\xi,
\quad0\le I(R:T|B)\le H(T).
\tag{3}
\]

The upper bound follows from classical `T`:
`I(R:T|B)=S(T|B)-S(T|RB)<=H(T)` and
`S(T|RB)>=0`. Therefore

\[
\boxed{0\le\sum_tp_tT_2(\rho,K_t)-T_2(\rho,K)\le2H(p).}
\tag{4}
\]

The reference is fixed throughout. Flags are used for a comparison
identity, not supplied to the physical encoder.

## 2. Sharp adjacent-shell theorem

Fix `0<=k<n`. Choose a uniform weight-`k` word `P`, choose an identity
position `i` uniformly among its `n-k` identity positions, choose
`a` uniformly from `{X,Y,Z}`, and put `T=(i,a)`, `P'=a_iP`.
Then

\[
\Pr(P,T=(i,a))=
\frac{\mathbf1\{P_i=I\}}{m_{n,k}3(n-k)}.
\tag{5}
\]

Every weight-`k+1` word `P'` has exactly `k+1` predecessors. Thus
`P'` is uniform on `mathscr P_(n,k+1)`, `T` is uniform on `3n`
values, and the exact conditional entropies are

\[
H(T)=\log(3n),\quad H(T|P)=\log[3(n-k)],
\quad H(T|P')=\log(k+1).
\tag{6}
\]

In particular,

\[
I(T:P)=\log\frac n{n-k},\qquad
I(T:P')=\log\frac{3n}{k+1}.
\tag{7}
\]

For a fixed arbitrary input purification, let `xi^-_(TRB)` be the
state produced by `P` and `xi^+_(TRB)` the state produced by `P'`,
keeping `T`. The two cq states are related by the controlled output
unitary `sum_(i,a)|i,a><i,a| tensor a_i`. Hence

\[
S(R|BT)_{\xi^-}=S(R|BT)_{\xi^+}.
\tag{8}
\]

Put `C_-=I(R:T|B)_(xi^-)`, `C_+=I(R:T|B)_(xi^+)`. The first state
has an exact cq Markov extension `T-P-RB`: given `P`, the output
`(id tensor P)psi(id tensor P^dag)` no longer depends on which zero
position was selected. Likewise the second has `T-P'-RB`, because
given `P'` all its predecessors yield the identical output state.
Data processing and nonnegativity of mutual information imply

\[
\begin{aligned}
0\le C_-
&=I(T:RB)_{\xi^-}-I(T:B)_{\xi^-}
\le I(T:P)=\log\frac n{n-k},\\
0\le C_+
&=I(T:RB)_{\xi^+}-I(T:B)_{\xi^+}
\le I(T:P')=\log\frac{3n}{k+1}.
\end{aligned}
\tag{9}
\]

Subtracting the conditional-entropy identities in (8) gives

\[
I_c(\rho,K_{n,k+1})-I_c(\rho,K_{n,k})=C_--C_+.
\]

We have proved the sharp asymmetric transport bound

\[
\boxed{
-2\log\frac{3n}{k+1}
\le f_{k+1}(\rho)-f_k(\rho)
\le2\log\frac n{n-k}.
}
\tag{10}
\]

It is uniform in input rank, all code geometry, reference dimension,
and minimum eigenvalue. The earlier `2log(3n)` bound discarded the
predecessor multiplicities in (6). Keeping them is exactly what turns
the central slope into a constant.

Every step remains true when another correlated logical block is sent
through an arbitrary fixed channel. Keep that channel's Bob output in
`B` in (8)–(9). The classical Markov extensions still hold, since the
other channel does not depend on `T` beyond `P` or `P'`.

### Direct nonadjacent transport

For completeness, root supplied a direct version. Let `k<=l`, `d=l-k`.
Choose uniform `P` of weight `k`, add a uniform weight-`d` word `T`
on its identity positions, and set `P'=TP`. Then `P'` is uniform
weight `l`; `T` is uniform among `binom(n,d)3^d` words;
`H(T|P)=log[binom(n-k,d)3^d]`; and
`H(T|P')=log binom(l,d)`. The same Markov proof gives

\[
\boxed{
-2\log\frac{\binom nd3^d}{\binom ld}
\le f_l(\rho)-f_k(\rho)
\le2\log\frac{\binom nd}{\binom{n-k}d}.
}
\tag{11}
\]

At `d=0` both bounds are zero. These formulas involve no asymptotics.

## 3. Uniform square-root transport under the actual binomial law

Set

\[
k_0=\lfloor n/5+1/2\rfloor,
\quad H_n=H(\operatorname{Bin}(n,1/5)),
\]
\[
\mathcal I_n=\{k\in\mathbb Z:\lceil n/10\rceil\le k\le\lfloor n/2\rfloor\}.
\]

For `n>=10`, `k0` lies in `I_n`. If `k,l` lie in this interval, every
adjacent step in (10) has

\[
2\max\left\{\log\frac{3n}{j+1},\log\frac n{n-j}\right\}
\le2\log30<10.
\]

Thus

\[
|f_k(\rho)-f_l(\rho)|\le10|k-l|\quad(k,l\in\mathcal I_n).
\tag{12}
\]

For all `k,l`, the score identity `T2=S-2I(R:E)` and
`0<=I(R:E)<=2S` give the global bound

\[
|f_k(\rho)-f_l(\rho)|\le4S(\rho)\le4n.
\tag{13}
\]

The same `4n` bound holds when varying the channel on one block of
an arbitrary correlated two-block input, despite the whole input
entropy being as large as `2n`. To see this, denote the other Bob
output by `B_other`. The coherent information is

\[
I_c(R\rangle B_iB_{\rm other})
=-S(R|B_{\rm other})+I(R:B_i|B_{\rm other}).
\]

The first term is unchanged by a trace-preserving channel on input block `i`; the second belongs to `[0,2log dim B_i]=[0,2n]`.
Therefore any two such channel choices change `Ic` by at most `2n`
and `T2` by at most `4n`. This local-dimension estimate is needed for
the stated joint constants.

Let `K,J` be independent `Bin(n,1/5)`. Cauchy–Schwarz gives

\[
\mu_n:=\mathbb E|K-k_0|\le\frac25\sqrt n+\frac12,
\qquad \nu_n:=\mathbb E|K-J|\le\frac{2\sqrt2}{5}\sqrt n.
\tag{14}
\]

Hoeffding's elementary Chernoff bound gives

\[
\Pr(K\notin\mathcal I_n)
\le t_n:=e^{-n/50}+e^{-9n/50}.
\tag{15}
\]

Indeed, the lower event implies `K<n/10`, a deviation greater than
`n/10` from the mean; the upper implies `K>n/2`, a deviation greater
than `3n/10`. The integer rounding makes these implications exact.
A proof of the Hoeffding bound is included in the A-route note and
uses `g''(s)=Var_s(X)<=1/4` for a Bernoulli variable.

Define explicit, conservative envelopes

\[
u_n=
\begin{cases}
4n,&n<10,\\
4\sqrt n+5+4nt_n,&n\ge10,
\end{cases}
\quad
v_n=
\begin{cases}
4n,&n<10,\\
4\sqrt2\sqrt n+8nt_n,&n\ge10.
\end{cases}
\tag{16}
\]

Combining (12) on the central event with (13) outside gives, for every
input,

\[
\boxed{\sum_kp_k|f_k(\rho)-f_{k_0}(\rho)|\le u_n.}
\tag{17}
\]

More strongly, because the bound is uniform over the input, for any
family of input states `rho_(kl)` depending arbitrarily on both types,

\[
\boxed{
\sum_{klj}p_kp_lp_j
|f_k(\rho_{kl})-f_j(\rho_{kl})|\le v_n.
}
\tag{18}
\]

For (18), both `K,J` are central except on a set of probability at
most `2t_n`; use `10 × nu_n` (the iid pair-distance quantity from (14)) on the central event and `4n` on its
complement. No independence of `rho_(kl)` from either type is used.

### Simple all-n constants

For `a>0`, maximization over positive real `x` gives

\[
\max_x\sqrt x\,e^{-ax}=\frac1{\sqrt{2ae}}.
\]

Since `e>1+1+1/2+1/6=8/3>64/25`, we obtain

\[
4nt_n<\frac{50}{3}\sqrt n,\qquad
8nt_n<\frac{100}{3}\sqrt n.
\tag{19}
\]

For `n>=10`, `5<=2sqrt n` and `4sqrt2<6`. Equations (16)–(19)
therefore yield `u_n<24sqrt n` and `v_n<40sqrt n`. For `n<10`,
`4n<=12sqrt n`. Thus, for **all** positive integers,

\[
\boxed{u_n\le24\sqrt n,\qquad v_n\le40\sqrt n.}
\tag{20}
\]

## 4. Central-shell equivalence with the original H scale preserved

Equation (4), (17), and `H_n<=log(n+1)` give

\[
\boxed{
-(u_n+2H_n)\le f(\rho)-f_{k_0}(\rho)\le u_n.
}
\tag{21}
\]

For arbitrary two-block inputs, use the pair of mixture flags, apply
the one-coordinate version of (17) twice, and obtain

\[
\boxed{
-(2u_n+4H_n)
\le T_2(\rho,K_n^{\otimes2})
-T_2(\rho,K_{n,k_0}^{\otimes2})\le2u_n.
}
\tag{22}
\]

Let `b_n,tilde b_n` be the actual local and joint flat-code optima,
and `b_n^0,tilde b_n^0` the corresponding central-shell optima.
Define `F_n=tilde b_n-2b_n`, `F_n^0=tilde b_n^0-2b_n^0`.
The appropriate one-sided maxima of (21)–(22) give

\[
\boxed{
|F_n-F_n^0|\le e_{\rm can}^{\sharp}(n)
:=4u_n+4H_n
\le96\sqrt n+4\log_2(n+1).
}
\tag{23}
\]

Since `log2(n+1)<=n` and `log2(n+1)>=1`,

\[
\boxed{e_{\rm can}^{\sharp}(n)\le100\sqrt{n\log_2(n+1)}.}
\tag{24}
\]

Thus the existence of an explicit square-root-log H constant for
actual `F_n` is equivalent to its existence for the **one fixed
central-weight channel** `K_(n,k0)`, with constant increased by at
most 100 in either direction. The inherited mixed-to-flat error must
still be added when passing to `G_n`.

The constructive statement preserves exactly the two code projectors:
if for every joint `P` one constructs local flat `Q1(P),Q2(P)` with

\[
T_2(\pi_P,K_{n,k_0}^{\otimes2})
\le\sum_{i=1}^2T_2(\pi_{Q_i(P)},K_{n,k_0})+h_0(n),
\tag{25}
\]

then

\[
\boxed{
T_2(\pi_P,K_n^{\otimes2})
\le\sum_{i=1}^2T_2(\pi_{Q_i(P)},K_n)
+h_0(n)+e_{\rm can}^{\sharp}(n).
}
\tag{26}
\]

The reverse implication has the same error. It follows directly by
inserting (21) and (22), not by independently reoptimizing unknown
local states.

## 5. Type-dependent comparison codes: finite-list selection with square-root cost

Suppose that for every joint type pair `(k,l)` and the **same joint
code projector** `P`, a construction yields legal local flat
projectors `Q_1^(kl),Q_2^(kl)` and

\[
T_2(\pi_P,K_{n,k}\otimes K_{n,l})
\le f_k(\pi_{Q_1^{kl}})+f_l(\pi_{Q_2^{kl}})+h_{kl}(P).
\tag{27}
\]

For `i=1,2`, select

\[
Q_i^*\in\operatorname*{argmax}_{k,l}
T_2(\pi_{Q_i^{kl}},K_n).
\tag{28}
\]

Only the finite explicitly generated list of `(n+1)^2` local codes
is compared. There is no oracle for the global local optimum.

For every fixed state and every `k`, the flag identity gives

\[
f_k(\rho)\le f(\rho)+2H_n
+\sum_jp_j|f_k(\rho)-f_j(\rho)|.
\tag{29}
\]

Apply this separately to the two already generated state families in
(27), then average over `(k,l)`. Equation (18) bounds each averaged
variation by `v_n`. The actual joint score is at most the average
type score by (4). Each average of actual local candidate scores is
at most its finite maximum (28). Therefore

\[
\boxed{
T_2(\pi_P,K_n^{\otimes2})
\le\sum_{i=1}^2T_2(\pi_{Q_i^*},K_n)
+\sum_{kl}p_kp_lh_{kl}(P)+e_{\rm stitch}^{\sharp}(n),
}
\tag{30}
\]

where

\[
\boxed{
e_{\rm stitch}^{\sharp}(n)=2v_n+4H_n
\le80\sqrt n+4\log_2(n+1)
\le84\sqrt{n\log_2(n+1)}.
}
\tag{31}
\]

This controls precisely the loophole of picking an encoder after
learning the unknown type. The final chosen code is a fixed legal
local code selected by its **actual canonical score**, not a
type-informed physical protocol. Approximate finite selections with
tolerances `epsilon_1,epsilon_2` add only their sum to (30).

### Optimization-order corollary

Let `b_(n,k)=max_Q f_k(pi_Q)` and
`bar b_n=max_Q sum p_k f_k(pi_Q)`. Then

\[
\boxed{
0\le\sum_kp_kb_{n,k}-\bar b_n\le v_n,
\qquad
0\le\sum_kp_kb_{n,k}-b_n\le v_n+2H_n.
}
\tag{32}
\]

Choose branch optimizers `Q_k`. Uniformity of (18) gives
`sum_(k,j)p_kp_j[f_k(pi_Qk)-f_j(pi_Qk)]<=v_n`.
The average over `k` of `sum_jp_j f_j(pi_Qk)` is at most `bar b_n`.
This proves the first bound; (4) implies
`b_n<=bar b_n<=b_n+2H_n`, proving the second. Unlike (30), (32)
is an optimum comparison, not a supplied algorithm for finding the
optimizers.

## 6. Explicit accumulation budget

The sharp transfer already fits the original H scale. For a direct
geometric Dini envelope, let `gamma=4/3`, `x=2N`,
`r=gamma^(-1/2)`, `s=gamma^(-1)`, `B=log2(x+1)`,
`c=log2 gamma`. Adding the inherited `2log2(n+1)` mixed-to-flat
normal-form penalty to (23) gives

\[
h_{\rm trans}(t)=96\sqrt t+6\log_2(t+1).
\]

Its normalized geometric tail is bounded explicitly by

\[
\boxed{
\sum_{j\ge0}\frac{h_{\rm trans}(x\gamma^j)}{x\gamma^j}
\le\frac{96}{\sqrt x(1-r)}
+\frac6x\left[\frac B{1-s}+\frac{cs}{(1-s)^2}\right].
}
\tag{33}
\]

The sharper stitching route replaces 96 by 80. This is added to the
universal fusion remainder and any proved central/type branch
remainder. Both `sqrt t` and `log(t+1)` are increasing, while their
ratios to `t` decrease at the window scales. Thus the honest shifted
Round 7 theorem applies without an unproved same-length recursion.

## 7. Remaining all-code problem and limitations

The now sufficient central problem is exactly (25), or equivalently

\[
I(R:E_0F_0)_{\pi_P}
\ge\frac{\log_2\operatorname{rank}P-2b_n^0-h_0(n)}2,
\tag{34}
\]

with actual exactly-weighted Pauli Kraus operators. It remains open.
The reduction proves that binomial Pauli-weight fluctuations and
type-dependent local-code selection impose only an explicit
square-root transfer cost. It does **not** prove their within-shell
coherent Gram geometry constrains leakage sufficiently.

The shell environment has exponentially many Kraus labels and
nontrivial code-dependent coherences. Our theorem does not erase
them, assert Gaussian approximation of the channel, assume a
stabilizer code, or replace the complete singlet by a tensor power
of a smaller singlet sector.

Primary antecedents and their applicability limits are in
`PRIMARY_LITERATURE_AND_SCOPE.md`. The classical flag identity,
entropy chain rule and information data processing are established
tools. No published novelty-priority claim is made for the present
derived transport and optimization corollaries.

