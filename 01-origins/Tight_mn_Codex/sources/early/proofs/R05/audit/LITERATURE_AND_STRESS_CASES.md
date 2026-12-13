# Literature scope audit and exact stress cases

All logarithms have base two unless the displayed contraction quotient is
basis-independent. The exact certificates are in `certify_stress_cases.py` and
`stress_case_certificate.json`. The following statements distinguish facts
about other channels from statements proved for the fixed $K_4$ kernel.

## 1. Four primary-source findings

**Quantum BL duality.** Mario Berta, David Sutter and Michael Walter,
*Quantum Brascamp--Lieb Dualities*, arXiv:1909.02383v3 $2023$,
https://arxiv.org/pdf/1909.02383. Theorem II.1 turns a weighted relative-entropy
inequality into a matrix-exponential inequality. Section II.C, especially
equation $13$, explicitly explains that general quantum tensorization fails;
Section III.D includes minimum-output-entropy nonadditivity as a special case.
Consequently obtaining an exact function--operator duality is a representation
step. It does not supply the required all-block constant. Our signed entropy
functional also needs an explicit conversion before that theorem can apply.

**Complete entropy inequalities.** Li Gao and Cambyse Rouzé, *Complete entropic
inequalities for quantum Markov chains*, arXiv:2102.04146,
https://arxiv.org/pdf/2102.04146. The complete SDPI in Theorem 1.2 concerns
GNS-symmetric channels and the channel's decoherence-free conditional
expectation. Its comparison state is obtained from the input, including the
unrestricted memory, rather than being an arbitrarily chosen fixed state.
The constants depend on an index and a spectral estimate. Applying this
method to the present kernels would require a suitable reversible comparison
evolution and quantitative control of those constants as block length grows.

**Conditional CV EPI.** Giacomo De Palma and Dario Trevisan, *The conditional
Entropy Power Inequality for bosonic quantum systems*, arXiv:1706.00440,
https://arxiv.org/pdf/1706.00440. The inputs satisfy

\[
 I(A:B\mid M)=0.
\]

That hypothesis appears in the abstract and equation $5$. The theorem therefore
does not bound arbitrary correlated multiplicity inputs after simply embedding
them into a continuous-variable space. A useful transfer must prove the required
Markov property, or derive an error controlled by the actual remaining
conditional correlations.

**Recent SDPI counterexamples.** Yu Cao, *Counter-examples for Tensorization
Property of Strong Data Processing Inequality for Quantum Divergences*,
arXiv:2608.13204v1 (13 August 2026),
https://arxiv.org/html/2608.13204v1. Its definition fixes a full-rank reference:

\[
 \eta_D(M,\sigma)=\sup_{\rho\ne\sigma}
 \frac{D(M\rho\Vert M\sigma)}{D(\rho\Vert\sigma)}.
\]

Proposition 2 treats a quantum chi-square divergence. Proposition 4 treats
ordinary quantum relative entropy, using a Hastings-type pair of channels and
an added replacement input level. These are failures for product reference
states, beyond the already known non-tensorization of the coefficient optimized
over all references. They do not refute the specific optimized hypothesis H.

## 2. An independently certified rational chi-square counterexample

This calculation specializes the recent amplitude-damping construction and
independently checks its strict inequality. It concerns

\[
 D_0(\rho\Vert\sigma)
 =\operatorname{Tr}\bigl[(\rho-\sigma)^2\sigma^{-1}\bigr],
 \quad \kappa_0(x)=(1+x^{-1})/2.
\]

Choose amplitude damping $M$ with damping probability $1/2$, and

\[
 \sigma=\operatorname{diag}(3/4,1/4),\qquad
 M\sigma=\operatorname{diag}(7/8,1/8).
\]

For a traceless Hermitian direction $H=r_xX+r_yY+r_zZ$,

\[
 \frac{D_0(M(\sigma+\varepsilon H)\Vert M\sigma)}
      {D_0(\sigma+\varepsilon H\Vert\sigma)}
 =\frac{12}{7}
 \frac{(r_x^2+r_y^2)/2+r_z^2/4}{r_x^2+r_y^2+r_z^2}.
\]

Every direction is admissible for sufficiently small nonzero $\varepsilon$,
so the single-use coefficient is exactly $6/7$.

Take

\[
 \rho=\sigma\otimes\sigma+\frac{X\otimes X-Y\otimes Y}{32}.
\]

The only nonzero off-diagonal entries are $\rho_{00,11}=\rho_{11,00}=1/16$.
The corner-block determinant is

\[
 \frac9{16}\frac1{16}-\left(\frac1{16}\right)^2=\frac1{32}>0,
\]

and the two remaining diagonal entries are $3/16>0$. Thus $\rho$ is a
full-rank density matrix. Direct rational evaluation gives

