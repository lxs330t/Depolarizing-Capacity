# A fixed-reference affine gap: a conditional converse and its method floor

All entropies are in bits. Fix the physical qubit channel
\(N=\mathcal D_{1/5}\) with total Pauli-error probability \(1/5\), and
put

\[
h=H_4(1/5)-1=h_2(1/5)+\frac15\log_2 3-1
=0.038920595031593\ldots>0.
\]

The conditional inequalities below are research targets, not proved
converses. Their exact identities, the implications of a successful
certificate, and their necessary method costs are proved here.

## 1. An exact fixed-reference identity for every Pauli-channel input

Let \(\pi_n=\mathds1/2^n\),
\(\beta_n=N^{\otimes n}(\pi_n)=\pi_n\), and
\(\epsilon_n=(N^c)^{\otimes n}(\pi_n)\). In the Pauli Kraus basis,
\(\epsilon_n\) is diagonal with the product Pauli-error distribution.
For **every** input \(\rho\), the complementary output has this same
diagonal: each Kraus operator is a scalar multiple of a unitary, so
\(\operatorname{Tr}(K_\alpha\rho K_\alpha^\dagger)=p_\alpha\).
Consequently

\[
\begin{aligned}
S(B_\rho)&=n-D(B_\rho\Vert\pi_n),\\
S(E_\rho)&=nH_4(1/5)-D(E_\rho\Vert\epsilon_n),
\end{aligned}
\]

and therefore

\[
\boxed{I_c(\rho,N^{\otimes n})
=-hn+D(E_\rho\Vert\epsilon_n)-D(B_\rho\Vert\pi_n).} \tag{1}
\]

The input divergence from the same reference is
\(D(\rho\Vert\pi_n)=n-S(\rho)\). A concrete global target would be

\[
D(E_\rho\Vert\epsilon_n)-D(B_\rho\Vert\pi_n)
\le\kappa[n-S(\rho)]+o(n),\qquad\forall\rho, \tag{2}
\]

with a **uniform** \(o(n)\) remainder and an independently certified
constant \(\kappa\ge0\). It follows, using \(S(\rho)\ge I_c(\rho)\),
that

\[
\boxed{Q(N)\le\frac{\kappa-h}{1+\kappa}.} \tag{3}
\]

To improve the certified endpoint
\(U=0.09718439114147\ldots\), one needs

\[
\kappa<\frac{U+h}{1-U}=0.1507561287\ldots. \tag{4}
\]

Equation (2) does not require a sitewise tensorization of
\(I_c+\kappa S\), and hence is not contradicted by the much larger
method floors for that different ansatz in
`fixed_reference_and_entropy_tilt.md`.

## 2. The same identity on the exact singlet/multiplicity cone

For even \(n\), let \(\mathcal S_n\) be the total-spin-zero input
space, of dimension
\(d_n=\operatorname{Cat}(n/2)\), and write
\(\Pi_n=\mathds1_{\mathcal S_n}/d_n\). Let \(M_n\) be the physical
channel restricted to this subspace, either with the full receiver or
with the exactly sufficient spin-flag/multiplicity receiver.

The input \(\mathcal S_n\) is an irreducible representation of
\(S_n\). Covariance implies that
\(M_n^\dagger[\log M_n(\Pi_n)]\) and
\((M_n^c)^\dagger[\log M_n^c(\Pi_n)]\) commute with that
irreducible representation, and hence are scalars. Logs are taken on
the reference supports; every other output is supported there since
\(\rho\le d_n\Pi_n\). Taking expectation in \(\Pi_n\) fixes the
two scalars. This proves the exact identity

\[
\boxed{I_c(\rho,M_n)=f_{0,n}
+D(M_n^c\rho\Vert M_n^c\Pi_n)
-D(M_n\rho\Vert M_n\Pi_n),} \tag{5}
\]

where \(f_{0,n}=I_c(\Pi_n,M_n)\).

There is a two-sided baseline bound with explicit logarithmic loss.
Indeed \(D(\Pi_n\Vert\pi_n)=n-\log_2d_n=:\delta_n\), and
data processing gives

\[
0\le D(N^{\otimes n}\Pi_n\Vert\pi_n)\le\delta_n,\qquad
0\le D((N^c)^{\otimes n}\Pi_n\Vert\epsilon_n)\le\delta_n.
\]

Using (1),

\[
\boxed{|f_{0,n}+hn|\le\delta_n
=n-\log_2\operatorname{Cat}(n/2)=O(\log n).} \tag{6}
\]

Thus the singlet-specific target

\[
D(M_n^c\rho\Vert M_n^c\Pi_n)
-D(M_n\rho\Vert M_n\Pi_n)
\le\kappa D(\rho\Vert\Pi_n)+o(n) \tag{7}
\]

would imply (3), by the proven singlet capacity normal form. This
comparison uses one specified reference \(\Pi_n\), with all input
multiplicity operators retained. It is not complete relative-entropy
order for arbitrary pairs and arbitrary side information.

## 3. A strictly positive necessary cost from common classical codes

The new ansatz also has a method floor. Define

\[
H_B=h_2(2/15)=0.566509506552905\ldots,\qquad
C_Z=1-H_B=0.433490493447094\ldots.
\]

Consider the two classical-quantum channels obtained by inputting
\(|0\rangle\) or \(|1\rangle\) into the physical receiver or its
complement. For the uniform binary distribution their Holevo
informations are

