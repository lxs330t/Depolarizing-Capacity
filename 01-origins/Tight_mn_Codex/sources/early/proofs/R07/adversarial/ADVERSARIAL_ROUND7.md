# Round 7 adversarial analysis: complete-channel mechanisms and exact failure modes

Date: 2026-10-19. Scope: the actual depolarizing channel and complete singlet inputs, with explicit separation from model-channel counterexamples.

All entropies and relative entropies below use logarithm base 2. For an arbitrary finite-dimensional channel \(K:A\to B\) with genuine complement \(K^c:A\to E\), put
\[
T(\rho,K)=2S(K\rho)-2S(K^c\rho)-S(\rho).
\]
For a purification on \(R\), this is exactly \(S(\rho)-2I(R:E)\). No environment dephasing or branchwise replacement is implicit.

## 1. Independent audit of the stronger nested-uniform input normal form

**Status: proved, arbitrary channel.** This confirms the stronger normal form found by agent A, rather than merely checking the earlier spectral-binning candidate. The decomposition and layered entropy have a classical antecedent in Cheuk Ting Li, *Discrete Layered Entropy, Conditional Compression and a Tighter Strong Functional Representation Lemma*, arXiv:2501.13736v3, Sections II–III. The channel-objective identity below is derived here.

Let \(d=\dim A\), diagonalize
\[
\rho=\sum_{i=1}^d\lambda_i|i\rangle\langle i|,
\qquad\lambda_1\ge\cdots\ge\lambda_d\ge0,
\quad\lambda_{d+1}=0.
\]
Define
\[
q_k=k(\lambda_k-\lambda_{k+1}),\qquad
\pi_k=\frac1k\sum_{i=1}^k|i\rangle\langle i|.
\]
Then \(q_k\ge0\), \(\sum_kq_k=1\), and \(\rho=\sum_kq_k\pi_k\), by direct telescoping. The \(\pi_k\) generally overlap: this does not cause a problem, because Holevo information is defined for arbitrary ensembles, not just orthogonal states.

For the same ensemble, let
\[
\chi_A=S(\rho)-\sum_kq_k\log k,
\quad
\chi_B=S(K\rho)-\sum_kq_kS(K\pi_k),
\quad
\chi_E=S(K^c\rho)-\sum_kq_kS(K^c\pi_k).
\]
The cq-state construction and data processing imply
\(0\le\chi_B\le\chi_A\) and \(\chi_E\ge0\). Therefore
\[
\begin{aligned}
T(\rho,K)-\sum_kq_kT(\pi_k,K)
 &=2\chi_B-2\chi_E-\chi_A\\
 &\le\chi_A.
\end{aligned}
\tag{1}
\]
No reference register is dropped: \(T\) is computed using each state's genuine complement. The ensemble register used in this calculation is a mathematical cq extension and is not an available additional communication resource.

Set
\[
c_k=k\log k-(k-1)\log(k-1),
\quad
z_k=2^{-c_k}=\frac{(k-1)^{k-1}}{k^k},
\quad z_1=1,
\quad Z_d=\sum_{k=1}^dz_k.
\]
Summation by parts gives
\[
\chi_A=H(\lambda)-\sum_k\lambda_kc_k.
\]
For the probability distribution \(r_k=z_k/Z_d\), the exact Gibbs identity is
\[
\boxed{\quad \chi_A=\log Z_d-D(\lambda\|r)\le\log Z_d.\quad}
\tag{2}
\]
In particular,
\[
\boxed{
\max_{\rho\in\mathcal D(A)}T(\rho,K)
\le\max_{\mathcal C\subseteq A}T(\pi_{\mathcal C},K)+\log Z_d.
}
\tag{3}
\]
The reverse inequality without the additive term is immediate from the subset relation. Since \(z_k\le1/k\),
\[
0\le\log Z_d\le\log H_d\le\log(1+\ln d).
\tag{4}
\]
This proves a stronger and cutoff-free result than the earlier \(2\log(L+1)+20\) candidate when \(d\le2^L\). There is no minimum-eigenvalue assumption, no continuity error, and no singular endpoint to exclude.

