# Operator structure, rate preservation, and rigorous limitations of the parent route

This round studies the **one-way** model at total Pauli error probability
\(q=1/5\). All logarithms and entropies are in bits. The results below do not
close the quantum capacity. Several are restrictions on a proof method, not
upper or lower bounds on the capacity itself.

Write
\[
N=\mathcal D_{1/5},\quad
M:A\to X=BF,\quad \operatorname{Tr}_F M=N,
\quad M^c:A\to E,
\]
where \(M\) is the exact two-angle degradable parent from
`research_round/analytic_flag_family.md`. A receiver unitary CZ relates its
physical output to the Pauli-flag form used below; entropy and rank arguments
are unchanged by that unitary. The exact parameter is a root in the certified
interval
\[
y=762774/10^6,\qquad
x\in[52098038,52098039]/10^8.
\]
Its capacity is \(u\in(0.1199640844556393,0.1199640871980330)\).

## 1. An exact decomposition of the joint slack

For an input \(\omega_{A^n}\), with purifier \(R\), let
\[
A_n=nu-I_c(\omega,M^{\otimes n}),\qquad
Z_n=I(R:F^n\mid B^n).
\]
Purity of \(RB^nF^nE^n\) gives
\[
Z_n=S(B^nF^n)-S(B^n)+S(E^nF^n)-S(E^n)
=I_c(\omega,M^{\otimes n})-I_c(\omega,N^{\otimes n}).
\]
Thus
\[
\boxed{A_n+Z_n=nu-I_c(\omega,N^{\otimes n}).}\tag{1.1}
\]
Writing \(\mathcal T(Y^n)=\sum_i S(Y_i)-S(Y^n)\), the first slack decomposes as
\[
A_n=\sum_i[u-I_c(\omega_i,M)]
+\mathcal T(X^n)-\mathcal T(E^n).\tag{1.2}
\]
Each term in the sum is nonnegative. The correlation difference is
nonnegative because \(E^n=D^{\otimes n}(X^n)\) for a physical degrading map,
and total correlation is the relative entropy to the product of marginals.
Equations (1.1)-(1.2) are exact, including arbitrary quantum reference systems.

At the maximally mixed reference \(\pi=I/2\), put
\(\sigma_X=M(\pi)\), \(\sigma_E=M^c(\pi)\). For the Pauli-flag form, the
flag marginal of every \(M(\omega)\) equals the fixed flag state, and the
diagonal of every \(M^c(\omega)\) is the fixed Kraus probability vector. It
follows directly, by expanding both relative entropies, that
\[
\boxed{A_n=D(M^{\otimes n}(\omega)\|\sigma_X^{\otimes n})
-D((M^c)^{\otimes n}(\omega)\|\sigma_E^{\otimes n}).}\tag{1.3}
\]
This identifies a concrete product-reference entropy-production problem.
It is stronger bookkeeping than an unconstrained scalar phase-space symbol:
the two operators must arise from the **same physical input**. No positive
constant contraction factor for (1.3) is established in this note.

## 2. A certified private-information floor survives all block-parent regularization

For the equally likely mixed qubit signals
\[
\rho_\pm=(I\pm rZ)/2,
\]
the private information of the channel is
\[
\chi(U:B)-\chi(U:E_0)=I_c(I/2,N)-I_c(\rho_+,N),\tag{2.1}
\]
because \(\rho_+\) and \(\rho_-\) have identical coherent information.
Here \(E_0\) is the original depolarizing environment, not the parent
environment \(E\).

Choose the rational parameter
\[
r=825/1196,\qquad \sqrt{121+48r^2}=3586/299.
\]
The output spectra are entirely rational:
\[
\operatorname{spec}N(\rho_+)
=\left(\frac{1801}{2392},\frac{591}{2392}\right),
\]
\[
\operatorname{spec}N^c(\rho_+)
=\left(\frac{2491}{2990},\frac{301}{8970},
\frac{2021}{17940},\frac{371}{17940}\right).
\]
The exact rational-logarithm verifier `certify_private_floor.py` proves
\[
0.0088450650659376842448943807345853405719508
<\chi(U:B)-\chi(U:E_0)
<0.0088450650659376842448943807345853405726231.
\tag{2.2}
\]
It also independently checks \(r=69/100\), giving a rate greater than
\(0.00884505555\). No floating-point optimization or eigensolver enters the
main certificate.

