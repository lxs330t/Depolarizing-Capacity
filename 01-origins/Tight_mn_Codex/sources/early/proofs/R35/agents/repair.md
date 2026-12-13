# Round 35 — B: exact marginal repair and value stability

Status: final analytic report, 2026-10-26. This file is owned by repair35. No rate improvement is claimed. Early checkpoint was written before the candidate-level work; the sections below contain the completed derivations and remaining gaps.

## Fixed task and proof obligations

The fixed actual object is the normalized Choi state \(J_{RB}\) of the full singlet channel \(K_n\), with \(J_R=\pi_R\). We retain all physical Bob output, input multiplicities and the complete reference. A candidate consists of \(\chi_{RBG}\succeq0\), \(\chi_{RB}=J\), and a separately supplied symmetric \(\Theta_{RGG'}\succeq0\), \(\Theta_R=\pi\). Write \(\tau=\chi_{RG}\), \(\tau'=\Theta_{RG}\), and \(\Delta=\tau'-\tau\).

The root's repair gate is inherited: a Hermitian lift \(X\) with \(\operatorname{Tr}_G X=0\), \(\operatorname{Tr}_B X=\Delta\), and \(\chi+X+\eta J\otimes\gamma\succeq0\) gives an exact compatible anti residual after mixing. Merely reproducing this gate or its worst eigenvalue bound is not an advance.

This direction will derive the weighted repair gauge and its dual, check whether a marginal defect from construction35 has low cost in that gauge, and investigate an entropy/value stability statement that might avoid worst operator repair. A robust bound on \(Q(K_n)\) alone is not asserted to control exact \(U_{\rm deg}(K_n)\).

## Prerequisite reading

Read COMMON.md fully, Round34 REPORT.zh.md and Historical_Tools_Audit.md. Relevant inherited limitations are: the two PSD witnesses need no common four-party extension; arbitrary auxiliary \(G\) may be large; actual spin-sector outputs share a common \(G\) and only the global mixture must be anti; weighted Gram lower eigenvalues can be exponentially small; Choi trace residual controls robust full capacity but not exact Udeg without a separate argument.

## Initial primary-literature leads and scope

The first broad search covers quantum marginals, channel compatibility, operator-system CP lifting, relative robustness, conditional entropy and channel comparison. Primary sources selected for theorem-level reading include Haapasalo et al., *Quantum Marginal Problem and Incompatibility*, arXiv:1909.02941 (consistent robustness and fixed-marginal channel/state dictionary); Hsieh, *Quantum Channel Marginal Problem*, arXiv:2102.10926 (channel marginal SDP and incompatibility robustness); Kavruk, arXiv:1107.2133 (finite-dimensional exactness/lifting duality and k-positive versus CP lift scope); Han, arXiv:1409.1306 (exact projectivity fails except for one-dimensional systems); Winter, arXiv:1507.07775 (conditional entropy continuity); and the original Smith–Smolin degradable extension construction, arXiv:0712.2471. These are leads, not yet invoked theorems.

## Open items

1. A usable weighted dual bound rather than \(\lambda_{\min}(J)\).
2. A defect-level application to an actual candidate supplied by construction35.
3. A proof or precise counterexample for value continuity under approximate anti compatibility.

## B35.1 Exact actual-candidate family from a Bob comparison map

The construction35 candidate is the canonical polar/Petz compression. Put \(C=L^\dagger L>0\), \(L=U\sqrt C\), where the actual complement is
\[
\mathcal E(H)=U\sqrt C(I_B\otimes H)\sqrt C U^\dagger,
\qquad \operatorname{Tr}_B C=I_A.
\]
The actual bath map \(\Lambda_P(X)=\operatorname{Tr}_B U^\dagger XU\), completed arbitrarily off the support of \(U\), gives
\[
T(H)=\Lambda_P\mathcal E(H)
=\operatorname{Tr}_B\sqrt C(I_B\otimes H)\sqrt C.
\tag{B35.1}
\]
It is CPTP, unital, and self-adjoint in Hilbert–Schmidt inner product. Let \(\chi\) be its actual joint Choi extension with the fixed original Bob marginal \(J\), and \(\tau=\chi_{RG}\). Here \(G\simeq A\), but no input multiplicity has been truncated.

**Exact factorization lemma.** More generally let \(L_0=\Lambda\mathcal E\) be any actual bath residual with joint witness \(\chi\), and let \(\gamma\) be any state on its output \(G\). Suppose there is a CPTP map \(D:B\to G\) and \(0\le a\le1\) satisfying the all-input identity
\[
D K=a L_0+(1-a)\mathcal R_\gamma,
\quad \mathcal R_\gamma(H)=\operatorname{Tr}(H)\gamma.
\tag{B35.2}
\]
Set \(t=(1+a)/2\), and
\[
L_t=tL_0+(1-t)\mathcal R_\gamma,
\quad
\chi_t=t\chi+(1-t)J\otimes\gamma.
\tag{B35.3}
\]
Define
\[
\Xi_{RGG'}=(\operatorname{id}_R\otimes D_{B\to G'}\otimes\operatorname{id}_G)(\chi),
\qquad
\Theta_t=\tfrac12(\Xi+F\Xi F).
\tag{B35.4}
\]
Then \(\Theta_t\succeq0\), it is swap symmetric, and its common \(RG\) marginal is
\[
\tfrac12\{\tau+[a\tau+(1-a)\pi\otimes\gamma]\}
=t\tau+(1-t)\pi\otimes\gamma
=(\chi_t)_{RG}.
\]
Also \((\chi_t)_{RB}=J\) exactly. Thus \((\chi_t,\Theta_t)\) is an exact feasible pair and \(L_t\) is anti-degradable. This is an exact CP factorization route, with no repair parameter and no inversion of the full actual Choi state.

For \(a>0\), it can certify a larger retained fraction than the universal half-replacement construction. It does not require the output map \(t\operatorname{id}+(1-t)\mathcal R_\gamma\) itself to be anti. A useful \(a\), however, has not been proved for the actual canonical \(T_n\). At \(a=0\), this reduces to the universal half-replacement construction and is not new rate progress. At \(a=1\), it directly certifies \(T_n\) anti. For the unrestricted single-qubit physical channel, \(T=D_{\lambda'}\), \(\lambda'=2p/3+2\sqrt{p(1-p)/3}\le2/3\), and \(D=D_{\lambda'/\lambda}\) works; the collective square root after singlet restriction prevents inheriting that identity without a new proof.

For any fixed finite \(G\), the largest \(a\in[0,1]\) in (B35.2) is a linear SDP over the Choi matrix of \(D\), retaining the full actual \(J\). Thus (B35.2) is a precise actual-channel comparison target rather than a sectorwise relaxation.

## B35.2 Weighted repair gauges and exact duals

Use \(\langle H,Q\rangle=\operatorname{Tr}HQ\). Operator embeddings in the following equations are into \(RBG\), in the evident common order. Fix faithful \(J\) and \(\gamma\); the actual \(J_n\) is faithful because \(p>0\). Let \(\tau_0=\pi\otimes\gamma\).

The stronger gate has optimal cost
\[
\begin{split}
\eta_{\rm str}(\Delta)=\min\;&\eta\\
\text{s.t. }& Z\succeq0,\ \eta\ge0,\\
&\operatorname{Tr}_G Z=\eta J,\\
&\operatorname{Tr}_B Z=\Delta+\eta\tau_0.
\end{split}
\tag{B35.5}
\]
Indeed \(Z=X+\eta J\otimes\gamma\). Its exact conic dual is
\[
\begin{split}
\eta_{\rm str}(\Delta)=\max_{A_{RB},H_{RG}}\;&\langle H,\Delta\rangle\\
\text{s.t. }& A_{RB}\otimes I_G+H_{RG}\otimes I_B\preceq0,\\
&1+\langle A,J\rangle+\langle H,\tau_0\rangle\ge0.
\end{split}
\tag{B35.6}
\]
To verify signs, its Lagrangian is
\[
\langle H,\Delta\rangle+
\eta[1+\langle A,J\rangle+\langle H,\tau_0\rangle]
-\langle Z,A\otimes I_G+H\otimes I_B\rangle.
\]
Strict primal feasibility follows for sufficiently large \(\eta\) by taking any Hermitian marginal lift of \(\Delta\), then adding \(\eta J\otimes\gamma\). Hence finite-dimensional SDP strong duality applies. The equality includes the zero-defect case by continuity or directly. This derivation uses no commutativity.

The weaker positivity gate, allowed to use \(\chi\)'s slack, has the exact target-only cost
\[
\begin{split}
\eta_{\rm wk}(\tau')=\min\;&\eta\\
\text{s.t. }&Y\succeq0,\ \eta\ge0,\\
&\operatorname{Tr}_G Y=(1+\eta)J,\\
&\operatorname{Tr}_B Y=\tau'+\eta\tau_0.
\end{split}
\tag{B35.7}
\]
It does not depend on which starting \(\chi\) was used: once \(Y\) exists, set \(X=Y-\chi-\eta J\otimes\gamma\). Its dual is
\[
\begin{split}
\eta_{\rm wk}(\tau')=\max_{A,H}\;&\langle A,J\rangle+\langle H,\tau'\rangle\\
\text{s.t. }& A\otimes I_G+H\otimes I_B\preceq0,\\
&1+\langle A,J\rangle+\langle H,\tau_0\rangle\ge0.
\end{split}
\tag{B35.8}
\]
Thus the weaker root gate is exactly the random robustness of target marginal compatibility with the fixed \(J\), along the specified replacer direction. It is not a trace-distance repair theorem. The strong gauge is the Minkowski gauge of the actual reachable marginal set \(\mathcal C_J(G)-\tau_0\) in the defect direction:
\[
\eta_{\rm str}(\Delta)=\inf\{\eta\ge0:\tau_0+\Delta/\eta\in\mathcal C_J(G)\},
\quad
\mathcal C_J(G)=\{\xi_{RG}:\exists\zeta_{RBG}\succeq0,\ \zeta_{RB}=J\}.
\tag{B35.9}
\]
These duals isolate exactly which weighted marginal witnesses must be controlled by an actual construction. They do not themselves give a small \(\eta_n\).

## B35.3 Canonical whitening gives an exact, actual weighted right inverse

This is a structural application to construction35, rather than the unweighted lift \(\Delta\otimes I_B/b\). Fix the normalized actual \(J_{RB}>0\), \(J_R=I_R/d\), and let \(G\simeq R\). Define
\[
Q_J(H)=d\operatorname{Tr}_B[\sqrt J(H\otimes I_B)\sqrt J],
\qquad
\mathscr L_J(H_{RG})=(\sqrt J\otimes I_G)(H_{RG}\otimes I_B)(\sqrt J\otimes I_G).
\tag{B35.10}
\]
The canonical \(Q_J\) is the transpose-conjugate of (B35.1), depending only on the vectorization convention. It is CPTP and unital because \(\operatorname{Tr}_B J=I/d\). It is Hilbert–Schmidt self-adjoint and positive definite:
\[
\langle H,Q_J(H)\rangle
=d\|J^{1/4}(H\otimes I_B)J^{1/4}\|_2^2>0\quad(H\ne0).
\tag{B35.11}
\]
Hence \(Q_J\) is linearly invertible; its inverse is Hermiticity preserving, trace preserving and unital, but need not be positive.

With normalized maximally entangled \(\Phi_{RG}\), the actual canonical joint state is
\[
\chi=\mathscr L_J(d\Phi_{RG}),
\qquad
\tau=(Q_J\otimes\operatorname{id}_G)(\Phi_{RG}).
\tag{B35.12}
\]
For every operator \(H_{RG}\),
\[
\operatorname{Tr}_B\mathscr L_J(H)=\frac1d(Q_J\otimes\operatorname{id})(H),
\quad
\operatorname{Tr}_G\mathscr L_J(H)=\sqrt J[(\operatorname{Tr}_G H)\otimes I_B]\sqrt J.
\tag{B35.13}
\]
For a proposed symmetric target \(\tau'\), put
\[
\rho'=(Q_J^{-1}\otimes\operatorname{id})(\tau'),
\qquad Y=d\mathscr L_J(\rho').
\tag{B35.14}
\]
Since \(\rho'_R=\pi\), this has **exact** \(Y_{RB}=J\), \(Y_{RG}=\tau'\). It may fail positivity. Congruence by faithful \(\sqrt J\) yields the exact equivalence
\[
Y+\eta J\otimes\gamma\succeq0
\iff
\rho'+\eta\pi\otimes\gamma\succeq0.
\tag{B35.15}
\]
Thus
\[
\eta_{\rm wk}(\tau')\le\eta_{\rm can}(\tau';\gamma)
:=\min\{\eta\ge0:\rho'+\eta\pi\otimes\gamma\succeq0\}.
\tag{B35.16}
\]
The canonical right-inverse cost has no explicit \(\lambda_{\min}(J)\), \(b\), or \(\lambda_{\min}(\gamma)\) prefactor. It is instead controlled by the negative part of the actual canonical deconvolution \(\rho'\). For the stronger gate, replace \(\rho'\) by \((Q_J^{-1}\otimes\operatorname{id})(\Delta)\).

Optimizing the replacement state is another exact SDP:
\[
\begin{split}
\eta_{\rm can}^{\rm opt}(\tau')
&=\min_{W_G\succeq0}\{\operatorname{Tr}W:\rho'+\pi\otimes W\succeq0\}\\
&=\max_{Z_{RG}\succeq0}\{-\operatorname{Tr}\rho'Z:\operatorname{Tr}_R Z\preceq dI_G\}.
\end{split}
\tag{B35.17}
\]
The second identity follows by a one-constraint Lagrangian; taking sufficiently large positive \(W\) is strictly feasible. If a faithful \(\gamma\) is required, add arbitrarily small \(\epsilon I_G\) to \(W\); the infimum is unchanged. This is a conditional-min-entropy-type negativity gauge, and the dual supplies explicit obstruction witnesses for this particular actual lift.

**Limitation.** \(Q_J^{-1}\) can amplify high-order directions severely. Nothing in (B35.10)–(B35.17) proves \(\eta_n=o(1)\) for an arbitrary small trace residual. The contribution is an exact actual weighted structure and a concrete quantity to bound for a supplied \(\Theta\), not a new rate certificate. E audit35 independently reconstructed (B35.10)–(B35.17), including all factors of \(d\) and the positivity equivalence.

## B35.4 Exact common-channel averaging, applied to the actual canonical candidate

Construction35 observed the following strengthening of B35.1. Suppose an actual residual \(T=\Lambda_T\mathcal E\) has joint witness \(\chi_T\), and another channel on the same output space obeys
\[
L_0=D K=\Lambda_0\mathcal E
\tag{B35.18}
\]
with all three maps CPTP. Then
\[
\chi_*=(\chi_T+\chi_0)/2,
\quad
\Theta_* = \tfrac12\{(\operatorname{id}_R\otimes D_B\otimes\operatorname{id}_G)(\chi_T)
+F(\operatorname{id}_R\otimes D_B\otimes\operatorname{id}_G)(\chi_T)F\}
\tag{B35.19}
\]
is exact feasible, with common marginal \(\tau_*=(\tau_T+\tau_0)/2\). Positivity, normalization, the original \(RB=J\), and the complete reference marginal are all immediate from the actual CPTP constructions. This does not infer a common four-party extension for arbitrary feasible pairs; it explicitly constructs a three-party symmetric witness for this special family.

For the actual \(K_n\), one may embed the canonical output \(A_n\) into the full physical qubits, and take the unrestricted product clone residual as \(L_0\), restricted only at the input. On the physical single-qubit channel,
\[
\lambda'=\frac{2p}{3}+2\sqrt{\frac{p(1-p)}3}\le\frac23\le\lambda,
\qquad D=D_{\lambda'/\lambda}.
\]
Its product channel is bath-processible by the physical polar compression and Bob-processible by \(D^{\otimes n}\). Therefore (B35.18)–(B35.19) apply to the **complete** actual singlet channel and the genuinely collective canonical \(T_n\). This is an exact \(\eta=0\) candidate. No spin sector, reference or multiplicity is omitted. Its entropy value is analyzed by retention35; exact feasibility alone does not show rate-level improvement.

## B35.5 A full-rank, fixed-dimensional obstruction to residual-only operator repair

This proposition is a general obstruction to the proposed repair mechanism, not a claim about the actual growing-\(n\) singlet channels.

Let \(R,B,G\) all be qubits, \(0<\epsilon,\delta<1\), and set
\[
J_\epsilon=(1-\epsilon)\Phi_{RB}+\epsilon I_{RB}/4,
\quad \chi=J_\epsilon\otimes\pi_G,
\quad \tau=\pi_R\otimes\pi_G,
\quad \tau'_\delta=\tfrac14(I+\delta Z_RZ_G).
\tag{B35.20}
\]
The original \(J_\epsilon\) is faithful and is the normalized Choi state of a genuine depolarizing channel. The proposed \(\tau'_\delta\) is classical and has an exact symmetric extension: sample uniform \(r\in\{\pm1\}\), then sample \(g,g'\) independently with \(\Pr(g\mid r)=(1+\delta rg)/2\). Thus all target reference and positivity requirements are exact, and
\[
\|\tau'_\delta-\tau\|_1=\delta.
\]
Suppose **any** positive \(\widehat\chi_{RBG}\) has \(\widehat\chi_{RB}=J_\epsilon\) and
\[
\widehat\chi_{RG}=\frac{\tau'_\delta+\eta\pi_R\otimes\gamma_G}{1+\eta}
\]
The Hermitian unitaries \(A=X_RX_B\) and \(C=Z_RZ_G\) anticommute. For any state, their expectations satisfy \(\langle A\rangle^2+\langle C\rangle^2\le1\): apply the operator-norm bound to \(aA+cC\), whose square is \((a^2+c^2)I\). Here
\[
\langle A\rangle=1-\epsilon,
\qquad \langle C\rangle=\delta/(1+\eta).
\]
Consequently
\[
\boxed{\eta_{\rm wk}(\tau'_\delta)\ge
\frac{\delta}{\sqrt{2\epsilon-\epsilon^2}}-1.}
\tag{B35.21}
\]
Here \(\gamma\) is **arbitrary**: the product replacement has zero \(Z_RZ_G\) expectation because \(\operatorname{Tr}\pi_RZ_R=0\). Taking \(\epsilon=\delta^4\), the right side diverges as \(1/(\sqrt2\delta)\). This includes all possible choices of \(X\), all slack of the original \(\chi\), and even optimization over \(\gamma\); it is not an artifact of one bad lift. There is therefore no universal \(\eta=f(\delta)\to0\) based only on the trace residual, even with fixed qubit dimensions and faithful actual \(J\).

The value behaves differently. For the same channel,
\[
1-S(J_\epsilon)\le U_{\rm deg}(K_\epsilon)\le1,
\qquad S(R\mid G)_{\tau'_\delta}=h_2((1+\delta)/2).
\tag{B35.22}
\]
Thus the exact-value gap tends to zero as \(\delta\to0\) despite the diverging mixing cost. In fact the gap is \(\delta^2/(2\ln2)+o(\delta^2)\) when \(\epsilon=\delta^4\), since \(S(J_\epsilon)=O(\epsilon\log(1/\epsilon))\). This proves that bad root-gate conditioning is not itself a value-level no-go theorem.

## B35.6 What can and cannot presently be proved about value continuity

Fix \(J\), finite dimensions of \(R,B,G\), and define
\[
v_g(\delta)=\min S(R\mid G)_{\Theta_{RG}},
\]
where \(\chi\succeq0\), \(\chi_{RB}=J\), \(\Theta\succeq0\), \(\Theta_R=\pi\), \(\Theta\) is swap symmetric, and
\(\|\chi_{RG}-\Theta_{RG}\|_1\le\delta\). All states are normalized by their exact marginals. The feasible set is compact and nonempty, and conditional entropy is continuous in these fixed finite dimensions. Therefore
\[
\boxed{\lim_{\delta\downarrow0}v_g(\delta)=v_g(0).}
\tag{B35.23}
\]
Proof: choose minimizers along \(\delta_k\downarrow0\), extract a compact convergent subsequence, and pass the PSD, marginal, symmetry and zero-residual constraints to its limit. Continuity of entropy identifies its limit value as at least \(v_g(0)\), while the exact feasible set gives the reverse inequality. This result has no useful uniform modulus in varying \(J,g,n\).

For the all-finite-output problem, \(U_{\rm deg}(K)=\inf_gv_g(0)\), whereas a robust relaxed value is \(v(\delta)=\inf_gv_g(\delta)\). Equation (B35.23) does **not** justify exchanging \(\lim_{\delta\downarrow0}\) and \(\inf_g\). No dimension-free quantitative exchange theorem has been proved here. The known robust \(Q\) and private-capacity bounds do not fill that gap.

An absolute dimension-independent estimate \(U_{\rm deg}\le S(R\mid G)_{\tau'}+f(\delta)\), \(f(\delta)\to0\), is false. To see this precisely, take \(d=2^m\), \(s=1/m\), \(\epsilon=s^4\), and
\[
J_\epsilon=(1-\epsilon)\Phi_d+\epsilon I/d^2.
\]
Let \(G=\mathbb C|\perp\rangle\oplus\mathbb C^d\),
\(\gamma=(1-s)|\perp\rangle\langle\perp|+s\pi_d\), and use the actual independent residual \(\tau=\pi_R\otimes\gamma\). The exact classical anti target is
\[
\tau'=(1-s)\pi_R\otimes|\perp\rangle\langle\perp|
+\frac{s}{d}\sum_{i=1}^d|ii\rangle\langle ii|.
\tag{B35.24}
\]
It has a symmetric extension by copying the displayed classical labels, satisfies
\[
\|\tau'-\tau\|_1=2s(1-1/d)\to0,
\quad S(R\mid G)_{\tau'}=(1-s)\log d,
\]
but
\[
U_{\rm deg}(K_\epsilon)-S(R\mid G)_{\tau'}
\ge s\log d-S(J_\epsilon)
\ge1-h_2(\epsilon)-2\epsilon\log d\to1.
\tag{B35.25}
\]
The second inequality follows by recording the binary mixture label of \(J_\epsilon\). This example only proves that a reference-size factor such as \(\log d\) is indispensable. It **does not** disprove the much more relevant normalized statement
\[
U_{\rm deg}(K)\stackrel{?}{\le}
S(R\mid G)_{\tau'}+f(\delta)\log d+g(\delta),
\quad f(\delta),g(\delta)\to0,
\tag{B35.26}
\]
uniformly in physical/auxiliary dimensions under the actual compatibility and exact reference assumptions. That statement remains open in this report. In particular, neither B35.21 nor B35.25 should be reported as a counterexample to normalized value continuity or to the actual singlet rate target.

## B35.7 Channel-comparison dual for the sharper exact construction

The shared-line comparison (B35.2) can be certified without guessing a degrading map. Write \(Z_{BG}\) for the unnormalized Choi matrix of \(D:B\to G\), and let \(\mathcal A_J(Z)=(\operatorname{id}_R\otimes D)(J)\), with the ordinary link-product convention implicit in this linear map. Let \(D_0=\tau-\tau_0\). The exact comparison fraction is
\[
\begin{split}
a_* =\max\;& a\\
\text{s.t. }& Z\succeq0,\quad\operatorname{Tr}_G Z=I_B,\quad0\le a\le1,\\
&\mathcal A_J(Z)=\tau_0+aD_0.
\end{split}
\tag{B35.27}
\]
Its dual is
\[
\begin{split}
a_* =\min_{W_B,H_{RG},s}\;&\operatorname{Tr}W-\langle H,\tau_0\rangle+s\\
\text{s.t. }&W_B\otimes I_G\succeq\mathcal A_J^*(H),\\
&s\ge0,\quad s\ge1-\langle H,D_0\rangle.
\end{split}
\tag{B35.28}
\]
Indeed use \(H\) for \(\mathcal A_J(Z)-\tau_0-aD_0=0\) and \(W\) for \(I_B-\operatorname{Tr}_G Z=0\). The Lagrangian's \(a\)-term is \(a[1-\langle H,D_0\rangle]\), whose supremum on \([0,1]\) is the displayed slack \(s\). Its \(Z\)-term is bounded above exactly under the first dual constraint. The dual is strictly feasible by choosing \(H=0\), \(W\) large positive, and \(s>1\); the primal is feasible at \(a=0\), so finite-dimensional strong duality applies. A **primal** comparison map gives an exact feasible candidate through B35.1; a dual value only upper-bounds the best comparison fraction and is not itself a capacity upper certificate.

The actual \(K_n\) is linearly injective, so some strictly positive \(a\) exists in finite dimensions: extend the prescribed linear trace-preserving map \(T_nK_n^{-1}\) from \(K_n(\mathcal M_A)\) to a Hermiticity-preserving TP map on \(\mathcal M_B\), then mix it sufficiently little with the faithful replacer. This is an existence statement only. Its generic Choi-negative-part estimate may be exponential and is not pursued as rate progress.

## B35.8 Primary literature: theorem scopes, uses and rejected shortcuts

The broad first pass covered quantum marginals, CP/operator-system lifts, relative robustness, conditional entropy and channel comparison. The following primary results were read at the indicated theorem/section level. This is a targeted reading record, not an exhaustive literature claim.

| Primary source | Read scope and actual consequence here |
|---|---|
| Haapasalo–Kraft–Miklin–Uola, [*Quantum Marginal Problem and Incompatibility*, arXiv:1909.02941v3](https://arxiv.org/html/1909.02941v3) | §2 consistent robustness and Appendix A fixed-faithful-reference channel/state dictionary. Their robustness can vary all noise marginals consistently. B35.5–9 instead keep the actual \(J\) fixed and prescribe a replacer noise direction, so a general robustness theorem does not supply the desired small repair parameter. |
| Hsieh–Lostaglio–Acín, [*Quantum Channel Marginal Problem*, arXiv:2102.10926](https://arxiv.org/pdf/2102.10926) | Equations (7)–(9) and discussion of the broadcasting special case. The common-input broadcasting problem is an overlapping Choi-state marginal SDP. General dynamical marginal problems carry extra no-signaling tensor constraints. Their conic formulation motivates the exact duals here but does not prove uniform error bounds for the fixed-\(J\) slice. |
| Heinosaari–Jivulescu–Reeb–Wolf, [*Extending Quantum Operations*, arXiv:1205.0641v3](https://arxiv.org/html/1205.0641v3) | Theorem 4 and §6.1, especially Example 5. A CP map on a Hermitian subspace containing a faithful positive operator extends CP; adding TP is a separate obstruction. Their example is CP and TP on a faithful-state-spanned qubit subspace but admits no positive TP extension. Thus CP of a formal \(T_nK_n^{-1}\) on the actual image is not sufficient to claim a physical \(D\). B35.27 keeps TP explicitly. |
| Kavruk, [*Nuclearity Related Properties in Operator Systems*, arXiv:1107.2133v4](https://arxiv.org/pdf/1107.2133) | Theorem 9.11: every finite-dimensional operator system has k-positive lifts through C*-algebra/ideal quotients for each finite k. The following discussion explicitly warns this does not imply a CP lift. The theorem's quotient hypothesis and finite-k conclusion do not certify an all-reference bath/Bob channel map. |
| Jenčová, [*Comparison of Quantum Channels and Statistical Experiments*, author PDF](https://www.mat.savba.sk/~jencova/pdf/isit.pdf) ([arXiv:1601.06370](https://arxiv.org/abs/1601.06370)) | Theorem 1 and its minimax proof: postprocessing deficiency is characterized by guessing probabilities with ancillary input systems, with a diamond-norm approximation term. It confirms the complete statistical comparison needed for B35.2. Comparing only ordinary input entropies, a scalar response curve, or low-order observables would not establish that CPTP factorization. |
| Winter, [*Tight Uniform Continuity Bounds for Quantum Entropies*, arXiv:1507.07775v6](https://arxiv.org/pdf/1507.07775) | Lemma 2 and Proposition 5. Conditional entropy continuity depends on the dimension of the conditioned quantum system but not its conditioning output, and quantum coupling controls nearby marginals. Neither result preserves the intersection of exact actual-Bob compatibility with an anti channel. It controls values once a nearby exact feasible marginal exists; it does not produce that marginal here. |
| Smith–Smolin, [*Additive Extensions of a Quantum Channel*, arXiv:0712.2471](https://arxiv.org/pdf/0712.2471) | §II definitions and flagged extensions. Degradable upper extensions bound full quantum/private capacity. This is the background capacity interface; it does not assert continuity or asymptotic tightness of the infimum over every exact extension. |

The direct derivations B35.5–28 are self-contained. No numerical optimization, low-dimensional rate envelope or special-code enumeration was used. The algebraic anticommuting example is an all-parameter theorem, not a numerical campaign. Independent audit35 reconstructed the canonical inverse/duality and exact comparison construction, and final-audited B35.20–26, including the optimized-\(\gamma\) strengthening and both value-continuity examples.

## B35.9 Conclusions and handoff

1. The generic small-residual-to-small-mixing route is structurally false without a condition controlling the actual fixed-\(J\) marginal geometry. B35.21 proves this even for faithful qubit Choi states and exact classical anti comparators.
2. For the actual canonical candidate, B35.10–17 replace an unweighted worst-eigenvalue estimate by a canonical deconvolution negativity gauge with an exact SDP dual. Its growing-\(n\) scale remains unproved; no exponential inverse estimate is promoted as progress.
3. B35.18–19 give an exact feasible collective canonical-based candidate by averaging with a Bob/bath common residual. B35.2 and B35.27 offer a sharper conditional factorization route. All actual Bob and reference marginals are preserved, and the exactification parameter is zero for these explicitly constructed pairs. Entropy retention is the remaining substantive test.
4. Fixed finite-dimensional relaxed values converge to exact values by compactness. An absolute dimension-free continuity modulus is false; normalized all-output exact-\(U_{\rm deg}\) continuity remains unproved and unrefuted. The robust \(Q\) certificate is not substituted for that statement.
5. There is no new certified original one-way rate, and no proof that \(U_{\rm deg}(K_n)-c_n=o(n)\). The sharp next requirement for this direction is an actual all-input comparison fraction \(a_n\) or a direct negative-part bound for \((Q_{J_n}^{-1}\otimes\operatorname{id})(\Theta_{RG})\), with entropy retention checked against a legal lower witness.

## B35.10 Final refinement: full-bath domination of the half-averaging family

There is an exact entropy refinement, and it strictly limits what the new canonical half-average can accomplish. In B35.18–19, embed \(T\) and \(L_0\) into orthogonal output sectors \(G_T\oplus G_0\), retaining a flag identifying the sector. The Bob map \(D\) produces only sector \(G_0\); \(\chi_T\) occupies only sector \(G_T\). The same symmetric witness has support on the two cross sectors \(G_TG_0\) and \(G_0G_T\), so the exact residual is
\[
\widehat L_T=\tfrac12 T\otimes|0\rangle\langle0|
+\tfrac12 L_0\otimes|1\rangle\langle1|,
\]
and
\[
S(R\mid G)_{\widehat L_T(\Phi)}
=\tfrac12S(R\mid G_T)_{T(\Phi)}+\tfrac12S(R\mid G_0)_{L_0(\Phi)}.
\tag{B35.29}
\]
There is no binary entropy penalty because the conditioning system retains the flag. Erasing the flag cannot lower conditional entropy.

Now take \(T=\mathcal E\), the **entire actual complement**, on its full output space. Since \(\Omega_{RBE}\) is pure,
\[
S(R\mid E)_\Omega=S(B)_\Omega-S(E)_\Omega=I_c(K,\pi).
\]
Consequently the exact anti residual
\[
\widehat L_{\rm full}=\tfrac12\mathcal E\otimes|0\rangle\langle0|
+\tfrac12L_0\otimes|1\rangle\langle1|
\]
gives
\[
\boxed{U_{\rm deg}(K)\le
\tfrac12\{I_c(K,\pi)+S(R\mid G_0)_{L_0(\Phi)}\}.}
\tag{B35.30}
\]
For the actual \(K_n\), use the permitted copied-orbit symmetrization to turn its Choi conditional entropy into the full-capacity extension value. All spaces in this display are finite and retain the actual bath; no auxiliary-size claim is made.

For every \(T=\Lambda_T\mathcal E\), the flagged half-average \(\widehat L_T\) is a CPTP output postprocessing of \(\widehat L_{\rm full}\): apply \(\Lambda_T\) only in flag sector 0 and leave sector 1 unchanged. The unflagged common-output half-average is a further postprocessing. Therefore
\[
\boxed{
S(R\mid G)_{(T+L_0)(\Phi)/2}
\ge\tfrac12\{I_c(K,\pi)+S(R\mid G_0)_{L_0(\Phi)}\}.
}
\tag{B35.31}
\]
This proves an **all-input, actual-model family domination**: the collective canonical half-average cannot beat the full-bath flagged construction with the same common \(L_0\). In this family, compressing the first bath branch only loses reference information. The statement is valid for arbitrary finite channels (with the uniform-Choi-to-capacity equality invoked only for the actual covariant \(K_n\)). It does not rule out direct anti-degradability of \(T_n\), the sharper retained-fraction construction B35.2, other collective exact factorizations, or the full exact \(U_{\rm deg}\) optimization.

The mechanism is a symmetric-side/flagged-extension construction; no literature priority or rate novelty is claimed. It was sent promptly to construction35, retention35 and root so that the exact canonical half-average is not mistaken for a new leading-rate advantage. This family-level domination is stronger than merely observing that its generic entropy bound has an unproved leading gap. It also applies to B35.2: there the common channel is \(L_{0,a}=aT+(1-a)\mathcal R_\gamma\), and the retained-fraction candidate is \((T+L_{0,a})/2\). Thus a fraction \(t>1/2\) alone does not evade the domination; it is useful only if it constructs a better common \(L_{0,a}\) than the old physical one.

For the unflagged canonical midpoint there is a precise excess ledger. Let \(X\) label its two mixture branches, and let \(\sigma_{RGX}\) be the flagged mixture. Write
\(H_{\rm can}=I(R:E)_\Omega-I(R:G)_{\tau_{\rm can}}=U_{\rm can}-I_c(K,\pi)\ge0\). Then
\[
S(R\mid G)_{(\tau_{\rm can}+\tau_0)/2}-U_{\rm full}
=\tfrac12H_{\rm can}+I(R:X\mid G)_\sigma\ge0.
\tag{B35.32}
\]
This identity follows by retaining the branch flag in the conditioning system and then using the definition of conditional mutual information. It cannot be improved by a small negative mixing correction.

For the actual model, this exact feasible full-bath construction returns a known leading upper rate. Put \(D=2^n\), \(d=\operatorname{Cat}(n/2)\), \(s_n=\log(D/d)=n-\log d\), and
\[
h_4(q)=h_2(q)+q\log3,
\qquad
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]
The physical clone residual has parameter \(\mu=\lambda'\), so \(f(p)=3(1-\mu)/4\). At the unrestricted maximally mixed physical input,
\[
I_c(\mathcal N_p^{\otimes n},I/D)=n[1-h_4(p)],
\quad
U_{0,\rm phys}=n[h_4(f(p))-1].
\]
Pauli covariance makes each reference-logarithm expectation input independent. Thus for either physical channel \(Y=\mathcal N_p^{\otimes n}\) or the corresponding physical degradable extension with complement \(L_0\),
\[
I_c(Y,V\pi V^\dagger)-I_c(Y,I/D)
=-D(Y(V\pi V^\dagger)\Vert Y(I/D))
+D(Y^c(V\pi V^\dagger)\Vert Y^c(I/D)).
\]
Both relative entropies lie in \([0,s_n]\) by DPI. Applying this to the two terms in B35.30 gives the explicit all-\(n\), all-\(0<p<1/4\) comparison
\[
\boxed{
\left|U_{\rm full}-\frac n2[h_4(f(p))-h_4(p)]\right|\le s_n=O(\log n).
}
\tag{B35.33}
\]
This is exactly the inherited response-window coarse converse's leading term (Historical_Tools_Audit H34), rather than a new upper rate. E audit35 independently verified B35.29–33, including the physical extension's covariance and the finite \(s_n\) comparison, and identified this historical connection. It gives a concrete stopping rule for the canonical midpoint with the fixed physical common channel. Leaving this leading bound requires a genuinely better common channel, direct anti-degradability of a more informative actual residual, or a different exact anti mechanism.

