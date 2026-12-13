# C25 — External regret, actual singlet symmetry, and a legal high-threshold interface

Date: 2026-10-23. All logarithms and entropies are in bits. This file proves
several auxiliary theorems; it **does not prove an effective tail bound for
\(T_G\)**. The actual weighted cross-channel inequality in §7 remains open.
No claim of literature priority is made for the elementary ingredients.

## 0. Model and scope

Let \(A_n\) be the full even-\(n\) qubit spin-zero singlet space,
\[
d_n=\dim A_n=\frac1{n/2+1}\binom n{n/2},\qquad
K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},
\]
where
\[
\mathcal N_p=(1-p)\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\]
The parameter \(p\) is the total nonidentity Pauli probability. The environment
is the complete true complement. For any channel \(F:A\to B\),
\[
t_F(\rho)=2S(F\rho)-2S(F^c\rho)-S(\rho),\quad
a_F=\max_\rho t_F(\rho),\quad \delta_F(\rho)=a_F-t_F(\rho).
\tag{C25.0}
\]
The same-channel conditions in this file are essential. The theorems on
preparation ensembles do not apply to an environment branch whose residual
channel has changed.

For \(F=K\otimes K\), joint input \(\tau\), and marginals \(\tau_i\), put
\[
\begin{split}
\Xi(\tau)&=I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2),\\
g(\tau)&=t_F(\tau)-2a_K
=\Xi(\tau)-\delta_K(\tau_1)-\delta_K(\tau_2).
\end{split}\tag{C25.1}
\]
Then \(G_n=\sup_\tau g(\tau)\). All identities below preserve the physical
channel and include its complete environment.

## 1. A whole-ensemble external-regret theorem

**Theorem C25.1 (one payment for a true preparation ensemble).**
Let \(\beta=\sum_j q_j\sigma_j\) be any finite ensemble on the input of one
fixed channel \(F\). Define the input and output Holevo informations
\[
\chi_A=S(\beta)-\sum_jq_jS(\sigma_j),\quad
\chi_B=S(F\beta)-\sum_jq_jS(F\sigma_j),\quad
\chi_E=S(F^c\beta)-\sum_jq_jS(F^c\sigma_j).
\]
Then
\[
\sum_jq_j\delta_F(\sigma_j)
=\delta_F(\beta)+2\chi_B-2\chi_E-\chi_A,
\tag{C25.2}
\]
and consequently
\[
\boxed{\delta_F(\beta)-3\chi_A
\le\sum_jq_j\delta_F(\sigma_j)
\le\delta_F(\beta)+\chi_A.}
\tag{C25.3}
\]
In particular \(\chi_A=I(J:A)\le H(J)\). If a preparation is produced by
a tree, apply (C25.2) to the complete leaf ensemble: its total charge is
\(I(J_{\rm leaf}:A)\), not the sum of repeatedly charged residual input
divergences at every node.

*Proof.* Expand all three entropies in (C25.0), obtaining
\[
t_F(\beta)-\sum_jq_jt_F(\sigma_j)=2\chi_B-2\chi_E-\chi_A.
\]
Subtracting from the same ceiling \(a_F\) gives (C25.2). For the cq state
\(\sum_jq_j|j\rangle\langle j|\otimes\sigma_j\), ordinary data processing
applied separately to \(F\) and \(F^c\) gives
\(0\le\chi_B,\chi_E\le\chi_A\). Thus the right side's correction lies in
\([-3\chi_A,\chi_A]\). Finally \(\chi_A=I(J:A)\le H(J)\). No convexity
of \(t_F\), stationarity of \(\beta\), or optimality of its marginals was
assumed. ∎

