# Round 8 B: singlet-preserving code amplification and the remaining half-block problem

Date: 2026-10-19. Status: the representation-theoretic multiplier, explicit projector approximation, amplification adaptation, and coding-to-flat-score bounds below are proved, using the stated published coding/substate theorems and the stated one-shot blowing-up argument of Beigi--Tomamichel (2026). The two-block localization hypothesis in Section 8 is OPEN. H and a numerical tight capacity are not proved.

All entropies are in bits. All displayed fidelity values F are **squared fidelity**. The purified distance is sqrt(1-F).

## 1. Carefully distinguish the finite-block operational object

An entanglement-GENERATION scheme for K_n consists of a pure state |xi>_RA, with A in the full logical singlet input M_(n,0), a reference R of dimension M, and a CPTP receiver decoder D:B^n->C^M. Its success is

\[
 F=\langle\Phi_M| (\mathrm{id}_R\otimes\mathcal D\circ K_n)(\xi)|\Phi_M\rangle.
\tag{1.1}
\]

The reference marginal of xi need not be maximally mixed. This is a legal preparation-and-decoding experiment: Alice prepares xi before transmission and Bob acts only on his receiver output. It is not postselection on an environment event.

A standard entanglement-TRANSMISSION code instead fixes a maximally entangled reference/logical input and a CPTP encoder. We do not identify these finite-error objects. Morgan--Winter's published Proposition20 explicitly gives entanglement-generation codes; its large-smoothing application below is stated in that exact form. The asymptotic vanishing-error capacities agree, but no such asymptotic equivalence is used to discard a finite-error cost here.

Write E_n(f) for the supremum log2 M among the generation schemes in (1.1) with fidelity at least f. The dimension bound in Section6 ensures this supremum is finite when f>0.

## 2. The actual local Stinespring image is SU(2) invariant

Use the genuine four-dimensional Pauli environment:

\[
 W|\psi\rangle
 =\sqrt{4/5}|\psi\rangle_B|0\rangle_E
 +\sqrt{1/15}\sum_{a=x,y,z}\sigma_a|\psi\rangle_B|a\rangle_E.
\tag{2.1}
\]

For u in SU(2), the adjoint action on Pauli matrices defines a real orthogonal three-dimensional representation r(u). On E put v(u)=1 directsum r(u), with the convention chosen so

\[
 \boxed{Wu=[u_B\otimes v_E(u)]W.}\tag{2.2}
\]

The equality follows termwise from equal X,Y,Z Kraus weights. In infinitesimal form, with J_A^t=J_B^t=sigma_t/2 and

\[
 (J_E^t)_{ab}=-i\varepsilon_{tab},\qquad J_E^t|0\rangle=0,
\]

it reads

\[
 WJ_A^t=(J_B^t\otimes I+I\otimes J_E^t)W.
\tag{2.3}
\]

Thus the local image projection Pi_i=WW^* commutes with u_B tensor v_E. For n physical uses, let

\[
 \Pi^{\rm phys}_n=\bigotimes_{i=1}^n\Pi_i,
\]

and let P_(n,0) be the full input spin-zero projection, V_n its isometric parametrization. The complete singlet channel has Stinespring isometry U_n=W^{tensor n}V_n and image projection

\[
 \Pi^0_n=U_nU_n^*=W^{\otimes n}P_{n,0}W^{*\otimes n}.
\tag{2.4}
\]

Define the GLOBAL Haar projector on B^n E^n,

\[
 G_n=\int_{SU(2)}u_B(g)^{\otimes n}\otimes v_E(g)^{\otimes n}\,dg.
\tag{2.5}
\]

The group average of a unitary representation is its orthogonal invariant-subspace projector. Equation (2.2) implies

\[
 \boxed{\Pi^0_n=G_n\Pi^{\rm phys}_n=\Pi^{\rm phys}_nG_n.}\tag{2.6}
\]

Every Pi_i commutes with the global group action and with G_n. Notice that G_n is not being implemented as a decoder. It is only an operator used to construct a valid image-projector certificate.

## 3. The Haar multiplier has projective norm at most one

For an operator Z on B^n tensor E^n define the projective tensor norm induced by LOCAL OPERATOR-INFINITY norms,

\[
 \|Z\|_\pi
 =\inf\left\{\sum_j\|X_j\|_\infty\|Y_j\|_\infty:
 Z=\sum_jX_j\otimes Y_j\right\}.
\tag{3.1}
\]

