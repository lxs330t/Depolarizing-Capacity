# All three Pauli dephasing losses still lack uniform linear coercivity

Status: proved by a pure three-qubit family. This answers the proposed strengthening of the two-basis GHZ obstruction. It does not disprove qualitative zero-loss rigidity or a nonlinear modulus, nor claim this family is realized by a particular physical fusion hybrid.

Let u=(2,3,6)/7 be a unit Bloch vector and let |u>,|-u> be its two orthogonal eigenstates. For 0<p<1 define the PURE state

\[
|\psi_p\rangle_{RMA}
=\sqrt{1-p}\,|00\rangle_{RM}|u\rangle_A
 +\sqrt p\,|11\rangle_{RM}|-u\rangle_A.                    \tag{1}
\]

All three one-qubit marginals have nonzero spectrum (1-p,p), and the state is pure. Hence

\[
I_0:=I(R:A|M)=h_2(p).                                      \tag{2}
\]

For j in {x,y,z}, let X_j be the outcome of the sharp Pauli-j measurement on A and define its conditional-information loss

\[
C_j=I(R:A|M)-I(R:X_j|M)\ge0.                               \tag{3}
\]

Every postmeasurement state of RM is pure because the measurement is rank one. Therefore S(M)^x=S(R)^x. Entropy chain rules, together with purity S(RM)=S(A), yield

\[
\begin{aligned}
I(R:X_j|M)&=S(A)-S(M)+\sum_xp_xS(M)^x,\\
C_j&=S(R)-\sum_xp_xS(R)^x
=\boxed{I(R:X_j)},                                        \tag{4}
\end{aligned}
\]

where the final mutual information is UNCONDITIONED. This identity holds for any pure RMA state and any rank-one measurement on A.

Tracing out M in (1) removes the interference between the two orthogonal M labels. Thus R:X_j is the ordinary binary cq ensemble with prior (1-p,p) and output laws

\[
P_j=(q_j,1-q_j),\qquad Q_j=(1-q_j,q_j),\qquad
q_j=\frac{1+u_j}{2}\in\left\{\frac9{14},\frac57,\frac{13}{14}\right\}.
\]

All probabilities are strictly positive. Let P_{j,p}=(1-p)P_j+pQ_j. Donald's identity gives exactly

\[
C_j=(1-p)D(P_j\|P_{j,p})+pD(Q_j\|P_{j,p})
=pD(Q_j\|P_j)-D(P_{j,p}\|P_j)
\le pD(Q_j\|P_j).                                        \tag{5}
\]

The constants are explicit:

\[
\begin{aligned}
D_x&=\frac27\log_2\frac95,\\
D_y&=\frac37\log_2\frac52,\\
D_z&=\frac67\log_2 13.
\end{aligned}
\]

Using 9/5<2, 5/2<4 and 13<16 gives D_x+D_y+D_z<32/7. Since h_2(p)>=p log_2(1/p),

\[
\boxed{
\frac{C_x+C_y+C_z}{I_0}
\le\frac{D_x+D_y+D_z}{\log_2(1/p)}
<\frac{32}{7\log_2(1/p)}\longrightarrow0.
}                                                         \tag{6}
\]

For any proposed kappa>0, choose integer k>32/(7 kappa) and p=2^{-k}; then sum_j C_j<kappa I_0. Thus

\[
\boxed{\text{No positive universal }\kappa\text{ satisfies }
 C_x+C_y+C_z\ge\kappa I(R:A|M).}                            \tag{7}
\]

The same conclusion holds for any fixed positive weights r_j: replace D_x+D_y+D_z by sum_j r_j D_j. In particular, adding the missing Y branch removes the exact two-basis GHZ zero-loss example, but does not supply linear stability near a rare prior.

## Meaning for cubic interpolation stability

The established nonlinear theorem J_j>=kappa_0 t^2(1-t^2) C_j^3 remains valid. Equation (6) shows that combining this with an assumed LINEAR lower bound on sum C_j in terms of the input entropy is invalid, even though all Pauli measurements together are informationally complete. Informational completeness is an injectivity statement; it does not provide an entropy-relative lower bound uniform near the boundary.

