# B19: the dephasing qubit and an actual weighted bath credit

All logarithms in entropies are base 2. The symbol `ln` denotes the natural logarithm. The parameter $p$ is the **total** nonidentity Pauli probability, and every theorem below holds for every $p\in I\Subset(0,1/4)$, with the same formulas. The complete singlet space, the complete input reference, and the whole true environment are retained. This branch does not prove an effective tail for the joint gain or a formula for the capacity.

The binary-SWAP ledger was independently obtained by branches A, B, and C; D independently checked it. The main new physical estimate below concerns the amount of the dephasing qubit that the **actual pair bath** must distinguish. Root and D independently checked its proof and the bath parity calculation. No priority claim is made for the general uncertainty/Doeblin principles.

## B19.1. Model and the two extensions of one marginal

Let $n\ge2$ be even, $A_n=M_{n,0}\subset(\mathbb C^2)^{\otimes n}$, and
\[
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad K_n=\mathcal N_p^{\otimes n}|_{A_n}.
\tag{B19.1}
\]
An arbitrary additional legal input $Z$, processed by a fixed channel $L$, may be included in $A=A_n\otimes Z$. The complete reference $R$ purifies this entire input. Write $B$ for **all** receiver outputs and $E$ for **all** true complementary outputs of $K_n\otimes L$. Thus
\[
t(\tau)=2I(R:B)-3S(R)=S(\tau)-2I(R:E).
\tag{B19.2}
\]
For a physical pair $C=\{i,j\}$ in the first block put
\[
U=\operatorname{Swap}_{ij},\qquad P=\frac{I-U}{2},\qquad Q=\frac{I+U}{2},
\qquad s=\operatorname{Tr}(P\tau).
\tag{B19.3}
\]
The nonselective pinching is
\[
\mathcal M(\rho)=P\rho P+Q\rho Q=\tfrac12(\rho+U\rho U).
\tag{B19.4}
\]
Physical permutation covariance of the actual IID channel is exact:
\[
K_n\operatorname{Ad}_U=\operatorname{Ad}_{U_B}K_n.
\tag{B19.5}
\]
No selective branch intertwining is asserted. The projective input flag $J\in\{0,1\}$, for $P,Q$, and the fair independent random-SWAP coin $W\in\{0,1\}$, for $I,U$, give two different extensions of the same nonselective $RB$ marginal. They are not jointly classical random variables on one assumed state.

For the fixed-reference score $J_R(\rho_{RB})=2I(R:B)-3S(R)$, an arbitrary classical extension $X$ satisfies
\[
J_R(\rho)=\sum_xp_xJ_R(\rho^x)-I(R:X)-2I(R:X|B).
\tag{B19.6}
\]
To verify it, use
$\sum_xp_xI(R:B)_{\rho^x}=I(R:B)_\rho+I(R:X|B)-I(R:X)$
and
$\sum_xp_xS(R)_{\rho^x}=S(R)_\rho-I(R:X)$.
For the fair coin, $I(R:W)=0$, and each branch has score $t(\tau)$, by (B19.5). For the projector flag, normalized branches have their actual pure-reference legal-input scores $t_j$. Consequently
\[
\boxed{t(\tau)=s\,t_0+(1-s)t_1+\Lambda_C(\tau),}
\tag{B19.7}
\]
\[
\boxed{\Lambda_C=2I(R:W|B)_{W}-I(R:J)_{J}-2I(R:J|B)_{J}.}
\tag{B19.8}
\]
Every binary classical MI or CMI in (B19.8) is between 0 and 1, so $-3\le\Lambda_C\le2$. In the successful $P$ branch the pair is a pure singlet tensor factor and may be removed. In the $Q$ branch the canonical spin-1 completion reconstructs exactly the projected input; these are the legal branches of A19's stopped instrument.

## B19.2. One coherent qubit, with the true environment