This is the norm used by the one-shot blowing-up theorem. It is not a Hilbert--Schmidt projective norm.

Each integrand in (2.5) is a product of two unitaries and has projective norm one. Convexity, finite-dimensional continuity, and approximation of the Haar integral by finite convex sums give

\[
 \boxed{\|G_n\|_\pi\le1.}\tag{3.2}
\]

The norm is submultiplicative. Indeed, multiply two product decompositions: (X_i tensor Y_i)(X'_j tensor Y'_j)=X_iX'_j tensor Y_iY'_j, use local operator-norm submultiplicativity, sum, and take infima. Consequently

\[
 \|G_nZ\|_\pi\le\|Z\|_\pi.
\tag{3.3}
\]

Suppose Z_n commutes with G_n and approximates Pi_phys with

\[
 Z_n\Pi^{\rm phys}_n=\Pi^{\rm phys}_n Z_n=\Pi^{\rm phys}_n,
 \quad\|Z_n-\Pi^{\rm phys}_n\|_\infty\le a,
 \quad\|Z_n\|_\pi\le\Gamma.
\]

Then Z_n^0=G_n Z_n obeys

\[
 \boxed{
 Z_n^0\Pi_n^0=\Pi_n^0 Z_n^0=\Pi_n^0,
 \quad\|Z_n^0-\Pi_n^0\|_\infty\le a,
 \quad\|Z_n^0\|_\pi\le\Gamma.
 }\tag{3.4}
\]

All three conditions of the one-shot amplifier are preserved, with no loss of block length, no input-rank dependence, and no extra singlet overhead. The statement also holds for a product of singlet sectors, with independent Haar group elements for each input block.

## 4. Fully explicit elementary Chebyshev construction

This section avoids the unspecified universal approximation constant in the sharper NOR theorem. It gives a slightly weaker, but still Dini-summable, explicit overhead.

For n>=2 and an integer d>=1 put

\[
 x(k)=\frac{n+1-2k}{n-1},\quad x(0)=\frac{n+1}{n-1},\qquad
 p_{n,d}(k)=\frac{T_d(x(k))}{T_d(x(0))},
\tag{4.1}
\]

where T_d is the degree-d Chebyshev polynomial. For k=1,...,n, x(k) belongs to [-1,1], while x(0)>1. Thus

\[
 p_{n,d}(0)=1,\qquad
 \max_{1\le k\le n}|p_{n,d}(k)|\le\frac1{T_d((n+1)/(n-1))}.
\tag{4.2}
\]

The identity

\[
 \operatorname{arcosh}\frac{n+1}{n-1}
 =\ln\frac{\sqrt n+1}{\sqrt n-1}
 =2\operatorname{artanh}(1/\sqrt n)\ge2/\sqrt n
\]

and T_d(cosh z)=cosh(dz)>=exp(dz)/2 give

\[
 \max_{1\le k\le n}|p_{n,d}(k)|\le2e^{-2d/\sqrt n}.
\tag{4.3}
\]

Let Delta_i=I-Pi_i. These are commuting orthogonal projections. Define

\[
 Z_{n,d}=p_{n,d}\left(\sum_i\Delta_i\right).
\]

Its eigenvalue on the physical image is one, and every other eigenvalue has absolute value bounded by (4.3). Hence it interpolates and approximates Pi_phys exactly as required in (3.4).

### Projective norm

Expand the polynomial in the binomial basis,

\[
 p_{n,d}(x)=\sum_{s=0}^d a_s\binom{x}{s},
 \quad
 a_s=\sum_{k=0}^s(-1)^{s-k}\binom sk p_{n,d}(k).
\]

For d<=n, all values at integers k<=d have absolute value <=1, so |a_s|<=2^s. The commuting-projection identity

\[
 \binom{\sum_i\Delta_i}{s}
 =\sum_{|S|=s}\prod_{i\in S}\Delta_i
\]

then makes Z_(n,d) a sum of operators on at most d physical B_iE_i pairs.

An operator A on B_S E_S has

\[
 \|A\|_\pi\le\min\{(\dim B_S)^2,(\dim E_S)^2\}\|A\|_\infty.
\]

To see this, expand A in the matrix units of either subsystem. Each block has operator norm <=||A||_infty, and there are dimension-squared blocks. For the actual local dimensions dimB=2, dimE=4, put kappa=min(2^2,4^2)=4. Each product of Delta_i is a projection of norm at most one, so

