# Round 4 theorem: a binomial leakage barrier for every finite block

All logarithms are base two. This document concerns the physical qubit
depolarizing channel

\[
N(\rho)=\eta\rho+t\operatorname{Tr}(\rho)I/2,
\qquad \eta=11/15,\quad t=4/15.
\]

The total Pauli-error probability is \(q=1/5\). In particular \(t\)
is the replacement weight, not the total Pauli-error probability.
For an arbitrary mixed \(n\)-qubit input \(\rho\), let

\[
\delta_n(\rho)=S(\rho)-I_c(\rho,N^{\otimes n})
=I(R:E^n),
\qquad T_{n,\lambda}=S(\rho)-\lambda\delta_n(\rho),
\]

where \(R\) purifies the full input and \(\lambda\ge1\) is fixed.
The statements below hold for every physical input, hence also for every
singlet multiplicity input. No optimization, symmetry assumption, or
restriction to an input ensemble is used in the leakage bound.

## 1. The universal finite-block lower bound

For \(0<t<1/2\), define

\[
\ell_n(t)=2\Pr\{K>n/2\}+\Pr\{K=n/2\},
\qquad K\sim\operatorname{Bin}(n,t).
\tag{1}
\]

The equality event has probability zero when \(n\) is odd. Then

\[
\boxed{\delta_n(\rho)\ge\ell_n(t)S(\rho).}
\tag{2}
\]

This is substantially stronger than retaining only the all-replacement
event, which gives \(\delta_n\ge2t^nS(\rho)\).

### Proof: the actual environment can reveal a random erased subset

Choose a Stinespring representation of one use with an environment

\[
E'=\mathbb C|0\rangle\oplus
\bigl(\mathbb C|1\rangle\otimes E_1\otimes E_2\bigr)
\]

and isometry

\[
V|\psi\rangle
=\sqrt{1-t}\,|\psi\rangle_B|0\rangle
+\sqrt t\,|\Phi_2\rangle_{BE_1}|\psi\rangle_{E_2}|1\rangle.
\tag{3}
\]

Tracing the environment gives exactly \((1-t)\operatorname{id}+tR\).
Although this is a nonminimal dilation, it differs from the minimal
environment only by a fixed isometry. Its mutual information with \(R\)
is therefore the same as that of the physical complementary channel.

The environment measures the orthogonal direct-sum flags. For \(n\)
uses it obtains a subset \(S\subseteq[n]\), with input-independent
probability

\[
w_S=t^{|S|}(1-t)^{n-|S|}.
\]

Conditioned on \(S\), it can discard the ancillary \(E_1\) factors
and retain the exact original input systems \(A_S\). The joint state
with the reference is the original marginal \(\rho_{RA_S}\). Data
processing consequently gives

\[
\delta_n(\rho)\ge
\sum_{S\subseteq[n]}w_S I(R:A_S).
\tag{4}
\]

This measurement only gives a lower bound on the information in the
actual environment; coherence between the replacement flags can contain
additional information.

Equivalently, \(N\) is a receiver postprocessing of the qubit erasure
channel of erasure probability \(t\): replace its erasure flag by
\(I/2\). Coherent-information data processing then gives the same
inequality (4), whose right side is exactly the erasure environment's
leakage for this input. This is an alternative check on the direction
of the Stinespring inequality.

Because \(RA_{[n]}\) is pure,

\[
I(R:A_S)+I(R:A_{S^c})=2S(R)=2S(\rho).
\tag{5}
\]

Pair \(S\) with \(S^c\). Nonnegativity of the two mutual informations
implies

\[
w_S I(R:A_S)+w_{S^c}I(R:A_{S^c})
\ge 2\min\{w_S,w_{S^c}\}S(\rho).
\tag{6}
\]

For \(t<1/2\), the smaller weight is that of the larger subset. Summing
one representative from each complementary pair gives exactly the
coefficient in (1), including one half of the tied middle-layer subsets
before multiplication by two. This proves (2).