Use the canonical single-site Stinespring isometry
\[
V_p|v\rangle=\sqrt{1-p}|v\rangle_B|0\rangle_E
 +\sqrt{p/3}\sum_{a=x,y,z}\sigma_a|v\rangle_B|a\rangle_E.
\tag{B19.9}
\]
For the chosen pair, the physical bath has two four-dimensional factors. Let $U_E$ exchange them. Including all other factors and the auxiliary channel,
\[
V U=(U_B\otimes U_E)V.
\tag{B19.10}
\]
The qubit isometry $D_A=P\otimes|0\rangle_F+Q\otimes|1\rangle_F$, followed by $V$, gives the pure state
\[
|\Omega\rangle_{FRBE}
 =|0\rangle_FVP|\psi\rangle_{RA}
  +|1\rangle_FVQ|\psi\rangle_{RA}.
\tag{B19.11}
\]
Measuring $F$ in the $Z$ basis gives exactly the projective flag $J$. In its $X$ basis,
\[
|\Omega\rangle
 =\frac1{\sqrt2}\left(|+\rangle_F|\Psi\rangle_{RBE}
 -|-\rangle_F(U_B\otimes U_E)|\Psi\rangle_{RBE}\right),
\quad |\Psi\rangle=V|\psi\rangle.
\tag{B19.12}
\]
The two outcomes are fair and give exactly the random-SWAP extension, with an irrelevant conditional global minus sign. The full-reference input makes both conditional $RBE$ vectors pure. Their overlap is $\langle\psi|U|\psi\rangle=1-2s$, hence
\[
I(W:RBE)_{W}=h_2(s).
\tag{B19.13}
\]
This follows either from the two nonzero eigenvalues of the mean of two pure vectors or from $S(F)=h_2(s)$ in (B19.11).

Bob-only dephasing has the dilation
\[
|\Omega_B\rangle
 =\frac1{\sqrt2}\left(|+\rangle|\Psi\rangle
 -|-\rangle U_B|\Psi\rangle\right).
\tag{B19.14}
\]
The actual input dephasing differs by a controlled operation on the **whole bath**:
\[
|\Omega\rangle=C_F^X(U_E)|\Omega_B\rangle,
\qquad C_F^X(U_E)=|+\rangle\langle+|\otimes I_E
 +|-\rangle\langle-|\otimes U_E.
\tag{B19.15}
\]
Thus the common coherent qubit is exact, but input spin projection and Bob spin projection are different selective instruments. The physical Pauli weights enter the coupling of $F$ to $E$, not just the abstract covariance relation.

## B19.3. A relative-entropy proof of the bath-credit inequality

Let $\Delta_Z$ dephase $F$ in (B19.11), and set $\omega=\Omega_{FRB}$. Pinching gives the exact relative entropy identity
\[
\begin{aligned}
D(\omega\Vert\Delta_Z\omega)
 &=S(\Delta_Z\omega)-S(\omega)\\
 &=h_2(s)+sS(RB)_0+(1-s)S(RB)_1-S(E)_{\Omega}\\
 &=h_2(s)-I(J:E)_{J}.
\end{aligned}
\tag{B19.16}
\]
The last equality uses the purity of each normalized $RBE$ branch, so $S(RB)_j=S(E)_j$. Relative entropy is finite: the support of a positive matrix lies in the support of its projective pinching.

Measuring $F$ in the $X$ basis sends the second relative-entropy argument to $I_W/2\otimes\Omega_{RB}$. The first argument becomes the actual random-SWAP $WRB$ state. Data processing gives
\[
\boxed{I(W:RB)_{W}\le h_2(s)-I(J:E)_{J}.}
\tag{B19.17}
\]
Combining (B19.13) with the exact chain rule yields the physical bath credit
\[
\boxed{I(W:E\mid RB)_{W}\ge I(J:E)_{J}.}
\tag{B19.18}
\]
Define the nonnegative uncertainty/DPI slack
\[
\delta_C=h_2(s)-I(J:E)_{J}-I(W:RB)_{W}\ge0.
\tag{B19.19}
\]
Then
\[
I(W:E|RB)_{W}=I(J:E)_{J}+\delta_C.
\tag{B19.20}
\]
This is an uncertainty relation with two quantum memories, proved here directly. It is not a joint classical $W,J$ assertion. It compares information within one coherent extension and preserves the true whole environment.

## B19.4. Complete singlets force an explicit actual pair-bath record