The scalar bound (2) is optimal for this decomposition: \(c_k\) is increasing (the increments of the convex function \(x\log x\)), so \(r_k\) is nonincreasing and is an admissible spectrum. For that spectrum \(D(\lambda\|r)=0\). This does **not** assert that (3) has the optimal additive constant for physical channels. It only identifies the exact largest mixing defect in this argument.

For complete \(K_n\), let \(d_n=\dim M_{n,0}\), and write \(b_n=\max_{\mathcal C\subseteq M_{n,0}}T(\pi_{\mathcal C},K_n)\). Then
\[
b_n\le a_n\le b_n+\log Z_{d_n}.
\]
For two uses the input dimension is \(d_n^2\), so a sufficient flat-code reduction for H is
\[
T(\pi_{\mathcal C},K_n^{\otimes2})\le2b_n+e_n
\quad\text{for all }\mathcal C\subseteq M_{n,0}^{\otimes2},
\]
which implies \(\mathcal G_n\le e_n+\log Z_{d_n^2}\). Conversely, any strict counterexample to H has a flat spectral subspace whose joint score is within \(\log Z_{d_n^2}=O(\log n)\) of the counterexample's score. This reduction preserves arbitrary code geometry and cannot justify restricting to stabilizer, permutation-invariant, or tensor-product subspaces.

## 2. Actual product-Pauli relative-entropy identity and an upper edge of the difficult entropy region

**Status: proved for the actual channel, all inputs.** This is a direct entropy constraint using the true physical weights. It is weak as a capacity converse, but does exclude sufficiently high-entropy inputs uniformly.

Let \(L\) be any physical length, \(D=2^L\), and \(\mathcal N^{\otimes L}\) have the Pauli dilation
\[
W=\sum_P\sqrt{w_P}\,P\otimes|P\rangle_E,
\qquad
w_P=(4/5)^{L-|P|}(1/15)^{|P|}.
\]
Put \(\sigma=I_D/D\). Orthogonality of distinct Pauli strings gives
\[
\mathcal N^{\otimes L}(\sigma)=\sigma,
\qquad
\mathcal N^{c\otimes L}(\sigma)=\omega_E^0:=\sum_Pw_P|P\rangle\langle P|.
\]
For every input \(\rho\), the environment has diagonal \(w_P\), since
\(\operatorname{Tr}(P\rho P^\dagger)=1\). Thus its cross entropy against \(\omega_E^0\) is exactly \(Lh\), with
\[
h=H(4/5,1/15,1/15,1/15)
=1.03892059503159\ldots.
\]
Define relative entropies of the input and both outputs against these product reference states:
\[
D_A=L-S(\rho),\quad D_B=L-S(B),\quad D_E=Lh-S(E).
\]
These formulas are exact, including for rank-deficient \(\rho\), because the references are full rank. Data processing gives
\(D_E\le D_A\), while \(D_B\ge0\). Consequently
\[
\begin{aligned}
I_c(\rho,\mathcal N^{\otimes L})
 &=L(1-h)-D_B+D_E,\\
T(\rho,\mathcal N^{\otimes L})
 &=L(1-2h)+D_A-2D_B+2D_E\\
 &\le L(1-2h)+3D_A\\
 &=L(4-2h)-3S(\rho).
\end{aligned}
\tag{5}
\]
Equivalently,
\[
I(R:E)\ge 2S(\rho)-L(2-h).
\tag{6}
\]
The right-hand side can be negative; then the trivial lower bound zero is stronger. Since \(T\le S(\rho)\) also holds,
\[
T\le\min\{S(\rho),\ L(4-2h)-3S(\rho)\}.
\tag{7}
\]
The physical input of a complete singlet channel is \(V\tau V^\dagger\), whose nonzero spectrum is unchanged. Hence all these formulas apply to complete \(K_n\), and to two complete blocks using \(L=2n\), without pinching any logical coherence.

In particular, every input satisfying
\[
S(\rho)\ge\alpha L,\qquad
\alpha=\frac{4-2h}{3}=0.64071960331227\ldots,
\tag{8}
\]
has \(T\le0\). For a flat code this is simply \(\log\dim\mathcal C\ge\alpha L\).

