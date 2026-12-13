# Round 11 A: actual-environment leakage certificates and their strict limits

## 0. Status and scope

The all-code main compensation theorem M remains open. This branch proves:

1. A fully reference-preserving postprocessing of the genuine depolarizing environment into a random-subset copy channel. The mechanism is known; Leung--Watrous, arXiv:1510.01366v4, Section 4, supplies a primary precedent.
2. An exact conditional-relative-entropy refinement of the resulting leakage lower certificate.
3. An exact decomposition of genuine leakage into this certificate plus a conditional mutual information, together with subadditivity and a quantitative obstruction to bounding its sharing separately.
4. An actual full-singlet, positive-rate, linear-distance family for which the random-subset leakage certificate is exponentially small. Thus the certificate cannot, by itself, force extensive leakage on every growing-distance code.
5. A precise interface with the local-code branch: an input subcode label readable by the copied subset controls its true environmental conditional entropy. The existence of a suitable low-correlation subcode partition is not proved.

All logarithms of information quantities are base two. No distinguished interior noise point is used. These results are internally reconstructed mathematical derivations, not external peer verification or a claim of publication priority.

## 1. Primary literature examined and applicability

- D. Leung and J. Watrous, *On the complementary quantum capacity of the depolarizing channel*, https://arxiv.org/pdf/1510.01366 (v4). Full text checked. Equations (27)--(30), Section 4, pp. 6--7 describe a controlled-SWAP dilation distinguishing depolarizing, erasure and complementary channels by which syndrome systems are retained. Theorem 1 proves positive one-shot coherent information of the true complement for every positive replacement probability. Their replacement parameter eta equals q=4p/3 here. The random-copy postprocessing below is a reconstruction of this known mechanism. Their theorem does not supply the all-code local-reoptimization bound.
- C. H. Bennett, D. P. DiVincenzo, J. A. Smolin, *Capacities of Quantum Erasure Channels*, https://arxiv.org/abs/quant-ph/9701015 . Primary abstract checked. The usual erasure capacity screen is not new; below it is derived directly by a nested-subset entropy argument, without importing its capacity theorem.
- C. Beny and O. Oreshkov, *General conditions for approximate quantum error correction and near-optimal recovery channels*, https://arxiv.org/abs/0907.5391 . Primary abstract checked in this round; exact information-disturbance identities used below are reconstructed. Approximate correctability must retain complete references and the appropriate fidelity/distance scale.
- R. Cleve, D. Gottesman, H.-K. Lo, *How to share a quantum secret*, https://arxiv.org/abs/quant-ph/9901025 . Primary abstract checked. The unauthorized-subset property explains the certificate obstruction, but the explicit code-family proof below uses a reconstructed stabilizer counting argument.
- S. Beigi, *Improved Quantum Hypercontractivity Inequality for the Qubit Depolarizing Channel*, https://arxiv.org/html/2105.00462v2 . Full theorem text checked: Theorems 2--4 give entropy-sensitive log-Sobolev/hypercontractivity and a Faber--Krahn rank bound, with normalized Schatten norms and an unconditioned positive operator X. These do not directly control the mixed-sign optimization t=2Ic-S with a variable quantum reference. No complete-reference tensorization is silently imported.
- D. Sutter, V. B. Scholz, A. Winter, R. Renner, *Approximate Degradable Quantum Channels*, https://arxiv.org/html/1412.0980v3 . Full introductory definitions and statement context checked. Fixed single-use approximate degradability produces a fixed per-use capacity correction. At a fixed positive p, a nonzero per-use correction is linear in n and does not itself provide the vanishing regularization error required by M.
- Y. Ouyang, *Concatenated quantum codes can attain the quantum Gilbert--Varshamov bound*, https://arxiv.org/pdf/1004.1127 . Primary full PDF retrieved. The existence argument below is deliberately much weaker and reconstructed rather than requiring a sharp coding theorem.
- Recent papers located: D. Elimelech, V. V. Albert, A. Barg, *Theory of approximate quantum error correction and the error-set model*, https://arxiv.org/abs/2607.22995 ; *Universal recovery in approximate quantum error correction*, https://arxiv.org/abs/2608.28962 . Abstracts checked; full PDF/HTML retrieval failed in this branch. They advertise spectral restrictions on coefficient matrices for uniform approximate-error-set control. No technical theorem is used without its full hypotheses. In particular their abstract is not evidence that a sublinear exact error set covers the typical linear-weight actual noise.
- T. V. Kondra et al., *Sharp Quantum Capacity Thresholds: Exponential Strong Converses for Degradable and Antidegradable Channels*, https://arxiv.org/html/2608.01308v1 . Full Sections V--VI theorem context and the explicit depolarizing bound (49) checked. The coarse linear bound \(Q(\mathcal N_p)\le\max(1-4p,0)\) is a literature baseline. Section 9 below reconstructs the weak-converse/input-entropy version directly from a symmetric-cloner dilation and uses none of the paper's nontrivial strong-converse claims.

