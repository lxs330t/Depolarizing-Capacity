# Round 7 B: complete-code error geometry and a global Frobenius barrier

Date: 2026-10-19. Status: the identities and bounds below are proved. H, the original capacity, and any matching converse remain open. No new capacity endpoint is claimed.

## 1. Frozen physical model and arbitrary codes

Let
\[
\mathcal N_\eta(X)=\eta X+(1-\eta)\operatorname{Tr}(X)I_2/2,
\qquad \eta=11/15.
\]
Its Hermitian Pauli Kraus probabilities are \(w_I=4/5\) and \(w_X=w_Y=w_Z=1/15\). On \(L\) physical qubits use the product probabilities \(w_P\). Here \(L\) is a physical block length; it may equal \(n\), \(2n\), or \(4\ell\), and must not be confused with a logical input dimension.

Take **any** isometry \(U:\mathbb C^D\to(\mathbb C^2)^{\otimes L}\), with code projector \(\Pi=UU^\dagger\), \(\operatorname{Tr}\Pi=D\). The complete singlet problem is obtained by imposing \(\Pi\le P_{L,0}\); no permutation invariance, stabilizer form, local-singlet tensor-product structure, or small rank is assumed in Sections 1--5.

Write \(\pi_C=\Pi/D\), and purify it as
\[
|\Phi_C\rangle_{RB}=D^{-1/2}\sum_{a=1}^D|a\rangle_R U|a\rangle_B.
\]
The physical Stinespring isometry uses the orthonormal error basis \(\{|P\rangle_E\}\):
\[
W=\sum_P\sqrt{w_P}\,P U\otimes|P\rangle_E.
\]
Put \(\omega_{RE}=\operatorname{Tr}_B W\Phi_D W^\dagger\), \(\Gamma=\omega_E\), and
\[
\delta_C=I(R:E)_\omega,
\quad T_2(\pi_C)=\log_2D-2\delta_C.
\]
All entropies use base 2. Fixed output spin factors may be removed reversibly; every formula can instead be evaluated in the displayed uncompressed physical implementation, which avoids any ambiguity about the true complement.

## 2. Full reference Gram and common-code constraints

Define the error-overlap operators on the **same** logical code:
\[
M_{PQ}=U^\dagger Q^\dagger P U.
\]
Direct expansion of the purification gives the exact operator-valued Gram matrix
\[
\boxed{
\omega_{RE}=\frac1D\sum_{P,Q}\sqrt{w_Pw_Q}\,
M_{PQ}^{\mathsf T}\otimes|P\rangle\langle Q|,
\qquad
\Gamma_{PQ}=\frac{\sqrt{w_Pw_Q}}D\operatorname{Tr}M_{PQ}.
}
\tag{2.1}
\]
The transpose is in the purification basis \(\{|a\rangle\}\). In particular
\[
\boxed{\delta_C=D_{\mathrm{rel},2}(\omega_{RE}\Vert\pi_R\otimes\Gamma).}
\tag{2.2}
\]
Here \(D_{\mathrm{rel},2}\) denotes ordinary Umegaki relative entropy **with logarithm base 2**, not the order-two Rényi divergence. In the approximate-QEC literature this same Gram-matrix quantity is Zhao--Liu's AQEC relative entropy \(S(\Lambda+B\Vert\Lambda)\): their Lemma 1, Eq. (10), proves \(\delta_C=\log D-I_c\). We use that known identity, rather than claiming a new physical quantity.

These are not independent variables. They obey positivity, \(\Pi^2=\Pi=\Pi^\dagger\), the exact Pauli multiplication/commutation relations, and, in the singlet problem,
\[
J_a\Pi=0,\qquad J_a=\frac12\sum_{i=1}^L\sigma_i^a,
\quad a=x,y,z.
\tag{2.3}
\]
One must preserve these common-projector constraints in any relaxation. Averaging moments under a symmetry group can be legitimate for a relaxation; averaging the physical code state and declaring the entropy objective unchanged is not justified by covariance.

Complete dephasing of \(E\) in this particular error basis gives
\[
(\operatorname{id}_R\otimes\mathcal D_E)(\omega_{RE})
=\pi_R\otimes\sum_Pw_P|P\rangle\langle P|.
\tag{2.4}
\]
Thus all the leakage is erased by that operation. Classical error-weight probabilities alone do not lower-bound \(\delta_C\).

