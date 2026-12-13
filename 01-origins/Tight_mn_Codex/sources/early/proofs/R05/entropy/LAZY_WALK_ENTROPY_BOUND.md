# An all-input finite-use entropy bound from a rank-one flagged extension

All logarithms are base two. The physical noise is the total-Pauli-error
channel \(N=\mathcal D_{1/5}\), with Bloch multiplier \(11/15\).
The exact four-physical-qubit singlet channel \(K_4\) has a logical qubit
input. This note treats arbitrary states on \((\mathbb C^2)^{\otimes \ell}\)
through \(K_4^{\otimes\ell}\), including all logical coherences and all
ranks. That is a subspace of the complete \(4\ell\)-qubit singlet input;
it must not be identified with the latter.

Status update: this note proves the physical-enhancement six-use
baseline. The stronger conditional information order in
`CONDITIONAL_QUADRATIC_DOMINATION.md` extends the strict tilted-zero
plateau first to 25 uses; `DEPHASING_QUADRATIC_59.md` gives the final
59-use plateau and a smaller restricted capacity upper bound.
The physical-enhancement identities here remain exact.

The dictionary from Round 4 is taken as an independently certified input.
This note supplies a new analytic entropy argument and a standard-library
exact-rational certificate for its arithmetic. The proof does not require
numerical optimization.

## 1. An enhanced channel with quantum, classical, and erasure flags

Put \(D=50625\). In the first branch of \(K_4\), the unnormalised Pauli
map is

\[
 21029\,\rho+580\,X\rho X+96\,Y\rho Y+580\,Z\rho Z.
\]

Define \(\Delta_j(\rho)=(\rho+\sigma_j\rho\sigma_j)/2\),
and \(\mathcal R(\rho)=\operatorname{Tr}(\rho)I/2\). There is an exact
identity of linear maps:

\[
 \boxed{22285 L_0=19965\,\mathrm{id}
                 +968\Delta_x+968\Delta_z+384\mathcal R.}       \tag{1}
\]

Indeed, \(\mathcal R=(\mathrm{id}+\mathcal X+\mathcal Y+
\mathcal Z)/4\), and the four coefficients on the right are
\(19965+484+484+96=21029\), \(484+96=580\), \(96\), and \(580\).
Each dephasing map can be implemented by measuring its orthonormal
rank-one projectors and preparing the recorded eigenstate.

The normalised trine measurement \(M_s\), with
\(s=121/160\), has effects \((I+s\mathbf n_i\cdot\boldsymbol\sigma)/3\).
It decomposes as

\[
 M_s=sM_1+(1-s)U,\qquad
 U(\rho)=\operatorname{Tr}(\rho)I_3/3,                         \tag{2}
\]

where the effects of \(M_1\) are rank one. Revealing the random choices
in (1)--(2) to the receiver, and replacing each constant branch by a
flagged erasure, gives a channel \(\widehat K\) satisfying

\[
 K_4=\mathcal D\circ\widehat K                                \tag{3}
\]

for an explicit receiver postprocessing channel \(\mathcal D\).
The enhanced channel has the form

\[
 \widehat K(\rho)
   =a\rho\oplus cM(\rho)\oplus e\operatorname{Tr}(\rho),
 \qquad (a,c,e)=\frac{(19965,20812,9848)}{50625}.              \tag{4}
\]

Here \(M\) is one rank-one POVM, with its outcome including the choice
between the \(x\)-projectors, the \(z\)-projectors, and the sharp trine.
Its unnormalised weights are \(968\), \(968\), and \(24960s=18876\),
which sum to \(20812\). The erasure weight is
\(384+3380+24960(1-s)=9848\). All three flag probabilities are independent
of the input. The outcome distribution inside the classical flag can,
of course, depend on the input.

For a rank-one POVM with effects \(F_x=|v_x\rangle\langle v_x|\), use
Kraus operators \(|x\rangle\langle v_x|\). Its complementary channel
has matrix entries

\[
 \operatorname{Tr}(|x\rangle\langle v_x|\rho
                  |v_y\rangle\langle y|)
 =\delta_{xy}\langle v_x|\rho|v_x\rangle.
\]

Thus the classical branch is self-complementary. A complement of (4) is

\[
 \widehat K^c(\rho)
   =a\operatorname{Tr}(\rho)\oplus cM(\rho)\oplus e\rho.      \tag{5}
\]

The two flags in each marginal are orthogonal; the same marginal flag
and measurement-outcome entropies appear on both sides of coherent
information and cancel exactly.

Coherent information cannot increase under receiver postprocessing.
For a purification \(R\) of the input this is the mutual-information
data-processing inequality applied to
\(I_c(\rho,\mathcal N)=I(R:B)-S(R)\). Consequently,

\[
 I_c(\tau,K_4^{\otimes\ell})
 \le I_c(\tau,\widehat K^{\otimes\ell}).                      \tag{6}
\]

