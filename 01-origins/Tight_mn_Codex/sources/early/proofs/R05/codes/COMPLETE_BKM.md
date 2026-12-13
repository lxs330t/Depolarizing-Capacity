# A certified correlated-reference obstruction to complete entropy dominance

This note gives a strict counterexample to a tempting stronger route: the
complement of \(K_4\) does **not** dominate \(K_4\) in complete relative-entropy
order. The reference is a qubit. This does not assert positive quantum capacity,
and it does not refute the all-block optimized correlation hypothesis H.

All logarithms have base two. The three exact independent branch probabilities
and normalized channels are the frozen Round-4 instrument:
\[
 p_0={22285\over50625},\quad p_1={24960\over50625},\quad
 p_2={3380\over50625};\qquad K_4=\bigoplus_{j=0}^2p_jL_j.
\]
\(L_0\) is the Pauli channel with weights
\(w=(21029,580,96,580)/22285\); \(L_1\) is the trine measurement with
\(F_i=(I+s\mathbf n_i\cdot\boldsymbol\sigma)/3\), \(s=121/160\);
\(L_2\) is a constant channel. Each genuine complement is retained.

## 1. The order being tested

For a positive definite matrix \(A\) and Hermitian matrix \(X\), define the
BKM quadratic form
\[
 q_A(X)={1\over\ln2}\operatorname{Tr}[X\,D\ln_A(X)]
       ={1\over\ln2}\int_0^\infty
          \operatorname{Tr}[X(A+tI)^{-1}X(A+tI)^{-1}]\,dt.       \tag{1}
\]
This definition also applies to unnormalised positive matrices.
In an exact orthonormal eigenbasis of \(A\),
\[
 q_A(X)=\sum_{i,j}|X_{ij}|^2
 \begin{cases}
 (\log_2\lambda_i-\log_2\lambda_j)/(\lambda_i-\lambda_j),&\lambda_i\ne\lambda_j,\\
 1/(\lambda_i\ln2),&\lambda_i=\lambda_j.
 \end{cases}                                                 \tag{2}
\]

Let \(R\) be an untouched reference and set
\(\mathcal B=\mathrm{id}_R\otimes K_4\),
\(\mathcal E=\mathrm{id}_R\otimes K_4^c\). These two maps both retain
\(R\); **they are not the two complementary outputs of a channel on \(RA\)**.
Complete relative-entropy dominance would require
\[
 D(\mathcal E(\rho)\Vert\mathcal E(\sigma))
 \ge D(\mathcal B(\rho)\Vert\mathcal B(\sigma))                 \tag{3}
\]
for every finite \(R\) and every pair of states on \(RA\).
For a faithful \(\sigma\) and a trace-zero Hermitian \(X\), substitute
\(\rho=\sigma+hX\). The first derivative at zero vanishes, and the second is
\[
 \Delta(\sigma,X)=q_{\mathcal E(\sigma)}(\mathcal E(X))
                 -q_{\mathcal B(\sigma)}(\mathcal B(X)).       \tag{4}
\]
Thus (3) implies \(\Delta\ge0\). A strictly negative instance refutes (3).
This elementary differentiation suffices; no tensorization theorem is assumed.

The connection between complete channel orders and BKM comparison is also
studied in Hirche, *Quantum estimation, channel orders, and private capacity*,
arXiv:2610.03706v1 (2026), Section 3.2,
https://arxiv.org/html/2610.03706v1. We use it to identify the structural target;
the counterexample and the local relative-entropy implication are proved here.

## 2. Completely explicit rational input and direction

Let \(X,Y,Z\) denote the Pauli matrices and write tensor products without
\(\otimes\) when unambiguous. Define
\[
 |\Phi^-\rangle={|00\rangle-|11\rangle\over\sqrt2},\qquad
 |\pm y\rangle={|0\rangle\pm i|1\rangle\over\sqrt2},
\]
\[
 \boxed{\sigma={973\over1000}
  \left[{27\over100}|\Phi^-\rangle\langle\Phi^-|
       +{73\over100}|+y,-y\rangle\langle+y,-y|\right]
       +{27\over4000}I_4,}                                  \tag{5}
\]
\[
 \boxed{X_0={315\,IY-415\,YI+694\,YY-351\,XX+351\,ZZ\over2000}.}       \tag{6}
\]
Every entry of (5)--(6) belongs to \(\mathbb Q(i)\). The two rank-one
projectors in (5) are orthogonal. Consequently the spectrum of \(\sigma\) is
\[
 (27/4000,\ 27/4000,\ 13473/50000,\ 17926/25000),
\]
that is \((.00675,.00675,.26946,.71704)\). Its trace is one and it is faithful.
Furthermore \(\operatorname{Tr}X_0=0\) and
\[
 \|X_0\|_F^2={999488\over10^6}<1,\qquad \|X_0\|_1<2.          \tag{7}
\]
These identities follow directly from Pauli orthogonality.

