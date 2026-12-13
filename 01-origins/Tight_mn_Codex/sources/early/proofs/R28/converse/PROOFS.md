# Round 28 · Agent B: nonlocal converse audit and two exact barriers

Date: 2026-10-24. Status: proved finite-dimensional statements and a reviewed interface; **no effective vanishing bound for the actual singlet `G_n` was proved**. A subsequent positive actual-channel certificate transfer is proved in the companion `ROBUST_EXTRACTION.md`: approximate bath input effects yield a robust lower bound on actual extracted curvature, with an error depending only on the record size. All logarithms are base two. The examples below are not counterexamples for the actual depolarizing singlet channel. They rule out generic methods that ignore its physical structure. No priority claim is made.

## B28.0 Fixed target and audit of previous results

For the actual channel `K_n=N_p^{tensor n} Ad(V_n)`, with the full even-spin singlet input and the full true environment, write

\[
t_F(\rho)=2I_c(F,\rho)-S(\rho)
=2S(F\rho)-2S(F^c\rho)-S(\rho),\qquad
 a(F)=\max_\rho t_F(\rho).
\tag{B28.1}
\]

For a joint input `tau`, the exact two-sided target is

\[
g_n(\tau)=2\Delta\ell(\tau)-I(A_1:A_2)_\tau
-\delta_1-\delta_2,
\quad \delta_i=a_n-t_{K_n}(\tau_i),\quad G_n=\max_\tau g_n(\tau).
\tag{B28.2}
\]

The two marginal regrets must remain: a joint optimizer need not have locally optimizing marginals. Previous proof interfaces checked in this round:

- R23 `regret/PROOFS.md`, C23.40–43: the correct operator dual has `sup_(x,y) inf_z lambda_max`, with Bob's logarithm `z` allowed to adapt; a fixed local optimizing output is insufficient.
- R25 `kernel/PROOFS.md`, §§2a–2b: maximal perspective/RLD preservation by the full complement does not imply Umegaki-relative-entropy preservation. The actual signed testing/BKM difference is the target.
- R26 `REPORT.zh.md`, §§6–9: classical local optimality does not admit a free arbitrary-quantum-memory lift.
- R27 `REPORT.zh.md`, §§6–11: actual `k`-site support pays branch external reoptimization; the sufficiency of cheap physical cuts has not been proved.

The following statements explain why generic nonlocal resource replacements and degradability-based additivity do not supply the missing bridge.

## B28.1 A short erasure illustration of the already-known nonadditivity barrier

**Internal provenance.** The general obstruction “degradable, and even Hadamard, does not make `t` additive” was already proved in Round 16, `reoptimization/PROOFS.md` C8 (and independently checked in `audit/PROOFS.md`, around line 195), using a qubit phase-flip/Hadamard channel and a five-use separable input. This section is a shorter exact erasure/code illustration and an independent check of the direct-converse distinction. It must not be counted as a newly discovered barrier.

### B28.1.1 One and two uses of an erasure channel

For a `d`-dimensional input, define the erasure channel and one true complement by

\[
\mathcal E_{d,q}(\rho)=(1-q)\rho\oplus q|e\rangle\langle e|,
\qquad
\mathcal E_{d,q}^c(\rho)=q\rho\oplus(1-q)|e\rangle\langle e|.
\tag{B28.3}
\]

For `0<=q<=1/2`, the channel is degradable: when Bob has data, erase it with probability `1-q/(1-q)` and retain it with probability `q/(1-q)`; when Bob has an erasure, output an erasure. The resulting data probability is `q`, so the resulting map is exactly the complement. An equivalent description is to apply an additional erasure channel with erasure probability `(1-2q)/(1-q)` to the data sector.

Direct entropy evaluation gives

\[
I_c(\mathcal E_{d,q},\rho)=(1-2q)S(\rho),
\qquad
a(\mathcal E_{d,q})=\max\{0,(1-4q)\log d\}.
\tag{B28.4}
\]

For *every* two-use input `rho_12`, the two independent erasure flags give

