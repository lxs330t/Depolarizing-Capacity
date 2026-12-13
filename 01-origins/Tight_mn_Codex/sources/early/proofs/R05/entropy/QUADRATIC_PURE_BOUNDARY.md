# A stronger uniform pure-boundary exclusion for the genuine two-use channel

This note upgrades the independent inverse-filter certificate in
`../codes/PURE_BOUNDARY.md` by applying the now-proved global quantum-
memory filtering theorem. All logarithms are base two. The original
inverse-filter proof is retained as an independent baseline.

Let \(\tau\) be any state on the two logical qubit inputs of
\(K_4\otimes K_4\), of arbitrary rank and coherence. Put
\(\varepsilon=1-\lambda_{\max}(\tau)\). Then

\[
 \boxed{I_c(\tau,K_4^{\otimes2})
       \le C\varepsilon-\mu S(\tau),\qquad
 C={803748638\over102515625},\quad
 \mu={316519885201\over4100625000000}.}                       \tag{1}
\]

Consequently, uniformly over the entire pure boundary,

\[
 \boxed{0<\varepsilon\le2^{-102}
 \quad\Longrightarrow\quad
 I_c(\tau,K_4^{\otimes2})
 \le-{67541385251\over209131875000000}S(\tau)<0.}             \tag{2}
\]

This proves neither that \(C^{(2)}(K_4)=0\) nor that an input outside
the stated neighbourhood has positive coherent information.

## 1. The four measurement/erasure branches

The input-independent branch probabilities are

\[
 p_0={22285\over50625},\qquad p_1={24960\over50625},\qquad
 p_2={3380\over50625},\qquad s={121\over160}.
\]

Let \(L_0\) be the normalised Pauli channel, \(L_1\) the unsharp trine
measurement, and \(L_2\) the constant receiver channel. The four
branches using only \(L_1\) and \(L_2\) have a classical receiver;
their true complementary channels retain the efficiently filtered
input and its classical outcome. Hence, with
\(\kappa=1-s^2=10959/25600\), the global memory theorem gives

\[
\begin{split}
 I_c(\tau,L_1\otimes L_1)&\le-\kappa^2 S(\tau),\\
 I_c(\tau,L_1\otimes L_2)&\le-\kappa S(\tau),\\
 I_c(\tau,L_2\otimes L_1)&\le-\kappa S(\tau),\\
 I_c(\tau,L_2\otimes L_2)&=-S(\tau).                         \tag{3}
\end{split}
\]

The first inequality applies the exact filtering theorem successively
to the two local trines, regarding the other logical qubit as quantum
memory at each step. This is precisely the passage that was not
justified by the earlier qubit-only concurrence proof. Their weighted
contribution is bounded by

\[
 -[p_1^2\kappa^2+2p_1p_2\kappa+p_2^2]S(\tau)
 =-(p_1\kappa+p_2)^2S(\tau)=-\mu S(\tau).                   \tag{4}
\]

## 2. A uniform linear bound for all other branches

Take an eigenensemble \(\tau=\sum_j\lambda_j\psi_j\) of pure states,
with \(\lambda_0=1-\varepsilon\). For any channel \(M\), pure-input
receiver and environment entropies agree, so

\[
 I_c(\tau,M)=\chi(\{\lambda_j,M\psi_j\})
                  -\chi(\{\lambda_j,M^c\psi_j\})\le\chi_B.  \tag{5}
\]

If every receiver output is at least \(2^{-k}I\), Donald's identity
with reference \(M\psi_0\) gives

\[
\begin{split}
 \chi_B&\le\sum_{j>0}\lambda_jD(M\psi_j\Vert M\psi_0)\\
 &\le\sum_{j>0}k\lambda_j=k\varepsilon.                     \tag{6}
\end{split}
\]

The relative-entropy bound uses \(S(M\psi_j)\ge0\) and
\(-\log_2M\psi_0\le kI\), without any trace-distance entropy
continuity estimate.

The Pauli weights of \(L_0\) are \((21029,580,96,580)/22285\).
Writing \(\mathcal R(\rho)=\operatorname{Tr}(\rho)I/2\), they imply
\(L_0\succeq_{\rm CP}\alpha\mathcal R\), where
\(\alpha=384/22285\). Thus

\[
 (L_0\otimes L_0)(\rho)\ge{\alpha^2\over4}I_4
   ={36864\over496621225}I_4>2^{-14}I_4.                    \tag{7}
\]

For the trine, every outcome probability is at least
\((1-s)/3=13/160\), even on an arbitrary correlated input. Each
receiver block of \(L_0\otimes L_1\) is therefore bounded by

\[
 {\alpha\over2}{13\over160}I_2
 ={78\over111425}I_2>2^{-11}I_2,                            \tag{8}
\]

and the same bound holds with the inputs interchanged. For
\(L_0\otimes L_2\), the output is \(L_0(\tau_A)\). Its largest Bloch
multiplier is \(20933/22285\), giving

\[
 L_0(\tau_A)\ge{676\over22285}I_2>2^{-6}I_2.                 \tag{9}
\]

The same holds for \(L_2\otimes L_0\). Applying (6) to these five
branches and their probabilities yields the total upper bound

\[
 [14p_0^2+2(11)p_0p_1+2(6)p_0p_2]\varepsilon
 =C\varepsilon.                                             \tag{10}
\]

Equations (4) and (10) prove (1). They use the same input \(\tau\)
in all nine branches and the actual complementary channels.

## 3. The exact near-pure radius

For \(\varepsilon>0\), the input spectrum has the form
\((1-\varepsilon,\varepsilon r_1,\varepsilon r_2,
\varepsilon r_3)\), where the nonzero \(r_j\) sum to one. Thus

\[
 S(\tau)=h_2(\varepsilon)+\varepsilon H(r)
 \ge\varepsilon\log_2(1/\varepsilon).
\]

For \(\varepsilon\le2^{-102}\), this gives
\(\varepsilon\le S(\tau)/102\). The exact comparisons are

\[
 101\mu<C<102\mu,\qquad
 \mu-{C\over102}={67541385251\over209131875000000}>0.
\]

Substituting in (1) proves (2). The strict gap applies to every mixed
state in the stated neighbourhood, including perturbations of any
pure entangled state and every possible perturbation rank. Pure inputs
have coherent information exactly zero.

Run `python research_round5/entropy/certify_quadratic_pure_boundary.py`
for an independent standard-library rational verification of every
comparison and constant in (3)--(10). It writes
`quadratic_pure_boundary_certificate.json`. Its assertions contain no
floating-point arithmetic.