This family is exactly the regime in which a proof must preserve optimized marginal slack, use a boundary-adapted modulus, or exploit restrictions satisfied by actual noisy-singlet hybrids. It does not rule out a nonlinear complete conditional tensorization theorem. Such a theorem would need an explicit modulus and a compatibility proof; none is asserted here.

## A positive nonlinear rigidity theorem for PURE RMA

The linear obstruction does not remove all control. Suppose A is a qubit, R,M have arbitrary finite dimensions, and omega_RMA is pure. Put C_tot=sum_j C_j and I_0=I(R:A|M)=I(R:A). Define

\[
f(\varepsilon)=2\varepsilon+(1+\varepsilon)
h_2\!\left(\frac{\varepsilon}{1+\varepsilon}\right),\quad 0\le\varepsilon\le1.
\]

This function is continuous and strictly increasing because f'(epsilon)=2+log_2[(1+epsilon)/epsilon]>0. Let f^{-1} denote its inverse on its range. Then

\[
\boxed{C_{\rm tot}\ge\frac{2}{3\ln2}
\bigl[f^{-1}(I_0)\bigr]^2.}                               \tag{8}
\]

In particular C_x=C_y=C_z=0 implies I_0=0. Neither the constant nor the modulus in (8) is claimed optimal.

Proof. Set delta=omega_RA-omega_R tensor omega_A and expand on the Pauli basis:

\[
\delta=\frac12\sum_{j=x,y,z}K_j\otimes\sigma_j,\qquad
K_j=\operatorname{Tr}_A[(I_R\otimes\sigma_j)\omega_{RA}]
  -\operatorname{Tr}(\sigma_j\omega_A)\omega_R.
\]

The identity coefficient vanishes since delta has zero R marginal. After measuring Pauli j, the difference between omega_RXj and its product of marginals is block diagonal with blocks K_j/2,-K_j/2. Thus its trace norm is ||K_j||_1. By quantum Pinsker in bits and the pure-state identity (4),

\[
C_j=I(R:X_j)\ge\frac{\|K_j\|_1^2}{2\ln2}.
\]

The triangle inequality, ||sigma_j||_1=2, and Cauchy--Schwarz give

\[
\varepsilon:=\frac12\|\delta\|_1
\le\frac12\sum_j\|K_j\|_1
\le\sqrt{\frac{3\ln2}{2}C_{\rm tot}}.                       \tag{9}
\]

Compare omega_RA to sigma_RA=omega_R tensor omega_A. They have the same A marginal, and S(A|R)_sigma=S(A)_omega. Winter's conditional entropy continuity bound, arXiv:1507.07775v6, Lemma 2, uses only the dimension of A, not that of R, and yields

\[
I_0=I(R:A)=S(A)_\omega-S(A|R)_\omega
\le f(\varepsilon).                                      \tag{10}
\]

As 0<=epsilon<=1 and f is increasing, epsilon>=f^{-1}(I_0). Combining with (9) proves (8).

For the three dephasing interpolation deficits J_j at a common strength 0<t<1 on this SAME PURE state, the cubic theorem and Holder give the explicit corollary

\[
\boxed{
\sum_jJ_j\ge\frac{8\,t^2(1-t^2)}{729\ln2}
\bigl[f^{-1}(I_0)\bigr]^6.
}                                                         \tag{11}
\]

Indeed sum C_j^3>=(sum C_j)^3/9 and the one-branch cubic coefficient is (ln2)^2/3. Small epsilon has f(epsilon)=O(epsilon log(1/epsilon)), so (8),(11) are compatible with the rare-prior obstruction; they are nonlinear and weak near I_0=0.

The purity condition is essential to this proof: arbitrary receiver hybrid states RMA are usually mixed after other channel environments are discarded. Equations (8),(11) cannot be imported into those hybrids by merely purifying them into an additional reference, because doing so changes the very conditional-information losses to be bounded. Accounting for that additional environment is a remaining structural issue.

Primary continuity source opened: https://arxiv.org/pdf/1507.07775 (Lemma 2). All other steps are derived above.