Every complete singlet input, including one correlated with $R$ or an auxiliary block, has an $SU(2)$-invariant pair marginal. The physical two-spin representation has spin 0 and spin 1 once each; Schur's lemma therefore gives
\[
\rho_C=\rho_s=sP+\frac{1-s}{3}Q.
\tag{B19.21}
\]
Whenever the respective branch has nonzero probability, its normalized conditional pair input is exactly $P$ or $Q/3$. Endpoint formulas use continuity and the convention that zero-probability entropy terms vanish. No multiplicity of the **remaining** singlet space has been discarded. Write
\[
\eta_0=(\mathcal N_p^c)^{\otimes2}(P),\quad
\eta_1=(\mathcal N_p^c)^{\otimes2}(Q/3),\quad
\eta_s=s\eta_0+(1-s)\eta_1,
\tag{B19.22}
\]
where the complements are the canonical true baths of (B19.9), and define
\[
\chi_p(s)=S(\eta_s)-sS(\eta_0)-(1-s)S(\eta_1),
\qquad e_p(s)=h_2(s)-\chi_p(s).
\tag{B19.23}
\]
These are respectively $I(J:E_C)$ and $H(J|E_C)$ of the actual two-site bath. In particular $0\le e_p(s)\le h_2(s)$. The function $e_p$ is concave in $s\in[0,1]$: the $JE_C$ state is affine in $s$, and conditional entropy is concave. For completeness, introduce a classical mixing flag $D$. Strong subadditivity gives $H(J|E_C)\ge H(J|E_CD)=\sum_dq_d H(J|E_C)_{s_d}$, which is precisely the required concavity.

Let $E_{\bar C}$ denote **all** complementary outputs except this pair bath. The exact chain rule gives
\[
I(J:E)_{J}=\chi_p(s)+I(J:E_{\bar C}|E_C)_{J}.
\tag{B19.24}
\]
Using (B19.13), (B19.20), and (B19.24) in (B19.8) proves the main exact physical decomposition:
\[
\boxed{\Lambda_C=2e_p(s)-\mathcal Q_C,}
\tag{B19.25}
\]
\[
\boxed{\begin{aligned}
\mathcal Q_C={}&2I(W:B)_{W}+I(R:J)_{J}+2I(R:J|B)_{J}\\
 &+2I(J:E_{\bar C}|E_C)_{J}+2\delta_C\ge0.
\end{aligned}}
\tag{B19.26}
\]
The last two terms explicitly retain the nonlocal bath spin record and the quantum uncertainty slack. They are exactly the terms that an analysis of only a small pair marginal would miss. The theorem is valid with arbitrary auxiliary channel $L$, including the other actual noisy singlet block.

### An elementary closed formula from physical bath SWAP parity

Let $Y\in\{+,-\}$ measure $U_E$ on the pair bath, and put
\[
\lambda=1-\frac{4p}{3},\qquad
\beta=\frac{1-\lambda^2}{4}=2\frac p3\left(1-\frac{2p}{3}\right).
\tag{B19.27}
\]
For the two possible pair inputs,
\[
\Pr(Y=-|J=0)=3\beta,\qquad \Pr(Y=-|J=1)=\beta.
\tag{B19.28}
\]
A direct derivation is as follows. Put $a=1-p,q=p/3$, and use $\sum_{r=x,y,z}\sigma_r\otimes\sigma_r=I-4P$. Expanding (B19.9),
\[
V_{p}^{\otimes2\,*}(I_B\otimes U_E)V_p^{\otimes2}
=(a^2+3q^2)I+2q(a+q)\sum_r\sigma_r\otimes\sigma_r.
\tag{B19.29}
\]
Its expectation is $1-6\beta$ on $P$ and $1-2\beta$ on $Q/3$; the odd probabilities are half of one minus these values. Therefore
\[
\chi_p(s)\ge\chi_p^{\rm par}(s)
:=h_2(\beta(1+2s))-s h_2(3\beta)-(1-s)h_2(\beta),
\tag{B19.30}
\]
\[
e_p(s)\le e_p^{\rm par}(s)
:=h_2(s)-h_2(\beta(1+2s))+s h_2(3\beta)+(1-s)h_2(\beta).
\tag{B19.31}
\]
The second function is $H(J|Y)$, so it is concave. All these scalar quantities are elementary explicit functions of the actual $p$, with no selected numerical $p$ criterion.

For an entirely analytic strict credit, $0<3\beta<5/12<1/2$ on the target interval, and
\[
-h_2''(x)=\frac1{(\ln2)x(1-x)}
\ge\frac1{3\beta(1-3\beta)\ln2},\qquad x\in[\beta,3\beta].
\tag{B19.32}
\]
Strong concavity of $h_2$, with endpoint separation $2\beta$, gives
\[
\boxed{\chi_p^{\rm par}(s)
\ge\frac{2\beta}{3(1-3\beta)\ln2}\,s(1-s).}
\tag{B19.33}
\]
At fixed prior away from 0 and 1 the physical record is at least order $p$ as $p\downarrow0$. The generic double-replacement bound of B19.7 below is only order $p^2$.