### Optional entropy-dependent refinement

Keeping the complementary-pair remainder gives the exact identity

\[
\sum_Sw_S I(R:A_S)
=\ell_n(t)s+
\sum_{|S|<n/2}(w_S-w_{S^c})I(R:A_S),\qquad s=S(\rho).
\tag{6a}
\]

For each \(k\le n/2\), the average over all \(k\)-subsets obeys

\[
\frac1{\binom nk}\sum_{|S|=k}I(R:A_S)
\ge(s-n+2k)_+.
\tag{6b}
\]

To prove this, partition the inputs into disjoint sets \(X,Y,Z\),
with \(|X|=|Y|=k\), \(|Z|=n-2k\). Purity and subadditivity give

\[
\begin{aligned}
I(R:X)+I(R:Y)
&=2s+S(X)+S(Y)-S(YZ)-S(XZ)\\
&\ge2s-2S(Z)\ge2(s-n+2k).
\end{aligned}
\]

Average over such partitions and use nonnegativity. Combining with
(6a) yields the explicit piecewise-linear refinement

\[
\boxed{\delta_n(\rho)\ge G_n(s):=
\ell_n(t)s+\sum_{k<n/2}\binom nk
\big[t^k(1-t)^{n-k}-t^{n-k}(1-t)^k\big](s-n+2k)_+.}
\tag{6c}
\]

Consequently \(\max T_{n,\lambda}\le
\max_{0\le s\le n}[s-\lambda G_n(s)]\); the latter is a maximum
over finitely many linear pieces with rational breakpoints for rational
\(t,\lambda\). Singlet inputs may use the smaller entropy range
\(0\le s\le\log\operatorname{Cat}_{n/2}\).
For even \(n\), (6c) reduces to (2) when \(s\le2\).
Its asymptotic rate bound comes only from a heralded erasure comparison
and is weaker than the existing depolarizing-specific converse. This
is an exact entropy/leakage structure, not a new numerical capacity
improvement.

## 2. Exact recurrence and nonasymptotic bounds

Write \(n=2m\), \(u=t(1-t)\), and

\[
b_m(t)=\binom{2m}{m}u^m.
\]

The binomial-majority identity gives

\[
\ell_{2m}(t)=\ell_{2m-1}(t),\qquad \ell_2(t)=2t,
\tag{7}
\]

and

\[
\boxed{\ell_{2m+2}(t)=\ell_{2m}(t)
-(1-2t)\binom{2m}{m}[t(1-t)]^m.}
\tag{8}
\]

For completeness, let \(P_r\) be the probability that a binomial sample
of odd size \(r\) has a strict majority of successes. Adding two trials
changes the majority only from the two central configurations. This gives

\[
P_{2m+1}-P_{2m-1}
=(2t-1)\binom{2m-1}{m-1}[t(1-t)]^m.
\]

Since \(\ell_{2m}=2P_{2m-1}\) and
\(2\binom{2m-1}{m-1}=\binom{2m}{m}\), (8) follows. The even/odd
identity follows by conditioning the final trial in the tied even sample.
In particular \(\ell_{2m}\) is strictly decreasing when \(0<t<1/2\).

There are elementary exact bounds

\[
\boxed{b_m(t)\le\ell_{2m}(t)\le
\frac{b_m(t)}{1-2t}.}
\tag{9}
\]

The first bound keeps the middle binomial layer. For the second, the ratio
of the probability of layer \(m+r\) to layer \(m\) is at most
\([t/(1-t)]^r\). Summing this geometric series, with doubled strict
tail and a single middle layer, gives

\[
1+2\sum_{r\ge1}[t/(1-t)]^r=1/(1-2t).
\]

Let \(\gamma=2\sqrt{t(1-t)}\). The elementary central-binomial bounds

