# Exact constant-composition obstruction to a uniformly sublinear memory potential

Conventions: logarithms have base 2. The channel is

\[
N(X)=\frac45X+\frac1{15}\sum_{P\in\{\sigma_x,\sigma_y,\sigma_z\}}PXP.
\]

Equivalently,
\(N(X)=\eta X+(1-\eta)\operatorname{Tr}(X)I/2\),
\(\eta=11/15\). Thus the total Pauli error is \(q=1/5\), not \(1-\eta\).

This note gives an independent, exact proof of the reduction obstruction
identified by the entropy/reduction agent. No approximate purification,
typical-subspace trace-norm estimate, optimizer, or spectral numerical
calculation is used in the theorem.

## 1. The proposed increment template

Write \(J_n(\omega)=I_c(\omega,N^{\otimes n})\). Suppose a fixed integer
\(b\ge1\), a real number \(R\), and real-valued functionals \(\Phi_n\)
satisfy, for every \(n\) and every \(n+b\)-qubit input \(\omega\),

\[
J_{n+b}(\omega)-J_n(\omega_{1:n})
\le bR+\Phi_{n+b}(\omega)-\Phi_n(\omega_{1:n}),                 \tag{1}
\]

with a *uniform* endpoint bound

\[
f(n):=\sup_{\omega}|\Phi_n(\omega)|=o(n).                    \tag{2}
\]

Then necessarily

\[
\boxed{R\ge1.}                                             \tag{3}
\]

Consequently this template cannot yield any nontrivial qubit-capacity
converse. In the hidden-branch loss notation
\(\mathcal L_n=n/5-J_n\), its equivalent lower-increment template
has \(R=1/5-\ell\), so it forces \(\ell\le-4/5\).
The obstruction is to the *uniform local increment requirement*. It does
not invalidate an all-block bound such as \(J_n\le0.09719n\).

The constant one is attainable within this method family, so (3) is an
exact characterization, not just an obstruction. Indeed, replace the new
block's channel by the identity, apply output data processing, and then
subadditivity:

\[
\begin{aligned}
J_{n+b}(\omega)
&\le I_c(\omega,N^{\otimes n}\otimes\mathrm{id}_{A_{n+1:n+b}})\\
&=S(B^n A_{n+1:n+b})-S(E^n)\\
&\le J_n(\omega_{1:n})+S(\omega_{n+1:n+b})\\
&\le J_n(\omega_{1:n})+b.
\end{aligned}
\]

Thus \(R=1,\Phi=0\) always works, for any channel on the new physical
qubits. For the present noisy channel, even an arbitrary uniformly
sublinear potential cannot improve that pointwise constant.

## 2. A two-branch input with almost one negative coherent bit per input entropy

For integers \(m,s\ge1\), let \(p=2^{-s}\), and define

\[
\rho_{m,p}=(1-p)|0^m\rangle\langle0^m|+p|1^m\rangle\langle1^m|.
\]

Its entropy is exactly \(h_2(p)\). The two conditional inputs are pure, so
the conditional Bob and environment entropies coincide and

\[
J_m(\rho_{m,p})=\chi(U:B)-\chi(U:E).                         \tag{4}
\]

Put \(w=13/15\), \(v=2/15\). Bob's two conditional states are the
commuting product distributions \((w,v)^{\otimes m}\) and
\((v,w)^{\otimes m}\). Donald's identity gives

\[
\chi(U:B)
=pD(B_1\Vert B_0)-D((1-p)B_0+pB_1\Vert B_0)
\le p\,m\frac{11}{15}\log_2\frac{13}{2}<2mp.                \tag{5}
\]

The strict final inequality follows without transcendental arithmetic:
\(13^{11}<2^{41}\), hence
\((11/15)\log_2(13/2)<2\).

For one use choose the minimal Pauli environment basis \(0,x,y,z\). Its
conditional states are

\[
E_0=|a_0\rangle\langle a_0|+|b_0\rangle\langle b_0|,
\quad
E_1=|a_1\rangle\langle a_1|+|b_1\rangle\langle b_1|,
\]

where

\[
a_0=(\sqrt{4/5},0,0,\sqrt{1/15}),\quad
a_1=(\sqrt{4/5},0,0,-\sqrt{1/15}),
\]
\[
b_0=(0,\sqrt{1/15},i\sqrt{1/15},0),\quad
b_1=(0,\sqrt{1/15},-i\sqrt{1/15},0).
\]

