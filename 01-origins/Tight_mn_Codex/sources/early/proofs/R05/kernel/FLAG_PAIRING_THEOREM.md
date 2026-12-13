# Exact finite-block entropy control by a flagged enhancement of K4

All logarithms are base two. The physical channel is the qubit depolarizing
channel with **total Pauli error** $q=1/5$, hence Bloch multiplier $11/15$.
Let $K=K_4$ denote its exact four-physical-qubit spin-zero multiplicity
channel. Its input is an arbitrary logical qubit. The complete physical
instrument dictionary is independently checked by 56 exact matrix identities
in `research_round4/codes/certify_k4_tilt.py`.

This note proves a full-input two-use theorem and extends it to six uses.
No input is assumed diagonal, Bell diagonal, separable, real, or of fixed rank.
It records the exact physical-postprocessing baseline. The later
entropy/CONDITIONAL_QUADRATIC_DOMINATION.md proves a stronger conditional
information comparison using different probabilities; that comparison is
the main final bound. The two probability triples and their coefficients
must not be interchanged.

## 1. Statements and notation

For a channel $L:A\to B$, a complementary channel $L^c:A\to E$, and an
input density matrix $\tau$, write

\[
 I_c(\tau,L)=S(L\tau)-S(L^c\tau),\qquad
 T_\lambda(\tau,L)=\lambda I_c(\tau,L)-(\lambda-1)S(\tau).
\]

Define the rational probabilities

\[
 a={19965\over50625}={1331\over3375},\qquad
 d={20812\over50625},\qquad
 e={9848\over50625},\qquad a+d+e=1.                 \tag{1}
\]

Let $P=(a,d,e)$ and $\bar P=(e,d,a)$. For every integer $\ell\ge1$,
let

\[
 g_\ell={1\over2}\|P^{\otimes\ell}-\bar P^{\otimes\ell}\|_1.
                                                               \tag{2}
\]

**Theorem.** For every density matrix $\tau$ on $\ell$ logical qubits,

\[
 \boxed{I_c(\tau,K^{\otimes\ell})\le g_\ell S(\tau).}           \tag{3}
\]

In particular, for two logical uses (eight physical qubits in the local
singlet product subspace),

\[
 g_2=(a-e)(1+d)={722728129\over2562890625}
       =0.281997258076512\ldots,                               \tag{4}
\]

\[
 \boxed{2I_c(\tau,K^{\otimes2})-S(\tau)
 \le-{1117434367\over2562890625}S(\tau).}                     \tag{5}
\]

Consequently the exact unrestricted maximum asked for in this round is

\[
 \boxed{B_4=\max_{\tau\in\mathcal D(\mathbb C^4)}
       [2I_c(\tau,K^{\otimes2})-S(\tau)]=0.}                   \tag{6}
\]

Its maximizers are exactly the pure logical inputs. More generally,

\[
 \max_\tau T_2(\tau,K^{\otimes\ell})=0\quad(1\le\ell\le6),   \tag{7}
\]

again with exactly the pure-state maximizers. These are analytic full-state
space results; the accompanying exact calculation only certifies rational
identities and signs.

## 2. An exact enhancement, including its postprocessing map

Set $D=50625$, and let $X,Y,Z$ be the Pauli matrices. The receiver channel

\[
 K(\rho)=p_0 L_0(\rho)\ \oplus\
       \operatorname{diag}(\operatorname{Tr}E_i\rho)_{i=1}^3
       \ \oplus\ p_2\operatorname{Tr}\rho                     \tag{8}
\]

has

\[
 p_0={22285\over D},\quad p_1={24960\over D},\quad p_2={3380\over D},
\]

\[
 p_0L_0(\rho)
 ={21029\rho+580X\rho X+96Y\rho Y+580Z\rho Z\over D},
\]

\[
 E_i={8320I+6292\,\boldsymbol n_i\cdot\boldsymbol\sigma\over D},
\quad \boldsymbol n_i\in\{(0,0,-1),(\sqrt3/2,0,1/2),
                         (-\sqrt3/2,0,1/2)\}.                 \tag{9}
\]