\[
\frac{4^m}{2\sqrt m}\le\binom{2m}{m}
\le\frac{4^m}{\sqrt{3m+1}},\qquad m\ge1,
\]

combined with (9), give the fully explicit bounds

\[
\boxed{\frac{\gamma^{2m}}{2\sqrt m}
\le\ell_{2m}(t)
\le\frac{\gamma^{2m}}{(1-2t)\sqrt{3m+1}}.}
\tag{10}
\]

The central-binomial inequalities follow by induction: the ratio of
\(\binom{2m}{m}/4^m\) at \(m+1\) and \(m\) is
\((2m+1)/(2m+2)\), which lies between
\(\sqrt{m/(m+1)}\) and \(\sqrt{(3m+1)/(3m+4)}\).

Dominated convergence applied to the same tail ratios and Stirling's
formula also gives the sharper asymptotic

\[
\ell_{2m}(t)\sim
\frac{[4t(1-t)]^m}{(1-2t)\sqrt{\pi m}}.
\tag{11}
\]

For the channel of interest,

\[
\gamma=4\sqrt{11}/15=0.8844332774\ldots,
\quad \alpha=-\log_2\gamma=0.1771747863\ldots.
\tag{12}
\]

Thus the leakage coefficient decays as \(\gamma^n/\sqrt n\), rather
than the much smaller \((4/15)^n\) in the earlier all-replacement bound.

## 3. Exact zero regions for the tilted objective

Equation (2) implies the pointwise bound

\[
\boxed{T_{n,\lambda}(\rho)
\le[1-\lambda\ell_n(t)]S(\rho).}
\tag{13}
\]

Consequently, if \(\lambda\ell_n(t)\ge1\), then

\[
\max_{\rho\in\mathscr D((\mathbb C^2)^{\otimes n})}
T_{n,\lambda}(\rho)=0.
\tag{14}
\]

Pure inputs achieve zero. For even \(n\) pure singlets exist, so the
singlet maximum \(a_{n,\lambda}\) is exactly zero as well. If the
inequality is strict, every mixed input has strictly negative objective.
This is an exact finite-block certificate, not a numerical maximum.

At \(t=4/15\), the coefficient is the rational number

\[
\ell_n=
\frac{\displaystyle
2\sum_{k>n/2}\binom nk4^k11^{n-k}
+\mathbf1_{2\mid n}\binom n{n/2}44^{n/2}}
{15^n}.
\tag{15}
\]

Examples of exact thresholds are

| \(n\) | \(\ell_n\) | sufficient and exact barrier threshold \(1/\ell_n\) |
|---:|---:|---:|
| 2 | \(8/15\) | \(15/8=1.875\) |
| 4 | \(1184/3375\) | \(3375/1184=2.8505067\ldots\) |
| 6 | \(61696/253125\) | \(253125/61696=4.1027781\ldots\) |
| 8 | \(5943808/34171875\) | \(34171875/5943808=5.7491552\ldots\) |

“Exact barrier threshold” refers to this proven inequality, not the actual
activation threshold of the optimized objective, which may be larger.
For instance

\[
T_{4,3}(\rho)\le-\frac{59}{1125}S(\rho),
\qquad a_{4,3}=0.
\tag{16}
\]

At \(n=750\), \(\ell_n=6.19460757\ldots\times10^{-42}\), so
the proven zero region starts at
\(\lambda\ge1.61430726\ldots\times10^{41}\). Decimal values are
illustrative; `leakage_barrier_certificate.json` retains the exact rational
numbers.

### Converting an existing coherent-information certificate

There is a useful finite-block consequence even below the zero threshold.
For any input family with \(\max I_c\le B_n\), \(B_n\ge0\),

\[
\boxed{\max T_{n,\lambda}\le
\frac{(1-\lambda\ell_n)_+}{1-\ell_n}B_n.}
\tag{16a}
\]

Indeed (2) gives \(I_c\le(1-\ell_n)S\). If \(I_c\ge0\),