The sign of \(i\) can be exchanged by an environment basis convention.
The \(a\) and \(b\) sectors are orthogonal,
\(\lVert a_i\rVert^2=13/15\), \(\lVert b_i\rVert^2=2/15\),
\(\langle a_0,a_1\rangle=11/15\), and
\(\langle b_0,b_1\rangle=0\). If \(P_0\) projects onto
\(\operatorname{supp}E_0\), then

\[
\operatorname{Tr}(P_0E_1)
=\frac{(11/15)^2}{13/15}=\frac{121}{195}.                    \tag{6}
\]

Measure the environment with
\(\{P_0^{\otimes m},I-P_0^{\otimes m}\}\). Outcome 1 has probability
zero for input branch 0 and probability

\[
c_m:=1-(121/195)^m
\]

for branch 1. Data processing and concavity of binary entropy give

\[
\begin{aligned}
\chi(U:E)&\ge h_2(pc_m)-p h_2(c_m)\\
&\ge c_m h_2(p)-p.
\end{aligned}                                             \tag{7}
\]

As \(h_2(2^{-s})\ge s2^{-s}\), equations (4)--(7) prove the strictly
rational lower bound

\[
\boxed{
-\frac{J_m(\rho_{m,2^{-s}})}{h_2(2^{-s})}
>1-(121/195)^m-\frac{2m+1}{s}.
}                                                         \tag{8}
\]

For example, \((m,s)=(20,100000)\) makes the right side larger than
\(0.99951838\). Letting first \(s\to\infty\) and then \(m\to\infty\)
makes it tend to one. These are not capacity lower bounds: their coherent
information is negative. They measure how many coherent bits can be
restored by subsequently sending a compressed purifier of this input.

## 3. Exact constant-composition compression

Fix \(m\) and a rational \(p\in(0,1)\). For integers \(t\) with
\(k=pt\in\mathbb Z\), take the exact input

\[
\Omega_{t,k}=
\binom tk^{-1}\sum_{z\in\{0,1\}^t:\,|z|=k}
|z_1^m\cdots z_t^m\rangle\langle z_1^m\cdots z_t^m|.
                                                               \tag{9}
\]

Its rank is \(K_t=\binom tk\), its entropy is \(\log_2K_t\), and
each \(m\)-qubit marginal equals \(\rho_{m,p}\). Consequently the
total correlation of either output obeys

\[
\begin{aligned}
T(B_1\cdots B_t)
&=D(N^{\otimes mt}(\Omega_{t,k})\Vert N^{\otimes m}(\rho_{m,p})^{\otimes t})\\
&\le D(\Omega_{t,k}\Vert\rho_{m,p}^{\otimes t})
=d_t,\\
T(E_1\cdots E_t)&\le d_t,
\end{aligned}
\]

where

\[
d_t=-\log_2\bigl[\binom tk p^k(1-p)^{t-k}\bigr]\le\log_2(t+1).
                                                               \tag{10}
\]

The last bound is the standard binary type-class size bound, or follows
by observing that the probability of a mode of the binomial distribution
is at least \(1/(t+1)\) when \(k=pt\). In particular,

\[
\left|J_{mt}(\Omega_{t,k})-tJ_m(\rho_{m,p})\right|\le d_t,
\qquad
\log_2K_t=t h_2(p)+O(\log t).                              \tag{11}
\]

Take \(q_t=\lceil\log_2K_t\rceil\) new physical qubits. An exact
purification of \(\Omega_{t,k}\) fits in them:

\[
|\Xi_t\rangle=
K_t^{-1/2}\sum_{z:\,|z|=k}|z_1^m\cdots z_t^m\rangle|\iota(z)\rangle.
                                                               \tag{12}
\]

Here \(\iota\) is any injective binary label, not an extra noiseless
communication channel. Both the prefix and the appended purifier qubits
pass through the same physical channel \(N\). Since the entire input in
(12) is pure,

\[
J_{mt+q_t}(|\Xi_t\rangle\langle\Xi_t|)=0.                    \tag{13}
\]

## 4. Summing the increments

Sum (1) over the appended purifier qubits. For \(b>1\), append at most
\(b-1\) further pure qubits so the number appended is a multiple of
\(b\); if required also pad the prefix to a multiple of \(b\). Tensoring
pure input factors leaves coherent information unchanged. All padding
costs \(O(b)\) qubits. The potential terms telescope, yielding