## 2. Objects and physical parameter

For one physical qubit,

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a.
\tag{2.1}
\]

Put

\[
q=\frac{4p}{3},\qquad
\mathcal R(X)=\operatorname{Tr}(X)\frac I2.
\tag{2.2}
\]

Then

\[
\mathcal N_p=(1-q)\operatorname{id}+q\mathcal R.
\tag{2.3}
\]

The main interval p in [0,1/4] therefore gives q in [0,1/3].

For L physical qubits let P be a rank-D projection and let

\[
|\Psi_P\rangle_{RA^L}
=\frac1{\sqrt D}\sum_{j=1}^D|j\rangle_R\,W|j\rangle_{A^L},
\qquad \pi_P=P/D,
\tag{2.4}
\]

where W is an isometry with range P. The genuine environment leakage is

\[
\delta_p(P)=I(R:E^L)_{(\operatorname{id}\otimes(\mathcal N_p^c)^{\otimes L})(\Psi_P)}.
\tag{2.5}
\]

For the program's joint problem L=2n and W includes the complete embedding
V_n tensor V_n of A_n tensor A_n. The results below apply before any spin conditioning and make no change to R.

## 3. A genuine-environment random-copy postprocessing

Define the flagged channel

\[
\mathcal T_q(X)=qX\oplus(1-q)\operatorname{Tr}(X)|e\rangle\langle e|.
\tag{3.1}
\]

Its output reveals whether a perfect copy of the input was obtained. It is an erasure channel with transmission probability q, not 1-q.

**Theorem 3.1.** There is a CPTP map \(\mathcal D_q\) on the genuine environment such that

\[
\mathcal D_q\circ\mathcal N_p^c=\mathcal T_q,\qquad q=4p/3.
\tag{3.2}
\]

**Proof.** Consider the five Kraus operators

\[
A_0=\sqrt{1-q}\,I,\qquad
A_{ij}=\sqrt{q/2}\,|i\rangle\langle j|,
\quad i,j\in\{0,1\}.
\tag{3.3}
\]

They obey

\[
\sum_\alpha A_\alpha^\dagger A_\alpha
=(1-q)I+\frac q2\sum_{i,j}|j\rangle\langle j|=I,
\]

and

\[
\sum_\alpha A_\alpha X A_\alpha^\dagger
=(1-q)X+\frac q2\operatorname{Tr}(X)I=\mathcal N_p(X).
\tag{3.4}
\]

In the corresponding five-dimensional, generally nonminimal environment, pinch the orthogonal subspaces labelled 0 and ij. The ij block has matrix elements

\[
\operatorname{Tr}(A_{ij}X A_{kl}^\dagger)
=\frac q2\,\delta_{ik}\langle j|X|l\rangle.
\tag{3.5}
\]

It is \(q(I_i/2)\otimes X_j\). Discard its i register, retain j, and replace the 0 block by the erasure state. The 0 block has trace \((1-q)\operatorname{Tr}X\), so the result is precisely (3.1).

For 0<p<=1/4 the canonical four Pauli Kraus operators are linearly independent and define a minimal Stinespring dilation. The five-dimensional dilation is related to it by an environment isometry. Composing that isometry with the stated pinching, trace and relabeling gives a genuine CPTP environment postprocessing. The p=0 statement is trivial. Since (3.2) is an equality of linear maps, it remains valid with an arbitrary untouched reference. QED.

No flag is granted to Bob. The five-dimensional environment is not claimed equal to the four-dimensional canonical environment; only an isometric extension followed by a CPTP map is used.

For L sites, the output \(Z=\mathcal T_q^{\otimes L}(A^L)\) is a direct sum over subsets S:

