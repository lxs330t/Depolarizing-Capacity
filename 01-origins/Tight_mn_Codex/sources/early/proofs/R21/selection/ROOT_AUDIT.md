# A21 independent audit of the root full-Choi complement theorem

Date: 2026-10-22. All assertions sent by the root pass with the conventions below. These metric equalities do not assert standard Umegaki relative-entropy preservation or an effective G tail.

## Complement congruence

Let Phi:A_r -> B_d be CPTP with full unnormalized Choi rank dr. Use minimal linearly independent Kraus matrices K_i, i=1,...,dr, and the B tensor A ordering. Set T_(b,a),i=overline(K_i[b,a]). Then T is square invertible and H=TT^dagger=overline(J_Phi). Direct multiplication gives

\[
 [T^\dagger(I_B\otimes\rho)T]_{ij}
 =\sum_{b,a,c}K_i[b,a]\rho_{ac}\overline{K_j[b,c]}
 =\operatorname{Tr}K_i\rho K_j^\dagger
 =[\Phi^c(\rho)]_{ij}.
\]

Trace preservation gives Tr_B H=I_A. Invertible congruence reflects positive order, so, for every lambda>=0 and any PSD rho,sigma,

\[
 \Phi^c(\rho)\le\lambda\Phi^c(\sigma)
 \Longleftrightarrow\rho\le\lambda\sigma.
\]

Thus Dmax is preserved, including its infinite-value support cases. This remains valid for the true nonminimal bath after identifying its fixed support isometrically with the minimal bath.

## Quadratic/RLD equality

For sigma>0 and Hermitian delta,

\[
 [\Phi^c(\sigma)]^{-1}=T^{-1}(I_B\otimes\sigma^{-1})(T^\dagger)^{-1}.
\]

Consequently

\[
 \begin{aligned}
 \operatorname{Tr}\Phi^c(\delta)[\Phi^c(\sigma)]^{-1}\Phi^c(\delta)
 &=\operatorname{Tr}T^\dagger(I_B\otimes\delta\sigma^{-1}\delta)T\\
 &=\operatorname{Tr}\delta\sigma^{-1}\delta\,\operatorname{Tr}_B H
 =\operatorname{Tr}\delta\sigma^{-1}\delta.
 \end{aligned}
\]

No commutativity of sigma and delta is assumed.

## Maximal f-divergence extension

Set X=sigma^{-1/2}rho sigma^{-1/2}, Y=Phi^c(sigma), and

\[
 U=(I_B\otimes\sigma^{1/2})T Y^{-1/2}.
\]

Then U is square unitary and

\[
 Y^{-1/2}\Phi^c(\rho)Y^{-1/2}=U^\dagger(I_B\otimes X)U.
\]

Functional calculus and cyclic trace therefore yield

\[
 \begin{aligned}
 \operatorname{Tr}Y f(Y^{-1/2}\Phi^c(\rho)Y^{-1/2})
 &=\operatorname{Tr}(I_B\otimes\sigma^{1/2})H(I_B\otimes\sigma^{1/2})(I_B\otimes f(X))\\
 &=\operatorname{Tr}\sigma f(X).
 \end{aligned}
\]

In particular every maximal operator-convex f-divergence is preserved. Primary context actually checked: Hiai and Mosonyi, arXiv:1604.03089v4, Theorem 3.34 and Section 4.2/Example 4.8. The quadratic/maximal-f equivalence is established general structure and does not imply CPTP reversibility. Full PDF: https://arxiv.org/pdf/1604.03089 .

## Exact BS-Umegaki gap identity and its domain

For rho>=0 and sigma>0 on the input A_r, define the Belavkin-Staszewski maximal divergence by f(t)=t log_2(t), with 0 log 0=0:
\[
 \widehat D(\rho\|\sigma)
 =\operatorname{Tr}\sigma f(\sigma^{-1/2}\rho\sigma^{-1/2}),
 \qquad \mathfrak A(\rho,\sigma)=\widehat D(\rho\|\sigma)-D(\rho\|\sigma)\ge0.
\]
All quantities are finite because sigma is strictly positive; rho may be singular. The complement Y=Phi^c(sigma) is strictly positive on the minimal bath. With a nonminimal true bath, all logarithms and inverse functions are restricted to its fixed output support. Exact maximal-divergence preservation gives the algebraic identity
\[
 \boxed{
 D(\rho\|\sigma)-D(\Phi^c\rho\|\Phi^c\sigma)
 =\mathfrak A(\Phi^c\rho,\Phi^c\sigma)-\mathfrak A(\rho,\sigma).
 }
\]
The left side is the ordinary Umegaki DPI defect and is nonnegative. Thus it equals growth of the BS-Umegaki gap, rather than contraction of a maximal-f metric. This identity follows from the already proved preservation and makes no priority claim or quantitative estimate. It does not assert that a small input gap controls the output gap; commuting inputs can yield noncommuting bath outputs. It supplies no bound on the signed local/joint score response or G tail by itself.

There is a precise extension to singular sigma whenever supp(rho)<=C=supp(sigma). Restrict the input to C. The Choi matrix of the restricted Phi is a compression of the strictly positive J_Phi and is therefore strictly positive on B tensor C. Its rank is d times dim(C), and the same congruence proof applies in its minimal bath, isometrically identified with the fixed support of Phi^c(sigma). Thus the finite gap identity extends by this support restriction. All inverse/logarithm functions are then support-restricted; an unrestricted ambient inverse is not used. If rho is not supported in C, the finite difference of infinite divergences is not defined and this gap identity is not asserted.

## Heralded recovery SDP and the conjugation convention

The complement Kraus matrices are M_b=T^dagger(|b> tensor I_A). If a TNI CP recovery R has Kraus R_l and R Phi^c=q id_A, the composed map has Choi rank one. Thus every composed Kraus is scalar identity:

\[
 R_\ell M_b=c_{\ell b}I_A,\qquad
 R_\ell T^\dagger=\langle v_\ell|_B\otimes I_A,
 \qquad\overline{v_\ell[b]}=c_{\ell b}.
\]

Hence R_l=(<v_l| tensor I)(T^dagger)^{-1}, and q=Tr Z, where Z=sum_l |v_l><v_l|. The TNI condition is, by multiplying by T and T^dagger, exactly Z tensor I_A<=TT^dagger. Conversely a spectral decomposition of any feasible Z constructs such recovery Kraus. Therefore

\[
 q_* =\max\{\operatorname{Tr}Z:Z\ge0,\ Z\otimes I_A\le TT^\dagger\}.
\]

Partial trace implies Tr Z<=1 and compactness implies attainment. Since TT^dagger=overline(J_Phi), conjugation identifies this with the largest CP replacer subchannel rho -> Tr(rho) overline(Z) of Phi. This verifies the basis-dependent conjugation exactly.

## Actual complete-singlet channel

For 0<p<=3/4, N_p=(1-4p/3)id+(4p/3)D with D(X)=Tr(X)I_2/2. Retaining the all-replacement branch in the n-fold product proves

\[
 K_{n,p}\ge_{CP}c\,\operatorname{Tr}(\cdot)I_B/2^n,
 \qquad c=(4p/3)^n>0.
\]

Thus J_K>=c I_B/2^n tensor I_(A_n)>0 for any physical singlet embedding, and q_*>=c. This covers all p in (0,1/4). The full-Choi premise fails at p=0; the displayed exponential success bound alone gives no useful capacity rate estimate.