\[
-J_{mt}(\Omega_{t,k})
\le(q_t+O(b))R+f(mt+q_t+O(b))+f(mt+O(b)).                    \tag{14}
\]

For fixed \(m,p\), all input lengths in (14) are linear in \(t\).
Divide by \(t\) and use (2), (11):

\[
-J_m(\rho_{m,p})\le h_2(p)R.                               \tag{15}
\]

For \(p=2^{-s}\), (8) implies
\(R>1-(121/195)^m-(2m+1)/s\) for every \(m,s\). Taking the two
limits proves \(R\ge1\).

## 5. Meaning for coding and a nontrivial next reduction

The obstruction uses classical mixtures with very low entropy and a
compressed purifier placed at the end. It does not require an efficient
quantum code, a positive coherent-information input, or a large memory
dimension per input qubit. It is allowed because a capacity converse must
cover all input states and all orders of their physical qubits.

Any useful local reduction must therefore retain a memory potential whose
endpoint difference can be *extensive* on this adversarial completion,
or impose and justify a restricted class of cut states rather than all
states. An unrestricted uniform \(o(n)\) bound discards exactly the
coherent information that the late purifier restores. An averaged-order
identity can cancel positive and negative increments, but its optimized
nonlocal correlation term still needs a separate bound.

The exact rank requirement \(K_t=\binom tk\approx2^{t h_2(p)}\) also
clarifies why retaining a single symmetric irrep is insufficient for a
rate-preserving CV reduction: extensive logical entropy can reside in
classical type multiplicities, even when every local block belongs to
the two-dimensional span of \(|0^m\rangle,|1^m\rangle\).

## 6. An extensive scalar input-entropy correction is also insufficient

A natural repair is an extensive scalar potential. Suppose, for fixed
\(a>-1\),

\[
\Delta J\le b\Gamma-a\Delta S(\omega)+\Delta\psi,
\qquad \sup_\omega|\psi_n(\omega)|=o(n).                    \tag{16}
\]

The same exact-type completion, with endpoint entropy going from
\(\log K_t\) to zero, implies

\[
\Gamma\ge1-a.                                              \tag{17}
\]

Take instead an arbitrarily long product of maximally mixed qubit
inputs. Its coherent information per qubit is
\(c_{\mathrm{hash}}=1-H_4\),
\(H_4=H(4/5,1/15,1/15,1/15)\), and its entropy is one per qubit.
Summing (16) gives

\[
\Gamma\ge a+c_{\mathrm{hash}}.                              \tag{18}
\]

For a reliable rate-\(r\) quantum code, the maximally mixed code input
has \(S(\omega_n)=nr+o(n)\) and \(J_n=nr+o(n)\). Thus summing (16)
can produce the upper bound \(r\le\Gamma/(1+a)\). But necessarily

\[
\boxed{
\frac{\Gamma}{1+a}
\ge\min_{a>-1}\frac{\max\{1-a,a+1-H_4\}}{1+a}
=\frac{2-H_4}{2+H_4}
>0.3162568.
}                                                         \tag{19}
\]

The minimizer of this lower envelope is \(a=H_4/2\). The conclusion
concerns the bound read from (16) alone through its terminal scalar
entropy; it does not rule out augmenting the argument by an independent
nonlocal inequality. It shows that merely replacing the failed
sublinear correction by a multiple of the input entropy cannot approach
the existing bound \(0.09719\).

For calibration, the particular extensive correction \(a=1\) does have
a valid all-input local inequality with
\(\Gamma=C_E(N)=2-H_4\). Purify the full input on \(RAC\), and denote
the old output by \(B\) and the new one by \(C'\). Then

\[
\begin{aligned}
\Delta[J+S]
&=I(R:BC')-I(RC:B)\\
&=I(R:C'\mid B)-I(C:B\mid R)\\
&\le I(RB:C')\le bC_E(N).
\end{aligned}
\]

Here \(C\) in \(I(RC:B)\) denotes the pre-channel new input. The
last inequality follows by purifying its marginal and using the
single-use entanglement-assisted information bound and its product
additivity. This recovers \(Q(N)\le C_E(N)/2\), a weak but legitimate
example of retaining an extensive memory endpoint and eliminating it
only using the terminal coding structure.