\[
T=\lambda I_c-(\lambda-1)S
\le\frac{1-\lambda\ell_n}{1-\ell_n}I_c.
\]

When the coefficient is nonnegative, apply \(I_c\le B_n\);
when it is negative, use \(T\le0\). Inputs with \(I_c<0\)
already have \(T\le I_c<0\). For example, the previously certified
all-block coherent-information bound \(I_c<nU\), with the safe rational
\(U=9719/100000\), implies

\[
a_{4,2}\le4U\frac{1007}{2191}.
\]

This finite-block improvement tends back to the same asymptotic upper
bound \(U\), because \(\ell_n\to0\); it is not an improved capacity
converse.

None of these statements upper-bounds \(Q(N)\) by zero. For each fixed
finite \(\lambda\), the known regularized equality remains
\(\lim a_{n,\lambda}/n=Q(N)>0\). The order of limits matters.

The leakage \(\delta_n\) is a mutual information, not a decoding error
probability, trace distance, or infidelity. The theorem does not convert
its lower bound into an error probability without an additional theorem.

## 4. Consequence for the proposed dyadic convergence theorem M

Suppose a fixed-\(\lambda\) theorem were proved with

\[
a_{2n,\lambda}\le2a_{n,\lambda}
+C_\lambda\log_2(n+1)\quad\text{for every even }n,
\tag{M}
\]

and with \(C_\lambda\) explicit independently of the unknown capacity.
Iterating and taking the dyadic limit gives

\[
\frac{a_{n,\lambda}}n\le Q(N)\le
\frac{a_{n,\lambda}}n+
\frac{C_\lambda[\log_2(n+1)+1]}n.
\tag{17}
\]

Indeed the error series is

\[
\frac{C_\lambda}{2n}\sum_{j\ge0}
2^{-j}\log_2(2^jn+1)
\le\frac{C_\lambda[\log_2(n+1)+1]}n.
\]

No missing passage from dyadic to arbitrary block lengths occurs:
superadditivity already ensures convergence of \(a_{n,\lambda}/n\)
along every even sequence, including the dyadic subsequence.

If \(\lambda\ell_n\ge1\), equation (17) would force

\[
\boxed{C_\lambda\ge
\frac{Q(N)n}{\log_2(n+1)+1}.}
\tag{18}
\]

Let \(n_0(\lambda)\) be the largest even \(n\) with
\(\lambda\ell_n\ge1\). Equations (10) or (11) imply

\[
n_0(\lambda)\sim\frac{\log_2\lambda}{\alpha},
\quad \alpha=-\log_2\gamma.
\]

Thus any family of constants satisfying (M) necessarily obeys

\[
\boxed{\liminf_{\lambda\to\infty}
\frac{C_\lambda\log_2\log_2\lambda}{\log_2\lambda}
\ge\frac{Q(N)}\alpha>0.}
\tag{19}
\]

In particular, \(C_\lambda\) cannot be bounded uniformly in
\(\lambda\). This does not refute (M) at any fixed \(\lambda\), such
as \(\lambda=2\); it is a necessary dependence of a successful theorem's
constants. The rigorous previously certified positive lower bound on
\(Q(N)\) may replace \(Q(N)\) on the right if a fully explicit, although
very small, positive constant is desired.

The activation length is logarithmic in \(\lambda\). Taking larger
\(\lambda\) may remove finite-block candidate inputs while preserving
the asymptotic capacity; it cannot be assumed to make finite optimization
or convergence uniformly easier.

## Status

Equations (2), (7)--(10), and (13)--(16) are unconditional finite-block
results. Equation (11) is a standard asymptotic consequence of the given
exact coefficient. Equations (17)--(19) are necessary consequences of
the still-unproved statement (M). No sublinear upper bound on
\(a_{2n,2}-2a_{n,2}\), and no improved numerical capacity upper bound,
is claimed here.
