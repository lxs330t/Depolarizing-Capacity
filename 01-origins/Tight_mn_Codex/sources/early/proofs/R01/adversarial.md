# Independent adversarial audit: depolarizing-capacity round

Date: 2026-10-16. Role C. The noise parameter throughout is **total Pauli error**:

\[
\mathcal D_q(X)=(1-q)X+\frac q3\sum_{j=x,y,z}\sigma_jX\sigma_j,
\quad \eta=1-\frac{4q}{3},\quad a=1-4q,\quad0\le q\le\tfrac14.
\]

This report proves structural identities and counterexamples, closes the one-copy optimization at the chosen point, and independently audits the team's finite certificates. It does **not** prove the requested tight capacity formula or establish literature priority. Small-block numerical checks alone are evidence for implementation correctness only; the later sections distinguish those checks from exact and interval certificates.

The latest independently audited conclusions are \(C_1(\mathcal D_{1/5})=0\), \(C_{1000}(\mathcal D_{1/5})>2\times10^{-9}\), and
\[
2\times10^{-12}<Q(\mathcal D_{1/5})<0.10698,
\qquad\forall n,\omega:\ \mathcal L_n(\omega)>0.09302\,n.
\]
Earlier numerical bounds retained below are superseded by Sections 11–12.

## 1. Exact loss identity and a sharper branch decomposition

Let an arbitrary state \(\omega_{A^n}\) be purified by \(R\), let \(f_n(\omega)=I_c(\omega,\mathcal D_q^{\otimes n})\), and let

\[
\mathcal D_q=a\,\mathrm{id}+(1-a)\mathcal D_{1/4}.
\]

For each subset \(T\subseteq[n]\), use the identity on \(T\) and \(\mathcal D_{1/4}\) on \(S=T^c\); denote this branch by \(\mathcal N_T\). Its probability is \(p_T=a^{|T|}(1-a)^{n-|T|}\). Store \(T\) in a classical register. The chain rule for conditional entropy gives

\[
f_n(\omega)=\sum_Tp_T I_c(\omega,\mathcal N_T)-I(R:T\mid B^n).
\]

This statement uses a classical **output extension**. The environment of the unflagged channel need not be the classical mixture of the branch environments; treating it as such would omit the conditional mutual information.

There is an exact and useful refinement of the branch bound:

\[
I_c(\omega,\mathcal N_T)
=I_c(\omega_S,\mathcal D_{1/4}^{\otimes |S|})+S(A_T\mid B_S).
\]

Both coherent informations on the right and left use the same environment \(E_S\): subtract \(S(E_S)\) from \(S(B_SA_T)=S(B_S)+S(A_T\mid B_S)\). Consequently

\[
|T|-I_c(\omega,\mathcal N_T)
=\underbrace{|T|-S(A_T\mid B_S)}_{\ge0}
+\underbrace{[-I_c(\omega_S,\mathcal D_{1/4}^{\otimes |S|})]}_{\ge0}.
\]

The second inequality follows from antidegradability. Thus the proposed loss can be written as the sum of three nonnegative contributions:

\[
\mathcal L_n(\omega)=\mathbb E_T[|T|-S(A_T\mid B_S)]
+\mathbb E_T[-I_c(\omega_S,\mathcal D_{1/4}^{\otimes|S|})]
+I(R:T\mid B^n),
\]

\[
\boxed{f_n(\omega)=na-\mathcal L_n(\omega).}
\]

The identity alone recovers the established linear no-cloning bound. A new upper bound requires a uniform positive lower bound on this **joint** loss, beyond its manifest nonnegativity.

For the universal-cloner dilation of the antidegradable endpoint, write the pure state as \(R_SB_SB'_SF_S\), with \(R_S\) purifying \(\omega_S\) and \(B_S\leftrightarrow B'_S\) symmetric. Then