**Corollary C25.2 (common-root joint preparation).**
For any \(\tau=\sum_jq_j\sigma_j\) on \(A_n\otimes A_n\), let
\(\sigma_{ij}=\operatorname{Tr}_{3-i}\sigma_j\). Then
\[
\sum_jq_j[\delta_K(\sigma_{1j})+\delta_K(\sigma_{2j})]
\le\delta_K(\tau_1)+\delta_K(\tau_2)+\chi_{A_1}+\chi_{A_2}.
\tag{C25.4}
\]
More importantly, retain the signed cancellation before bounding:
\[
\boxed{g(\tau)=\sum_jq_jg(\sigma_j)
+2\chi_{B_1B_2}-2\chi_{E_1E_2}-\chi_{A_1A_2}.}
\tag{C25.5}
\]
Hence
\[
g(\tau)\le\sum_jq_jg(\sigma_j)+\chi_{A_1A_2}
\le\max_jg(\sigma_j)+H(J).
\tag{C25.6}
\]
Proof: apply Theorem C25.1 to the same fixed product channel \(F\), with
ceiling \(2a_K\); the algebra does not require that ceiling to be optimal
for \(F\). Equation (C25.4) follows from its marginal applications. ∎

Thus there is a legal way to transfer external local deficits through a
low-information input preparation. It does **not** say that the resulting
branch channels are the original channel if one instead conditions its
bath, nor that the branch inputs become near-optimal.

## 2. A computable external Gibbs improvement, without a global-convergence claim

Let \(\beta>0\) on the allowed input space. Output logarithms below act on
the fixed output supports generated from that input space. Set
\[
M_{F,\beta}=\log_2\beta+2F^{c\dagger}\log_2(F^c\beta)
-2F^\dagger\log_2(F\beta).
\tag{C25.7}
\]
The trace and differential satisfy
\[
\operatorname{Tr}\beta M_{F,\beta}=t_F(\beta),\qquad
dt_F(\beta)[Y]=\operatorname{Tr}YM_{F,\beta}
\quad(\operatorname{Tr}Y=0).
\]
For every \(\rho\), direct expansion of relative entropies gives
\[
\begin{split}
t_F(\rho)-t_F(\beta)-\operatorname{Tr}(\rho-\beta)M_{F,\beta}
={}&D(\rho\Vert\beta)+2D(F^c\rho\Vert F^c\beta)
-2D(F\rho\Vert F\beta).
\end{split}\tag{C25.8}
\]
Input-to-receiver DPI makes the remainder at least \(-D(\rho\Vert\beta)\).
Therefore
\[
t_F(\rho)\ge t_F(\beta)+\operatorname{Tr}(\rho-\beta)M_{F,\beta}
-D(\rho\Vert\beta).
\tag{C25.9}
\]

**Theorem C25.3 (legal Gibbs improvement).** Define
\[
z_\beta=\operatorname{Tr}2^{\log_2\beta+M_{F,\beta}},\qquad
\beta^+=\frac{2^{\log_2\beta+M_{F,\beta}}}{z_\beta},\qquad
v_F(\beta)=\log_2z_\beta-t_F(\beta).
\tag{C25.10}
\]
Then
\[
\boxed{0\le v_F(\beta)=D(\beta\Vert\beta^+)
\le t_F(\beta^+)-t_F(\beta)\le\delta_F(\beta).}
\tag{C25.11}
\]
For a sequence \(\beta_{r+1}=\beta_r^+\),
\[
\sum_{r=0}^{m-1}D(\beta_r\Vert\beta_{r+1})
\le t_F(\beta_m)-t_F(\beta_0)\le\delta_F(\beta_0).
\tag{C25.12}
\]
Thus (C25.10) is an explicit local reoptimization witness, with a genuinely
telescoping budget and no unknown \(G_n\) or regularized capacity in its
definition. It is not guaranteed to recover all of the deficit.

*Proof.* The logarithm of \(\beta^+\) is
\(\log_2\beta+M_{F,\beta}-(\log_2z_\beta)I\), even when the two summands do
not commute. This gives
\[
D(\beta\Vert\beta^+)=\log_2z_\beta-\operatorname{Tr}\beta M_{F,\beta}
=v_F(\beta)\ge0.
\]
The Gibbs variational principle, or just nonnegativity of
\(D(\rho\Vert\beta^+)\), shows that the maximum of the right side of
(C25.9) is \(\log_2z_\beta\), attained by \(\rho=\beta^+\).
This proves the middle inequality. The last inequality is the definition
of \(a_F\); summation proves (C25.12). More explicitly, (C25.8) gives
\[
\begin{split}
t_F(\beta^+)-t_F(\beta)-D(\beta\Vert\beta^+)
=2\{D(\beta^+\Vert\beta)-D(F\beta^+\Vert F\beta)
+D(F^c\beta^+\Vert F^c\beta)\}\ge0.
\end{split}\tag{C25.13}
\]
This identity also verifies all signs. ∎

