# D: independent audit, actual sign certificates, and a nearoptimal padding boundary

All logarithms and entropies are in bits; exponential tail bounds use natural exp. Every physical noise parameter is total nonidentity Pauli probability. No final tight rate, effective gain bound, novelty, or priority is claimed. The all-n proofs below are analytic; finite scripts certify only their declared finite arithmetic.

## D1. Which two-parameter response has a fixed sign? [independently derived]

Let rho_(X1X2C) be arbitrary, with quantum C. Dilate independent local channels as X_i -> B_i F_i. Expanding four conditional mutual informations gives
\[
\begin{aligned}
&I(X_1:X_2|C)+I(B_1:B_2|C)
-I(B_1:X_2|C)-I(X_1:B_2|C)\\
&=S(CB_1B_2F_1)+S(CB_1B_2F_2)
-S(CB_1B_2)-S(CB_1B_2F_1F_2)\\
&=I(F_1:F_2|CB_1B_2)\ge0.
\end{aligned}\tag{D1}
\]
Thus both Bob cross-block MI M(s,t)=I(B1:B2) and quantum-conditioned M_R(s,t)=I(B1:B2|R) have nonnegative mixed rectangles along independently degraded local semigroups. At positive noise times they have nonnegative mixed derivatives.

However F(s,t)=I(R:B1B2) obeys the exact entropy identity
\[
F=I(R:B_1)+I(R:B_2)+M_R-M.\tag{D2}
\]
Its rectangle is the DIFFERENCE
\[
\Delta F=I(F_1:F_2|RB_1B_2)-I(F_1:F_2|B_1B_2),\tag{D3}
\]
with no universal sign. D2 below gives actual complete-singlet certificates of both signs. It would be erroneous to reject the generic positive rectangle D1 using a full-reference counterexample, or to transfer D1's sign to F.

## D2. Both signs on the ACTUAL A4 tensor A4 domain [exact finite certificate]

Choose normalized four-spin singlets
\[
|0_L\rangle=\tfrac12(|0101\rangle-|0110\rangle-|1001\rangle+|1010\rangle),
\]
\[
|1_L\rangle=\tfrac1{\sqrt3}(|0011\rangle+|1100\rangle
-\tfrac12|0101\rangle-\tfrac12|0110\rangle-\tfrac12|1001\rangle-\tfrac12|1010\rangle).
\tag{D4}
\]
On two logical blocks take
\[
\tau_{12}=\tfrac12(|0_L0_L\rangle\langle0_L0_L|+|1_L1_L\rangle\langle1_L1_L|),
\quad
|\psi\rangle=\tfrac1{\sqrt2}(|0\rangle_R|0_L0_L\rangle+|1\rangle_R|1_L1_L\rangle).
\tag{D5}
\]
This R is a FULL purification, not a classical label. Apply the physical four-qubit product depolarizing channel to each block, with parameters u,v. Define F(u,v)=I(R:B1B2). By block symmetry, F(u,v)=F(v,u).

The standard-library script `certify_reference_rectangle.py` reconstructs the physical channel exactly. A4 inputs are collective SU(2) invariant, so the Bob channel decomposes into spin j=0,1,2, with multiplicity dimensions2,3,1 and carrier dimensions1,3,5. The m=0 basis consists of D4, the three pair-coupled spin1 vectors, and the symmetric spin2 vector; all basis vectors can be chosen unnormalized and rational. The script checks their J^2 eigenvalues, exact invariance under channel compression, and all carrier-weighted traces.

For the input D5, the diagonal logical operators have diagonal multiplicity outputs. The logical off-diagonal operator couples only paired basis vectors. Consequently all Bob and RB spectral components have dimension at most2. Every characteristic polynomial is rational of degree1 or2. The nonzero eigenvalues are enclosed by rational integer-square-root intervals; each logarithm is bounded via
\[
\ln x=2\sum_{r=0}^{N-1}\frac{z^{2r+1}}{2r+1}+\mathcal R_N,
\quad z=\frac{x-1}{x+1},\quad
0\le\mathcal R_N\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)},\quad1\le x\le2.
\tag{D6}
\]
Range reduction by powers of2 handles other positive x. There is no floating eigensolver or logarithm in an assertion.

