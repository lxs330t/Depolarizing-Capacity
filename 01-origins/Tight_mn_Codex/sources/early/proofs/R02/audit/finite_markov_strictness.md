# Exact finite-block flag leakage and a weak quantitative separation

This is a structural result, independently reconstructed for the current research round. It gives no new capacity upper bound. It applies to **any exact-degradable receiver extension**, not just the two-angle F=2 construction. All entropy logarithms are base two; trace distance means one half of the trace norm.

## Theorem 1: finite zero leakage forces a pure input

Let 0<q≤1/4 and N=D_q^{⊗n}, with n finite. Let H:A^n→B^nF be any exact-degradable channel satisfying Tr_F H=N. For any state rho on A^n, choose its purification R and define

\[
Z(\rho)=I(R:F|B^n)_{(\mathrm{id}_R\otimes H)(\psi_\rho)}.
\]

Then

\[
\boxed{Z(\rho)=0\quad\Longleftrightarrow\quad\operatorname{rank}\rho=1.}
\]

Here H may itself be an n-use extension. In particular the theorem applies to an n-fold tensor power of any single-use exact-degradable parent.

### Proof

The pure-input direction is immediate because R is trivial. Conversely let C=supp rho, k=dim C, and V:C→A^n the code-support isometry. Write N_C=N∘Ad_V and H_C=H∘Ad_V. The latter is degradable because restricting the input does not change the output degrading map.

If Z=0, equality in strong subadditivity gives a CPTP recovery map R_B:B^n→B^nF such that

\[
(\mathrm{id}_R\otimes R_B N_C)(\psi_{\rho|C})
=(\mathrm{id}_R\otimes H_C)(\psi_{\rho|C}).
\]

The state rho|C is positive definite. Its purification has nonzero Schmidt coefficients in every direction of C. Comparing every reference matrix entry therefore gives the channel identity

\[
H_C=R_B\circ N_C.
\tag{1}
\]

The following complementary-channel step is essential; it is **not** a claim that arbitrary receiver postprocessing preserves degradability. Choose a Stinespring isometry U_N:C→B^nE_N of N_C and a Stinespring isometry U_R:B^n→(B^nF)G of R_B. Their composition is a Stinespring isometry of H_C. The corresponding complement \(\widetilde H_C^c:C\to GE_N\) obeys

\[
\operatorname{Tr}_G\widetilde H_C^c=N_C^c.
\tag{2}
\]

Since H_C is degradable, its minimal complement can be obtained from H_C by a CPTP map. Every other complement, including the composed one, is an isometric embedding of that minimal complement; hence there is a CPTP map D_H with \(\widetilde H_C^c=D_H H_C\). Equations (1) and (2) give

\[
N_C^c=\operatorname{Tr}_G D_H R_B N_C,
\]

so N_C is degradable.

Put d=2^n. The Choi operator J_N is positive definite because all four single-qubit Pauli probabilities are positive. Its compression

\[
J_{N_C}=(V^T\otimes I_B)J_N(\overline V\otimes I_B)
\]

is positive definite on C⊗B and has rank kd. Thus the minimal complementary environment of N_C has dimension kd. Also every pure input has strictly positive Bob output. One direct lower bound is obtained from

\[
D_q=(1-t)\,\mathrm{id}+t\,\mathrm{Dep},\qquad t=4q/3\in(0,1),
\]

whose n-fold tensor product contains t^n Dep^{⊗n}. Consequently N_C(|v><v|)≥t^n I_B/d.

Now use the following elementary rank lemma. If a channel M:C→B is degradable and some pure input has full-rank output on B, then its minimal environment dimension is at most d_B. Indeed that pure input has complementary output of rank d_B; let P be its support. If D is a degrading map and beta_B>0 is the corresponding Bob output, then D(beta_B) is supported in P. Every positive tau_B is bounded above by a scalar multiple of beta_B, so D(tau_B) is also supported in P. Thus all complementary outputs of M are supported in P, and its Stinespring environment can be compressed to at most d_B dimensions.