## 3. Exact weighted KL variance and the two purities

For Hermitian Pauli representatives \(R\), modulo phases, define
\[
A_R=\frac{|\operatorname{Tr}(\Pi R)|^2}{D^2},
\qquad B_R=\frac{\operatorname{Tr}(\Pi R\Pi R^\dagger)}D.
\tag{3.1}
\]
Compression and the Hilbert--Schmidt Cauchy inequality show
\[
B_R-A_R=\frac1D\left\|U^\dagger RU-
\frac{\operatorname{Tr}(\Pi R)}D I_D\right\|_2^2\ge0.
\tag{3.2}
\]
Let \(v=w*w\) be convolution on the Pauli group modulo phases. Since only squared magnitudes enter, phases in \(Q^\dagger P\) cancel. On one site,
\[
v_I=(4/5)^2+3(1/15)^2=49/75,
\]
\[
v_X=v_Y=v_Z=2(4/5)(1/15)+2(1/15)^2=26/225.
\tag{3.3}
\]
These are exactly the probabilities of \(\mathcal N_\eta^2=\mathcal N_{\eta^2}\).

Define the complete weighted pair-product KL variance
\[
\begin{aligned}
\varepsilon_C
&=\frac1D\sum_{P,Q}w_Pw_Q
\left\|U^\dagger Q^\dagger PU-
\frac{\operatorname{Tr}(\Pi Q^\dagger P)}D I_D\right\|_2^2\\
&=\sum_Rv_R(B_R-A_R).
\end{aligned}
\tag{3.4}
\]
This includes **all errors and all degeneracy**, without a low-weight truncation. It has precisely the Frobenius structure used in generalized weight-enumerator AQEC constraints. Since it uses products \(E_Q^\dagger E_P\), care is needed when comparing conventions: it corresponds to the original channel's KL pair products, or to the generalized enumerators of the convolution Kraus set \(\{\sqrt{v_R}R\}\). It is not an assertion that every author defines operational approximate recovery error by this same quantity.

Expanding (2.1) gives
\[
\boxed{
\operatorname{Tr}\omega_{RE}^2=\frac1D\sum_Rv_R B_R
=\operatorname{Tr}[\mathcal N_\eta^{\otimes L}(\pi_C)^2],
\quad
\operatorname{Tr}\Gamma^2=\sum_Rv_R A_R.
}
\tag{3.5}
\]
The first equality also follows because the global \(RBE\) state is pure. The matrix \(\sigma=\pi_R\otimes\Gamma\) satisfies
\[
\operatorname{Tr}(\omega_{RE}\sigma)=\operatorname{Tr}\sigma^2
=D^{-1}\operatorname{Tr}\Gamma^2.
\]
Consequently
\[
\boxed{
\|\omega_{RE}-\pi_R\otimes\Gamma\|_2^2
=\varepsilon_C/D,
\qquad
\varepsilon_C=D\operatorname{Tr}[\mathcal N_\eta^{\otimes L}(\pi_C)^2]
-\operatorname{Tr}\Gamma^2.
}
\tag{3.6}
\]
These identities separate the two issues: enumerators determine exact second moments, whereas the target is a relative entropy of full matrices.

The usual weight sums \(A_j=\sum_{|R|=j}A_R\), \(B_j=\sum_{|R|=j}B_R\) obey
\[
A_0=B_0=1,\quad B_j\ge A_j\ge0,
\quad\sum_jA_j=2^L/D,\quad\sum_jB_j=2^LD,
\]
and the normalized quantum MacWilliams identity
\[
B(x,y)=\frac D{2^L}A(x+3y,x-y).
\tag{3.7}
\]
For a singlet code, \(\Pi\sigma_i^a\Pi=0\), so \(A_1=B_1=0\). These constraints retain arbitrary degenerate codes; replacing them by error orthogonality would exclude valid codes.

## 4. Global theorem: this weighted Frobenius defect is automatically small