## B19.5. The exact pair-bath spectrum, including all multiplicities

This section supplies an independently checkable finite formula for $\chi_p(s)$, not just the parity lower bound. Set
\[
a=1-p,\quad q=p/3,\quad c=(1-4s)/3.
\tag{B19.34}
\]
The pair bath is $(\mathbf0\oplus\mathbf1)^{\otimes2}$, because a single Pauli bath has scalar basis vector $0$ and vector basis $x,y,z$. Its Gram matrix is
\[
(G_s)_{ab,cd}=\sqrt{w_aw_bw_cw_d}\,
\operatorname{Tr}[(\sigma_c\sigma_a\otimes\sigma_d\sigma_b)\rho_s],
\quad w_0=a,\ w_x=w_y=w_z=q.
\tag{B19.35}
\]
It is unitarily equal to $\eta_s$. The scalar bath block has basis $00,(xx+yy+zz)/\sqrt3$:
\[
G^{(0)}_s=\begin{pmatrix}
a^2&\sqrt3 aqc\\ \sqrt3 aqc&q^2(1-2c)
\end{pmatrix}.
\tag{B19.36}
\]
There are three identical spin-1 odd blocks,
\[
G^{(1,-)}_s=\begin{pmatrix}
aq(1-c)&2i c\sqrt{aq^3}\\-2i c\sqrt{aq^3}&q^2(1-c)
\end{pmatrix},
\tag{B19.37}
\]
where a common change of sign or phase of the second basis vector changes only the displayed off-diagonal signs. The spin-1 even part has eigenvalue $aq(1+c)$, with multiplicity 3. The spin-2 part has eigenvalue $q^2(1+c)$, with multiplicity 5. Thus the bath dimensions are $2+3\cdot2+3+5=16$, and the trace is
\[
a^2+6aq+9q^2=(a+3q)^2=1.
\tag{B19.38}
\]
Explicitly, its eigenvalues are
\[
u_\pm=\tfrac12\left(a^2+q^2(1-2c)
\pm\sqrt{[a^2-q^2(1-2c)]^2+12a^2q^2c^2}\right),
\tag{B19.39}
\]
\[
v_\pm=\tfrac12\left(q(a+q)(1-c)
\pm\sqrt{q^2(a-q)^2(1-c)^2+16aq^3c^2}\right),
\tag{B19.40}
\]
where $u_\pm$ each have multiplicity 1 and $v_\pm$ each have multiplicity 3, followed by the multiplicity-3 and multiplicity-5 eigenvalues above. Take $0\log0=0$. These formulas specify $S(\eta_s)$ and hence (B19.23) with no numerical diagonalization. At $s=1$, the nonzero eigenvalues are $a^2+3q^2$ once and $2q(a+q)$ three times (rank 4). At $s=0$, there is one nonzero scalar eigenvalue, three nonzero odd-spin-1 eigenvalues, three even-spin-1 eigenvalues, and five spin-2 eigenvalues (rank 12 for $p\in I$). The symbolic certificate checks the whole Gram matrix, its invariant subspaces, traces, endpoints, and parity probabilities.

## B19.6. Averaging and the stopped reward: a common physical background

