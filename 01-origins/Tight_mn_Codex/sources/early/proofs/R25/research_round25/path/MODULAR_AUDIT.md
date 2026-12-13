# A25 additional audit — modular cancellation must precede estimation

Date: 2026-10-23. This independently checks the new B/root modular
mechanism and gives a legal actual-channel obstruction to estimating its
positive components separately. It is not a counterexample to `G_n`.
All information quantities are in bits.

## 1. Independent check of the exact identity

For a faithful state `omega` on its support and a Hermitian tangent `Y`,
put
\[
 \mathsf R_\omega(Y)=\frac1{\ln2}\operatorname{Tr}Y\omega^{-1}Y,
 \qquad \mathsf C_\omega(Y)=\mathsf R_\omega(Y)-J_\omega(Y).
\]
Writing `R_u=(omega+uI)^(-1)`, direct trace expansion gives
\[
 \|[R_u,Y]\|_2^2
 =2\operatorname{Tr}Y^2R_u^2-2\operatorname{Tr}YR_uYR_u.
\]
Since `integral_0^infty R_u^2 du=omega^(-1)`,
\[
 \boxed{\mathsf C_\omega(Y)=\frac1{2\ln2}
         \int_0^\infty\|[(\omega+uI)^{-1},Y]\|_2^2\,du.}
\tag{MA.1}
\]
This fixes the factor `1/2` and the `ln2` normalization. In particular
`C=0` if and only if `[omega,Y]=0`; zero raw coherence alone is a very
special spectral statement, not an estimate on a near-singular family.

For the actual positive-Pauli-weight channel, write its minimal complete
complement as
\[
 K^c(\rho)=T^\dagger(I_B\otimes\rho)T,
 \qquad \operatorname{Tr}_BTT^\dagger=I_A.
\tag{MA.2}
\]
Its full Choi rank makes `T` invertible; on an input support face it is
injective on `B tensor support`. Inserting the inverse into the quadratic
form gives
\[
\begin{aligned}
 \ln2\,\mathsf R_{K^c\omega}(K^cY)
 &=\operatorname{Tr}T^\dagger(I\otimes Y\omega^{-1}Y)T\\
 &=\operatorname{Tr}Y\omega^{-1}Y.
\end{aligned}
\tag{MA.3}
\]
The same computation with `I_C tensor T` preserves arbitrary untouched
quantum memory, with no dimension-dependent constant. B's stronger
maximal-perspective preservation theorem implies this equality as well.
Subtracting BKM data processing proves
\[
 \boxed{J_\omega(Y)-J_{K^c\omega}(K^cY)
 =\mathsf C_{K^c\omega}(K^cY)-\mathsf C_\omega(Y)\ge0.}
\tag{MA.4}
\]
Thus the root/B identity and the complete-memory claim are correct.

## 2. A full-rank-root actual-domain stress test

Fix the genuine physical block length `n=4`; its complete singlet has
dimension two. Choose any orthonormal logical basis in that actual
singlet. For `0<z<1/2`, on the two actual blocks let
\[
 |\psi_z\rangle=\sqrt{1-z}|00\rangle+\sqrt z|11\rangle,
 \quad \tau_z=|\psi_z\rangle\langle\psi_z|,
 \quad \beta_z=\tau_{z,1}\otimes\tau_{z,2},\quad X_z=\tau_z-\beta_z.
\tag{MA.5}
\]
Write `a=1-z`, `b=z`. In the logical product basis,
\[
 \beta_z=\operatorname{diag}(a^2,ab,ab,b^2),
\]
and `X_z` has diagonal `(ab,-ab,-ab,ab)` and the only nonzero
off-diagonal entries `(X_z)_(00,11)=(X_z)_(11,00)=sqrt(ab)`.
Every root `beta_z` is full rank. Therefore no equality in this example
is obtained by evaluating a metric outside its support.

