# Round 12 A: complete reset entropy, the correct KL Fourier object, and its dimension barrier

**Status.** The all-code effective compensation theorem M remains open. This branch supplies a new-to-project, full-reference entropy-rank leakage certificate; an exact all-order two-kernel identity for the actual Pauli channel; and two rigorous limitations of using the low-degree KL cutoff as a dimension-free entropy contraction. These are finite-block theorems, uniform over the noise interval stated below, not a new best capacity upper bound or a proof of M.

Information logarithms are base two. Natural logarithms occur only inside the explicitly defined function phi and BKM differentiation. Let L be the physical block length, H=(C^2)^tensor L, W:C^D->H an isometry, P=WW†, and pi_P=P/D. In the actual joint problem L=2n and ran W is contained in the complete singlet space A_n tensor A_n; every theorem below remains valid on that restricted domain without changing W or the reference.

The physical channel is

\[
 N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
 \qquad \eta=\eta_p=1-\frac{4p}{3}.
\tag{A1}
\]

Thus N_p=T_eta, where T_eta(X)=eta X+(1-eta)Tr(X)I/2. We work with 0<p<=1/4, hence 2/3<=eta<1. The complete flat purification is |Psi_P>=(I_R tensor W)|Phi_D>, with R=C^D. Its actual outputs are omega_RB and omega_RE, with omega_R=pi_R=I_R/D. Define

\[
 \delta_p(P)=I(R:E),\qquad
 t_p(P)=\log D-2\delta_p(P).
\tag{A2}
\]

All environments below are the true Pauli Stinespring environments. No auxiliary environment or input flag is made available for free.

## A. Literature first: what is used and what is not

1. **Li Gao and Long Zhao, Tight Entropy Contraction of Generalized Quantum Depolarization**, arXiv:2608.19685v1, 20 August 2026 (HTML dated 24 August). Sections 2.2, 3.3--3.4; Corollary 3.10; Example 4.2, equation (57). This gives the sharp order-controlled convexity ratio and its reference-complete reset application. We reconstruct below every inequality needed in this branch, including the product tensorization proof. Its results concern contraction relative to a conditional expectation, not arbitrary-pair quantum SDPI or the signed local-slack inequality in M. https://arxiv.org/html/2608.19685v1
2. **Li Gao and Cambyse Rouze, Complete entropic inequalities for quantum Markov chains**, arXiv:2102.04146v3, Section 2.3, Theorem 1.1 and Sections 3--5. This is the primary background for BKM estimates, complete indices and conditional expectations. https://arxiv.org/html/2102.04146v3
3. **Yu Cao, Counter-examples for Tensorization Property of Strong Data Processing Inequality for Quantum Divergences**, arXiv:2608.13204v1, Proposition 4 and Section 3.4. Ordinary fixed-reference Umegaki SDPI constants fail to tensorize for some channels; this does not refute tensorization of the special complete reset inequality proved here, and it does not refute depolarizing M. https://arxiv.org/html/2608.13204v1
4. **Ashley Montanaro and Tobias Osborne, Quantum boolean functions**, arXiv:0810.2435v5, Section 5 and Theorem 8.4; **Christopher King, Hypercontractivity for semigroups of unital qubit channels**, arXiv:1210.8412, Theorem 1. These supply the ordinary normalized Schatten hypercontractivity used only in Section E's explicitly delimited recipe. https://arxiv.org/pdf/0810.2435 ; https://arxiv.org/pdf/1210.8412
5. **Salman Beigi, Improved Quantum Hypercontractivity Inequality for the Qubit Depolarizing Channel**, arXiv:2105.00462v2, Theorems 2--4. Its entropy-sensitive improvements may use information beyond our standard recipe. We do not claim to rule them out; they do not by themselves prove the complete-reference local-slack inequality. https://arxiv.org/html/2105.00462v2
6. **Sebastian Stengele et al., Modified logarithmic Sobolev inequalities for CSS codes**, arXiv:2510.03090v2. Introduction, main theorem hypotheses and Sections 5--6. This uses Gibbs-state mixing/conditional expectations under spatial conditions. Arbitrary capacity-optimal singlet code projectors need not be Gibbs states satisfying those assumptions. https://arxiv.org/html/2510.03090v2

