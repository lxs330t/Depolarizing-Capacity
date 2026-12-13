# R20.1 Positive conditional response kernels and lawful joint/local comparison

All entropies use base 2; \(\ln\) denotes the natural logarithm. These results concern actual finite-dimensional states/channels. The integral identity imported below is Frenkel's Theorem 6 (arXiv:2208.12194v4, Quantum 7, 1102, 2023). The application, compact moment kernel and joint/local comparison are derived here and independently checked by branches B and D. No literature priority is claimed.

## 1. A fixed-condition response is one positive Cauchy transform

Let \(\rho_{VCQ}\) be any finite-dimensional density matrix, \(d=\dim Q\ge2\), and let

\[
\sigma=\frac{I_Q}{d}\otimes\rho_{VC},\qquad
\Delta=\rho-\sigma,\qquad
\rho_\lambda=\sigma+\lambda\Delta.
\tag{R20.1}
\]

All other operations and the quantum systems \(V,C\) stay fixed while \(\lambda\) varies. The physical depolarizing interval is \(-1/(d^2-1)\le\lambda\le1\). Define \(F(\lambda)=I(V:Q\mid C)_{\rho_\lambda}\). There exists a finite positive Borel measure \(\nu\) on \([-(d^2-1),1]\), independent of \(\lambda\), such that

\[
\boxed{F(\lambda)=\lambda^2\int_{-(d^2-1)}^1
\frac{d\nu(x)}{1-\lambda x}.}
\tag{R20.2}
\]

The formula holds throughout the open physical interval, including the continuous value at \(0\); endpoints are obtained by entropy continuity and one-sided limits. If monotone convergence is used, split the positive and negative parts of the support first; the opposite part has a bounded denominator and uses dominated convergence.

**Proof.** A \(d^2\)-element unitary error basis on \(Q\) has twirl \(\sigma\). The identity summand proves \(\rho\preceq d^2\sigma\); thus every state is supported on \(\operatorname{supp}\sigma=Q\otimes\operatorname{supp}\rho_{VC}\). Work on this support. With \(T=\operatorname{Tr}_V\),

\[
\begin{aligned}
D(\rho_\lambda\|\sigma)
&=-S(VCQ)_{\rho_\lambda}+\log_2 d+S(VC)_\rho,\\
D(T\rho_\lambda\|T\sigma)
&=-S(CQ)_{\rho_\lambda}+\log_2 d+S(C)_\rho.
\end{aligned}
\]

Consequently \(F(\lambda)=D(\rho_\lambda\Vert\sigma)-D(T\rho_\lambda\Vert T\sigma)\). For any Hermitian \(Y\), trace preservation and positivity imply \(\operatorname{Tr}(TY)_-\le\operatorname{Tr}Y_-\). Put

\[
h(u)=\operatorname{Tr}(\sigma+u\Delta)_-
-\operatorname{Tr}T(\sigma+u\Delta)_-\ge0.
\tag{R20.3}
\]

The pencil is positive for \(-1/(d^2-1)\le u\le1\): for nonnegative \(u\) this is convexity, while \(u=-r\) gives \((1+r)\sigma-r\rho\succeq(1-r(d^2-1))\sigma\). Hence \(h\) vanishes on that entire interval. Frenkel's relative-entropy formula, subtracted before integration and changed to bits, gives

\[
F(\lambda)=\frac1{\ln2}\int_{\mathbb R}
\frac{h((1-t)\lambda)}{|t|(t-1)^2}\,dt
=\frac{\lambda^2}{\ln2}\int_{\mathbb R}
\frac{h(u)}{|u|^3(1-\lambda/u)}\,du.
\tag{R20.4}
\]

For negative \(\lambda\), the absolute Jacobian gives the same expression. On the support of \(h\), \(1-\lambda/u>0\). Push forward \(h(u)du/(\ln2\,|u|^3)\) under \(x=1/u\). Its support is contained in \([-(d^2-1),1]\). The measure is finite because \(h(u)=O(1+|u|)\), and its support in \(u\) stays away from \(0\). This proves (R20.2). All states and images are strictly positive on their common supports for interior \(\lambda\), so the subtracted relative entropies are finite; endpoints follow from continuity. QED.

## 2. Finite-noise compatibility, moments and an exact dimension-free mass

