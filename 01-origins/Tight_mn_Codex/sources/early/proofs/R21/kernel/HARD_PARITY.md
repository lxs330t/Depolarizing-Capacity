# B21.8. Constant hard-parity amplification at every exact mixed optimizer

This strengthens the flat-module construction in PROOFS.md. It does not close the effective gain tail. Logarithms are base 2. The physical noise, full singlet embedding and whole true complement are exactly those of the frozen target.

## Theorem and construction

Let \(K=K_{m,p}\), \(0<p<1/4\), and let \(\alpha\) be an exact optimizer for \(a_m=\max t_K\), with support projector \(P\) of rank at least two. Choose a nontrivial spectral partition \(\Lambda\) of \(\alpha\) on its support and write
\[
Z=2\Lambda-P,\qquad [\alpha,Z]=0,\qquad Z^2=P,
\qquad z=\operatorname{Tr}\alpha Z\in(-1,1).
\tag{B21.47}
\]
Both partition sectors have positive \(\alpha\) weight. For every even \(k\ge2\), define
\[
\Pi_+=\frac{P^{\otimes k}+Z^{\otimes k}}2,
\qquad
\widehat\tau_k=
\frac{\Pi_+\alpha^{\otimes k}}{\operatorname{Tr}\Pi_+\alpha^{\otimes k}}
=\frac{\alpha^{\otimes k}+(\alpha Z)^{\otimes k}}{1+z^k}.
\tag{B21.48}
\]
The commuting projection proves positivity and normalization. This is a legal state in \(A_m^{\otimes k}\subseteq A_{km}\). Let
\[
\sigma=K\alpha,\quad \epsilon=K^c\alpha,\quad
A=K(\alpha Z),\quad
q=\operatorname{Tr}A\sigma^{-1}A,\quad c=(4p/3)^m.
\]
Then
\[
z^2\le q\le1-c(1-z^2)<1
\tag{B21.49}
\]
and the exact-optimizer score gain satisfies
\[
\boxed{
t_{K^{\otimes k}}(\widehat\tau_k)-ka_m
\ge1-\log(1+z^k)
-2\log\left[1+\frac{q^k-z^{2k}}{(1+z^k)^2}\right].
}
\tag{B21.50}
\]
The right side tends to one as even \(k\to\infty\). In particular define
\[
u=\max\{|z|,1-c(1-z^2)\}\in(0,1),\qquad
k_*=2\left\lceil\max\left\{1,\frac{\ln16}{-2\ln u}\right\}\right\rceil.
\tag{B21.51}
\]
Then
\[
\boxed{
t_{K^{\otimes k_*}}(\widehat\tau_{k_*})
\ge k_*a_m+1-3\log(17/16)>k_*a_m+\tfrac12.
}
\tag{B21.52}
\]
This is a constructive constant gain in the same score optimization, with no flatness assumption on the optimizer.

## Proof: the marginal moves and its gradient must be retained

The common single-module marginal is
\[
(\widehat\tau_k)_1=\alpha+\delta_k,
\qquad
\delta_k=\frac{z^{k-1}(\alpha Z-z\alpha)}{1+z^k},
\qquad \operatorname{Tr}\delta_k=0.
\tag{B21.53}
\]
Thus these marginals are generally different from \(\alpha\). Their precise gradient term, not an assumed marginal equality, is what exact stationarity removes.

Let logarithms be taken on the supports of \(\alpha,\sigma,\epsilon\), respectively. Define the compressed score gradient
\[
H_\alpha=P[\log\alpha-2K^*(\log\sigma)+2(K^c)^*(\log\epsilon)]P.
\tag{B21.54}
\]
For any Hermitian trace-zero \(Y=PYP\), both \(\alpha+hY\) and \(\alpha-hY\) are legal positive states when \(h\) is sufficiently small, since \(\alpha\) is strictly positive on \(P\). In fact \(\alpha\pm hY\succeq b_h\alpha\) for a \(b_h>0\). Applying \(K\) or \(K^c\) shows that both perturbed outputs are strictly positive on their **fixed** output supports. Hence their entropy derivatives are finite on these faces, even if the ambient bath state is singular. All supported input variations map inside \(\operatorname{supp}\epsilon\), so extending its logarithm by zero off that support does not change any of these derivatives.

The entropy derivative formula, with trace-zero constant terms removed, gives
\[
\left.\frac{d}{dh}t_K(\alpha+hY)\right|_{h=0}
=\operatorname{Tr}YH_\alpha.
\]
Exact optimality and both signs of \(h\) imply
\[
\operatorname{Tr}YH_\alpha=0\quad\text{for every such }Y,
\qquad H_\alpha=h_\alpha P.
\tag{B21.55}
\]
This uses stationarity only on the optimizer's support face. It does not require full rank in the complete singlet or differentiability in directions creating new support. In particular \(\operatorname{Tr}\delta_kH_\alpha=0\).