The total-spin identity on the **complete** singlet space is
\[
\frac1{\binom n2}\sum_C P_C=\pi_n I,
\qquad \pi_n=\frac{n+2}{4(n-1)}.
\tag{B19.41}
\]
For every actual conditional legal input, $\mathbb E_Cs_C=\pi_n$. Averaging (B19.25) and using concavity of $e_p$ gives the finite physical bound
\[
\boxed{\mathbb E_C\Lambda_C\le2e_p(\pi_n)-\mathbb E_C\mathcal Q_C.}
\tag{B19.42}
\]
For the stopped deletion of A19, let $T$ be its first successful pair projection, and $\mathcal H_{r-1}$ the complete pre-step history. Every history has coarse success probability $\pi_n$, so $\mathbb ET=1/\pi_n\le4$. At every history retain its complete conditional reference, its legal original input, the actual channel, and the true bath. Define
\[
\begin{aligned}
\mathcal F_{n,p}(\tau):={}&
2\mathbb E\sum_{r\le T}
\left[e_p(\pi_n)-\mathbb E_{C_r|\mathcal H_{r-1}}e_p(s_{C_r})\right]\\
&+\mathbb E\sum_{r\le T}\mathcal Q_{C_r}\ \ge0,
\end{aligned}
\tag{B19.43}
\]
\[
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n}.
\tag{B19.44}
\]
Each bracket in the first line is nonnegative by concavity. Bounded binary information terms and the geometric tail make every sum integrable. Conditional averaging of (B19.25) gives the **exact** identity
\[
\boxed{\mathcal C(\tau)=\kappa_{n,p}-\mathcal F_{n,p}(\tau).}
\tag{B19.45}
\]
This decomposes the signed stopped cost into a common physical background and explicit nonnegative credits. It neither assumes nor forces the positive cost to vanish. In particular, for any auxiliary channel $L$,
\[
\boxed{0\le v_n(L)-v_{n-2}(L)\le\kappa_{n,p}
\le\frac{2e_p^{\rm par}(\pi_n)}{\pi_n}
\le\frac{2h_2(\pi_n)}{\pi_n}\le8h_2(1/4)<6.491.}
\tag{B19.46}
\]
The last inequality follows since $\frac{d}{dx}[h_2(x)/x]=\log_2(1-x)/x^2\le0$ and $\pi_n\ge1/4$. At $n=2$, $e_p(1)=0$, as it must: the singlet input space is one dimensional. For the diagonal joint value, sequentially delete one pair in each block, using the same allowed auxiliary-channel statement:
\[
0\le b_n-b_{n-2}\le2\kappa_{n,p}.
\tag{B19.47}
\]

For a chosen exact local optimizer, let $D_{\rm loc}=a_{n-2}-\mathbb Et(\tau_H)\ge0$. For a chosen exact joint optimizer, let $D_{\rm joint}=b_{n-2}-\mathbb Et(\tau_{H_1H_2})\ge0$. The joint $\mathcal F_{\rm joint}$ is the sum of the actual conditional credit in its two sequential deletions. The two positive backgrounds cancel:
\[
\boxed{\begin{aligned}
a_n-a_{n-2}&=\kappa_{n,p}-\mathcal F_{\rm loc}-D_{\rm loc},\\
b_n-b_{n-2}&=2\kappa_{n,p}-\mathcal F_{\rm joint}-D_{\rm joint},\\
\mathcal G_n-\mathcal G_{n-2}
&=2(\mathcal F_{\rm loc}+D_{\rm loc})
 -(\mathcal F_{\rm joint}+D_{\rm joint}).
\end{aligned}}
\tag{B19.48}
\]
Different local and joint detailed histories are not identified. Their marginal inputs are not presumed near optimal. Their references are not replaced by smaller purifiers. Equation (B19.48) is exact accounting with physically resolved credits; **it is not yet a bound** on its last line.

The missing physical comparison is now concrete: does joint optimization save a persistent amount of the nonlocal bath spin record, uncertainty slack, Bob coin visibility, reference spin record, or terminal local reoptimization cost? A useful theorem must compensate this saving, perhaps over several lengths, for internally reachable joint near optimizers. The common scalar background and the fact that all individual credits are nonnegative do not compare the credits of two different optimizers. Merely replacing the last line by an assumed contraction factor would add the missing conclusion as a premise.

## B19.7. A second physical bound: actual double replacement

For clarity this independent mechanism is kept separate; it is useful for arbitrary external quantum conditioning, but weaker in small $p$ than the actual singlet bath parity credit.

