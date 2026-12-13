# Actual receiver entanglement can be extensive while the code score is exactly additive

Round 9 D, 19 October 2026. **Proved here**, with a pure standard-library exact source certificate. This is a counterexample to a proposed sufficient structural condition, **not** a counterexample to H or to the existence of good local comparison codes. No priority claim is made.

## 1. The proposed structural route

For R=R1R2 and physical Bob output B1B2, Agent C's relative-entropy localization theorem uses a normalized comparison state in the legal product-output hull

\[
\mathfrak P_{K_n}=\operatorname{conv}\{[(\mathrm{id}_{R_1}\otimes K_n)\rho_1]
\otimes[(\mathrm{id}_{R_2}\otimes K_n)\rho_2]\},
\]

where every rho_i is a normalized legal local preparation. A bound

\[
\inf_{\sigma\in\mathfrak P_{K_n}}D_2(\omega\Vert\sigma)=o(n)
\]

would provide a sufficient route to local code comparison, once its fidelity amplification costs are controlled. Every state in this hull is separable across R1B1:R2B2.

The theorem below shows that this condition is **not necessary** even for actual singlet codes with exactly additive score. Replacing input max-relative entropy by full output relative entropy does not remove all irrelevant entanglement costs.

## 2. An exact four-qubit physical source

Use the orthonormal complete four-qubit singlets s0=singlet12 tensor singlet34 and s1=the total-spin-zero coupling of the two triplets. Let V4 encode a logical qubit in this basis. Set

\[
|\Xi\rangle=(V_4\otimes V_4)|\Phi_2\rangle,\qquad
\theta=(\mathcal N^{\otimes4}\otimes\mathcal N^{\otimes4})(\Xi),
\]

where the actual noise is eta=11/15 and total Pauli error 1/5.

Each local receiver can measure its total-spin label. The spin-zero event has input-independent probability

\[
p_0=\frac{22285}{50625}=\frac{4457}{10125}>\frac25.
\]

Conditioned on this local event, the normalized logical channel is the Pauli channel with weights

\[
w=\frac1{22285}(21029,580,96,580).
\tag{1}
\]

These constants are independently reconstructed directly from the physical noise in `certify_receiver_entanglement_obstruction.py`. In particular its exact unnormalized spin-zero channel satisfies

\[
T_0(E_{00})=\frac1{50625}\begin{pmatrix}21609&0\\0&676\end{pmatrix},\quad
T_0(E_{11})=\frac1{50625}\begin{pmatrix}676&0\\0&21609\end{pmatrix},
\]

\[
T_0(E_{01})=\frac1{50625}\begin{pmatrix}0&20449\\484&0\end{pmatrix},\quad
T_0(E_{10})=T_0(E_{01})^T.
\tag{2}
\]

The exact conditional channel (1) follows on all four matrix units. No approximate spectral calculation enters.

## 3. A receiver-half entanglement lower bound

When both local spin labels are zero, an event of probability p0^2, the normalized shared output tau is Bell-diagonal with distribution z=w*w on the four-element Pauli group. Its target Bell fidelity obeys

\[
z_0=\sum_aw_a^2\ge w_0^2>\frac78.
\tag{3}
\]

For error mass e=1-z0<1/8, the maximal possible entropy over the three wrong Bell states is

\[
H(z)\le h_2(e)+e\log_2 3<h_2(1/8)+(1/8)\log_2 3<\frac34.
\tag{4}
\]

The last inequality is equivalent to the exact integer inequality 3*8^6<7^7. Consequently

\[
I_c(\tau)=S(\tau_{B_2})-S(\tau)=1-H(z)>\frac14.
\tag{5}
\]

### A self-contained relative-entropy lemma

For every separable normalized state sigma_AB,

\[
\sigma_{AB}\preceq I_A\otimes\sigma_B.
\]

This follows termwise from a convex product decomposition, since every normalized local density on A is <=I_A. Operator monotonicity of log then gives, for any state rho,

\[
\begin{aligned}
D_2(\rho\Vert\sigma)
&\ge-S(\rho)-\operatorname{Tr}\rho_B\log_2\sigma_B\\
&=S(\rho_B)-S(\rho)+D_2(\rho_B\Vert\sigma_B)\\
&\ge I_c(\rho).
\end{aligned}
\tag{6}
\]