**Proposition.** Let \(M_k\) be any finite-dimensional **exact degradable
channel** with a receiver CPTP postprocessing \(R_kM_k=N^{\otimes k}\).
Then
\[
\boxed{\frac{Q(M_k)}{k}\ge P(N)>0.00884506.}\tag{2.3}
\]
Indeed, receiver processing cannot increase private capacity: any private
code for \(N^{\otimes k}\) is a private code for \(M_k\), whose environment
has no more information than the original environment. Degradable channels
have \(P(M_k)=Q(M_k)\), and grouping channel uses gives
\(P(N^{\otimes k})=kP(N)\). Combine these with (2.2).

In particular, the floor survives infima over all auxiliary dimensions and
all block lengths. This is stronger than a floor proved only for a
single-copy parent. It does **not** imply \(Q(N)>0.00884506\); it does not
prove \(P(N)>Q(N)\). It says that any proof attempting a smaller upper bound
using only these exact-degradable-channel parent costs cannot succeed.
Whether the true quantum capacity is below the floor is unknown here.

The joint-slack route (1.1) is not automatically subject to this floor:
\(Z_n\) is evaluated using a purifier of one quantum code input. A private
code may instead gain from a classical ensemble of mixed signals, exactly
as in (2.1). An additional valid quantum-input tradeoff can therefore improve
on a parent cost without upper-bounding the private capacity by the same
number. Thus the method floor is a reason to retain this distinction, not
a reason to abandon the parent as a starting identity.

This operational principle is existing theory, not a newly discovered
private-capacity theorem: see Smith and Smolin, *Additive Extensions of a
Quantum Channel*, arXiv:0712.2471, and Smith, *The private classical capacity
with a symmetric side channel and its application to quantum cryptography*,
arXiv:0705.3838. Mixed-signal/noisy-preprocessing constructions date back to
Kraus--Gisin--Renner, arXiv:quant-ph/0410215 and quant-ph/0502064. The useful
new calculation here is a simple fully rational certificate tailored to this
research point and its implication for the proposed block-parent program.

### 2.1 The one-copy private information itself reduces exactly to this binary family

