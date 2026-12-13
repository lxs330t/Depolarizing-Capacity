# Exact memory increments and the uniform-potential obstruction

All entropies and divergences use base-two logarithms. This note proves
statements about the original physical qubit channel

\[
N(\tau)=\frac45\tau+\frac1{15}\sum_{j\in\{x,y,z\}}\sigma_j\tau\sigma_j,
\]

where the three \(\sigma_j\) are the Pauli matrices. Equivalently the total
Pauli-error probability is \(q=1/5\). Write
\(f_n(\rho)=I_c(\rho,N^{\otimes n})\). The symbols \(a=1/5\),
\(L_n=an-f_n\) are used only when translating back to the loss notation.

## 1. Two exact increment identities

Let \(\rho_{AC}\) be arbitrary, with \(A\) containing \(n\) physical
qubits and \(C\) containing \(b\) physical qubits. Fix a purification
\(\psi_{RAC}\). Apply the first \(n\) channel isometries
\(A\to BE\), then the last \(b\) isometries \(C\to DF\).
The resulting state \(R B E D F\) is pure.

By conditional-entropy chain rules,

\[
\begin{aligned}
f_{n+b}(\rho_{AC})-f_n(\rho_A)
 &=S(D|B)-S(F|E)\\
 &=f_b(\rho_C)-I(B:D)+I(E:F). \tag{1}
\end{aligned}
\]

There is a second identity which displays the change of reference system:

\[
\boxed{f_{n+b}(\rho_{AC})-f_n(\rho_A)
 =S(C|B)-I(R:F|BD).} \tag{2}
\]

Here \(S(C|B)\) is evaluated after the first \(n\) channels and before
the last \(b\) channels. To prove (2), observe that the prefix coherent
information uses the reference \(RC\), whereas the final coherent
information uses \(R\). Hence

\[
\begin{aligned}
\Delta f
 &=S(RC|B)-S(R|BD)\\
 &=S(C|RB)+I(R:D|B)\\
 &=S(C|RB)+I(R:DF|B)-I(R:F|BD)\\
 &=S(C|B)-I(R:F|BD).
\end{aligned}
\]

The third equality uses isometric invariance
\(I(R:C|B)=I(R:DF|B)\). In particular, for every finite-dimensional
channel on the newly added system,

\[
\Delta f\le S(C|B)\le \log_2|C|=b. \tag{3}
\]

The first two lines of the same derivation also give
\(\Delta f=S(C|RB)+I(R:D|B)\ge-S(C)\ge-b\). Thus the useful
dimension-free two-sided extension bound is \(|\Delta f|\le b\);
the physical input dimension, rather than the possibly larger
environment dimension, determines the cost.

In loss notation, the exact memory correction is

\[
\Delta L=ba-S(C|B)+I(R:F|BD). \tag{4}
\]

Neither \(S(C|B)\) nor the last conditional mutual information may be
replaced by a function of the new marginal alone. In particular a pure
full input has trivial final reference \(R\); then the last term in (2)
vanishes even though prefix coherent information can be strictly
negative. This is the mechanism behind the obstruction below.

## 2. Uniform sublinear potentials cannot improve the constant one

Fix any integer \(b\ge1\). Suppose functions \(\Phi_n\), defined on
all \(n\)-qubit states, satisfy

\[
f_{n+b}(\omega)-f_n(\operatorname{Tr}_C\omega)
 \le bR+\Phi_{n+b}(\omega)-\Phi_n(\operatorname{Tr}_C\omega) \tag{5}
\]

for every \(n\) and every input \(\omega\), and suppose

\[
\sup_{\rho\in\mathscr D((\mathbb C^2)^{\otimes n})}
 |\Phi_n(\rho)|=o(n). \tag{6}
\]

Then necessarily

\[
\boxed{R\ge1.} \tag{7}
\]

Since \(R=1\), \(\Phi=0\) is valid by (3), the best possible constant
in this entire class is exactly one. Equivalently, the proposed loss
template with \(R=a-\ell\) requires \(\ell\le-4/5\): it cannot even
recover the already known \(a=1/5\) converse.

### 2.1 A general entropy-normalized negative-information constraint

The following intermediate statement is useful independently. For any
fixed finite-block state \(\rho\) with \(S(\rho)>0\), a uniform
sublinear-potential inequality (5) forces

\[
R\ge -\frac{I_c(\rho,N^{\otimes m})}{S(\rho)}. \tag{8}
\]

