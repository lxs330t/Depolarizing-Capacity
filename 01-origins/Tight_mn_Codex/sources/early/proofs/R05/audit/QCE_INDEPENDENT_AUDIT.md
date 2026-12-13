# Independent audit of the flagged enhancement and the finite plateau

This is the exact physical-postprocessing comparison proved first in the
round. The later conditional entropy comparison in
CONDITIONAL_QUADRATIC_AUDIT.md strengthens the six-use plateau here to
twenty-five uses, and the restricted physical rate upper bound to
\(220639/8100000\). The stronger comparison is an information order; its
trine step is not a physical postprocessing.

All entropies and logarithms have base two. This note independently audits the
Round-5 construction; its numerical constants are recomputed by
`certify_qce_independent.py` using exact rational arithmetic. The entropy arguments
below are mathematical proofs, rather than statements inferred from numerical
optimization.

## 1. Scope and frozen notation

The physical channel is the qubit depolarizing channel with total Pauli error
probability $1/5$. Its Bloch multiplier is $11/15$. The operational target is
one-way Alice-to-Bob distillation, equivalently the regularized quantum capacity
of this fixed channel, with asymptotically vanishing global error.

The channel $K=K_4$ has one complete logical qubit as input. It is the exact
four-physical-qubit singlet multiplicity channel. An input to $K^{\otimes\ell}$
may have arbitrary rank and arbitrary coherences across its $\ell$ logical
qubits. It occupies only the product of four-qubit singlet spaces, a proper
subspace of the full $4\ell$-qubit singlet space. In particular the dimensions
for eight physical qubits are $4$ and $14$, respectively.

For an input state $\tau$, put

\[
 S=S(\tau),\qquad I_c(\tau,M)=S(M\tau)-S(M^c\tau),\qquad
 T_2(\tau,M)=2I_c(\tau,M)-S(\tau).
\]

The one-use Round-4 theorem $I_c(\rho,K)\le-S(\rho)/50$ remains valid.
The present proof does not assume that theorem tensorizes.

## 2. Exact physical-to-enhanced-channel dictionary

Let $D=50625$. The original receiver channel has three independent flags with
probabilities $22285/D,24960/D,3380/D$. Its normalized first branch is

\[
 L_0(\rho)=\frac{21029\rho+580X\rho X+96Y\rho Y+580Z\rho Z}{22285}.
\]

For $u=x,z$, let $\Delta_u(\rho)=(\rho+\sigma_u\rho\sigma_u)/2$, and let
\(\mathcal R(\rho)=\operatorname{Tr}(\rho)I/2\). Direct comparison of the four
Pauli coefficients gives the exact identity

\[
 L_0=\frac{19965\operatorname{id}+968\Delta_x+968\Delta_z+384\mathcal R}{22285}.
 \tag{1}
\]

For example the identity coefficient is $19965+484+484+96=21029$,
the $X,Z$ coefficients are $484+96=580$, and the $Y$ coefficient is $96$.
Thus $1$ holds on every operator, including off-diagonal matrix units.

The normalized trine effects are

\[
 F_i=\frac{I+s\mathbf n_i\cdot\boldsymbol\sigma}{3}
     =sG_i+(1-s)I/3,
 \quad G_i=\frac{I+\mathbf n_i\cdot\boldsymbol\sigma}{3},
 \quad s=121/160.
 \tag{2}
\]

The three unit vectors $\mathbf n_i$ lie in the (xz) plane and sum to zero.
Every $G_i$ has rank one. The complete dephasing maps also admit rank-one
measure-and-prepare implementations. Revealing their measurement results to
the receiver, and revealing all independent mixture coins, enhances the
receiver to the channel

\[
 \widehat K=a\operatorname{id}\ \oplus\ d\mathcal C\ \oplus\ e\mathcal E,
 \quad
 (a,d,e)=\frac{(19965,20812,9848)}{D}.
 \tag{3}
\]

Here $\mathcal E$ is a constant channel, and $\mathcal C$ records the fine
outcomes of one rank-one POVM. Its seven fine outcomes consist of the two
$X$-basis outcomes, the two $Z$-basis outcomes, and the three sharp-trine
outcomes; the corresponding measurement-type weights are (968,968,18876),
normalized by $20812$. Retaining the fine records is essential.

There is an explicit receiver postprocessing taking $3$ back to the original
channel. From a quantum flag it keeps the qubit in the old spin-zero branch.
From a basis-measurement outcome it prepares that basis state in spin zero.
From a sharp-trine outcome it produces the old spin-one trit. From an erasure
flag it selects, with probabilities proportional to (384,6084,3380), the old
spin-zero maximally mixed qubit, a uniform spin-one trit, or the spin-two
constant. The spin-one coefficients reconstructed this way are exactly

\[
 \frac{18876}{D}G_i+\frac{6084}{3D}I
 =\frac{8320I+6292\mathbf n_i\cdot\boldsymbol\sigma}{D}.
\]

Thus $K=\mathcal P\circ\widehat K$ for a genuine CPTP map $\mathcal P$.
For a purifier $R$ of an arbitrary input, coherent information is