No relation between a proposed environment for \(K_4\) and the receiver
is assumed in (6).

## 2. Exact branch formula and complement pairing

Let \(|\psi\rangle_{RA_1\ldots A_\ell}\) purify an arbitrary input
\(\tau\). A flag pattern partitions the positions into quantum
positions \(Q\), classical positions \(C\), and erased positions \(E\).
Let \(J=C^c\), and first measure \(C\) with the rank-one POVM.
For each outcome vector \(x\), of probability \(p_x^C\), the conditional
state on \(RA_J\) is pure. Write its reduced states as
\(\tau_{A_U}^{C,x}\), \(U\subseteq J\), and let
\(s_{C,x}=S(\tau_R^{C,x})\).

The measurement on \(C\) commutes with distributing the disjoint
positions \(Q\) and \(E\). Hence \(p_x^C\) depends on \(C\) and \(\tau\),
but not on the choice of \(Q\subseteq J\). The exact entropy expression is

\[
\begin{split}
 I_c(\tau,\widehat K^{\otimes\ell})
 =\sum_{C\subseteq[\ell]}c^{|C|}\sum_xp_x^C
   \sum_{Q\subseteq J}a^{|Q|}e^{|J|-|Q|}
  [S(\tau_{A_Q}^{C,x})-S(\tau_{A_{J\setminus Q}}^{C,x})].    \tag{7}
\end{split}
\]

In particular, the same conditional state occurs in the two terms
paired by \(Q\leftrightarrow J\setminus Q\). Because \(a>e\), the larger
of their two weights corresponds to \(|Q|>|J|/2\). For that pair the
weight difference is nonnegative. The Araki--Lieb inequality for the
pure state on \(RA_J\) gives

\[
 \left|S(\tau_{A_Q}^{C,x})
          -S(\tau_{A_{J\setminus Q}}^{C,x})\right|
 \le s_{C,x}.                                                \tag{8}
\]

The two terms cancel exactly when \(|Q|=|J|/2\). It follows that the
inner sum in (7) is at most \(h_{|J|}s_{C,x}\), where

\[
 h_k=\sum_{r>k/2}\binom{k}{r}
       (a^r e^{k-r}-a^{k-r}e^r),\qquad h_0=0.                \tag{9}
\]

Every \(h_k\) is nonnegative. Finally, the average reduced state of
\(R\) is unchanged by measuring \(C\). Entropy concavity therefore gives

\[
 \sum_xp_x^C s_{C,x}\le S(\tau_R)=S(\tau).                    \tag{10}
\]

Since its coefficient is nonnegative, this replacement has the correct
upper-bound direction in (7).

## 3. A lazy random walk controls the full input space

Let \(Z_1,\ldots,Z_\ell\) be independent variables with

\[
 \Pr(Z_i=1)=a,\qquad \Pr(Z_i=0)=c,\qquad\Pr(Z_i=-1)=e,
\]

and put

\[
 g_\ell=\Pr\!\left(\sum_iZ_i>0\right)
              -\Pr\!\left(\sum_iZ_i<0\right).
\]

Summing (9) over the choices of \(C\) shows exactly that

\[
 g_\ell=\sum_{j=0}^{\ell}\binom{\ell}{j}c^j h_{\ell-j}.
\]

Equations (6)--(10) prove the following all-input bound:

\[
 \boxed{I_c(\tau,K_4^{\otimes\ell})\le g_\ell S(\tau).}       \tag{11}
\]

More generally, (7)--(11) hold for any channel of the form (4), in any
finite input dimension, whenever \(a\ge e\) and \(M\) is a rank-one POVM.
The proof uses no independence, separability, permutation symmetry,
reality, or rank condition on \(\tau\).

For \(T_\lambda=\lambda I_c-(\lambda-1)S\), it follows that

\[
 T_\lambda(\tau,K_4^{\otimes\ell})
 \le [\lambda g_\ell-(\lambda-1)]S(\tau).                    \tag{12}
\]

The exact rational verifier gives the following display values:

| Logical uses \(\ell\) | \(g_\ell\) | \(1-2g_\ell\) |
|---:|---:|---:|
| 1 | 0.1998419753 | 0.6003160494 |
| 2 | 0.2819972581 | 0.4360054838 |
| 3 | 0.3464336442 | 0.3071327116 |
| 4 | 0.3981340981 | 0.2037318038 |
| 5 | 0.4419912436 | 0.1160175129 |
| 6 | 0.4801467208 | 0.0397065584 |
| 7 | 0.5139424356 | -0.0278848712 |

The script is authoritative for the rational values; decimals in the
above table are for display. In particular,

\[
 1-2g_6=
 \frac{668424659734653877143317887}
      {16834112196028232574462890625}>0.                       \tag{13}
\]

For every \(1\le\ell\le6\), equation (12) with \(\lambda=2\) is strictly
negative on every mixed input. Every pure input to any channel has zero
coherent information, and has zero input entropy. Therefore,