\[
 \|Z_{n,d}\|_\pi
 \le\sum_{s=0}^d\binom ns(2\kappa)^s.
\]

For d<=n/2, the standard binomial-entropy bound gives

\[
 \boxed{
 \|Z_{n,d}\|_\pi\le
 \Gamma_{n,d}:=8^d2^{n h_2(d/n)}.
 }\tag{4.4}
\]

One direct proof of sum_(s<=d)binom(n,s)<=2^(nh(d/n)) multiplies each term by t^s(1-t)^(n-s), t=d/n, observes this weight is at least t^d(1-t)^(n-d), and uses the binomial theorem.

All entries of p_(n,d) are rational for integer n,d. A strict implementation can choose d by the rational test

\[
 T_d((n+1)/(n-1))^2\ge4n^{s+2}
\tag{4.5}
\]

when an input success lower bound is n^(-s), s a nonnegative integer. No floating-point transcendental comparison is necessary.

## 5. Same-block amplification for the complete singlet channel

The one-shot blowing-up argument of Beigi--Tomamichel, Theorem4, requires only the three properties in (3.4), with

\[
 a\le\frac{\varepsilon\sqrt F}{2}.
\]

Its proof applies to an arbitrary normalized initial RA state in the channel domain and a receiver decoder; the success effect on RB obeys Tr_R Q=I_B/M. Replacing its final one-shot coding invocation by the exact published entanglement-generation form of Morgan--Winter, Proposition20, gives an entanglement-generation scheme on the SAME channel with

\[
 F'\ge1-\varepsilon^2,
\]

\[
 \boxed{
 \log_2 M'\ge\log_2M+\log_2F-2\log_2\Gamma
 -4\log_2(2/\varepsilon)-1.
 }\tag{5.1}
\]

The normalized top eigenvector |psi> used in the original argument belongs to the image of U_n=W^nV_n, by (3.4). The vector proportional to Z_n^0 Q|psi> is only a smoothing candidate for its conditional min-entropy; because Z_n^0 approximates the image projector, this smoothing candidate need not itself belong to that image. The one-shot coding proposition is applied to |psi>, with its legal input U_n^dagger|psi>, and therefore the generated input remains in the COMPLETE singlet domain. No postselection operation on E is supplied to either party.

For clarity, the proof's operative min-entropy step is as follows. Pull the receiver's maximally entangled target test back to Q_RB. Choose a normalized top eigenvector |psi> of Pi_n^0 Q Pi_n^0 with eigenvalue lambda>=F. The vector proportional to Z_n^0 Q|psi> is within purified distance epsilon/2 of |psi>. A projective decomposition Z_n^0=sum X_j tensor Y_j bounds its complementary marginal by a positive state tensored with I_R, with scaling at most Gamma^2/(M lambda). Hence

\[
 H_{\min}^{\varepsilon/2}(R|E)_\psi
 \ge\log_2M+\log_2F-2\log_2\Gamma.
\]

Morgan--Winter Proposition20, with smoothing epsilon/2 and coding error epsilon/2, gives (5.1). This is the imported one-shot argument; the new channel-family step is the norm-one Haar multiplier (3.4).

### All-n parameters for an arbitrary success threshold

For every even n>=4 and p in (0,1], define

\[
 d_n(p)=\left\lceil\frac{\sqrt n}{2}\ln\frac{4n}{\sqrt p}\right\rceil,
\]

\[
 B_n(p)=
 \begin{cases}
 3d_n(p)+n h_2(d_n(p)/n),&d_n(p)\le n/2,\\
 2n,&d_n(p)>n/2.
 \end{cases}\tag{5.1a}
\]

In the first case use the Chebyshev approximation and Gamma=2^(B_n(p)). In the second case use the EXACT projector Pi_n^0, whose projective norm is <=4^n by (3.3) and the local dimension bound. The approximation error is then zero. Thus every n is covered, without an undefined small-block range.

For epsilon=1/n, (4.3) and the displayed degree imply error <=sqrt(p)/(2n). Any input scheme with F>=p can therefore be amplified with (5.1), using log2 Gamma=B_n(p).

### Explicit polynomial-success parameters

Let n be even, n>=4, and F>=n^(-s), with fixed nonnegative integer s. Set epsilon=1/n and choose