Put $d_p=4p/3$, $r_p=d_p^2$, and $\mathcal R(X)=\operatorname{Tr}(X)I/2$. The actual channel obeys
\[
\mathcal N_p=(1-d_p)\operatorname{id}+d_p\mathcal R,
\tag{B19.49}
\]
\[
\mathcal N_p^{\otimes2}=r_p\mathcal R^{\otimes2}+(1-r_p)\mathcal H_p,
\quad
(1-r_p)\mathcal H_p=(1-d_p)^2\operatorname{id}^{\otimes2}
 +d_p(1-d_p)(\operatorname{id}\otimes\mathcal R+\mathcal R\otimes\operatorname{id}).
\tag{B19.50}
\]
All coefficients are nonnegative and sum to one. A fair coin $W$ applies SWAP on the chosen input pair. Let $Z_0$ be any untouched quantum conditioning system in an arbitrary compatible initial extension $Z_0RA$. Independently flag the mixture (B19.50) by $S$. In its double-replacement branch, tracing the input pair is invariant under its swap, so $W$ is independent of **joint** $RZ_0B$. The other branch is a channel on $A$. Conditional data processing and the exact flagged expansion prove
\[
\begin{aligned}
I(W:RB|Z_0)
&\le I(W:RBS|Z_0)\\
&=(1-r_p)I(W:RB|Z_0,S=1)\\
&\le(1-r_p)I(W:RA|Z_0).
\end{aligned}
\tag{B19.51}
\]
Here $S$ is an analytical receiver extension; it is not claimed to be an accessible flag of the original channel. This proof uses only the output-state mixture and gives no free operational resource. Subtracting $I(W:B|Z_0)$ by the chain rule gives
\[
\boxed{I(R:W|BZ_0)\le(1-r_p)I(W:RA|Z_0)-I(W:B|Z_0).}
\tag{B19.52}
\]
For the full pure-reference input with no additional quantum conditioning (or on each complete classical stopped history), $I(W:RA)=h_2(s)$. Thus (B19.13) implies
\[
I(W:E|RB)\ge r_ph_2(s),
\quad
\mathbb E_C\Lambda_C\le2(1-r_p)h_2(\pi_n)
-2\mathbb E_CI(W:B)-\mathbb E_C[I(R:J)+2I(R:J|B)].
\tag{B19.53}
\]
It can be combined with B19.4 by taking the better concave envelope. No arbitrary quantum-conditioning replacement of the pure-input $h_2(s)$ identity is used in the stopped theorem.

### Why the orientation of conditional information matters

One cannot instead assume $I(R:W|B)\le\eta I(R:W|A)$ when a channel processes $A$ into the **conditioning** system $B$. A classical counterexample suffices: take independent fair bits $R,W$, let $Y=R\oplus W$, $A=(R,Y)$, and let a channel discard the first component, leaving $B=Y$. Then
\[
I(R:W|A)=0,\qquad I(R:W|B)=1.
\tag{B19.54}
\]
This is a scope obstruction to a generally oriented conditional SDPI, not an actual-singlet near-optimal counterexample. The valid proof (B19.51) contracts information **to** $RB$, with $Z_0$ untouched, and then performs the exact subtraction in (B19.52).

## B19.8. Calibration and limitations

For $n=4$, $\dim A_4=2$, and each physical pair $P_C,Q_C$ has rank one on $A_4$. Every normalized projector branch input is pure and has $t_j=0$, at every physical $p$. Consequently
\[
\Lambda_C(\tau)=t_{4,p}(\tau)\quad\text{for every pair }C.
\tag{B19.55}
\]
At $p=0$, the environment is trivial and $\Lambda_C=I(R:J)\le h_2(s)$. This internal finite calibration prevents interpreting the loose general bound $\Lambda\le2$ as an equality criterion. Numerical checks in the certificate are supplementary; all channel statements above are proved for the full parameter interval.

The retained physical structure is stronger than bare covariance: the complete singlet forces Werner pair marginals; the real Pauli weights give distinct bath parity probabilities; complementary measurements of the same coherent qubit convert that distinguishability into the correct signed ledger credit. Nevertheless, it remains a constant length-reduction theorem. Root's actual slow mode shows that random swaps alone cannot give an $n$-uniform strict mixing theorem. The present inequalities do not exclude that slow mode on internally reachable near optimizers and do not prove a comparison between $\mathcal F_{\rm joint}+D_{\rm joint}$ and $2(\mathcal F_{\rm loc}+D_{\rm loc})$. Effective gain tails, buffered regularization, a new capacity interval, and the final analytic tight rate all remain **OPEN**.

## B19.9. A stronger elementary bath measurement: retain the one-error flag

Branch D independently derived and symbolically checked the following refinement. It can replace the parity lower bound when useful, while the exact envelope $e_p$ in B19.23 remains the main statement.