The exact outward intervals are
\[
-0.000913324248<\Delta F(1/20,3/20)<-0.000913324247,
\tag{D7}
\]
\[
0.001188518106<\Delta F(3/20,6/25)<0.001188518107,
\tag{D8}
\]
where DeltaF(a,b)=F(a,a)+F(b,b)-2F(a,b). Both rectangles lie entirely in the original parameter range(0,1/4). Continuity extends each strict sign to an open parameter neighborhood. Products of M such inputs embed lawfully in A_(4M) tensor A_(4M); full-reference MI is additive, so the rectangle difference is multiplied by M.

**Scope.** These are actual lawful all-size amplifiable sign certificates. They are not certified nearoptimal states. They refute a universal mixed sign of F, including any claim that the sign follows from singlet membership alone. They do not refute the weaker nearoptimal WHOLE folded-square inequality in A7.

## D3. True nearoptimizers can remain globally far from decoupled [analytic all-n family]

Let Omega4=I_(A4)/2, with canonical logical Bell purification RQ. Write P=Z1Z2 and use the canonical complete four-qubit Pauli environment. For the seed D4,
\[
V_4^\dagger P V_4=\operatorname{diag}(-1,1/3).
\tag{D9}
\]
The identity and P Pauli weights are w_I=(1-p)^4 and w_P=(p/3)^2(1-p)^2. On the REAL environment define the norm-one observable
\[
H_E=|I\rangle\langle P|+|P\rangle\langle I|,
\quad Z_R=|0\rangle\langle0|-|1\rangle\langle1|.
\]
The complementary matrix entry is sqrt(w_I w_P)Tr[P rho]. The full-reference expectation therefore is
\[
\begin{aligned}
\operatorname{Tr}[\rho_{RE}(Z_R\otimes H_E)]
&=2\sqrt{w_Iw_P}\,\tfrac12\operatorname{Tr}[Z_R V_4^\dagger P V_4]\\
&=-\tfrac43\sqrt{w_Iw_P}
=-\frac{4p(1-p)^3}{9}=:-c_p<0.
\end{aligned}\tag{D10}
\]
Under the product of its marginals, the same expectation is0 because Tr(rho_R Z_R)=0.

Take k independent copies and jointly measure the commuting local observables Z_R,H_E on each copy. The statistic X_i=Z_R H_E lies in[-1,1]. Its mean is -c_p under the actual joint state and0 under the product of the marginals. For the event mean(X_i)<-c_p/2, Hoeffding's inequality gives
\[
\frac12\|\rho_{RE}^{\otimes k}-(\rho_R\otimes\rho_E)^{\otimes k}\|_1
\ge1-2\exp(-kc_p^2/8).
\tag{D11}
\]
The exponent follows from interval length2: each wrong-tail probability is at most exp[-2k(c_p/2)^2/4]. For any compact I=[p_-,p_+] inside(0,1/4), c_p is increasing because c'_p=(4/9)(1-p)^2(1-4p)>0. Thus D11 holds uniformly with c_(p_-)>0.

Now choose any actual original nearoptimizer gamma_m on A_m, and k=floor(sqrt m). Append k copies of Omega4:
\[
\widetilde\tau_N=\gamma_m\otimes\Omega_4^{\otimes k},\qquad N=m+4k.
\tag{D12}
\]
This is an actual full singlet input, since products of singlets embed in the full parent singlet space. Its full purification and actual complement factor across these factors. By additivity,
\[
t(\widetilde\tau_N)=t(\gamma_m)+k t(\Omega_4),
\quad
\ell(\widetilde\tau_N)=\ell(\gamma_m)+k\ell(\Omega_4).
\tag{D13}
\]
For the seed S=1, 0<=ell<=2 and -3<=t<=1. Using ONLY the explicitly inherited qualitative limit a_m/m->Q, and choosing gamma_m exact maximizing for convenience,
\[
0\le a_N-t(\widetilde\tau_N)
\le[mQ-a_m]+k[4Q-t(\Omega_4)]=o(N),
\quad
\ell(\widetilde\tau_N)\le[mQ-a_m]+2k=o(N).
\tag{D14}
\]
Hence these are genuine original o(N)-nearoptimizers, satisfying the previous zero-leakage-rate and entropy-rate conclusions. Tracing out the base factor in the global reference/environment state and applying D11 proves
\[
\boxed{\frac12\|\widetilde\rho_{RE}-\widetilde\rho_R\otimes\widetilde\rho_E\|_1\longrightarrow1.}
\tag{D15}
\]
The appended k can be any diverging o(m) sequence. Thus zero leakage RATE, even plus true original nearoptimality, cannot force whole-state trace decoupling. This is not a refutation of rate-level conditional inequalities or the buffered tensorization target. D14's use of the qualitative limit is confined to identifying the nearoptimal family, never used as an effective error modulus.

