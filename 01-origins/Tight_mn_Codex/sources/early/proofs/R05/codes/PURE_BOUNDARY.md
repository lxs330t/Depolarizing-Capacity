# Uniform exclusion of all sufficiently near-pure two-input states

All logarithms have base two. This is an analytic theorem about the genuine channel
\(K_4\otimes K_4\), with independently flagged branches. It is not a proof that its
one-shot coherent information is zero for every input.

Let
\[
 p_0=22285/50625,\quad p_1=24960/50625,\quad p_2=3380/50625,
 \qquad s=121/160.
\]
Write \(\tau\) for an arbitrary density matrix on two logical qubits \(AC\), and
\(\varepsilon=1-\lambda_{\max}(\tau)\). Then
\[
 \boxed{I_c(\tau,K_4^{\otimes2})\le C\varepsilon-\mu S(\tau),}
 \quad C={803748638\over102515625},\quad
 \mu={89567296\over2562890625}.                       \tag{1}
\]
Consequently, for every non-pure input with \(0<\varepsilon\le2^{-225}\),
\[
 I_c(\tau,K_4^{\otimes2})
 \le-\left(\mu-{C\over225}\right)S(\tau)
 =-{2357026\over23066015625}S(\tau)<0.                \tag{2}
\]
This covers every pure-state direction and every rank of the added perturbation.
The radius is very small; its purpose is a rigorous treatment of the entropy
singularity at the entire pure boundary, not a practically strong bulk estimate.

## 1. A memory-safe filtering lemma

Let \(\rho\) be any finite-dimensional density matrix, and let positive definite
operators \(G_i\) satisfy \(\sum_iG_i=I\). Put
\[
 u_i=\operatorname{Tr}G_i\rho,\qquad
 \rho_i={\sqrt{G_i}\rho\sqrt{G_i}\over u_i},\qquad
 g_i=\lambda_{\min}(G_i).
\]
Then
\[
 \boxed{\sum_i u_iS(\rho_i)\ge\left(\sum_i g_i\right)S(\rho).}       \tag{3}
\]
Proof: purify \(\rho\) with a reference \(R\). After filtering on the input side,
the reference entropy in branch \(i\) is \(S(\rho_i)\). Apply to that branch the
binary filter with successful Kraus operator
\(\sqrt{g_i}G_i^{-1/2}\), which is a contraction because \(G_i\ge g_iI\).
Its success probability is \(g_i/u_i\) and its successful normalized state is
exactly the original purification. Concavity of the reference entropy under
this local measurement gives
\[
 S(\rho_i)\ge{g_i\over u_i}S(\rho)
            +\left(1-{g_i\over u_i}\right)S(\rho_{R,i,\mathrm{fail}})
 \ge{g_i\over u_i}S(\rho).
\]
Multiply by \(u_i\) and sum. The reference can include arbitrary quantum memory;
no qubit concurrence formula was used.

## 2. Entanglement-breaking branch contribution

The normalized trine measurement \(L_1\) has effects
\[
 F_i={I+s\mathbf n_i\cdot\boldsymbol\sigma\over3},\qquad
 \lambda_{\min}(F_i)={1-s\over3}={13\over160}.
\]
Its genuine complement retains the post-filter input, together with outcome
\(i\). Hence \(L_1\otimes L_1\) has coherent information
\[
 I_c(\tau,L_1\otimes L_1)
 =-\sum_{i,j}u_{ij}S\left({(\sqrt{F_i}\otimes\sqrt{F_j})\tau
                         (\sqrt{F_i}\otimes\sqrt{F_j})\over u_{ij}}\right)
 \le-(1-s)^2 S(\tau),                                      \tag{4}
\]
by (3). For \(L_1\otimes L_2\), the receiver gets only the trine label and the
environment retains the complete filtered two-qubit input. Therefore
\[
 I_c(\tau,L_1\otimes L_2)\le-(1-s)S(\tau),\qquad
 I_c(\tau,L_2\otimes L_1)\le-(1-s)S(\tau),\qquad
 I_c(\tau,L_2\otimes L_2)=-S(\tau).                         \tag{5}
\]
Their weighted sum is at most
\[
 -[p_1^2(1-s)^2+2p_1p_2(1-s)+p_2^2]S(\tau)
 =-\mu S(\tau).                                            \tag{6}
\]

## 3. The remaining branch contributions

For every channel \(M\) and an eigenensemble
\(\tau=\sum_j\lambda_j\psi_j\) of pure states, purity of the Stinespring output
implies \(I_c(\psi_j,M)=0\), and thus
\[
 I_c(\tau,M)=\chi(\{\lambda_j,M(\psi_j)\})
            -\chi(\{\lambda_j,M^c(\psi_j)\})
 \le\chi(\{\lambda_j,M(\psi_j)\}).                          \tag{7}
\]
Take \(\lambda_0=1-\varepsilon\). If \(M(\rho)\ge2^{-k}I\) for all input states,
then Donald's identity for relative entropy, with reference \(M(\psi_0)\), gives
\[
 \chi_B\le\sum_{j>0}\lambda_j D(M(\psi_j)\Vert M(\psi_0))
 \le k\sum_{j>0}\lambda_j=k\varepsilon,                     \tag{8}
\]
since \(S(M(\psi_j))\ge0\) and \(-\log_2M(\psi_0)\le kI\).

For the Pauli branch \(L_0\), its smallest Pauli weight is \(96/22285\), so
\[
 L_0\succeq_{\rm CP}\alpha\mathcal R,
 \qquad\alpha={384\over22285},\quad
 \mathcal R(X)=\operatorname{Tr}(X)I/2.                     \tag{9}
\]
Consequently
\[
 (L_0\otimes L_0)(\rho)\ge{\alpha^2\over4}I_4
 ={36864\over496621225}I_4>2^{-14}I_4.                     \tag{10}
\]
For \(L_0\otimes L_1\), each of the three receiver blocks is
\(u_iL_0(\rho_{A|i})\), and \(u_i\ge13/160\). Hence every block is at least
\[
 {\alpha\over2}{13\over160}I_2={78\over111425}I_2>2^{-11}I_2.       \tag{11}
\]
The same holds after interchanging the two inputs. Finally, the largest Bloch
multiplier of \(L_0\) is \(20933/22285\), so
\[
 (L_0\otimes L_2)(\rho)=L_0(\rho_A)
 \ge{676\over22285}I_2>2^{-6}I_2,                          \tag{12}
\]
and similarly for \(L_2\otimes L_0\). Equations (7)--(12) give a total contribution
at most
\[
 [14p_0^2+22p_0p_1+12p_0p_2]\varepsilon=C\varepsilon.       \tag{13}
\]
Combining (6) and (13) proves (1).

For \(\varepsilon\le2^{-225}\), write the spectrum as
\((1-\varepsilon,\varepsilon r_1,\varepsilon r_2,\varepsilon r_3)\). Then
\[
 S(\tau)=h_2(\varepsilon)+\varepsilon H(r)
 \ge\varepsilon\log_2(1/\varepsilon)\ge225\varepsilon.
\]
Substitution into (1) proves (2). Every rational comparison above, including
\(C<225\mu\), is checked without floating arithmetic by
`certify_pure_boundary.py`.