One proof uses typical-subspace truncation of \(\rho^{\otimes t}\).
The truncated state has trace distance tending to zero, coherent
information \(t I_c(\rho,N^{\otimes m})+o(t)\), and rank at most
\(2^{t(S(\rho)+\delta)}\). An exact purification therefore needs at
most \(t(S(\rho)+\delta)+O(b)\) extra physical qubits. All of those
qubits also pass through \(N\). The coherent information of the final
pure full input is zero. Telescope (5) only over the appended purifier
qubits; its two potential endpoints differ by \(o(t)\). Divide by
\(t\), then send \(t\to\infty\) and \(\delta\downarrow0\).

For the states needed below there is a completely exact version that
uses no trace-distance limit or approximate purification.

### 2.2 Exact constant-composition construction

Fix \(m\ge1\), rational \(p\in(0,1)\), and set

\[
\rho_{m,p}=(1-p)|0^m\rangle\langle0^m|+p|1^m\rangle\langle1^m|.
\]

Take integers \(t\) for which \(pt\) is an integer, and let
\(\tau_t\) be the uniform mixture of all strings of \(t\) logical
blocks having exactly \(pt\) blocks equal to \(|1^m\rangle\), with
all other blocks equal to \(|0^m\rangle\). Then

\[
\begin{aligned}
r_t:=\operatorname{rank}\tau_t&=\binom t{pt},\\
S(\tau_t)&=\log_2 r_t=t h_2(p)+O(\log t),\\
D(\tau_t\Vert\rho_{m,p}^{\otimes t})
 &=-\log_2\Pr\{\operatorname{Bin}(t,p)=pt\}=O(\log t).
\end{aligned} \tag{9}
\]

Every logical-block marginal is exactly \(\rho_{m,p}\). By data
processing of relative entropy, the total correlations in the \(B\)
and \(E\) outputs each lie between zero and the last quantity in (9).
Thus

\[
I_c(\tau_t,N^{\otimes mt})
 =t I_c(\rho_{m,p},N^{\otimes m})+O(\log t). \tag{10}
\]

More explicitly the error is \(T(E_1:\cdots:E_t)-T(B_1:\cdots:B_t)\),
whose absolute value is at most the divergence in (9), rather than
twice that divergence.

Purify \(\tau_t\) in
\(k_t=b\lceil\log_2(r_t)/b\rceil\) physical qubits. A purification
exists exactly because \(2^{k_t}\ge r_t\). Order every purifier qubit
after all \(mt\) initial physical qubits. The final full input is pure,
so its coherent information after \(N^{\otimes(mt+k_t)}\) is exactly
zero. Telescoping (5) over these \(k_t/b\) increments yields

\[
-I_c(\tau_t,N^{\otimes mt})
 \le Rk_t+\Phi_{mt+k_t}(\Psi_t)-\Phi_{mt}(\tau_t). \tag{11}
\]

For fixed \(m,p\), both endpoint sizes are \(\Theta(t)\), so (6)
makes the potential difference \(o(t)\). Divide by \(t\) and use
\(k_t/t\to h_2(p)\) to obtain

\[
R\ge -\frac{I_c(\rho_{m,p},N^{\otimes m})}{h_2(p)}. \tag{12}
\]

If the template is stated only for prefix sizes divisible by \(b\),
choose \(t\) additionally divisible by \(b\). This changes no limit.

### 2.3 Exact environment support overlap

Use Pauli Kraus weights \((4/5,1/15,1/15,1/15)\). Let
\(E_0=N^c(|0\rangle\langle0|)\),
\(E_1=N^c(|1\rangle\langle1|)\), and let \(P_0\) project onto
\(\operatorname{supp}E_0\). In the \((I,Z)\) block the two output
vectors are

\[
v_\pm=(\sqrt{4/5},\ \pm\sqrt{1/15}),
\]

and in the \((X,Y)\) block the vectors are orthogonal. Therefore

\[
\operatorname{Tr}(P_0E_1)
 =\frac{(4/5-1/15)^2}{4/5+1/15}
 =\frac{121}{195}=:r. \tag{13}
\]

For \(m\) repetitions the support-overlap probability is \(r^m\).
The two-outcome environment measurement
\(\{P_0^{\otimes m},\mathds1-P_0^{\otimes m}\}\) is a classical
Z channel: the rare input is detected with probability

\[
c_m=1-r^m. \tag{14}
\]

Consequently

\[
\chi_E\ge h_2(pc_m)-p h_2(c_m)\ge c_m h_2(p)-p. \tag{15}
\]

The second inequality uses concavity \(h_2(pc_m)\ge c_mh_2(p)\)
and \(h_2(c_m)\le1\). Bob's single-site outputs are
\(B_0=\operatorname{diag}(13/15,2/15)\) and
\(B_1=\operatorname{diag}(2/15,13/15)\). The relative-entropy radius
identity gives