\[
 D_0(\rho\Vert\sigma^{\otimes2})=\frac5{72},\qquad
 D_0(M^{\otimes2}\rho\Vert(M\sigma)^{\otimes2})=\frac{25}{392}.
\]

Therefore

\[
 \boxed{\eta_{D_0}(M^{\otimes2},\sigma^{\otimes2})
 \ge\frac{45}{49}>\frac67
 =\eta_{D_0}(M,\sigma),}
\]

with exact gap $3/49$. This explicit certificate uses neither a floating
optimizer nor a conjecture about large dimension. It is not a counterexample
for Umegaki relative entropy or for the fixed depolarizing multiplicity kernel.

## 3. Why exact optimization slack cannot be replaced by its coarse bound

For the actual channel $K_4$, define

\[
 c=I_c(I/2,K_4)
 =p_0[1-H(w)]-p_1h_2((1+s)/2)-p_2,
\]

where $p=(22285,24960,3380)/50625$,
$w=(21029,580,96,580)/22285$, and $s=121/160$.
Forty-term logarithm series with outward rational remainder show

\[
 c<-\frac6{100},\qquad c=-0.06048974110\ldots .
\]

For a pure logical Bell input on two copies, every channel has
$I_c=T_2=0$. Both marginals are $I/2$. The exact correlation correction

\[
 \Gamma=2[I(E:F)-I(B:D)]+I(A:C)
\]

therefore equals

\[
 \Gamma=-2T_2(I/2,K_4)=2-4c>\frac{56}{25}=2.24.
 \tag{1}
\]

The Round-4 coarse local penalty is $T_2(\rho,K_4)\le-26S(\rho)/25$.
Its sum on these marginals is only $52/25=2.08$. Consequently the tempting
uniform statement

\[
 \Gamma\le\frac{26}{25}[S(\tau_A)+S(\tau_C)]
\]

is false for the actual kernel. This failure already occurs on a pure input
of two logical qubits. In the correct optimized identity the two exact
marginal slacks sum to (2-4c), so they cancel $1$ exactly. The optimized
gain is zero and the Bell state does not refute H.

## 4. A valid memory lemma and a minimal invalid variant

Let $G_i\ge g_iI$ be effects summing to $I$. For arbitrary input including
memory, the efficient post-filter states satisfy

\[
 \sum_i u_i S(\rho_i)\ge\left(\sum_i g_i\right)S(\rho).
 \tag{2}
\]

One direct proof purifies $\rho$ by $R$. The unnormalized conditional
reference states obey $\omega_i\ge g_i\rho_R$, with trace $u_i$. For
$u_i>g_i$, write

\[
 \omega_i/u_i=(g_i/u_i)\rho_R+(1-g_i/u_i)\nu_i.
\]

Entropy concavity gives $u_iS(\omega_i/u_i)\ge g_iS(\rho_R)$.
The normalized post-filter state and its conditional reference have the same
entropy, proving $2$. Degenerate cases follow by continuity.

For the normalized noisy trine, equation (2) has coefficient $1-s=39/160$.
Subsequent work in this round closes the stronger coefficient $1-s^2$ with
arbitrary quantum memory; the full independent proof, including support and
singular endpoint handling, is in MEMORY_QUADRATIC_PROOF_AUDIT.md. Thus the
earlier question is now resolved affirmatively. The following invalid
marginal replacement remains a separate false claim.

Replacing the global input entropy by its qubit marginal entropy is already
false. For a pure Bell state $\rho_{AM}$, every efficient post-filter state
on (AM) is pure, hence

\[
 \sum_i u_iS((AM)_i)=0,
 \qquad (1-s^2)S(A)=\frac{10959}{25600}>0.
\]

This stress case pinpoints the entropy that must be tracked in a reduction
with memory. It is not a counterexample to $2$, whose right side is zero.

## 5. Remaining claims that must not be merged

The new exact $T_2$ zero plateau on $K_4^{\otimes\ell}$, $1\le\ell\le6$,
is compatible with all of the following unresolved possibilities: positive
ordinary two-use coherent information, positive regularized $Q(K_4)$,
positive $T_2$ at a later number of uses, and contributions from higher local
spin sectors in the full singlet channel. No one of these possibilities
contradicts the plateau theorem.

The strengthened conditional finite-window converse from Round 4 still
requires the all-even-(m) optimized hypothesis

\[
 \max_\tau T_2(\tau,K_m^{\otimes2})-2\max_\rho T_2(\rho,K_m)
 \le G\sqrt{m\log_2(m+1)}
\]

with an explicit uniform $G$. A finite plateau on one fixed kernel does not
prove this growing-kernel statement. Its value is to supply a rigorous
finite test and an exact comparison mechanism whose retained and discarded
information can now be separated mathematically.