## D4. Independent audit of finite optimality constraints [old formulas, correct scope]

The root integration reuses Round13's relative-entropy remainder. For P=supp tau, every sigma supportedP satisfies sigma<=c tau, so K sigma and Kc sigma have supports inside those of Ktau,Kctau. Logs are restricted to these supports. With
\[
H_\tau=P[\log\tau-2K^*(\log K\tau)+2(K^c)^*(\log K^c\tau)]P,
\]
direct entropy expansion gives
\[
t_K(\sigma)-t_K(\tau)=\operatorname{Tr}(\sigma-\tau)H_\tau
+D(\sigma\Vert\tau)-2D(K\sigma\Vert K\tau)+2D(K^c\sigma\Vert K^c\tau).
\tag{D16}
\]
At a global maximum, both signs of every supported traceless tangent are legal, so H_tau=t_K(tau)P. Therefore
\[
D(\sigma\Vert\tau)+2D(K^c\sigma\Vert K^c\tau)\le2D(K\sigma\Vert K\tau).
\tag{D17}
\]
At a local maximum one obtains the BKM Hessian condition, but not automatically the finite all-sigma inequality D17.

For any finite ensemble tau=sum_x r_x sigma_x,
\[
t_K(\tau)-\sum_xr_xt_K(\sigma_x)=2\chi_B-2\chi_E-\chi_A.
\tag{D18}
\]
If a(K)-t_K(tau)<=epsilon, all lawful sigma_x have t<=a, giving chi_A+2chi_E<=2chi_B+epsilon, with no minimum eigenvalue. This concerns classical labels with fixed mean tau. It is neither a channel order for arbitrary reference pairs nor a uniform quantum-auxiliary/complete order. The root's R1--R10 respects these quantifiers; the BKM signs and actual complementary operator matrix also check.

## D5. Independent folded-slack audit [exact]

Let chi_u=I(B1,u:B2,u), zeta_u=I(E1,u:E2,u), q=f(p). Actual local Bell-coordinate reduction E_p->B_q gives
\[
H_p=\zeta_p-\chi_q\ge0,\quad H_q=\zeta_q-\chi_p\ge0.
\tag{D19}
\]
Since C_p=-Ic_p-Ic_q for each local or joint input,
\[
C_p(\tau_1)+C_p(\tau_2)-C_p^{12}(\tau)=H_p+H_q.
\tag{D20}
\]
Set x=zeta_q-zeta_p>=0 and y=chi_p-chi_q>=0 using real complementary/Bob degradation. Then
\[
\Gamma=x+y,\quad H_q-H_p=x-y,\quad\Gamma\ge|H_q-H_p|,
\]
\[
\Xi_p=I(A1:A2)+H_p+H_q-\Gamma.
\tag{D21}
\]
All signs check. The inequality Gamma>=H_p+H_q does NOT follow: their difference is2(chi_p-zeta_p), not known nonnegative. Thus generic SSA and folded monotonicities leave the common positive part uncontrolled.

## D6. Independent finite regularity, averaged bridge, and complete fusion audit

Let h=h4. Actual finite response gives d_a=a_n(p)-a_n(q) in[0,2n Delta h] and d_b=b_n(p)-b_n(q) in[0,4n Delta h]. Consequently
\[
|\mathcal G_n(p)-\mathcal G_n(q)|=|d_b-2d_a|\le4n\Delta h,
\tag{D22}
\]
not8n Delta h. For g=G/n in entropy coordinate, g is nonnegative and4-Lipschitz. If integral g<=epsilon on an extended interval, integrating g(y)>=g(x)-4|y-x| on a symmetric radius r gives
\[
g(x)\le\epsilon/(2r)+2r\le2\sqrt\epsilon
\quad(r=\sqrt\epsilon/2\text{ fits}).\tag{D23}
\]
This is effective ONLY if the area estimate is independently effective; fixed-input areas do not bound integral max_input.