\[
-I_c(\omega_S,\mathcal D_{1/4}^{\otimes |S|})
=\frac12 I(R_S:F_S\mid B'_S).
\]

Indeed the conditional mutual information equals
\(2[S(B'_SF_S)-S(B'_S)]\) by purity and exchange symmetry. Here \(R_S\) generally includes \(A_T\); replacing it by the original \(R\) is incorrect.

## 2. Two exact one-step formulas; a local increment can be positive at zero capacity

Apply the first \(n-1\) channel uses to the purification, leaving \(A_n\) untouched. The resulting pure state is on \(R A_n B_{<n}E_{<n}\). Let

\[
\Delta_n(\omega)=f_n(\omega)-f_{n-1}(\omega_{A^{n-1}}).
\]

Because \(f_{n-1}=-S(RA_n\mid B_{<n})\), while \(f_n=-S(R\mid B^n)\), the entropy chain rule gives

\[
\begin{aligned}
\Delta_n
&=S(A_n\mid R B_{<n})+I(R:B_n\mid B_{<n})\\
&=-S(A_n\mid E_{<n})+I(R:B_n\mid B_{<n}).
\end{aligned}
\]

Alternatively, compare the final noisy channel with an identity use and use its Stinespring isometry:

\[
\Delta_n=S(A_n\mid B_{<n})-I(R:E_n\mid B^n).
\]

All conditional mutual informations are evaluated on the appropriate pre- or post-last-channel state. Strong subadditivity and the qubit dimension imply the fixed-input bound

\[
\boxed{-1\le\Delta_n(\omega)\le1.}
\]

This is a dimension bound, not a new noise-dependent capacity converse. The identities locate the quantum memory that a stronger reduction has to retain.

**Shortest counterexample to a pointwise nonpositive-increment converse.** Set \(q=1/4,n=2\) and let the full encoder input be a pure Bell state across the two uses. Pure input always has coherent information zero, whereas its first-qubit marginal is maximally mixed and has

\[
I_c(I/2,\mathcal D_{1/4})
=1-H(3/4,1/12,1/12,1/12)
=-0.2075187496394218\ldots.
\]

Thus \(\Delta_2=0.2075187496394218\ldots>0\), although the channel and every tensor power have zero quantum capacity. Any reduction demanding \(\Delta_n(\omega)\le0\) for every input at the antidegradable endpoint is false. Optimizing the old marginal independently is not the same operation as deleting a subsystem of the optimizing full input.

## 3. Exact failure of pointwise one-site loss tensorization

For the same two-qubit pure Bell input, \(f_2=0\), and both one-qubit marginals equal \(I/2\). At \(q=1/5\),

\[
\mathcal L_2=2a=0.4,
\qquad
\sum_{i=1}^2\mathcal L_1(\omega_{A_i})
=2[a-I_c(I/2,\mathcal D_{1/5})]
=0.4778411900631868\ldots.
\]

Therefore

\[
\mathcal L_n(\omega)\ge\sum_i\mathcal L_1(\omega_{A_i})
\]

is false, even at the requested test point \(q=1/5\). At \(q=1/4\), the left side is zero and the right side is \(0.4150374992788436\ldots\). This counterexample does not require knowing the optimized one-shot coherent information.

For optimized losses \(\ell_n=\inf_\omega\mathcal L_n(\omega)\), the exact identity and product inputs instead give

\[
\ell_{n+m}\le\ell_n+\ell_m.
\]

An all-block converse needs a separate, explicit lower certificate. Defining its value by \(\inf_n\ell_n/n\) simply renames the unknown capacity.

## 4. No strict entropy-proportional lower bound on the antidegradable term

Consider the classical repetition mixture

\[
\omega_n=\tfrac12|0^n\rangle\langle0^n|+\tfrac12|1^n\rangle\langle1^n|,
\qquad S(\omega_n)=1.
\]

On computational-basis inputs, \(\mathcal D_{1/4}\) is the classical binary symmetric channel with crossover probability \(u=1/6\). Let \(X\in\{0,1\}\) index the two pure input codewords, and let \(Y^n\) be Bob's computational-basis output. For a pure-state ensemble,

\[
I_c(\omega_n,\mathcal D_{1/4}^{\otimes n})=\chi(X:B^n)-\chi(X:E^n).
\]

The environment Holevo information is at most \(H(X)=1\); antidegradability gives the opposite ordering \(\chi(X:E^n)\ge\chi(X:B^n)\). Bob's majority decoder has exponentially small error \(e_n\), so Fano's inequality gives

\[
0\le-I_c(\omega_n,\mathcal D_{1/4}^{\otimes n})
\le H(X\mid Y^n)\le h_2(e_n)\longrightarrow0.
\]

For odd \(n\),

\[
e_n=\sum_{j>(n/2)}\binom nj(1/6)^j(5/6)^{n-j}
\le e^{-2n/9}.
\]

Hence no fixed \(\kappa>0\) can satisfy
\(-I_c(\omega,\mathcal D_{1/4}^{\otimes n})\ge\kappa S(\omega)\) for every \(n,\omega\).

This is not merely a subextensive loophole. Choose any sequence of computational-basis classical codes of rate
\(0<R<1-h_2(1/6)=0.3499775783516458\ldots\)
and decoding error \(e_n\to0\), and let \(\omega_n\) be their uniform mixture. Then \(S(\omega_n)=\log M_n=Rn+o(n)\), but

\[
0\le-I_c(\omega_n,\mathcal D_{1/4}^{\otimes n})
\le h_2(e_n)+e_n\log(M_n-1)=o(n).
\]

This does not defeat the **joint** loss: for classical codes, the conditional-entropy deficit or the hidden-flag term can compensate. It rules out forcing an extensive loss from the antidegradable term alone. Conversely, a maximally mixed product input makes \(|T|-S(A_T\mid B_S)=0\) in every branch, so that term alone also cannot control input entropy. Pure inputs make the hidden-flag conditional mutual information zero.

## 5. Resource reduction is not closure of the unassisted feasible cone

For Bell-error test functions, the algebraic contraction is

\[
(T_qf)(w)=(1-q)f(w)+qf(w+1).
\]

It contracts an actual entangled pair \(\rho_q\); it is not an LOCC-free marginalization. There is a minimal counterexample using a genuine one-way protocol, with no SDP relaxation:

* For \(n=1,K=2\), output the input pair unchanged. Its Bell-test function is \(f=(1,0)\), hence feasible.
* Contracting the pair gives the \(n=0\) scalar \(T_qf=1-q\).
* A zero-resource LOCC protocol can only prepare a separable output, whose Bell overlap is at most \(1/2\).

Therefore \(T_q\mathcal C^{\rightarrow}_{1,2}\not\subseteq\mathcal C^{\rightarrow}_{0,2}\) whenever \(q<1/2\), including \(q=1/5\) and \(q=1/4\). A valid recurrence must track the resource or a boundary memory.

## 6. PPT is genuinely too large for the target operation class

The exact three-copy example in the prior analysis survives independent rational checks:

\[
f=(1,8/9,1/9,0),\qquad
A_3=\frac18\begin{pmatrix}
1&3&3&1\\-1&1&5&3\\1&-5&3&9\\-1&9&-27&27
\end{pmatrix},
\]

\[
A_3f=(1/2,1/18,-7/18,1/2).
\]

It satisfies \(0\le f\le1\), \(\|A_3f\|_\infty\le1/2\), so is feasible for the PPT Bell-fidelity relaxation at \(K=2\). At \(q=1/4\), its objective is exactly \(13/16\).

The actual noisy Bell state at \(q=1/4\) has a symmetric extension on Bob, supplied by the universal cloner. Tensor powers remain extendible, and forward LOCC preserves extendibility. Every \(K\)-dimensional output therefore obeys

\[
2F\le\|\Phi_{AB}\otimes I_{B'}+\Phi_{AB'}\otimes I_B\|_\infty
=1+1/K.
\]

For \(K=2\), one-way fidelity is at most \(3/4<13/16\). This is a concrete operation-cone obstruction; exact Krawtchouk algebra does not close the one-way problem by itself. The extension bound suffices for zero capacity here but is not a statement that fidelity tends to zero at all positive rates.

## 7. One-qubit coherent-information formula and numerical checks

For a qubit input of Bloch length \(r\in[0,1]\), the output eigenvalues are \((1\pm\eta r)/2\). The complementary eigenvalues are

\[
\frac{1-2q/3\pm\sqrt{\eta^2+4(q/3)(1-q)r^2}}2,
\qquad \frac q3(1+r),\quad\frac q3(1-r).
\]

This reduces one-copy optimization to a scalar problem but does **not**, by itself, prove that only the maximally mixed or pure endpoints optimize it. The script checks these eigenvalues against an independently constructed Kraus complement. In particular pure inputs give \(I_c=0\) for every \(q\), not a negative value. The next subsection supplies the missing optimization proof at the precise test point.

### 7.1 A complete analytical certificate: \(C_1(\mathcal D_{1/5})=0\)

Set

\[
p=1/15,\quad w=13/15,\quad\eta=11/15,\quad c=11/13,\quad b=48/169=1-c^2,
\]

and write \(h(y)=h_2((1+y)/2)\). The complementary channel splits into two blocks of traces \(w\) and \(2p\). Therefore, with \(x=r^2\),

\[
F(x):=I_c(r=\sqrt x)
=h(\eta\sqrt x)-h_2(2p)-w h(\sqrt{c^2+bx})-2p h(\sqrt x).
\]

Use the convergent power series

\[
h(\sqrt y)=1-\frac1{\ln2}\sum_{k=1}^{\infty}\frac{y^k}{2k(2k-1)},\qquad 0\le y\le1.
\]

Expanding the positive binomial series gives

\[
F(x)=F(0)+\frac1{\ln2}\sum_{j=1}^{\infty}d_jx^j,
\]

\[
d_j=w b^j\sum_{k=j}^{\infty}
\frac{\binom kj c^{2(k-j)}}{2k(2k-1)}
+\frac{2p-\eta^{2j}}{2j(2j-1)}.
\]

Every coefficient \(d_j\) for \(j\ge2\) is strictly positive. For \(j\ge4\), this follows from

\[
2p-\eta^8=\frac{127359869}{2562890625}>0.
\]

For \(j=2,3\), retain only \(k\le4\) in the positive infinite sum to obtain the exact lower bounds

\[
d_2\ge\frac{448924224071}{266838068542500}>0,
\qquad
d_3\ge\frac{140729831080991}{150096413555156250}>0.
\]

Thus \(F\) is convex on \([0,1]\): its first-order coefficient can have either sign, while all higher-order terms are nonnegative multiples of convex monomials. The power series at \(x=1\) is convergent; alternatively continuity extends the convexity from \([0,1)\) to the endpoint. Its maximum is attained at \(x=0\) or \(x=1\).

At \(x=1\), the input is pure and \(F(1)=0\). At \(x=0\),

\[
F(0)=1-H(4/5,1/15,1/15,1/15)<0,
\]

because

\[
5H(4/5,1/15,1/15,1/15)
=\log_2[(5/4)^4\cdot15]
=\log_2(9375/256)>5
\]

is exactly the integer inequality \(9375>8192\). Unitary covariance reduces every qubit input to its Bloch length, so this proves

\[
\boxed{C_1(\mathcal D_{1/5})=0.}
\]

This closes the one-copy optimization at the selected point; it is not a capacity formula. In conjunction with the independently checked positive finite-block certificate in Section 8, it rigorously excludes the optimized loss tensorization \(\ell_n\ge n\ell_1\) at \(q=1/5\): here \(\ell_1=a=1/5\), but \(\ell_M<Ma\) for the certified finite block.

Run `python research_round/adversarial_checks.py`. The result is in `research_round/adversarial_checks.json`. With the fixed random seed used there:

* Full flag-loss residuals: at most \(1.6\times10^{-15}\).
* Refined branch decomposition residuals: at most \(2.3\times10^{-16}\).
* Dual fixed-input increment residuals: at most \(9\times10^{-16}\).
* The PPT and resource-contraction counterexamples use exact rational arithmetic.
* For repetition input \(n=63\), the bound is \(-I_c\le1.61\times10^{-8}\), while input entropy is exactly one bit.

The script is an audit tool, not an all-block proof. The correct surviving target is a **memory-aware joint tradeoff inequality**, with a computable coefficient and a uniform sublinear boundary term. Every scalar or single-term shortcut listed above fails before that target is reached.

## 8. Independent review of the CV finite-block certificate

I independently reviewed and executed agent D's `certify_cv_comb.py`, using the exact integer witness in `cv_comb_dyadic_witness.json`. My output is `cv_comb_certificate_audit.json`. The certified coherent-information interval for the finite-output bosonic channel is

\[
1.5283087644343518\times10^{-8}
\le I_c\le
1.6284838352998755\times10^{-8}\quad\text{bits},
\]

with the final lower comparison to \(3/200000000\) performed by exact rational arithmetic. The displayed decimals are summaries of rational bounds, not the proof itself.

The reviewed chain is as follows.

1. At \(q=1/5\), the exact attenuation and amplification parameters are \(T=121/195\), \(G=13/11\). Their composed Fock Kraus weight for losing \(l\) and adding \(h\), from input photon number \(n\), is

   \[
   \binom nl\frac{74^l121^{n-l}}{195^n}
   \binom{n-l+h}{h}\frac{2^h11^{n-l+1}}{13^{n-l+h+1}}.
   \]

   This matches the code's rational numerator and denominator.

2. The witness has nonnegative integer amplitudes, row \(r\) supported only at \(n\equiv r\pmod3\), and both rows have length \(K+1=91\). These conditions were independently checked. Nonnegativity is required for the entrywise interval outer products; support is required for the charge blocks. They should remain explicit precondition assertions in the certificate script.

3. Every square root is enclosed using `isqrt` on a \(2^{110}\) grid. Lower and upper Gram matrices provide entrywise, not Loewner-order, bounds; the subsequent maximum-row-sum estimate correctly converts the interval width into an operator-norm bound. The script does not incorrectly assume the entrywise bounds are PSD-order bounds.

4. Bob's cutoff keeps photons \(0,\dots,D-1\), with \(D=135\), and sends everything else to one orthogonal output flag through a CPTP map. The overflow reference block is exactly diagonal: the two logical amplitudes occupy distinct photon-number residue classes, and every fixed Kraus shift preserves their separation. The code correctly adds separate reference-tail entropies to \(S(RB)\), and the sum-tail entropy to \(S(B)\). Data processing then lower-bounds the untruncated channel's coherent information.

5. Float eigensolvers supply only dyadic hints. The exact residual has spectral norm bounded by the larger of its row- and column-sum bounds. The exact Gram residual \(\delta<1\) controls the distance to the polar unitary. The resulting Weyl error
   \(r+4\delta/(1-\delta)+\mathrm{width}\)
   is below the checked radius \(2^{-44}\) for every block. Norm bounds on the central matrix follow from the physical PSD subnormalized matrix plus the interval width.

6. The logarithm is bounded by a 32-term rational atanh series with its explicit positive tail. Entropy intervals use the correct monotonicity below \(1/3\), above \(3/8\), and a conservative Lipschitz bound around the maximum at \(1/e\). Outward dyadic rounding and the final lower comparison are exact.

7. For transfer to qubits, the original Sept. 30 paper's explicit bounds IV.32, IV.43 and IV.48 apply at \(\eta=11/15,K=90,M=10^{52}\). Its concentration constant is \(c=\exp(8/13)<3\). Bounds \(\ln M<120\), \(\varepsilon<4\times10^{-11}\), \(\varepsilon^{\rm att}<2\times10^{-11}\), \(\log_2(91)<7\) imply \(\Delta_{M,K}<4\times10^{-9}\). All typical-window and cutoff prerequisites hold. Hence the finite-qubit block has \(I_c>10^{-8}\), and repeating that block proves

   \[
   \boxed{Q(\mathcal D_{1/5})>10^{-60}.}
   \]

This bound is quantitatively tiny and does not improve the reported noise threshold. Its role is a rigorous finite-block positive-capacity witness with audited truncation, numerical, and DV/CV transfer errors. Combined with Section 7.1 it also supplies a strict, nonnumerical separation between optimized one-copy coherent information and capacity at the chosen test point.

## 9. Independent review of the state-extension upper certificate

I independently reviewed and executed agent A's final `verify_geometry_interval.py` against `geometry_witness_1775.json`; my output is `geometry_interval_audit.log`. Its principal bounds are

\[
\begin{aligned}
q_0&=71/400,\qquad t=20/29,\\
\varepsilon&\le0.000002805373<0.000002806,\\
U&\le0.1857962724583969166\ldots<0.18579628,\\
B_\sigma&<0.1858630421399067669,\\
tB_\sigma&<0.1281814083723494944<0.128182.
\end{aligned}
\]

This certifies \(Q(\mathcal D_{1/5})<0.128182\) and consequently the uniform, genuinely all-block loss inequality

\[
\boxed{\mathcal L_n(\omega)>0.071818\,n
\quad\text{for every }n\ge1\text{ and every encoder input }\omega.}
\]

This is a valid explicit coefficient for the proposed loss inequality. It is a certificate within the published state-extension methodology, not a claim of a new optimal capacity value or a globally best literature bound.

### 9.1 The physical state and degrading channel are exact

The JSON contains rational matrices \(V_0\in\mathbb C^{8\times4}\), \(W_0\in\mathbb C^{64\times4}\) on a common denominator \(10^{12}\). The exact witness is defined by positive polar normalization:

\[
V=V_0(V_0^\dagger V_0)^{-1/2},\qquad
W=W_0(W_0^\dagger W_0)^{-1/2}.
\]

Hence \(V\) and \(W\) are exact isometries regardless of any SDP solver's tolerances. Apply \(V:E_4\to F_2R_4\) to a canonical Bell purification with weights \(329/400,71/1200,71/1200,71/1200\). Tracing \(R\) defines an extension \(\sigma_{ABF}\) whose \(AB\) marginal is exactly \(\rho_{71/400}\). The isometry \(W:BF_4\to E'_4K_{16}\) defines a CPTP degrading channel \(\mathcal M\). The physical parameters are

