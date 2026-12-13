# An exact obstruction to variance-dominating signed lifts for K4

The newest literature supplies a promising structural sufficient condition
for zero private capacity beyond antidegradability: an unbiased observable
map from receiver to environment that decreases all variances, including
with a quantum reference. For the present exact channel, this route fails
already in an ordinary, unreferenced binary estimation experiment. The
failure has a short exact rational certificate.

This result excludes a method. It does not establish positive private or
quantum capacity, and does not refute the weaker BKM or relative-entropy
comparison.

## 1. Definitions and result

Let $N=K_4:A\to B$ be the same exact four-physical-qubit singlet
multiplicity channel as in FLAG_PAIRING_THEOREM.md, and let $M=N^c:A\to E$
be its true complement. The input $A$ is a logical qubit. Put

\[
 \pi=I/2,\qquad H=X/2,\qquad \rho_\pm=(I\pm X/2)/2.
                                                               \tag{1}
\]

The two letter states have eigenvalues $3/4,1/4$ and average $\pi$.
For a faithful state $\sigma$, define the SLD map and its quadratic form

\[
 \mathcal S_\sigma(Y)=(\sigma Y+Y\sigma)/2,\qquad
 q_\sigma(Z)=\operatorname{Tr}Z\mathcal S_\sigma^{-1}(Z).
                                                               \tag{2}
\]

The measured $\chi^2$ divergence satisfies

\[
 \chi^2_{\rm m}(\rho\|\sigma)=q_\sigma(\rho-\sigma).             \tag{3}
\]

For completeness, the variational identity

\[
 q_\sigma(Z)=\sup_{Y=Y^\dagger}
 \{2\operatorname{Tr}ZY-\operatorname{Tr}\sigma Y^2\}            \tag{4}
\]

follows by completing the square in the positive superoperator
$\mathcal S_\sigma$. Formula (3) follows by replacing a POVM score by its
first-moment observable and using the operator inequality between the
second moment and its square; spectral measurement of the optimal score
attains equality.

Our exact computation gives

\[
 q_{N(\pi)}(N(H))={9555990367\over18050850000}
                  =0.529392819008523\ldots,
\]

\[
 q_{M(\pi)}(M(H))={6950251207321\over14790280050000}
                  =0.469920189734406\ldots.
                                                               \tag{5}
\]

In particular,

\[
 \boxed{q_{M(\pi)}(M(H))-q_{N(\pi)}(N(H))
 =-{392045226601531\over6592027818285000}<-{59\over1000}.}       \tag{6}
\]

Because $\rho_\pm-\pi=\pm H/2$, this yields the finite, strictly positive
receiver advantage

\[
 \boxed{\chi^2_{\rm m}(N(\rho_+)\|N(\pi))
 -\chi^2_{\rm m}(M(\rho_+)\|M(\pi))
 ={392045226601531\over26368111273140000}
 =0.014868157318529\ldots.}                                  \tag{7}
\]

For equiprobable letters, $1-\mathrm{MMSE}$ equals this measured divergence.
Thus (7) is also the exact amount by which the environment's minimum
mean-square error exceeds the receiver's.

## 2. Why this excludes every signed lift

Suppose a complex-linear Hermiticity-preserving map
$J:\mathcal L(B)\to\mathcal L(E)$ preserves all observable means,

\[
 M^\dagger J=N^\dagger,                                      \tag{8}
\]

and has no larger variance at every input. Preservation of the mean makes
this equivalent to the second-moment inequality

\[
 \operatorname{Tr}M(\tau)J(Y)^2
 \le\operatorname{Tr}N(\tau)Y^2
 \quad(\tau\text{ a state},\ Y=Y^\dagger).                   \tag{9}
\]

Using (8), (9), and (4), every Hermitian receiver score satisfies

\[
\begin{aligned}
 2\operatorname{Tr}N(H)Y-\operatorname{Tr}N(\pi)Y^2
 &\le2\operatorname{Tr}M(H)J(Y)
       -\operatorname{Tr}M(\pi)J(Y)^2\\
 &\le q_{M(\pi)}(M(H)).
\end{aligned}                                                \tag{10}
\]