The trine directions have unit length and sum to zero. Define complete
dephasing channels $\Delta_j(\rho)=(\rho+\sigma_j\rho\sigma_j)/2$,
and the replacement channel $\mathcal R(\rho)=\operatorname{Tr}(\rho)I/2$.
An exact Pauli decomposition is

\[
 p_0L_0={19965\over D}\operatorname{id}
        +{968\over D}\Delta_x+{968\over D}\Delta_z
        +{384\over D}\mathcal R.                            \tag{10}
\]

To check it, $384\mathcal R=96(\operatorname{id}+\mathcal X+
\mathcal Y+\mathcal Z)$; each $968\Delta_j$ contributes (484) to
the identity Pauli coefficient and (484) to coefficient $j$. The four
Pauli coefficients become (21029,580,96,580), exactly.

The trine sharpness $s=121/160$ obeys

\[
 {E_i\over p_1}={I+s\boldsymbol n_i\cdot\boldsymbol\sigma\over3}
       =s G_i+(1-s){I\over3},\qquad
 G_i={I+\boldsymbol n_i\cdot\boldsymbol\sigma\over3}.         \tag{11}
\]

Each $G_i$ is rank one, $\sum_iG_i=I$, and

\[
 p_1s={18876\over D},\qquad p_1(1-s)={6084\over D}.          \tag{12}
\]

Replace each dephasing branch in (10) by its fine classical measurement
record, and reveal all branch records to the receiver. The resulting
enhanced channel is

\[
 \widehat K(\rho)=a\rho\ \oplus\ d\,M(\rho)
                     \ \oplus\ e\operatorname{Tr}\rho,       \tag{13}
\]

where $M$ is the following single rank-one POVM channel with all fine
records retained:

\[
 M(\rho)=\bigoplus_t r_t\operatorname{diag}
                   (\operatorname{Tr}F_{t,x}\rho)_x,
\]

\[
 (r_x,r_z,r_{\rm tri})={1\over20812}(968,968,18876),          \tag{14}
\]

and $F_{x,\pm}=(I\pm X)/2$, $F_{z,\pm}=(I\pm Z)/2$, and

\[
 (F_{{\rm tri},i})_{i=1}^3=(G_i)_{i=1}^3.
\]

Every fine effect $r_tF_{t,x}$ is rank one. The type record $t$ is
included in the classical output.

There is an explicit receiver postprocessing channel $\mathcal P$ such
that $K=\mathcal P\circ\widehat K$:

* In branch $a$, retain the logical qubit in the original spin-zero output.
* In classical branch $x$ or $z$, prepare the measured eigenstate in that
  same spin-zero output.
* In classical trine branch, retain trine outcome $i$ in the original
  spin-one output.
* In the enhanced erasure branch, use local randomness to choose the three
  alternatives with probabilities $384/9848,6084/9848,3380/9848$. They
  prepare, respectively, $I/2$ in the original spin-zero output, a uniform
  trine record in the original spin-one output, or the original spin-two
  scalar output.

Equations (10)--(12) show entry by entry that this postprocessing is exactly
(8). It does not need the input or its purification. Therefore coherent
information data processing gives, for every $\ell,\tau$,

\[
 I_c(\tau,K^{\otimes\ell})
 \le I_c(\tau,\widehat K^{\otimes\ell}).                    \tag{15}
\]

For completeness, if $R$ purifies the input, $I_c=-S(R|B)$. A
Stinespring dilation of the output postprocessing replaces $B$ by $B'F$;
strong subadditivity says $S(R|B')\ge S(R|B'F)=S(R|B)$, which proves
(15), including rank-deficient inputs.

## 3. Why the classical branch is self-complementary

Write its rank-one effects as $F_x=|v_x\rangle\langle v_x|$, including
the type weights in $v_x$. A Stinespring isometry is

\[
 V_M=\sum_x|x\rangle_B|x\rangle_E\langle v_x|.               \tag{16}
\]

Indeed, $V_M^\dagger V_M=\sum_xF_x=I$. Tracing either output leaves
the identical classical channel $M$. Thus the complement of (13) can be
chosen as

\[
 \widehat K^c(\rho)=a\operatorname{Tr}\rho\ \oplus\ dM(\rho)
                                  \ \oplus\ e\rho.           \tag{17}
\]

