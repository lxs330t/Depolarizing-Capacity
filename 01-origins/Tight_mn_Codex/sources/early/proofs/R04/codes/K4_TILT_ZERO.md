# Exact four-qubit zero theorem for the leakage-penalized objective

This is the first, independently valid estimate of Round 4. The adjacent
`K4_ZERO_COHERENT_INFORMATION.md` subsequently strengthens it to
\(I_c(\rho,K_4)\le-S(\rho)/50\), and hence to
\(a_{4,\lambda}=0\) for every \(\lambda\ge1\).

All logarithms are base two. The physical channel is
\(N=\mathcal D_{1/5}\), where \(1/5\) is the total Pauli-error
probability and the Bloch multiplier is \(11/15\). Let \(K_4\) be the
exact four-qubit total-spin-zero multiplicity channel from Round 3. Its
input is an arbitrary logical qubit, not a restricted Bloch disk.

## Theorem

For every qubit density matrix \(\rho\),

\[
 I_c(\rho,K_4)\le {228319\over2025000}S(\rho),\qquad
 \delta(\rho,K_4)\ge {1796681\over2025000}S(\rho).                 \tag{1}
\]

Consequently, for every fixed
\(\lambda\ge\lambda_4:=2025000/1796681=1.12707820698\ldots\),

\[
 a_{4,\lambda}=\max_\rho\{\lambda I_c-(\lambda-1)S\}=0.          \tag{2}
\]

In particular the benchmark objective obeys the strict mixed-input gap

\[
 \boxed{T_{4,2}(\rho)\le-{784181\over1012500}S(\rho),
 \qquad a_{4,2}=0.}                                             \tag{3}
\]

The maximizers in (3) are exactly the pure inputs: for every genuinely
mixed qubit, \(S(\rho)>0\), so the displayed upper bound is strictly negative.
The theorem includes arbitrarily small eigenvalues; no numerical covering
or minimum-eigenvalue cutoff is used.

## 1. Exact instrument dictionary

Write \(D=50625\). The receiver has three orthogonal spin branches, with
constant probabilities

\[
p_0={22285\over D},\quad p_1={24960\over D},\quad p_2={3380\over D}.
\]

The spin-zero branch is the normalized Pauli channel

\[
 L_0(\rho)={21029\rho+580X\rho X+96Y\rho Y+580Z\rho Z\over22285}.
                                                                    \tag{4}
\]

The spin-one branch is a quantum-to-classical trit with unnormalized
effects

\[
 E_i={8320I+6292\,\mathbf n_i\!\cdot\!\boldsymbol\sigma\over D},
\quad \mathbf n_i\in\{(0,0,-1),
(-\sqrt3/2,0,1/2),(\sqrt3/2,0,1/2)\}.                         \tag{5}
\]

Thus \(\sum_iE_i=p_1 I\). Set
\(t_i=\operatorname{Tr}(E_i\rho)\) and
\(\rho_i=\sqrt{E_i}\rho\sqrt{E_i}/t_i\). The final branch is a
constant channel. The genuinely complementary multiplicity construction
gives the exact coherent-information identity

\[
 I_c(\rho,K_4)=p_0 I_c(\rho,L_0)
              -\sum_i t_iS(\rho_i)-p_2S(\rho).                  \tag{6}
\]

The spin flags carry no logical information; their entropy cancels on the
two complementary outputs. The identity does not replace the true
complement by a separately measured environment.

The accompanying verifier rederives (4)--(5) from the physical integer
kernel \(15^4N^{\otimes4}\), checking every logical matrix unit in the
spin-zero, spin-one and spin-two highest-weight bases. This also
independently freezes the normalization convention.

## 2. A Pauli-branch entropy bound

For \(a\in\{x,y,z\}\), let
\(\Delta_a(\rho)=(\rho+\sigma_a\rho\sigma_a)/2\), the complete
dephasing channel. Its complement is receiver-equivalent to the same
classical distribution, hence \(I_c(\rho,\Delta_a)=0\) for all \(\rho\).
Equation (4) has the exact convex decomposition

\[
 L_0={19773\over22285}\,\mathrm{id}
      +{1160\over22285}\Delta_x
      +{192\over22285}\Delta_y
      +{1160\over22285}\Delta_z.                             \tag{7}
\]

For fixed input, coherent information is convex in the channel. Indeed,
keeping the channel-choice flag at Bob gives the averaged coherent
information, and discarding that flag cannot increase coherent
information. Therefore

\[
 p_0 I_c(\rho,L_0)\le {19773\over50625}S(\rho).                 \tag{8}
\]

This is a one-block estimate. Nothing here asserts a tensor-stable
conditional-entropy contraction in the presence of arbitrary quantum
memory.

## 3. A sharp entropy-fraction bound for the trine branch

We use the following elementary qubit filtering lemma.

**Lemma.** Let positive qubit effects \(F_i\) sum to \(pI\). If
\(u_i=\operatorname{Tr}(F_i\rho)\) and
\(\widehat\rho_i=\sqrt{F_i}\rho\sqrt{F_i}/u_i\), then

\[
 \sum_i u_i S(\widehat\rho_i)
 \ge {\big(\sum_i\sqrt{\det F_i}\big)^2\over p}\,S(\rho).       \tag{9}
\]

*Proof.* Define

