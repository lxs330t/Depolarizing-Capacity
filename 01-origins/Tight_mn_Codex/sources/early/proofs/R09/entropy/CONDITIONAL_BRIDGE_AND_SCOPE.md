# Round 9 B: exact conditional bridge, easy regions, and limits of imported additivity

Date: 2026-10-19. Status: universal exact identities and two elementary proved consequences; the central all-code bridge is open. The actual high-input-entropy bound quoted below is inherited, not a new result.

## 1. A one-sided identity keeps the quantum memory explicitly

Let K_i:A_i→B_i have genuine Stinespring environments E_i, let τ_(A1A2) be arbitrary, and purify it by R. For local marginals define

\[
s_i=S(A_i),\quad t_i=2S(B_i)-2S(E_i)-s_i,
\quad\delta_i=s_i+S(E_i)-S(B_i).
\]

The reference for δ_1 can be taken as RA_2, and the second channel is an isometry from A_2 to B_2E_2. Consequently

\[
\delta_1=I(E_1:RB_2E_2)=I(E_1:E_2)+C_1,
\quad C_1=I(E_1:RB_2|E_2)\ge0. \tag{1}
\]

Write I_A=I(A_1:A_2), I_B=I(B_1:B_2), I_E=I(E_1:E_2). Expanding entropies gives the familiar exact identity

\[
t_{12}=t_1+t_2+I_A-2I_B+2I_E. \tag{2}
\]

Substitute t_1=s_1−2δ_1 and (1):

\[
\boxed{t_{12}=t_2+s_1+I_A-2I_B-2C_1.} \tag{3}
\]

The symmetric identity exchanges 1 and 2. No classical-conditioning replacement or product-reference subtraction is used. For the actual or central channels this holds at every n, every rank, with the full original reference.

The exact one-sided remaining condition for t_(12)≤2a_n+h is therefore

\[
s_1+I_A-2I_B-2C_1\le a_n+[a_n-t_2]+h. \tag{4}
\]

Equation (4) by itself is a restatement, not a converse. It identifies the compensation that must be established from actual common-code structure: large input correlations must be paid by receiver correlations, genuine conditional environment leakage, or a recoverable local score. Bounding C_1 only by zero and I_A only by dimensions throws that information away.

## 2. A small marginal entropy excludes a difficult witness

Since C_1,I_B≥0 and I_A≤2s_1, (3) implies

\[
\boxed{t_{12}\le t_2+s_1+I_A\le t_2+3s_1.} \tag{5}
\]

For identical channels and a_n=max t_K, this gives

\[
t_{12}\le a_n+3\min\{s_1,s_2\}. \tag{6}
\]

Applying the inherited flat normal form a_n≤b_n+c_(d_n),

\[
\boxed{t_{12}-2b_n\le3\min\{s_1,s_2\}-b_n+c_{d_n}.} \tag{7}
\]

Thus any witness violating F_n≤h must satisfy

\[
\min\{S(\tau_1),S(\tau_2)\}>(b_n+h-c_{d_n})/3. \tag{8}
\]

This is unconditional and assumes no positive seed. It is a modest screening result, not a proof that all candidate optimizers have small marginals. The harder regime has extensive entropy in both halves and cannot be reached by treating one half as a small perturbation or a negligible quantum memory.

## 3. Low classical common randomness is another controlled region

Suppose the actual input, rather than an unrelated extension, has a finite product-mixture decomposition

\[
\tau_{12}=\sum_xp_x\rho_1^x\otimes\rho_2^x.
\]

For each conditional product input t_(12)=t_1+t_2≤2a_n. The entropy-of-mixture identity from the cyclic normal-form note yields

\[
t_{12}\le\sum_xp_x(t_1^x+t_2^x)+\chi_A\le2a_n+H(X).
\]

Consequently

\[
\boxed{t_{12}-2b_n\le H(X)+2c_{d_n}.} \tag{9}
\]

This certifies code families admitting a sublinear-entropy product-mixture representation with an effective Dini-summable bound on H(X). Separability alone gives no such bound. The number and entropy of mixture labels can be exponential/extensive. The construction is not a decomposition into arbitrary pure joint vectors: those need not factor across the halves.

For comparison, the inherited generic mutual-information estimate gives t_(12)≤2a_n+3I_A. Equation (9) can be better when product-mixture entropy is known, but neither controls all high-rank codes. The inherited actual-channel high-entropy screen t≤L(4−2h_P)−3S(input), for L physical uses, already excludes the nearly maximally mixed regime. It must not be advertised as a new Round 9 result.

## 4. Strict separable/degradable counterexample to a tempting shortcut

Consider the qubit bit-flip channel

\[
\mathcal B_q(\rho)=(1-q)\rho+qX\rho X,\quad q=1/10.
\]

It is degradable: measure the receiver in the X basis and prepare

\[
|e_\pm\rangle=\sqrt{1-q}|0\rangle\pm\sqrt q|1\rangle.
\]

The resulting complementary state equals the genuine complement, whose off-diagonal entry is sqrt(q(1−q))Tr(ρX); the receiver preserves the X measurement probabilities. The channel is also a conjugate of a dephasing/Hadamard channel.

A qubit flat projector has rank one or two. Pure inputs have t=0. For π=I/2, the receiver entropy is one and environment entropy h_2(q), so

\[
b(\mathcal B_q)=1-2h_2(q)>0.
\]

Now take the separable joint flat code

\[
\pi_P=(|00\rangle\langle00|+|11\rangle\langle11|)/2.
\]