The direct-sum flags can be included in both outputs of one common
Stinespring isometry. They are input independent. This matters: one may
use their common probability law in both entropy expansions, but one may
not choose a different input state for each flag.

## 4. Full proof of the flag-pairing entropy bound

Let $A_1\cdots A_\ell$ be the input registers and fix any purification

\[
 |\psi\rangle_{RA_1\cdots A_\ell},\qquad S(R)=S(\tau).        \tag{18}
\]

A flag word $w\in\{Q,C,E\}^\ell$ specifies quantum, classical, and
erasure branches. Let $Q_w,C_w,E_w$ be its position sets. Its probability

\[
 p_w=a^{|Q_w|}d^{|C_w|}e^{|E_w|}                            \tag{19}
\]

is independent of the input. Fix the fine measurement outcomes $x$ on
$C_w$. By (16), applying the corresponding product of rank-one bras to
the pure state (18) gives a subnormalized pure vector on

\[
 R A_{Q_w}A_{E_w}.
\]

Let its outcome probability be $u_x$, and, when $u_x>0$, its normalized
pure state be $\psi_x$. Since both receiver and environment contain the
same measurement record, the conditional coherent-information contribution
of word $w$ is

\[
 F_w=\sum_x u_x[S(A_{Q_w})_{\psi_x}-S(A_{E_w})_{\psi_x}].    \tag{20}
\]

All Shannon entropies of the word flags and fine records cancel. Hence

\[
 I_c(\tau,\widehat K^{\otimes\ell})=\sum_w p_w F_w.          \tag{21}
\]

Let $\bar w$ swap every $Q$ and $E$, leaving $C$ unchanged. The
measured positions, effects, probabilities $u_x$, and conditional pure
vectors are the same. Only the receiver/environment assignment of the
unmeasured registers changes. Consequently

\[
 F_{\bar w}=-F_w.                                           \tag{22}
\]

For each pure conditional state, Araki--Lieb and purity imply

\[
 |S(A_{Q_w})_{\psi_x}-S(A_{E_w})_{\psi_x}|
 \le S(A_{Q_w}A_{E_w})_{\psi_x}=S(R)_{\psi_x}.               \tag{23}
\]

The average conditional state of $R$ remains its original marginal:

\[
 \sum_xu_x\psi_{x,R}=\psi_R.
\]

Entropy concavity therefore gives

\[
 |F_w|\le\sum_xu_xS(R)_{\psi_x}\le S(R)=S(\tau).             \tag{24}
\]

Pair (21) with its version under $w\mapsto\bar w$, and apply (22),(24):

\[
\begin{aligned}
 I_c(\tau,\widehat K^{\otimes\ell})
 &=\frac12\sum_w(p_w-p_{\bar w})F_w\\
 &\le\frac12\sum_w|p_w-p_{\bar w}|S(\tau)
   =g_\ell S(\tau).
\end{aligned}                                               \tag{25}
\]

Equations (15) and (25) prove (3) for arbitrary mixed and entangled
inputs, in all ranks. Zero-probability outcomes are omitted by continuity;
no division by an arbitrarily small input eigenvalue occurs.

## 5. Two-use identity and finite exact evaluation

For $\ell=2$, a more informative exact identity is available. Write the
input registers as $A,C$; let $X_A,X_C$ be the fine POVM records from
measuring the indicated register. The nine flag pairs give

\[
 I_c(\tau,\widehat K^{\otimes2})
 =(a^2-e^2)S(\tau)
   +d(a-e)[S(A|X_C)+S(C|X_A)].                              \tag{26}
\]

The $QE$ and $EQ$ terms cancel exactly; $CC$ is self-complementary.
For $QC$, the entropy difference is $S(A|X_C)$; the $EC$ term is its
negative. The other orientation is identical. Because the conditional
$RA$ state after the rank-one measurement of $C$ is pure,

\[
 S(A|X_C)=S(R|X_C)=S(R)-I(R:X_C)\le S(R),                    \tag{27}
\]

and similarly for $S(C|X_A)$. This proves