The Gaussian/continuous-variable analogy does not remove the need to preserve the centered logical-reference object in Sections C--D. No theorem about ordinary scalar functions is promoted to a complete quantum-reference assertion without proof.

## B. A self-contained complete entropy-rank leakage certificate

### B.1 An order-controlled convexity ratio

For x>0 define

\[
 \phi(x)=x\ln x-x+1,\qquad
 b_\eta(C)=\frac{\phi(1+\eta(C-1))}{\phi(C)},\quad C>1.
\tag{B1}
\]

**Lemma B1.** For states rho,sigma on a finite-dimensional common support, supp rho subset supp sigma and rho<=C sigma, C>1,

\[
 D(\eta\rho+(1-\eta)\sigma\Vert\sigma)
 \le b_\eta(C)D(\rho\Vert\sigma),\qquad 0\le\eta\le1.
\tag{B2}
\]

The formula is independent of the logarithm base used for both relative entropies.

**Proof, including the noncommutative step.** Set H=rho-sigma, rho_s=sigma+sH. On the support of sigma, rho_s>0 for 0<=s<1. With natural-log BKM form

\[
 g_X(H)=\int_0^\infty\operatorname{Tr}
 [H(X+uI)^{-1}H(X+uI)^{-1}]\,du,
\tag{B3}
\]

Frechet differentiation of log gives f(s)=D_nat(rho_s||sigma), f(0)=f'(0)=0, f''(s)=g_(rho_s)(H). Hence

\[
 f(z)=\int_0^z(z-s)g_{\rho_s}(H)\,ds.
\tag{B4}
\]

For positive definite X<=Y, the quadratic form g_X(H)>=g_Y(H). Indeed, if A=(X+uI)^-1 and B=(Y+uI)^-1, then A>=B>=0, and

\[
 A^T\otimes A-B^T\otimes B
 =(A^T-B^T)\otimes A+B^T\otimes(A-B)\succeq0.
\]

Vectorizing H proves the inequality for every u and then after integration. Also g_(cX)(H)=g_X(H)/c by substituting u=cv.

Write a=C-1. For 0<=s<t<1,

\[
 \frac{1+at}{1+as}\rho_s-\rho_t
 =\frac{t-s}{1+as}(C\sigma-\rho)\succeq0.
\tag{B5}
\]

Thus h(s)=(1+as)g_(rho_s)(H) is nondecreasing. Introduce the finite positive measure dmu(s)=(1-s)/(1+as) ds on [0,1], and

\[
 r_\eta(s)=\frac{(\eta-s)_+}{1-s}.
\]

This is nonincreasing. The reverse Chebyshev inequality follows directly from the nonpositive double integral of (h(s)-h(t))(r_eta(s)-r_eta(t)) against mu tensor mu. Therefore

\[
 \frac{f(\eta)}{f(1)}
 =\frac{\int h r_\eta\,d\mu}{\int h\,d\mu}
 \le\frac{\int r_\eta\,d\mu}{\int d\mu}.
\tag{B6}
\]

The two scalar integrals are

\[
 \int_0^z\frac{z-s}{1+as}\,ds
 =\frac{\phi(1+az)}{a^2}.
\tag{B7}
\]

Their ratio is exactly B1. If rho is rank deficient, replace it first by (1-epsilon)rho+epsilon sigma, use the same order C, and pass to epsilon down to zero by finite-dimensional entropy continuity. If rho=sigma the claim is trivial. This proves B2 without assuming the states commute. QED.