If supports are singular, use a full-rank separable regularization and then take the limit; infinite relative entropy is harmless. Thus for a positive integer g of good Bell-diagonal copies,

\[
\inf_{\sigma\text{ separable}}D_2(\tau^{\otimes g}\Vert\sigma)
\ge g I_c(\tau)>g/4.
\tag{7}
\]

### Proposition D6 (actual output obstruction at every tensor length)

For every positive integer k,

\[
\boxed{\inf_{\sigma\text{ separable across }B_1:B_2}
D_2(\theta^{\otimes k}\Vert\sigma)>
\frac{k p_0^2}{4}>\frac{k}{25}.}
\tag{8}
\]

**Proof.** Measure the two local spin flags for every copy. The source is already block diagonal in these flags. For any separable comparison, every conditioned normalized branch remains separable. By relative-entropy data processing and the classical-quantum chain rule,

\[
D_2(\theta^{\otimes k}\Vert\sigma)
\ge D(p\Vert q)+\sum_f p_fD_2(\rho_f\Vert\sigma_f).
\]

In a branch with g(f) copies having both flags zero, discard all other pairs. This preserves separability of the comparison. The retained source is exactly tau tensor g(f), because the original input, noise and local flags factor over copies. Equation (7) gives a branch relative entropy strictly greater than g(f)/4 when g(f)>0; for g(f)=0 it is nonnegative. There is positive source probability of g(f)>0. Finally E_p[g]=k p0^2, so the averaged inequality is strict. Since p0>2/5, kp0^2/4>k/25. QED.

The flag calculation and discarding are an **auxiliary mathematical certificate for distance from separable states across the two receiver halves**. They are not asserted to be an allowed communication or distillation protocol in the original one-way LOCC capacity model. No positive quantum-capacity seed is used in (8).

## 4. Exactly additive legal joint codes with this obstruction

Let m be even, let Q1,Q2 be any nonzero flat singlet projectors on A_m, put q=4k and n=m+q, and choose

\[
P=Q_1\otimes Q_2\otimes\Xi^{\otimes k},
\]

regrouped by physical halves. Each half lies in A_m tensor A_q subset A_n. Every reference purification factors as a purification of the active Q1,Q2 part tensor the fixed pure Xi tensor k. Therefore, for the actual noise,

\[
t_{K_n^{\otimes2}}(\pi_P)=t_{K_m}(\pi_{Q_1})+t_{K_m}(\pi_{Q_2}).
\tag{9}
\]

Pure unused factors have entropy zero and no reference leakage, regardless of their receiver-half entanglement. The local codes Q_i tensor |s_q><s_q|, with any pure singlet s_q, attain the corresponding two local scores exactly. Thus (9) is an exact local comparison.

For any choice of reference factorization R=R1R2, trace away the reference and all active receiver coordinates. The source output reduces to theta tensor k. Any state separable across R1B1:R2B2 reduces to a separable state across the unused B1:B2 coordinates. Consequently (8) implies

\[
\boxed{\inf_{\sigma\in\mathfrak P_{K_n}}
D_2(\omega_P\Vert\sigma)>k/25.}
\tag{10}
\]

Taking m=4k gives n=8k and a lower bound n/200. Taking active Q_i to have exponential rank makes P exponential rank. No reference gauge avoids the obstruction.

The simplest m=0 case is rank one and has t=0. If one wants positive-score, exponential-rank examples, use any actual positive flat seed for the active factors and repeat it proportionally to k. The independently certified Round 9 positive capacity and inherited limit b_n/n=Q imply existence of such a seed; no explicit positive flat projector is supplied by that existence inference.

## 5. Consequence for the main proof strategy

The obstruction concerns receiver-half correlations that can be irrelevant to the logical reference and to the desired score comparison. It rules out the universal inference

\[
\text{legal/high-rank/positive-score code}\quad\Longrightarrow\quad
\text{sublinear full relative entropy to the product-output hull}.
\]

It does not rule out using the relative-entropy localization theorem for a carefully proved subclass. It also does not rule out a comparison that removes irrelevant pure factors, chooses a new local code, or controls only decoder-relevant reference correlations. Such a theorem must supply its own quantitative reduction; it cannot be inferred from small full receiver entanglement.

The actual unresolved target remains an optimized local comparison or the common-code leakage inequality, not a bound on the total entanglement between the receiver halves.