Measure whether the two canonical bath labels contain exactly one nonidentity Pauli label. Its probability is
\[
q_1=6(1-p)(p/3)=2p(1-p),
\tag{B19.56}
\]
independent of the pair input and of $J$. Indeed every Kraus operator in that sector has squared norm $aqI$ on the physical pair. In each of its three two-dimensional subspaces $\{|0r\rangle,|r0\rangle\}$, the bath Gram block for $\rho_s$ is
\[
aq\begin{pmatrix}1&c\\c&1\end{pmatrix},
\qquad c=(1-4s)/3.
\tag{B19.57}
\]
Measuring odd SWAP parity inside this sector has conditional probability $(1-c)/2$. This equals $1$ on the singlet input and $1/3$ on the triplet input. Keep the sector flag, measure parity only inside the one-error sector, and merge the other sector outcomes. The flag itself is $J$-independent, so its mutual information is exactly the one-error probability times its conditional mutual information. This lawful bath measurement gives
\[
\boxed{\chi_p(s)\ge\chi_p^{(1)}(s)
 :=2p(1-p)\left[
 h_2\!\left(\frac{1+2s}{3}\right)
 -(1-s)h_2(1/3)\right].}
\tag{B19.58}
\]
Equivalently, the first binary entropy may be written as $h_2(2(1-s)/3)$. This formula, including every coefficient, holds on the full parameter interval. The corresponding $h_2(s)-\chi_p^{(1)}(s)$ is a classical conditional entropy and is concave in $s$. It can therefore be substituted in the Jensen/stopping upper bound as an explicitly computable relaxation of $e_p$. The full pair bath can carry additional information in coherent superpositions of different error-count sectors; neither this classical measurement nor the coarser parity measurement replaces that full environment.

## B19.10. The fixed-input joint/local comparison retains a transverse quantum term

The following exact interface was also independently checked by root. Fix any actual input $\tau_{12}$ on $A_n\otimes A_m$, and its marginal $\tau_1$. Delete a chosen pair in the first block. Let $\Lambda_{12}$ be the joint reward, with complete reference purifying $\tau_{12}$, and let $\Lambda_1$ be the marginal reward, with complete reference purifying $\tau_1$ (which can be taken to be $RA_2$). These are different reference systems. Write $B_i,E_i$ for the **whole** outputs of block $i$.

The $W$ state is the fair pair-SWAP input extension and its actual output; the $J$ state is the retained-$n$ projector extension and its actual output. Both have the same nonselective marginal on each input/output system, but remain different extensions. Then
\[
\boxed{\begin{aligned}
\Lambda_{12}-\Lambda_1={}&
 I(W:A_2|A_1)_{W}
 -2I(W:B_2|B_1)_{W}+2I(W:E_2|E_1)_{W}\\
&+2I(J:B_2|B_1)_{J}-2I(J:E_2|E_1)_{J}.
\end{aligned}}
\tag{B19.59}
\]
To prove it, write $t_K=2S(B)-2S(E)-S(A)$ without changing its complete purification. For a covariant fair twirl, every conditional $A,B,E$ entropy equals the untwirled entropy. Thus
\[
t_K(\tau)-t_K(\mathcal M\tau)
=I(W:A)+2I(W:E)-2I(W:B).
\tag{B19.60}
\]
For the projector ensemble,
\[
t_K(\mathcal M\tau)-\sum_jp_jt_K(\tau_j)
=2I(J:B)-2I(J:E)-I(J:A).
\tag{B19.61}
\]
Apply these two identities to the joint channel and to block 1, then subtract and use the MI chain rules. The resulting input projector term is
$-I(J:A_2|A_1)$. It vanishes **because this particular retained-$n$ physical flag is determined by the orthogonal $P,Q$ sectors of $A_1$**: both $I(J:A_1A_2)$ and $I(J:A_1)$ equal $h_2(s)$. An arbitrary measurement flag would not permit this omission. The remaining terms are exactly (B19.59).

The $J$-induced marginal ensemble on $A_2$ is lawful and has barycenter $\tau_2$. Local reoptimization therefore controls
\[
\boxed{I(J:A_2)+2I(J:E_2)-2I(J:B_2)
=\sum_jp_jt_{K_m}(\tau_2^j)-t_{K_m}(\tau_2)
\le a_m-t_{K_m}(\tau_2).}
\tag{B19.62}
\]
This is an **unconditioned** comparison. It does not remove the conditioned $B_1,E_1$ quantities in (B19.59), and does not pay the fair-coin input CMI. Thus the difference of optimized deletion costs requires more than applying a scalar bound to each block.