\[
 I_c(\tau,M)=I(R:B)-S(R).
\]

Data processing of mutual information proves

\[
 I_c(\tau,K^{\otimes\ell})
 \le I_c(\tau,\widehat K^{\otimes\ell})
 \qquad\text{for every input and every }\ell.
 \tag{4}
\]

No assertion about the original complementary channel being measured is
needed. The enhancement is on the receiver side.

## 3. A rank-one measurement is exactly self-complementary

Write a fine POVM effect as $G_x=|v_x\rangle\langle v_x|$, so
$\sum_xG_x=I$. The isometry

\[
 V_{\mathcal C}|\psi\rangle
 =\sum_x|x\rangle_B|x\rangle_E\langle v_x|\psi\rangle
\]

has identical receiver and environment marginals. This is exact for an
arbitrary rank-one POVM; it does not require orthogonal measurement vectors.
The direct-sum channel in $3$ can put its independent coarse flag at both
outputs. Its complementary branches then exchange quantum and erasure
flags and leave the classical branch fixed.

## 4. The exact two-use identity

Purify $\tau_{AC}$ as $\psi_{RAC}$, and define

\[
 x=I(R:X_A),\qquad y=I(R:X_C),
\]

where $X_A,X_C$ denote the fine outcomes of $\mathcal C$ on their respective
input qubits. Conditioning a pure state on a rank-one outcome leaves the
unmeasured systems pure. Consequently

\[
 \begin{aligned}
 I(R:AC)&=2S,\\
 I(R:A)+I(R:C)&=2S,\\
 I(R:AX_C)&=2S-y,\\
 I(R:X_AC)&=2S-x,\\
 I(R:X_AX_C)&=S.
 \end{aligned}
 \tag{5}
\]

For example, for each outcome $z$ of the $C$-measurement, the state on
(RA) is pure. Therefore

\[
 \begin{aligned}
 I(R:AX_C)
 &=I(R:X_C)+\sum_zp_zI(R:A)_{\psi_z}\\
 &=y+2\sum_zp_zS(R)_{\psi_z}
 =y+2(S-y)=2S-y.
 \end{aligned}
\]

Flag probabilities are independent of the input and of $R$. Summing their
nine mutual-information contributions using $5$ gives the exact equality

\[
 I_c(\tau,\widehat K^{\otimes2})
 =(a-e)(1+d)S+d(e-a)(x+y).
 \tag{6}
\]

Since $a>e$ and $x,y\ge0$, $4$ and $6$ prove

\[
 I_c(\tau,K^{\otimes2})\le c_2 S(\tau),\qquad
 c_2=\frac{722728129}{2562890625}=0.2819972580\ldots .
 \tag{7}
\]

It follows that

\[
 \boxed{T_2(\tau,K^{\otimes2})
 \le-\frac{1117434367}{2562890625}S(\tau).}
 \tag{8}
\]

Pure inputs have $I_c=0$ for every channel. All mixed inputs have positive
entropy, so $8$ proves the full fifteen-real-parameter optimization exactly:

\[
 \max_\tau T_2(\tau,K^{\otimes2})=0,
 \qquad\text{the maximizers are exactly all pure inputs.}
\]

The same proof supplies zero maximum whenever
$\lambda\ge1/(1-c_2)$ for the objective
$T_\lambda=\lambda I_c-(\lambda-1)S$.

## 5. An all-use inequality and six-use zero region

Let $w\in\{Q,C,E\}^{\ell}$ be a flag word, with product probability (P(w)).
Measure all $C$-positions and retain their fine record $z$. The residual
state on $R,Q,E$, conditioned on $z$, is pure. Define

\[
 f_w=\sum_zp_z\bigl[S(Q)_{z}-S(E)_{z}\bigr].
\]

Let $\bar w$ exchange $Q,E$ and leave the $C$-positions fixed. Both words
condition on exactly the same measurement, so

\[
 f_{\bar w}=-f_w.
\]

Araki--Lieb for the conditional pure states, followed by concavity of the
reference entropy, proves

\[
 |f_w|\le\sum_zp_zS(R)_z\le S(R)=S(\tau).
\]

Pairing $w,\bar w$ in the average coherent information now gives

\[
 \begin{aligned}
 I_c(\tau,K^{\otimes\ell})
 &\le\sum_wP(w)f_w\\
 &\le\frac12\sum_w|P(w)-P(\bar w)|\,S(\tau)
 =\chi_\ell S(\tau).
 \end{aligned}
 \tag{9}
\]

Thus $\chi_\ell$ is a classical total-variation distance, although the input
and all intermediate unmeasured systems may be arbitrarily entangled.
Because $a>e$, it has the exact lazy-walk formula

\[
 \chi_\ell=\Pr\{Z_1+\cdots+Z_\ell>0\}
           -\Pr\{Z_1+\cdots+Z_\ell<0\},
 \quad\Pr\{Z=1,0,-1\}=(a,d,e).
 \tag{10}
\]

The independent Fraction recurrence certifies