\[
 d=\left\lceil\frac{\sqrt n}{2}
 [\ln4+(1+s/2)\ln n]\right\rceil.
\tag{5.2}
\]

Whenever d<=n/2, (4.3) is <=(1/2)n^(-1-s/2)<=epsilon sqrtF/2. Equations (3.4), (4.4), and (5.1) give F'>=1-n^(-2) and

\[
 \log_2M'\ge\log_2M-s\log_2n
 -2[3d+n h_2(d/n)]-4\log_2(2n)-1.
\tag{5.3}
\]

This has no unknown capacity parameter. The condition d<=n/2 is fully checkable and holds for every

\[
 n\ge n_0(s):=256(s+3)^4.
\tag{5.4}
\]

To verify (5.4), write u=sqrt n and lambda=s+2. Then the ceiling in (5.2) is at most (u/2)[ln4+lambda ln u]+1. For u>=16(s+3)^2, use ln u<=sqrt u, lambda sqrt u<=u/4, and ln4+2/u<=u/4. This even gives d<=n/4. Small n may be handled with the exact projector G_n Pi_phys and ||.||_pi<=4^n; finitely many exceptions do not affect Dini summability.

## 6. High-fidelity generation or CPTP encoding gives an actual flat-score witness

Suppose a generation scheme has output rank M' and squared fidelity >=1-epsilon^2. Its pure input |xi>_RA has S(rho_A)=S(rho_R)<=log M'. Fuchs--van de Graaf gives trace distance <=epsilon from the decoded maximally entangled target. Winter's conditional entropy continuity inequality gives

\[
 I(R\rangle\widehat A)\ge
 (1-2\varepsilon)\log_2M'-g(\varepsilon),
 \quad
 g(\varepsilon)=(1+\varepsilon)h_2(\varepsilon/(1+\varepsilon)).
\]

Coherent information cannot increase under the receiver decoder, so the ACTUAL input score satisfies

\[
 \boxed{
 T_2(\rho_A,K_n)\ge(1-4\varepsilon)\log_2M'-2g(\varepsilon).
 }\tag{6.1}
\]

This conclusion does not assert that rho_A is flat.

It also holds if the starting scheme is described by a general CPTP encoder. Apply each encoder Kraus operator to the maximally entangled input. The result is an ensemble of normalized pure RA states, and fidelity to the pure target is linear in that ensemble. Some branch therefore has success at least the ensemble average. Selecting that pure state as an input is legitimate for the all-input a_n optimization; it is not an extra heralded encoder resource. Apply (6.1) to that branch.

Every such output has Schmidt number at most d_n=dim M_(n,0). A normalized pure state of Schmidt rank at most d_n has overlap with Phi_M' at most d_n/M', by Cauchy--Schwarz on its coefficient matrix; mixtures and local CPTP operations preserve this bound. Consequently

\[
 F'\le d_n/M',\qquad
 \log_2M'\le\log_2d_n-\log_2(1-\varepsilon^2).
\tag{6.2}
\]

For epsilon=1/n and n>=4, this is <=n+1. Since 4 epsilon(n+1)<=5 and 2g(epsilon)<=2(1+epsilon)<=5/2, (6.1) yields

\[
 a_n\ge\log_2M'-8.
\]

Now use the PROVED Round7 spectral-normal-form inequality a_n<=b_n+c_(d_n), where

\[
 c_{d_n}\le\log_2(1+\ln d_n)\le\log_2(n+1).
\]

More constructively, decompose the chosen rho_A into its finite nested flat-code ensemble and select a term with score at least T2(rho_A)-c_(d_n). It stays inside M_(n,0). Thus the amplifier produces a legal local flat comparison code, with

\[
 \boxed{
 b_n\ge\log_2M+\log_2F
 -2\log_2\Gamma-4\log_2(2n)-9-c_{d_n}.
 }\tag{6.3}
\]

For F>=n^(-s), define the explicit loss

\[
 A_s(n)=2B_n(n^{-s})
 +(s+4)\log_2n+13+c_{d_n},
\tag{6.4}
\]

with the piecewise definition (5.1a). For every even n>=4 this proves

\[
 \boxed{E_n(n^{-s})\le b_n+A_s(n).}\tag{6.5}
\]

The proof constructs the flat input from the amplification result; it does not assume the amplifier has an isometric encoder or a flat reference marginal.