\[
 I_c(\tau,\widehat K^{\otimes2})
 =g_2 S(\tau)-d(a-e)[I(R:X_A)+I(R:X_C)]\le g_2 S(\tau),     \tag{28}
\]

where $g_2=(a-e)(a+e+2d)=(a-e)(1+d)$.

For every $\ell$, (2) can be evaluated with no matrix eigenvalues:

\[
 g_\ell=\sum_{q>r,\ q+r\le\ell}
 {\ell!\over q!r!(\ell-q-r)!}\,
 d^{\ell-q-r}(a^q e^r-a^r e^q).                             \tag{29}
\]

Here $a>e$, so all displayed summands are positive. The exact certificate
evaluates (29) in rational arithmetic and independently checks it against
the complete $3^\ell$-word total-variation sum for $\ell\le7$.
Its relevant values are approximately

| Logical K4 uses $\ell$ | $g_\ell$ | $1-2g_\ell$ |
|---:|---:|---:|
| 1 | 0.1998419753 | 0.6003160494 |
| 2 | 0.2819972581 | 0.4360054838 |
| 3 | 0.3464336442 | 0.3071327116 |
| 4 | 0.3981340981 | 0.2037318038 |
| 5 | 0.4419912436 | 0.1160175129 |
| 6 | 0.4801467208 | 0.0397065584 |
| 7 | 0.5139424356 | -0.0278848712 |

The JSON certificate contains the exact fractions; its values take
precedence over rounding in this table. Since pure inputs have
$I_c=0=S$ for every channel, the strict positivity of $1-2g_\ell$ for
$\ell\le6$ proves both (7) and its exact equality condition.

For general $\lambda\ge1$, one obtains the rigorous finite-use statement

\[
 T_\lambda(\tau,K^{\otimes\ell})
 \le[1-\lambda(1-g_\ell)]S(\tau).                           \tag{30}
\]

Thus $\lambda\ge(1-g_\ell)^{-1}$ is a sufficient threshold for an
exact zero optimized tilted value. At two uses this threshold is

\[
 {2562890625\over1840162496}=1.392752341475825\ldots.         \tag{31}
\]

## 6. Capacity of the enhancement and an ordinary-Ic interval

The enhancement is degradable because $a\ge e$. An explicit degrading
map sends the receiver's $Q$-branch input to the environment's $E$-branch
with probability $e/a$, sends it to the environment's constant $Q$-flag
with the remaining probability, copies every fine classical $C$-record,
and sends the receiver's erasure flag to that constant $Q$-flag. The
result has exactly (17): the constant $Q$-weight is

\[
 a(1-e/a)+e=a,
\]

the classical weight is $d$, and the quantum $E$-weight is $e$.

From (13),(17), all flag and classical entropies cancel at one use:

\[
 I_c(\rho,\widehat K)=(a-e)S(\rho).                         \tag{32}
\]

For clarity, the needed two-use subadditivity follows directly from
degradability. If $B_1B_2,E_1E_2$ are receiver and environment outputs,
the local degrading maps imply $I(E_1:E_2)\le I(B_1:B_2)$. Therefore

\[
\begin{aligned}
 I_c(\tau,\widehat K^{\otimes2})
 &=I_c(\tau_A,\widehat K)+I_c(\tau_C,\widehat K)
       +I(E_1:E_2)-I(B_1:B_2)\\
 &\le(a-e)[S(\tau_A)+S(\tau_C)]\le2(a-e).
\end{aligned}                                               \tag{33}
\]

The same argument iterates. The maximally mixed product input attains
each $\ell(a-e)$, so the regularized coherent-information formula gives

\[
 Q(\widehat K)=a-e={10117\over50625}=0.1998419753\ldots,
 \quad Q(K)\le a-e.                                         \tag{34}
\]

For the second requested finite-block optimization this supplies only

\[
 0\le C_4^{(2)}:=\max_\tau I_c(\tau,K^{\otimes2})
 \le{20234\over50625}=0.399683950617283\ldots.               \tag{35}
\]

Its exact value remains open. In particular, (5) does not imply
$C_4^{(2)}=0$: an input could have $0<I_c<S/2$.

## 7. Exact limitations and a sharp method gap