For a product reference,
\[
M_{F_1\otimes F_2,\beta_1\otimes\beta_2}
=M_{F_1,\beta_1}\otimes I+I\otimes M_{F_2,\beta_2}.
\]
Consequently the Gibbs map factorizes exactly. A product initialization
never explores an entangled input, regardless of the number of these
steps. A rank-deficient initialization must first be regularized if one
wants to explore states outside its support; optimizing only within that
support does not certify the full external optimum.

## 3. Actual singlet symmetry makes the first-order witness blind to linear regret

**Theorem C25.4 (symmetric stationary state with extensive actual regret).**
Let \(\omega_n=I_{A_n}/d_n\). For every physical parameter \(0<p<1/4\),
\[
M_{K,\omega_n}=t_K(\omega_n)I_{A_n},\qquad
\omega_n^+=\omega_n,\qquad v_K(\omega_n)=0.
\tag{C25.14}
\]
Nevertheless, write
\[
H_4(p)=h_2(p)+p\log_2 3.
\]
Then
\[
\boxed{\delta_K(\omega_n)\ge
[2H_4(p)-1]n-3\log_2(n+1)-3\log_2(n/2+1).}
\tag{C25.15}
\]
In particular, uniformly for \(p\in[1/8,1/4)\) and every even \(n\ge128\),
\[
\delta_K(\omega_n)>n/8,
\tag{C25.16}
\]
while its explicit first-order witness is identically zero. The interval
is an analytic illustration, not a restriction to a diagnostic value
\(p=1/5\). More generally (C25.15) is extensive on every parameter compact
set on which \(H_4(p)>1/2\).

*Proof of stationarity.* Schur-Weyl duality identifies the action of
\(S_n\) on the full singlet with the irreducible Specht representation
of shape \((n/2,n/2)\). Denote it by \(D_g\). Physical product depolarizing
noise is permutation covariant. Its full Pauli Stinespring isometry
\[
W=\sum_P\sqrt{w_P}\,PV_n\otimes|P\rangle,
\qquad w_P=(1-p)^{n-|P|}(p/3)^{|P|},
\]
satisfies
\[
WD_g=(U_g^B\otimes U_g^E)W,
\]
where \(U_g^B\) permutes the physical output spins and \(U_g^E\) permutes
the Pauli-word labels. Hence the two outputs of \(\omega_n\), their
support logarithms, and their adjoint pullbacks are covariant. In
particular \(M_{K,\omega_n}\) commutes with all \(D_g\). Irreducibility
and Schur's lemma imply it is a scalar; its expectation fixes that scalar
to \(t_K(\omega_n)\). Substitution into (C25.10) proves (C25.14).

*Proof of the regret lower bound.* Every one-spin marginal of every input
supported in the full singlet is \(I_2/2\): it is invariant under the
fundamental irreducible \(SU(2)\) action. Let \(R\) purify such an input.
Using the mutual-information chain rule and DPI, for each \(j\),
\[
\begin{split}
I(R:B_j\mid B_{<j})
&=I(RB_{<j}:B_j)-I(B_{<j}:B_j)\\
&\le I(RB_{<j}:B_j)
\le I(RA_{\ne j}:B_j)
=2-H_4(p).
\end{split}
\tag{C25.17}
\]
Here the state on \(RA_{\ne j}B_j\) is formed by applying only the \(j\)-th
physical channel to the original purification; tracing and noisy
processing of its other inputs produces \(RB_{<j}B_j\). The last equality
uses that \(RA_{\ne j}\) purifies \(I_2/2\): the one-use reference-output
state is Bell-diagonal with probabilities \((1-p,p/3,p/3,p/3)\).
Thus
\[
I(R:B^n)\le n[2-H_4(p)].
\]
Since \(t_K(\rho)=2I(R:B^n)-3S(\rho)\),
\[
t_K(\omega_n)\le 2n[2-H_4(p)]-3\log_2d_n.
\tag{C25.18}
\]
The elementary central-binomial estimate
\(\binom n{n/2}\ge2^n/(n+1)\) implies
\[
\log_2d_n\ge n-\log_2(n+1)-\log_2(n/2+1).
\]
Finally \(a_K\ge0\), because every pure input has \(t_K=0\). Combining
these statements gives (C25.15).