This supplies the upper edge of a genuine search region. Combining both inequalities in (7), any violation of the candidate two-block remainder must satisfy the sharper window
\[
\boxed{
2a_n+e_n<S(\tau)
<\frac{2n(4-2h)-2a_n-e_n}{3}.
}
\]
Indeed, a violation requires \(T>2a_n+e_n\), while (7) bounds it both by \(S\) and by \(2n(4-2h)-3S\). This condition concerns a **fixed witness input** and does not claim that a flat reduction preserves its entropy. For flat witnesses, replace \(S\) by \(\log\operatorname{rank}\Pi\). The exact identity (5) is more informative than this crude cutoff: any rate-tight improvement must control the combination \(2D_E-2D_B+D_A\), rather than discard \(D_B\) and replace \(D_E\) by \(D_A\).

The same physical error basis also gives a useful exact coherence interpretation. Write
\[
C_E(\Omega_{RE}):=S[(\mathrm{id}_R\otimes\mathcal D_E)\Omega_{RE}]-S(\Omega_{RE}),
\quad C_E(\Omega_E):=S(\mathcal D_E\Omega_E)-S(\Omega_E).
\]
Since the dephased joint state is \(\rho_R\otimes\operatorname{diag}w\),
\[
C_E(\Omega_{RE})=S(\rho)+Lh-S(B),\qquad
C_E(\Omega_E)=Lh-S(E)=D_E,
\]
and consequently
\[
\boxed{I(R:E)=C_E(\Omega_{RE})-C_E(\Omega_E).}
\]
This is a difference of coherences in one specified environment basis, not a claim that an arbitrary coherence monotone alone lower-bounds leakage.

## 3. A rigorous high-dimensional obstruction to a generic local-reoptimization mechanism

**Status: proved model-channel family; not actual depolarizing \(K_n\), not a counterexample to H.** The point is to test a proposed stronger route before investing in it.

Agent C proposes, for any \(\tau_{AC}\),
\[
F_A(\tau)=\max\left\{0,\sup_{\text{rank-one POVM on }C}\sum_xp_xT(\tau_A^x,K)\right\},
\]
and similarly \(F_C\), and the defect
\(W(\tau)=T(\tau,K^{\otimes2})-F_A(\tau)-F_C(\tau)\).
Since \(F_A,F_C\le a(K)\), bounding \(W\) is sufficient for bounding the optimized net gain. It is generally a strictly stronger requirement.

Let \(\mathcal E_{p,d}\) be a \(d\)-dimensional erasure channel with erasure probability \(p=3/10\), and take
\(K_d=\mathcal E_{p,d}^{\otimes2}\). For **every** two-qudit input \(\rho_{12}\), resolving the erasure flag gives
\[
\begin{aligned}
I_c(\rho_{12},K_d)
 &=(1-p)^2S(12)+p(1-p)[S(1)-S(2)]\\
 &\quad+p(1-p)[S(2)-S(1)]-p^2S(12)\\
 &=(1-2p)S(12).
\end{aligned}
\]
Hence \(T(\rho,K_d)=(1-4p)S(\rho)=-S(\rho)/5\le0\), and \(a(K_d)=0\). It follows immediately that \(F_A=F_C=0\) for every joint input, without any optimization over the POVMs.

For odd \(d\), define the exact \([[3,1,2]]_d\) code
\[
V|s\rangle=\frac1{\sqrt d}\sum_{x\in\mathbb Z_d}|x,x+s,x+2s\rangle.
\tag{9}
\]
The coefficient 2 is invertible modulo \(d\). The four-party purification
\[
|\Psi\rangle_{R123}=\frac1d\sum_{s,x}|s,x,x+s,x+2s\rangle
\]
is maximally mixed on every pair: any chosen pair of coordinates determines \((s,x)\), and the complementary pair also determines them. Thus \(\pi_{\mathcal C}=V(I_d/d)V^\dagger\) has entropy \(\log d\), single-share entropy \(\log d\), and two-share entropy \(2\log d\).