In the noiseless case $B_i=A_i$ and $E_i$ is trivial. The same orthogonal-sector property gives $I(J:A_2|A_1)=0$, so
\[
\Lambda_{12}-\Lambda_1=-I(W:A_2|A_1)\le0.
\tag{B19.63}
\]
Actual noise changes the conditioning systems in the two complementary extensions. This locates a specific quantum information-flow obstruction; it is not a physical inequality paying it. In particular, using joint nearoptimality to replace the input quantum memory $A_2$ by recoverable $B_2$ would require a proof with reference $RA_1$, whereas the available original leakage concerns only the smaller complete reference of $\tau_{12}$.

## B19.11. An internal actual-domain obstruction to raw marginal-reward domination

This example disproves the overstrong inequality $\Lambda_{12}\le\Lambda_1(\tau_1)$ for all actual inputs, on a whole interval of the actual noise parameter. It does not disprove a claim that retains lawful local reoptimization credit or restricts to joint near optimizers.

Take $n=m=4$ and an orthonormal basis $|0_L\rangle,|1_L\rangle$ of the complete singlet $A_4$. Let
\[
|\Phi_L\rangle_{A_4A_4}
=\frac{|0_L0_L\rangle+|1_L1_L\rangle}{\sqrt2},
\qquad \omega_4=I_{A_4}/2.
\tag{B19.64}
\]
The joint input and every normalized input-projector branch are pure. Hence their $t$ scores are zero at every actual $p$, and $\Lambda_{12}=0$. The local marginal is $\omega_4$; by B19.55, $\Lambda_1=t_{4,p}(\omega_4)$.

We now bound this local score without a numerical parameter criterion. Root supplied the following sharper elementary route for proving its sign. Put $d=4p/3$. Equation (B19.49) says that the actual $\mathcal N_p$ is a degraded version of a flagged erasure channel $\mathcal E_d$: replace its erasure output by $I/2$ and leave its unerased qubit unchanged. Coherent information is monotone under receiver postprocessing, so
\[
I_c(\tau,K_4)\le I_c(\tau,\mathcal E_d^{\otimes4}).
\tag{B19.65}
\]
Every single physical qubit of any $\tau$ on $A_4$ is maximally mixed and has entropy 1. After tracing out one qubit, the three remaining spins have only the spin-$1/2$ carrier coupled to that qubit into a fixed singlet. The complete multiplicity is $M_{3,1/2}\cong A_4$. Thus, for each cut, a fixed isometry identifies the three-site marginal with
\[
\rho_{\rm three}\cong(I_2/2)\otimes W\tau W^\dagger,
\qquad S(\rho_{\rm three})=1+S(\tau).
\tag{B19.66}
\]
No input eigenvalue assumption enters this identity. The certificate checks the equivalent exact Kraus identity $K_j^\dagger K_k=\delta_{jk}I_{A_4}/2$ for the partial-bra Kraus operators of every removed physical site.

For a retained subset $S$, the flagged erasure coherent information averages $S(\tau_S)-S(\tau_{S^c})$ with weight $(1-d)^{|S|}d^{4-|S|}$. The size-2 terms cancel with their complements. The size-4/0 and size-3/1 terms give exactly
\[
\begin{aligned}
I_c(\tau,\mathcal E_d^{\otimes4})
&=\left[(1-d)^4-d^4
 +4d(1-d)^3-4d^3(1-d)\right]S(\tau)\\
&=(1-6d^2+4d^3)S(\tau).
\end{aligned}
\tag{B19.67}
\]
Consequently
\[
t_{4,p}(\tau)\le (1-12d^2+8d^3)S(\tau).
\tag{B19.68}
\]
The scalar coefficient has derivative $-24d(1-d)<0$ for $0<d<1$. At $p=63/256$, hence $d=21/64$, its exact value is $-307/32768$. Thus, throughout the whole interval $p\in[63/256,1/4)$,
\[
\boxed{a_4(p)=0,\qquad
t_{4,p}(\omega_4)\le-307/32768,\qquad
\Lambda_{12}-\Lambda_1\ge307/32768>0.}
\tag{B19.69}
\]
The local maximum equals zero because every pure legal input has score zero, and (B19.68) makes every mixed input's score negative in this interval. This does not determine the joint maximum $b_4$.
This is a fixed small-block, actual physical input, not an external-memory construction. Nevertheless, it is **not** certified joint-near-optimal, and its bad marginal score creates a lawful local deficit that can pay the displayed gap. It rules out removing local reoptimization from the bridge, and leaves the intended near-optimal credit comparison open.