For the explicit range in (C25.16), \(H_4\) is increasing for \(p<3/4\).
Also
\[
H_4(1/8)=3-\frac78\log_2 7+\frac18\log_2 3>\frac{23}{32},
\]
where the strict inequality is exactly the integer inequality
\(81\cdot2^{73}>7^{28}\). Hence the leading coefficient in (C25.15)
exceeds \(7/16\). At \(n=128\),
\[
3\log_2[(129)(65)]<40=\frac5{16}\,128,
\]
certified by \((129\cdot65)^3<2^{40}\). The function
\[
\frac5{16}n-3\log_2[(n+1)(n/2+1)]
\]
is increasing for \(n\ge128\): its derivative is
\(5/16-(3/\ln2)[1/(n+1)+1/(n+2)]>0\), even with
the crude bound \(\ln2>1/2\). This proves (C25.16). ∎

**Corollary C25.5 (all deterministic equivariant updates have this blind spot).**
If a deterministic map \(\mathcal U\) from singlet input states to input
states satisfies
\[
\mathcal U(D_g\rho D_g^\dagger)=D_g\mathcal U(\rho)D_g^\dagger
\quad(g\in S_n),
\]
then \(\mathcal U(\omega_n)=\omega_n\). This follows directly from
irreducibility and trace one. Thus merely changing the first-order
algorithm while preserving deterministic equivariance does not fix the
problem. External optimization must allow a genuine symmetry-breaking
choice or retain a set/ensemble of choices before averaging.

There are legal finite improvements: any pure input \(\psi\) satisfies
\(t_K(\psi)=0\), so when (C25.15) is positive the jump from \(\omega_n\)
to \(\psi\) improves the score extensively. Along
\(\rho_s=(1-s)\omega_n+s\psi\), the first derivative at zero is zero,
but the exact second-derivative identity gives
\[
-t_K(\omega_n)=\int_0^1(1-s)
\{J_{\rho_s}(Y)+2J_{K^c\rho_s}(K^cY)-2J_{K\rho_s}(KY)\}\,ds,
\quad Y=\psi-\omega_n.
\tag{C25.19}
\]
This is an actual local finite-ray source of positive integrated
curvature. All component integrals are finite by the relative-entropy
formula and DPI from the faithful input \(\omega_n\); no smallest-output-
eigenvalue assumption is needed. It shows concretely why a useful
external payment may require finite spectral excursions or true
curvature information rather than stationarity.

## 4. Low-information preparation cannot universally remove external regret

**Theorem C25.6 (linear information cost of preparing near-optimal branches).**
For every exact preparation \(\omega_n=\sum_jq_j\sigma_j\),
\[
\chi_A\ge\frac{\delta_K(\omega_n)-\sum_jq_j\delta_K(\sigma_j)}3.
\tag{C25.20}
\]
In the analytic range of (C25.16), if the average branch deficit is at
most \(n/16\), then
\[
I(J:A_n)=\chi_A>n/48.
\tag{C25.21}
\]
More generally, at any fixed parameter with \(H_4(p)>1/2\), average
\(o(n)\) branch deficit forces
\[
\liminf_{n\to\infty}\frac{\chi_A}{n}
\ge\frac{2H_4(p)-1}{3}>0.
\tag{C25.22}
\]
*Proof.* Rearrange the lower bound of (C25.3), then use (C25.15)--(C25.16).
The logarithmic dimension terms vanish after division by \(n\). ∎