\[
\begin{aligned}
S(B_1B_2)&=2h_2(q)+(1-q)^2S(\rho_{12})
+q(1-q)[S(\rho_1)+S(\rho_2)],\\
S(E_1E_2)&=2h_2(q)+q^2S(\rho_{12})
+q(1-q)[S(\rho_1)+S(\rho_2)].
\end{aligned}
\]

Consequently

\[
I_c(\mathcal E_{d,q}^{\otimes2},\rho_{12})
=(1-2q)S(\rho_{12}),
\quad
a(\mathcal E_{d,q}^{\otimes2})
=\max\{0,2(1-4q)\log d\}.
\tag{B28.5}
\]

In particular both maxima are zero for `q>=1/4`.

### B28.1.2 A completely explicit three-qutrit code

Use the known Cleve–Gottesman–Lo three-qutrit erasure code. Over the field `F_3`, define the normalized isometry

\[
|j_L\rangle=\frac1{\sqrt3}\sum_{x\in\mathbb F_3}
|x,x+j,x+2j\rangle,
\qquad j\in\mathbb F_3.
\tag{B28.6}
\]

These three vectors are orthonormal. For each individual physical qutrit `i`, tracing the other two coordinates gives

\[
\operatorname{Tr}_{\bar i}|j_L\rangle\langle k_L|
=\delta_{jk}\frac{I_3}{3}.
\tag{B28.7}
\]

For example, retaining coordinate 1 forces equality of the other two coordinates:
`x+j=y+k`, `x+2j=y+2k`; subtraction yields `j=k`, then `x=y`. The other retained coordinates give the same conclusion. Thus for

\[
|\Psi\rangle_{R123}=\frac1{\sqrt3}\sum_j|j\rangle_R|j_L\rangle,
\quad \rho_{123}=\frac13\sum_j|j_L\rangle\langle j_L|,
\]

one has `rho_Ri=I_R/3 tensor I_i/3` and `S(rho_123)=log 3`.

For an erasure pattern `T`, the conditional reference–receiver coherent information is

\[
I_c(T)=S(\rho_{T^c})-S(\rho_T).
\tag{B28.8}
\]

If `|T|=0`, it equals `log 3`. If `|T|=1`, purity of `R123` and (B28.7) give
`S(T^c)=S(RT)=2 log 3`, `S(T)=log 3`, so it again equals `log 3`. By complementary patterns, the values for `|T|=2,3` are `-log 3`. The actual flags cancel between receiver and environment. Therefore

\[
\begin{aligned}
I_c(\mathcal E_{3,q}^{\otimes3},\rho_{123})
&=\bigl[\Pr\{|T|\le1\}-\Pr\{|T|\ge2\}\bigr]\log3\\
&=(1-6q^2+4q^3)\log3,
\\
t_{\mathcal E_{3,q}^{\otimes3}}(\rho_{123})
&=(1-12q^2+8q^3)\log3.
\end{aligned}
\tag{B28.9}
\]

At the exact parameter `q=3/10`,

\[
t_3(\rho_{123})=\frac{17}{125}\log3>0,
\qquad a_1=a_2=0,
\tag{B28.10}
\]

although the channel is degradable. Padding with a fourth independent pure qutrit costs zero score, hence

\[
a(\mathcal E_{3,3/10}^{\otimes4})
-2a(\mathcal E_{3,3/10}^{\otimes2})
\ge\frac{17}{125}\log3>0.
\tag{B28.11}
\]

Thus even a dyadic score gain can be positive for a degradable channel, while its one-use and two-use score maxima are exactly zero. This example uses ordinary qutrit erasure inputs; it is **not** an input in our actual singlet problem and does not disprove a depolarizing-singlet tail bound.

### B28.1.3 The ordinary coherent-information converse survives

The invalid inference is `degradable => additive a(F)`, not the ordinary degradable-capacity theorem. For every channel,

\[
I_c(F,\rho)\le S(\rho)
\quad\Longrightarrow\quad t_F(\rho)\le I_c(F,\rho).
\tag{B28.12}
\]

For a product of degradable channels, the ordinary coherent-information maximum is additive. For erasure channels this can also be checked by the usual receiver-to-environment data processing: for any two input blocks,

