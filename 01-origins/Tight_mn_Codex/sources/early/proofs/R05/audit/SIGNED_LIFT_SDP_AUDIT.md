# Complete signed lifts: an exact finite Gram SDP and a nonphysical example

This independent note audits the finite SDP proposed after reading
C. Hirche, *Quantum estimation, channel orders, and private capacity*,
arXiv:2610.03706v1 (2 October 2026),
https://arxiv.org/html/2610.03706v1. Definition 3.1 asks for a common
Hermiticity-preserving, unbiased observable lift whose variance bound holds
with every quantum reference. Its Theorem 3.2 places this criterion above
complete entropic comparison. The criterion is a sufficient route to zero
private capacity when the comparison source is the true complement. This
note proves a finite Gram formulation directly and demonstrates why that
formulation need not force physical postprocessing.

## 1. An equivalence, rather than an uncontrolled strengthening

Let $M:A\to E$ and $N:A\to B$ be channels. Work on the effective output
supports. Let $B_0=I_B,B_1,\ldots,B_k$ be a Hermitian basis of the relevant
receiver observable algebra. Seek Hermitian operators $L_0=I_E,L_1,\ldots,L_k$
satisfying

\[
 M^\dagger(L_i)=N^\dagger(B_i)\qquad(0\le i\le k).
 \tag{1}
\]

Their complex-linear extension defines a unital Hermiticity-preserving map
$J(B_i)=L_i$. Because $1$ matches all means, complete variance domination is
equivalent to the operator inequality

\[
 (\operatorname{id}_R\otimes N^\dagger)(Y^2)
 -(\operatorname{id}_R\otimes M^\dagger)
       \bigl[(\operatorname{id}_R\otimes J)(Y)^2\bigr]\succeq0
 \tag{2}
\]

for every finite $R$ and every Hermitian $Y\in\mathcal L(R)\otimes\mathcal L(B)$.
Indeed, $2$ is precisely the second-moment inequality tested against every
input density operator on (RA).

Define an input-operator block matrix

\[
 K_{ij}=N^\dagger(B_iB_j)-M^\dagger(L_iL_j),\qquad1\le i,j\le k.
 \tag{3}
\]

The identity row and column would be zero by $1$, so they may be omitted.
The following exact equivalence holds:

\[
 \boxed{\text{Complete variance domination (2)}
        \quad\Longleftrightarrow\quad [K_{ij}]_{i,j=1}^k\succeq0.}
 \tag{4}
\]

For sufficiency, expand $Y=\sum_i A_i\otimes B_i$ with Hermitian $A_i$.
The difference in $2$ is $\sum_{ij}A_iA_j\otimes K_{ij}$.
Factor the positive block matrix as $K_{ij}=G_i^\dagger G_j$. Then this
operator is

\[
 \left(\sum_i A_i\otimes G_i\right)^\dagger
 \left(\sum_j A_j\otimes G_j\right)\succeq0.
\]

For necessity, use a reference with basis $0,1,\ldots,k$, and set

\[
 A_i=|0\rangle\langle i|+|i\rangle\langle0|,
 \qquad A_iA_j=\delta_{ij}|0\rangle\langle0|+|i\rangle\langle j|.
\]

The principal compression of $2$ to the span of $1,\ldots,k$ is exactly
$[K_{ij}]$, proving $4$. A reference of dimension (k+1) is sufficient.
This is a finite test of one common map; it does not select a different
estimator for each input state.

## 2. The Schur-complement SDP is convex and exact

Fix a Stinespring isometry $V_M:A\to E\otimes F$. Put

\[
 C_{ij}=N^\dagger(B_iB_j),\qquad
 F_i=(L_i\otimes I_F)V_M,\qquad F=[F_1\ \cdots\ F_k].
\]

Then $(F^\dagger F)_{ij}=M^\dagger(L_iL_j)$. Hence $4$ is equivalent to

\[
 \boxed{\begin{pmatrix}C&F^\dagger\\ F&I_{E\otimes F}\end{pmatrix}\succeq0,}
 \tag{5}
\]

along with $1$ and Hermiticity of the $L_i$. The entries of $5$ are affine
in the unknown lift operators. It is an SDP, not a bilinear search or a
sampling relaxation. A floating feasible point still requires rational or
interval certification before becoming a proof.

## 3. Exact reduction to the effective flagged algebras of $K_4$

The receiver output of $K_4$ lies in

\[
 \mathcal A_B=M_2\oplus\mathbb C\oplus\mathbb C\oplus\mathbb C\oplus\mathbb C,
 \qquad\dim_{\mathbb R}\operatorname{Herm}\mathcal A_B=8.
\]