The independent C5--C7 audit confirms the complete shifted fusion construction, including all spin coherences, a single selected physical permutation, one-sided Ic input extension, true carrier purifiers, and pure singlet padding. Its sharper large-length constants F<=9sqrt(L log2(L+1)), m<=L/2+3sqrt(L log2(L+1)), and normalized15 are arithmetically correct for L>=8192. In the low-spin step the nonnegative baseline is the external low-spin maximum (j=0 pure input), not a claim that an actually occurring conditional sector is positive. C clarified this wording. The explicit geometric fusion tail and conditional gain tail check. They do not themselves bound G.

C8's strengthened finite Hadamard example also checks: H_z=(1-2z)id+2z Delta_Z has a legitimate nonminimal dilation whose branch measurement gives ell>=2z S. Hence at z=1/4 the one-use t maximum is0, whereas the five-X-repetition flat state has positive t certified by C's exact entropy script. The channel complement is entanglement breaking. Therefore even strong Ic additivity/Hadamard structure cannot by itself tensorize t. This is a scope barrier outside the frozen depolarizing model, not a capacity counterexample for K_n.

## D7. Entire actual spin law as a lazy random walk [independently derived, all n]

Let n=2N, lambda=e^-s=1-4p/3, and tau be ANY input in the full physical singlet subspace. For U_theta=diag(e^(i theta),e^(-i theta)), self-adjointness of the depolarizing map gives
\[
\begin{aligned}
\operatorname{Tr}[K_s(\tau)U_\theta^{\otimes n}]
&=\operatorname{Tr}[V\tau V^\dagger\,\mathcal D_s(U_\theta)^{\otimes n}],\\
\mathcal D_s(U_\theta)&=\cos\theta\,I+i\lambda\sin\theta\,Z.
\end{aligned}\tag{D24}
\]
Every singlet has total J_z=0. On every computational vector with n/2 zeros and n/2 ones, the operator in D24 is the SAME scalar
\[
(\cos\theta+i\lambda\sin\theta)^N(\cos\theta-i\lambda\sin\theta)^N
=(\cos^2\theta+\lambda^2\sin^2\theta)^N.
\tag{D25}
\]
Thus the character is independent of the logical input, including its coherences and multiplicities.

Because K_s(tau) is collective SU(2) invariant, if gamma_j(s) is its actual spin probability, the same character is
\[
\sum_{j=0}^{N}\frac{\gamma_j(s)}{2j+1}\sum_{m=-j}^j e^{2im\theta}.
\tag{D26}
\]
Set
\[
P_m(\lambda)=[z^m]\left[\frac{1+\lambda^2}{2}
+\frac{1-\lambda^2}{4}(z+z^{-1})\right]^N.
\tag{D27}
\]
This is the probability that N independent steps, valued -1,0,1 with probabilities (1-lambda²)/4,(1+lambda²)/2,(1-lambda²)/4, sum to m. Comparing finite Fourier coefficients in D25--D26 yields
\[
P_m=\sum_{j\ge|m|}\frac{\gamma_j}{2j+1},
\quad
\boxed{\gamma_j=(2j+1)(P_j-P_{j+1})},\quad P_{N+1}=0.
\tag{D28}
\]
This is an explicit complete actual-spin distribution, not an inference from detailed balance or an uncontrolled large-n limit.

Checks and consequences:

* lambda=1 gives gamma_0=1. At lambda=0 the generating function is4^-N z^-N(1+z)^(2N), so gamma_j=(2j+1)m_(n,j)/2^n, the exact stationary spin law.
* The random walk variance is n(1-lambda²)/4. Rotational invariance gives
\[
\mathbb E[J(J+1)]=3\mathbb E[J_z^2]=\frac{3n}{4}(1-\lambda^2),\tag{D29}
\]
matching B's generator calculation.
* The top-spin probability is
\[
\gamma_N=(n+1)[(1-\lambda^2)/4]^{n/2}
=(n+1)[(1-2p/3)(2p/3)]^{n/2},\tag{D30}
\]
matching B's separate coherent-state calculation.
* For an integer K>=1, telescoping D28 gives
\[
\Pr[J\ge K]=(2K+1)P_K+2\sum_{m>K}P_m
\le(2K+1)\Pr[\text{walk}\ge K].\tag{D31}
\]
Consequently the fully explicit Chernoff bound is
\[
\Pr[J\ge K]\le(2K+1)\inf_{t>0}e^{-tK}
\left[\frac{1+\lambda^2}{2}+\frac{1-\lambda^2}{2}\cosh t\right]^{n/2}
\le(2K+1)e^{-K^2/n}.\tag{D32}
\]
The last inequality is Hoeffding for N variables in[-1,1]. This tail controls only the actual spin FLAG. It does not compress or determine the exponentially large quantum multiplicity state.

## D8. Actual spin instrument and arbitrary quantum conditioning [independent audit]

B's O29--O45 have been checked independently. The decisive points are:

1. The summed iid local generator is S_n covariant. The transition effect from spin j to k therefore acts as a scalar on the irreducible M_(n,j). Individual one-site maps need not have this property.
2. For a normalized isotypic spin-j state, rest-spin l=j+-1/2 occurs with probability m_(n-1,l)/m_(n,j). One-site replacement recouples to j' with probability(2j'+1)/[2(2l+1)]. This derives the actual rates rather than fitting them:
\[
r_{j+1,j}=\frac{(n/2-j)(2j+3)}{2(2j+1)},\quad
r_{j-1,j}=\frac{(n/2+j+1)(2j-1)}{2(2j+1)}\ (j\ge1),
\]
with r_(1,0)=3n/4 and no downward j0 jump. The rates and D29 agree, including boundaries.
3. The normalized multiplicity transitions are CPTP. Thus their output CY marginals remain equal to the input CY marginal even when C,Y are arbitrary quantum systems. Old and new spin flags J,K are jointly independent of CY.
4. Keeping J yields a direct-sum conditional-information average. Forgetting J costs exactly I(Y:J|CKM_K), not zero. This proves B's exact nonnegative information-loss split O45 for arbitrary quantum C. The history flag remains a mathematical auxiliary, with its loss fully charged.

The old-flag cost has the further valid quantitative bound
\[
0\le I(Y:J|CKM)\le S(J|CKM)\le S(J|K)=H(J|K)\le\log(n/2+1).
\tag{D33}
\]
The first upper bound uses nonnegativity of S(J|YCKM) for a classical J with arbitrary quantum side information; the next uses SSA. Two whole-block increments can forget two old flags sequentially for total cost at most2log(n/2+1). This is a finite-step reduction, not free compression of an indefinitely long trajectory.

## D9. Independent controlled-CV audit

Root's CONTROLLED_SPIN_CV.md V2/V6/V7 have been checked independently. For Y=j(j+1)/n, the actual birth/death chain gives drift3/2-2Y and quadratic variation2(1-3/n)Y+3/n, including j=0. The third-order generator remainder is bounded by max|DeltaY| times the second jump moment, with max|DeltaY|<=2sqrt(M/n)+2/n on Y<=M. This yields the stated explicit O(n^-1/2) local generator comparison.

Three independent OU coordinates dG_a=-G_a ds+(1/sqrt2)dW_a have squared-radius generator (3/2-2Y)f'(Y)+Yf''(Y), with coordinate variance v=(1-e^-2s)/4. This agrees exactly with D27's walk variance after scaling W/sqrt n.

The scalar smooth-test theorem V8 has also been checked: discrete summation by parts yields its first error term, Gaussian absolute third moment for variance2v is8v^(3/2)/sqrt(pi), and Gaussian integration by parts transforms the one-dimensional weighted test into the3d Maxwell radius expectation. Conditions phi'(0)=phi'''(0)=0 ensure the even psi is C3. These statements concern the actual spin law and smooth scalar observables; they do not Gaussianize the logical quantum channel or its entropy.

No spin-only estimate here controls the multiplicity loss or history CMI sharply enough to close the requested tensorization. This is the remaining physical bridge.