\[
\rho_{RZ}=
\bigoplus_{S\subseteq[L]}
q^{|S|}(1-q)^{L-|S|}\rho_{RA_S}.
\tag{3.6}
\]

The subset label is independent of R. Therefore data processing proves the exact lower certificate

\[
\boxed{
\delta_p(P)\ge \mathcal J_q(P):=
\mathbb E_{S\sim\operatorname{Ber}(q)^L}I(R:A_S)_{\Psi_P}.
}
\tag{3.7}
\]

By purity of \(RA^L\),

\[
I(R:A_S)=\log D+S(A_S)-S(A_{S^c}).
\tag{3.8}
\]

Thus, with \(f_P(u)=\mathbb E_{S\sim\operatorname{Ber}(u)^L}S(A_S)\),

\[
\boxed{\mathcal J_q(P)=\log D+f_P(q)-f_P(1-q).}
\tag{3.9}
\]

This is a complete-reference identity, not a scalar approximation to the canonical Pauli environment.

## 4. Exact conditional-relative-entropy refinement

Assume 0<=q<=1/2. Independently classify each site into disjoint sets S,C,F with probabilities q,1-2q,q. Then S has Bernoulli-q law and T=S union C has Bernoulli-(1-q) law. Hence

\[
\begin{aligned}
f_P(1-q)-f_P(q)
&=\mathbb E[S(A_{S\cup C})-S(A_S)]\\
&=\mathbb E\,S(A_C|A_S)\\
&=L(1-2q)-\mathcal D_q(P),
\end{aligned}
\tag{4.1}
\]

where

\[
\begin{aligned}
\mathcal D_q(P)
&:=\mathbb E[|C|-S(A_C|A_S)]\\
&=\mathbb E D\!\left(
\rho_{A_CA_S}\,\middle\Vert\,
\frac{I_{A_C}}{2^{|C|}}\otimes\rho_{A_S}
\right)\ge0.
\end{aligned}
\tag{4.2}
\]

The relative entropy is finite on the relevant support; its displayed equality follows by expanding both logarithms and tracing out C.

Combining (3.9) and (4.1) gives the exact identity

\[
\boxed{
\mathcal J_q(P)
=\log D-L(1-2q)+\mathcal D_q(P).
}
\tag{4.3}
\]

Consequently the actual physical noise obeys

\[
\boxed{
\delta_p(P)\ge
\max\{0,\log D-L(1-8p/3)+\mathcal D_{4p/3}(P)\}.
}
\tag{4.4}
\]

The term inside the maximum is already nonnegative by (3.7)--(3.9); the maximum only allows replacement of \(\mathcal D_q\) by a certified lower estimate.

Dropping \(\mathcal D_q\) recovers the usual erasure-dimension screen. Keeping it preserves all input reduced-state entropies and is strictly stronger whenever a positive lower estimate on the conditional entropy deficits is available.

It does not close M: no uniform lower estimate on \(\mathcal D_q(P)\) sufficient for that compensation is proved.

## 5. Exactly what the postprocessing discards

Choose a Stinespring isometry \(Y:E^L\to ZH\) for the environment postprocessing in Theorem 3.1. Isometric invariance and the mutual-information chain rule give

\[
\boxed{
\delta_p(P)=\mathcal J_q(P)+\mathcal C_p(P),
\qquad
\mathcal C_p(P):=I(R:H|Z)\ge0.
}
\tag{5.1}
\]

The extra system H belongs to a mathematical dilation of the environment postprocessing; it is not a free operational resource.

Let \(\mathcal M_q\) be the erasure channel with Bob transmission probability 1-q. Its complement is \(\mathcal T_q\), and filling the erased Bob output with I/2 gives \(\mathcal N_p\). For every input tau,

\[
\mathcal C_p(\tau)
=I_c(\tau,\mathcal M_q^{\otimes L})
-I_c(\tau,\mathcal N_p^{\otimes L}).
\tag{5.2}
\]

For a correlated two-block input tau_12, write B_M,E_M and B_N,E_N for the two actual channel pairs. The general entropy identity

\[
I_c(12)-I_c(1)-I_c(2)
=-I(B_1:B_2)+I(E_1:E_2)
\tag{5.3}
\]

implies

\[
\begin{aligned}
\mathcal C_{12}-\mathcal C_1-\mathcal C_2
={}&-[I(B_{M,1}:B_{M,2})-I(B_{N,1}:B_{N,2})]\\
&-[I(E_{N,1}:E_{N,2})-I(E_{M,1}:E_{M,2})]\le0.
\end{aligned}
\tag{5.4}
\]