\[
\varepsilon=\tfrac12\|\sigma_{AR}-(\mathrm{id}_A\otimes\mathcal M)(\sigma_{ABF})\|_1,
\quad U=S(\sigma_{BF})-S(\mathcal M(\sigma_{BF})).
\]

The latter equals \(H(K\mid E')\) after \(W\), as required by the approximate-degradable-state upper theorem.

For a raw isometry hint \(A_0\), let \(\delta\ge\|A_0^\dagger A_0-I\|_\infty\). The verifier obtains \(\delta\) from a Frobenius norm and uses

\[
\|A_0-A\|_\infty\le\sqrt{1+\delta}\bigl[(1-\delta)^{-1/2}-1\bigr].
\]

Its propagated trace-norm state errors are correct. In the script's notation they are

\[
e_\rho=(1+\sqrt{1+d_v})e_v,\quad
e_{\rm ch}=(1+\sqrt{1+d_w})e_w,
\]

\[
e_{\sigma E}=e_{\rm ch}+(1+d_w)e_\rho,
\quad e_\Delta=e_{\rm ch}+(2+d_w)e_\rho.
\]

The proof compares the raw channel against the exact channel on a normalized physical state, and then bounds the raw-channel induced trace norm by \(1+d_w\); no unproved contraction of an unnormalized raw map is used.

### 9.2 The spectral and entropy enclosures are valid

The raw matrix residual \(A_0-Q\Lambda Q^\dagger\) is enclosed through interval arithmetic. If \(\delta_Q\) bounds \(\|Q^\dagger Q-I\|\), replacing \(Q\) by its polar unitary changes \(Q\Lambda Q^\dagger\) by at most

\[
(1+\sqrt{1+\delta_Q})e_Q\|\Lambda\|.
\]

Together with the physical-state error, Weyl's inequality gives the checked eigenvalue radii. The \(8\times8\) difference matrix uses radius \(10^{-11}\), so its trace norm is at most the sum of absolute eigenvalue hints plus \(8\times10^{-11}\). Bob and degraded-environment entropy calculations use radius \(10^{-10}\). Their interval endpoints are exact terminating decimal rationals, rather than nearest-rounded high-precision endpoints. The matrix norms, square roots, logarithms, and final comparisons are all enclosed by the interval operations. No claim relies on numerical SDP feasibility or unverified float eigenpairs.

### 9.3 Weighted state convexification does not assume capacity convexity

The mixture identity is

\[
\rho_{1/5}=\frac{20}{29}\rho_{71/400}+\frac9{29}\rho_{1/4}.
\]

Giving Bob the extension \(F\) for the first branch, and both parties classical branch flags, can only increase one-way distillable entanglement. The subtlety is that distillable entanglement cannot in general be averaged over arbitrary branch capacities because activation can occur. Agent A's proof addresses it as follows.

Let \(\tau=\rho_{1/4}\), which has a symmetric extension \(\Omega_{ABB'}\). It can be chosen invariant under swapping \(B,B'\); hence it admits a spectral decomposition into pure swap-even or swap-odd vectors. For each such vector \(\psi_j\), the marginal \(\tau_j=\operatorname{Tr}_{B'}\psi_j\) has the same \(AB\) and \(AB'\) states. Thus \(\tau_j\) is exactly degradable by the identity \(B\to B'\), and its coherent information and modified coherent information are zero. Supplying \(j\) as a local flag upper-bounds \(\tau\) by this ensemble. The bad branch can be embedded into Bob's dimension four by appending a pure auxiliary flag.

For an arbitrary fixed product branch with \(k\) copies of the approximately degradable good extension and any number of these exactly degradable zero-information bad states, the published conditional-entropy telescoping proof extends heterogeneously: each good site contributes at most

\[
B_\sigma=U+\varepsilon\log_2(4^2-1)+h_2(\varepsilon),
\]

and each bad site contributes zero. This is uniform over **all joint Alice instruments**, so it controls activation as well. The first conditional-entropy term is at most the sum of the individual \(U_i\); the continuity penalties only occur on the \(k\) approximate sites. Averaging over the supplied independent classical flags yields \(\mathbb E k=nt\), giving the all-block upper bound \(ntB_\sigma\). Forgetting the flags and Bob's extension recovers the original mixture.

Thus the weighted bound is proved through a common operational upper certificate; it does not use general convexity of \(Q\) or of one-way distillable entanglement. Combined with the independently audited lower certificate and the exact one-copy optimization, the rigorous conclusion at the chosen point is

\[
\boxed{C_1(\mathcal D_{1/5})=0,
\qquad10^{-60}<Q(\mathcal D_{1/5})<0.128182.}
\]

The interval is not tight. Closing the gap still requires a substantially stronger memory-aware converse or a matching extensive-rate code.

## 10. Updated direct upper witness, independently audited

Agent A subsequently produced a stronger rational state-extension/degrading-map witness directly at \(q=1/5\), from the joint Stiefel optimization carried out during this round. I independently reviewed `verify_geometry_new_interval.py` and `geometry_new_witness_2000.json`, and executed them to obtain `geometry_new_interval_audit.log`.

The physical Bell weights are correctly changed to \((4/5,1/15,1/15,1/15)\), in agreement with the JSON's noise \(1/5\). The certified cost uses \(Q\le B_\sigma\) with no factor \(20/29\) and no mixture convexification. The exact positive polar normalizations, physical-state trace errors, Weyl enclosures, and interval entropy arithmetic are the same valid chain reviewed in Section 9.

The independent output is

\[
\varepsilon\le1.26465\times10^{-8}<1.3\times10^{-8},
\]

\[
U\le0.1199641337203122999994\ldots<0.11996414,
\]

\[
B_\sigma<0.1199645501044839185468<0.1199646.
\]

Consequently the improved, audited upper conclusions are

\[
\boxed{Q(\mathcal D_{1/5})<0.1199646,
\qquad\forall n,\omega:\ \mathcal L_n(\omega)>0.0800354\,n.}
\]

This supersedes the numerical upper bound in Section 9; the earlier certificate remains a valid check of the weighted-state lemma. Together with the independently certified bosonic-to-finite-qubit lower witness and the exact one-copy optimization, the current rigorous interval is

\[
\boxed{C_1(\mathcal D_{1/5})=0,
\qquad10^{-60}<Q(\mathcal D_{1/5})<0.1199646.}
\]

The upper coefficient is a concrete all-block result, but this audit alone does not establish priority against every existing literature bound. The interval remains far from tight.

## 11. Direct finite-spin certificate: mathematical audit

Agent D constructed a second lower certificate directly for a block of \(M=1000\) qubits, bypassing the very conservative asymptotic transfer bound. The frozen verifier is `certify_finite_spin.py`, with \(P=400\) fixed-point bits, multipole cutoff \(k_{\max}=400\), the same exact integer input witness, and the same output cutoff \(D=135\). This section records the independently checked mathematics. A fresh full execution is recorded separately below once complete; the verifier is not accepted merely from its floating-point estimate.

The input is the rank-two Dicke embedding of the exact two-row amplitude witness. Its purification has Hilbert-Schmidt norm one. Let \(u_{M,k,d}(r)\) be a matrix entry of an irreducible spherical tensor normalized to Hilbert-Schmidt norm one, on the band \(r-(r-d)=d\). Its boundary value is

\[
u_{M,k,d}(d)^2
=\frac{2k+1}{M+1}b_{M,k}
\prod_{i=0}^{d-1}\frac{(k+i+1)(k-i)}{(M-i)(i+1)},
\]

and its Casimir recurrence is

\[
g_r u(r+1)=[D_r-k(k+1)]u(r)-g_{r-1}u(r-1),
\]

\[
D_r=M+2Mr-Md-2r^2+2rd,\qquad
g_r=\sqrt{(M-r)(r+1)(M-r+d)(r-d+1)}.
\]

The verifier encloses all square roots by integer `isqrt`. Since each normalized tensor entry obeys \(|u(r)|\le1\), its error recurrence correctly covers both adjacent square-root coefficient errors and the final integer-division rounding. The input multipole coefficients are then enclosed by exact amplitude-weighted sums; their individual absolute values are at most one.

The conditional-sector transfer is the exact dictionary

\[
\Phi_{M\to N}(u_{M,k,d})
=\sqrt{\frac{M+1}{N+1}}\,t_{M,N,k}u_{N,k,d},
\]

\[
t_{M,N,k}=\frac{\sum_{s=k}^N\pi_s b_{s,k}}
{\sqrt{b_{M,k}b_{N,k}}},\qquad
\pi_s=\binom{N+1}{s+1}\frac{11^{s+1}2^{N-s}}{13^{N+1}-2^{N+1}}.
\]

All \(s\) values are included; there is no unchecked binomial tail. Integer interval products use nonnegative weights. To justify the omitted multipoles, define \(r_{s,k}=(s-k)/(s+k+2)\). Since \(s\le N\le M\),

\[
\frac{t_{k+1}}{t_k}
\le\frac{r_{N,k}}{\sqrt{r_{M,k}r_{N,k}}}
=\sqrt{\frac{r_{N,k}}{r_{M,k}}}\le1.
\]

Hence the Hilbert-Schmidt norm of the entire omitted output, including the logical reference, is at most

\[
\sqrt{\frac{M+1}{N+1}}\,t_{M,N,401}.
\]

The code conservatively converts that norm into an entrywise interval radius. Its explicit triple-product error radius covers the transfer, input-coefficient, output-basis, prefactor, and integer-rounding errors. The additional assertions \(e_a<R\), \(\max_r e_u(r)/R<10^{-18}\), and \(h_U<2R\) establish the bounds used in this product estimate. The finite output is decomposed into the correct three mod-3 charge blocks; the reference overflow is diagonal for the same exact support reason as in the CV certificate.

The sector probabilities are exact rational numbers. With \(j=(M-N)/2\), \(\alpha=13/15\), \(\beta=2/15\), their formula is

\[
p_N=\left[\binom Mj-\binom M{j-1}\right]
(\alpha\beta)^j\frac{\alpha^{N+1}-\beta^{N+1}}{\alpha-\beta}.
\]

The verifier checks \(\sum_Np_N=1\) by exact rational arithmetic, and verifies that omitting sectors of individual weight below \(10^{-13}\), together with sectors below the multipole cutoff, discards total probability below \(10^{-12}\). Since the purified input reference is two-dimensional, the coherent information of any branch lies in \([-1,1]\); subtracting the omitted mass is therefore valid for the lower bound.

The entropy verifier uses untrusted eigensolver/QR hints only: every eigenbasis, eigenvalue interval, logarithm, and final positivity comparison is then checked using the previously audited exact Gram/residual and rational entropy machinery. QR does not supply a new assumption because the exact residual is rechecked afterward.

**Scope of the interval.** The retained-sector photon cutoff is CPTP, and omitted sectors may be completely erased. Thus the computed interval encloses a defined postprocessed finite-spin channel's coherent information. Its lower endpoint lower-bounds the original \(\mathcal D_{1/5}^{\otimes1000}\) coherent information by data processing. Its upper endpoint is not an upper bound on that original channel's coherent information; the final JSON explicitly records this distinction.

### 11.1 Fresh full independent execution: PASS

After the mathematical code was frozen, I ran the entire verifier independently, without reading resume caches:

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python research_round/certify_finite_spin.py --jobs 4 --out research_round/finite_spin_certificate_audit.json
```

The process exited with code zero after approximately 299 seconds. The output contains all 156 retained sectors, `status: complete`, and `verified: true`. Its lower endpoint is the exact rational

\[
L=\frac{1739277975275442209264745}{649037107316853453566312041152512}
=2.6797820273569414\ldots\times10^{-9}
>\frac2{10^9}.
\]

I independently checked the final rational comparison. The result exactly matches agent D's preceding run. This upgrades the rigorously established lower bound to

\[
\boxed{C_{1000}(\mathcal D_{1/5})>2\times10^{-9},\qquad
Q(\mathcal D_{1/5})>2\times10^{-12}.}
\]

The code is now a concrete finite-block witness with every sector, truncation, basis recurrence, numerical spectrum, and entropy error accounted for; it does not require waiting for an unspecified asymptotic block length.

## 12. Larger auxiliary spaces: final audited F4 upper certificate

The general upper verifier `verify_geometry_general_interval.py` was checked for variable auxiliary dimension, and independently executed for the F3 and F4 witnesses. For F4, the dimensions are

\[
\dim F=4,\quad\dim BF=8,\quad\dim R=\dim E'=4,\quad\dim K=32,
\]

with rational \(V_0\in\mathbb C^{16\times4}\), \(W_0\in\mathbb C^{128\times8}\). Thus Bob's entropy matrix becomes \(8\times8\), while the approximate-degradability difference remains \(8\times8\) on \(AE'\). The continuity penalty remains \(\varepsilon\log_2(15)+h_2(\varepsilon)\), because its relevant environment dimension is still four. The generic verifier correctly implements these replacements and checks the parameter range where its continuity penalty is increasing.

My independent execution using the frozen `geometry_F4_final_witness_2000.json` is recorded in `geometry_F4_final_interval_audit.log`. It gives

\[
U\le0.1069793281870203682\ldots,
\qquad B_\sigma\le0.1069793984938769781\ldots<0.10698.
\]

The positive-polar physical-state definitions, trace-error propagation, Weyl estimates, exact decimal interval endpoints, and interval logarithms retain the already audited proofs. The resulting current interval and all-block loss coefficient are

\[
\boxed{C_1(\mathcal D_{1/5})=0,
\qquad2\times10^{-12}<Q(\mathcal D_{1/5})<0.10698,}
\]

\[
\boxed{\forall n\ge1,\ \forall\omega:\quad
\mathcal L_n(\omega)>0.09302\,n.}
\]

The upper bound is valid and independently reproducible. This audit does not by itself establish that it improves every previously published upper bound, nor does it establish tightness.

## 13. Independent audit of the analytic two-angle family

I independently checked `analytic_flag_family.md` and executed its exact certificate, saving `analytic_flag_family_audit.log`. The statement is valid: the intermediate-value root defines an exact CPTP degradable receiver extension and gives \(Q(\mathcal D_{1/5})<0.119965\), weaker than the final F4 bound but with an analytic degrading map.

The controlled-Z recovery algebra was checked explicitly. In the standard Pauli representation, the unnormalized flag vectors are
\(r_0=(A c_e,B s_e)\), \(r_z=(B c_e,A s_e)\), \(r_x=r_y=B(c_p,s_p)\). Controlled Z swaps the Pauli \(I/Z\) and \(X/Y\) contributions carried by the flag's second component. Tracing the flag then gives precisely weights \(1-q,q/3,q/3,q/3\). The intermediate channel's own Pauli weights differ from these, so the joint receiver unitary is essential.

For the degrading frame in that note, the coefficients along \(e\), across \(e,e_\perp\), and along \(e_\perp\) are respectively \(1\), \(0\), and \(N^2/\Delta^2+2b/D\). Thus its scalar root constraint gives the exact frame identity. The signed symmetry \(r_i\cdot v_j=\chi(i,j)r_j\cdot v_i\) was checked for every Pauli pair. In the degrading-map calculation, the factors from commuting \(P_k\) across \(P_j^\dagger P_i\) are exactly the two commutation signs; this handles the imaginary Pauli-Y phases correctly. The resulting identity holds for all input operators, not just the maximally mixed state.

The IVT certificate uses exact interval signs with strictly positive \(D,\Delta\), integer-square-root enclosures, and a rational atanh-series logarithm remainder. It needs existence of a regular root, not uniqueness or a numerical optimizer. The family's exact covariance and degradability justify maximizing coherent information at the maximally mixed input and make its entropy formula an all-block capacity upper certificate. The ensemble Choi state in its Eq. (5) is correctly identified as that of the physical post-controlled-Z extension; its pre-unitary Pauli representation has the altered weights.

No claim of global optimality of this two-angle family, or of matching achievability, follows from the certificate.
