# Exact complete-observable-shadow curve of the physical qubit environment

Date: 2026-10-20. This is an analytic finite-dimensional theorem, independently reconstructed by branches C and D. It closes the stated **one-site comparison problem**, not the all-code capacity compensation theorem M.

The motivating primary source is C. Zhu and X. Wang, *Quantum incapacity from observable shadows*, arXiv:2607.24693v3, 2026-10-05, https://arxiv.org/html/2607.24693v3, especially main equations (1)--(4) and Supplement S2. The old v1 title is not used as the latest title. We use its finite outer-CP certificate as the definition of the comparison class and solve that class exactly for the physical qubit depolarizing environment.

## 1. Precise theorem

Let

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{i=1}^3\sigma_iX\sigma_i,
\qquad0<p\le\tfrac14.
\]

Let M_p=N_p^c be the genuine four-dimensional complementary channel with Kraus labels 0,1,2,3. Define

\[
a=\sqrt{1-p},\quad b=\sqrt{p/3},\qquad a^2+3b^2=1.
\]

For a target depolarizing channel N_r, put eta=1-4r/3. Distinguish this target Pauli noise r from the replacement probability 4p/3 used elsewhere.

An admissible observable shadow is a complex-linear adjoint-preserving map J:L(C²)->L(C⁴) such that

\[
J^\dagger\circ M_p=\mathcal N_r
\tag{S1}
\]

and the outer map

\[
\Delta_J:\tau\mapsto
L_{\mathcal N_r(\tau)}-J^\dagger L_{M_p(\tau)}J
\tag{S2}
\]

is completely positive. Here L_sigma(X)=sigma X acts on Hilbert--Schmidt operator space, and J^dagger is the Hilbert--Schmidt adjoint. The condition is reference-complete; checking only positive tau or only unextended variances would be weaker.

**Theorem S.** Among all admissible J, the largest possible target Bloch factor is

\[
\boxed{\eta_*(p)=2ab+2b^2
=2\sqrt{p(1-p)/3}+2p/3.}
\tag{S3}
\]

Equivalently, the smallest target Pauli noise is