The scalar-weight proof is a derivation, not a new priority claim: it reconstructs the applicable Gao--Zhao convexity-ratio result.

### B.2 Why the complete qubit reset index is at most four

For a qubit A and an arbitrary finite reference R, define the trace-preserving conditional expectation

\[
 E_A(\rho_{RA})=\rho_R\otimes I_A/2.
\tag{B8}
\]

Pinching in a fixed orthonormal basis of A gives rho<=2 sum_i |i><i|rho|i><i|. Each diagonal R block rho_ii<=rho_R because rho_R=sum_i rho_ii. Therefore

\[
 \rho_{RA}\preceq2I_A\otimes\rho_R=4E_A(\rho_{RA}).
\tag{B9}
\]

The same argument with d basis vectors proves rho_RA<=d I_A tensor rho_R=d^2 E_A rho for a d-dimensional A. The constant four is attained by a two-qubit maximally entangled state, so no reference dimension enters.

Apply Lemma B1 with C=4 and sigma=E_A rho. Since E_A fixes rho_R and T_eta rho=eta rho+(1-eta)E_A rho,

\[
 D((\operatorname{id}_R\otimes T_\eta)\rho\Vert E_A\rho)
 \le c_p D(\rho\Vert E_A\rho),
\quad
 c_p:=b_{\eta_p}(4)=\frac{\phi(4-4p)}{4\ln4-3}.
\tag{B10}
\]

Here 1+3 eta_p=4-4p. Strict convexity of phi gives 0<c_p<eta_p<1 for 0<p<3/4. This coefficient remains valid for every additional untouched quantum system, which is the crucial completeness property.

### B.3 Finite product tensorization: the full quantum-reference chain rule

Let A_1,...,A_L be qubits, R arbitrary, E_i the reset of A_i, and E_all=E_1...E_L. Write T_i for T_eta on A_i. We prove

\[
 D((\operatorname{id}_R\otimes T_\eta^{\otimes L})\rho
     \Vert\rho_R\otimes I/2^L)
 \le c_p D(\rho\Vert\rho_R\otimes I/2^L).
\tag{B11}
\]

For a trace-preserving conditional expectation E_i and an E_i-invariant reference sigma, the exact Pythagorean chain rule is

\[
 D(\rho\Vert\sigma)
 =D(\rho\Vert E_i\rho)+D(E_i\rho\Vert\sigma).
\tag{B12}
\]

To check it, expand the relative entropies. Both log(E_i rho) and log sigma lie in the fixed algebra of E_i (including the untouched quantum systems), so their traces against rho equal their traces against E_i rho. Supports are inherited by positivity; regularization handles kernels.

Assume B11 proved for L-1 qubits and let T_rest=T_2...T_L. Applying B12 after T_1 T_rest yields

\[
\begin{aligned}
 D(T_1T_{\rm rest}\rho\Vert E_{\rm all}\rho)
 &=D(T_1T_{\rm rest}\rho\Vert E_1T_{\rm rest}\rho)
   +D(E_1T_{\rm rest}\rho\Vert E_{\rm all}\rho)\\
 &\le c_p D(T_{\rm rest}\rho\Vert E_1T_{\rm rest}\rho)
   +c_p D(E_1\rho\Vert E_{\rm all}\rho)\\
 &\le c_p[D(\rho\Vert E_1\rho)
             +D(E_1\rho\Vert E_{\rm all}\rho)]\\
 &=c_p D(\rho\Vert E_{\rm all}\rho).
\end{aligned}\tag{B13}
\]

The first term uses complete one-qubit B10, with R and all other qubits as the reference. The second uses the induction hypothesis on E_1 rho. The next line is ordinary data processing under T_rest and commutation E_1 T_rest=T_rest E_1. Thus this special tensorization is proved without assuming generic quantum SDPI tensorization. The case L=1 is B10.

### B.4 Apply the complete inequality to the actual encoded purification

