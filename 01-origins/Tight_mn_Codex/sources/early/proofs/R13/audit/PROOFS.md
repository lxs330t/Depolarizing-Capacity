# Round 13 D: actual entropy barriers and the precise force of the proposed bridge

Status: all statements labelled D13.1–D13.6 below are proved here. They are an independent audit of the new proof architecture, not a proof of the final effective capacity tail. The full Pauli channel, complete singlet input, true complement, and complete purification are retained. All logarithms are base two.

## D13.1. A uniform rank-expansion barrier in the actual channel

Let `W:C^d -> (C^2)^{tensor L}` be any isometry and

\[
K=\mathcal N_p^{\otimes L}\circ\operatorname{Ad}_W,
\qquad 0<p\le1/4,
\qquad t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho).
\]

No code assumption is needed. The local singlet channel has `L=n,d=d_n`; the actual joint channel has `L=2n,d=d_n^2`, with the product singlet embedding. Write

\[
q=4p/3,\qquad \mu_{L,p}=(q/2)^L=(2p/3)^L.
\tag{D1}
\]

The one-site channel is `(1-q)id+q R`, where `R(X)=Tr(X)I_2/2`. In the product expansion the all-reset term is `q^L R^{tensor L}`; all other terms are completely positive. Consequently

\[
K(\rho)\succeq \mu_{L,p}I_{2^L}
\quad\hbox{for every input state }\rho.
\tag{D2}
\]

Let `rho,sigma` have orthogonal supports and put `rho_s=(1-s)rho+s sigma`, `0<s<1`. Let `chi_A,chi_B,chi_E` be the Holevo quantities of the two-element ensembles at the respective systems. Entropy of an orthogonal direct sum gives

\[
\chi_A=h_2(s),
\]

while linearity of both output maps gives the exact identity

\[
t_K(\rho_s)-t_K(\rho)
=s[t_K(\sigma)-t_K(\rho)]+2\chi_B-2\chi_E-h_2(s).
\tag{D3}
\]

The label in this identity is a mathematical ensemble label. It is not supplied to Bob in the physical score.

Here is a useful completely explicit bound on `chi_B`. Set `b=K(rho)`, `c=K(sigma)`, `b_s=(1-s)b+s c`. Expanding all relative entropies directly gives Donald's identity

\[
\begin{aligned}
\chi_B
&=(1-s)D(b\Vert b_s)+sD(c\Vert b_s)\\
&=sD(c\Vert b)-D(b_s\Vert b)\\
&\le sD(c\Vert b)\le s\log(1/\mu_{L,p}).
\end{aligned}
\tag{D4}
\]

The last inequality follows from `S(c)>=0` and `log b >=log(mu) I`. This calculation is finite because of (D2). Also `chi_E>=0`, and `t_K(sigma)<=S(sigma)<=log d`: the first inequality is `I_c<=S`, or equivalently `t=S-2I(R:E)<=S`.

Combining these facts proves

\[
\boxed{
t_K(\rho_s)-t_K(\rho)
\le s C(\rho)-h_2(s),\qquad
C(\rho)=\log d-t_K(\rho)+2L\log\frac3{2p}.
}
\tag{D5}
\]

The number `C(rho)` is nonnegative since `t(rho)<=log d`. Since `h_2(s)>=s log(1/s)`,

\[
0<s\le 2^{-C(\rho)-1}
\quad\Longrightarrow\quad
t_K(\rho_s)\le t_K(\rho)-s.
\tag{D6}
\]

This proves a rank-expansion barrier for **every** input, including positive-score inputs: adding a sufficiently small, orthogonally supported component decreases the tilted score. The statement concerns this legal mixing direction; it does not assert that a general rank-deficient input is a local maximum against rotations within its rank stratum.

### Pure-state local-maximum manifold

For a pure input `psi`, the isometric output `BE` is pure, so `t(psi)=0`. For any mixed `tau`, choose an eigenvector `psi` of its largest eigenvalue and write

\[
\tau=(1-s)\psi+s\sigma,\qquad
s=1-\lambda_{\max}(\tau),\qquad \psi\sigma=0.
\]

The preceding bound gives, uniformly over the orientation of `psi`,

\[
0<1-\lambda_{\max}(\tau)\le
\varepsilon_{L,p,d}:=
2^{-\log d-2L\log(3/(2p))-1}
\quad\Longrightarrow\quad
t_K(\tau)\le-[1-\lambda_{\max}(\tau)]<0.
\tag{D7}
\]

