# One concrete follow-up proposition: entropy-deficit transport under a Gram tilt

This is a research handoff, not a proof of tight depolarizing capacity. It collects a precise all-block candidate, two rigorous obstructions to overly small constants, and finite numerical tests. All logarithms in this note are base two unless stated otherwise.

## Exact common-operator structure

For the Pauli error convention \(\mathcal D_q\), write \(p_s(q)=\prod_iw_q(s_i)\), with \(w_q=(1-q,q/3,q/3,q/3)\), and let \(P_s\) be Hermitian Pauli strings. The complementary output is
\[
E_q(\omega)=W_qK(\omega)W_q,
\quad W_q=\operatorname{diag}\sqrt{p_s(q)},
\quad K_{st}(\omega)=\operatorname{Tr}(P_t^\dagger P_s\omega).
\]
The positive matrix \(K\) is independent of \(q\), has diagonal equal to one, and its spectrum is that of \(d\omega\otimes I_d\), where \(d=2^n\). More explicitly, with row-vectorization and the unitary whose columns are \(\operatorname{vec}(P_s)/\sqrt d\),
\[
K=dU^T(I_d\otimes\omega)\overline U.
\]
Thus changing noise is a diagonal Gram congruence / noncommutative Gibbs tilt of the **same** positive operator, rather than an unrelated change of embedding. The admissible cone is the image of the full quantum state cone under this embedding; it cannot be replaced by all entrywise-positive or pointwise-positive functions.

Because the diagonal of \(E_q\) is fixed,
\[
I_c(\omega,\mathcal D_q^{\otimes n})
=n[1-H_4(q)]+\delta_q(\omega),
\quad
\delta_q=D(E_q\|W_q^2)-D(B_q\|I/d).
\]
The quantity \(\delta_q\) need not be nonnegative. At \(q=1/4\), it is nonnegative by data processing through an antidegrading map. Channel degradation also gives \(\delta_q\le\delta_{1/4}\) for \(q\le1/4\).

## The single proposition worth attacking

For a fixed \(q\), prove an explicit constant \(s(q)<1\) such that
\[
\boxed{\delta_q(\omega)\le s(q)\,\delta_{1/4}(\omega)
\quad\text{for every block length and every input state}.}
\]
This is a comparison of two relative-entropy deficits in the same completely positive operator embedding with two weights. It is a concrete functional inequality, not a restatement that defines the constant by the unknown capacity. A valid result needs an explicit witness or tensorization theorem establishing the inequality.

If proved, it yields
\[
Q(\mathcal D_q)\le1-H_4(q)+s(q)[H_4(1/4)-1].
\]
The case \(s=1\) follows from ordinary degradation and recovers the elementary all-block bound \(H_4(1/4)-H_4(q)\). At \(q=0.2\), any useful strict comparison is bounded below by the obstructions below; no specific optimal \(s\) is proposed here.

## Obstruction 1: an explicit three-copy diagonal state

Every pure input has \(I_c(q)=I_c(1/4)=0\), so it forces
\[
s\ge c:=\frac{H_4(0.2)-1}{H_4(1/4)-1}
=0.18755218552164957.
\]
This value already fails at three copies. Take
\[
\omega_3=\tfrac12(|000\rangle\langle000|+|111\rangle\langle111|).
\]
Direct finite-alphabet entropy evaluation gives
\[
I_c(0.2)=-0.03418692942451251,
\quad I_c(1/4)=-0.19499949270732353,
\]
and therefore
\[
\frac{\delta_{0.2}(\omega_3)}{\delta_{1/4}(\omega_3)}
=0.19313191633797652>c.
\]
These decimal values have been independently reproduced both from the full complementary density matrix and from the exact classical-coset formula below. The strict separation is certified in `deficit_repetition_certificate.json`: `certify_deficit_repetition.py` uses exact rational arithmetic, binary range reduction and an atanh-series remainder bound for logarithms. It proves the repetition ratio lies between \(0.1931319163379777823020635557575581773309\) and \(0.1931319163379777823020635557575581773358\), while the pure-state ratio lies between \(0.1875521855216494563894356098958204356502\) and \(0.1875521855216494563894356098958204356517\). No floating-point eigensolver or transcendental black box enters this certificate.

For a length-\(n\) repetition input, the exact formulas involve only \(n+1\) Bob probabilities and one conditional parity entropy. Put \(p=2q/3\), \(r=q/(3-2q)\). Bob assigns each bit string of weight \(w\) probability
\[
f_w=\tfrac12[p^w(1-p)^{n-w}+p^{n-w}(1-p)^w].
\]
Then
\[
S(B)=-\sum_w\binom nwf_w\log f_w,
\]
\[
S(E)=nh_2(p)+1-(1-p)^n
+(1-p)^n h_2\!\left(\frac{1-(1-2r)^n}{2}\right).
\]
All probabilities in these formulas are rational when \(q\) is rational.

## Obstruction 2: classical linear codes force s at least 0.3138609983 asymptotically

A stronger all-block obstruction follows from ordinary binary linear coding. Let \(C\subset\mathbb F_2^n\) have dimension \(k\), generator \(G\) and parity check \(H\), and use the diagonal input
\[
\omega_C=2^{-k}\sum_{c\in C}|c\rangle\langle c|.
\]
Represent an iid Pauli error by bits \((X_i,Z_i)\), where
\(P(0,0)=1-q\) and the other three pairs each have probability \(q/3\). Exact stabilizer-coset diagonalization gives
\[
\boxed{S(B)=k+H(HX),\qquad S(E)=H(X,GZ).}
\]
For Bob, the output is uniform within a code coset, with coset probability \(P(HX)\). For the environment, matrix entries are nonzero only between errors with the same \(X\) and the same coset of \(Z\) modulo \(C^\perp\); each such block has rank one and its nonzero eigenvalue is the corresponding probability of \((X,GZ)\).