\[
\chi_B=C_Z,\qquad \chi_E=H_4(1/5)-H_B=C_Z+h>C_Z. \tag{8}
\]

The common-message coding theorem for a finite set of cq channels,
or the random-coding proof of HSW followed by a union bound for these
two receivers, gives one sequence of binary basis codebooks at every
rate \(c<C_Z\) for which both Bob and the environment decode the
classical label with error tending to zero. A primary coding-theorem
reference is Bjelakovic and Boche,
[*Classical Capacities of Averaged and Compound Quantum Channels*,
arXiv:0710.3027](https://arxiv.org/abs/0710.3027). The two decoders
may differ; only the codebook is shared.

Codewords can be chosen distinct, so the uniform physical input
\(\rho_n\) has \(S(\rho_n)=\log K_n=nc+o(n)\). One may see
distinctness directly in an iid uniform binary random code: since
\(c<C_Z<1/2\), the expected number of collisions is at most
\(2^{n(2c-1)+o(n)}\to0\), simultaneously with the two average-error
requirements.

Fano's inequality and the Holevo bound give
\(\chi(B^n)=\log K_n-o(n)\) and
\(\chi(E^n)=\log K_n-o(n)\). Every conditional codeword input is
pure, so its coherent information is zero. Hence

\[
S(\rho_n)=nc+o(n),\qquad I_c(\rho_n,N^{\otimes n})=o(n). \tag{9}
\]

Applying (1)-(2) to these inputs forces
\(h\le\kappa(1-c)\). Letting \(c\uparrow C_Z\),

\[
\boxed{\kappa\ge\frac{h}{1-C_Z}
=0.068702457030981\ldots.} \tag{10}
\]

Consequently the best numerical upper-bound cost that (2) can
possibly produce is bounded below by

\[
\boxed{\frac{\kappa-h}{1+\kappa}
\ge\frac{hC_Z}{1-C_Z+h}
=0.027867309374516\ldots.} \tag{11}
\]

This is **not a lower bound on quantum capacity**. It is a necessary
cost for this particular all-input affine entropy-gap method. If the
true capacity is below this floor, no optimization of (2) can make
it tight. The interval between (10) and (4) remains potentially useful
for improving the existing upper bound.

### Why the same floor applies to the singlet target

It is enough to transfer the functional
\(F_\kappa=I_c+\kappa S\), rather than preserve \(I_c\) and \(S\)
separately through sector selection. The pairwise Pauli mask loses
only \(O(\log n)\) in coherent information and increases entropy;
the collective \(SU(2)\) twirl has the same property. The twirled
input decomposes as
\(\bigoplus_j p_j(I_{V_j}/d_j)\otimes\tau_j\).

For this direct sum,

\[
F_\kappa(\text{mixture})
\le\sum_jp_jF_\kappa((I_{V_j}/d_j)\otimes\tau_j)
+(1+\kappa)H(p).
\]

Pairwise flatness fixes \(\mathbb E[j(j+1)]=3n/4\), so sectors
\(j>n^{2/3}\) have total probability \(O(n^{-1/3})\). Since
\(F_\kappa\le(1+\kappa)n\), one of the low-spin sectors has
functional value at least \(\kappa nc-o(n)\). Completing its carrier
to a singlet uses \(2j=o(n)\) physical qubits. The coherent-information
loss is at most \(2j\), and the input entropy falls by only
\(\log(2j+1)\). Thus the singlet completed state has
\(F_\kappa\ge\kappa nc-o(n)\).

The singlet affine target implies
\(F_\kappa\le(\kappa-h)n+o(n)\). Comparing these two relations
again gives \(\kappa c\le\kappa-h\), and hence (10)-(11).

## 4. Two certification traps

First, passing the BKM/Hessian test **only at the chosen reference**
does not prove (2) or (7) for remote input states. This is visible
already for one qubit. The quadratic coefficient of
\(D(E_\rho\Vert E_\pi)-D(B_\rho\Vert\pi)\), normalized by the
input relative-entropy quadratic coefficient at \(\pi=I/2\), is

\[
\frac8{55}\ln12-\frac{91}{225}
=-0.043003477202553\ldots<0.
\]

Nevertheless a pure input has the exact positive gap \(h\). Thus
even a negative Hessian at the reference does not imply a nonpositive
global entropy gap.

Second, replacing the single reference by **every** reference and
requiring a uniform all-block inequality

\[
D(E_\rho\Vert E_\sigma)-D(B_\rho\Vert B_\sigma)
\le\kappa D(\rho\Vert\sigma) \tag{12}
\]

reintroduces a sharp rare-prior obstruction. For a full-Choi-rank
channel take \(\rho=|\phi_1\rangle\langle\phi_1|\) and
\(\sigma_p=(1-p)|\phi_0\rangle\langle\phi_0|
+p|\phi_1\rangle\langle\phi_1|\). Bob's divergence remains bounded
as \(p\downarrow0\), while measuring the complement's new support
gives a divergence coefficient at least \(c_m\log_2(1/p)+O(1)\).
The input divergence is exactly \(\log_2(1/p)\), and repeating the
orthogonal letters makes \(c_m\to1\). Thus (12), uniformly over
blocks, requires \(\kappa\ge1\). A global all-reference BKM
certificate is therefore a much stronger and unsuitable replacement
for the unresolved single-reference target.