Thus every pure state is a local maximum, with strict negativity at nearby mixed inputs. It is not an isolated strict local maximum: other pure states arbitrarily close have the same score zero. On a compact noise interval `p>=p_->0`, replace `p` in the displayed radius by `p_-` for a common explicit radius. The radius may be exponentially small in physical length; positivity, rather than a rate claim, is its use here.

## D13.2. Actual positive-score witnesses on a whole parameter interval

The traps above are not merely global maxima of a useless channel. A self-contained actual-channel lower bound demonstrates positive scores.

For any input `rho`, the physical Bob output is a mixture of unitary conjugates of `W rho W^dagger`, hence entropy concavity implies

\[
S(K\rho)\ge S(\rho).
\tag{D8}
\]

Take the physical Pauli Stinespring isometry with Kraus operators `F_e=sqrt(w_e) U_e W`. The diagonal entries of its actual environment state are

\[
\langle e|K^c(\rho)|e\rangle
=\operatorname{Tr}(F_e\rho F_e^\dagger)=w_e.
\]

Dephasing this environment in the Pauli-index basis can only increase entropy, so

\[
S(K^c\rho)\le H(w)=L H_4(p),\qquad
H_4(p)=h_2(p)+p\log3.
\tag{D9}
\]

There is no replacement of the true environment by a readable error label: (D9) is an entropy upper bound obtained by mathematical dephasing. Equations (D8)–(D9) yield

\[
\boxed{t_K(\rho)\ge S(\rho)-2L H_4(p).}
\tag{D10}
\]

For `0<p<=1/4096` the elementary bound `h_2(x)<=x log(e/x)` gives

\[
H_4(p)\le p\log(3e/p)
\le \frac1{4096}\log(3e\cdot4096)
<\frac{16}{4096}=\frac1{256}.
\tag{D11}
\]

The middle monotonicity follows by differentiation of `x ln(3e/x)`, whose derivative is `ln(3/x)>0` in this range. For the strict inequality, `e<3` and `9*4096=36864<65536=2^16`. For example `e<=49/18<3` follows by bounding the tail of its exponential series geometrically. These are whole-interval analytic inequalities, not pointwise numerical tests.

In the actual `n`-spin singlet space, `d_n=Cat_{n/2}` and the full maximally mixed input `Omega_n=I_{d_n}/d_n` satisfies

\[
t_{K_{n,p}}(\Omega_n)>\log d_n-n/128.
\tag{D12}
\]

For `j>=1`, `Cat_{j+1}/Cat_j=(4j+2)/(j+2)>=2`, hence `Cat_j>=2^{j-1}`. For even `n>=4`, therefore `log d_n>=n/2-1>=n/4`, and

\[
\boxed{a_n(p)\ge t(\Omega_n)>31n/128>0,
\quad 0<p\le1/4096.}
\tag{D13}
\]

These conservative feasible scores are not claims of improved known capacity rates. They show that the pure-state local maxima in (D7) are strictly suboptimal on an entire actual parameter interval.

## D13.3. Extensive positive-score face-fixed points can also be suboptimal

This strengthens the audit beyond pure inputs and beyond zero scores.

Let `n=4m`, `m>=2`. Product singlets on `m` groups of four physical spins span a legal subspace

\[
\mathcal S_m=A_4^{\otimes m}\subseteq A_{4m},
\qquad \dim\mathcal S_m=2^m.
\]

Let `P_m` be its projection in the full input `A_n` and define

\[
\omega_m=P_m/2^m.
\tag{D14}
\]

The channel restricted to this face is exactly `K_{4,p}^{tensor m}`. Thus additivity of entropy on the product state gives `t(omega_m)=m t_{K4}(I_2/2)`.

### Symmetry gives face stationarity, with no assumed logical-Pauli covariance

In the standard real four-spin singlet basis

\[
\begin{aligned}
s_0&=(0101-0110-1001+1010)/2,\\
s_1&=(2\,0011+2\,1100-0101-0110-1001-1010)/(2\sqrt3),
\end{aligned}
\]

the physical swaps `(12)` and `(23)` act by

\[
D_{12}=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad
D_{23}=\begin{pmatrix}1/2&\sqrt3/2\\\sqrt3/2&-1/2\end{pmatrix}.
\tag{D15}
\]

An operator commuting with `D12` is diagonal; commuting also with `D23` makes its two diagonal entries equal. Thus the commutant is scalar. For independent permutations in the `m` four-spin blocks, repeated application of the same fact shows that the commutant on `S_m` is scalar. This is an explicit proof of the needed irreducibility.

