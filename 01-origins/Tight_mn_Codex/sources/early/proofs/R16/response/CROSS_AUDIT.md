# A independent cross-audit of B's actual window credits

Read-only audit of `../operator/PROOFS.md` O1--O3, performed after A's independent Stage1 findings were sent to root. Agreement is not itself proof; the following algebra identifies the exact checks.

## 1. Product-reference decomposition and positive cross-window slack

For product reference \(\sigma_X\otimes\sigma_Y\), expanding the two logarithms gives
\[
D(\rho_{XY}\Vert\sigma_X\otimes\sigma_Y)
=D(\rho_X\Vert\sigma_X)+D(\rho_Y\Vert\sigma_Y)+I(X:Y).
\]
Applied separately to true Bob/environment references, subtraction across an actual noise interval \(p\le q\) gives
\[
\Gamma=(z_q-z_p)+(\chi_p-\chi_q)\ge0.
\]
The first difference is nonnegative by genuine complementary degradation; the second by Bob local degradation. This uses no subtraction of unproved signs. O1/O2 pass.

## 2. H credits, discarded-half terms and score

Bell folding gives
\(H_p=z_p-\chi_q\ge0\), \(H_q=z_q-\chi_p\ge0\). Expanding \(I(Y_1Z_1:Y_2Z_2)\) yields precisely B's three CMIs; no conditional term is missing. Since
\[
I_c^{12}(u)-I_c^1(u)-I_c^2(u)=z_u-\chi_u,
\]
and \(C_u=-I_c(u)-I_c(f(u))\),
\[
C_p^1+C_p^2-C_p^{12}=H_p+H_q.
\]
Also
\[
c-\Gamma+H_p+H_q=c-2\chi_p+2z_p=\Xi_p.
\]
Writing \(x=z_q-z_p\ge0\), \(y=\chi_p-\chi_q\ge0\), the difference \(H_q-H_p=x-y\), so \(\Gamma=x+y\ge|H_q-H_p|\). O3--O8 pass. The upper bound \(\Xi\le c+2\min(H_p,H_q)\) is correctly identified as insufficient: the common large part is not controlled.

## 3. Relation to A's positive response measures

For general unequal noises, the extension of B's H is exactly
\[
H_{u,v}=\mu_E((0,s(u)]\times(0,s(v)])
-(g,g)_*\mu_B((0,s(u)]\times(0,s(v)]).
\]
Thus B's \(H_p,H_q\) are two values of A's lower-orthant cumulative residual. A21 alone gives no pointwise-density bound and does not bound its common extensive component. This makes the generic physical compatibility constraint explicit, without converting it into a tightness assertion.

## 4. Spin branches and the derivative warning