The sign follows because B_N is a local postprocessing of B_M, while E_M is a local postprocessing of E_N. Thus \(\mathcal C_p\) is subadditive, and its positive sharing
\(\mathcal C_1+\mathcal C_2-\mathcal C_{12}\) can increase the joint score.

### 5.1 A uniform linear obstruction to bounding this sharing alone

Let \(\pi_n=I_{A_n}/d_n\), embedded in the physical n-qubit singlet space, and put

\[
r_n=n-\log d_n\le2\log(n+1).
\tag{5.5}
\]

The final inequality follows from the Catalan lower bound
\(d_n\ge2^n/(n+1)^2\).

Relative entropy contracts from the physical maximally mixed state. For the actual Pauli environment, its diagonal is the fixed Pauli distribution, and therefore

\[
D(E_p(\pi_n)\Vert q_p^{\otimes n})
=nh_4(p)-S(E_p(\pi_n))\le r_n,
\tag{5.6}
\]

where \(h_4(p)=h_2(p)+p\log3\). Also \(S(B_p)\le n\), hence

\[
I_c(\pi_n,\mathcal N_p^{\otimes n})
\le n[1-h_4(p)]+r_n.
\tag{5.7}
\]

For the erasure channel, the reference maximally mixed output is uniform inside every subset flag. Flag probabilities are input-independent. Its output relative entropy is exactly its entropy deficit from that reference and is at most r_n. Consequently

\[
I_c(\pi_n,\mathcal M_q^{\otimes n})
\ge n(1-2q)-r_n.
\tag{5.8}
\]

Equations (5.2), (5.7), (5.8) yield

\[
\mathcal C_p(\pi_n)
\ge n[h_4(p)-8p/3]-2r_n.
\tag{5.9}
\]

For 0<=p<=1/4, concavity gives \(h_2(p)\ge2p\), so

\[
h_4(p)-8p/3
\ge p(\log3-2/3)>0\quad(p>0).
\tag{5.10}
\]

Take the pure joint input \(|\Phi_{d_n}\rangle\in A_n\otimes A_n\). Its complete reference is trivial, so \(\mathcal C_{12}=0\); both marginals are \(\pi_n\). Hence uniformly on \(I=[p_-,p_+]\Subset(0,1/4)\),

\[
\boxed{
\mathcal C_1+\mathcal C_2-\mathcal C_{12}
\ge
2np_-(\log3-2/3)-8\log(n+1).
}
\tag{5.11}
\]

The joint rank-one code satisfies every exact error-set condition. Its score is zero. Thus (5.11) is an obstruction to dropping local reoptimization, not a counterexample to M.

## 6. A growing-distance full-singlet class with exponentially weak random-copy certificate

This section shows that even retaining the exact random-subset functional (3.7) cannot force extensive leakage merely from rank, distance and full-singlet support.

### 6.1 A deliberately weak stabilizer existence bound

Let N be a multiple of 4 and N>=4096. Put

\[
K=N/4,\qquad d=\lfloor N/32\rfloor.
\tag{6.1}
\]

A random Clifford conjugate of a fixed [[N,K]] stabilizer has a normalizer label space of size \(2^{N+K}\). Clifford transitivity on nonidentity Paulis gives, for each fixed nonzero Pauli label x,

\[
\Pr\{x\text{ is in the normalizer}\}
=\frac{2^{N+K}-1}{4^N-1}
\le2^{K-N+1}.
\tag{6.2}
\]

The number of nonidentity Paulis of weight below d is at most

\[
\sum_{j=0}^{d-1}3^j\binom Nj
\le2^{Nh_4(1/32)}.
\tag{6.3}
\]

To justify the volume bound, assign total error probability 1/32 to the nonidentity symbols. Every string of weight at most N/32 has probability at least \(2^{-Nh_4(1/32)}\); their total probability is at most one.

Moreover,

\[
h_4(1/32)
\le\frac{\log(32e)+\log3}{32}
<\frac{17}{64}<\frac12.
\tag{6.4}
\]

Here \(h_2(x)\le x\log(e/x)\), \(\log e<3/2\), and \(\log3<2\). The expected number of nonzero normalizer Paulis of weight below d is therefore less than

\[
2^{1-N/4}<1.
\tag{6.5}
\]