\[
\boxed{r_*(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.}
\tag{S4}
\]

It is attained by an actual CPTP postprocessing of M_p, the previously known physical clone. Thus this complete-observable-shadow relaxation gives no improvement over that physical comparison curve. For target r in [0,3/4], admissibility is equivalent to r>=r_*(p): attainment gives the boundary, and extra physical depolarization gives all noisier targets in this range.

### Why the outer-CP condition is exactly reference-complete variance domination

This equivalence can be checked directly, without assuming a metric-comparison theorem. Let rho_RA=sum_(ij)|i><j| tensor rho_ij be an arbitrary reference-assisted state, and let Y_RB have Hermitian block entries Y_ij with Y_ij^dagger=Y_ji. Unbiasedness makes the means of Y and (id_R tensor J)(Y) equal. Put

\[
v_k=\sum_i|i\rangle\otimes|Y_{ik}\rangle\!\rangle
\quad\text{in }R\otimes\mathsf K_B.
\]

Expansion of the two second moments gives the exact identity

\[
\begin{aligned}
&\operatorname{Tr}[(\operatorname{id}_R\otimes\mathcal N_r)(\rho)Y^2]
-\operatorname{Tr}[(\operatorname{id}_R\otimes M_p)(\rho)
                 ((\operatorname{id}_R\otimes J)(Y))^2]\\
&\qquad=\sum_k
\langle v_k,(\operatorname{id}_R\otimes\Delta_J)(\rho)v_k\rangle.
\end{aligned}
\tag{S2a}
\]

For example, the first term on the right expands to
sum_(ijk) Tr[N_r(rho_ij)Y_jk Y_ki], the first second moment; the J term is identical after cyclicity of trace. If Delta_J is CP, every term in (S2a) is nonnegative, proving the variance comparison for every reference.

Conversely, fix any m-dimensional reference input rho supported on C^m tensor A and arbitrary Hilbert--Schmidt vectors V_1,...,V_m on B. Enlarge the reference by one orthogonal basis vector |*> and choose a Hermitian observable with blocks Y_(i,*)=V_i, Y_(*,i)=V_i^dagger and every other block zero. Both means vanish on this input. The second-moment difference is

\[
\sum_{ij}\operatorname{Tr}[V_i^\dagger\Delta_J(\rho_{ij})V_j]
=\langle v,(\operatorname{id}_m\otimes\Delta_J)(\rho)v\rangle,
\quad v=\sum_i|i\rangle\otimes|V_i\rangle\!\rangle.
\]

Variance domination for every such extension and every v proves complete positivity of Delta_J. This also explains why an unextended scalar variance test would not suffice.

## 2. The physical environment and automatic unitality

Use K_0=aI and K_i=b sigma_i. For any input X, write t=Tr X and x_i=Tr(X sigma_i). The actual complementary matrix is

\[
M_p(X)=
\begin{pmatrix}
a^2t&ab\,\boldsymbol x^{\mathsf T}\\
ab\,\boldsymbol x&b^2[tI_3+\sum_i x_iT_i]
\end{pmatrix},
\qquad(T_i)_{jk}=-i\epsilon_{ijk}.
\tag{S5}
\]

Indeed [M_p(X)]_(mu,nu)=Tr(K_mu X K_nu^dagger), and sigma_j sigma_i=delta_ij I-i epsilon_ijk sigma_k.

Every admissible J is unital. To prove this rather than assume it, put rho=I_2/2 and Y=J(I_2). Unbiasedness (S1) gives Tr[M_p(rho)Y]=1. Positivity of Delta_J(rho), evaluated on the identity vector in Hilbert--Schmidt space, gives

\[
\operatorname{Tr}[M_p(\rho)Y^2]\le
\operatorname{Tr}[\mathcal N_r(\rho)I_2]=1.
\]

Consequently

\[
\operatorname{Tr}[M_p(\rho)(Y-I_4)^2]\le0.
\]

But M_p(rho)=diag(a²,b²,b²,b²)>0 and Y is Hermitian. The left side is nonnegative and vanishes only if Y=I_4. This establishes unitality for the whole admissible class.

## 3. Covariant reduction preserves the complete certificate

Let U in SU(2), and let R(U) in SO(3) satisfy U sigma_i U^dagger=sum_j R(U)_(ji) sigma_j. Set U_E=1 direct-sum R(U). The physical covariance is

\[
M_p(U\tau U^\dagger)=U_E M_p(\tau)U_E^\dagger,
\quad
\mathcal N_r(U\tau U^\dagger)=U\mathcal N_r(\tau)U^\dagger.
\]

Define the transformed observable map

\[
J_U(Y)=U_E^\dagger J(UYU^\dagger)U_E.
\tag{S6}
\]

It remains unbiased: cyclicity of trace, both channel covariance identities and (S1) show

\[
\operatorname{Tr}[M_p(\tau)J_U(Y)]
=\operatorname{Tr}[\mathcal N_r(\tau)Y].
\]

Let mathscr U_B(Y)=UYU^dagger and mathscr U_E(Z)=U_E Z U_E^dagger, both unitary operators on Hilbert--Schmidt spaces. Direct substitution gives

\[
\Delta_{J_U}(\tau)
=\mathscr U_B^\dagger\,
\Delta_J(U\tau U^\dagger)\,\mathscr U_B.
\tag{S7}
\]

Thus each Delta_(J_U) is CP. Average J_U over Haar measure and write Jbar=int J_U dU. Unbiasedness and adjoint preservation are linear. The remaining step is to check complete positivity after this average, because Delta is quadratic in J.

Vectorize Hilbert--Schmidt space by |j><k| <-> |j> tensor |k>. Then L_(M_p(tau))=M_p(tau) tensor I_(E'). Thus the map F:tau->L_(M_p(tau)) is CP, and its Choi matrix B is, up to the displayed tensor ordering, C_(M_p) tensor I_(E')>=0. For a fixed Hilbert--Schmidt map T,

\[
C_{T^\dagger F T}=(I_A\otimes T^\dagger)B(I_A\otimes T)\ge0.
\]

The exact average identity is

\[
\begin{aligned}
C_{\Delta_{\bar J}}-\int C_{\Delta_{J_U}}\,dU
&=\int
 [I_A\otimes(J_U-\bar J)^\dagger]
 B
 [I_A\otimes(J_U-\bar J)]\,dU\\
&\ge0.
\end{aligned}
\tag{S8}
\]

Hence Delta_(Jbar) is CP. This is a Choi-level complete-reference argument, not merely a scalar variance Jensen inequality. We may therefore optimize within covariant unital adjoint-preserving J without changing eta.

## 4. All covariant maps have exactly three real vector coefficients

The Bob operator representation is spin 0 direct-sum spin 1. The environment Hilbert representation is spin 0 direct-sum spin 1. Its operator representation has three copies of spin 1: the two off-diagonal 0<->1 blocks and the antisymmetric part of the 1->1 block. Since J(I)=I, every covariant adjoint-preserving J has

\[
J(\sigma_i)=cA_i+eB_i+dT_i,\qquad c,d,e\in\mathbb R,
\tag{S9}
\]

where T_i is extended by zero on the scalar environment component and

\[
A_i=|0\rangle\langle i|+|i\rangle\langle0|,
\qquad
B_i=i(|0\rangle\langle i|-|i\rangle\langle0|).
\]

No spin-2 term can intertwine a spin-1 input representation. There is no omitted scalar degree of freedom because unitality was proved in Section 2.

From (S5), M_p(sigma_i)=2ab A_i+2b²T_i. The relevant basis matrices are Hilbert--Schmidt orthogonal with squared norm two. Therefore unbiasedness is exactly

\[
\boxed{\eta=2ab\,c+2b^2d.}
\tag{S10}
\]

## 5. Exact Choi spectrum of the outer defect

Use the orthonormal Bob Hilbert--Schmidt basis f_0=I/sqrt2 and f_i=sigma_i/sqrt2. In this basis,

\[
[\Delta_J(X)]_{mn}
=\operatorname{Tr}[f_m^\dagger\mathcal N_r(X)f_n]
-\operatorname{Tr}[J(f_m)^\dagger M_p(X)J(f_n)].
\tag{S11}
\]

Unbiasedness and unitality imply the identity row and column vanish for every X. For example,

\[
[\Delta_J(X)]_{0i}
=\tfrac12\{\operatorname{Tr}[\mathcal N_r(X)\sigma_i]
-\operatorname{Tr}[M_p(X)J(\sigma_i)]\}=0.
\]

The remaining spin-1 block is

\[
\Delta_J(X)|_{\operatorname{span}\{f_1,f_2,f_3\}}
=z\,\operatorname{Tr}(X)I_3
+v\sum_i\operatorname{Tr}(X\sigma_i)T_i,
\tag{S12}
\]

with

\[
\begin{aligned}
2z&=1-(a^2+b^2)(c^2+e^2)-2b^2d^2,\\
2v&=\eta-b^2(c^2+e^2+d^2)-2ab\,cd.
\end{aligned}
\tag{S13}
\]

For completeness, the scalar coefficient follows by evaluating (S11) on I/2. For the vector coefficient, use

\[
[J(\sigma_i),J(\sigma_j)]
=i\epsilon_{ijk}
\{(c^2+e^2+d^2)T_k+2d(cA_k+eB_k)\}.
\]

Taking its trace against M_p(sigma_k/2)=ab A_k+b²T_k yields the second line of (S13).

The reduced six-dimensional Choi matrix is

\[
C_{\Delta_J}^{\rm red}=zI_6+v\mathsf Q,
\qquad
\mathsf Q=\sum_i\sigma_i^{\mathsf T}\otimes T_i.
\tag{S14}
\]

The spin-one generators obey [T_i,T_j]=i epsilon_ijk T_k and sum_i T_i²=2I_3. Pauli multiplication with transposes therefore gives mathsf Q²=2I_6+mathsf Q. Its trace is zero, so its eigenvalues are -1 with multiplicity four and +2 with multiplicity two. The full eight-dimensional Choi matrix also has the two zero directions from the Hilbert--Schmidt identity component. Its spectrum is exactly

\[
\boxed{\operatorname{spec}C_{\Delta_J}
=\{0^{\times2},(z-v)^{\times4},(z+2v)^{\times2}\}.}
\tag{S15}
\]

Thus complete positivity is equivalent to F_1>=0 and F_2>=0, where

\[
\begin{aligned}
F_1:=2(z-v)
 &=1-\eta-(ac-bd)^2-a^2e^2,\\
F_2:=2(z+2v)
 &=1-c^2-e^2-4b^2d^2
   +4ab\,c(1-d)+4b^2d.
\end{aligned}
\tag{S16}
\]

This reduces an infinite family of reference-assisted variance conditions to two exact scalar quadratic inequalities, after proving the covariant reduction at Choi level.

## 6. An exact dual sum-of-squares certificate proves optimality

At c=d=1,e=0, both F_1 and F_2 vanish, and eta=eta_*=2ab+2b². Set

\[
x=c-1,\quad y=d-1,\quad
D_0=a^2+ab+2b^2,
\]

\[
\lambda=\frac{b(a+3b)}{3D_0}>0,
\qquad
\mu=\frac{2ab}{3D_0}>0.
\tag{S17}
\]

Define the nonnegative quadratic forms

\[
\begin{aligned}
Q_1&=(ax-by)^2+a^2e^2,\\
Q_2&=(x+2ab\,y)^2+12b^4y^2+e^2.
\end{aligned}
\tag{S18}
\]

Using a²+3b²=1, Q_2=x²+4ab xy+4b²y²+e². Direct expansion gives the exact identity

\[
\boxed{
\eta_* -\eta
=\lambda(F_1+Q_1)+\mu(F_2+Q_2).
}
\tag{S19}
\]

Here is a short algebraic derivation. Expanding (S16) about (1,1,0),

\[
\begin{aligned}
F_1+Q_1&=-2a^2x+2b(a-2b)y,\\
F_2+Q_2&=-2x-4b(a+b)y.
\end{aligned}
\]

Substitution of (S17) yields

\[
\lambda(-2a^2)+\mu(-2)=-2ab,
\]

\[
\lambda\,2b(a-2b)-\mu\,4b(a+b)=-2b^2.
\]

The resulting right side is -2ab x-2b²y=eta_*-eta, proving (S19). If the outer map is CP, F_1,F_2>=0, and all four terms in (S19) are nonnegative. Therefore eta<=eta_*. For covariant J, equality forces Q_2=0, hence x=y=e=0 since b>0; the covariant optimizer is unique.

This certificate is analytic for the entire physical interval. Rational parameter grids in certify_converse.py only independently check the algebra; they are not used as the proof criterion.

## 7. Attainment by a physical clone

For c=d=1,e=0 the matrices J_i=A_i+T_i satisfy

\[
J_iJ_j=\delta_{ij}I_4+i\epsilon_{ijk}J_k,
\qquad J_i^\dagger=J_i.
\]

Thus the unital map J_* defined by J_*(sigma_i)=J_i is a *-homomorphism from M_2 into M_4. It is completely positive, and its adjoint D_*=J_*^dagger is CPTP. Equation (S10) gives

\[
D_*\circ M_p=\mathcal N_{r_*(p)}.
\]

Also z=v=0, so its outer defect is identically zero. This proves attainment and identifies the optimum as an actual physical postprocessing. For eta in [0,eta_*], compose D_* with a physical depolarizing map of Bloch factor eta/eta_*, establishing the claimed interval of feasible target channels.

## 8. Robustness and near-boundary stability

The same sum-of-squares certificate quantifies an approximate outer-CP test. Suppose J is exactly unital, adjoint-preserving and unbiased, but its unnormalized Choi matrix is only known to obey

\[
C_{\Delta_J}\ge-\varepsilon I_8.
\]

The Choi averaging argument of Section 3 preserves this lower bound: the transformed matrices are unitary conjugates at input and output, and the averaging correction is PSD. For the resulting covariant map, (S15) implies F_1,F_2>=-2epsilon. Therefore (S19) gives

\[
\eta\le\eta_*+2(\lambda+\mu)\varepsilon.
\]

Here

\[
\lambda+\mu=\frac{b(a+b)}{a^2+ab+2b^2}\le\frac27
\quad(0<p\le1/4).
\]

Indeed a>=3b on this interval, and the last inequality is equivalent to
2a²-5ab-3b²=(2a+b)(a-3b)>=0. We obtain the explicit uniform bound

\[
\boxed{\eta\le\eta_*(p)+\frac47\varepsilon.}
\tag{S20}
\]

Thus a claimed Bloch-factor improvement delta requires an outer-Choi negative eigenvalue of magnitude at least 7delta/4, under the stated exact unitality and unbiasedness assumptions. The convention is the unnormalized input Choi matrix; changing normalization changes the epsilon constant. No corresponding statement for a map with uncontrolled unitality or unbiasedness error is assumed.

For an exactly feasible covariant map with eta>=eta_*-epsilon, (S19) also gives mu Q_2<=epsilon. Hence

\[
\begin{aligned}
|d-1|&\le\sqrt{\frac{\varepsilon}{12\mu b^4}},\\
|e|&\le\sqrt{\frac{\varepsilon}{\mu}},\\
|c-1+2ab(d-1)|&\le\sqrt{\frac{\varepsilon}{\mu}}.
\end{aligned}
\tag{S21}
\]

All constants are explicit and uniform after taking minima on a compact positive-noise interval I. This is stability of the covariant comparison map, not stability of capacity-optimal codes.

## 9. Consequence for the research program

The theorem completely excludes an otherwise plausible one-site route: replacing physical environment-to-clone simulation by exact unbiased variance-nonincreasing observable reconstruction does not strengthen the clone parameter for this qubit family, even when arbitrary generally nonpositive observable maps are allowed.

It does not exclude multi-site, code-dependent, approximate or compensated comparisons. In particular, it does not bound the signed BKM curvature of the tilted score by itself, does not provide the local reoptimization slack in M, and does not imply an effective capacity regularization modulus. Any extension must retain the actual common code, complete references and the local-score compensation.