This is an actual-model obstruction to a proposed universal preliminary
step of “use an \(O(\log n)\)-information input ensemble and make all
local branches near-optimal.” It is not a counterexample to the desired
signed-gain inequality. A successful converse can instead keep and spend
the original extensive \(\delta_i\); it must not pretend to erase them
at negligible cost.

## 5. Which spectral preparations preserve the root and which do not

**Lemma C25.7 (exact local-shell compatibility criterion).** Let
\(Q_{ij}\) be orthogonal spectral-shell projectors for marginal \(\tau_i\),
and \(Q_{jk}=Q_{1j}\otimes Q_{2k}\). There is an exact ensemble
\(\tau=\sum_{jk}q_{jk}\sigma_{jk}\), with each \(\sigma_{jk}\) supported in
\(Q_{jk}\), if and only if
\[
\tau=\sum_{jk}Q_{jk}\tau Q_{jk}.
\tag{C25.23}
\]
*Proof.* A state supported in one orthogonal block has no off-block
matrix elements; summing preserves that property. Conversely, if
(C25.23) holds, take \(q_{jk}=\operatorname{Tr}Q_{jk}\tau\) and normalize
the nonzero blocks. ∎

For an actual permitted counterexample to automatic compatibility,
choose any two orthonormal singlet vectors \(u,v\) (possible at even
\(n\ge4\)) and
\[
|\Psi_\lambda\rangle=\sqrt\lambda\,|u,u\rangle+
\sqrt{1-\lambda}\,|v,v\rangle,\qquad\lambda\ne\tfrac12.
\]
If the marginal shells separate \(u\) and \(v\), its off-diagonal
\(|u,u\rangle\langle v,v|\) term violates (C25.23). The root-preserving
Bayesian/HJW construction
\[
q_j\sigma_j=\tau^{1/2}Q_j\tau^{1/2}
\]
does always sum to \(\tau\), but it does not preserve the shell support.
For this pure \(\tau\), every nonzero \(\sigma_j\) is \(\tau\) itself.

Nor can branch product references silently replace the original one.
For a general preparation, put \(\beta_j=\sigma_{1j}\otimes\sigma_{2j}\)
and \(\beta=\tau_1\otimes\tau_2\). Exactly,
\[
\sum_jq_j\beta_j-\beta
=\sum_jq_j(\sigma_{1j}-\tau_1)\otimes(\sigma_{2j}-\tau_2).
\tag{C25.24}
\]
The right side need not vanish; a half-half mixture of \(|u,u\rangle\)
and \(|v,v\rangle\) already gives a counterexample. Thus (C25.5) is a
whole signed-entropy transfer. It does not justify an equality between
the individual hockey-stick functions at each \(\gamma\).

## 6. High-threshold reduction with all external deficits retained

For states \(\rho,\sigma\), let
\[
E_\gamma(\rho\Vert\sigma)=\operatorname{Tr}(\rho-\gamma\sigma)_+,
\quad\gamma\ge1.
\]
We use the primary integral representation of quantum relative entropy
(Frenkel; Hirche--Tomamichel),
\[
D(\rho\Vert\sigma)=\frac1{\ln2}\int_1^\infty
\left[\frac{E_\gamma(\rho\Vert\sigma)}\gamma+
\frac{E_\gamma(\sigma\Vert\rho)}{\gamma^2}\right]d\gamma.
\tag{C25.25}
\]
For \(\beta=\tau_1\otimes\tau_2\), write
\[
H_\gamma(\tau)=E_\gamma(\tau\Vert\beta)
+2E_\gamma(F^c\tau\Vert F^c\beta)
-2E_\gamma(F\tau\Vert F\beta),
\]
\[
\mathcal H_\Gamma(\tau)=\frac1{\ln2}\int_\Gamma^\infty
\frac{H_\gamma(\tau)}\gamma\,d\gamma,\qquad
L_\Gamma=3\log_2\Gamma+\frac3{\ln2}.
\tag{C25.26}
\]
The support of \(\tau\) lies in that of its product of marginals, so the
integrals are finite by input DPI. Since \(0\le E_\gamma\le1\), the
signed combination lies in \([-2,3]\). Its removed forward interval
contributes at most \(3\ln\Gamma\), and its entire reverse part at most
\(3\). Thus
\[
|\Xi(\tau)-\mathcal H_\Gamma(\tau)|\le L_\Gamma.
\tag{C25.27}
\]
This inequality is uniform in blocklength and parameters; it is a
truncation estimate, not a bound for the remaining signed tail.