The output probabilities are (41/100,9/100,9/100,41/100), giving entropy 1+h_2(9/50). The four distinct I/X Pauli errors are orthogonal under this input's trace pairing, so the environment state is diagonal with entropy 2h_2(1/10). Therefore

\[
t_{\mathcal B_q^{\otimes2}}(\pi_P)
=1+2h_2(9/50)-4h_2(1/10),
\]

\[
\boxed{t_{\mathcal B_q^{\otimes2}}(\pi_P)-2b(\mathcal B_q)
=2h_2(9/50)-1>0.360.} \tag{10}
\]

Here the input entanglement of formation is zero. This refutes the proposed generic shortcut “flat-score excess is bounded by input entanglement alone” and the claim that degradability alone makes this flat penalized score additive. It does NOT refute H, since it is one fixed blocklength, uses a different channel, and is compatible with a finite sublinear-tail constant. It does NOT assert a counterexample for the mixed-input a(K) without separately optimizing a(K).

## 5. Why the imported entropy tools do not finish the main theorem

1. **Approximate degradability.** A degrading map with fixed per-physical-use error gives continuity costs proportional to the number of sites. A fixed positive per-use defect is not a Dini-summable block error. Moreover the t functional contains a negative input-entropy term, so one must not transfer a coherent-information additivity statement unchanged; (10) illustrates this even for an exactly degradable channel.

2. **Product-reference SDPI.** The new complete-index depolarizing inequalities control one relative entropy with a product reference. Subtracting two such upper bounds to assert a conditional-MI coefficient is invalid. Round 8 already retains the necessary extensive memory slack and gives an explicit rare-prior obstruction to the dropped-slack version. Equations (1)–(4) retain the relevant quantum memory instead.

3. **Squashing and assistance.** A relaxation allowing an environment measurement or pre-existing entanglement may bound a larger resource task, but does not automatically give two legal local comparison codes at the same rate. To use it here, prove the normalization and pay the helper resource, rather than declaring a spectral test to be Bob's decoder.

4. **Amortization collapse.** Zhu–Mao–Fang–Wang, arXiv:2509.15106v1, Section4.5, Theorem2, proves collapse for a particular unstabilized channel-divergence definition. Their Remark4 explicitly distinguishes another physical pre-existing-memory definition. The theorem does not imply additivity of t or the half-block localization claim. Its elementary proof subtracts an input divergence and applies data processing to a receiver marginal; it does not compare the mixed-sign full input/Bob/environment functional here.

5. **Late capacity detection.** Cubitt et al., arXiv:1408.5115, gives channels requiring arbitrarily many uses before coherent information detects positive capacity. The channel varies with the requested delay. This is not a theorem of noncomputability for the fixed depolarizer in this project, nor a refutation of every possible dimension-dependent effective approximation.

6. **A terminology trap in a recent paper.** Wu–Wang, arXiv:2510.04527v2, SectionI-B “Computability remark,” uses exact finite-letter attainment as its stated meaning of computable. That is distinct from an algorithm producing ε-accurate capacity bounds. We use its private-shield mechanism as motivation for adversarial correlated codes, not that remark as a computability theorem.

No surveyed all-channel theorem supplies the missing effective central-shell common-code inequality. The one-sided identity and normal form reduce or clarify domains, but do not replace the actual-geometry estimate.

## 6. Primary bibliography checked this round

- D. Sutter, V. B. Scholz, A. Winter, R. Renner, *Approximate Degradable Quantum Channels*, IEEE TIT63,7832–7844(2017), arXiv:1412.0980v3, https://arxiv.org/abs/1412.0980 . Approximate-degrading hypothesis and scope verified at primary abstract; exact theorem constants are not imported here.
- T. Cubitt et al., *Unbounded number of channel uses are required to see quantum capacity*, Nat.Commun.6,6739(2015), https://arxiv.org/abs/1408.5115 . Used only for the quantified delayed-detection statement, not noncomputability.
- C. Zhu, H. Mao, K. Fang, X. Wang, *Geometric optimization for quantum communication*, https://arxiv.org/html/2509.15106v1 , Section4.5, Theorem2 and Remark4. The primary HTML labels its submission 2025 but includes a 2026 date in the body; the scope statements here use the retrieved text, without a priority claim.
- P. Wu, Y. Wang, *Quantum capacity amplification via privacy*, https://arxiv.org/html/2510.04527v2 , SectionsI-B,III,V. Conditional Spin Alignment claims are not treated as unconditional theorems.
- M. Wilde, M.-H. Hsieh, *The quantum dynamic capacity formula of a quantum channel*, arXiv:1004.0458, https://arxiv.org/abs/1004.0458 . Resource-tradeoff supporting functionals are a useful comparison; the abstract's additivity statements concern special channel classes, not our actual score.
- M. Koashi, A. Winter, *Monogamy of entanglement and other correlations*, PRA69,022309(2004), https://arxiv.org/abs/quant-ph/0310037 . Gives entanglement/classical-correlation tradeoffs; no strong-superadditivity premise is imported.
- M. Berta, D. Sutter, M. Walter, *Quantum Brascamp–Lieb Dualities*, CMP(2023), https://arxiv.org/abs/1909.02383 . Entropic/analytic duality suggests a partition-function route; no mixed-sign tensorization theorem is supplied by the citation alone.

The local inequalities and counterexample in Sections1–4 are fully derived here from elementary entropy facts. Their statement as adaptations in this project is not a claim of publication-level originality.