\[
\chi_B\le pD(B_1^{\otimes m}\Vert B_0^{\otimes m})
 =pm\frac{11}{15}\log_2\frac{13}{2}<2mp. \tag{16}
\]

The last comparison can be checked by the integer inequality
\(13^{11}<2^{41}\). Each conditional block input is pure, hence
\(I_c(\rho_{m,p},N^{\otimes m})=\chi_B-\chi_E\). For
\(p=2^{-s}\), \(h_2(p)\ge ps\), so

\[
\boxed{-\frac{I_c(\rho_{m,p},N^{\otimes m})}{h_2(p)}
 >1-\left(\frac{121}{195}\right)^m-\frac{2m+1}{s}.} \tag{17}
\]

First let \(s\to\infty\), then \(m\to\infty\), in (12). This proves
\(R\ge1\) using only exact finite states, exact purification, relative
entropy data processing, and elementary entropy bounds.

The same construction with \(\Phi=0\), together with (3), proves

\[
\sup_{n,\omega}\frac{
f_{n+b}(\omega)-f_n(\operatorname{Tr}_b\omega)}{b}=1
\qquad\text{for every fixed }b\ge1. \tag{18}
\]

Indeed if every increment were at most \(b(1-\varepsilon)\), summing
over the appended purifier would contradict (17) for sufficiently
large fixed \(m,s\) and then sufficiently large \(t\).

## 3. A linear input-entropy potential is also quantitatively weak

One might replace the uniform-smallness requirement by

\[
\Phi_n(\rho)=-\kappa S(\rho)+\psi_n(\rho),\qquad
\kappa\ge0,\quad \sup_\rho|\psi_n(\rho)|=o(n). \tag{19}
\]

The local inequality then bounds increments of
\(F_{\kappa,n}=f_n+\kappa S\). The exact-type construction above
forces

\[
R+\kappa\ge1. \tag{20}
\]

To see this, the full pure input has \(F_{\kappa}=0\), the initial
type input has entropy \(\log r_t\), and \(k_t/\log r_t\to1\).
Telescope as before and let the right side of (17) tend to one.

Let

\[
h=H_4(1/5)-1=h_2(1/5)+\frac15\log_2 3-1
 =0.038920595031593\ldots. \tag{21}
\]

For the maximally mixed product input,
\(f_n=-nh\) and \(S=n\). Applying the increment inequality to
successive maximally mixed blocks gives the second necessary condition

\[
R\ge\kappa-h. \tag{22}
\]

On a reliable quantum code with maximally mixed logical input,
\(S=\log K\) and \(f_n\ge\log K-o(n)\). Thus the resulting effective
capacity bound is \(Q\le R/(1+\kappa)\). Equations (20)-(22) imply

\[
\boxed{\frac{R}{1+\kappa}
 \ge\min_{\kappa\ge0}
 \frac{\max\{1-\kappa,\kappa-h\}}{1+\kappa}
 =\frac{1-h}{3+h}=0.3162568336\ldots.} \tag{23}
\]

The minimum occurs at \(\kappa=(1+h)/2\). Therefore a correction
consisting only of a linear input entropy plus a uniformly sublinear
remainder cannot yield a bound competitive with the existing strict
upper bound \(0.09719\).

This does not exclude a more structured extensive potential, a
different operational process with fixed reference, or an inequality
required only on an independently justified code class. Those are
different statements and need separate boundary/endpoint calibration.

## 4. What this says about the tight problem

The original marginal-prefix reduction question has a complete answer
at the level of unrestricted local increments: its exact worst-case
price is one physical qubit of coherent-information increase per
added physical qubit. That price is generated by late purification,
not by a high quantum communication rate of the noisy channel.

Hence an all-input prefix inequality must track the changing reference
or charge an extensive resource. The final rate statement requires a
separate theorem showing how that resource behaves on reliable codes.
Uniform \(o(n)\) boundary terms cannot absorb this effect. These
obstructions do not change the certified capacity interval; they
eliminate an otherwise tempting but nonviable proof template.

## 5. Full-Choi-rank generalization and a singlet-alphabet obstruction

Let \(M:\mathcal L(A)\to\mathcal L(B)\) be any channel with
\(d=|A|\ge2\) and strictly positive Choi matrix. Then

\[
\boxed{\sup_{m\ge1,\ S(\rho)>0}
\frac{-I_c(\rho,M^{\otimes m})}{S(\rho)}=1.} \tag{24}
\]