**Theorem 4.1 (all codes, all block lengths).** For every \(D\)-dimensional code in \(L\) physical qubits,
\[
\boxed{
0\le\varepsilon_C
\le \left(\frac D{2^L}\right)^{\kappa},
\qquad \kappa=\frac{1-\eta^2}{1+\eta^2}=\frac{52}{173}.
}
\tag{4.1}
\]
In particular, for every fixed \(r<1\), all codes with \(D\le2^{rL}\) satisfy
\[
\varepsilon_C\le2^{-\kappa(1-r)L}.
\tag{4.2}
\]
This theorem does not assume the code is singlet, stabilizer, or approximately correctable.

**Proof.** Use normalized Schatten norms
\[
\|X\|_{p,\mathrm{norm}}=(2^{-L}\operatorname{Tr}|X|^p)^{1/p}.
\]
The quantum depolarizing hypercontractivity theorem of Montanaro--Osborne, or King's Corollary 2, states
\[
\|\mathcal N_\eta^{\otimes L}(X)\|_{q,\mathrm{norm}}
\le\|X\|_{p,\mathrm{norm}}
\quad\text{if}\quad
1<p\le q,\quad \eta\le\sqrt{\frac{p-1}{q-1}}.
\tag{4.3}
\]
Apply it to the physical code projector \(X=\Pi\), with \(q=2\) and \(p=1+\eta^2\). There is **no reference system** in this application, so complete hypercontractivity is not being assumed. Since \(\Pi^p=\Pi\),
\[
\left[2^{-L}\operatorname{Tr}\mathcal N_\eta^{\otimes L}(\Pi)^2\right]^{1/2}
\le(D/2^L)^{1/p}.
\]
Therefore
\[
\begin{aligned}
D\operatorname{Tr}\mathcal N_\eta^{\otimes L}(\pi_C)^2
&=D^{-1}\operatorname{Tr}\mathcal N_\eta^{\otimes L}(\Pi)^2\\
&\le\frac{2^L}{D}(D/2^L)^{2/p}
=(D/2^L)^{2/p-1}.
\end{aligned}
\]
Because \(2/p-1=(1-\eta^2)/(1+\eta^2)\), subtracting \(\operatorname{Tr}\Gamma^2\ge0\) in (3.6) proves (4.1). \(\square\)

**Corollary 4.2 (automatic exponential smallness throughout the nonnegative-score flat-code region).** Every flat code with \(T_2(\pi_C)\ge0\) satisfies
\[
\boxed{\varepsilon_C<2^{-52L/519}.}
\tag{4.5}
\]
This follows by combining Theorem 4.1 with agent D's actual-channel entropy bound, whose short proof is included here to make the corollary self-contained. Set
\[
h=H(4/5,1/15,1/15,1/15),\quad
D_A=L-\log_2D,\quad D_B=L-S(B),\quad D_E=Lh-S(E).
\]
The environment's diagonal is the product error distribution, so these are exactly the input/output relative entropies against the outputs of \(I_{2^L}/2^L\). Data processing gives \(D_E\le D_A\), and \(D_B\ge0\). Hence
\[
T_2=L(1-2h)+D_A-2D_B+2D_E
\le L(4-2h)-3\log_2D.
\]
Moreover
\[
h-1=\frac15\log_2\frac{9375}{8192}>0
\]
is an exact integer comparison. Thus \(T_2\ge0\) forces
\(\log_2D\le L(4-2h)/3<2L/3\). Substitute this in (4.1):
\[
\varepsilon_C\le2^{-\kappa(L-\log_2D)}
<2^{-\kappa L/3}=2^{-52L/519}.
\]
Consequently this quadratic KL quantity is exponentially small for **every flat code that can compete with a pure input's zero score**, not only for a selected product code. It neither screens good from bad candidate codes nor lower-bounds their leakage at the extensive scale. This is a proved limitation of using this quantity as a direct dimension-free entropy substitute; it does not exclude using full higher-order enumerator constraints in a more refined converse.

**Meaning for H.** A small value of this complete, actual-noise-weighted Frobenius defect cannot certify that the code has small von Neumann leakage. It is automatically tiny for all fixed-rate code candidates below rate one. Conversely, an LP lower bound on this same unnormalized defect, followed only by ordinary Hilbert--Schmidt/Pinsker conversion, does not supply the required extensive entropy lower bound. Relative spectral normalization is essential. This does not rule out other uses of enumerators or all high-degree moment constraints.