Taking the supremum over $Y$ implies

\[
 q_{N(\pi)}(N(H))\le q_{M(\pi)}(M(H)),                       \tag{11}
\]

contradicting (6). Therefore no ordinary variance-dominating unbiased lift
exists; a fortiori no reference-complete one exists. The proof does not
depend on a numerical SDP, a choice of observable basis, or the positive
or negative spectrum of a candidate lift.

## 3. Exact branch calculation

The common independent flag probabilities are

\[
 p_0={22285\over50625},\qquad p_1={24960\over50625},\qquad
 p_2={3380\over50625}.                                       \tag{12}
\]

At mean input $\pi$ and tangent $H$, the branch probability derivatives
are zero. For block outputs $\sigma=\bigoplus_jp_j\sigma_j$ and
$Z=\bigoplus_jp_j Z_j$, formula (2) gives

\[
 q_\sigma(Z)=\sum_jp_jq_{\sigma_j}(Z_j).                      \tag{13}
\]

### 3.1 Pauli branch

Its Pauli weights are

\[
 (w_I,w_X,w_Y,w_Z)={1\over22285}(21029,580,96,580).            \tag{14}
\]

The receiver mean is $\pi$ and its tangent is $\eta_X X/2$, with

\[
 \eta_X=w_I+w_X-w_Y-w_Z={20933\over22285}.
\]

Since $\mathcal S_\pi^{-1}(Z)=2Z$,

\[
 q_{B,0}=\eta_X^2={438190489\over496621225}.                  \tag{15}
\]

Choose the complementary Pauli representation

\[
 E_0(\rho)_{jk}=\sqrt{w_jw_k}\operatorname{Tr}(\sigma_j\rho\sigma_k).
\]

At $\pi$, its output is $\operatorname{diag}(w_I,w_X,w_Y,w_Z)$.
The tangent $E_0(H)$ has only the off-diagonal pairs $I,X$ and $Y,Z$.
Their squared moduli are respectively $w_Iw_X$ and $w_Yw_Z$.
If $\sigma=\operatorname{diag}(\lambda_j)$, (2) reads

\[
 q_\sigma(Z)=\sum_{j,k}{2|Z_{jk}|^2\over\lambda_j+\lambda_k}.
                                                               \tag{16}
\]

Each unordered off-diagonal pair contributes twice. Hence

\[
 q_{E,0}
 =4\left({w_Iw_X\over w_I+w_X}
          +{w_Yw_Z\over w_Y+w_Z}\right)
 ={1889647888\over16276611897}.                              \tag{17}
\]

### 3.2 Unsharp trine branch

The normalized POVM effects are

\[
 F_i={I+s\,\boldsymbol n_i\cdot\boldsymbol\sigma\over3},
 \qquad s={121\over160},\qquad
 \sum_i n_{ix}^2={3\over2}.                                  \tag{18}
\]

The receiver outputs probabilities $\operatorname{Tr}F_i\rho$. At mean
$\pi$ these are $1/3$; tangent components are $s n_{ix}/3$. Thus its
classical $\chi^2$ form is

\[
 q_{B,1}
 =\sum_i{(s n_{ix}/3)^2\over1/3}
 ={s^2\over2}.                                              \tag{19}
\]

The true complement is the direct sum of efficient filters
$\rho\mapsto\sqrt{F_i}\rho\sqrt{F_i}$, retaining each fine record.
Rotate the $i$th effect to its eigenbasis. Its two mean eigenvalues are
$(1+s)/6,(1-s)/6$. Decompose the unit $x$-direction into the component
parallel to $\boldsymbol n_i$ and the perpendicular component.
The parallel tangent is diagonal and contributes $n_{ix}^2/3$ to (16).
The perpendicular tangent is off-diagonal and contributes
$(1-s^2)(1-n_{ix}^2)/3$. The two contributions have zero cross term.
Consequently

\[
\begin{aligned}
 q_{E,1}
 &=\sum_i{1\over3}[n_{ix}^2+(1-s^2)(1-n_{ix}^2)]\\
 &=1-s^2+{s^2\over3}\sum_i n_{ix}^2
 =1-{s^2\over2}.
\end{aligned}                                                \tag{20}
\]

