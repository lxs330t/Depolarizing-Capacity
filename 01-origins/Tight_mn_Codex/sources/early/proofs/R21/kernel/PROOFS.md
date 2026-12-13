# B21. Actual weighted Gram contraction, parity surgery, and its scale limitation

All logarithms are base 2. Noise is the actual physical channel
\[
\mathcal N_p=(1-p)\operatorname{id}+
\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad \eta=1-\frac{4p}{3}.
\]
The principal range is \(0<p<1/4\). Every construction below uses the actual embedding of a legal code into the **complete** physical singlet, together with its full purification and its whole true Pauli environment. Tensor products of module singlets are used as legal subspaces of the larger complete singlet, never identified with that complete space.

**Status.** The effective \(G_n\) tail is still open. The new results here are an actual fixed-module amplification inequality, an exact all-noise four-spin weighted Gram calculation, and actual obstructions to uniform local-bath or metric-contraction shortcuts. The stronger **B21.8 in HARD_PARITY.md** proves constructive constant amplification at every exact mixed optimizer, without flatness, using support-face stationarity; B21.65–67 extend constant amplification to arbitrary fixed mixed inputs with an explicit moving-marginal correction. No numerical globally optimizing input or new capacity interval is certified.

## B21.1. Parity surgery on any legal flat module

Fix an even module length \(m\), a rank \(r=2^s\ge2\) projector \(P_0\) in \(A_m=M_{m,0}\), and
\[
\alpha=P_0/r,\qquad K=K_{m,p}|_{P_0}.
\]
Choose a logical identification of \(P_0\) with \(s\) qubits. Let \(\mathcal P_s\) denote the \(r^2\) Hermitian logical Pauli matrices, including the identity, without overall phases. Write \(K^c\) for the whole actual complement of this restricted embedded channel.

For \(k\in4\mathbb N\), impose the \(2s\) commuting logical stabilizers
\[
X_b^{\otimes k},\quad Z_b^{\otimes k},\qquad b=1,\ldots,s.
\]
The resulting projector and its normalized state are
\[
\Pi_k=\frac1{r^2}\sum_{U\in\mathcal P_s}U^{\otimes k},
\qquad
\tau_k=\frac{\Pi_k}{r^{k-2}}
=\frac1{r^k}\sum_{U\in\mathcal P_s}U^{\otimes k}.
\tag{B21.1}
\]
The restriction \(k\in4\mathbb N\) eliminates all \(\pm i\) Pauli multiplication phases. In particular the displayed summands form an abelian group of order \(r^2\), and the stabilizer average is a projector. Every nonidentity summand has trace zero, so
\[
\operatorname{rank}\Pi_k=r^{k-2},\qquad
S(\tau_k)=(k-2)\log r.
\tag{B21.2}
\]
Tracing out all but any one module annihilates every nonidentity summand. Therefore
\[
(\tau_k)_{A_i}=\alpha,
\qquad
\Delta:=\sum_iS((\tau_k)_{A_i})-S(\tau_k)=2\log r.
\tag{B21.3}
\]

### Exact full-reference blindness of a whole module

For every traceless single-module Pauli \(U_i\), one of the displayed stabilizers anticommutes with \(U_i\). Since this stabilizer acts as the identity on the range of \(\Pi_k\),
\[
\Pi_k U_i\Pi_k=0.
\]
Expanding an arbitrary single-module operator in the Pauli basis gives
\[
\Pi_k O_i\Pi_k=\frac{\operatorname{Tr}_{P_0}O_i}{r}\Pi_k.
\tag{B21.4}
\]
Let \(W:\mathbb C^{r^{k-2}}\longrightarrow\operatorname{ran}\Pi_k\) be any code isometry. A canonical full purification is
\[
|\Psi\rangle_{RA^k}=r^{-(k-2)/2}\sum_j|j\rangle_R W|j\rangle.
\]
Equation (B21.4) says that every matrix element
\(\langle j|W^\dag O_iW|l\rangle\) is
\(\delta_{jl}\operatorname{Tr}(O_i)/r\). Consequently
\[
\rho_{RA_i}=\rho_R\otimes\alpha,
\qquad
I(R:A_i)=0.
\tag{B21.5}
\]
Every full purification differs by a reference isometry, so the assertion is independent of the canonical choice. Applying the actual channel to the module gives, for its entire receiver output and its entire actual bath,
\[
\boxed{I(R:B_i)=I(R:E_i)=0,\qquad i=1,\ldots,k.}
\tag{B21.6}
\]
This is whole-module quantum-reference blindness, rather than blindness only to a chosen classical reference measurement.