For completeness, the one-error version
\(\varepsilon_C^{(1)}=\sum_Rw_R(B_R-A_R)\)
obeys the analogous bound
\[
\varepsilon_C^{(1)}\le(D/2^L)^{(1-\eta)/(1+\eta)}
=(D/2^L)^{2/13}.
\tag{4.4}
\]
Indeed \(\sum_Rw_RB_R=D\operatorname{Tr}[\pi_C\mathcal N_\eta^{\otimes L}(\pi_C)]
=D\operatorname{Tr}[\mathcal N_{\sqrt\eta}^{\otimes L}(\pi_C)^2]\), and apply (4.3) to \(\mathcal N_{\sqrt\eta}\). This is a detection-style Kraus variance; it must not be conflated with a recovery fidelity.

## 5. Exact entropy interpretation: conditional error-label distinguishability

Introduce a new **classical** error label \(Z\), distinct from the actual coherent environment \(E\):
\[
\Xi_{ZRB}=\sum_Pw_P|P\rangle\langle P|_Z
\otimes|\psi_P\rangle\langle\psi_P|_{RB},
\quad |\psi_P\rangle=(I_R\otimes P)|\Phi_C\rangle.
\tag{5.1}
\]
Every conditional \(RB\) state is pure. The corresponding Bob states \(P\pi_CP^\dagger\) all have entropy \(\log_2D\). Thus
\[
\begin{aligned}
I(Z:RB)_\Xi&=S(RB)=S(E),\\
I(Z:B)_\Xi&=S(B)-\log_2D.
\end{aligned}
\]
The chain rule proves
\[
\boxed{
\delta_C=I(Z:R\mid B)_\Xi
=\chi(\{w_P,\psi_P^{RB}\})-
\chi(\{w_P,P\pi_CP^\dagger\}).
}
\tag{5.2}
\]
This identity is also valid for any nonuniform logical input, replacing \(\log D\) by its input entropy. It does not contradict (2.4): \(Z\) is used in a different classical extension of the Bob/reference output, not as an input-dependent record obtained by measuring \(E\).

For product physical noise, write \(Z=(Z_1,\ldots,Z_L)\). Then
\[
\delta_C=\sum_{i=1}^L I(Z_i:R\mid BZ_{<i})_\Xi.
\tag{5.3}
\]
Past known Paulis can be undone on Bob's system. Consequently each term equals the increment in true leakage when site \(i\) is additionally noised while later sites are already noised and earlier ones remain noiseless. Every increment is nonnegative. Since \(Z_i\) is classical,
\[
0\le I(Z_i:R\mid BZ_{<i})\le H(Z_i)
=h_2(1/5)+(1/5)\log_2 3.
\tag{5.4}
\]
**This is an exact reduction for adding one noisy physical qubit.** It does not assert a uniform positive lower bound on every increment: code degeneracy and conditioning can hide information at selected sites. To prove H one needs an aggregate control of these increments for arbitrary large joint code subspaces, compared with optimally reselected local codes.

## 6. Strict actual-singlet family: vanishing Frobenius defect with linear leakage

This section uses a small block only as a counterexample to an invalid norm-to-entropy inference. It is not an extension of the \(K_4\) plateau program.

Let \(C_0=M_{4,0}\), \(D_0=2\), and let \(\Pi_0\) be its full projector. Its exact normalized weight enumerators are
\[
A(x,y)=x^4+2x^2y^2+5y^4,
\]
\[
B(x,y)=x^4+10x^2y^2+8xy^3+13y^4.
\tag{6.1}
\]
The attached pure-Python certificate constructs \(\Pi_0\) from two unnormalized pair-singlet vectors, checks \(\Pi_0^2=\Pi_0\), \(\operatorname{Tr}\Pi_0=2\), \(J_a\Pi_0=0\), enumerates every Pauli, and verifies (6.1) without floating point or imported old-round code.