The previous round proved that the radial coherent information is
\(f(r)=G(r^2)\), with \(G\) strictly convex on \([0,1]\). Its derivative at
zero is negative:
\[
G'(0)=\frac{-91/225+(8/55)\ln12}{2\ln2}<0.
\]
For example, the inequality follows from \(\ln12<5/2<5005/1800\).
Since \(G(1)=0>G(0)\), there is a unique minimum at \(r_*\in(0,1)\).
For \(r\ge r_*\),
\(f'(r)=2rG'(r^2)\ge0\) and
\(f''(r)=2G'(r^2)+4r^2G''(r^2)\ge0\).
Consequently its convex roof on the Bloch ball is exactly
\[
\operatorname{co}f(r)=
\begin{cases}f(r_*),&0\le r\le r_*,\\f(r),&r_*\le r\le1.\end{cases}
\]
Indeed this radial function is convex and lies below \(f\); inside the
radius-\(r_*\) ball, mixtures of antipodal radius-\(r_*\) signals attain it.
Outside, equality with \(f\) proves maximality of the convex minorant.
The private information equals
\(\max_\rho[I_c(\rho)-\operatorname{co}I_c(\rho)]\), directly from its
ensemble definition. Therefore
\[
\boxed{P^{(1)}(N)=f(0)-\min_{0\le r\le1}f(r),}\tag{2.4}
\]
with an equally weighted antipodal mixed-state ensemble attaining the
maximum. Numerically \(r_*\approx0.6896874\) and
\(P^{(1)}\approx0.00884506647\); the rational witness (2.2) is deliberately
slightly weaker and independently certified. The rigorous distinction here
is \(P^{(1)}(N)>0=C_1(N)\), not a comparison of the two regularized
capacities. No priority claim for the binary private-information formula is
made.

## 3. A common auxiliary-thinning shortcut is exactly excluded

In the Pauli-flag representation,
\[
M'(\rho)=\sum_{i=0,x,y,z}P_i\rho P_i^\dagger\otimes r_ir_i^\dagger,
\]
\[
r_0=(Ac_e,Bs_e),\quad r_z=(Bc_e,As_e),\quad
r_x=r_y=B(c_p,s_p),
\]
where \(A=\sqrt{1-q}\), \(B=\sqrt b\), \(b=q/3\). Set
\[
L_0=-Ac_es_p+Bs_ec_p,\quad L_z=-Bc_es_p+As_ec_p,
\quad D=L_0^2+L_z^2.
\]
For the certified instance, \(L_0<0\), \(L_z>0\); both are bounded away
from zero.

For the input \(|+\rangle\), the four Kraus columns split, in the Bob
\(\{|+\rangle,|-\rangle\}\) basis, into the two flag matrices
\([r_0,r_x]\) and \([-i r_y,r_z]\). Their determinant is, up to a unit-modulus
phase, \(bL_0L_z\ne0\). Thus \(M'(|+\rangle\langle+|)\) is full rank four.
The original \(N(|+\rangle\langle+|)\) is full rank two.

Consider the flagged channel which keeps the whole parent with probability
\(1-\lambda\) and discards its auxiliary with probability \(\lambda\):
\[
T_\lambda(\rho)=(1-\lambda)M(\rho)\oplus\lambda N(\rho),
\quad 0<\lambda<1.\tag{3.1}
\]
Its receiver output dimension is six, and its output on \(|+\rangle\) is
full rank six. Its Choi rank is \(4+4=8\), because the two orthogonal output
branches each have four linearly independent Kraus operators. The
Cubitt--Ruskai--Smith full-rank-pure-output theorem therefore proves
\[
\boxed{T_\lambda\text{ is not degradable for every }0<\lambda<1.}\tag{3.2}
\]
The theorem states that a degradable channel having even one full-rank pure
output must have minimal environment dimension equal to its output dimension.
Here those dimensions are eight and six. This is an exact obstruction, not
a failed feasibility search.

There is a related obstruction to replacing classical erasure by a smooth
local noise on the auxiliary. Let \(L\) have two Kraus operators \(S_0,S_1\)
on the two-dimensional flag, with \(S_0\) invertible. If the vectors
\(S_0r_i,S_1r_i\) are independent for every \(i\), then
\((\operatorname{id}\otimes L)M'\) has eight linearly independent Kraus
operators. To see this, a linear relation separates into each Pauli
coefficient \(\sum_a c_{ia}S_ar_i=0\). Every coefficient must vanish.
Its pure output remains full rank four because the \(S_0\) contribution
alone is positive definite. Thus it is not degradable. Both nontrivial
phase-flip noise and amplitude damping obey these conditions for the present
flag vectors.

For the strict physical parent \(M=\operatorname{Ad}_{\mathrm{CZ}}M'\),
flag phase flips commute with CZ, so exactly the same proof applies and the
original marginal is preserved. Physical flag amplitude damping also has
rank eight: its diagonal Kraus operator commutes with CZ, while
\((I\otimes S_1)\mathrm{CZ}=\mathrm{CZ}(Z\otimes S_1)\). Reindexing the
Pauli labels gives, for each Pauli, one flag vector with a nonzero second
component and one nonzero flag vector along \(|0\rangle\). They are
independent. Since the diagonal damping Kraus operator is invertible for
\(0<s<1\), the full-rank-pure-output argument applies unchanged. This
distinction is needed because arbitrary flag operations do not commute with
the change of representation.

This does not exclude joint changes of the parent embedding and the recovery,
nor four-dimensional flags with rank-four environments: the latter have an
eight-dimensional receiver output and unused rank room. In particular,
adding two-Kraus auxiliary noise there may give environment rank eight,
which the dimension theorem does not exclude. Degradability would still
require proof.

Primary theorem: Cubitt, Ruskai and Smith, *The structure of degradable
quantum channels*, arXiv:0802.1360v2, Theorem 3.

## 4. Even the weaker informational-degradability version of thinning is too weak here

A channel is informationally degradable if
\(I(V:\mathrm{receiver})\ge I(V:\mathrm{environment})\) for every quantum
input reference \(V\). This weaker condition can imply additive coherent
information despite failure of exact degradability. We examine (3.1) under
this condition instead.

We need an elementary finite-dimensional boundary lemma. For two density
operators \(\sigma_0,\sigma_1\), let
\(a=\operatorname{Tr}(\Pi_{\ker\sigma_0}\sigma_1)\). The Holevo information
of the rare ensemble \(\{1-\epsilon,\sigma_0;\epsilon,\sigma_1\}\) satisfies
\[
\chi_\epsilon=a\epsilon\log_2(1/\epsilon)+O(\epsilon).\tag{4.1}
\]
This follows by perturbing the eigenvalues: the eigenvalues emerging from the
kernel have sum \(a\epsilon+O(\epsilon^2)\), while those initially positive
give analytic \(O(\epsilon)\) entropy changes.

Apply this to the classical input ensemble
\(\{1-\epsilon,|0\rangle;\epsilon,|1\rangle\}\). On the parent receiver,
the kernel of the first output is \(|1\rangle\otimes e_\perp\), with
\(e=(c_p,s_p)\), \(e_\perp=(-s_p,c_p)\). The second output has weight
\(L_0^2+L_z^2=D\) in that kernel. In the parent environment, the first output
has a one-dimensional odd-Pauli kernel, and the second output puts weight
\(2b\) there. Consequently
\[
\chi_X-\chi_E=(D-2b)\epsilon\log_2(1/\epsilon)+O(\epsilon).\tag{4.2}
\]
For the original depolarizing channel, Bob's first output is full rank, so
its kernel weight is zero. The original environment has one rank-one block
on indices \(0,z\) and one on \(x,y\). The kernel leakage of the other pure
input is
\[
\kappa=2b+\frac{4(1-q)b}{1-2b}=\frac{74}{195},
\]
and hence
\[
\chi_B-\chi_{E_0}=-\kappa\epsilon\log_2(1/\epsilon)+O(\epsilon).\tag{4.3}
\]
The two branches of (3.1) are classically flagged at both complementary
outputs. Their information advantage is therefore the probability-weighted
sum of (4.2) and (4.3). Even the weaker **classical** less-noisy condition
forces
\[
\boxed{\lambda\le\lambda_{\mathrm{rare}}
=\frac{D-2b}{D-2b+74/195}.}\tag{4.4}
\]
At the certified two-angle point,
\[
\lambda_{\mathrm{rare}}\approx0.00085527.
\]
If informational degradability were proved at an admissible \(\lambda\),
Pauli covariance and concavity would give
\[
Q(T_\lambda)=(1-\lambda)u+\lambda[1-H_4(1/5)].
\]
It would upper-bound \(Q(N)\), since the original is obtained by receiver
postprocessing. But (4.4) implies this bound cannot drop below approximately
\(0.1198282\). To beat the previous certified \(0.10698\) would require
\(\lambda>0.08172\), impossible in this scheme. Thus informational
degradability alone does not salvage this particular thinning construction.

The independent single-copy branch flags in \(T_\lambda^{\otimes n}\)
average over all retained-auxiliary subsets. They are not the same channel
as one global block flag selecting \(M^{\otimes n}\) or \(N^{\otimes n}\).
In particular, additivity of \(T_\lambda\) must not be silently rewritten
as a linear homogeneous-block inequality for the same \(A_n,Z_n\).

Existing primary reference for informational degradability and its additive
coherent information: Smith and Wu, *Additivity of quantum capacities in
simple non-degradable quantum channels*, arXiv:2409.03927v2, Definition II.1
and Proposition II.2. Their general framework likewise retains arbitrary
quantum input references; their specific coefficient conjectures are not
assumed here.

## 5. Two different obstructions to a mutual-information SDPI shortcut

The full-cone single-copy obstruction is independently supplied by the audit
agent: the explicit degrader has \(v_x=v_y\), and its unrestricted
mutual-information contraction coefficient equals one. The reachable cone
must therefore be retained in any stronger theorem.

Even after restricting to reachable outputs, the rare ensemble above gives
\[
\frac{\chi_E}{\chi_X}\longrightarrow\frac{2b}{D}
\approx0.9975696.\tag{5.1}
\]
The exact frame constraint says \(2b/D=1-N_0^2/\Delta^2\), where
\(N_0=h_zL_0+h_0L_z\), \(\Delta=L_0^2-L_z^2\). Thus this near-unit lower
bound is directly visible in the CP frame, rather than an optimization
artifact.

More strongly, no constant \(\eta<1\) can give
\[
\chi(U:E^n)\le\eta\chi(U:X^n)
\quad\text{for all block lengths and all reachable cq inputs}.\tag{5.2}
\]
**Proof.** The two parent environment outputs from \(|0\rangle,|1\rangle\)
are different, so their classical-quantum channel has positive classical
capacity. Fix a positive rate below it. The cq coding theorem supplies pure
product codewords for which the environment decodes a uniform label of
\(nR+o(n)\) bits with vanishing error. Fano's inequality yields
\(\chi(U:E^n)\ge nR-o(n)\). The receiver \(X^n\) can apply the degrading
map and the same decoder, while \(\chi(U:X^n)\le H(U)=nR+o(n)\).
Their ratio tends to one. This proves (5.2) impossible.

This does not exclude a fixed-product-reference relative-entropy inequality
such as (1.3), or a conditional one-site inequality with correctly charged
memory terms. It rules out applying a uniform block MI contraction factor
without those charges.

## 6. A rate-preserving CV bridge requires modes, energy, and reference control

Let a CV encoding of an \(n\)-qubit input use \(m_n\) bosonic modes and
have total mean photon number at most \(E_n\). The thermal maximum-entropy
principle and concavity give
\[
\boxed{I_c\le S(\omega)\le m_n g(E_n/m_n),\quad
g(t)=(t+1)\log_2(t+1)-t\log_2t.}\tag{6.1}
\]
For completeness, take the one-mode thermal state
\(\tau_t=(1+t)^{-1}\sum_{k\ge0}[t/(1+t)]^k|k\rangle\langle k|\).
Nonnegativity of \(D(\omega\|\tau_t^{\otimes m})\) gives
\[
S(\omega)\le m\log_2(1+t)+E\log_2(1+1/t).
\]
Putting \(t=E/m\) proves (6.1) directly, without assuming a Gaussian input.
An isometric encoding preserves input entropy. The same obstruction holds
for a nonisometric encoder: with its actual reference retained, data
processing gives \(I(R\rangle\mathrm{out})\le I(R\rangle\mathrm{CVin})
\le S(\mathrm{CVin})\), even when \(R\mathrm{CVin}\) is mixed. Its
additional environment must also be included when claiming equivalence to
the original DV channel. Two immediate consequences of (6.1) are:

* If \(E_n=O(n)\) and \(m_n=o(n)\), then \(I_c/n\to0\).
* If \(E_n\le n^c\) for fixed \(c\), and
  \(m_n=o(n/\log n)\), then \(I_c/n\to0\).

For the first claim, put \(a_n=m_n/n\):
\(a_ng(C/a_n)\to0\). For the second use
\(g(t)\le\log_2(e(t+1))\), so the right side is \(O(m_n\log n)\).
These claims do not exclude a fixed finite symmetric block repeated many
times. They exclude positive-rate compression of arbitrarily large codes
into very few polynomial-energy modes.

For a hard cutoff of \(K\) total photons in \(m\) modes, the exact dimension
is \(\binom{K+m}{m}\), giving the sharper elementary bound
\[
I_c\le\log_2\binom{K+m}{m}.\tag{6.2}
\]
In particular, one symmetric \(M\)-qubit block has dimension \(M+1\),
so its coherent information per physical qubit is at most
\(\log_2(M+1)/M\to0\).

This has an exact implication for the proposed slack tradeoff. If
\(S(\omega_n)=o(n)\), degradability gives
\(0\le I_c(\omega_n,M^{\otimes n})\le S(\omega_n)\), while the
Araki--Lieb inequality gives
\(|I_c(\omega_n,N^{\otimes n})|\le S(\omega_n)\). Therefore
\[
\frac{A_n}{n}\longrightarrow u,\qquad
0\le\frac{Z_n}{n}\le\frac{2S(\omega_n)}{n}\longrightarrow0.\tag{6.2a}
\]
Every such low-entropy asymptotic family reaches the same zero-rate corner
\((u,0)\), irrespective of its unnormalized coherent-information limit.
This observation was independently derived by the coding agent. Repeating
a fixed finite block is still valid and may give a positive rate; it is the
single-growing-block limit that is being constrained here.

Conversely, suppose the DV and CV encoded output states, **including the
same reference** \(R\), have half trace distance at most \(\epsilon_n\).
The uniform conditional-entropy continuity bound gives
\[
\left|I_c^{\mathrm{DV}}-I_c^{\mathrm{CV}}\right|
\le2\epsilon_n\log_2|R|
+(1+\epsilon_n)h_2\!\left(\frac{\epsilon_n}{1+\epsilon_n}\right).\tag{6.3}
\]
For \(\log|R|=O(n)\), an \(\epsilon_n\to0\) approximation is sufficient
to preserve the rate. One does not need exponentially small error, but one
does need a uniform reference-sensitive error bound and enough encoded
entropy to satisfy (6.1).

Primary continuity source: Winter, *Tight uniform continuity bounds for
quantum entropies: conditional entropy, relative entropy distance and energy
constraints*, arXiv:1507.07775v6, Lemma 2. Its conditioning system may be
infinite dimensional, while the finite reference dimension is retained.

## 7. Schur--Weyl multiplicity is necessary for a positive asymptotic rate

For qubits,
\[
(\mathbb C^2)^{\otimes n}=\bigoplus_jV_j\otimes M_j,
\quad \dim V_j=2j+1\le n+1,
\]
with at most \(n+1\) summands. Pinch an arbitrary input by the projectors
onto these sectors, obtaining \(\bar\omega=\bigoplus_jp_j\omega_j\).
Pinching cannot decrease entropy, so subadditivity inside each block yields
\[
S(\omega)\le S(\bar\omega)
=H(p)+\sum_jp_jS(\omega_j)
\le2\log_2(n+1)+\sum_jp_jS((\omega_j)_{M_j}).\tag{7.1}
\]
Hence \(I_c\ge nR\) forces
\[
\boxed{\sum_jp_jS((\omega_j)_{M_j})\ge nR-2\log_2(n+1).}\tag{7.2}
\]
A positive rate therefore requires extensive entropy in the multiplicity
spaces, not merely a continuous large-spin limit in the representation
factor \(V_j\). Keeping permutation group labels while twirling is valid,
but erasing them does not justify deleting the associated operator cone.
For instance, full Pauli twirling sends every input to \(I/2^n\); without a
retained label it changes coherent information from zero for a pure input
to \(n[1-H_4(q)]\), an extensive change at this noise point.

The mathematical challenge is not just diagonalizing the heat generator.
It is obtaining a reference-stable, order-preserving entropy inequality
while retaining the multiplicity information mandated by (7.2).

## Scope of what is and is not closed

Closed here: a stronger all-block exact-parent method floor, exact rank
obstructions to naive auxiliary thinning, a quantitative rare-state obstacle
to its informational-degradability version, a block SDPI obstruction, and
rate-preserving CV/multiplicity criteria.

Not closed here: a new numerical quantum-capacity upper bound, a matching
encoding family, the proposed joint tradeoff \(Z_n/n\ge f(A_n/n)\), or a
proof that the exact-parent envelope converges to quantum capacity. In fact,
the private-information floor explains why such convergence would require
additional information about quantum versus private capacity.