Apply the lemma to N_C. It gives kd≤d, hence k=1. This proves the theorem. ∎

Both the parent and entropy agents independently checked the channel-recovery, complementary-isometry and rank steps. The proof uses the exact-recovery characterization of zero conditional mutual information, e.g. Fawzi–Renner, arXiv:1410.0664v3, equations (1), (3), and their zero-error limit; it is also the standard Petz/quantum-Markov equality condition.

## Consequence: finite exact zeros differ from the asymptotic zero axis

For the exact F=2 parent, every finite-block point (A_n/n,Z_n/n) on Z=0 is the pure-input point (u,0). Yet reliable positive-rate quantum codes yield Z_n/n→0 with A_n/n→u-r<u. Thus the closure contains a nontrivial zero interval even though no mixed finite-block input has exactly zero leakage.

One must not replace the condition Z_n=o(n) by Z_n=0 at each finite n, or use a finite-block compactness argument without a uniform quantitative estimate. The following explicit estimate illustrates how weak finite-block strictness may be.

## Theorem 2: an explicit finite-block positive bound

Keep the hypotheses above and suppose k=rank rho≥2. Let lambda be the smallest nonzero eigenvalue of rho, d=2^n, t=4q/3, and define

\[
L=\frac{t^{2n}(1-1/k)}{d+t^n}.
\]

Then the following deliberately conservative bound holds:

\[
\boxed{
Z(\rho)\ge\frac{\lambda^2 L^4}{(1+\sqrt2)^4\ln2}>0.
}
\tag{3}
\]

### Proof

First, every CPTP candidate degrader D:B→E_N for the minimal complement of N_C has half-diamond error at least L. To see this, choose any pure input |v> and let P be the d-dimensional support of N_C^c(|v><v|); put Q=I-P. Write s=t^n/d and epsilon=(1/2)||N_C^c-D N_C||_diamond. Since beta=N_C(|v><v|)≥sI and N_C(I_C/k)≤I, complete positivity gives

\[
\operatorname{Tr}Q D N_C(I_C/k)
\le s^{-1}\operatorname{Tr}Q D(\beta)\le\varepsilon/s.
\tag{4}
\]

The complement of I_C/k has the same nonzero spectrum as the normalized Choi state J_{N_C}/k. The bound J_{N_C}≥t^n I_{CB}/d implies

\[
N_C^c(I_C/k)\ge\frac{t^n}{kd}I_{E_N}.
\]

Since rank Q=kd-d, the true Q-mass is at least t^n(1-1/k). Comparison with (4), using the error at I_C/k, gives

\[
t^n(1-1/k)\le\varepsilon(1+1/s),
\qquad \varepsilon\ge L.
\tag{5}
\]

Second, the recovery theorem gives a CPTP map R_B with recovered-state trace distance at most delta≤sqrt(ln2 Z). Converting the full-Schmidt-rank rho-weighted Choi state to the normalized Choi state and then to diamond norm gives

\[
x:=\tfrac12\|H_C-R_B N_C\|_\diamond
\le\delta/\lambda\le\sqrt{\ln2\,Z}/\lambda.
\tag{6}
\]

For clarity, if J_omega denotes the channel difference applied to the canonical purification of rho, then the normalized maximally entangled Choi difference is obtained by conjugating J_omega with rho_R^{-1/2}/sqrt(k). Its trace norm is at most ||J_omega||_1/(k lambda). The standard channel bound ||Delta||_diamond≤k||(id⊗Delta)(Phi_k)||_1 then gives (6).

Kretschmann–Schlingemann–Werner continuity permits common-environment Stinespring dilations of H_C and R_B N_C with operator-norm distance at most sqrt(2x). Thus their corresponding complements have half-diamond distance at most sqrt(2x). A complementary marginal of the latter is N_C^c. The former is simulated from H_C by its degrader. Replacing H_C by R_B N_C costs at most x more, and complementary postprocessing is contractive. Therefore there exists a CPTP map D:B→E_N with