The physical tensor depolarizing channel is covariant under these physical permutations: they permute Pauli words without changing their weights. In the physical Stinespring representation the same permutation merely permutes the actual environmental Pauli-index basis. Thus `t` is invariant under the corresponding input representation on `S_m`.

At `omega_m` the score is differentiable relative to the face. Indeed the input is positive on `S_m`, Bob is positive by (D2), and the environment has fixed support on this face: if `X` is a state on `S_m`, then `X<=2^m omega_m`, hence `K^c(X)<=2^m K^c(omega_m)`. The entropy logarithm is therefore taken on this fixed output support. Invariance makes the restricted derivative commute with every block permutation; the preceding commutant calculation makes it scalar. Consequently

\[
Dt(\omega_m)[H]=0
\quad\hbox{for every Hermitian }H=P_mHP_m,\ \operatorname{Tr}H=0.
\tag{D16}
\]

In particular, an exact entropic mirror step restricted to this face fixes `omega_m`, for any finite positive step coefficient. If the step has form `exp(log omega_m+gamma G)/Tr exp(...)`, a scalar restricted `G` cancels on normalization.

There is a stronger first-order statement: the **full support-orientation commutator also vanishes**. Define the actual operator from the root's orientation normal form,

\[
\mathsf H_\tau=-2K^*(\log B)+2(K^c)^*(\log_E E),
\quad B=K\tau,\ E=K^c\tau,
\tag{D16a}
\]

where the environment logarithm is restricted to its support and extended by zero. Since `omega_m` is invariant under independent physical permutations within each block, covariance shows that both terms of `mathsf H_{omega_m}` commute with those permutations on the entire input `A_n`.

To see directly that this preserves `S_m`, let `J_j` be the total physical spin in block `j`. For four spin-one-half particles,

\[
J_j^2=\sum_{1\le a<b\le4}\Pi_{ab}^{(j)},\qquad
P_{j,0}=\frac{(J_j^2-2I)(J_j^2-6I)}{12}.
\tag{D16b}
\]

The first equality follows from `Pi_ab=2 S_a dot S_b+I/2`; the possible eigenvalues of `J_j^2` are `0,2,6`, so the polynomial is precisely the block spin-zero projection. Thus any operator commuting with all the swaps commutes with `P_{j,0}`, and hence with `P_m=product_j P_{j,0}` restricted to the global singlet input. On `P_m`, its action is scalar by (D15). It follows that

\[
[\omega_m,\mathsf H_{\omega_m}]=0.
\tag{D16c}
\]

Therefore these examples obey both the support-face first-order condition and the root's full support-orientation first-order condition. They are still not asserted to be ambient local maxima: second-order orientation changes may matter. The point is that even both first-order residuals vanishing does not certify global near-optimality.

### Positive score and a rigorous linear gap to an explicit external input

Apply (D10) first to `omega_m`, with `S=m,L=4m`, and then to `Omega_n`, with `S=log Cat_{2m}`. Using (D11),

\[
31m/32<t(\omega_m)\le m,
\tag{D17}
\]

\[
t(\Omega_n)>\log\mathrm{Cat}_{2m}-m/32
\ge63m/32-1.
\tag{D18}
\]

It follows that

\[
\boxed{
a_n-t(\omega_m)\ge t(\Omega_n)-t(\omega_m)
>31m/32-1>0,
\quad m\ge2,\quad 0<p\le1/4096.
}
\tag{D19}
\]

The right side is linear in physical length. Every object here belongs to the actual full singlet model.

There is also a finite rank-expansion barrier toward this **explicitly better** input. Write `r=2^m`, `d=d_n`, and

\[
\Omega_n=\frac rd\omega_m+\left(1-\frac rd\right)\omega_m^\perp,
\qquad
\omega_m^\perp=\frac{I-P_m}{d-r}.
\]

For `m>=2`, `d>r`: `Cat_{2m}>=2^{2m-1}>2^m` for `m>1`. The path

\[
(1-s)\omega_m+s\Omega_n
=(1-u)\omega_m+u\omega_m^\perp,
\quad u=s(1-r/d),
\tag{D20}
\]

starts by decreasing the score by (D5)–(D6), even though its endpoint improves it by (D19). A small-step monotone rank-enlargement rule cannot escape along this path. A genuine finite global line search can jump over the barrier; this theorem does not exclude it.

For the actual joint domain `A_n tensor A_n`, use `omega_m tensor omega_m` and the legal comparator `Omega_n tensor Omega_n`. The support-group argument repeats, and

\[
\widetilde a_n^{(2)}-t_{12}(\omega_m\otimes\omega_m)
>31m/16-2.
\tag{D21}
\]