Equations (3.5) yield
\[
b:=\operatorname{Tr}\omega_{RE,0}^2
=\operatorname{Tr}\mathcal N^{\otimes4}(\pi_{C_0})^2
=\frac{127927157}{1025156250},
\]
\[
g:=\operatorname{Tr}\Gamma_0^2
=\frac{498449129}{2562890625}.
\tag{6.2}
\]
Now take \(C_\ell=C_0^{\otimes\ell}\). It is a legitimate \(D=2^\ell\)-dimensional subspace of the **complete** global singlet \(M_{4\ell,0}\). On the flat product input, both \(\omega_{RE}\) and \(\Gamma\) factor. Hence
\[
\boxed{
\varepsilon_{C_\ell}=(2b)^\ell-g^\ell
=\left(\frac{127927157}{512578125}\right)^\ell
-\left(\frac{498449129}{2562890625}\right)^\ell
<4^{-\ell}.
}
\tag{6.3}
\]

Nevertheless the genuine leakage is extensive. Expand the four physical depolarizers as
\[
\mathcal N_\eta=\eta\operatorname{id}+(1-\eta)\mathcal R_2.
\]
Every state supported on \(M_{4,0}\), including every code matrix element with a reference, has one-site reduced operator \(\operatorname{Tr}(X)I_2/2\). Thus every replacement term retaining zero or one physical site acts as the same constant channel \(\mathcal R_{16}\) on the logical input. Their total probability is
\[
\beta=(1-\eta)^4+4\eta(1-\eta)^3
=\frac{1024}{16875}.
\tag{6.4}
\]
The restricted channel consequently has an exact convex decomposition
\[
K_4=\beta\mathcal R_{16}+(1-\beta)\mathcal M.
\tag{6.5}
\]
Choose a dilation with a branch label. On the constant branch the environment contains the whole logical input, so on \(\Phi_2\) it has mutual information \(2\) bits with \(R\). Dephasing the branch label is an environment channel; its probabilities are input-independent. Data processing and nonnegativity of the other conditional mutual information give
\[
\delta_{C_0}\ge2\beta=\frac{2048}{16875}.
\]
All Stinespring complements are related by an isometry on their support, so this lower bound applies to the Pauli complement as well. Additivity of mutual information for the displayed product state gives
\[
\boxed{
\delta_{C_\ell}=\ell\delta_{C_0}
\ge\frac{2048}{16875}\ell,
\qquad \varepsilon_{C_\ell}<4^{-\ell}.
}
\tag{6.6}
\]
No previously reported positive-capacity endpoint, numerical optimizer, or old certificate is used in this proof. The code has rank exponential in physical length and lies inside the actual complete-singlet model.

This is a strict obstruction to identifying small weighted Frobenius KL defect with small entropy leakage without a dimension-sensitive normalization. It is not a counterexample to H, and these inputs need not optimize \(T_2\).

## 7. The remaining bridge, stated without a false norm implication

After the input spectral-normal-form reduction, the relevant unknown can be posed for arbitrary joint code projectors
\(\Pi\le P_{n,0}\otimes P_{n,0}\), \(D=\operatorname{Tr}\Pi\): prove
\[
\boxed{
D_{\mathrm{rel},2}(\omega_{REF}\Vert\pi_R\otimes\omega_{EF})
\ge\frac{\log_2D-2a_n-e_n}{2},
}
\tag{7.1}
\]
up to the separately certified \(O(\log n)\) spectral-normal-form cost. Every matrix in (7.1) is fixed by the actual weighted error overlaps (2.1) of the same \(\Pi\).

The proved theorem (4.1) shows why an **unwhitened degree-two relaxation** does not close (7.1). A candidate improvement must control the relative spectral geometry of \(\omega\) and \(\sigma=\pi_R\otimes\Gamma\), or an equivalent entropy/conditional-error-distinguishability quantity, with all code constraints kept. For example the Petz collision divergence satisfies
\[
D_{\mathrm{rel},2}(\omega\Vert\sigma)
\le\log_2\operatorname{Tr}(\omega^2\sigma^+),
\tag{7.2}
\]
when supports are compatible. Its direct inequality points the wrong way for a leakage converse: a large whitened second moment alone still does not prove a large \(\delta_C\).

A complete state-polynomial moment hierarchy can retain \(\Pi^2=\Pi\), Pauli relations, singlet equations, and all common-code moments. Existing exact-code SDP hierarchies do not automatically furnish a uniform-in-\(n\) entropy estimate or an effective level sufficient for (7.1). This uniform entropy bridge, rather than construction of additional finite \(K_n\) matrices, is the central open task for this route.