\[
\tfrac12\|N_C^c-D N_C\|_\diamond\le x+\sqrt{2x}.
\tag{7}
\]

Minimal-complement embeddings can be padded to the common environment; the channel extracting E_N from the composed dilation extends to a CPTP map on that environment. No equality of the two minimal environment dimensions is assumed.

Combining (5) and (7), and noting 0<L<1, gives x≥[L/(1+sqrt2)]^2. For x≤1 this follows from x+sqrt(2x)≤(1+sqrt2)sqrt(x); for x>1 the same lower bound is immediate. Substituting (6) proves (3). ∎

Primary quantitative ingredients: Fawzi–Renner, *Quantum conditional mutual information and approximate Markov chains*, arXiv:1410.0664v3, equations (3) and (6), <https://arxiv.org/html/1410.0664v3>; Kretschmann–Schlingemann–Werner, *The Information-Disturbance Tradeoff and the Continuity of Stinespring's Representation*, arXiv:quant-ph/0605009, Theorem 1, <https://arxiv.org/html/quant-ph/0605009v1>.

The bound decays exponentially with n even before accounting for a small lambda. It does not imply any positive lower bound on Z/n for reliable codes and does not improve the capacity interval. Its purpose is to make the finite/asymptotic distinction explicit and quantitatively reviewable. Both the root and entropy agents independently checked the half-norm conventions, environment embedding, weighted-Choi factor, and constants in Theorem 2.

## Extension of Theorem 1 beyond physically degradable parents

The entropy agent proposed the following strengthening, which was independently checked in this audit. Exact finite-block zero leakage still forces a pure input if the extension H only satisfies

\[
I_c(\omega,H)\ge0\qquad\text{for every input }\omega.
\tag{8}
\]

This includes complete-relative-entropy receiver-less-noisy parents H≽H^c, and parents whose complement has zero quantum capacity. It does not include an arbitrary approximately degradable extension without further justification.

Indeed Z(rho)=0 still gives H_C=R_B N_C, while the extension identity gives N_C=Tr_F H_C. Receiver data processing in the two directions implies

\[
I_c(\omega,H_C)=I_c(\omega,N_C)\quad\text{for every state on }C.
\tag{9}
\]

If k=dim C≥2, choose a pure |v> in C and set omega_epsilon=(1-epsilon)|v><v|+epsilon I_C/k. Bob's pure-input output beta_0=N_C(|v><v|) is positive definite, so its entropy changes by O(epsilon). Let eta_0=N_C^c(|v><v|), eta_1=N_C^c(I_C/k), and Q the kernel projection of eta_0. The minimal environment has dimension kd, eta_0 has rank d, and eta_1 is positive definite. Thus

\[
c=\operatorname{Tr}(Q\eta_1)>0.
\]

Elementary finite-dimensional spectral perturbation gives

\[
S((1-\varepsilon)\eta_0+\varepsilon\eta_1)
=S(\eta_0)+c\varepsilon\log_2(1/\varepsilon)+O(\varepsilon).
\tag{10}
\]

To see the coefficient explicitly, the eigenvalues emerging from the kernel are epsilon times the positive eigenvalues of Q eta_1 Q, up to O(epsilon^2); their sum is c epsilon+O(epsilon^2). The initially positive eigenvalues contribute only O(epsilon) entropy change. The zero-order Bob and environment entropies agree because the input is pure. Hence

\[
I_c(\omega_\varepsilon,N_C)
=-c\varepsilon\log_2(1/\varepsilon)+O(\varepsilon)<0
\]

for sufficiently small positive epsilon. This contradicts (8) and (9). Therefore k=1 as before.

The constants implicit in O(epsilon) are for fixed n and fixed support C. This argument is an exact finite-block obstruction, not a dimension-uniform asymptotic estimate. The quantitative bound in Theorem 2 continues to require the stronger hypothesis of a physical degrading map.