For three erasures, a retained set of size 0 or 1 contributes \(-\log d\) coherent information, and a retained set of size 2 or 3 contributes \(+\log d\). Therefore
\[
I_c(\pi_{\mathcal C},\mathcal E_{p,d}^{\otimes3})
=(1-6p^2+4p^3)\log d=\frac{71}{125}\log d,
\]
and
\[
T(\pi_{\mathcal C},\mathcal E_{p,d}^{\otimes3})
=\frac{17}{125}\log d.
\tag{10}
\]
Place shares 1,2 in the first \(K_d\), share 3 and one fixed pure qudit in the second. The extra pure input contributes zero to \(T\). The resulting flat joint input obeys
\[
\boxed{W(\tau)=\frac{17}{125}\log d>0,
\qquad\mathcal G(K_d)\ge\frac{17}{125}\log d.}
\tag{11}
\]
No optimality of this witness is asserted.

The input dimension of \(K_d\) is \(d^2\); thus this obstruction is linear in \(\log\dim A=2\log d\). Taking \(d=3^k\) shows an unbounded-dimensional family, with strictly certified flat-code witnesses. No generic sublinear-in-log-dimension theorem for this mechanism can hold without additional actual-channel structure. It says nothing by itself about a fixed product qubit depolarizer or its complete singlet restrictions.

As a calibration, the identity channel is not a counterexample to the proposed \(W\)-route: rank-one measurements of a purifier yield entanglement-of-assistance quantities, and its nonpositivity is consistent with the entropy polygamy inequality of Buscemi–Gour–Kim. Thus the obstruction above concerns noisy coding, not merely arbitrary bipartite entanglement.

## 4. Exactly matched second moments and physical error-weight profiles can hide a linear entropy difference

**Status: proved model-channel obstruction; not the actual product depolarizer.** Agent B independently supplies a sharper actual-channel obstruction to a naive Hilbert–Schmidt-to-entropy conversion; the present construction makes the non-identifiability from two moments explicit.

For a flat code projector \(\Pi\) of rank \(D\), define \(T_{PQ}=\Pi Q^\dagger P\Pi\). The true Pauli purification gives
\[
\left\|\omega_{RE}-\frac{I_R}{D}\otimes\omega_E\right\|_2^2
=\frac1{D^2}\sum_{P,Q}w_Pw_Q
\left(\operatorname{Tr}T_{PQ}T_{PQ}^\dagger
-\frac{|\operatorname{Tr}T_{PQ}|^2}{D}\right).
\tag{12}
\]
With generalized enumerators
\[
A=\frac1{D^2}\sum_{P,Q}w_Pw_Q|\operatorname{Tr}T_{PQ}|^2=\operatorname{Tr}\omega_E^2,
\]
\[
B=\frac1D\sum_{P,Q}w_Pw_Q\operatorname{Tr}T_{PQ}T_{PQ}^\dagger
=D\operatorname{Tr}\omega_B^2,
\]
equation (12) is \((B-A)/D\). Exact Knill–Laflamme scalar overlaps force zero, but smallness in this norm is not a rate-tight entropy statement.

To see the insufficiency of retaining only \(A,B\) and error weights, fix an integer \(t\ge1\), take \(L=4t\) qubits and \(M=4^t\). There are at least \(M+1\) distinct \(Z\)-Pauli strings of weight \(L/2\), since \(\binom{4t}{2t}\ge6^t\ge4^t+1\): selecting exactly two positions in each of \(t\) disjoint blocks of four gives the first inequality. Choose all supported errors from these strings.

Consider two random-unitary channels with probabilities
\[
p=\left(\frac14+\frac1{4\sqrt M},\frac14+\frac1{4\sqrt M},
\frac14-\frac1{4\sqrt M},\frac14-\frac1{4\sqrt M},0,\ldots\right),
\]
and
\[
q=\left(\frac12,\underbrace{\frac1{2M},\ldots,\frac1{2M}}_{M\text{ entries}},0,\ldots\right).
\]
All entries are rational since \(\sqrt M=2^t\). Both physical error-weight distributions are the same point mass at \(L/2\), and
\[
\sum p_i^2=\sum q_i^2=\frac14+\frac1{4M}.
\tag{13}
\]
On the full flat input \(I/2^L\), orthogonal Paulis make the environments diagonal with these probabilities, while Bob remains maximally mixed. Thus both channels have exactly
\[
B=1,\quad A=\frac14+\frac1{4M},\quad
\operatorname{Tr}\omega_B^2=2^{-L},
\]
but
\[
S(E_q)=1+t,\qquad S(E_p)\le2.
\]
Consequently the \(T\)-scores differ by at least \(2(t-1)=L/2-2\) bits. This is an explicit linear ambiguity for entropy inference from those summaries, even with exponentially high-rank flat inputs. The actual product weights are an indispensable additional constraint and cannot be replaced by these summaries.