The certificate proves
\[
 \boxed{-0.021631219780<\Delta(\sigma,X_0)
                         <-0.021631140522<0.}                 \tag{8}
\]
The decimal endpoints in (8) are deliberately wider than the machine-generated
outward enclosure. They are rational numbers, so the statement is exact.

## 3. Correct branch calculation and the symmetry reduction

For positive \(a\), \(q_{aA}(aX)=a q_A(X)\). The orthogonal branch flags thus
split (4) into three weighted contributions. In the trine branch, the receiver
gets the outcome and the reference, whereas the environment gets the complete
filtered \(RA\) input. For an effect \(F\), put
\[
 A_B(F)=\operatorname{Tr}_A[(I_R\otimes F)\sigma],\quad
 X_B(F)=\operatorname{Tr}_A[(I_R\otimes F)X_0],
\]
\[
 A_E(F)=(I_R\otimes\sqrt F)\sigma(I_R\otimes\sqrt F),\quad
 X_E(F)=(I_R\otimes\sqrt F)X_0(I_R\otimes\sqrt F).             \tag{9}
\]
These matrices are unnormalised; their BKM forms must be used as written.
Subtracting only the scalar outcome Fisher information would discard the
reference and would test a different statement.

Let \(U(\theta)=e^{-i\theta Y/2}\). Both \(\sigma\) and \(X_0\) are invariant
under \(U_R(\theta)\otimes U_A(-\theta)\): the Bell vector is fixed, the product
projector commutes with the local rotations, and \(XX-ZZ\) is invariant under
opposite rotations. The trine effects are rotations of
\[
 F_0={I-sZ\over3}=\operatorname{diag}(13/160,281/480).
\]
Equation (9) for different effects is therefore related by unitary conjugation
on the receiver or environment outputs. The BKM form is invariant under
unitary conjugation. All three trine contributions coincide.

It remains to compute six quadratic forms, with matrix dimensions
\(4,8,2,4,2,4\). Let \(B_0=\mathrm{id}_R\otimes L_0\) and
\(E_0=\mathrm{id}_R\otimes L_0^c\). Then
\[
\begin{split}
 \Delta={}&p_0[q_{E_0\sigma}(E_0X_0)-q_{B_0\sigma}(B_0X_0)]\\
 &+3p_1[q_{A_E(F_0)}(X_E(F_0))-q_{A_B(F_0)}(X_B(F_0))]\\
 &+p_2[q_\sigma(X_0)-q_{\sigma_R}((X_0)_R)].                  \tag{10}
\end{split}
\]
For orientation only, independent high-precision evaluation gives the three
weighted terms approximately
\[
 -0.5485485832920633,\qquad +0.4069707772845794,\qquad
 +0.1199466258565259.
\]
The strict sign uses the interval certificate, not these approximations.

## 4. Why the computer certificate is rigorous

A floating-point eigenbasis by itself does not certify (2). The verifier uses
it only to propose a nearby **exact rational unitary** and a rational diagonal
matrix. Given an approximate unitary, choose any skew-Hermitian matrix
\(K\in M_d(\mathbb Q(i))\) by rounding its Cayley coordinates, and set
\[
 U=(I+K)(I-K)^{-1},\qquad K^\dagger=-K.
\]
Then \(U^\dagger U=I\) exactly; \(I-K\) is invertible since every eigenvalue of
\(K\) is imaginary. SymPy performs this inverse over \(\mathbb Q(i)\).
Choose positive rational diagonal \(D\), and define \(\widehat A=UDU^\dagger\).
No proximity claim is assumed. Outward interval arithmetic verifies
\[
 \|A-\widehat A\|\le\|A-\widehat A\|_F\le\delta,
 \qquad \ell:=\lambda_{\min}(D)-\delta>0.                    \tag{11}
\]
Weyl's inequality gives \(A,\widehat A\ge\ell I\).