| Uses of $K_4$ | $\chi_\ell$, shown approximately | $\max T_2=0$ certified? |
|---:|---:|:---:|
| 1 | 0.1998419753 | Yes |
| 2 | 0.2819972581 | Yes |
| 3 | 0.3464336442 | Yes |
| 4 | 0.3981340981 | Yes |
| 5 | 0.4419912436 | Yes |
| 6 | 0.4801467208 | Yes |
| 7 | 0.5139424356 | No conclusion |

In particular

\[
 \chi_6=
 \frac{8082843768146789348659786369}{16834112196028232574462890625}<\frac12,
\]

and 

\[
 \boxed{\max_\tau T_2(\tau,K_4^{\otimes\ell})=0
        \quad(1\le\ell\le6).}
 \tag{11}
\]

The six-use statement concerns arbitrary inputs on the entire 64-dimensional
product space; it is not a product-input statement.

The seventh coefficient exceeding one half is only a failure of this
certificate. It is not a positive coherent-information or positive-(T_2)
construction. Moreover $\chi_\ell\to1$: if $P=(a,d,e)$ and
$P'=(e,d,a)$, then

\[
 1-\chi_\ell
 =\sum_w\min\{P^{\otimes\ell}(w),P'^{\otimes\ell}(w)\}
 \le\bigl(d+2\sqrt{ae}\bigr)^\ell\longrightarrow0.
 \tag{12}
\]

The strict inequality $d+2\sqrt{ae}<a+d+e=1$ follows from $a\ne e$.
Consequently $9$ cannot certify an all-length zero region at any fixed finite
$\lambda$.

## 6. Degradability and its precisely restricted consequence

For $3$, $a\ge e$. A degrading map routes the quantum output to the
environmental erasure branch with probability $e/a$, keeps its remaining
weight (a-e) as a constant environmental quantum-flag output, routes the
receiver's erasure branch to that same constant output, and copies all
classical records. The probabilities of the two environmental nonclassical
flags are therefore $e$ and $a-e+e=a$, as required.

The enhanced channel is degradable, and its one-use coherent information is

\[
 I_c(\rho,\widehat K)=(a-e)S(\rho).
\]

One may see its additivity directly. For any $\ell$-input state, the entropy
identity is

\[
 I_c(\tau,\widehat K^{\otimes\ell})
 =\sum_iI_c(\tau_i,\widehat K)+\mathfrak T_E-\mathfrak T_B,
\]

where $\mathfrak T_X=\sum_iS(X_i)-S(X_1\cdots X_\ell)$ is total correlation.
The local degrading maps and relative-entropy data processing give
$\mathfrak T_E\le\mathfrak T_B$. Thus the maximum is at most
$\ell(a-e)$, and maximally mixed product inputs attain equality. The usual
regularized coherent-information capacity formula consequently gives

\[
 Q(K_4)\le Q(\widehat K)=a-e=\frac{10117}{50625}.
 \tag{13}
\]

For codes restricted to these four-qubit blocks this is the physical-qubit
rate upper bound $10117/202500=0.0499604938\ldots$. It is not an upper bound
on unrestricted coding through the original physical depolarizing channel.

## 7. Sharpness and the information lost by the comparison

Every fine POVM vector in this refined enhancement lies in the (xz) plane.
Consider

\[
 \tau_Y=\tfrac12|{+y,+y}\rangle\langle{+y,+y}|
       +\tfrac12|{-y,-y}\rangle\langle{-y,-y}|.
\]

It has entropy one. A purification is a GHZ state in the $Y$ basis.
Every local fine measurement is unbiased with respect to both $Y$-eigenstates,
so $I(R:X_A)=I(R:X_C)=0$. Equation $6$ therefore attains
$I_c(\tau_Y,\widehat K^{\otimes2})=c_2>0$. The constant in $7$ is sharp for
the enhanced channel itself. Merely improving entropy-cone bookkeeping on
this comparison channel cannot prove $\max I_c(K_4^{\otimes2})=0$.

For any Stinespring isometry of the receiver postprocessing,
$V:B_{\rm enh}\to B_{\rm orig}Z$, data processing has the exact loss identity

\[
 I_c(\tau,\widehat K^{\otimes\ell})-I_c(\tau,K^{\otimes\ell})
 =I(R:Z\mid B_{\rm orig}).
\]

A sharper converse must retain some of this lost information, for example
the unflagged Pauli mixing and the noise in the original trine branch.

## 8. Audit verdict

The full-input finite plateau $11$, the two-use entropy gap $8$, and the
restricted capacity upper bound $13$ are mathematically proved. No lower
bound on $Q(K_4)$ has been obtained here. The ordinary two-use maximum
$\max I_c(K_4^{\otimes2})$, the full eight-qubit singlet optimization, the
all-block optimized correlation hypothesis H, and the tight capacity of the
original depolarizing channel are not settled by these arguments.

The independently audited `PURE_BOUNDARY.md` additionally excludes positive
ordinary coherent information for every two-input state with
$0<1-\lambda_{\max}\le2^{-225}$; that theorem leaves the interior unresolved.