This avoids substituting the larger full `A_{2n}` for the allowed joint domain. Independent permutations on all `2m` inner blocks give the vanishing full orientation commutator in the joint problem too.

The examples are **not** counterexamples to the proposed compensation interface: external local choices `sigma_1=sigma_2=Omega_n` already pay the joint score. Their force is that a small mirror residual, even for extensive positive scores, is not a global near-optimality certificate. They also show why a support-sensitive theorem needs a coverage argument, not merely differentiability and a good spectral floor.

## D13.4. What the candidate improvement-to-compensation bridge really requires

Freeze `n,p` and abbreviate `F=t_{K tensor K}`, `A=max F`, `a=max t_K`. Suppose that for every input in a class containing a global maximizer there are legal local comparison states, a legal joint change, and numbers `V>=0,C>=0,r>=0` with

\[
u=t_K(\sigma_1)+t_K(\sigma_2)\le2a,
\quad F(\mathfrak T\tau)-F(\tau)\ge V(\tau),
\quad F(\tau)-u\le CV(\tau)+r.
\tag{D22}
\]

At a global maximizer `tau_*`, legality forces `V(tau_*)=0`; therefore

\[
\boxed{\mathcal G_n=A-2a\le A-u(\tau_*)\le r.}
\tag{D23}
\]

Conversely, if `G_n<=r`, choose two actual local maximizers (which exist by finite-dimensional continuity), set `u=2a`, `T=id`, `V=0`. Then (D22) holds for every joint input. Thus the purely existential interface (D22), with unrestricted comparison-state selection, is equivalent to the original bound `G_n<=r`.

This observation is a logical audit, not an objection to a constructive proof. The desired new content must be an explicit noncircular construction of `T,V,sigma_i` from actual channel structure with an independently proved small residual. Smoothness of `F`, finite ascent, symmetry stationarity, or a formal renaming of the joint optimum gap does not supply it.

For an `epsilon`-optimal input, legality gives `V<=epsilon`. Consequently

\[
\mathcal G_n=A-2a
\le\epsilon+[F(\tau)-u]
\le(C+1)\epsilon+r.
\tag{D24}
\]

If `C_n` is computable, even large growth can be paid by an effective choice of `epsilon_n`. This does not pay the physical residual `r_n` or establish its accumulated fusion tail.

There is an essential distinction between two proposed statements:

1. A global optimization error bound `A-F(tau)<=C V(tau)` fails for local-improvement residuals that vanish at the pure traps of (D7), and also for a support-restricted mirror residual at the positive-score face traps of (D19).
2. The weaker compensation bound `F(tau)-u(tau)<=C V(tau)+r` is **not** refuted by these examples, because an external comparator can already pay their scores. The remaining hard inputs are those not paid by an explicit external baseline and not globally improvable by the chosen lawful search.

## D13.5. Coverage and resource audit rules used for the other branches

The operational object under examination is one-way noisy-EPR transmission with the inherited rate equality to unassisted depolarizing quantum capacity. The following checks are mathematical necessities for any claimed closure.

* A theorem on low scores or known-good-code examples is credited as a coverage gain only if it eliminates previously uncovered candidates that could determine the maximum. The traps here clarify a failure of a proposed certificate; they do not bound the difficult near-optimal class.
* A classical ensemble label in an entropy identity is not a free flag in the physical score. All scores in this file use the unflagged mixture and its actual purification. No protocol with two-way selection is used.
* A legal mixed-state variation need not remain in the exact-KL projector variety. Conversely, any later appeal to a KL normal form must include the inherited score/entropy extraction error.
* `A_n tensor A_n` and full `A_{2n}` have different optimizations. Statement (D21) explicitly stays in the former.
* `G_n/n ->0` is already known qualitatively from the inherited operational limit. Neither a stationarity certificate nor fixed-block computability supplies an effective accumulated error along the shifted fusion path.
* A summable normalized residual, or a direct effective accumulated-path certificate with the same fixed noise parameter along each path, is required to obtain a genuine effective capacity bracket.

## D13.6. Result classification

Established in this branch: uniform actual rank-expansion entropy barriers; a pure local-maximum manifold on every positive-noise block; explicit whole-interval positive witnesses; extensive positive support-face fixed points with vanishing full orientation residual and an explicit linear global optimization gap; and the exact logical equivalence of a purely existential compensation interface to the bound it is intended to prove.

Not established: a counterexample to the final sublinear compensation target; a new all-near-optimizer bound; an effective modulus for the physical fusion tail; a new optimized capacity interval; or the final tight rate. The stronger support traps are paid by external local reoptimization, so they sharpen the design requirements without closing the main converse.