To control the BKM error, write \(R_A(t)=(A+tI)^{-1}\). The resolvent identity
implies
\[
 \|R_A(t)-R_{\widehat A}(t)\|
 \le{\delta\over(\ell+t)^2},\qquad
 \|R_A(t)\|,\|R_{\widehat A}(t)\|\le{1\over\ell+t}.
\]
Cauchy--Schwarz for the Hilbert--Schmidt norm gives
\[
 \left|\operatorname{Tr}[XR_A XR_A-XR_{\widehat A}XR_{\widehat A}]\right|
 \le{2\delta\|X\|_F^2\over(\ell+t)^3}.
\]
Integration proves the explicit stability bound
\[
 \boxed{|q_A(X)-q_{\widehat A}(X)|
        \le{\delta\|X\|_F^2\over\ell^2\ln2}.}                \tag{12}
\]
The central value \(q_{\widehat A}(X)\) is obtained from (2), with the exact
unitary \(U\), rational eigenvalues \(D\), and outward intervals for all
logarithms and radicals. The error (12) is added with both signs.

`certify_complete_bkm_counterexample.py` uses 70 decimal digits in
`mpmath.iv`; every sign decision uses outward intervals. All six matrix error
bounds are below \(1.1\times10^{-15}\). The largest BKM error bound is below
\(9\times10^{-8}\), for the eight-dimensional Pauli environment. Their weighted
sum gives the enclosure in the JSON certificate. Changing the approximate
eigenbasis cannot invalidate the method: a worse proposal only enlarges (11)
and either still passes or causes the assertion to fail.

The input, map formulas and Cayley unitary construction are exact; the matrix
error estimate and resolvent remainder account for the use of approximate
spectral data. No numerical optimizer or eigenvalue sign is trusted as proof.

## 5. An explicit pair violating relative-entropy order

One can also exhibit a concrete pair of rational states, rather than only a
negative Hessian. Set \(h=10^{-14}\) and \(\rho=\sigma+hX_0\).
By (5)--(7), \(\rho>0\) and \(\operatorname{Tr}\rho=1\).
The certificate also verifies that each of the six base matrices in (10) has
smallest eigenvalue greater than \(10^{-5}\). Their Hermitian directions have
trace norm below two: every map in (10) is completely positive and trace
non-increasing on Hermitian inputs, and \(\|X_0\|_1<2\).
For \(|t|\le10^{-6}\), all six perturbed matrices are therefore at least
\((5\times10^{-6})I\).

For any such matrix line, differentiation of the resolvent formula gives
\[
 \left|{d^3\over dt^3}D(A+tX\Vert A)\right|
 \le{\|X\|_F^2\|X\|\over\ln2\,(5\times10^{-6})^2}
 <6.4\times10^{11}.                                        \tag{13}
\]
This uses \(\|X\|_F\le\|X\|_1<2\), \(\|X\|<2\), and \(\ln2>1/2\).
The sum of the absolute branch weights of the six terms is
\(2p_0+6p_1+2p_2<4\). Thus the third derivative of
\[
 F(t)=D(\mathcal E(\sigma+tX_0)\Vert\mathcal E(\sigma))
     -D(\mathcal B(\sigma+tX_0)\Vert\mathcal B(\sigma))
\]
has absolute value below \(3\times10^{12}\).
Since \(F(0)=F'(0)=0\), \(F''(0)<-.0216\), Taylor's theorem gives
\[
 F(h)\le-.0108h^2+{3\times10^{12}\over6}h^3
       =-.0058h^2<-5\times10^{-31}<0.                       \tag{14}
\]
This proves the failure of (3) with completely specified rational inputs.

## Consequence and scope

There is no complete relative-entropy or complete BKM domination of \(K_4\)
by its complement. Consequently one cannot prove all-block zero capacity for
this channel by establishing that particular stronger comparison and then
tensorizing it. The separately certified ordinary measured-\(\chi^2\) failure
from the kernel workstream also excludes a complete variance-dominating signed
lift, but it does not alone imply the stronger BKM obstruction established here.

The negative result explains why unreferenced positive Hessian samples cannot
be extended to arbitrary quantum side information. It does **not** show
\(I_c(\tau,K_4^{\otimes2})>0\) for any physical input: the untouched reference in
(3) is a different resource from a second noisy copy. The two-use \(T_2=0\)
theorem and the global memory-filtering inequality are consistent with this
counterexample. The optimized slack compensation hypothesis H remains open.

Reproduce with NumPy, SymPy 1.14.0 and mpmath 1.3.0:

```
OPENBLAS_NUM_THREADS=1 python certify_complete_bkm_counterexample.py
```

The independent direct-Kraus high-precision check is at
`../kernel/check_bkm_high_precision.py`; it is a separate consistency check,
while the enclosure and analytic remainder establish the strict sign.
