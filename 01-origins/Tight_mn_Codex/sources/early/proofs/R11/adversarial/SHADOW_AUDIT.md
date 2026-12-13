# Independent all-map audit of the depolarizing observable-shadow boundary

Date: 2026-10-20. D independently derived the formulas below before receiving C's analytic formulas; they agree after accounting for the opposite convention for the skew coefficient v. C owns the main theorem manuscript `converse/SHADOW_CURVE.md`. This file records the independent derivation and scope check, not a separate claim of external verification.

## 1. Exact setting

Fix `0<p<=1/4`. Write

\[
a=\sqrt{1-p},\quad b=\sqrt{p/3},\quad a^2+3b^2=1.
\]

Let M be the true four-dimensional complement of N_p with Kraus `K_0=aI`, `K_i=b sigma_i`. Let N_theta be the qubit depolarizer with Bloch contraction `theta in [0,1]` (its total Pauli noise is r=3(1-theta)/4). The object being classified is a complex-linear adjoint-preserving observable map `J:M_2->M_4` satisfying

\[
J^\dagger M=N_\theta,\qquad
\Delta_J(\tau)=L_{N_\theta(\tau)}-J^\dagger L_{M(\tau)}J
\text{ is CP as }M_2\to L(\mathsf K_B).
\tag{1}
\]

Here `mathsf K_B=M_2` is the Hilbert--Schmidt space. CP is for this outer map, not a claim that J itself is positive. The primary source for this precise observable-shadow criterion is Zhu--Wang, https://arxiv.org/html/2607.24693v3, Eqs. (1)--(3), Proposition S4. D opened and read those equations, the outer-CP proof, and the BKM variational bridge; no zero-capacity claim for depolarizing channels is imported from its qutrit example.

## 2. Unitality is forced, not assumed

Use the state rho=I_2/2. Its true environment output is

\[
\omega=M(\rho)=\operatorname{diag}(a^2,b^2,b^2,b^2)>0.
\]

Unbiasedness gives `Tr omega J(I)=1`. Positivity of the outer defect, tested on the HS vector I, gives `Tr omega J(I)^2<=1`. Since J(I) is Hermitian,

\[
0\le\operatorname{Tr}\omega[J(I)-I]^2
=\operatorname{Tr}\omega J(I)^2-1\le0.
\]

Faithfulness of omega implies J(I)=I_4. This excludes hidden nonunital shadow maps on the relevant parameter interval. At p=0 the environment has smaller support and must be handled after support compression; a constant environment cannot unbiasedly reconstruct a nonconstant depolarizer.

## 3. Covariant averaging preserves the outer CP condition

For U in SU(2), let R_U=1 direct-sum Ad(U), acting on the Pauli environment. Both physical channels obey their exact covariance relations. Define

\[
J_U=\mathcal R_U^\dagger J\mathcal U,
\quad\mathcal U(Y)=UYU^\dagger,
\quad\mathcal R_U(Z)=R_UZR_U^\dagger.
\]

Unbiasedness is preserved. In HS coordinates,

\[
\Delta_{J_U}(\tau)
=\mathcal U^\dagger\Delta_J(U\tau U^\dagger)\mathcal U,
\]

so each transported outer map is CP. For `Jbar=int J_U dU` and `T_U=J_U-Jbar`, the exact cross-term cancellation is

\[
\Delta_{\overline J}(\tau)
=\int\Delta_{J_U}(\tau)dU
+\int T_U^\dagger L_{M(\tau)}T_UdU.
\tag{2}
\]

The second integrand is also an outer CP map. Explicitly use the matrix-unit vectorization `|j><k| <-> |j>_E|k>_(E')`; then