## B21.2. Exact score and whole-bath leakage identities

Set
\[
\sigma=K(\alpha),\quad \epsilon=K^c(\alpha),\quad
C_B=D(K^{\otimes k}(\tau_k)\Vert\sigma^{\otimes k}),\quad
C_E=D((K^c)^{\otimes k}(\tau_k)\Vert\epsilon^{\otimes k}).
\tag{B21.7}
\]
All single-module marginals are the declared \(\sigma,\epsilon\). Thus
\[
S(B^k)=kS(\sigma)-C_B,\qquad
S(E^k)=kS(\epsilon)-C_E.
\tag{B21.8}
\]
Relative-entropy data processing from \(\tau_k\) and \(\alpha^{\otimes k}\) gives
\[
0\le C_B,C_E\le D(\tau_k\Vert\alpha^{\otimes k})=\Delta.
\tag{B21.9}
\]
For every input \(\rho\), with full purification \(R\), define
\[
\ell_K(\rho)=I(R:E),\qquad
t_K(\rho)=S(\rho)-2\ell_K(\rho).
\]
Purity of \(RBE\) gives the useful equivalent expressions
\[
\ell_K(\rho)=S(\rho)+S(E)-S(B),\qquad
t_K(\rho)=2S(B)-2S(E)-S(\rho).
\tag{B21.10}
\]
Substitute (B21.2), (B21.3), and (B21.8) into (B21.10). This proves the exact identities
\[
\boxed{
t_{K^{\otimes k}}(\tau_k)
=k\,t_K(\alpha)+\Delta+2(C_E-C_B),
}
\tag{B21.11}
\]
\[
\boxed{
\ell_{K^{\otimes k}}(\tau_k)
=k\,\ell_K(\alpha)-\Delta+C_B-C_E.
}
\tag{B21.12}
\]
In particular,
\[
-\Delta\le t(\tau_k)-kt(\alpha)\le3\Delta,
\qquad
k\ell(\alpha)-2\Delta\le\ell(\tau_k)\le k\ell(\alpha).
\tag{B21.13}
\]
Hence suppressing every individual whole-module reference correlation need not suppress the whole-bath leakage. The change in score remains only \(O(\log r)\), so this construction does **not** establish an extensive \(G_n\) or refute a sublinear optimized gain bound.

## B21.3. A self-contained weighted quadratic-metric contraction

For a positive state \(\omega\) and a supported operator \(X\), use
\[
g_\omega(X)=\operatorname{Tr}X^\dag\omega^+X,
\tag{B21.14}
\]
where the inverse is taken on the support. For Hermitian \(X\), this is the endpoint Petz/RLD quadratic form. The terminology is not needed in the proof.