In particular its environment-minus-receiver gap is exactly $1-s^2$.

### 3.3 Constant branch

The receiver output is constant, so $q_{B,2}=0$. The environment retains
the logical input, so $q_{E,2}=q_\pi(H)=1$.

### 3.4 Combination and exact sign

Equations (13), (15), (17), (19), and (20) give

\[
 q_B=p_0\left({20933\over22285}\right)^2
              +p_1{s^2\over2},
\]

\[
 q_E=4p_0\left({w_Iw_X\over w_I+w_X}
                  +{w_Yw_Z\over w_Y+w_Z}\right)
              +p_1(1-s^2/2)+p_2.                            \tag{21}
\]

Substituting the rational numbers (12), (14), and (18) and bringing terms
to a common positive denominator gives (5), (6). All radical factors
from Kraus weights and trine directions cancel. The certificate reruns
the independent physical matrix dictionary and verifies every rational
identity and strict sign using only Python's standard library.

## 4. Relation to the complete-Gram SDP

For a Hermitian basis $B_1,\ldots,B_k$ of the nonidentity part of the
receiver observable algebra, let $J_i$ be the lifted Hermitian operators,
with $M^\dagger(J_i)=N^\dagger(B_i)$ and $J(I)=I$. A complete lift exists
exactly when these images can satisfy the positive block matrix condition

\[
 \left[N^\dagger(B_iB_j)-M^\dagger(J_iJ_j)\right]_{i,j=1}^k
 \succeq0.                                                  \tag{22}
\]

Sufficiency follows by expanding a reference score and contracting this
positive block matrix with its reference coefficients. Necessity uses
the reference observables $C_i=|0\rangle\langle i|+|i\rangle\langle0|$,
and an arbitrary positive input block weight on the span of
$|1\rangle,\ldots,|k\rangle$. The expectation of the squared reference
score tests (22) against every positive block weight. Terms involving the
identity cancel by the mean constraint.

For the present channel, the receiver's actual observable algebra is
$M_2\oplus\mathbb C^3\oplus\mathbb C$, of Hermitian dimension $8$.
The environment algebra is $M_4\oplus M_2^{\oplus4}$, of Hermitian
dimension $32$. Pinching onto these algebras preserves all output means
and decreases the relevant observable second moments by the Schwarz
inequality, so these reductions are exact.

A floating CLARABEL SDP on this reduced problem also returns a negative
optimal Gram margin, approximately $-0.07256$; an independent weighted
quadratic dual search finds a positive obstruction. Those observations
are discovery data. The exact ordinary witness (6) already proves
infeasibility without requiring a rational SDP dual.

## 5. Consequences for the main research program

The hierarchy in Hirche, *Quantum estimation, channel orders, and private
capacity*, arXiv:2610.03706v1 (2 October 2026), Definitions 3.1 and
Theorem 3.2, motivates the test. Its complete signed-lift condition implies
complete measured-$\chi^2$ comparison, which in turn implies complete BKM,
relative-entropy, and less-noisy ordering. Our direct proof (10) verifies
the needed first implication for this obstruction.

Equation (6) rejects the stronger signed-lift and measured-$\chi^2$ routes.
An implication cannot be reversed: failure of those stronger criteria does
not reject complete BKM/relative-entropy/less-noisy ordering. A separate
reference-assisted BKM witness, if rigorously certified, is required for
that weaker route.

The result is consistent with the preceding theorem
$\max_\tau T_2(\tau,K_4^{\otimes\ell})=0$ for $\ell\le6$ and the old strict
one-use bound $I_c(\rho,K_4)\le-S(\rho)/50$. Estimation variance and
coherent information impose different comparisons. It is also consistent
with either zero or positive regularized $Q(K_4)$.

Reproduction: run python on research_round5/kernel/certify_no_signed_lift.py.
The output is no_signed_lift_certificate.json. The numerical exploratory
SLD search and SDP are retained separately and clearly labeled as such.