Write \(J(\lambda)=F(\lambda)/\lambda^2\), extended continuously at \(0\), and \(H(\lambda)=\lambda J(\lambda)\). Differentiation under the finite positive measure is justified on compact interior intervals. For any finite set \(\lambda_1,\ldots,\lambda_m\) in that interval, the Loewner matrix

\[
\boxed{L_{ij}=\begin{cases}
\dfrac{H(\lambda_i)-H(\lambda_j)}{\lambda_i-\lambda_j},&i\ne j,\\
H'(\lambda_i),&i=j
\end{cases}\succeq0}
\tag{R20.5}
\]

is a Gram matrix, because

\[
L_{ij}=\int\frac{d\nu(x)}{(1-\lambda_i x)(1-\lambda_j x)}.
\tag{R20.6}
\]

Equivalently \(H\) is operator monotone on the open interval, by the Loewner characterization; the explicit positive-kernel statement itself is all that is needed here. At \(0\), \(m_k=J^{(k)}(0)/k!=\int x^k\,d\nu\). Thus all finite Hankel matrices \((m_{i+j})\) and the support-localizing matrices

\[
\bigl(m_{i+j+1}+(d^2-1)m_{i+j}\bigr)_{i,j},\qquad
\bigl(m_{i+j}-m_{i+j+1}\bigr)_{i,j}
\tag{R20.7}
\]

are positive semidefinite. The same holds around any interior \(\lambda\) with the tilted variable \(x/(1-\lambda x)\) and positive measure \(d\nu/(1-\lambda x)\).

In particular