**Lemma B21.1.** For a CPTP map \(\Phi\),
\[
g_{\Phi(\omega)}(\Phi(X))\le g_\omega(X).
\tag{B21.15}
\]
If \(\omega'=(1-c)\Phi(\omega)+c\zeta\), with \(0<c<1\) and \(\zeta\) any state, then
\[
g_{\omega'}((1-c)\Phi(X))\le(1-c)g_\omega(X).
\tag{B21.16}
\]

**Proof.** The supported Schur-complement matrix
\[
\begin{pmatrix}
\omega&X\\ X^\dag&X^\dag\omega^+X
\end{pmatrix}\succeq0
\]
remains positive under \(\operatorname{id}_2\otimes\Phi\). Its Schur complement and trace preservation prove (B21.15). To prove (B21.16), multiply this positive output matrix by \(1-c\) and add
\(c\,\operatorname{diag}(\zeta,0)\). The upper-left block is \(\omega'\), the off-diagonal block is \((1-c)\Phi(X)\), and the lower-right trace is \((1-c)g_\omega(X)\). The Schur complement proves the claim, including singular \(\Phi(\omega)\). QED.

The actual channel has the exact decomposition
\[
K=(1-c)\Psi+c\mathcal R_{2^m},\qquad
c=(1-\eta)^m=(4p/3)^m,
\tag{B21.17}
\]
where \(\mathcal R_d(X)=\operatorname{Tr}(X)I_d/d\) and \(\Psi\) is CPTP. Indeed, expand
\(\mathcal N_p=\eta\operatorname{id}+(1-\eta)\mathcal R_2\) on all \(m\) physical spins and single out the term in which every spin is replaced. All remaining coefficients are nonnegative in the declared noise range. This step uses the actual physical weights and the actual embedding.

For \(U\in\mathcal P_s\setminus\{I\}\), define
\[
A_U=K(U/r),\qquad
H_{UV}=\operatorname{Tr}A_U\sigma^{-1}A_V.
\tag{B21.18}
\]
The output \(\sigma\succeq cI/2^m\) is strictly positive. Since \(U/r\) is traceless and
\[
g_\alpha(U/r)=\operatorname{Tr}(U/r)(rI)(U/r)=1,
\]
Lemma B21.1 gives
\[
H_{UU}\le1-c,\qquad
|H_{UV}|\le\sqrt{H_{UU}H_{VV}}\le1-c.
\tag{B21.19}
\]
The last inequality is ordinary Cauchy–Schwarz in the weighted Hilbert space. We have not replaced the true environment by an error-label distribution.

### From the Gram matrix to an explicit Bob total-correlation bound

Linearity and (B21.1) give the exact operator expansion
\[
K^{\otimes k}(\tau_k)-\sigma^{\otimes k}
=\sum_{U\ne I}A_U^{\otimes k}.
\tag{B21.20}
\]
Therefore the actual output endpoint chi-square divergence is
\[
\begin{aligned}
\chi_B^2
&:=\operatorname{Tr}\bigl[K^{\otimes k}(\tau_k)-\sigma^{\otimes k}\bigr]
(\sigma^{-1})^{\otimes k}
\bigl[K^{\otimes k}(\tau_k)-\sigma^{\otimes k}\bigr]\\
&=\sum_{U,V\ne I}(H_{UV})^k
\le(r^2-1)^2(1-c)^k.
\end{aligned}
\tag{B21.21}
\]
The sum on the second line is real and nonnegative; bounding the absolute value of every summand proves the inequality even if some Gram entries are complex.

For completeness, the entropy comparison used next is valid without commutativity:
\[
D(\rho\Vert\omega)\le\log\operatorname{Tr}\rho^2\omega^{-1}
=\log\bigl(1+g_\omega(\rho-\omega)\bigr).
\tag{B21.22}
\]
To prove it, diagonalize \(\rho=\sum_i r_i|i\rangle\langle i|\) and
\(\omega=\sum_j w_j|j\rangle\langle j|\). The numbers
\(v_{ij}=r_i|\langle i|j\rangle|^2\) sum to one. Scalar Jensen gives
\[
\begin{aligned}
D(\rho\Vert\omega)
&=\sum_{ij}v_{ij}\log(r_i/w_j)\\
&\le\log\sum_{ij}v_{ij}(r_i/w_j)
=\log\operatorname{Tr}\rho^2\omega^{-1}.
\end{aligned}
\]
Terms with \(r_i=0\) are omitted. Expanding \(\rho=\omega+(\rho-\omega)\) and using both traces equal to one proves the last equality in (B21.22).

Combining (B21.21), (B21.22), (B21.11), and \(C_E\ge0\), proves the main positive inequality of this branch:
\[
\boxed{
\begin{aligned}
C_B&\le\varepsilon_k:=
\log\left[1+(r^2-1)^2\bigl(1-(4p/3)^m\bigr)^k\right],\\
t_{K^{\otimes k}}(\tau_k)
&\ge k\,t_K(\alpha)+2\log r-2\varepsilon_k.
\end{aligned}}
\tag{B21.23}
\]
All constants are explicit for every fixed physical module, throughout the declared noise range. On a compact interval, replacing \(p\) by \(p_-\) in the contraction factor makes the bound uniform.

### Exactly what the amplification implies about saturation

For example, choose the explicit multiple of four
\[
k_0=4\left\lceil\max\left\{1,
\frac{\ln[(r^2-1)^2/(\sqrt r-1)]}
{-4\ln[1-(4p/3)^m]}
\right\}\right\rceil.
\tag{B21.24}
\]
Then \(\varepsilon_{k_0}\le\frac12\log r\), and
\[
t(\tau_{k_0})\ge k_0t(\alpha)+\log r.
\tag{B21.25}
\]
The legal input \(\tau_{k_0}\) belongs to \(A_{k_0m}\). The inherited operational variational formula consequently gives
\[
R(p)\ge\frac{t_K(\alpha)}m+\frac{\log r}{k_0m}.
\tag{B21.26}
\]
If \(\alpha\) were an exact flat optimizer for \(a_m\), this would rule out
\(R(p)=a_m/m\). For a flat candidate with deficit
\(\delta_m(\alpha)=a_m-t_K(\alpha)\), the valid comparison is instead
\[
t(\tau_k)-ka_m
\ge2\log r-k\delta_m(\alpha)-2\varepsilon_k.
\tag{B21.27}
\]
An actual optimizer has not been proved flat. An unknown small deficit cannot be omitted. Furthermore the explicit \(k_0\) may grow exponentially with \(m\), so this is a fixed-module saturation test, not an effective upper bound on the optimized dyadic gain tail.

## B21.4. Exact weighted Gram for the complete four-spin module

Let
\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|1_L\rangle=
\frac{|t_+\rangle_{12}|t_-\rangle_{34}
+|t_-\rangle_{12}|t_+\rangle_{34}
-|t_0\rangle_{12}|t_0\rangle_{34}}{\sqrt3}.
\tag{B21.28}
\]
These span the **whole** \(A_4\). Set \(\alpha=I_{A_4}/2\), and write
\[
x=\eta,\qquad A=5x^4+2x^2+1,
\qquad A_a=K_{4,p}(\sigma_a/2).
\]
The physical output of \(\alpha\) is scalar on each full spin isotypic space. For \(j=0,1,2\), with physical dimensions \(2,9,5\), those scalar eigenvalues are
\[
s_0=A/16,\qquad
s_1=(1-x^2)(5x^2+3)/48,\qquad
s_2=(1-x^2)^2/16.
\tag{B21.29}
\]
Here the dimensions include every carrier and every multiplicity. The squared Hilbert–Schmidt contributions, with those same full dimensions, are

| logical tangent | \(\operatorname{Tr}(P_{j=0}A_a^2)\) | \(\operatorname{Tr}(P_{j=1}A_a^2)\) | \(\operatorname{Tr}(P_{j=2}A_a^2)\) |
|---|---:|---:|---:|
| \(a=X,Z\) | \(x^4(1+x^2)^2/8\) | \(x^4(1-x^2)^2/8\) | \(0\) |
| \(a=Y\) | \(x^6/2\) | \(0\) | \(0\) |

All cross contributions \(\operatorname{Tr}(P_jA_aA_b)\), \(a\ne b\), vanish. Dividing the table columns by \(s_j\) proves
\[
\boxed{
H=\operatorname{diag}(q_\parallel,q_\perp,q_\parallel),
\quad
q_\parallel=
\frac{2x^4(1+x^2)^2}{5x^4+2x^2+1}
+\frac{6x^4(1-x^2)}{5x^2+3},
\quad
q_\perp=\frac{8x^6}{5x^4+2x^2+1}.
}
\tag{B21.30}
\]

### Reproducible algebraic proof of the table

For transparency, the full finite algebra used to derive the table is recorded here; no fitted interpolation is used as a numerical premise. In computational order \(0000,\ldots,1111\), the only nonzero entries of \(a=|0_L\rangle\) are
\[
a_{0101}=a_{1010}=1/2,\quad
a_{0110}=a_{1001}=-1/2.
\]
Write \(c=\sqrt3|1_L\rangle\). Its nonzero entries are
\[
c_{0011}=c_{1100}=1,\quad
c_{0101}=c_{0110}=c_{1001}=c_{1010}=-1/2.
\]
The exact physical depolarizing update on bit \(b\in\{1,2,4,8\}\), applied successively to the four bits, is
\[
M'_{uv}=
\begin{cases}
\frac{1+x}{2}M_{uv}+\frac{1-x}{2}M_{u\oplus b,v\oplus b},
&u_b=v_b,\\
xM_{uv},&u_b\ne v_b.
\end{cases}
\tag{B21.31}
\]
The four initial matrices are
\((aa^\dag+cc^\dag/3)/2\),
\((ac^\dag+ca^\dag)/(2\sqrt3)\),
\(i(ca^\dag-ac^\dag)/(2\sqrt3)\), and
\((aa^\dag-cc^\dag/3)/2\).

Every such matrix commutes with global \(SU(2)\), and the product physical noise is globally covariant. Restrict to the six computational words of weight two (magnetic weight zero). The total-spin squared matrix there is \(J^2=J_+^\dag J_+\), with
\((J_+)_{u,v}=1\) when a weight-one word \(u\) is contained in the weight-two word \(v\). Its three exact spectral projectors are
\[
Q_0=(J^2-2I)(J^2-6I)/12,\quad
Q_1=-J^2(J^2-6I)/8,\quad
Q_2=J^2(J^2-2I)/24.
\tag{B21.32}
\]
Their ranks are \(2,3,1\). Multiply (B21.31) by these explicit projectors. For \(M_a\) the weight-zero block of the noisy tangent, the full physical trace is
\((2j+1)\operatorname{Tr}(Q_jM_aM_b)\). This gives exactly the displayed table and zero cross terms, while
\(\operatorname{Tr}(Q_j\sigma)/\operatorname{rank}Q_j=s_j\) gives (B21.29). This is a finite polynomial matrix computation of degree at most eight, fully specified by (B21.28)–(B21.32).

`derive_k4_gram.py` reconstructs it symbolically. `verify_kernel.py` independently checks the same physical identities in the exact field \(\mathbb Q(\sqrt3,i)\) at nine distinct rational values of \(x\). Matrix entries in (B21.31) have degree at most four and all trace-table identities have degree at most eight. Nine exact roots therefore certify the all-parameter polynomial identities; this is not a finite-precision extrapolation. No optimization claim is made by either script.

### Strict all-noise contraction and the sharpened parity inequality

Put \(y=x^2\in(0,1)\). Direct algebra gives
\[
1-q_\perp=
\frac{(1-y)(8y^2+3y+1)}{5y^2+2y+1}>0,
\]
\[
1-q_\parallel=
\frac{(1-y)[20y^3(1-y)+4y^3+27y^2+14y+3]}
{(5y+3)(5y^2+2y+1)}>0,
\]
\[
q_\parallel-q_\perp=
\frac{4y^2(1-y)(5y^2+4y+3)}
{(5y+3)(5y^2+2y+1)}\ge0.
\tag{B21.33}
\]
Thus \(0\le q_\perp\le q_\parallel<1\) for the whole declared physical noise range. The diagonal Gram makes (B21.21) exact in the much sharper form
\[
\boxed{
\chi_B^2=2q_\parallel^k+q_\perp^k,
\quad
C_B\le\log(1+2q_\parallel^k+q_\perp^k),
\quad
t(\tau_k)\ge kt(\alpha)+2
-2\log(1+2q_\parallel^k+q_\perp^k).
}
\tag{B21.34}
\]
Unlike ordinary unweighted input enumerators, this coefficient uses the inverse of the **actual noisy physical output**, and it retains the distinct spin-one and spin-zero contributions.

## B21.5. Actual whole-bath leakage can survive every single-module test

For the four-spin module of B21.4, the whole-bath leakage has the explicit lower bound
\[
\ell_{K_{4,p}}(\alpha)\ge p(1-p)h_2(1/3)>0.
\tag{B21.35}
\]
Here is a short independent proof. Measure the purifying logical reference in its logical \(Z\) basis, producing an equiprobable bit \(Z\). The conditional states of physical pair \(12\) are respectively its singlet and its maximally mixed triplet. Consider the actual Pauli bath of that pair, and project onto the one-error sector. For each common Pauli axis the two possible error locations span a two-dimensional sector with matrix
\[
\frac{p(1-p)}3
\begin{pmatrix}1&c_z\\c_z&1\end{pmatrix},
\qquad c_0=-1,\quad c_1=1/3.
\]
Measure its symmetric and antisymmetric vectors and collect all remaining sectors into a third outcome. With \(u=p(1-p)\), the conditional outcome distributions are
\[
P(Y|Z=0)=(0,2u,1-2u),\qquad
P(Y|Z=1)=(4u/3,2u/3,1-2u).
\tag{B21.36}
\]
The one-error flag has the same probability \(2u\) for both inputs. Within that event the conditional binary distributions are \((0,1)\) and \((2/3,1/3)\), so
\[
I(Z:Y)=2u[h_2(1/3)-\tfrac12h_2(1/3)]
=u h_2(1/3).
\]
Reference measurement, bath measurement, and discarding the other bath systems are all lawful data processing. This proves (B21.35) for the full purifier and full true bath.

Use B21.12 with \(r=2\). The actual \(4k\)-spin parity family obeys
\[
\boxed{
I(R:E_i)=0\text{ for every whole four-spin module},\qquad
I(R:E^k)\ge k\,p(1-p)h_2(1/3)-4.
}
\tag{B21.37}
\]
Thus any unconditional inequality bounding whole leakage by a constant times the sum of those individual module mutual informations plus \(o(k)\) is false on actual physical inputs. Correctly conditioned terms such as \(I(R:E_i|E_{<i})\) are not refuted; their sum is exactly the whole leakage.

### Exact physical distance-four certificate

For this family, every physical Pauli of weight at most three has scalar compression to the code. If it touches multiple modules, at least one touched module has only one physical Pauli; the corresponding inner compression is zero because a singlet has no spin-one matrix element within spin zero. If it is wholly in one module, B21.4 makes its inner logical compression scalar after the outer code. These arguments exhaust all weight-at-most-three cases.

The exact distance is four. Direct evaluation in (B21.28) gives
\[
V_4^\dag Z_1Z_2V_4=
\begin{pmatrix}-1&0\\0&1/3\end{pmatrix}
=-\tfrac13I-\tfrac23Z_L.
\tag{B21.38}
\]
Apply this physical weight-two operator in each of two different modules. Single-logical terms vanish by B21.4, so the outer compression is
\[
\tfrac19\Pi_k+\tfrac49\Pi_k Z_{L,1}Z_{L,2}\Pi_k.
\tag{B21.39}
\]
The displayed logical two-body operator commutes with all stabilizers and is nonconstant on the code for \(k\ge4\); its two code eigenvalues are \(\pm1\). Thus the physical weight-four compression has eigenvalues \(5/9,-1/3\). The standard-library verifier independently checks the \(k=4\) case, including rank, all single-module Pauli compressions, and the witness variance \(16/81\).

In particular, the full purifier is independent of the bath of **any physical subset of at most three spins** as well: the adjoint of the channel to that bath subset consists of operators supported on those spins, whose compression is scalar. Whole-bath leakage nevertheless grows linearly as in (B21.37).

## B21.6. The weighted contraction gap cannot be uniform in module length

The strict contraction in B21.23 is physically useful at a fixed module. It cannot be promoted to an input-independent positive contraction gap across all module sizes. This statement also has an explicit actual singlet witness.

Using (B21.28), let
\[
\nu_l=\tfrac12\left(
|0_L\rangle\langle0_L|^{\otimes l}
+|1_L\rangle\langle1_L|^{\otimes l}\right),
\qquad
Z_l=|0_L\rangle\langle0_L|^{\otimes l}
-|1_L\rangle\langle1_L|^{\otimes l}.
\tag{B21.40}
\]
This is a legal rank-two flat input in \(A_{4l}\). Its tangent \(Z_l/2\) has input quadratic metric equal to one. Set
\[
q_l=g_{K_{4l,p}(\nu_l)}(K_{4l,p}(Z_l/2)).
\]
On each four-spin output, measure whether physical pair \(12\) is a singlet. Since
\(P_s=(I-\sum_a\sigma_a\otimes\sigma_a)/4\), and each two-body correlation is attenuated by \(x^2\), the conditional probabilities of that event are
\[
u_0=(1+3x^2)/4,\qquad u_1=(1-x^2)/4.
\tag{B21.41}
\]
The complete measurement produces product Bernoulli distributions \(P_0,P_1\). Quadratic-metric data processing, already proved in B21.15, yields
\[
\begin{aligned}
q_l
&\ge\sum_z\frac{(P_0(z)-P_1(z))^2}{2(P_0(z)+P_1(z))}\\
&=1-2\sum_z\frac{P_0(z)P_1(z)}{P_0(z)+P_1(z)}\\
&\ge1-\sum_z\sqrt{P_0(z)P_1(z)}
=1-z(p)^l,
\end{aligned}
\tag{B21.42}
\]
where
\[
z(p)=\sqrt{u_0u_1}+\sqrt{(1-u_0)(1-u_1)}<1.
\tag{B21.43}
\]
The strict inequality follows from \(u_0\ne u_1\) and equality conditions in Cauchy–Schwarz; in our range \(x>0\). The second inequality uses
\(2ab/(a+b)\le\sqrt{ab}\) for \(a,b\ge0\). This proves
\[
\boxed{q_l\longrightarrow1\text{ at least exponentially fast in }l.}
\tag{B21.44}
\]
It is an actual physical family, and no unweighted norm conversion is used.

### Merely normalized nearoptimality does not restore a uniform gap

This obstruction can coexist with an \(o(N)\) optimization deficit, without assuming flatness of an optimizer. Let \(\alpha_n\) be any exact optimizer for \(a_n\), and put
\[
N=n+4l,\qquad \rho_N=\alpha_n\otimes\nu_l
\quad\text{inside }A_n\otimes A_{4l}\subseteq A_N.
\]
The score is additive on these product inputs. Since \(S(\nu_l)=1\) and \(I(R:E)\le2S(R)=2\),
\[
t(\rho_N)=a_n+t(\nu_l)\ge a_n-3.
\]
Use the inherited, actually proved length reduction
\(0\le a_{j}-a_{j-2}\le32\), exactly \(2l\) times. Then
\[
\boxed{0\le a_N-t(\rho_N)\le64l+3.}
\tag{B21.45}
\]
For the tangent
\(X_N=\alpha_n\otimes Z_l/2\), tensor factorization gives
\[
g_{\rho_N}(X_N)=1,\qquad
g_{K_{N,p}(\rho_N)}(K_{N,p}(X_N))=q_l\ge1-z(p)^l.
\tag{B21.46}
\]
Taking \(l=\lceil c\ln(n+1)\rceil\) produces actual inputs with score deficit \(O(\log N)=o(N)\) while their weighted contraction coefficient approaches one polynomially fast. Thus an assumption of vanishing **normalized** score deficit alone does not imply a uniform contraction coefficient smaller than one.

This does not refute a theorem restricted to exact optimizers, absolute summably small deficits, or a quantitative budget that charges each slow tangent to a suitable weighted score loss. Those are materially stronger hypotheses and remain possible routes to the effective \(G_n\) tail.

## B21.7. Interface to the effective-tail problem

The positive actual structure is now explicit: high-order input parity constraints can cost only \(2\log r\) entropy, become exponentially invisible in Bob's output for a fixed noisy module, and thereby change the score by a computable positive constant. The same high-order correlations can keep the whole bath reference-correlated while every individual module bath is reference-blind.

However, the actual target compares a joint optimizer with **externally reoptimized local inputs** at all scales. B21.23 and B21.34 concern one specified flat module and its lawful parity extension; B21.42–B21.46 show why an input-independent metric gap does not supply that missing comparison. There is no derived bound of the form
\[
\sum_{k=n+2,\,\mathrm{step}\,2}^{2n}
\{2(\mathcal F_{L,k}+D_{L,k})-(\mathcal F_{J,k}+D_{J,k})\}
\le r_n
\]
with effective dyadically summable \(r_n/n\).

The remaining useful question is conditional and deficit-sensitive: can actual high-order modes whose receiver Gram is close to one be charged to their **relative** joint-versus-reoptimized-local score contribution along one compatible deletion/noise history? A uniform contraction over all modes, a sum of unconditional single-module leakage tests, and same-input positive Gram constraints alone cannot provide that answer. The main tail remains open.