Now define
\[
D_B=D(K^{\otimes k}\widehat\tau_k\Vert\sigma^{\otimes k}),\qquad
D_E=D((K^c)^{\otimes k}\widehat\tau_k\Vert\epsilon^{\otimes k}).
\]
They are finite: \(\widehat\tau_k\) is dominated by a finite multiple of \(\alpha^{\otimes k}\), and the same remains true after both channels. Since \(\Pi_+\) commutes with \(\alpha^{\otimes k}\), its input entropy is exactly
\[
kS(\alpha)-S(\widehat\tau_k)
=1-\log(1+z^k)+k\operatorname{Tr}\delta_k\log\alpha.
\tag{B21.56}
\]
The output entropy identities must keep the linear marginal corrections:
\[
\begin{aligned}
S(K^{\otimes k}\widehat\tau_k)
&=kS(\sigma)-D_B-k\operatorname{Tr}K(\delta_k)\log\sigma,\\
S((K^c)^{\otimes k}\widehat\tau_k)
&=kS(\epsilon)-D_E-k\operatorname{Tr}K^c(\delta_k)\log\epsilon.
\end{aligned}
\tag{B21.57}
\]
Substituting into \(t=2S(B)-2S(E)-S(A)\) proves the exact identity
\[
\boxed{
t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)
=1-\log(1+z^k)+2D_E-2D_B
+k\operatorname{Tr}\delta_kH_\alpha.
}
\tag{B21.58}
\]
This identity holds for any supported mixed \(\alpha\). At an exact optimizer, (B21.55) cancels its last term exactly.

## Proof: weighted nontraceless contraction in the actual channel

Use the quadratic form \(g_\omega(X)=\operatorname{Tr}X^\dag\omega^+X\). Its CPTP monotonicity was proved by a supported Schur complement in PROOFS.md B21.3. The same proof gives joint convexity:
\[
g_{(1-c)\omega_0+c\omega_1}((1-c)X_0+cX_1)
\le(1-c)g_{\omega_0}(X_0)+cg_{\omega_1}(X_1).
\tag{B21.59}
\]
Indeed add the two positive block matrices
\([\omega_i,X_i;X_i^\dag,X_i^\dag\omega_i^+X_i]\) with those weights, and take the Schur complement and trace.

The actual all-replacement term gives
\(K=(1-c)\Psi+c\mathcal R_{2^m}\). Unlike the traceless flat-Pauli tangent, \(\alpha Z\) has trace \(z\); the replacement term is therefore \(czI/2^m\), which must be retained. Since
\[
g_\alpha(\alpha Z)=\operatorname{Tr}\alpha Z^2=1,
\qquad
g_{I/2^m}(zI/2^m)=z^2,
\]
joint convexity and monotonicity give \(q\le(1-c)+cz^2\). Weighted Cauchy–Schwarz gives \(q\ge(\operatorname{Tr}A)^2=z^2\), proving (B21.49).

Linearity gives the exact Bob output and its endpoint chi-square divergence:
\[
K^{\otimes k}\widehat\tau_k
=\frac{\sigma^{\otimes k}+A^{\otimes k}}{1+z^k},
\qquad
\chi_B^2=
\frac{q^k-z^{2k}}{(1+z^k)^2}.
\tag{B21.60}
\]
For the second equality subtract \(\sigma^{\otimes k}\), expand the weighted squared norm, and use \(\operatorname{Tr}A=z\). Its three numerator contributions are \(q^k,-2z^{2k},z^{2k}\). The noncommuting inequality
\(D(\rho\Vert\omega)\le\log(1+\chi^2(\rho\Vert\omega))\)
was proved from scalar Jensen in PROOFS.md B21.3. Combine it with \(D_E\ge0\) and stationarity in (B21.58), proving (B21.50).

For (B21.51), \(u^{k_*}\le1/16\). Since \(k_*\) is even, both \(z^{k_*}\) and \(q^{k_*}\) lie in \([0,1/16]\); thus \(\chi_B^2\le1/16\). Applying (B21.50) gives (B21.52). The strict final constant has the integer certificate \(17^6<2\cdot16^6\). This completes the proof.

## Consequence and precise limitation

The constructed state is legal in \(A_{k_*m}\), so the inherited variational supremum gives
\[
R(p)>\frac{a_m(p)}m+\frac1{2k_*m}.
\tag{B21.61}
\]
In particular, if \(R(p)>0\), no finite block can have \(a_m(p)/m=R(p)\): equality would give \(a_m>0\), so its optimizer could not be pure (every pure input has score zero), contradicting (B21.61).

This does **not** prove \(G_m>0\). The repeated module domain \(A_m^{\otimes k}\) and the larger complete-singlet domains at intermediate scales still differ. Nor is this an upper bound on any optimized gain tail. The sufficient \(k_*\) depends on the optimizer's spectral partition and can be extremely large. Without exact stationarity, the term \(k\operatorname{Tr}\delta_kH_\alpha\) in (B21.58) must be bounded rather than dropped.

The qualitative global nonsaturation consequence should not be advertised as an entirely new capacity theorem. Given the inherited equality \(R=Q\), ordinary coherent-information coding already yields
\[
Q\ge I_c(K,\alpha)/m
=[t_K(\alpha)+\ell_K(\alpha)]/m.
\]
Positivity of actual noisy leakage for a mixed input can therefore also imply qualitative nonsaturation. The additional content here is the explicit legal parity state, support-face cancellation, actual inverse-output Gram coefficient, and a constant increase of the original score without appealing to a different capacity objective.