The two-use entropy coefficient in (25) is sharp for the enhancement.
Indeed, let

\[
 \tau_Y={I\otimes I+Y\otimes Y\over4}
 ={1\over2}|+Y,+Y\rangle\langle+Y,+Y|
  +{1\over2}|-Y,-Y\rangle\langle-Y,-Y|.                     \tag{36}
\]

It has $S(\tau_Y)=1$. Purify it by the $Y$-basis GHZ state

\[
 |\Psi\rangle={|0\rangle_R|+Y,+Y\rangle
                       +|1\rangle_R|-Y,-Y\rangle\over\sqrt2}.
\]

Every fine measurement vector in (14) lies in the $xz$-plane and has
equal squared overlap with $|+Y\rangle$ and $|-Y\rangle$. On measuring
one local register, tracing the other kills the off-diagonal $R$ entries
because the two untouched $Y$-states are orthogonal. Thus each conditional
$R$-state remains $I/2$, so

\[
 I(R:X_A)=I(R:X_C)=0.
\]

Equation (28) now gives exactly

\[
 I_c(\tau_Y,\widehat K^{\otimes2})=g_2>0.                    \tag{37}
\]

Hence this enhancement and its entropy-pairing envelope alone cannot prove
that the ordinary two-use coherent information of the original $K$ is
zero. Information discarded in the postprocessing (15) must be quantified
to pursue that stronger conclusion.

Nor does (3) prove the global optimized-defect hypothesis H. The
total-variation coefficient is nondecreasing with $\ell$, by discarding
the last classical flag and applying classical data processing. Since
$a>e$, the law of large numbers distinguishes $P^{\otimes\ell}$ and
$\bar P^{\otimes\ell}$, giving $g_\ell\to1$. More explicitly,

\[
 1-g_\ell=\sum_w\min(p_w,p_{\bar w})
 \le\sum_w\sqrt{p_wp_{\bar w}}
       =(d+2\sqrt{ae})^\ell\to0.                            \tag{38}
\]

Thus fixed finite $\lambda$ eventually receives no zero-tilt certificate
from (30). The failure of the sufficient test at $\ell=7$ is not a
positive input witness or a counterexample to any capacity bound.

Finally, $K^{\otimes\ell}$ acts on the product of local four-qubit
singlet spaces. For eight physical qubits the entire spin-zero
multiplicity space has dimension (14), whereas this product subspace has
dimension (4). Equation (6) therefore does not say $a_{8,2}=0$ for the
full eight-qubit variational problem. The original depolarizing-capacity
endpoints and the all-block H remain unchanged.

## 8. Literature connection and reproducibility

The starting cross-field insight is that flags can turn an entropic channel
comparison into a classical hypothesis test. The use of flagged
extensions as capacity upper bounds is established in the literature;
dephrasure channels also show why zero one-use coherent information cannot
be tensorized without proof. We read Leditzky, Leung, and Smith,
*Dephrasure channel and superadditivity of coherent information*,
arXiv:1806.08327 (2018), Sections II--VI and Appendix C. Its two-letter
superadditivity and unambiguous-discrimination approach motivate retaining
the entire flag instrument here. Our theorem (25) is derived above for
the specific exact enhancement; it is not quoted as a theorem of that
paper. For the general enhancement strategy we also read Kianvash,
Fanizza, and Giovannetti, *Bounding the quantum capacity with flagged
extensions*, Quantum **6**, 647 (2022), arXiv:2008.02461, Sections 2--4.
Its general sufficient degradability conditions permit nonorthogonal
quantum flags. Our proof uses an orthogonal-flag extension with an
explicit degrading map; optimizing nonorthogonal flags may help reduce
the postprocessing gap.

Run

```sh
python research_round5/kernel/certify_flag_pairing.py
```

The script reruns all 56 physical dictionary identities, verifies the
refined Pauli/replacement and trine decompositions exactly, evaluates
(29) for $1\le\ell\le16$, and compares it with full word enumeration for
$\ell\le7$. It outputs `flag_pairing_certificate.json`. The entropy
proof is (18)--(25); neither floating-point optimizers nor a finite grid
are used to upper-bound the input optimization.