\[
 \mathcal E(c)=h_2\!\left({1+\sqrt{1-c^2}\over2}\right),
 \qquad c(\rho)=2\sqrt{\det\rho}.
\]

Thus \(S(\rho)=\mathcal E(c(\rho))\). The determinant formula for
qubit filters gives
\(c(\widehat\rho_i)=c(\rho)\sqrt{\det F_i}/u_i\).
The function \(\mathcal E\) is convex on \([0,1]\). To verify this
directly, set \(y=\sqrt{1-c^2}\); then

\[
 \mathcal E''(c)=
 {\log((1+y)/(1-y))-2y\over2y^3\ln2}\ge0,
\]

because \(\operatorname{atanh}y\ge y\). Endpoint values follow by
continuity. Also \(\Phi(z)=\mathcal E(\sqrt z)\) is concave:

\[
 \Phi''(z)={\operatorname{atanh}y-y/(1-y^2)\over4y^3\ln2}\le0.
\]

Here \(y/(1-y^2)\ge\operatorname{atanh}y\), as seen either by
integrating \((1-t^2)^{-1}\le(1-y^2)^{-1}\) on \([0,y]\), or
by their nonnegative power-series difference. Since \(\Phi(0)=0\),
\(\mathcal E(sc)\ge s^2\mathcal E(c)\) for \(0\le s\le1\).

Let \(b=\sum_i\sqrt{\det F_i}\). The elementary inequality
\(\sqrt{\det F_i}\le\operatorname{Tr}F_i/2\) gives \(b\le p\).
Jensen's inequality, with weights \(u_i/p\), now yields

\[
 \sum_i u_i\mathcal E(c(\widehat\rho_i))
 \ge p\mathcal E\!\left({b\over p}c(\rho)\right)
 \ge {b^2\over p}\mathcal E(c(\rho)),
\]

which proves (9). Zero-probability outcomes are handled by continuity.
\(\square\)

For (5), all effects have the same determinant. Set
\(s=6292/8320=121/160\). Since \(p_1=3(8320/D)\), equation (9) becomes

\[
 \sum_i t_iS(\rho_i)
 \ge p_1(1-s^2)S(\rho)
 ={427401\over2025000}S(\rho).                                \tag{10}
\]

This coefficient is the best possible uniform coefficient in (10).
For a state approaching a pure eigenstate of \(Y\), all three
\(t_i=p_1/3\). Its concurrence tends to zero, and
\(\mathcal E(sc)/\mathcal E(c)\to s^2\) as \(c\to0\).
Taking \(s=\sqrt{1-(121/160)^2}\) gives the coefficient in (10).
This sharpness is only for the filtering inequality, not for (1).

## 4. Combine the exact rational constants

Substitute (8) and (10) into (6):

\[
 I_c(\rho,K_4)
 \le\left({19773-3380\over50625}
         -{427401\over2025000}\right)S(\rho)
 ={228319\over2025000}S(\rho).
\]

This proves (1). The general tilted objective is bounded by

\[
 T_{4,\lambda}(\rho)
 \le\left(1-\lambda{1796681\over2025000}\right)S(\rho).          \tag{11}
\]

Pure inputs have \(S=I_c=0\), so their value is exactly zero. For
\(\lambda\ge\lambda_4\), (11) proves both inequalities needed for
the exact maximum (2). No optimization is trusted.

An even shorter proof of the benchmark \(a_{4,2}=0\) is available:
discard the nonpositive trine term and use \(I_c(\rho,L_0)\le S(\rho)\).
This gives \(T_{4,2}\le-12815S/50625\). The stronger constants above
provide a useful nontrivial global certificate for future kernel checks.

## 5. What this changes, and what it does not

For the fixed \(\lambda=2\) sequence of the main project,

\[
 a_{2,2}=a_{4,2}=0,
 \qquad\lim_{n\text{ even}}a_{n,2}/n=Q(N)>0.
\]

The \(n=2\) equality follows because the singlet input dimension is one.
Thus a strictly positive optimized objective must emerge at a larger
block; a test protocol cannot infer capacity from the first two zero
values. The theorem certifies a full finite-block upper endpoint, which
can be paired with a rigorously positive larger-block lower endpoint to
test proposed fusion constants.

Estimate (1) alone does **not** prove \(\max I_c(\rho,K_4)=0\); its
coefficient is positive. That maximum is closed separately in the
subsequent adjacent proof. Neither result proves \(Q(K_4)=0\), nor can (11) simply be
tensorized over entangled inputs to \(K_4^{\otimes r}\). It does **not**
improve the certified numerical interval for \(Q(N)\). The optimized
dyadic fusion bound of the project still needs its own all-block proof.

The strict entropy gap (3) is consistent with the previous exact
certificate that \(K_4\) is not antidegradable. The leakage penalty is a
different finite-block objective and can vanish even when ordinary
channel-order tests do not apply.

## Reproduction

Run `python research_round4/codes/certify_k4_tilt.py`. It uses only
Python's standard library, rechecks the physical channel dictionary in
\(\mathbb Q(\sqrt3)\), and verifies every rational coefficient used in
the theorem. The two entropy-function inequalities are proved above
analytically; the verifier also checks their power-series sign mechanism
symbolically for arbitrary series index formulas, rather than sampling a
Bloch grid.