For a general fixed threshold p>0, the complete all-n overhead is

\[
 \Lambda_n(p)=-\log_2p+2B_n(p)+4\log_2(2n)+9+c_{d_n},
\tag{6.5a}
\]

so E_n(p)<=b_n+Lambda_n(p). At p=15/64 the same argument as (6.6) gives an explicit O(sqrt n log^2(n+1)) eventual envelope, or simply use p>=n^(-2) for n>=4 and the operational monotonicity E_n(p)<=E_n(n^(-2))<=b_n+A_2(n). No monotonicity of the displayed piecewise overhead itself is assumed.

### Explicit summable scale

For n>=n0(s), the elementary estimates h2(t)<=t log2(e/t), c_(d_n)<=log2(n+1), and (5.2) give the convenient loose envelope

\[
 \boxed{A_s(n)\le10(s+4)\sqrt n\,\log_2^2(n+1).}\tag{6.6}
\]

For example, put ell=log2(n+1). Then d<=(s+5)sqrt(n)ell/4, log2 Gamma<=d log2(8en/d)<=4d ell, and the remaining terms in (6.4) are <=(s+5)ell+13. These imply (6.6) with room to spare.

Let q=2^(-1/2). Its dyadic normalized tail is explicitly finite:

\[
 \sum_{j\ge0}\frac{A_s(2^jn)}{2^jn}
 \le\frac{10(s+4)}{\sqrt n}
 \left[
 \frac{\ell^2}{1-q}
 +\frac{2\ell q}{(1-q)^2}
 +\frac{q(1+q)}{(1-q)^3}
 \right].
\tag{6.7}
\]

This is a Dini estimate for the amplification overhead; the Round7 fusion-length accounting must still be used when converting a completed converse into a capacity window.

A sharper imported NOR polynomial from Sherstov / Beigi--Tomamichel gives d=O(sqrt(n log n)) and hence A_s=O(sqrt n log^(3/2)n). We do not call that fully numerically explicit without fixing its universal approximation constant. The elementary construction above is the default quantitative claim.

## 7. Why T2 has a direct one-shot meaning: substate plus coding

For a flat code of dimension D, let Omega_RE be its genuine complementary state and sigma=I_R/D tensor Gamma_E. Put delta=D2(Omega||sigma). The quantum substate theorem in Jain--Nayak, Theorem1, uses observational divergence D_obs, which obeys D_obs<=delta+1. With its squared-fidelity smoothing parameter 1/2, it gives a NORMALIZED Omega' such that