Let \(r_\Gamma(\tau)=\mathcal H_\Gamma(\tau)-\delta_K(\tau_1)-\delta_K(\tau_2)\).
Combining (C25.5) and (C25.27), any true preparation obeys
\[
r_\Gamma(\tau)\le\sum_jq_jr_\Gamma(\sigma_j)+\chi_{A_1A_2}+2L_\Gamma.
\tag{C25.28}
\]
This transfer permits each branch to use its own true product of
marginals, but only after integrating the signed information and paying
the stated errors. It is not a pointwise cone replacement.

### 6.1 Explicit reduction to globally flat projectors

For completeness we give a fully explicit closure interface. The fact
that global spectral flattening costs \(O(\log n)\) is compatible with
earlier rounds' flat-code normal forms; the point here is retaining the
true external deficits and the high-threshold signed remainder in that
normal form.

Let \(D=d_n^2\le2^{2n}\), and choose \(0<\eta,\epsilon\le1/2\). Discard only
as a separately retained branch the eigenspaces of \(\tau\) with
eigenvalue below \(\eta/D\). Their total weight \(q_0\le\eta\). Partition
the remaining spectrum into geometric intervals of ratio at most
\(1+\epsilon\). There are at most
\[
m=\left\lceil\frac{\ln(D/\eta)}{\ln(1+\epsilon)}\right\rceil
\tag{C25.29}
\]
nonzero intervals. The resulting exact, root-compatible preparation is
\[
\tau=q_0\sigma_0+\sum_{j=1}^m q_j\sigma_j.
\]
If \(P_j\) supports the \(j\)-th spectral interval, put
\(\pi_j=P_j/\operatorname{rank}P_j\). The ratio bound implies
\(\frac12\|\sigma_j-\pi_j\|_1\le\epsilon\). The input-label cost is at
most \(\log_2(m+1)\).

We use the elementary entropy continuity bound
\[
|S(\rho)-S(\sigma)|\le e\log_2 d+g_2(e),\qquad
g_2(e)=(1+e)\log_2(1+e)-e\log_2e,
\tag{C25.30}
\]
where \(e=\frac12\|\rho-\sigma\|_1\). One self-contained proof writes
\(\rho-\sigma=e(\zeta_+-\zeta_-)\) and compares the entropy of
\((\rho+e\zeta_-)/(1+e)=(\sigma+e\zeta_+)/(1+e)\), using the lower and
upper entropy bounds for a binary mixture. The dimensions of the product
channel's input, receiver, and full Pauli bath are at most
\(2^{2n},2^{2n},2^{4n}\), respectively. Trace distance contracts through
each channel. Consequently
\[
|t_F(\sigma_j)-t_F(\pi_j)|\le14n\epsilon+5g_2(\epsilon).
\tag{C25.31}
\]

**Theorem C25.8 (sufficient flat-state high-tail theorem, with explicit transfer).**
Suppose a proven uniform estimate for all nonzero projectors
\(P\subset A_n\otimes A_n\) is
\[
\mathcal H_{\Gamma_n}(P/\operatorname{rank}P)
\le\delta_K(\pi_1)+\delta_K(\pi_2)+h_n^{\rm flat},
\quad\pi=P/\operatorname{rank}P.
\tag{C25.32}
\]
Then
\[
\boxed{G_n\le(h_n^{\rm flat})_++L_{\Gamma_n}
+\log_2(m+1)+14n\epsilon+5g_2(\epsilon)+2n\eta.}
\tag{C25.33}
\]
No marginal flatness or local optimality is assumed.

*Proof.* By (C25.27), (C25.32) implies \(g(\pi_j)\le h_n^{\rm flat}+L_\Gamma\).
By (C25.31), the same bound for \(g(\sigma_j)\) has the additional
continuity cost. For the retained low-spectrum branch,
\(g(\sigma_0)\le t_F(\sigma_0)\le S(\sigma_0)\le\log_2D\le2n\), since
\(a_K\ge0\) and \(t_F=S-2I(R:E)\). Apply (C25.6), retain its single
common input-label charge, and use \(q_0\le\eta\). Taking the supremum
over \(\tau\) proves the result. ∎