\[
I_c(F_1\otimes F_2,\tau)
=I_c(F_1,\tau_1)+I_c(F_2,\tau_2)
+I(E_1:E_2)-I(B_1:B_2)
\le I_c(F_1,\tau_1)+I_c(F_2,\tau_2).
\]

Hence

\[
a(\mathcal E_{d,q}^{\otimes N})
\le N(1-2q)\log d,\qquad0\le q\le1/2.
\tag{B28.13}
\]

More generally, if a degradable extension `Ftilde` satisfies `F=Tr_flag Ftilde`, then Bob data processing and (B28.12) give

\[
a(F^{\otimes N})\le\max_\rho I_c(\widetilde F^{\otimes N},\rho)
=N\max_\rho I_c(\widetilde F,\rho).
\tag{B28.14}
\]

This is a valid direct global converse. Its tightness against actual achievable rates is a separate issue. It does not require additive maxima of `t`.

## B28.2 A single classical environmental bit can have arbitrarily large branch external-regret cost

**Internal comparison.** Round 23 already established that scalar input effects do not pay external branch optimization for free (`regret/PROOFS.md` C23.4), and that one binary actual global cut can create extensive posterior quantum geometry (`audit/PROOFS.md` D23.7). The latter statement concerns actual posterior correlation, not the branch-optimum deficit computed below. This section gives a different, fully explicit generic-channel illustration with a one-bit record and exactly zero matched price for every input. It is not an additional counterexample for the actual singlet channel and no claim of literature priority is made.

### B28.2.1 Channel and true Stinespring dilation

Let the input be `A=L D`, with `dim L=2`, `dim D=d`. Let `D_B^+=D_B directsum span{|e>}` and similarly `D_E^+`. Define

\[
U|l\rangle_L|\psi\rangle_D
=\frac1{\sqrt2}|l\rangle_{L_B}|l\rangle_{L_E}
\bigl(|\psi\rangle_{D_B}|e\rangle_{D_E}
+|e\rangle_{D_B}|\psi\rangle_{D_E}\bigr).
\tag{B28.15}
\]

`U` is an isometry. The Bob channel is

\[
F=\Delta_L\otimes\mathcal E_{d,1/2}.
\]

Swapping the entire Bob and environment outputs leaves (B28.15) unchanged. Thus the declared true complement equals `F` up to identification of its spaces, and for **all** input states,

\[
I_c(F,\rho)=0,\quad t_F(\rho)=-S(\rho),\quad a(F)=0.
\tag{B28.16}
\]

In particular every pure input is an exact global maximizer.

### B28.2.2 An efficient two-outcome diagonal instrument

Let `Pi_D` denote the projector onto the data sector of `D_E^+`. On the actual environment use the orthogonal projectors

\[
\Pi_c=|c\rangle\langle c|_{L_E}\otimes|e\rangle\langle e|
+|1-c\rangle\langle1-c|_{L_E}\otimes\Pi_D,
\quad c=0,1.
\tag{B28.17}
\]

They sum to identity and form an efficient two-outcome instrument. It is diagonal in an ordinary erasure/label basis. Directly from `U`,

\[
M_c=U^\dagger(I_B\otimes\Pi_c)U=\frac12I_A.
\tag{B28.18}
\]

Thus `q_c=1/2` for every input, `eta_c=rho`, and the record has exactly one bit of Shannon entropy. The normalized branch isometry is

\[
W_c=\sqrt2(I_B\otimes\Pi_c)U.
\]

In the subspace `L=c`, it sends the entire payload perfectly to Bob. In the other subspace it sends the payload to the environment. Hence

\[
u_c:=\max_\eta t_{F_c}(\eta)\ge\log d.
\tag{B28.19}
\]

In fact equality holds. To check it, put `p_l=Tr rho_ll` and `sigma_l=rho_ll/p_l`. Both outputs are block diagonal in the label, so

\[
I_c(F_c,\rho)=p_cS(\sigma_c)-p_{1-c}S(\sigma_{1-c}).
\tag{B28.20}
\]