\[
L_{M(\tau)}=M(\tau)\otimes I_{E'},
\]

and its Choi matrix is `C_M(A:E) tensor I_(E')` in the order A,E,E'. The Choi matrix after the T_U sandwich is

\[
(I_A\otimes T_U^\dagger)
(C_M\otimes I_{E'})(I_A\otimes T_U)\succeq0.
\]

Thus twirling is feasible and loses no target theta. There is no transpose of M or an unadvertised input identity here. Averaging is a mathematical certificate reduction, not an extra communication resource.

## 4. All covariant adjoint-preserving maps have three real parameters

The observable input representation is spin 0 direct-sum spin 1. On the four-dimensional environment representation 0 direct-sum 1, its operator algebra has three spin-1 copies: the two 0-to-1 off-diagonal blocks and the skew part of the spin-1 block. Unitality fixes the image of the input identity. Hence every covariant HP map has

\[
J(\sigma_i)=cA_i+eB_i+dT_i,\qquad c,e,d\in\mathbb R,
\]

where

\[
A_i=|0\rangle\langle i|+|i\rangle\langle0|,
\quad B_i=i(|0\rangle\langle i|-|i\rangle\langle0|),
\quad (T_i)_{jk}=-i\epsilon_{ijk}
\]

on j,k in {1,2,3}, with zero scalar row and column in T_i. The other output irreps have spins zero or two and cannot receive an input vector under an equivariant map.

For `tau=(tI+sum r_i sigma_i)/2`, the true environment is

\[
M(\tau)=
\begin{pmatrix}
a^2t&ab\,\bm r^T\\
ab\,\bm r&b^2t I_3+b^2\sum_i r_iT_i
\end{pmatrix}.
\]

The unbiasedness condition is exactly

\[
\theta=2ab c+2b^2d.
\tag{3}
\]

## 5. Independent outer-block and Choi calculation

In the normalized HS basis `I/sqrt2,sigma_i/sqrt2`, the identity row and column of Delta vanish by unitality and unbiasedness. The remaining 3-by-3 block is

\[
\Delta_J(\tau)|_{\rm vector}
=z t I_3+v\sum_i r_iT_i,
\]

\[
2z=1-(a^2+b^2)(c^2+e^2)-2b^2d^2,
\quad
2v=\theta-b^2(c^2+e^2+d^2)-2ab cd.
\tag{4}
\]

D checked the skew sign directly by multiplying the i=1, j=2, r_3 block:

\[
\operatorname{Tr}[J(\sigma_1)M(\sigma_3/2)J(\sigma_2)]
=-i[2ab cd+b^2(c^2+e^2+d^2)].
\]

The vector-block Choi matrix is `z I_6+v sum sigma_i^T tensor T_i`. Conjugation by sigma_y on its input factor makes this `z I_6-v K`, with `K=sum sigma_i tensor T_i`. The spin-1 identities imply `K^2=2I-K`; its trace is zero, so K has eigenvalue 1 with multiplicity four and -2 with multiplicity two. The Choi eigenvalues are therefore

\[
z-v\ (\times4),\qquad z+2v\ (\times2),\qquad0\ (\times2).
\]

Equivalently outer CP is precisely `F_3>=0,F_1>=0`, where

\[
F_3=2(z-v)=1-\theta-(ac-bd)^2-a^2e^2,
\]
\[
F_1=2(z+2v)
=1-c^2-e^2-4b^2d^2+4ab c(1-d)+4b^2d.
\tag{5}
\]

The physical clone has c=d=1,e=0 and theta_f=2ab+2b^2. Both F values and the full outer defect then vanish.

## 6. Exact positive dual certificate: no nonphysical advantage

Put `x=c-1`, `y=d-1`, and

\[
D_0=a^2+ab+2b^2,
\quad\lambda=\frac{b(a+3b)}{3D_0}>0,
\quad\mu=\frac{2ab}{3D_0}>0.
\]

The positive quadratic remainders about the clone point are

\[
Q_3=(ax-by)^2+a^2e^2,
\quad
Q_1=x^2+4abxy+4b^2y^2+e^2
=(x+2ab y)^2+12b^4y^2+e^2.
\]

Direct differentiation, using `a^2+3b^2=1`, gives

\[
\nabla\theta=-\lambda\nabla F_3-\mu\nabla F_1
\quad\text{at }(c,d,e)=(1,1,0).
\]

Since F_3 and F_1 are exact concave quadratics, this yields the polynomial identity

\[
\boxed{\theta_f-\theta
=\lambda(F_3+Q_3)+\mu(F_1+Q_1).}
\tag{6}
\]

Every summand on the right is nonnegative for an outer-CP feasible map. Hence theta<=theta_f. Equality forces Q_1=0 and therefore c=d=1,e=0 in the covariant class. The full-map upper bound follows from Section 3; uniqueness is only asserted for the covariant optimizer, not for all noncovariant maps before averaging.

Conversely take c=d=s,e=0 for any `s in [0,1]`. This gives theta=s theta_f and

\[
F_3=(1-s)[1+s(1-\theta_f)]\ge0,
\quad
F_1=(1-s)[1+s+2s\theta_f]\ge0.
\]

Thus, for target total noise `r in [0,3/4]`, the exact all-map boundary is

\[
\boxed{\text{a complete observable shadow exists iff }r\ge f(p),
\quad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.}
\tag{7}
\]

The optimal statistical shadow is attained by the existing physical clone. The complete observable-shadow criterion therefore produces no strictly better single-qubit isotropic comparison than physical postprocessing in this family.

## 7. Scope checks

This is a single-qubit, fixed linear observable-map, complete-variance/outer-CP theorem. It does not rule out code-dependent collective shadow constructions, other relative-entropy comparison methods, or a comparison with explicit local-reoptimization slacks. It does not prove main M or improve the tight quantum capacity curve. It explains why importing the qutrit nonpositive-shadow mechanism directly into this one-qubit isotropic family cannot provide the missing improvement.

The one-qubit self-comparison N_p shadowed by its own complement is feasible on the program interval only at p=1/4: the established f(p)>p for p<1/4 prevents it. The new theorem is a method boundary, not a claim that all smaller-p channels have positive capacity.