\[
 \boxed{\max_\tau [2I_c(\tau,K_4^{\otimes\ell})-S(\tau)]=0
       \quad(1\le\ell\le6),}                               \tag{14}
\]

and the maximizing inputs are exactly the pure states. In particular,
the approved two-use target \(B_4\) is exactly zero. For \(\ell=7\), this
sufficient entropy coefficient no longer proves (14). That failure is
not a positive witness, and does not show that the true maximum is
positive.

## 4. A capacity statement for this restricted product subspace

The enhanced channel is degradable because \(a\ge e\). On its quantum
branch, route a fraction \(e/a\) of the input to the environment's
quantum branch and replace the rest by the environment's constant
output. Route the receiver's classical branch identically to the
environment's classical branch. Route the receiver's erasure output
to the remaining environment constant output. The resulting weights
are \(e\), \(c\), and \((a-e)+e=a\), giving exactly (5).

Equation (4) directly gives

\[
 I_c(\rho,\widehat K)=(a-e)S(\rho).
\]

For a degradable channel, the entropy identity

\[
 I_c(\omega,\widehat K^{\otimes2})
 =I_c(\omega_1,\widehat K)+I_c(\omega_2,\widehat K)
    +I(E_1:E_2)-I(B_1:B_2)
\]

and data processing under the two local degrading maps show that
coherent information is subadditive over uses. Iteration and the
maximally mixed product input prove

\[
 C^{(\ell)}(\widehat K)=\ell(a-e),\qquad
 Q(K_4)\le Q(\widehat K)=a-e=\frac{10117}{50625}.             \tag{15}
\]

Here \(Q\) is the usual unassisted quantum capacity per *logical*
channel use. Coding \(\ell\) logical inputs uses \(4\ell\) physical
qubits, so the capacity upper bound on this product-of-four-qubit-
singlets strategy is \(10117/202500\) per physical qubit. This is not an
upper bound on the unrestricted capacity of \(\mathcal D_{1/5}\): the
full singlet spaces contain additional fusion sectors and coherences.

Combining (11) and (15) yields a uniform finite-use bound

\[
 I_c(\tau,K_4^{\otimes\ell})
 \le \min\{g_\ell S(\tau),\ell(a-e)\}.                       \tag{16}
\]

For every \(n\ge0\), the probability law obeys
\(\Pr(S_n=1)=(a/e)\Pr(S_n=-1)\), where \(S_n=\sum_{i=1}^nZ_i\).
The only changes in the sign function occur at \(S_n=-1,0,1\), so

\[
 g_{n+1}-g_n
 =a\Pr(S_n=-1)+(a-e)\Pr(S_n=0)-e\Pr(S_n=1)
 =(a-e)\Pr(S_n=0)\ge0.
\]

As \(g_1=a-e\), we have \(g_\ell\ge a-e\) for every \(\ell\ge1\).
The crossing entropy \(\ell(a-e)/g_\ell\) lies in \([0,\ell]\).
For \(\lambda>1\), maximizing the two straight-line upper bounds from
(16) gives

\[
 \max_\tau T_\lambda(\tau,K_4^{\otimes\ell})
 \le
 \begin{cases}
 0,&g_\ell\le1-1/\lambda,\\
 \ell(a-e)\,[\lambda-(\lambda-1)/g_\ell],&g_\ell>1-1/\lambda.
 \end{cases}                                                \tag{17}
\]

For \(\lambda=1\), the corresponding uniform upper bound is simply \(\ell(a-e)\).

## 5. What is and is not closed

The proof closes the two-use tilted optimization over the entire
four-dimensional logical input and extends it to six uses. It does not
prove \(C^{(2)}(K_4)=0\). In particular, (11) permits positive coherent
information even though (14) forbids a positive tilted value.

It does not prove the all-block optimized correlation hypothesis H.
The effective flags in this finite \(K_4\) extension do not describe
\(K_m\) uniformly in \(m\), and a theorem on \(K_4^{\otimes\ell}\) does
not control the complete multiplicity channel \(K_{4\ell}\).

The proof does explain a reusable mechanism. Rank-one outcomes leave a
pure state on the unmeasured inputs and the reference. Pairing the
complementary quantum/erasure subsets preserves that common purifier.
Araki--Lieb and entropy concavity then bound the optimized objective
with its input entropy still present. This avoids a pointwise prefix
bound with changing purifiers and retains the cancellation responsible
for zero tilted value at pure correlated inputs.

## Reproduction

Run `python research_round5/entropy/certify_lazy_walk_plateau.py`.
It writes `lazy_walk_entropy_certificate.json`. All asserted channel
splittings and probability inequalities use `fractions.Fraction`.
No floating-point number enters an assertion. The certificate records
its restricted input-space scope and that the seventh-use failure is
a limit of the upper-bound coefficient, not an achievable value.