The four diagonal contributions to both quadratic metrics sum to one
in natural units. The RLD off-diagonal contribution is
`ab(a^(-2)+b^(-2))=b/a+a/b`. Hence
\[
 \ln2\,\mathsf R_{\beta_z}(X_z)=\frac1{z(1-z)}-1.
\tag{MA.6}
\]
The BKM off-diagonal contribution is
`2ab [ln(a^2)-ln(b^2)]/(a^2-b^2)`, so exactly
\[
 \ln2\,J_{\beta_z}(X_z)
 =1+\frac{4z(1-z)\ln[(1-z)/z]}{1-2z}\le3.
\tag{MA.7}
\]
The inequality also follows from the rank-product theorem; its value
tends to one as `z` tends to zero. Consequently
\[
 \mathsf C_{\beta_z}(X_z)
 \ge\frac{1/[z(1-z)]-4}{\ln2}\longrightarrow\infty.
\tag{MA.8}
\]
For the genuine `F=K_(4,p) tensor K_(4,p)` and its complete true
complement, (MA.3)–4 imply
\[
 \mathsf C_{F^c\beta_z}(F^cX_z)
 =\mathsf C_{\beta_z}(X_z)+\Delta_z,
 \qquad 0\le\Delta_z\le J_{\beta_z}(X_z)\le3/\ln2.
\tag{MA.9}
\]
Both positive corrections diverge; their usable difference remains
bounded. This is true at every `p` in any fixed compact
`I subset (0,1/4)`.

The actual **channel** still has a fixed positive Choi gap. To check this
without a hidden limiting hypothesis, the unnormalized Choi matrix of
`K_(n,p)` is
`C=sum_P w_P |PV_n>><<PV_n|`. Pauli twirling gives
\[
 \sum_P|PV_n\rangle\!\rangle\langle\!\langle PV_n|
 =2^n I_B\otimes I_{A_n}.
\]
Since `min_P w_P=(p/3)^n` on this parameter range,
\[
 C\succeq(2p/3)^n I.
\tag{MA.10}
\]
For the two `n=4` blocks, their product Choi gap is at least
`(2p_min/3)^8>0`, uniformly on `I`. Thus a channel Choi gap alone does not
control the input-dependent modular corrections.

## 3. Every fixed-order raw commutator can vanish in this example

Let `ad_omega(Y)=[omega,Y]`. Directly from (MA.5), for every fixed
integer `k>=1`,
\[
 \boxed{\|\operatorname{ad}_{\beta_z}^{\,k}(X_z)\|_2^2
 =2z(1-z)(1-2z)^{2k}\longrightarrow0.}
\tag{MA.11}
\]
Only the `00,11` pair contributes. These norms therefore fail to control
`C_beta(X)`, which diverges by (MA.8). This is not a statement about a
carefully weighted resolvent norm: the missing inverse-eigenvalue
weights are exactly what matters.

The actual environment has the same raw-commutator pathology. For any
CPTP map `M`,
\[
 \|M(X_z)\|_2\le\|M(X_z)\|_1\le\|X_z\|_1
 =2\sqrt{z(1-z)}+2z(1-z).
\]
Since `||M(beta_z)||_infinity<=1`,
\[
 \|\operatorname{ad}_{M(\beta_z)}^{\,k}(M(X_z))\|_2
 \le2^k[2\sqrt{z(1-z)}+2z(1-z)]\longrightarrow0.
\tag{MA.12}
\]
Apply this to the complete actual `F^c`: every finite collection of raw
commutators tends to zero while its modular correction diverges.

This rules out replacing the resolvent correction by a bound depending
only on finitely many such unweighted commutators and the fixed channel
gap. It does **not** rule out controlling the **difference** in (MA.4)
by a properly normalized, support-safe physical coherence quantity.

## 4. The obstruction survives integration over the entire path

For the same common-root chord, the maximal/Belavkin–Staszewski divergence
and ordinary divergence obey
\[
 \int_0^1(1-s)\mathsf C_{\rho_s}(X_z)ds
 =\widehat D(\tau_z\|\beta_z)-D(\tau_z\|\beta_z).
\tag{MA.13}
\]
One verifies this by writing `T=beta^(-1/2)X beta^(-1/2)`:
the second derivative of
`Tr beta (I+sT) log_2(I+sT)` is `R_(rho_s)(X)`, and the ordinary
relative-entropy second derivative is `J_(rho_s)(X)`. Both have zero
value and first derivative at zero. Nonnegative Bregman integrals give
the support-safe endpoint limit.

