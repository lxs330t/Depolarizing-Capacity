# R28 root: a normalized Gram certificate for a chosen sharp measurement

Status: exact finite-dimensional construction from the actual positive Gram operator, not an optimized measurement-success theorem or a G_n tail bound. This is the natural explicit feasible certificate inside Agent A's SDP. No literature-priority claim is made.

Let K:A->B have the fixed true complement representation

\[
K^c(H)=C^{1/2}(I_B\otimes H)C^{1/2},\qquad C\succ0,\quad\operatorname{Tr}_B C=I_A.
\tag{R28.G1}
\]

Let {D_j} be an orthogonal projective resolution of I_A; put P_j=I_B\otimes D_j and define

\[
\Delta_D(H)=\sum_jD_j H D_j,\qquad
C_D=\sum_jP_jCP_j.
\tag{R28.G2}
\]

C_D is strictly positive on B\otimes A. The quantity

\[
s_{\rm pin}(K,D)=\lambda_{\min}(C_D^{-1/2} C C_D^{-1/2})
\tag{R28.G3}
\]

is in (0,1]. It is the largest s for which C>=s C_D. The upper bound 1 follows by tracing that inequality, since Tr C=Tr C_D=dim A. Define

\[
X_j=s_{\rm pin}P_jCP_j.
\tag{R28.G4}
\]

These operators are positive, sum_j X_j=s_pin C_D<=C, and

\[
\operatorname{Tr}_B X_j
=s_{\rm pin}D_j(\operatorname{Tr}_B C)D_j
=s_{\rm pin}D_j.
\tag{R28.G5}
\]

Thus they give a feasible actual-bath measurement certificate in A28.15:

\[
\boxed{s_D(K)\ge s_{\rm pin}(K,D)>0.}
\tag{R28.G6}
\]

The actual bath effects are E_j=C^{-1/2}X_jC^{-1/2}; their sum is <=I, and the complementary failure effect makes a POVM. Retain the residual bath and use the efficient square-root implementation. Its induced input effects are exactly s_pin D_j and (1-s_pin)I. Equivalently, in the Choi convention compatible with (R28.G1), the successful total Bob subchannel is s_pin K\circ\Delta_D. If a conventional Choi input transpose is used, transpose the input projectors consistently; the positive-operator and adjoint statements above do not change.

For a two-outcome PVM, write the block decomposition

\[
C=\begin{pmatrix}A&X\\X^\dagger&B\end{pmatrix},\qquad
C_D=\begin{pmatrix}A&0\\0&B\end{pmatrix}.
\tag{R28.G7}
\]

On the two projective support blocks A and B are strictly positive. Whitening gives

\[
C_D^{-1/2}CC_D^{-1/2}
=\begin{pmatrix}I&T\\T^\dagger&I\end{pmatrix},\qquad
T=A^{-1/2}XB^{-1/2}.
\tag{R28.G8}
\]

Its eigenvalues are 1 plus/minus the singular values of T, with additional 1's if the two blocks have unequal dimensions. Strict positivity implies ||T||_infty<1, and hence

\[
\boxed{s_{\rm pin}=1-\|A^{-1/2}XB^{-1/2}\|_\infty.}
\tag{R28.G9}
\]

This is exact for the specified successful channel K\circ\Delta_D. Other successful channels compatible with the same measurement can yield larger s_D. Thus (R28.G9) is not the general optimum of Agent A's SDP.

Combining with the independently proved A28.11--13, a one-sided actual implementation yields

\[
B_{\mathcal W}(\tau)\ge2s_{\rm pin}d_{\mathcal M}(\tau),
\tag{R28.G10}
\]

where M_j=D_j and d_M is the actual input mutual-information loss. If this implementation has independently verified physical support k, the same-cut external payment also gives

\[
2s_{\rm pin}d_{\mathcal M}
+\overline\delta_1^{\rm br}+\mathcal W_{12}
\le\delta_1+\widehat C_k.
\tag{R28.G11}
\]

**Physical support is an additional constraint.** Even if the target logical PVM can be written from a local physical operator, the full-block effects C^{-1/2}X_jC^{-1/2} above need not be supported on that physical bath subset. To obtain a k-site certificate, perform the construction for the actual k-site physical channel and compress its induced effects through V_n, or solve A28.20. No support claim follows from the Gram formula alone.

**What this makes testable.** The relevant analytic quantity is a normalized off-diagonal block of the REAL weighted Gram operator across a chosen measurement, together with that measurement's correlation destruction and its physical realization cost. A bare minimum eigenvalue of C, its dimension, or the existence of a global rank-one measurement does not substitute for these joint conditions. We have not proved a uniform bound on this normalized block for the measurements needed by every profitable input.