## 5. Scope, strict counterexample requirements, and next audit targets

No statement here proves or refutes H. In particular:

* The normal form removes arbitrary spectra at \(O(\log n)\) cost but does not solve arbitrary subspace geometry.
* The actual high-entropy cutoff excludes one region but leaves a broad extensive entropy band.
* The erasure family rules out a generic local-reoptimization theorem; it does not transfer to the fixed actual channel.
* The second-moment family rules out an entropy reconstruction argument using too few summaries; it is not an actual-code counterexample.
* A strict finite H violation needs \(\underline T_{\rm joint}>2\overline a_n+e_n\). A numerical lower bound for \(a_n\) cannot be subtracted for that purpose.
* To refute the existence of every finite constant in the square-root H family, a growing actual block sequence with unbounded normalized gain is necessary, while still respecting \(\mathcal G_n=o(n)\).

The strongest remaining target after spectral flattening is a statement about arbitrary large code projectors for the actual weights, retaining enough information about the complementary spectrum to constrain \(I(R:E)\). Any proposed method should be tested against exact error degeneracy, non-stabilizer codes, the full weight enumerator rather than just collision data, and collective rank-one measurements rather than product measurements.

## 6. Primary-literature applicability ledger

1. Cheuk Ting Li, arXiv:2501.13736v3, https://arxiv.org/html/2501.13736v3. Classical nested uniform/layered entropy antecedent; supports the decomposition viewpoint. The quantum \(T\)-objective identity is derived in Section 1 above.
2. Y. Ouyang and C.-Y. Lai, arXiv:2108.04434, https://arxiv.org/pdf/2108.04434. General Kraus-dependent approximate-QEC weight enumerators and LP constraints. It does not itself bound the present von Neumann entropy objective with a tight rate.
3. D. P. DiVincenzo, P. W. Shor and J. A. Smolin, quant-ph/9706061, https://arxiv.org/pdf/quant-ph/9706061. Degenerate-code improvements for depolarizing noise; warns against treating syndrome spaces for different physical errors as independent orthogonal resources.
4. G. Smith and J. A. Smolin, quant-ph/0604107, https://arxiv.org/pdf/quant-ph/0604107. Degenerate quantum codes and superadditive coherent information; reinforces the same restriction on converses.
5. C. Crépeau, D. Gottesman and A. Smith, quant-ph/0503139, https://arxiv.org/pdf/quant-ph/0503139. Approximate correction and secret sharing can behave differently from exact-distance reasoning. Its alphabet/approximation assumptions must not be silently replaced by fixed-qubit product noise.
6. T. Bergamaschi, L. Golowich and S. Gunn, arXiv:2212.09935, https://arxiv.org/pdf/2212.09935. Approximate codes approach the adversarial Singleton rate using constant alphabets depending on the rate slack; no theorem here is imported as a fixed-qubit stochastic-noise converse.
7. T. Cubitt et al., arXiv:1408.5115, https://arxiv.org/pdf/1408.5115. Channel families can delay capacity detection beyond any chosen finite number of uses. This is not a fixed-channel or fixed-dimension no-go theorem for our H.
8. *Continuous Variable Quantum MacWilliams Identities*, arXiv:2502.09514v1, https://arxiv.org/html/2502.09514v1. CV weight distributions and coding LP bounds are a concrete cross-field tool; their displacement-noise assumptions do not constitute a DV-to-CV embedding of the actual product depolarizer.
9. F. Buscemi, G. Gour and J. S. Kim, *Polygamy of distributed entanglement*, PRA 80, 012324 (2009), https://www.math.cm.is.nagoya-u.ac.jp/~buscemi/papers/Buscemi%2C%20Gour%2C%20Kim%20-%202009%20-%20Polygamy%20of%20distributed%20entanglement.pdf. A useful identity-channel calibration of local rank-one assistance.

No public priority is claimed for the deductions in this file.