\[
J J''\ge2(J')^2,\qquad
\boxed{(1/J)''\le0\quad\text{where }J>0.}
\tag{R20.8}
\]

To prove it, use Cauchy-Schwarz on \(1/\sqrt{1-\lambda x}\) and \(x/(1-\lambda x)^{3/2}\), giving \(J(J''/2)\ge(J')^2\). If \(F\) is nonzero, the positive measure shows it is strictly positive for every nonzero interior \(\lambda\). This claim requires the conditioning system \(C\) to stay fixed.

The total mass is also controlled without any reference-memory dimension:

\[
\boxed{\nu(\mathbb R)=\frac{F''(0)}2\le\frac{d^2-1}{2\ln2}.}
\tag{R20.9}
\]

Indeed define the natural-unit BKM quadratic form

\[
g_\sigma(X)=\operatorname{Tr}X\int_0^\infty
(\sigma+sI)^{-1}X(\sigma+sI)^{-1}\,ds.
\]

Taylor differentiation and data processing give
\(\nu(\mathbb R)=[g_\sigma(\Delta)-g_{T\sigma}(T\Delta)]/(2\ln2)\ge0\).
In an eigenbasis of \(\sigma\), the divided-difference coefficient is at most \((1/a+1/b)/2\), by convexity of \(z\mapsto1/z\), so

\[
g_\sigma(\Delta)\le\operatorname{Tr}\Delta\sigma^{-1}\Delta
=\operatorname{Tr}\rho\sigma^{-1}\rho-1\le d^2-1.
\]

For the last inequality, \(A=\sigma^{-1/2}\rho\sigma^{-1/2}\preceq d^2I\) implies \(\operatorname{Tr}\sigma A^2\le d^2\operatorname{Tr}\sigma A=d^2\). This proves (R20.9). A maximally entangled \(VQ\) input with trivial \(C\) attains equality.

For a Bell input and \(d=2\), the measure is explicit:

\[
\frac{d\nu}{dx}=\begin{cases}
(x+3)/(4\ln2),&-3\le x\le0,\\
3(1-x)/(4\ln2),&0\le x\le1.
\end{cases}
\tag{R20.10}
\]

It gives \(m_0=3/(2\ln2),\ m_1=-1/\ln2,\ m_2=7/(4\ln2)\), consistent with
\[
F(\lambda)=2-S\!\left(\frac{1+3\lambda}4,\frac{1-\lambda}4,
\frac{1-\lambda}4,\frac{1-\lambda}4\right).
\]
The exact verifier checks moment/localizer matrices by rational LDL and compares the integral with this entropy formula diagnostically.

## 3. A positive measure ORDER for the actual joint versus marginal input

Take an arbitrary legal full-singlet joint input \(\tau_{A_1A_2}\) and its full purifier \(R\). Let \(Q\) be one actual physical qubit in block 1. All noise except on \(Q\) stays fixed; \(C_1\) denotes the other Bob outputs of block 1. Apply the actual block 2 isometry \(A_2\to B_2E_2\), keeping the whole environment \(E_2\). For the input marginals and the joint input define

\[
F_L(\lambda)=I(RA_2:Q_\lambda\mid C_1),\qquad
F_J(\lambda)=I(R:Q_\lambda\mid C_1B_2).
\tag{R20.11}
\]

All systems in these expressions belong to the same legitimate dilation, with \(A_2\) identified isometrically as \(B_2E_2\) where appropriate. Chain rule gives

\[
\boxed{F_L-F_J
=I(B_2:Q_\lambda\mid C_1)
+I(E_2:Q_\lambda\mid RC_1B_2)\ge0.}
\tag{R20.12}
\]

Each term on the right is a fixed-conditioning response of the form proved in Section 1. In fact their pencil defects telescope POINTWISE before integration. For the common pencil \(Y(u)=\sigma+u\Delta\) on \(RQC_1B_2E_2\), write
\[
N_S(u)=\operatorname{Tr}\left[
  \bigl(\operatorname{Tr}_{\bar S}Y(u)\bigr)_-
\right].
\]
Then

\[
\begin{aligned}
h_L&=N_{RQC_1B_2E_2}-N_{QC_1},\\
h_J&=N_{RQC_1B_2}-N_{QC_1B_2},\\
h_{B_2}&=N_{QC_1B_2}-N_{QC_1},\\
h_{E_2}&=N_{RQC_1B_2E_2}-N_{RQC_1B_2}.
\end{aligned}
\]

Thus \(h_L=h_J+h_{B_2}+h_{E_2}\) with every summand nonnegative. The common pushforward proves the positive Borel measure identity

\[
\boxed{\nu_L=\nu_J+\nu_{B_2}+\nu_{E_2},\qquad\nu_L-\nu_J\ge0.}
\tag{R20.13}
\]

Equivalently, uniqueness follows because equality of the analytic transforms gives all moments around \(0\), and polynomials are dense among continuous functions on the compact support. Thus positivity is a common-noise, multi-point constraint, stronger than the separate inequality \(F_J(\lambda)\le F_L(\lambda)\).

For the fixed-input correlation contribution
\[
\Xi(\lambda)=t_{\mathrm{joint}}(\tau;\lambda)
-t_{\mathrm{local}}(\tau_1;\lambda)-t_{\mathrm{local}}(\tau_2),
\]
entropy chain rule gives

\[
\boxed{\Xi(\lambda)-\Xi(0)
=-2\lambda^2\int\frac{d(\nu_L-\nu_J)(x)}{1-\lambda x}.}
\tag{R20.14}
\]

This proves actual joint/marginal response compatibility while retaining full quantum memory and true noise. It works for complete singlet inputs but does not rely on replacing the singlet by a low-order marginal.

## 4. Exact position of the remaining gap

Let \(\delta_i(\lambda)=a_i(\lambda)-t_{\mathrm{local}}(\tau_i;\lambda)\), allowing different physical-site noise parameters in the two blocks for bookkeeping. Then the fixed-input net gain is

\[
g_\tau(\lambda)=\Xi(\lambda)-\delta_1(\lambda)-\delta_2.
\tag{R20.15}
\]

Section 3 compares the joint input with its OWN marginal. The external optimizer defining \(a_i(\lambda)\) may have another response measure and another support. There is no positive-measure ordering between that optimizer and \(\nu_J\) in this proof. Optimizer changes as \(\lambda\) varies also cannot be replaced by differentiation of a fixed state without proof.

Consequently (R20.13) is a new-in-round local compatibility theorem, not an effective \(G\)-tail bound. It does not permit replacing all conditioning systems by their noisy versions at once. B and D supply explicit actual-noise examples showing why that step fails, including full-singlet inputs with a full reference. To close the tight target one must control the difference between marginal-response credit and LAWFULLY REOPTIMIZED external local credit, with a summable scale budget.

The Stieltjes constraints can be used as necessary constraints in future variational/semidefinite relaxations, but feasibility for an abstract positive measure does not guarantee realization by one actual code. No optimized relaxation value or capacity improvement is claimed.