For rho=Psi_P, the input relative entropy in B11 equals L+log D because Psi_P is pure and its R marginal is uniform. On Bob's actual output,

\[
 D(\omega_{RB}\Vert\pi_R\otimes I_B/2^L)
 =I(R:B)_\omega+D(\omega_B\Vert I_B/2^L)
 \ge I(R:B)_\omega.
\tag{B14}
\]

The full RBE state is pure, so I(R:B)+I(R:E)=2S(R)=2 log D. Combining B11--B14 gives the certificate

\[
 \boxed{\delta_p(P)\ge
     \max\{0,(2-c_p)\log D-c_p L\}.}
\tag{B15}
\]

Equivalently,

\[
 \boxed{t_p(P)\le2c_p L-(3-2c_p)\log D.}
\tag{B16}
\]

B15 is valid for arbitrary actual code isometries, including all degenerate exact-k codes in the complete joint singlet domain. Its coefficient is explicit throughout the whole interval; no numerical point is a proof criterion. It may be added inside the maximum defining the inherited leakage certificate ell(P,p).

For L=2n, any hypothetical violation t_p(P)>2b_n^k+r must therefore obey

\[
 2b_n^k+r<\log D
 <\frac{4c_p n-2b_n^k-r}{3-2c_p}.
\tag{B17}
\]

This can be intersected with every inherited rank window, but it does not in general make the window empty or sublinear. As an independent coding consequence, any sequence with vanishing complete leakage per physical use satisfies R<=c_p/(2-c_p). This is a generally weak capacity upper screen; no best-known-bound or priority claim is made. In particular it does not replace matching achievable constructions or the regularization-tail theorem.

### B.5 A certified strict improvement of the inherited leakage certificate, with its limited role

The new term is not merely a redundant maximum. The inherited random-copy and anti-flag certificate is

\[
 \ell_p^{\rm old}(P)=\max\{\mathcal J_{4p/3}(P),\ \log D-f_P(1-4p),\ 0\}.
\tag{B18}
\]

For every physical flat code, it obeys the universal ceiling

\[
 \ell_p^{\rm old}(P)\le4pL.
\tag{B19}
\]

Indeed, I(R:A_S)<=2|S| gives J_q<=2qL=8pL/3. Put Delta=L-log D. By data processing of D(pi_P||I/2^L)=Delta under partial trace, S(A_S)>=|S|-Delta. Consequently f_P(1-4p)>=(1-4p)L-Delta, giving log D-f_P(1-4p)<=4pL.

On the **whole** interval 0<p<=1/16 the coefficient satisfies

\[
 2(1-c_p)-4p>p/12.
\tag{B20}
\]

Here is an exact elementary verification. Put F(p)=(1-2p)phi(4)-phi(4-4p), so F(0)=0 and

\[
 F'(p)=-2\phi(4)+4\ln(4-4p)
 \ge6-4\ln(64/15)>1/8.
\]

The last inequality follows from ln(64/15)<47/32; it has the rational certificate sum_(j=0)^7 (47/32)^j/j!>64/15. Since phi(4)<3 (also certified by the positive exponential series), F(p)>p/8 implies 1-2p-c_p>p/24, proving B20.

Therefore, whenever the physical entropy deficit is Delta=L-log D,

\[
 (2-c_p)\log D-c_p L
 >4pL+pL/12-2\Delta.\tag{B21}
\]

There are legal exact-k_n examples in the actual joint singlet domain with Delta=O(sqrt n): apply the inherited first scalar-compression theorem to the entire A_n tensor A_n. It yields a joint exact-k_n projection with rank at least d_n^2/B_(2n,k_n)^2, hence

\[
 \Delta\le4\log(n+1)+2\log B_{2n,k_n}
 \le\tfrac12\sqrt n+6\log(n+1),\qquad L=2n.
\tag{B22}
\]