Here `beta_z^(-1/2)tau_z beta_z^(-1/2)` has rank one, with its nonzero
eigenvalue `1/a+1/b=1/(ab)`. Since its `beta_z`-weighted trace is one,
\[
 \widehat D(\tau_z\|\beta_z)=-\log_2[z(1-z)],\qquad
 D(\tau_z\|\beta_z)=2h_2(z).
\tag{MA.14}
\]
Consequently
\[
 \boxed{\int_0^1(1-s)\mathsf C_{\rho_s}(X_z)ds
 =-\log_2[z(1-z)]-2h_2(z)\longrightarrow\infty.}
\tag{MA.15}
\]
The actual environment correction also has a divergent integral, because
the maximal divergence is exactly preserved by its congruence channel.
But the physically useful difference satisfies
\[
\boxed{\begin{aligned}
 0\le\int_0^1(1-s)
 [\mathsf C_{F^c\rho_s}(F^cX_z)-\mathsf C_{\rho_s}(X_z)]ds
 &=D(\tau_z\|\beta_z)-D(F^c\tau_z\|F^c\beta_z)\\
 &\le2h_2(z)\longrightarrow0.
\end{aligned}}
\tag{MA.16}
\]
This excludes paying the sum of the two positive integrated corrections
by local score deficits: at fixed `n=4` the latter remain bounded, while
that sum diverges. The example has pure joint input, so its actual net
score is `Xi-delta_1-delta_2=-2a_4<=0`. No positive gain is inferred.

## 5. A stable interface to the finite testing band

The safe object is the **already canceled** BKM loss, not either modular
correction separately. Define the actual binary-test contraction
\[
 L_\gamma^E=E_\gamma(\tau\|\beta)
             -E_\gamma(F^c\tau\|F^c\beta)\ge0,
\]
and define its reverse version by swapping the endpoint states. Then
\[
 \int_0^1(1-s)(\mathsf C_E-\mathsf C_A)ds
 =\frac1{\ln2}\int_1^\infty
       [L_\gamma^E/\gamma+(L_\gamma^E)^{\rm rev}/\gamma^2]d\gamma.
\tag{MA.17}
\]
This representation has no subtraction of two divergent positive
budgets. In the finite band `[Gamma,Gamma d_n^2]`, let its forward
contribution be `Delta_E^band`. The product-root estimates in PROOFS
A25.26 give the one-sided statement
\[
 0\le[D(\tau\|\beta)-D(F^c\tau\|F^c\beta)]-\Delta_E^{\rm band}
 \le C_n(\Gamma).
\tag{MA.18}
\]
Moreover the exact soft-layer version uses A25.18 with `E_gamma` replaced
by the nonnegative loss `L_gamma^E`; its hard/soft error still belongs
to `[-c_-,c_+]`, with the **same** constants, rather than estimating
two correction terms separately.

Thus B's cross-likelihood Pauli-coherence penalty for `L_gamma^E` can be
inserted directly into the common finite-band target. In particular the
remaining signed expression is
\[
 \mathcal H_\Gamma(\tau)
 =\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
 \frac{3E_\gamma(\tau\|\beta)-2E_\gamma(F\tau\|F\beta)-2L_\gamma^E}
      \gamma\,d\gamma.
\tag{MA.19}
\]
What is needed is a uniform comparison of this **combined** physical
area to `delta_1+delta_2`; neither RLD preservation nor a channel spectral
gap gives that comparison. A zero or small unweighted commutator is not
a replacement. The next useful theorem must retain the true weighted
cross-likelihood loss and legal external local reoptimization together.

## 6. A legitimate special class: the common input root commutes

There is a useful restricted class in which no subtraction of positive
modular corrections is necessary. If `[tau,beta]=0`, then
`[rho_s,X]=0` for every `s`, and hence
\[
 \mathsf C_{\rho_s}(X)=0,\qquad
 J_{\rho_s}(X)-J_{F^c\rho_s}(F^cX)
                 =\mathsf C_{F^c\rho_s}(F^cX).
\tag{MA.20}
\]
This class includes all inputs with flat marginals on their support
product, even when `tau` is entangled: their root is a scalar multiple of
the identity on that product. The environment correction is then a
single positive physical quantity and
\[
 0\le\int_0^1(1-s)\mathsf C_{F^c\rho_s}(F^cX)ds
 =D(\tau\|\beta)-D(F^c\tau\|F^c\beta)
 \le2\min\{S(\tau_1),S(\tau_2)\}.
\tag{MA.21}
\]
The finite-band coherence-loss interface (MA.17)–19 is therefore
especially transparent on this class. Its bound can still be linear in
`n`; it does not pay the local deficits. No reduction from all near-optimal
inputs to this commuting-root class has been proved, and imposing it for
free would change the original optimization problem.