Thus there exists an [[N,K]] stabilizer code with no nonidentity normalizer Pauli of weight below d. It detects every Pauli of weight below d and corrects every erasure set of size below d. No efficient construction or decoder is asserted.

### 6.2 Embedding in the actual joint singlet domain

Choose any isometry \(J:\mathbb C^2\to A_4\), the complete four-spin singlet space. Let \(P_{\rm out}\) be the outer projection and set

\[
P=J^{\otimes N}P_{\rm out}(J^\dagger)^{\otimes N}.
\tag{6.6}
\]

There are L=4N physical sites. Split the N inner blocks into two halves of N/2 blocks, so each physical half has n=2N sites. Each half is a tensor product of singlets and hence lies in the full n-site singlet sector. Therefore

\[
\operatorname{ran}P\subseteq A_n\otimes A_n,
\qquad \log\operatorname{rank}P=K=L/16.
\tag{6.7}
\]

A Pauli of physical weight w compresses through \(J^{\otimes N}\) to an arbitrary outer operator supported on at most w outer sites. Expanding in the outer Pauli basis proves that P exactly corrects every physical error set of weight at most

\[
k_{\rm phys}=\left\lfloor\frac{d-1}{2}\right\rfloor.
\tag{6.8}
\]

For N>=256, \(k_{\rm phys}\ge N/256\). For N>=4096 this is at least the program's \(k_n\), because \(k_n\le\sqrt{2N}/8\) and \(N/256\ge\sqrt{2N}/8\) when N>=2048.

Degeneracy is allowed; arbitrary low-weight physical errors need not preserve the inner singlet subspace.

### 6.3 Random copied subsets remain unauthorized with high probability

The complete A_4 space corrects erasure of one physical site: its compression of every single-site Pauli is zero, so the single-site reduced channel is a replacement channel on the logical input.

For a copied subset S drawn with site probability q, call an inner block bad if S contains at least two of its four sites. Its probability obeys

\[
b(q)=1-(1-q)^4-4q(1-q)^3\le6q^2.
\tag{6.9}
\]

The upper bound is the union bound over the six pairs. The number X of bad blocks is Bin(N,b(q)).

All good blocks expose at most one physical site, whose channel is replacement. The exposed regions in bad blocks are postprocessings of those outer logical sites. If X<d, outer erasure privacy implies that the entire copied region is independent of the logical reference:

\[
I(R:A_S)=0\quad\text{if }X<d.
\tag{6.10}
\]

This statement retains the entire encoded reference and all good-block outputs. It follows from replacement-channel identities on good blocks and the outer code's scalar compression of every operator supported on fewer than d bad blocks.

For \(q\le1/64\), \(b(q)\le3/2048\), while \(d/N\ge1/64\). Hoeffding gives

\[
\Pr(X\ge d)
\le\exp\!\left[-2N(29/2048)^2\right].
\tag{6.11}
\]

On the remaining patterns \(I(R:A_S)\le2K\). Therefore

\[
\boxed{
\mathcal J_q(P)
\le2K\exp\!\left[-2N(29/2048)^2\right],
\qquad
0\le p\le3/256.
}
\tag{6.12}
\]

This is uniform on every positive compact subinterval of that p range. The family has linear rank entropy, linear physical distance, and actual full-singlet support. It proves that the random-copy certificate can be exponentially small on the constrained code class.

It does **not** prove the actual depolarizing leakage is small: Theorem 3.1 is only a postprocessing, and \(\mathcal C_p(P)\) can hold the missing information.

### 6.4 Optional actual-noise refinement on a smaller interval

For \(0\le p\le1/4096\), the physical Pauli weight has Bin(4N,p) distribution. Since \(k_{\rm phys}\ge N/256\), bounded-distance recovery fails only on a set with probability at most

\[
\epsilon_N
\le\exp[-8N(3/4096)^2]
=\exp[-9N/2097152].
\tag{6.13}
\]

An exact recovery for the good error set gives entanglement fidelity at least \(1-\epsilon_N\). Let \(z_N=\sqrt{\epsilon_N}\). It suffices to take N a multiple of four satisfying
\[
N\ge\max\{4096,\lceil4194304\,\ln2/9\rceil\}
\]
to ensure \(z_N\le1/2\). Fuchs--van de Graaf and entropy continuity on the decoded D-dimensional output then give