Let \(k/n\to R\), and choose a uniformly random full-rank generator. Its orthogonal parity check is uniformly random as well. Classical random-linear source coding and universal hashing imply, simultaneously for finitely many noise parameters,
\[
\frac1nH(HX)\longrightarrow\min\{1-R,h_2(2q/3)\},
\]
\[
\frac1nH(GZ\mid X)\longrightarrow\min\{R,H_4(q)-h_2(2q/3)\}.
\]
Only the branch \(R<H(Z|X)\) of the second formula is needed here.

A short proof of the needed random-hash statements is as follows. Above a source's Shannon entropy, a random linear hash has with high probability no collision among its typical sequences, giving recovery and Fano's bound. Below Shannon entropy, truncate to conditional typical sequences with conditional probability at most \(2^{-n(H-\epsilon)}\); two-universal linear hashing makes the output close to uniform, and conditional-entropy continuity gives output entropy equal to the hash length up to \(o(n)\). The same applies with classical side information \(X\). A finite union bound chooses one sequence of generators satisfying the needed statements at both \(q=0.2\) and \(q=1/4\).

Define
\[
C_B(q)=1-h_2(2q/3),\qquad C_E(q)=H_4(q)-h_2(2q/3).
\]
Choose
\[
C_B(1/4)<R<C_B(0.2)<C_E(0.2)<C_E(1/4).
\]
Then the preceding exact formulas imply
\[
I_c(0.2)/n\to0,
\qquad I_c(1/4)/n\to C_B(1/4)-R.
\]
Letting \(R\uparrow C_B(0.2)\) proves that any proposed all-block constant must satisfy
\[
\boxed{s\ge\frac{H_4(0.2)-1}{C_E(1/4)-C_B(0.2)}
=0.3138609983532037.}
\]
Numerically,
\[
C_B(0.2)=0.43349049344709467,
\quad C_B(1/4)=0.3499775783516459,
\]
\[
C_E(0.2)=0.4724110884786883,
\quad C_E(1/4)=0.5574963279910679.
\]
This is a lower bound on the constant needed in a proposed entropy comparison. It is **not** a lower bound of this size on quantum capacity. All the classical-code inputs in this construction have asymptotically zero coherent information at \(q=0.2\).

Small random codes of lengths 12, 16 and 20 still exhibit substantial finite-length entropy corrections and do not numerically approach the asymptotic ratio quickly. This does not affect the source-coding/hash proof, but cautions against drawing asymptotic conclusions from the small-block optimization.

## Infinitesimal Pauli-order spectrum

For \(\omega_\epsilon=(I+\epsilon P)/d\), where \(P\) has Pauli support weight \(k\), the second-order coefficient of \(\delta_q\) is
\[
\delta_q(\omega_\epsilon)=\frac{\epsilon^2}{2\ln2}
\left[K_k(q)-\eta^{2k}\right]+O(\epsilon^4),
\]
where, on the \(k\) active sites,
\[
K_k(q)=\sum_{s\in\{0,x,y,z\}^k}p_s p_{s\oplus Z^k}
\frac{\ln p_s-\ln p_{s\oplus Z^k}}{p_s-p_{s\oplus Z^k}},
\]
using the continuous value \(1/p_s\) when the probabilities coincide. The formula is the BKM Hessian of the relative entropy in the diagonal environment reference.

At \(q=0.2\), the numerator is negative for \(k=1,\ldots,5\), becomes positive at \(k=6\), and the ratio of \(q\) to \(1/4\) Hessian coefficients reaches approximately \(0.0795946662265\) at \(k=13\) among \(k\le40\). It then decays: at \(k=40\), it is approximately \(0.0088520759\). Thus an obvious high-degree infinitesimal counterexample driving the ratio to one does not occur in this family.

To see the exponential decay, put
\[
\nu_q=2\sqrt{(1-q)q/3}+2q/3.
\]
Writing \(u=\ln(p_s/p_{s\oplus Z^k})\), the summand equals
\(\sqrt{p_sp_{s\oplus Z^k}}\,u/[2\sinh(u/2)]\). It follows that \(K_k\le\nu_q^k\). At \(q=1/4\), summing only the equal-probability terms yields \(K_k\ge c\nu_{1/4}^k/\sqrt k\) for a constant \(c>0\), by the central-binomial estimate. Since \(\nu_{0.2}<\nu_{1/4}=2/3\), the Hessian ratio tends to zero. Its behavior does not control finite-amplitude code states, as the preceding classical-code obstruction illustrates.

## Numerical search audit

`deficit_ratio_search.py` searched arbitrary complex positive density matrices through \(\omega=XX^\dagger/\operatorname{Tr}(XX^\dagger)\), varying the column rank of \(X\). The analytic real-coordinate gradient was checked against finite differences (maximum sampled absolute error \(1.8\times10^{-10}\) at two copies).

- At \(n=2\), 80 starts over ranks 1–4 found maximum \(0.1875521855\), attained by pure states and by pure \(\otimes\) maximally mixed products.
- At \(n=3\), 80 starts over ranks 1–8 found maximum \(0.1931319163\), attained by a locally rotated repetition-code mixture, reproduced explicitly above.
- These searches establish neither a finite-block global upper bound nor all-block tensorization.

Files: `deficit_ratio.py`, `deficit_ratio_hessian.jsonl`, `deficit_ratio_search.py`, `deficit_ratio_search_n2.json`, `deficit_ratio_search_n3.json`, `classical_code_ratio.py`, and `classical_code_ratio.json`.