\[
 F(\Omega',\Omega)\ge1/2,
 \qquad \Omega'\le2^{2\delta+3}\sigma.
\tag{7.1}
\]

Therefore

\[
 H_{\min}^{1/\sqrt2}(R|E)_\Omega
 \ge\log_2D-2\delta-3=T_2(\pi_P,K_n)-3.
\tag{7.2}
\]

The smoothed state's R marginal need not be flat. No such constraint is imposed by the smooth min-entropy coding theorem. Morgan--Winter Proposition20 applies to the original actual pure input and its smooth min-entropy. Choose smoothing 3/4>=1/sqrt2 and additional coding error 1/8, for total purified-distance error 7/8. The integer rounding costs at most one bit, giving

\[
 \boxed{
 \exists\text{ legitimate generation scheme for }K_n:
 \quad F\ge15/64,
 \quad\log_2M\ge T_2(\pi_P,K_n)-16.
 }\tag{7.3}
\]

If the right-hand side is negative, the dimension-one scheme suffices. The coefficients are explicit: substate costs 3 bits, random coding costs 4 log2(8)=12 bits, and rounding costs 1 bit. This is an application of existing substate and one-shot coding theorems, not a new form of those theorems.

Consequently

\[
 b_n-16\le E_n(15/64).
\tag{7.4}
\]

For n>=4, 15/64>=n^(-2), so Sections5--6 also imply

\[
 E_n(15/64)\le E_n(n^{-2})\le b_n+A_2(n).
\tag{7.5}
\]

Thus b_n is, within an explicit sublinear overhead, the logarithmic dimension of an operational generation task even at fixed nonvanishing error. This establishes a rigorous operational bridge and does not compare the two-block and one-block optima.

### Optional finite conversion to a standard transmission seed

If a pure generation scheme of dimension M has fidelity F>0, write xi=(I tensor A)Phi_M, so A^*A=M rho_R^T. For C>1 let P_g project onto eigenvectors of rho_R with eigenvalues <=C/M. The bad projector has rank <M/C. For a purified decoded output, the contribution of its bad-reference part to the target maximally entangled amplitude has norm at most 1/sqrtC. The reverse triangle inequality gives unnormalized good-part root fidelity at least sqrtF-1/sqrtC.

The operator A P_g^T/sqrtC is a contraction. Complete it to a CPTP encoder by arbitrary failure Kraus operators into the singlet input domain. Since the success contribution is a positive summand of the final output, the resulting standard transmission code has

\[
 F_{\rm trans}\ge\frac{(\sqrt F-1/\sqrt C)_+^2}{C}.
\]

Choosing C=4/F gives

\[
 \boxed{F_{\rm trans}\ge F^2/16,\qquad M_{\rm trans}=M.}\tag{7.6}
\]

This optional conversion has a real finite fidelity cost. We do not silently identify generation and transmission at the same fidelity.

## 8. The remaining operational half-block localization hypothesis

The preceding results isolate a SUFFICIENT new bridge, not an established theorem. Fix a nonnegative integer s and an explicit Dini-summable loss ell(n). For every joint flat code P in M_(n,0) tensor M_(n,0), ask for two local generation schemes for the ACTUAL K_n, with legal Bob-only decoders, such that

\[
 F_1,F_2\ge n^{-s},
\qquad
 \log_2M_1+\log_2M_2
 \ge T_2(\pi_P,K_n^{\otimes2})-\ell(n).
\tag{8.1 OPEN}
\]

The two local inputs can be newly chosen and need not equal the joint code's marginals. They must lie in the complete local singlet domains. No environment access, postselection-conditioned fidelity, auxiliary free entanglement, or two-way communication is allowed.

If (8.1) holds, (6.3)--(6.5) construct two legal local flat comparison codes and prove

\[
 T_2(\pi_P,K_n^{\otimes2})
 \le2b_n+\ell(n)+2A_s(n).
\tag{8.2 CONDITIONAL}
\]

The resulting h0(n)=ell(n)+2A_s(n) has an explicit Dini-summable scale whenever ell does. This would be enough for the frozen finite-window route, despite being weaker than the originally preferred sqrt(n log n) scale.

Equation (7.3) already turns a joint score into a constant-success generation code on **2n** physical sites. It does NOT split that code into two n-site schemes. The missing content in (8.1) is exactly that localization/direct-sum step. No known general covariance or one-shot coding theorem supplies it automatically. Our proof makes no claim that it is easier than the original all-code entropy comparison.

### Equivalent operational excess, up to the established Dini costs

One can also state the missing statement without referring to a particular joint score. Let E_n^(2)(p) be the generation optimum for K_n tensor K_n, whose domain is M_(n,0) tensor M_(n,0); it is NOT the complete K_(2n) domain. Write

\[
 J_n=\max_{P\subseteq M_{n,0}^{\otimes2}}T_2(\pi_P,K_n^{\otimes2}),
 \qquad F_n=J_n-2b_n,
 \qquad p_0=15/64.
\]

By (7.3), J_n-16<=E_n^(2)(p0). Conversely, the same Haar argument with two independent SU(2) group elements gives

\[
 E_n^{(2)}(p_0)\le J_n+\Lambda_n^{(2)}(p_0),
\]

where Lambda_n^(2) is (6.5a) with physical length 2n and normal-form constant c_(d_n^2). Its construction preserves each separate singlet sector. Every part of its overhead is already explicit and Dini-summable.

Consequently the operational excess

\[
 X_n=E_n^{(2)}(p_0)-2E_n(p_0)
\]

obeys the two-sided comparison

\[
 \boxed{
 F_n-16-2\Lambda_n(p_0)
 \le X_n
 \le F_n+\Lambda_n^{(2)}(p_0)+32.
 }\tag{8.3}
\]

Thus the open Dini bound on F_n is equivalent, up to the PROVED Dini costs, to an open Dini bound on the operational excess X_n. In particular, a theorem

\[
 E_n^{(2)}(p_0)\le2E_n(p_0)+r_n
 \quad\text{with explicit Dini-summable }r_n
 \tag{8.4 OPEN}
\]

would give

\[
 F_n\le r_n+2\Lambda_n(p_0)+16.
\tag{8.5 CONDITIONAL}
\]

The new interpretation is a finite-success quantum direct-sum/localization problem for the complete singlet channels. It does not claim an unconditional direct-sum theorem, and a bound only in terms of the unknown asymptotic capacity is not enough.

## 9. Why arbitrary leakage NP tests cannot be inserted as code success

A receiver decoder defines an RB test

\[
 Q_{RB}=(\mathrm{id}_R\otimes\mathcal D^*)(\Phi_M),
 \qquad0\le Q\le I,\quad\operatorname{Tr}_R Q=I_B/M.
\tag{9.1}
\]

The exact Choi normalization is used in the blowing-up marginal bound. A Neyman--Pearson test of Omega_RE-gamma sigma_RE acts on the TRUE ENVIRONMENT and R. It is generally neither a Bob-accessible test nor a decoder Choi operator satisfying (9.1). The low-degree projector approximation acts jointly on B_iE_i pairs and has a controlled projective norm; it is not a local observable approximation of the environment likelihood ratio. The two facts therefore cannot be conflated.

Substate plus coding in Section7 is one legitimate way to convert a complementary entropy statement into a Bob decoder, with its stated constants. It does not establish the cross-half localization in Section8.

## 10. Full-text strong-converse applicability audit

This note checks and uses Beigi--Tomamichel2609.11771v2 (2026-09-30). A matching date alone is not used to identify any previously uploaded attachment.

Theorem1 of2609.11771 states exponential decay for rates above the UNKNOWN regularized Q(N). Its Section5 explicitly inputs Fact3, the regularized weak converse. The proof takes r=Q(N)+gamma, chooses Q(N)<r0<r, obtains epsilon,n0 from the weak converse, and chooses theta so

\[
 2h_2(\theta)+2\theta\log_2(2\kappa)<r-r_0.
\]

Its exponent is

\[
 \alpha_\gamma=\min\left\{c\theta^2/8,
 (r-r_0)/4-h_2(\theta)/2-\theta\log_2(2\kappa)/2\right\}>0.
\]

It converts an above-capacity low-success code into a high-success code contradicting the weak converse. This proves a success/error threshold at an unknown regularized number. It does not supply a lower estimate a_n>=nQ(N)-expliciterror, or a half-block localization theorem.

One should not infer that all its finite constants are necessarily non-effective: weak-converse continuity estimates can make fidelity tolerances and sufficiently-large-n conditions explicit in a promised gap and the channel dimensions. The missing direction for the present task is an effective finite-block ACHIEVABILITY/regularization modulus. The paper's one-shot image-projector method remains useful through the fully stated singlet adaptation above.

## 11. Primary provenance and independent audit

- S. Beigi and M. Tomamichel, *Strong Converses for Quantum Channel Capacities from Blowing-Up Lemmata*, arXiv:2609.11771v2, https://arxiv.org/abs/2609.11771v2 . We use its one-shot projective-norm amplification argument (Theorem4), with the entanglement-generation conclusion directly justified by the published Proposition20 below. Theorem1 alone is not used as a capacity modulus.
- C. Morgan and A. Winter, *Pretty strong converse for the quantum capacity of degradable channels*, IEEE TIT60,317(2014), arXiv:1301.4927v3, Proposition20 and its appendix proof, https://arxiv.org/pdf/1301.4927 . The one-shot coding proposition is valid for arbitrary channels and arbitrary pure test inputs, independent of the degradable-channel restriction in the paper's main converse theorem. Its conclusion is explicitly entanglement generation, with purified-distance error equal to smoothing plus coding error.
- R. Jain and A. Nayak, *Short proofs of the Quantum Substate Theorem*, IEEE TIT58,3664(2012), arXiv:1103.6067v2, Theorem1, https://www.math.uwaterloo.ca/~anayak/papers/JainN12.pdf . Squared fidelity smoothing and observational divergence conventions were checked directly.
- A. Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, CMP347,291(2016), arXiv:1507.07775v6, https://arxiv.org/pdf/1507.07775 . Supplies the conditional-entropy continuity bound used in (6.1).

Agents A and D independently checked the covariance projection identity, norm-one Haar multiplier, preservation of all three amplifier hypotheses, and the entropy/flat-score return. D separately checked the substate constants and finite generation-to-transmission conversion. Strict scalar and local covariance checks are in `certify_singlet_amplification.py`.