\[
S(\widehat L)\ge K-z_NK-h_2(z_N),\qquad
S(R\widehat L)\le2z_NK+h_2(z_N).
\tag{6.14}
\]

Coherent-information data processing under Bob decoding then proves

\[
\boxed{
\delta_p(P)\le3Kz_N+2h_2(z_N).
}
\tag{6.15}
\]

Thus there are also actual small-noise positive-rate full-singlet growing-distance codes with exponentially small global leakage. They require the local-code branch of M; a universal positive lower bound proportional to log rank cannot hold on the entire code class.

This is a weak baseline/obstruction family, not an improved positivity threshold or tight capacity construction.

## 7. Input subcode labels: the precise A/B interface

Let \(P=\bigoplus_{j=1}^mP_j\) be an orthogonal input subcode partition, with
\(\lambda_j=\operatorname{rank}P_j/D\). Define the genuine cq output

\[
\omega_{JE}=\sum_j\lambda_j|j\rangle\langle j|\otimes
(\mathcal N_p^c)^{\otimes L}(\pi_{P_j}).
\tag{7.1}
\]

Theorem 3.1 and cq data processing give

\[
\chi(J:E)\ge\chi(J:Z),\qquad
H(J|E)\le H(J|Z).
\tag{7.2}
\]

For m>=2, if a measurement of the random-copy output Z predicts J with error at most \(0\le\epsilon\le1-1/m\), Fano's inequality and monotonicity of its right side on that interval prove

\[
\boxed{
H(J|E)\le h_2(\epsilon)+\epsilon\log(m-1).
}
\tag{7.3}
\]

For m=1 the conditional entropy is zero and no Fano expression is needed. If only a larger error upper bound is available, use the trivial bound \(H(J|E)\le\log m\), or use the actual decoder error in Fano's inequality.

This is usable in the local-code branch's partition compensation theorem, which also retains each conditional subcode's cross-half mutual information.

The random copied-subset label S itself is independent of the input and is **not** an orthogonal subcode label J. Equation (7.3) requires actual ability to infer J from the copied quantum subsystem, not simply knowledge of which sites were copied. Nor does environmental readability of J imply that the conditional input subcodes are products or have small cross-half mutual information.

No theorem constructing a suitable partition for every joint code is established.

## 8. What has and has not advanced the tight-bound bridge

The noncircular certificate

\[
\ell_p(P)=\mathcal J_{4p/3}(P)
\]

is fully physical, uniform in p, reference-preserving and explicitly evaluable at fixed block length. Its conditional-relative-entropy refinement can exploit actual input structure.

However, Section 6 proves a strict coverage limit: large rank, exact growing distance and singlet support do not force this certificate to be extensive. Section 5 identifies the discarded genuine-environment conditional information exactly, and shows that its sharing cannot be bounded by o(n) in isolation.

Consequently this branch does not prove
\(\log D-2\ell_p(P)-u_1-u_2\le r_I(n)\) for all joint codes. The remaining burden is either:

- a new genuine-environment spectral/information-spectrum certificate beyond random-copy leakage; or
- a legal low-correlation input subcode partition with readable labels; or
- a direct local-code reoptimization theorem for the codes on which these leakage certificates are weak.

All three must retain actual p weights, common-code constraints and complete references. There is no claimed all-code effective regularization modulus or final tight m/n formula.

## 9. A stronger antidegradable-flag certificate with retained input geometry

This section improves the crude random-replacement screen while still not closing M. The coarse capacity upper bound is known; the proof below makes its finite-input dependence explicit.

Put \(a=1-4p\) for p in [0,1/4], and write \(\mathcal A=\mathcal N_{1/4}\). Then

\[
\mathcal N_p=a\,\operatorname{id}+(1-a)\mathcal A.
\tag{9.1}
\]

### 9.1 Explicit antidegradability of the boundary channel

Define an isometry from one qubit to \(B_1B_2F\) by

\[
|0\rangle\longmapsto
\frac{2|000\rangle+|011\rangle+|101\rangle}{\sqrt6},
\qquad
|1\rangle\longmapsto
\frac{2|111\rangle+|010\rangle+|100\rangle}{\sqrt6}.
\tag{9.2}
\]

The images are orthonormal. Direct matrix-unit calculation gives each B_i marginal

\[
X\longmapsto\frac23X+\frac16\operatorname{Tr}(X)I
=\mathcal N_{1/4}(X).
\tag{9.3}
\]