## An optimizer-independent repetition length from a certified positive score

If \(d=\dim A_m\ge2\) and a certified number \(0<L<\log d\) satisfies \(a_m\ge L\), the sufficient length can be made independent of the unknown optimizing spectrum. Let \(\delta_0\in(0,1-1/d)\) be the unique solution
\[
h_2(\delta_0)+\delta_0\log(d-1)=L.
\tag{B21.62}
\]
The function on the left is continuous and strictly increasing on that interval. Write the largest eigenvalue of \(\alpha\) as \(1-\delta\). Entropy maximization over its remaining \(d-1\) eigenvalues gives
\[
L\le a_m=t(\alpha)\le S(\alpha)
\le h_2(\delta)+\delta\log(d-1),
\qquad \delta\le1-1/d.
\]
Thus \(\lambda_{\max}(\alpha)\le1-\delta_0\). There is a spectral partition with \(|z|\le\lambda_{\max}(\alpha)\): assign the positive eigenvalues successively to the currently lighter of two bins. At each step the absolute weight discrepancy is at most the largest eigenvalue already assigned, and both bins are nonempty because the rank is at least two.

Consequently, the fully specified quantities
\[
u_0=\max\{1-\delta_0,\ 1-c(2\delta_0-\delta_0^2)\}<1,
\qquad
k_0=2\left\lceil\max\left\{1,\frac{\ln16}{-2\ln u_0}\right\}\right\rceil
\tag{B21.63}
\]
are sufficient for the same gain. In particular
\[
\boxed{a_{k_0m}>k_0a_m+\tfrac12,
\qquad R(p)-a_m/m>1/(2k_0m).}
\tag{B21.64}
\]
Here only \(m,p,d,L\) are needed to bound the repetition count; (B21.62) is a computable scalar inverse. This is a lower bound on the finite-block gap. It remains distinct from the desired effective **upper** tail, and its repetition count may be exponentially large in \(m\).

## Arbitrary mixed inputs: the moving marginal can be bounded instead

The exact-optimizer theorem gives the sharper count above. There is also a broad constructive statement with no stationarity assumption: for **every fixed mixed legal module input** \(\alpha\), the same hard-parity construction has score gain with lower limit at least one bit along even repetitions.

Use (B21.47)–(B21.48) for any mixed \(\alpha\), let \(r=|z|<1\), and define
\[
\gamma_k=\frac{(1+r)r^{k-1}}{1+r^k},\qquad k\ge2\text{ even}.
\]
Since \(\alpha\) commutes with \(Z\), (B21.53) gives the operator domination
\[
-\gamma_k\alpha\preceq\delta_k\preceq\gamma_k\alpha.
\]
Both actual channels preserve this domination. A density operator has nonpositive logarithm on its support, so
\[
\begin{aligned}
|\operatorname{Tr}\delta_kH_\alpha|
&\le\gamma_k[S(\alpha)+2S(\sigma)+2S(\epsilon)]\\
&\le7m\gamma_k\le14m r^{k-1}.
\end{aligned}
\tag{B21.65}
\]
The dimension bounds are \(\dim A_m\le2^m\), \(\dim B=2^m\), and \(\dim E=4^m\) for the whole physical Pauli bath; no environment truncation is used. The entropy bound follows, for example, from \(-\gamma_k\sigma\preceq K\delta_k\preceq\gamma_k\sigma\) tested against the positive operator \(-\log\sigma\), and analogously for the other terms.

The metric estimate (B21.49) never used optimality. Therefore (B21.58) and (B21.60) give the computable bound
\[
\boxed{
\begin{aligned}
t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)
\ge{}&1-\log(1+r^k)\\
&-2\log\left[1+\frac{q^k-r^{2k}}{(1+r^k)^2}\right]
-7mk\gamma_k.
\end{aligned}}
\tag{B21.66}
\]
Here \(q\le1-c(1-r^2)<1\). The last three correction terms tend to zero, since \(kr^{k-1}\to0\). Thus
\[
\boxed{
\liminf_{\substack{k\to\infty\\k\ {\rm even}}}
\{t_{K^{\otimes k}}(\widehat\tau_k)-kt_K(\alpha)\}\ge1.
}
\tag{B21.67}
\]
Given \(\alpha,m,p\), checking the displayed scalar lower bound, with the known upper bound on \(q\), gives a terminating explicit search for a repetition count with gain exceeding \(1/2\). At an exact optimizer, B21.55 removes the \(7mk\gamma_k\) correction and yields the sharper closed count B21.51 or B21.63.

The state (B21.48) is diagonal in a product of eigenbases of \(\alpha\). It is therefore separable across the modules: these positive score interactions can arise from a global classical parity constraint on eigenlabels. This statement concerns the original entropy score, not perfect channel transmission or a tight capacity converse. It reinforces the limitation that a search restricted to pairwise or unconditioned module correlations misses the relevant collective effect.