Also

\[
S(\rho)\ge\sum_l p_lS(\sigma_l).
\tag{B28.21}
\]

For a proof, purify `rho_LD` by `R` and make a rank-one projective measurement of `L`; the conditional `RD` states are pure, so their `D` and `R` entropies coincide. Concavity of the unchanged marginal `rho_R` gives (B28.21). Equations (B28.20)–(B28.21) imply

\[
t_{F_c}(\rho)
\le p_cS(\sigma_c)-3p_{1-c}S(\sigma_{1-c})\le\log d.
\]

Choosing `rho=|c><c| tensor I_D/d` attains the bound. Consequently

\[
u_0=u_1=\log d.
\tag{B28.22}
\]

### B28.2.3 Exact branch-regret accounting at a root optimum

Choose any pure root input `rho=|l_0,psi_0><l_0,psi_0|`. Its global regret is zero by (B28.16), while each posterior remains pure by (B28.18). Every channel has score zero on pure input, so

\[
t_{F_c}(\eta_c)=0,
\quad\delta_c^{\mathrm{br}}=u_c-t_{F_c}(\eta_c)=\log d.
\]

The full purifier of this root input is trivial, hence its actual matched price is
`P=I(R:C)+2I(R:C|B)=0`. Therefore

\[
\boxed{
\sum_cq_c\delta_c^{\mathrm{br}}+\mathcal P(\rho)
=\log d,
\qquad \delta_F(\rho)=0,\quad H(C)=1,\quad M_c=I/2.
}
\tag{B28.23}
\]

Indeed the record `C` is already a function of Bob's output label and erasure sector, so the matched price is zero for every input; averaging (B28.20) also verifies the exact score identity directly. The unbounded cost in (B28.23) is entirely a retrospective external optimization cost: different branches favor different input subspaces that were not available to the sender as a controllable branch choice.

### B28.2.4 What this disproves, and what it leaves open

No dimension-independent bound

\[
\mathbb E\delta^{\mathrm{br}}+\mathcal P
\le\delta_F+f(H(C))
\]

can hold for all finite-dimensional channels and true instruments. The same example rules out replacing physical support by the number of record outcomes, by the condition numbers of `M_c`, or merely by the absence of a coherent/nonlocal quantum measurement: the instrument here is classical and can be implemented by reading the environment label and its data/erasure sector, then taking a classical parity.

This is not a counterexample to R23's theorem for flags that are **functions of the exogenous iid Pauli error word**. The record in (B28.17) combines an input label with a noise event, despite having input-independent probabilities. Input-independent logical effects alone do not imply the exogenous-noise property.

Nor is it a counterexample to R27's actual-support theorem. The `D` system has unbounded dimension and the true channel is not the specified tensor power of a fixed physical qubit depolarizing channel restricted to the singlet. Any useful nonlocal extension must use that actual product-noise or weighted-kernel structure, beyond outcome count and branch logical effects.

## B28.3 Positive actual target after excluding these shortcuts

For the actual `K_n`, the useful known statements remain the paid physical-support theorem and the same-input weighted testing/BKM interfaces. A new nonlocal theorem must control the **actual signed contrast**, with the local external regrets included, rather than the three positive quantities separately.

Two precise acceptance conditions are:

1. A nonlocal resource theorem must supply a physical construction and a computable cost for the **average** branch reoptimization at the actual input; defining that cost to equal the unknown branch ceiling or `G_n` is circular.
2. A channel-order/dual certificate must either bound the actual signed two-sided contrast or provide a global ordinary coherent-information upper bound for every block length. It cannot rely on score additivity of a degradable extension.

No new inequality sufficient for the full tail was proved by Agent B in this round. The companion `ROBUST_EXTRACTION.md` does establish a positive actual-channel transfer: a certified approximation of selected input measurement effects suffices to lower-bound the extracted actual price curvature, with no normalized-posterior floor. Existence of sufficiently effective low-cost certificates and control of the remaining signed curvature are still open. The erasure and switching theorems above are exact exclusions of general methods, not numerical evidence against the final depolarizing-singlet tight bound.