Thus the complement of the B_1 channel contains an identical B_2 output. Tracing out F is an antidegrading map. Tensor powers of \(\mathcal A\) remain antidegradable.

For any antidegradable channel and a purified input, data processing gives \(I(R:B)\le I(R:E)\). Since

\[
2I_c=I(R:B)-I(R:E),
\]

its coherent information is nonpositive for every input.

### 9.2 Input-dependent bound

Give Bob the branch label in (9.1), obtaining a mathematical upper comparison channel

\[
\mathcal F_p(X)
=aX\otimes|0\rangle\langle0|
+(1-a)\mathcal A(X)\otimes|1\rangle\langle1|.
\tag{9.4}
\]

Discarding its Bob flag produces the actual \(\mathcal N_p\); no such flag is supplied to the actual protocol.

For L sites, let G be the identity positions, independently included with probability a, and let C be their complement. Because the branch probabilities are input-independent and both receiver and complementary outputs have orthogonal branch flags,

\[
I_c(\tau,\mathcal F_p^{\otimes L})
=\mathbb E_G\,I_c(\tau,\operatorname{id}_G\otimes\mathcal A_C).
\tag{9.5}
\]

For each fixed G, its Bob and environment outputs give

\[
\begin{aligned}
I_c(\tau,\operatorname{id}_G\otimes\mathcal A_C)
&=S(A_GB_C)-S(E_C)\\
&=S(A_G)+I_c(\tau_C,\mathcal A_C)-I(A_G:B_C)\\
&\le S(A_G).
\end{aligned}
\tag{9.6}
\]

Here \(\mathcal A_C\) is antidegradable even when \(\tau_C\) is mixed; \(A_G\) need not be independent of C. Bob output data processing and averaging yield

\[
\boxed{
I_c(\tau,\mathcal N_p^{\otimes L})
\le f_\tau(1-4p)
:=\mathbb E_{G\sim\operatorname{Ber}(1-4p)^L}S(A_G).
}
\tag{9.7}
\]

For a rank-D flat code,

\[
\boxed{
\delta_p(P)\ge
\bigl[\log D-f_P(1-4p)\bigr]_+
\ge
\bigl[\log D-L(1-4p)\bigr]_+.
}
\tag{9.8}
\]

The first inequality retains the actual code's subset-entropy geometry. The second is the familiar linear no-cloning screen. At p=1/4 it gives \(\delta\ge\log D\), \(t\le-\log D\), and pure local codes certify the zero-capacity endpoint.

A combined noncircular finite-input certificate is therefore

\[
\boxed{
\ell_p(P)=
\max\bigl\{
\mathcal J_{4p/3}(P),\,
\log D-f_P(1-4p),\,0
\bigr\}
\le\delta_p(P).
}
\tag{9.9}
\]

The input-dependent antidegradable certificate need not dominate the exact random-copy certificate for every P; its dimension-only consequence dominates the dimension-only random-copy consequence.

### 9.3 Exact missing terms and the remaining linear gap

Define for each flagged pattern

\[
\mathcal L_G
:=-I_c(\tau_C,\mathcal A_C)+I(A_G:B_C)\ge0.
\tag{9.10}
\]

Let
\(\mathcal L_{\rm flag}
=I_c(\tau,\mathcal F_p^{\otimes L})-I_c(\tau,\mathcal N_p^{\otimes L})\ge0\).
Equations (9.5)--(9.6) give the exact decomposition

\[
\boxed{
\delta_p(\tau)
=S(\tau)-f_\tau(1-4p)
+\mathbb E_G\mathcal L_G+\mathcal L_{\rm flag}.
}
\tag{9.11}
\]

There is no claim that the baseline \(S(\tau)-f_\tau\) is always nonnegative; only the full leakage and the last two terms are nonnegative.

For the constrained code scores the coarse consequence is

\[
T_n^{(k)}(p)-2b_n^{(k)}(p)
\le2n(1-4p)-2b_n^{(k)}(p).
\tag{9.12}
\]

Indeed \(I_c\le2n(1-4p)\) and \(I_c\le S\) imply
\(t=2I_c-S\le I_c\le2n(1-4p)\).
At fixed interior p, the right side of (9.12) can be linear. Therefore neither (9.8) nor (9.9), without a further local-reoptimization or structure theorem, establishes an effective summable error.