The environment output lies in

\[
 \mathcal A_E=M_4\oplus M_2\oplus M_2\oplus M_2\oplus M_2,
 \qquad\dim_{\mathbb R}\operatorname{Herm}\mathcal A_E=32.
\]

Let $\Pi_B,\Pi_E$ be the corresponding block pinchings. They preserve every
output state, and satisfy Schwarz's inequality

\[
 \Pi(Y)^2\preceq\Pi(Y^2).
\]

A lift on $\mathcal A_B$ extends to all receiver observables by
$J\circ\Pi_B$: removing the off-block part preserves the mean and can only
reduce its second moment. Likewise replacing each $L_i$ by $\Pi_E(L_i)$
preserves its mean and can only decrease its environment second moment.
These assertions remain true after adjoining every reference.

Thus one may use only seven nonidentity Hermitian receiver basis operators
and lift each into a 32-real-dimensional Hermitian algebra. The input block
matrix in $3$ is only $14\times14$. This reduction changes no feasibility
question. It does not assume a symmetry of the optimizing input state.

## 4. A fully rational example with no physical simulator

The Gram condition is not a disguised complete-positivity condition on $J$.
The following small channel pair demonstrates the distinction directly.
Dephase a qubit input in the basis $x=0,1$. Let $M,N$ output classical bits
with conditional probabilities

\[
 M(1|0)=3/5,\quad M(1|1)=4/5,\qquad
 N(1|0)=1/2,\quad N(1|1)=7/10.
 \tag{6}
\]

For the receiver event $P_1=|1\rangle\langle1|$, define

\[
 J(P_1)=\operatorname{diag}(-1/10,9/10),\qquad J(I)=I,
 \qquad J(X)=J(Y)=0.
 \tag{7}
\]

The relation $N(1|x)=M(1|x)-1/10$ verifies all unbiased means.
For a classical event the residual variance is

\[
 p_x-\mathbb E_{M(\cdot|x)}J(P_1)^2
 =\begin{cases}1/100,&x=0,\\1/20,&x=1.\end{cases}
\]

To check the full Gram matrix, use $B_1=X,B_2=Y,B_3=Z$, with
$Z=I-2P_1$. The lift of $Z$ is
$J(Z)=\operatorname{diag}(6/5,-4/5)$. All mean constraints hold.
Because the input observables are diagonal, the $6\times6$ block Gram
matrix separates into two $3\times3$ matrices, one for each input basis
vector:

\[
 K^{(0)}=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1/25\end{pmatrix},
 \qquad
 K^{(1)}=\begin{pmatrix}1&-2i/5&0\\2i/5&1&0\\0&0&1/5\end{pmatrix}.
 \tag{8}
\]

Their eigenvalues are respectively $(1,1,1/25)$ and
$(3/5,7/5,1/5)$, all strictly positive. Equations $4$ and $8$ prove complete
variance domination with every quantum reference.

Yet a CPTP simulator $D$ with $N=D\circ M$ is impossible. Let $r_y$ be
the probability of output event $P_1$ under $D(|y\rangle\langle y|)$.
They must lie in ([0,1]). Equation $6$ imposes

\[
 \frac25r_0+\frac35r_1=\frac12,
 \qquad\frac15r_0+\frac45r_1=\frac7{10}.
\]

The unique solution is $r_0=-1/10,r_1=9/10$, a contradiction.
Allowing quantum outputs of $D$ does not change these necessary event
probabilities. This example is a general channel pair, not a claim about
$K_4$ or about a complementary pair. It establishes that the finite Gram
SDP itself need not force physical simulation.

## 5. Consequences and unresolved certification

If the SDP is feasible and rigorously certified for $M=K_4^c,N=K_4$, it
supplies the complete signed-lift hypothesis in the cited hierarchy and
therefore a route to zero private and quantum capacities for $K_4$.
The fixed physical depolarizing channel could still have positive capacity:
the product-of-four-qubit-singlets subspace is restricted. Infeasibility of
this sufficient criterion would not prove positive capacity.

Subsequent work in this round proves that no variance-dominating signed lift
exists for $K_4$, using an exact ordinary SLD witness; see
../kernel/NO_SIGNED_LIFT.md. This independently passes mathematical audit.
That obstruction does not invalidate the exact Gram formulation, and does not
exclude the weaker BKM or relative-entropy comparison. The exact equivalence
(4), finite SDP (5), algebra reduction, and counterexample (6)--(8) remain valid.