## 8. Primary literature and exact applicability

1. Y. Ouyang and C.-Y. Lai, **Linear programming bounds for quantum channels acting on quantum error-correcting codes**, arXiv:2108.04434, published as **Linear Programming Bounds for Approximate Quantum Error Correction Over Arbitrary Quantum Channels**, IEEE TIT 68, 5234 (2022). Primary PDF: https://arxiv.org/pdf/2108.04434 . Lemma 1 and Definition 2 use Frobenius deviations of compressed operators; the auxiliary enumerator retains complete projector coefficients. This is an algebraic tool, not already a dimension-free mutual-information bound.
2. A. Montanaro and T. J. Osborne, **Quantum boolean functions**, arXiv:0810.2435, Chicago J. Theor. Comput. Sci. (2010). Primary PDF: https://arxiv.org/pdf/0810.2435 . Its depolarizing hypercontractivity theorem covers the range used in (4.3).
3. C. King, **Hypercontractivity for semigroups of unital qubit channels**, arXiv:1210.8412, CMP 328, 285--301 (2014). Primary PDF: https://arxiv.org/pdf/1210.8412 . Corollary 2, Eq. (17), gives the normalized Schatten contraction used exactly in Theorem 4.1. No ancillary-system version is needed here.
4. P. Shor and R. Laflamme, **Quantum Analog of the MacWilliams Identities for Classical Coding Theory**, arXiv:quant-ph/9610040, PRL 78, 1600 (1997), https://arxiv.org/abs/quant-ph/9610040 . Source of the two quantum enumerators and the transform (3.7).
5. E. Rains, **Quantum Weight Enumerators**, arXiv:quant-ph/9612015, https://arxiv.org/abs/quant-ph/9612015 ; and **Quantum shadow enumerators**, arXiv:quant-ph/9611001, https://arxiv.org/abs/quant-ph/9611001 . Additional positivity may strengthen projector geometry but does not remove the entropy bridge by itself.
6. G. Anglès Munné, A. Nemec, F. Huber, **SDP bounds on quantum codes**, arXiv:2408.10323v2, https://arxiv.org/html/2408.10323v2 . General non-stabilizer code existence is treated by a complete state-polynomial SDP hierarchy. The smaller Terwilliger relaxations and distance constraints are not automatically a capacity converse.
7. G. Anglès Munné and F. Huber, **SDP bounds on quantum codes: rational certificates**, arXiv:2603.19901, https://arxiv.org/html/2603.19901v1 . Relevant to turning finite feasibility/nonexistence computations into exact certificates. It does not establish H.
8. R. Misawa, **Quantizing Delsarte Theory**, arXiv:2610.09900, https://arxiv.org/abs/2610.09900 . Abstract-level screening only: quantum association schemes and noncommutative Schur products are relevant to structured relaxations. Full text was not retrievable in this session, so no theorem from this article is used.
9. Y. Zhao and D. E. Liu, **Extracting Error Thresholds through the Framework of Approximate Quantum Error Correction Condition**, arXiv:2312.16991v2, Phys. Rev. Research 6, 043258 (2024), https://arxiv.org/pdf/2312.16991 . Their Lemma 1, Eq. (10), identifies the Gram relative entropy with \(\log D-I_c=\delta_C\). Their recovery theorem distinguishes a fixed code dimension from a growing one: \(\delta_C\to0\) suffices for recovery fidelity tending to one, whereas growing-dimension recovery fidelity tending to one forces only \(\delta_C/\log D\to0\) through their converse continuity bound. Their warning about tiny KL matrix elements is consistent with, but not identical to, the all-code Frobenius theorem proved here.

## 9. Reproducibility

Run `python research_round7/geometry/certify_complete_code_geometry.py` from the project root. It uses only the standard library, exact integers, `Fraction`, and binomial coefficients. It verifies all finite rational constants, all 256 four-site Paulis, the singlet projector and its single-site compression, MacWilliams coefficients, both purity formulas, 128 tensor-power inequalities, and the rational hypercontractivity exponents. It writes `complete_code_geometry_certificate.json`.

The certificate does not replace the analytic proof of quantum hypercontractivity or the all-\(L\) derivation; those are explicitly imported from the primary theorem and proved consequences above.