An input-independent spin branch flag with CPTP normalized branches has the same reference marginal \(\rho_R\) in every branch. Consequently the block spin formula extends to
\[
I(B_1:B_2\mid R)=\sum_{j,k}\gamma_j\gamma_k
I(M_1:M_2\mid R)_{(\Phi_j\otimes\Phi_k)(\rho)}.
\]
The reference may be quantum and arbitrarily large. However \(\gamma_j\) and \(\Phi_j\) depend on the noise. Differentiating this identity produces both \(\gamma'_j\) terms and normalized-channel derivative terms. A's positive full physical response measures do NOT imply positive response measures for each fixed normalized spin branch. A separate branch-transition law would be needed. The common input \(\tau\) must realize all branches simultaneously.

## Outcome

No error found in B O1/O2. Their mathematical content is generic local degradation plus true Bell folding. The useful singlet-specific structural interface in O3 keeps, rather than discards, the noncommuting multiplicities. The missing bridge remains an actual quantum-conditioned comparison on those multiplicities with an effective error; the scalar H algebra does not close it.

## Addendum: root V1--V10 controlled spin CV theorem and B O45--O47

Independently read `../root/CONTROLLED_SPIN_CV.md` V1--V10 and B's later O45--O47. PASS, with the scope at the end retained.

### A. Generator, variance and radial scale

Let \(y=j(j+1)/n\). The two increments are \(2(j+1)/n\) and \(-2j/n\). Substitution of the displayed birth/death rates gives
\[
\sum r\Delta=\tfrac32-2y,
\qquad \sum r\Delta^2=2(1-3/n)y+3/n.
\]
At zero the only jump has rate \(3n/4\) and increment \(2/n\), producing \(3/2\) and \(3/n\), respectively. This checks the separately stated zero boundary, including the smallest allowed \(n=2\).

For \(y^2\) the exact generator is
\(-4y^2+(5-6/n)y+3/n\), yielding V4 after insertion of V3. The Taylor second-coefficient discrepancy is \((-3y+3/2)/n\), bounded by \((3M+3/2)/n\). The absolute third-jump remainder is bounded by maximum jump times \(\sum r\Delta^2\), exactly the expression in V6. The stated norm interval must include all actual grid transitions, as the text already requires.

Three independent coordinates satisfying
\(dG_a=-G_a\,ds+2^{-1/2}dW_a\), started at zero, have coordinate variance
\(v=(1-e^{-2s})/4\). Ito gives radial-square drift \(3/2-2Y\) and quadratic variation \(2Y\), so the factor of two in V5 and the Gaussian variance in V8 agree.

### B. Exact character-to-random-walk normalization

The single-factor Fourier polynomial is
\[
\cos^2\theta+\lambda^2\sin^2\theta
=1-2v+ve^{2i\theta}+ve^{-2i\theta},
\quad v=(1-\lambda^2)/4.
\]
The \(n/2\)-fold product therefore gives \(W=\sum_{i=1}^{n/2}Z_i\), with probabilities \((v,1-2v,v)\). On the other hand a normalized spin-\(j\) carrier contributes
\((2j+1)^{-1}\sum_{k=-j}^j e^{2ik\theta}\). Equating Fourier coefficients gives
\(P_k=\sum_{j\ge|k|}\gamma_j/(2j+1)\), and hence V7 without an extra factor. In particular
\[
\operatorname{Var}(W/\sqrt n)=(n/2)(2v)/n=v.
\]

### C. Discrete half-sum and Lindeberg constant

Write \(h=n^{-1/2},x=jh\). The difference of the summation-by-parts coefficient and the even Gaussian-test coefficient is
\[
\begin{split}
&(2j+1)\phi(x)-(2j-1)\phi(x-h)
-2[\phi(x)+x\phi'(x)]\\
&=-h\phi'(x)+(2j-1)[\phi(x)-\phi(x-h)-h\phi'(x)].
\end{split}
\]
Its absolute value is at most
\(h\|\phi'\|+jh^2\|\phi''\|\). Symmetry supplies
\(\sum_{j\ge1}P_j\le1/2\) and
\(\sum_{j\ge1}P_j jh=\mathbb E|Wh|/2\le\sqrt v/2\). Thus V9 has precisely the factor \(1/(2\sqrt n)\).

For \(G_i\sim N(0,2v)\),
\[
\mathbb E|G_i|^3
=[(2v)^{1/2}]^3\frac{2\sqrt2}{\sqrt\pi}
=\frac{8v^{3/2}}{\sqrt\pi},
\quad \mathbb E|Z_i|^3=2v.
\]
With exactly \(n/2\) replacements and a third-order Taylor remainder coefficient \(1/6\), the total is
\[
\frac{v+4v^{3/2}/\sqrt\pi}{6\sqrt n}\|\psi'''\|,
\]
as in V8. No Berry--Esseen constant or unproved uniform limit is used.

### D. Smooth extension and Gaussian boundary terms

For \(r\ge0\), put \(a(r)=\phi(r)+r\phi'(r)\). Then
\[
a'(0)=2\phi'(0),\quad a'''(0)=4\phi'''(0),
\quad a'''(r)=4\phi'''(r)+r\phi''''(r).
\]
The stated \(\phi'(0)=\phi'''(0)=0\) makes \(\psi(x)=a(|x|)\) three-times continuously differentiable on the full line. Bounded \(\phi'\) gives at-most-linear growth of both \(\phi\) and \(\psi\), enough for all Gaussian boundary terms and expectations.

For half-normal density \(g_v(r)=\sqrt{2/(\pi v)}e^{-r^2/(2v)}\), integration by parts uses
\((rg_v)'=(1-r^2/v)g_v\). The boundary term \(r\phi(r)g_v(r)\) vanishes at zero and infinity, so
\[
\mathbb E\psi(Z)=\mathbb E[(Z^2/v)\phi(|Z|)].
\]
The resulting density is
\(r^2g_v(r)/v=\sqrt{2/\pi}r^2v^{-3/2}e^{-r^2/(2v)}\), exactly the radius of a THREE-dimensional Gaussian with each coordinate variance \(v\). V8--V10 pass.

### E. Spin-history merge with arbitrary external quantum conditioning

Under the O43 state form (constant \(CY\) marginal in every normalized spin branch), O45 follows by applying the direct-sum entropy formula before forgetting the old flag \(J\), then the chain rule. Every branch-internal loss is nonnegative by data processing on the multiplicity output.

Since \(J\) is classical even when \(C,Y,M_K\) are quantum,
\[
\begin{split}
I(Y:J\mid CKM_K)
&=S(J\mid CKM_K)-S(J\mid YCKM_K)\\
&\le S(J\mid CKM_K)
\le S(J\mid K)\le H(J)\le\log_2(n/2+1).
\end{split}
\]
The first inequality is nonnegative conditional entropy of a classical register given a quantum register (the Holevo bound); the next is SSA. Thus there is no hidden factor of two in O46. Sequentially forgetting two classical flags costs at most the sum of their entropy bounds, proving the two-block \(2\log_2(n/2+1)\) statement. No small quantum-memory assumption is involved.

Scope: \(C,Y\) may be arbitrary EXTERNAL quantum systems, including full reference and the opposite block outputs, provided O43 holds. One cannot silently choose a same-block environment containing the spin flag itself and retain the O43 independence assumption. The scalar Gaussian comparison does not control multiplicity kernels or conditional entropy test functions without additional uniform regularity. Repeated fine-grained history merges require an accounted step count or a coarse one-step instrument; a single \(O(\log n)\) bound does not erase all path-history costs automatically.