Set \(\eta=\epsilon=n^{-2}\), \(\Gamma_n=n^c\) for fixed \(c>0\).
For \(n\ge2\), (C25.29) gives \(m\le3n^3\), hence
\(\log_2(m+1)\le3\log_2n+2\). Indeed
\(\ln(Dn^2)\le(2\ln2+1)n<\frac{12}5n\), whereas
\(\ln(1+n^{-2})\ge\frac45n^{-2}\). Therefore
\[
G_n\le(h_n^{\rm flat})_++A\log_2n+B+\frac{16}{n}+5g_2(n^{-2}),
\quad A=3(1+c),\quad B=2+\frac3{\ln2}.
\tag{C25.34}
\]
All transfer terms are explicitly dyadically summable. In fact
\(g_2(n^{-2})\le n^{-2}(2\log_2n+2)\), and their contribution to
\(\sum_{j\ge0}G_{2^jn}/(2^{j+1}n)\) is at most
\[
\boxed{
\frac{A(\log_2n+1)+B}{n}
+\frac{32}{3n^2}
+\frac{40(\log_2n+1)}{7n^3}
+\frac{40}{49n^3}.}
\tag{C25.35}
\]
This is a computable convergence error for the **transfer**, not for the
still unproved physical flat-state bound \(h_n^{\rm flat}\).

### 6.2 The finite-band version supplied by the root analysis

The common root's `../root/TESTING_BAND.md` strengthens the high-threshold
description to the finite band
\[
\mathcal B_{n,\Gamma}(\tau)=\frac1{\ln2}\int_\Gamma^{\Gamma d_n^2}
\frac{H_\gamma(\tau)}\gamma\,d\gamma.
\]
The bound used in the external-regret interface is
\[
|\Xi(\tau)-\mathcal B_{n,\Gamma}(\tau)|
\le C_{n,\Gamma}:=L_\Gamma+\frac{3(d_n^2-1)}{2\Gamma d_n^2\ln2}
\le L_\Gamma+\frac3{2\Gamma\ln2}.
\tag{C25.37}
\]
It does not assert a uniform \(D_{\max}(\tau\Vert\tau_1\otimes\tau_2)\)
cutoff. Such a cutoff is false for nearly singular entangled pure
states. Rather, the discarded testing **mass** has a dimension budget.
For clarity, the budget can be checked directly. Write
\(X=\tau-\beta\), \(\beta=\tau_1\otimes\tau_2\), on their common marginal
support. The natural-unit BKM form obeys
\[
g_\beta(X)\le\operatorname{Tr}(\beta^{-1/4}\tau\beta^{-1/4})^2-1
\le r_1r_2-1\le d_n^2-1.
\]
The first inequality follows from
\((\ln a-\ln b)/(a-b)\le1/\sqrt{ab}\). For the second, set
\(Y=\beta^{-1/4}\tau\beta^{-1/4}\ge0\) and use
\(\operatorname{Tr}Y^2\le(\operatorname{Tr}Y)^2\). If the marginal
eigenvalues are \(\lambda_i,\mu_j\), and
\(p_{ij}=\langle ij|\tau|ij\rangle\), Cauchy--Schwarz gives
\[
\operatorname{Tr}Y=\sum_{ij}\frac{p_{ij}}{\sqrt{\lambda_i\mu_j}}
\le\sqrt{\Big(\sum_{ij}\frac{p_{ij}}{\lambda_i}\Big)
\Big(\sum_{ij}\frac{p_{ij}}{\mu_j}\Big)}=\sqrt{r_1r_2}.
\]
The same primary testing-integral theorem at \(\alpha=2\) yields
\[
g_\beta(X)=2\int_1^\infty
[E_\gamma(\tau\Vert\beta)+\gamma^{-3}E_\gamma(\beta\Vert\tau)]d\gamma.
\]
Consequently the input forward tail above \(\Lambda\) is at most
\((d_n^2-1)/(2\Lambda\ln2)\). Testing DPI and the signed coefficient
bound \(|H_\gamma|\le3E_\gamma(\tau\Vert\beta)\), with
\(\Lambda=\Gamma d_n^2\), prove (C25.37).