For a compact I=[p_-,p_+] subset (0,1/16], all even n>=max{32,(156/p_-)^2} obey log(n+1)<=sqrt n and 2Delta<=13sqrt n<=p_-L/24. On this actual exact-k_n family, B21 beats the entire old certificate by at least p_-L/24, uniformly over I.

This establishes a strict, extensive improvement of a specific leakage lower-certificate family. These near-full-rank codes are already in a class paid by the inherited covariance/entropy-deficit argument, and the comparison does not establish any improvement of the final optimized rate or solve the hard code class in M.

## C. The exact KL-to-Fourier dictionary, retaining every reference coefficient

Let U range over the Hermitian phase-free L-qubit Pauli strings, normalized by Tr(U†V)=2^L delta_UV. If P corrects every error of weight at most k, the Knill--Laflamme condition implies

\[
 W^\dagger U W=c_U I_D\quad\text{whenever }|U|\le2k.
\tag{C1}
\]

Indeed, every such U is, up to phase, a product E†F of two strings each of weight at most k.

Let Y be any operator on an arbitrary ancilla R' tensor C^D satisfying Tr_logical Y=0. Its encoded operator Z=(I tensor W)Y(I tensor W†) has matrix-valued Pauli coefficients

\[
 \widehat Z_U=2^{-L}\operatorname{Tr}_{A^L}[(I_{R'}\otimes U^\dagger)Z]
 =2^{-L}\operatorname{Tr}_{\rm logical}[(I_{R'}\otimes W^\dagger U^\dagger W)Y].
\tag{C2}
\]

Thus C1 gives widehat Z_U=0 at every degree |U|<=2k. This is the correct reference-preserving high-degree statement. It does not assert that the physical flat state pi_P has zero low-degree Pauli coefficients: c_U can be nonzero.

Parseval and the exact Pauli multipliers T_eta(U)=eta^|U| U now imply

\[
\begin{aligned}
 \|(\operatorname{id}_{R'}\otimes N_p^{\otimes L})Z\|_2^2
 &=2^L\sum_{|U|>2k}\eta^{2|U|}\|\widehat Z_U\|_2^2\\
 &\le\eta^{2(2k+1)}\|Z\|_2^2
 =\eta^{2(2k+1)}\|Y\|_2^2.
\end{aligned}\tag{C3}
\]

All Hilbert--Schmidt norms in C3 are ordinary unnormalized matrix norms. The statement is complete in the Hilbert-space sense: R' is arbitrary, and no ancilla-dimensional factor occurs.

In particular Y=Phi_D-pi_R tensor pi_D satisfies Tr_logical Y=0 and ||Y||_2^2=1-D^-2. Therefore

\[
 \boxed{\|\omega_{RB}-\pi_R\otimes\omega_B\|_2^2
 \le\eta^{2(2k+1)}(1-D^{-2}).}
\tag{C4}
\]

This can be exponentially small in k while I(R:B) is extensive. It is a spectral fact, not a statement of entropic decoupling.

## D. Exact all-order actual-noise two-kernel identity

Define the centered logical compression gap for each physical Pauli U by

\[
 C_U(P):=\left\|W^\dagger U W-
       \frac{\operatorname{Tr}(PU)}D I_D\right\|_2^2
 =\operatorname{Tr}(PUPU^\dagger)-\frac{|\operatorname{Tr}(PU)|^2}D\ge0,
\qquad C_w(P)=\sum_{|U|=w}C_U(P).
\tag{D1}
\]

These are unnormalized versions of the difference between the Shor--Laflamme B and A weight enumerators; no stabilizer or nondegeneracy assumption is used. They obey

\[
 C_w=0\ (w\le2k),\qquad
 \sum_{w=0}^L C_w=2^L(D^2-1).
\tag{D2}
\]

For the second identity, Pauli twirling gives sum_U UPU†=2^L D I and Parseval gives sum_U |Tr(PU)|^2=2^L D. Substitute in D1.

Let

\[
 Z_B=\omega_{RB}-\pi_R\otimes\omega_B,\qquad
 Z_E=\omega_{RE}-\pi_R\otimes\omega_E.
\]

Then the same nonnegative all-order gap polynomial controls the two **different** actual kernels:

\[
 \boxed{\|Z_B\|_2^2
   =\frac1{2^L D^2}\sum_{w=0}^L\eta^{2w}C_w(P),}
\tag{D3}
\]

\[
 \boxed{\|Z_E\|_2^2
   =\frac1{D^2}\sum_{w=0}^L
      (1-s_p)^{L-w}(s_p/3)^w C_w(P),\quad
      s_p=2p-\frac{4p^2}{3}=\frac34(1-\eta^2).}
\tag{D4}
\]

**Proof of D3.** Expand the complete purification in the physical Pauli basis:

\[
 Z_{RA^L}=\frac1{2^L D}\sum_U
 \left[(W^\dagger U W)^T-\frac{\operatorname{Tr}(PU)}D I_R\right]\otimes U.
\tag{D5}
\]

After T_eta each physical string gains eta^|U|; orthogonality gives D3. The transpose acts only on the full logical reference in its defining basis.

**Proof of D4.** The actual noise has Kraus sqrt(w_mu) U_mu, where w_mu=(1-p)^(L-|mu|)(p/3)^|mu|. The RE matrix in its environment basis is

\[
 \omega_{RE}=\frac1D\sum_{\mu,\nu}\sqrt{w_\mu w_\nu}
       (W^\dagger U_\nu^\dagger U_\mu W)^T
        \otimes|\mu\rangle\langle\nu|.
\tag{D6}
\]

Subtracting pi_R tensor omega_E centers each reference block. Orthogonality of the environment matrix units gives

\[
 \|Z_E\|_2^2=\frac1{D^2}\sum_{\mu,\nu}w_\mu w_\nu
     C_{U_\nu^\dagger U_\mu}(P).
\tag{D7}
\]

A phase in U_nu†U_mu leaves C unchanged. At each site, two independent Pauli draws have equal labels with probability (1-p)^2+p^2/3=1-s_p, and any specified nonidentity difference with probability 2p(1-p)/3+2p^2/9=s_p/3. Sitewise independence yields D4. QED.

These identities preserve the actual product weights and the common code compression. They are stronger than a low-order analogy, but remain second-moment identities. Recovering Umegaki entropy or local-code optimization from this nonnegative polynomial requires additional spectral information. Replacing the BKM weight by Hilbert--Schmidt weight without a condition-number loss would be an unjustified step.

## E. A precise dimension barrier for the standard hypercontractive recipe

This section rules out one explicit recipe; it does not rule out entropy-sensitive, conditional, or fully weighted hypercontractive methods.

Assume D>=2, k>=1 and L>=4k. Every exact-k code satisfies the quantum Singleton bound

\[
 \log D\le L-4k,\qquad\Delta:=L-\log D\ge4k.
\tag{E1}
\]

For completeness, partition the physical sites into disjoint A,B of size 2k each and the rest C. C1 implies both A and B are correctable erasures; hence I(R:A)=I(R:B)=0. In the pure RABC code purification,

\[
 S(R)+S(A)=S(BC)\le S(B)+S(C),
 \qquad S(R)+S(B)=S(AC)\le S(A)+S(C).
\]

Adding yields log D=S(R)<=S(C)<=L-4k. This handles degeneracy.

Suppose, to obtain a trace-distance estimate, one splits eta=alpha theta with eta<=theta<=1, applies the high-degree damping C3 with alpha and ordinary qubit hypercontractivity to T_theta. In normalized Schatten norms, the latter states

\[
 \|T_\theta^{\otimes L}Z\|_{2,\mathrm{norm}}
 \le\|Z\|_{r,\mathrm{norm}},\qquad r=1+\theta^2.
\tag{E2}
\]

Converting output Hilbert--Schmidt norm to trace norm gives the best factor supplied by this chain for a balanced flat-spectrum logical difference X (D even, eigenvalues +/-2/D):

\[
 \frac{\|N_p^{\otimes L}(W X W^\dagger)\|_1}{\|X\|_1}
 \le \alpha^{2k+1}\,2^{\Delta(1-1/r)}
 =\left(\frac\eta\theta\right)^{2k+1}
       2^{\Delta\theta^2/(1+\theta^2)}.
\tag{E3}
\]

Derivation: ||T_alpha T_theta Z||_1<=2^(L/2)||T_alpha T_theta Z||_2<=2^(L/2)alpha^(2k+1)||T_theta Z||_2; E2 converts the last norm into 2^[L(1/2-1/r)]||Z||_r. For this X, ||Z||_r/||X||_1=D^(1/r-1), giving E3. A lower-rank or less flat input spectrum only makes the norm conversion worse.

**Proposition E1.** Throughout the entire physical interval 0<=p<=1/4, the right side of E3 is strictly greater than one for every theta in [eta,1]. Thus the standard chain cannot improve even the trivial trace-distance contraction bound on this input class.

**Proof.** Put m=2k+1. Since Delta/m>=4k/(2k+1)>=4/3 and eta>=2/3, the natural logarithm of E3 divided by m is at least

\[
 F(\theta)=\ln(2/3)-\ln\theta
          +\frac43\ln2\,\frac{\theta^2}{1+\theta^2}.
\tag{E4}
\]

Its derivative satisfies

\[
 \theta F'(\theta)
 =-1+\frac{8\ln2}{3}\frac{\theta^2}{(1+\theta^2)^2}
 \le-1+\frac23\ln2<0.
\]

Therefore F(theta)>=F(1)=ln(2/3)+(2/3)ln2=ln(2^(5/3)/3)>0, since 2^5=32>27=3^3. This is an exact parameter-uniform proof, not a grid. QED.

The even-D condition is only for realizing the optimal balanced logical spectrum exactly. For odd D, using a balanced rank D-1 difference replaces D by D-1 in E3, enlarges Delta, and gives the same failure.

## F. A stronger actual-channel obstruction: high degree does not imply enhanced complete entropy decay

A tempting but false substitution in B11 would replace the constant c_p by eta^(2(2k+1)) on exact-k encoded purifications, borrowing the Hilbert--Schmidt exponent C4. We now refute that substitution inside the actual full-singlet model.

Use the independently proved Round 11 A stabilizer existence family: for N divisible by 4 and N>=4096, there exists a nondegenerate [[N,K,d]] outer code with K=N/4 and d=floor(N/32), obtained by the elementary random-Clifford union bound in inherited/research_round11/leakage/PROOFS.md, Section 6.1. Encode each outer qubit in the complete four-spin singlet A_4. The resulting physical code has

\[
 L=4N,\quad \log D=K=L/16,\quad
 k_{\rm phys}=\left\lfloor\frac{d-1}{2}\right\rfloor\ge N/256=L/1024.
\tag{F1}
\]

It lies in A_(L/2) tensor A_(L/2) by splitting the N singlet blocks in half, and corrects all physical errors of weight <=k_phys. In particular it is legal for the program's k_n once n=L/2 is large.

For all 0<p<=1/4096, the actual Pauli error weight has Binomial(L,p) distribution. Put a=1/1024. The usual exponential-moment bound, derived from E exp(tX)=(1-p+pe^t)^L and optimized at e^t=a/p, gives

\[
 \varepsilon_L:=\Pr\{\mathrm{Bin}(L,p)>k_{\rm phys}\}
 \le (ep/a)^{aL}\le(3/4)^{L/1024},
\tag{F2}
\]

using e<3 and p/a<=1/4. Integer thresholds only strengthen the inclusion of the failure event into {X>=aL}.

There is a single Bob recovery correcting every low-weight Pauli branch, so its effective logical channel is (1-epsilon_L)id+epsilon_L M for a CPTP M. On pi_D the decoded Bob entropy is at least (1-epsilon_L)log D by concavity. On Phi_D the decoded joint RB fidelity with Phi_D is at least 1-epsilon_L; pinching into Phi_D and its orthogonal complement gives

\[
 S(RB_{\rm dec})\le h_2(\varepsilon_L)+2\varepsilon_L\log D.
\]

Since coherent information cannot increase under Bob recovery,

\[
 \delta_p(P)\le3\varepsilon_L\log D+h_2(\varepsilon_L),
\quad
 I(R:B)\ge(2-3\varepsilon_L)\log D-h_2(\varepsilon_L).
\tag{F3}
\]

For all sufficiently large L, epsilon_L<1/2, as required for the entropy monotonicity used in the displayed bound. Earlier L can be discarded without affecting the asymptotic statement.

The actual output relative entropy therefore satisfies

\[
 \frac{D(\omega_{RB}\Vert\pi_R\otimes I/2^L)}
 {D(\Psi_P\Vert\pi_R\otimes I/2^L)}
 \ge\frac{(2-3\varepsilon_L)L/16-h_2(\varepsilon_L)}{17L/16}
 \longrightarrow\frac2{17}>0.
\tag{F4}
\]

But eta_p^(2(2k_n+1)) tends to zero uniformly for p in any compact I subset (0,1/4096], since k_n tends to infinity and eta_(p_-)<1. Thus the suggested high-degree-enhanced complete relative-entropy contraction is false in the actual model, even for growing-distance exact codes, the entire reference retained, and actual product noise at every parameter in I.

This does not contradict B11: c_p remains a positive dimension-free constant. It does not contradict C4: Hilbert--Schmidt norm is not mutual information. It does not refute M: external local codes can still compensate the joint score, and this family is simply a good transmitting code. The obstruction identifies precisely what a function--operator transfer must additionally preserve: the logarithmic/BKM weights and the local optimization budget.

## G. What these results change for the main proof

The certificate interface may now use

\[
 \ell_p^{\rm new}(P)=\max\{\ell_p^{\rm inherited}(P),
             (2-c_p)\log\operatorname{rank}P-c_p L\}.
\tag{G1}
\]

This is a proved improvement of the *available certificate family*, not a proved improvement of its all-code maximum or of the final capacity interval. No proof is offered that G1 plus known local witnesses covers every hard input.

The exact D3--D4 dictionary supplies a rigorous function representation of the actual weighted full-block reference correlations. C1--C4 show that the correct logical high-degree constraint is available. E and F show why damping this object in unweighted norm does not suffice: the missing entropy weight can compensate the entire apparent spectral decay. A future successful operator estimate must exploit more than the cutoff 2k, for example a weighted spectral distribution tied simultaneously to local marginal score deficits. The signed BKM integral from Round 11 remains the correct final interface; these results neither prove nor rename its missing inequality.

## H. Verification and provenance

`certify_operator.py` checks exact Pauli convolution probabilities, the algebraic exponent inequality 32>27, and the scalar integral identities with rational polynomial coefficients using only the Python standard library. `check_operator.py` (NumPy) checks D1--D4 directly on actual Pauli Kraus matrices, including A_4 singlet inputs, complete RB/RE states, and several noise parameters. It also tests the noncommutative convexity-ratio and complete product-reset inequalities on random reference-entangled states. Finite checks are separate diagnostics, not replacements for the all-L/all-p analytic proofs.

The all-order gap identities and the explicit standard-recipe obstruction are independently derived here from Pauli orthogonality, KL and the Singleton entropy argument. No claim of publication priority is made. This branch does not alter the inherited operational equivalence between the rate and Q(N_p), nor independently re-prove all historical normal-form reductions.