The upper bound follows from \(I_c(\rho,M)\ge-S(\rho)\). For the
lower bound, choose orthogonal pure input vectors \(\phi_0,\phi_1\).
Full Choi rank implies the Bob outputs \(B_0,B_1\) are full rank, so
\(D(B_1\Vert B_0)<\infty\). Choose a minimal Kraus representation
and let \(F_i\) be the matrix whose columns are \(K_\alpha\phi_i\).
Its row rank is \(|B|\), because \(B_i=F_iF_i^\dagger>0\). In the
standard Kraus-label convention the environment output is
\((F_i^\dagger F_i)^T\), so its support is the complex conjugate of
\(\operatorname{ran}F_i^\dagger\). Equality of environment supports
is therefore equivalent to equality of these row spaces.

These two environment supports cannot coincide. Otherwise their
row spaces coincide and there is an invertible matrix \(L\) such
that \(F_1=LF_0\), equivalently
\(K_\alpha\phi_1=LK_\alpha\phi_0\) for every Kraus operator. Full
Choi rank says that the Kraus operators span all of
\(\mathcal L(A,B)\). The same identity would hold for every linear
map \(K:A\to B\), contradicting a choice with \(K\phi_0=0\) and
\(K\phi_1\ne0\).

Let \(P_0\) be the first environment support projection. The supports
have equal dimension and differ, so
\(r=\operatorname{Tr}(P_0E_1)<1\). For \(m\) repetitions the
measurement \(\{P_0^{\otimes m},I-P_0^{\otimes m}\}\) detects the
rare second letter with probability \(c_m=1-r^m\). Exactly as in
(15)-(16),

\[
-I_c(\rho_{m,p},M^{\otimes m})
\ge c_mh_2(p)-p[1+mD(B_1\Vert B_0)]. \tag{25}
\]

First send \(p\downarrow0\), then \(m\to\infty\), to prove (24).
The constant-composition purification proof now uses
\(k_t=\lceil\log_d\operatorname{rank}(\tau_t)\rceil\) extra
\(A\)-sites. Thus any analogue of (5)-(6) for \(M\) requires
\(R\ge\log_2d\) bits per added site. The universal dimension bound
\(|\Delta I_c|\le\log_2d\) makes this sharp.

For an even physical block size \(s\ge4\), let \(W\) encode the
singlet space of \(s\) qubits. Its input dimension is
\(d=\operatorname{Cat}(s/2)\). The restricted physical channel
\(N^{\otimes s}\circ W\) has full Choi rank: it contains a strictly
positive replacement-channel component. Compressing the receiver by
retaining the Schur spin flag and multiplicity system and discarding
the carrier keeps full Choi rank, since this postprocessing sends
the identity to a strictly positive operator on the compressed
receiver space.

Consequently an all-input, uniformly sublinear-potential reduction
even on this fixed singlet alphabet has optimal increment cost

\[
\frac{\log_2\operatorname{Cat}(s/2)}{s}
\ge\frac14\quad\text{bits per physical qubit}. \tag{26}
\]

Every state in the construction is a global singlet, including the
initial constant-type mixtures and their exact purifications in
additional singlet blocks. Hence the obstruction is not removed
merely by the final singlet normal form. For \(s=2\), the singlet
alphabet is one dimensional and cannot carry a logical system; an
increment restricted to successive independent singlet pairs does
not cover general singlet encodings.

### Stronger version: a singlet purifier restores the full constant one

There is also a stronger singlet-compatible obstruction. Choose two
orthogonal pure states in the four-qubit singlet space and use these
as the binary letters in the proof of (24). The restricted physical
channel has full Choi rank, so its complementary supports differ and
the same ratio \(-I_c/S\) tends to one after repetition and rare-prior
limits.

The exact type input has rank \(K_t\). Instead of encoding its
purifier in arbitrary qubits, put it in the total-spin-zero space of
an even number \(q_t\) of physical qubits. The Catalan bound
\(\operatorname{Cat}(q/2)=2^{q-O(\log q)}\) permits

\[
q_t=\log_2K_t+O(\log\log K_t).
\]

Taking \(q_t\) additionally divisible by any fixed increment size
changes this by only \(O(1)\); if needed choose a multiple of the
least common multiple of that size and two. The original type input
and the purifier each occupy a trivial \(SU(2)\) representation, so
the complete purified input is a pure global singlet. Every physical
prefix marginal is \(SU(2)\)-invariant, since partial trace preserves
invariance of a global singlet.

Telescoping an increment inequality valid on all such invariant
prefixes again gives \(R\ge1\) per physical qubit. Thus merely
requiring a final pure singlet, or requiring every prefix marginal to
be collectively invariant, does not remove the obstruction. Requiring
every prefix to be **supported in spin zero** is a different, much
narrower domain; general singlet encodings do not have that property.