Every same-root preparation statement and flat-state closure theorem in
§6 remains true with \(\mathcal H\) replaced by \(\mathcal B\) and
\(L_\Gamma\) replaced by \(C_{n,\Gamma}\). In particular, proving
\[
\mathcal B_{n,n^c}(\pi)\le\delta_K(\pi_1)+\delta_K(\pi_2)
+h_n^{\rm flat}\quad\text{for every globally flat }\pi
\tag{C25.38}
\]
would imply (C25.34), with the additional explicit term
\(3/(2n^c\ln2)\). Its dyadic contribution is at most
\[
\frac{3}{4\ln2\,(1-2^{-1-c})}\,n^{-1-c}.
\tag{C25.39}
\]
This is a finite-band **sufficient condition**, not a proof of the
remaining \(h_n^{\rm flat}\). It also makes clear that local finite-ray
witnesses must pay the full signed band, rather than merely match
threshold supports at the endpoint.

## 7. Exact remaining physical inequality and a finite-ray variant

The role-C work leaves the following first physical question unresolved:
can the actual Pauli-weighted singlet kernel prove (C25.38) with an
explicit sublinear, dyadically summable \(h_n^{\rm flat}\)? The complement
cone representation being developed by role B should be used in the
same forward comparison, with the original root and actual product
reference retained. Neither a disappearing high threshold nor a
low-information preparation that eliminates all external deficits is a
valid substitute.

A stronger, genuinely testable sufficient certificate would choose a
specified finite collection of **legal external states**
\(\{\zeta_{i,r}(P)\}_r\subset\mathcal D(A_n)\), and establish
\[
\mathcal B_{n,\Gamma_n}(\pi)\le W_1(\pi_1;P)+W_2(\pi_2;P)+h_n^{\rm flat},
\]
\[
W_i(\pi_i;P)=\max\big\{0,\max_r[t_K(\zeta_{i,r}(P))-t_K(\pi_i)]\big\}.
\tag{C25.36}
\]
Each \(W_i\le\delta_K(\pi_i)\) automatically. Its definition uses only
specified finite-block physical scores, not \(G_n\), \(R\), or a
conditioned replacement channel. The Gibbs states in §2 provide some
legal candidates, but §3 proves that they cannot be the entire family.
Pure-state jumps provide an essential explicit symmetry-breaking witness
when the marginal score is negative. The remaining difficulty is a
weighted-kernel theorem constructing enough finite-ray witnesses to pay
the positive joint high-threshold curvature for all hard flat inputs.
We have not proved that construction.

## 8. Relation to R22/R23 and what is actually new here

The modular remainder (C25.8) and the warning about conditional optimizer
regret are inherited from R23; their formulas are rederived here to make
the new statements checkable. Global flat-code normal forms also
predate this round. The role-C additions are:

1. The exact two-sided **same-channel preparation** transport and its
   single-charge signed common-root use, distinguished from bath-branch
   transport whose channels change.
2. A legal explicit Gibbs improvement and a full actual-model blindness
   theorem: full-singlet permutation symmetry fixes the maximally mixed
   input while its true external deficit is uniformly \(\Omega(n)\).
   This is stronger than a generic warning about nonconvex optimization.
3. A linear Holevo-information lower bound for any root-compatible
   preparation that tries to turn that symmetric root into near-optimal
   local inputs.
4. A high-threshold-to-flat-state sufficient theorem with an explicit
   dyadic transfer error, retaining all external deficits. Its unsolved
   physical hypothesis is stated in (C25.32), without claiming a new
   converse from a reformulation alone.

The master \(T_G\) bound remains open. These results narrow the permissible
payment mechanism: it must genuinely compare finite physical scores or
curvatures, must preserve common-root signed cancellation, and must keep
the original local deficits until they are actually spent.
