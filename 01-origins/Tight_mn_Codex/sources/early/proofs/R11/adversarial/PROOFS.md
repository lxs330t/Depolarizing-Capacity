# Round 11 D: exact growing-distance codes still support extensive public block correlation

All logarithms are base 2 unless `ln` is written. This is a theorem about the actual complete singlet channel and its true complementary channel, uniform on an arbitrary fixed interval `I=[p_-,p_+] subset (0,1/4)`. It is not a counterexample to the main compensated converse M. The base family in Sections 3--8 has negative extensive joint score. Section 10 gives a positive-score extension on any certified seed interval and an explicit legal local replacement proving M on that family with zero remainder. The theorem shows that the Round 10 exact-error-correcting normal form does not remove the previously identified public-correlation obstruction.

## 1. Primary-source checks and what is used

The following primary records were opened on 2026-10-20. Abstract-level checks are explicitly distinguished from an imported theorem.

* Cleve, Gottesman, Lo, *How to share a quantum secret*, https://arxiv.org/abs/quant-ph/9901025. The abstract explicitly distinguishes local absence of secret information from global reconstruction and relates this to erasure correction. This is conceptual context; no theorem constant below is imported from the abstract.
* Beny and Oreshkov, *General conditions for approximate quantum error correction and near-optimal recovery channels*, https://arxiv.org/abs/0907.5391. The abstract gives environment/recovery duality with worst-case entanglement fidelity. No trace-distance or entropy statement is silently substituted for that theorem. We prove the particular off-diagonal identity needed below directly.
* Ouyang and Lai, *Linear programming bounds for quantum channels acting on quantum error-correcting codes*, https://arxiv.org/abs/2108.04434. The abstract distinguishes channel-specific approximate-QEC performance from scalar weight enumerators and introduces an auxiliary enumerator encoding the full projector. This does not justify inferring a von Neumann entropy bound from low moments.
* Smith and Smolin, *Degenerate Quantum Codes for Pauli Channels*, https://arxiv.org/abs/quant-ph/0604107. The abstract explicitly permits degenerate codes to outperform nondegenerate performance. We retain all KL scalar coefficients and make no nondegeneracy assumption.
* Knill, Laflamme, Viola, *Theory of quantum error correction for general noise*, https://arxiv.org/abs/quant-ph/9908066, and Weaver, *The quantum Turan problem for operator systems*, https://arxiv.org/abs/1802.07394. The precise scalar-compression theorem used below is reconstructed in Round 10 geometry/PROOFS.md, Lemma 2.1: an operator system of dimension at most s on a D-dimensional space has an anticlique of rank at least ceil(D/s^2). It is a known theorem, not a new claim here.

Internal inherited ingredients: Round 10 entropy/PROOFS.md, Sections 6.1--6.2, constructs a uniformly decodable actual four-spin singlet alphabet; Round 10 geometry/PROOFS.md, Sections 2 and 4, supplies the scalar-compression rank bound and the low-weight operator-system dimension. The new step below transports the public-correlation obstruction through the exact growing-distance subcode reduction, using the first anticlique rather than the near-score-selected piece.

## 2. Definitions

The physical depolarizer is

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad \eta_p=1-4p/3.
\]

Let `A_n=M_(n,0)` with complete embedding `V_n`, and `K_(n,p)=N_p^tensor n Ad(V_n)`. A joint input belongs to `A_n tensor A_n`, not the full `A_(2n)`. Put

\[
f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.
\]

The true environment at p contains a physical clone `N_f(p)` and the true environment at f(p) contains `N_p`; this is the inherited actual asymmetric Pauli-cloning construction. For a joint state tau, use

\[
I_A=I(A_1:A_2)_\tau,
\quad I_{B_q}=I(B_{q,1}:B_{q,2}),
\quad I_{E_q}=I(E_{q,1}:E_{q,2}).
\]

The actual nonnegative entropy-production defects are

\[
D_A=I_{B_p}-I_{B_f},\quad
D_J=I_{E_f}-I_{E_p},\quad
D_M=I_{E_p}+I_{E_f}-I_{B_p}-I_{B_f}.
\tag{2.1}
\]

These are quantities of the original canonical channels, without output postselection.

For `k>=0`, set

\[
s_{n,k}=\sum_{w=0}^{\min(2k,2n)}3^w\binom{2n}w,
\qquad \Lambda_{n,k}=2\log s_{n,k}.
\tag{2.2}
\]

If k=0, `s=1` and `Lambda=0`. For `1<=2k<=2n`,

\[
\Lambda_{n,k}\le4k\log(6n)+2\log(2k+1).
\tag{2.3}
\]

## 3. A uniformly decodable legal alphabet with deliberately small rate

Fix `m=ceil(8/p_-^2)`. For every g divisible by 128, `g>=1024`, the inherited binary Gilbert construction supplies a code `C_g subset {0,1}^g` of minimum Hamming distance at least g/4, with enough codewords that we may retain exactly

\[
D_g=2^{g/128}.
\tag{3.1}
\]

Indeed its size is at least `2^(g[1-h2(1/4)])`. The inequality `1-h2(1/4)>1/8>1/128` follows from `h2(1/4)=2-(3/4)log3` and `3^2>2^3`.

Repeat every outer bit m times using the orthogonal four-spin singlet states

\[
|0_L\rangle=|s\rangle_{12}|s\rangle_{34},\qquad
|1_L\rangle=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3.
\tag{3.2}
\]

This gives orthogonal pure singlets `|psi_x> in A_n`, where

\[
n=4mg,
\qquad \log D_g=\frac{n}{512m}.
\tag{3.3}
\]

For every `p in I`, the outputs of these words on **each** channel among `B_p,B_f,E_p,E_f` admit a message decoder with worst-case error

\[
\delta_g=e^{-g/128}.
\tag{3.4}
\]

For reference, the physical first-pair singlet test has Bernoulli means differing by `eta_q^2`. For `q=p` or `f(p)`, `eta_q>=sqrt(p_-)`. The m repetitions therefore have inner bit error at most `exp(-m eta_q^4/2)<=e^-4<1/16`. Outer nearest-codeword decoding succeeds if fewer than g/8 inner errors occur. Hoeffding gives `exp[-2g(1/8-1/16)^2]=exp(-g/128)`. The opposite clone supplies the same decoder on the genuine environment. This proof is uniform on I and uses no positive quantum capacity.

Define the common-label subspace

\[
\mathcal S_g=\operatorname{span}\{|\psi_x\rangle\otimes|\psi_x\rangle:x\in C_g\}
\subset A_n\otimes A_n.
\tag{3.5}
\]

## 4. Off-diagonal suppression on every subcode of the common-label space

### 4.1 An exact complementary fidelity identity

For a channel with Stinespring isometry U and two pure inputs x,y, put `|phi_x>=U|x>`, `|phi_y>=U|y>`. Then

\[
\left\|\operatorname{Tr}_E|\phi_x\rangle\langle\phi_y|\right\|_1
=F_{\rm root}(\rho_{E,x},\rho_{E,y}).
\tag{4.1}
\]

To prove it, the trace-norm variational formula gives the left side as
`max_(unitary V_B) |<phi_y|(V_B tensor I_E)|phi_x>|`. Uhlmann's purification overlap formula identifies this with root fidelity of the E marginals. A polar-decomposition proof gives the same identity if an unused zero subspace must be padded. No dimension-dependent continuity constant appears here.

If one common decoder has worst-case label error at most delta, a binary measurement asking whether the decoded label is x gives success probability at least `1-delta` on x and at most delta on distinct y. Fidelity increases under measurement, so

\[
F_{\rm root}(\rho_{E,x},\rho_{E,y})
\le\sqrt{a b}+\sqrt{(1-a)(1-b)}
\le2\sqrt\delta,
\quad a\ge1-\delta,\ b\le\delta.
\tag{4.2}
\]

The last bound uses `sqrt(ab)<=sqrt(delta)` and `sqrt((1-a)(1-b))<=sqrt(delta)`.

Applying (4.1)--(4.2) to the actual channels and to their true complements gives, for `x!=y`, every `q in {p,f(p)}`,

\[
\|K_{n,q}(|\psi_x\rangle\langle\psi_y|)\|_1
\le2\sqrt{\delta_g},\qquad
\|K^c_{n,q}(|\psi_x\rangle\langle\psi_y|)\|_1
\le2\sqrt{\delta_g}.
\tag{4.3}
\]

### 4.2 Uniform dephasing comparison

Let sigma be **any** density operator on S_g, with matrix `sigma_xy` in the basis of (3.5), and let

\[
\Delta\sigma=\sum_xq_x|\psi_x\psi_x\rangle\langle\psi_x\psi_x|,
\qquad q_x=\sigma_{xx}.
\]

Positivity implies `|sigma_xy|<=sqrt(q_x q_y)`, and hence

\[
\sum_{x\ne y}|\sigma_{xy}|
\le\left(\sum_x\sqrt{q_x}\right)^2-1\le D_g-1.
\tag{4.4}
\]

The two-half output of each off-diagonal operator is a tensor product of two copies of the one-half operator in (4.3). Its trace norm is at most `4 delta_g`. Therefore, for each of the four joint outputs Y,

\[
\frac12\|Y(\sigma)-Y(\Delta\sigma)\|_1
\le2D_g\delta_g
=:\epsilon_g
=2\exp[-(1-\ln2)g/128].
\tag{4.5}
\]

This is the reason for choosing a small positive outer-code rate. The estimate is uniform over **all subcodes** of S_g. It is a comparison for entropy estimates, not a legal free dephasing operation on an unknown reference.

For g>=1024, epsilon_g<1/2. Each one-half marginal of sigma is already exactly `sum_x q_x |psi_x><psi_x|`; only the two-half output requires the comparison (4.5).

## 5. Extract a high-rank exact-k code while keeping public correlation

Compress all physical Pauli operators of weight at most 2k to S_g. They form a self-adjoint operator system containing identity, of dimension at most `s_(n,k)`. Apply the **first scalar-compression extraction** of Round 10 Lemma 2.1 to obtain

\[
Q\le P_{\mathcal S_g},\qquad
r:=\operatorname{rank}Q\ge\left\lceil D_g/s_{n,k}^2\right\rceil.
\tag{5.1}
\]

Every Pauli product `E^dagger F`, `|E|,|F|<=k`, has weight at most 2k, so

\[
QE^\dagger FQ=c_{E,F}Q.
\tag{5.2}
\]

All degeneracies are retained. This Q is independent of p. **We do not choose the near-score piece of a partition and then incorrectly attach the first-piece rank bound to it.** Here only the first extraction is used; preserving the high rank is the goal.

Set tau=Q/r and `q_x=Q_xx/r`. Since `0<=Q_xx<=1`,

\[
q_x\le1/r,\quad
\log r\le H(q)\le\log D_g,\quad
0\le H(q)-\log r\le\Lambda_{n,k}.
\tag{5.3}
\]

The local marginals are diagonal with distribution q, while `S(tau)=log r`. Consequently

\[
\boxed{I_A=2H(q)-\log r\ge\log r
\ge\log D_g-\Lambda_{n,k}.}
\tag{5.4}
\]

Take the specific k_n of Round 10. From (2.3),

\[
\Lambda_{n,k_n}
\le\sqrt n/2+2\log(2k_n+1)=O(\sqrt n).
\tag{5.5}
\]

For an explicit simple startpoint, n>=64 gives `log(n+1)<=sqrt n`, so Lambda<=`(5/2)sqrt n`. If

\[
n\ge(2560m)^2,
\tag{5.6}
\]

then `Lambda<=n/(1024m)` and hence

\[
\boxed{\log r\ge n/(1024m),\qquad I_A\ge n/(1024m).}
\tag{5.7}
\]

We only use the explicit subsequence `n=4mg` with g divisible by 128 and sufficiently large. That is enough to refute an all-large-n strict contraction theorem.

## 6. Actual output correlations and defects

Define

\[
e_g=h_2(\delta_g)+\delta_g\log D_g,
\qquad z_g=4n\epsilon_g+h_2(\epsilon_g).
\tag{6.1}
\]

For the diagonal comparison state, Fano's inequality for the actual decoder implies, for each one-half output and corresponding two-half output,

\[
H(q)-e_g\le\chi(X:Y)\le H(q).
\tag{6.2}
\]

The conditional two-half outputs are products, so their mutual information is `2chi(X:Y)-chi(X:Y_1Y_2)`, between `H(q)-2e_g` and `H(q)`. The upper bound follows also by classical-label data processing.

For the actual tau=Q/r, the local output marginals are unchanged. The two-half Bob output has dimension `2^(2n)`; the genuine two-half Pauli environment has dimension `4^(2n)=2^(4n)`. Audenaert entropy continuity applied to (4.5) therefore gives

\[
\boxed{H(q)-2e_g-z_g\le I_Y(\tau)\le H(q)+z_g}
\tag{6.3}
\]

for all `Y in {B_p,B_f,E_p,E_f}`. Since n=4mg, both e_g and z_g decay exponentially up to an explicit linear prefactor. In particular,

\[
\boxed{
0\le D_A,D_J\le2e_g+2z_g,\qquad
0\le D_M\le4e_g+4z_g.
}
\tag{6.4}
\]

For Bob at the actual p, (5.3) and (6.3) give

\[
\boxed{
0\le I_A-I_{B_p}
\le\Lambda_{n,k_n}+2e_g+z_g=o(n),
\qquad \frac{I_{B_p}}{I_A}\longrightarrow1.
}
\tag{6.5}
\]

Uniformity in p is explicit: m, delta_g, epsilon_g, e_g, z_g and the starting inequalities depend only on the fixed endpoint p_-.

The exact-k code condition also implies `I(R:B_S E_S)=0` for every region of at most 2k physical positions and any reference-assisted input supported on Q. Thus (6.5) holds despite the full local-reference-privacy normal form. This statement is about local reference privacy, not absence of public correlations between the two large receiver blocks.

## 7. Score, leakage, and why this is not a counterexample to M

For the diagonal comparison state every conditional input is pure, so its Bob and environment conditional entropies agree. Its coherent information is the difference of two Holevo informations in (6.2), and is therefore between `-e_g` and `e_g`.

For the actual coherent tau, (4.5) and entropy continuity give

\[
|I_{c,p}(\tau)|\le\nu_g,
\qquad \nu_g=e_g+6n\epsilon_g+2h_2(\epsilon_g).
\tag{7.1}
\]

Consequently

\[
\boxed{
-\log r-2\nu_g\le t_p(Q)\le-\log r+2\nu_g,
\qquad
\log r-\nu_g\le\delta_p(Q)\le\log r+\nu_g.
}
\tag{7.2}
\]

This family has extensive environmental leakage and negative extensive score. The M inequality is harmless here: any rank-one local code has score zero, and `2delta>=log r` for all sufficiently large g by (5.7) and (7.2).

The local input marginals have entropy H(q), local coherent information of magnitude at most e_g, and local score `-H(q)+O(e_g)`. Hence their reoptimization slacks against the unrestricted local optimum satisfy

\[
s_i\ge a_n(p)+H(q)-2e_g.
\tag{7.3}
\]

They supply the extensive compensation that a proof discarding local slacks would miss.

## 8. Consequences and exact scope

The following candidate assertions fail even on the actual Round 11 exact-k_n singlet code class:

1. There is a fixed kappa<1 with `I(B_1:B_2)<=kappa I(A_1:A_2)+o(n)` for every such code.
2. There is a fixed c>0 with `D_A+D_J>=c I_A-o(n)` for every such code.
3. Exact local-reference privacy at radius 2k_n forces subextensive block mutual information or a positive extensive entropy-production defect.

These are not failures of M. They show that the new input normal form still includes large common-message structures, and that an actual-noise converse must track leakage and/or locally reoptimized scores. A finite-block positive gain would likewise not refute an effective asymptotic envelope.

## 9. Independent audit of the environment-erasure certificate proposed by A

Write q=4p/3. Then `N_p=(1-q)id+q Replacer`, with Replacer(X)=Tr(X)I/2. A nonminimal Stinespring dilation has orthogonal environment branch flags; on the replacement branch its environment retains the original input (and a purifying half of I/2), and on the identity branch it carries a fixed state. Measuring the **environment** flag and discarding the unused purifying half yields the qubit erasure channel which retains the input with probability q. Uniqueness of minimal Stinespring dilation realizes this as a CPTP postprocessing of the canonical environment. No flag is supplied to Bob.

For L independent sites and R purifying the physical input,

\[
I(R:E)\ge\mathbb E_{S\sim\mathrm{Bern}(q)^L}I(R:A_S).
\tag{9.1}
\]

Let f(u)=E_(S~Bern(u)) S(A_S). Purity gives

\[
\mathbb E I(R:A_S)=S(A^L)+f(q)-f(1-q).
\]

For q<=1/2, couple `S_q subset S_(1-q)` with independent uniform random numbers at each site. Entropy chain rule and `S(new qubits|old)<=number of new qubits` give

\[
f(1-q)-f(q)\le L(1-2q).
\]

Thus the proposed bound

\[
I(R:E)\ge[S(A^L)-L(1-2q)]_+
\tag{9.2}
\]

passes this independent audit. It does not yet exploit the exact-k condition. The family in Sections 3--7 does not refute it: its actual leakage is approximately log r.

## 10. Positive-score extension and an explicit local reoptimization certificate

### 10.1 A clearly stated seed premise

Suppose on a compact positive-noise interval `I_0 subset (0,1/4)` there is a known fixed singlet flat code `Q_0 subset A_ell`, ell even, and a certified number a>0 such that

\[
\inf_{p\in I_0}t_p(Q_0)\ge a.
\tag{10.1}
\]

This is a conditional extension for any such seed. It is nonvacuous: Round 10 coding/PROOFS.md gives an actual A_4 seed with `b_4(p)>.2224` on `[0,.05]`; to import that numerical lower bound one must retain the corresponding interval certificate, rather than regard a single sampled parameter as proof. Alternatively, (10.1) itself is the complete premise and the construction below needs no numerical value. Put `v=a/ell`.

### 10.2 Product construction with the same global correction radius

For the common-label part take length `n_c=4mg`, g divisible by 128, and additionally choose this subsequence so ell divides n_c. Define

\[
R_c=\frac1{512m},\qquad
J=\left\lceil R_c/v\right\rceil+1,
\quad n_q=Jn_c,\quad N=n_c+n_q.
\tag{10.2}
\]

Here m uses the left endpoint of I_0. Take the **global** correction radius `k_N`, including when extracting each component. Since J is fixed and `k_N=o(n_c)`, all dimension bounds used in Sections 3--7 remain sublinear on the common-label component. Extract its first anticlique Q_c as in Section 5, now using the operator system of `2n_c` physical sites with error radius k_N. Then

\[
\log r_c\ge R_c n_c-O(\sqrt N),\quad
t_p(Q_c)=-\log r_c+o(1),
\tag{10.3}
\]

and the public-correlation conclusions of Section 6 continue to hold. Every displayed O term here has the explicit bounding function `g(B_(2N,k_N))` or `2 log B_(2N,k_N)` already given above; no unknown capacity enters.

On each quantum component, the legal product `Q_0^tensor(n_q/ell)` has score at least v n_q. Apply the **score-preserving partition** theorem of Round 10 to this product code and the weight-at-most-2k_N Pauli operator system. For every p there exists a selected flat code `Q_(q,p) subset A_(n_q)` with

\[
Q_{q,p}E^\dagger FQ_{q,p}=c_{E,F}Q_{q,p},
\quad |E|,|F|\le k_N,
\quad
t_p(Q_{q,p})\ge v n_q-g(B_{n_q,k_N}).
\tag{10.4}
\]

The selected quantum code may depend on p. No first-extraction rank bound is attached to it. Its positive score already implies sufficiently large rank when needed.

Embed products of component singlets into the complete `A_N` in each half, and prepare

\[
P_p=Q_c\otimes Q_{q,p}^{(1)}\otimes Q_{q,p}^{(2)}
\subset A_N\otimes A_N.
\tag{10.5}
\]

Every physical error E of total weight at most k_N factors across the three components, with each factor of weight at most k_N; the same holds for F. Compression of `E^dagger F` is the tensor product of three scalar compressions. Hence P_p satisfies the exact-k_N condition on the whole `2N`-qubit joint input.

Scores add exactly because the physical input and both true channel outputs are products across these three components. Thus

\[
\begin{aligned}
t_p(P_p)
&=t_p(Q_c)+2t_p(Q_{q,p})\\
&\ge2vJn_c-R_c n_c-2g(B_{n_q,k_N})-2\nu_g\\
&=(2vJ-R_c)n_c-O(\sqrt N)>0
\end{aligned}
\tag{10.6}
\]

for sufficiently large N. The explicit J makes `2vJ-R_c>0`. A computable starting length is obtained by checking the explicit scalar inequality in the second line; its power-law overhead and exponential nu_g give a computable all-larger-length bound as well.

### 10.3 The public-correlation obstruction survives at positive score

The added quantum components are independent across the two halves. Therefore

\[
I_A(P_p)=I_A(Q_c),\qquad
I_{B_p}(P_p)=I_{B_p}(Q_c),\qquad
I_{B_f}(P_p)=I_{B_f}(Q_c),
\tag{10.7}
\]

and the same exact equalities hold for both environment mutual informations. Consequently D_A,D_J,D_M are unchanged. In particular, the exact-k_N family simultaneously has

\[
t_p(P_p)>0,\qquad I_A(P_p)=\Theta_{I_0}(N),
\quad I_{B_p}/I_A\longrightarrow1,
\quad D_A,D_J,D_M\longrightarrow0.
\tag{10.8}
\]

Thus merely restricting a candidate strict-contraction lemma to positive-score inputs does not repair it. This does not claim these codes are near optimal.

### 10.4 Actual local code replacement closes M on this family

Choose any pure singlet `|chi> in A_(n_c)`, and let each local comparison code be

\[
\widetilde Q_{i,p}=|\chi\rangle\langle\chi|\otimes Q_{q,p}
\subset A_N.
\tag{10.9}
\]

A rank-one code satisfies every scalar-compression condition, so these local codes are exact-k_N legal. A pure channel input has coherent information and t equal to zero; hence

\[
t_p(\widetilde Q_{1,p})=t_p(\widetilde Q_{2,p})=t_p(Q_{q,p}).
\]

For all sufficiently large g, (7.2) implies `t_p(Q_c)<0`, uniformly in p. Therefore

\[
\boxed{
t_p(P_p)\le
t_p(\widetilde Q_{1,p})+t_p(\widetilde Q_{2,p}).
}
\tag{10.10}
\]

Equivalently, these actual positive-score, highly correlated exact-k_N inputs satisfy M with r=0. The local comparison is a new legal encoder choice, not a filter on a fixed reference or postselection on a noise outcome. This explicit family illustrates why the reoptimization term in M is indispensable and can genuinely pay for the correlation even when joint score is positive.

### 10.5 One fully explicit uniform instance from the certified A_4 seed

Take any compact `I_0=[p_-,p_+] subset (0,1/20]`. The inherited interval certificate gives `t_p(pi_(A_4))>.2224>1/5`; thus set ell=4, a=1/5, v=1/20. We can choose the simpler J=1 directly, since `2v-R_c>0`:

\[
m=\lceil8/p_-^2\rceil,\quad
g\in128\mathbb N,\quad g\ge2^{24}m,\quad
n_c=n_q=4mg,\quad N=8mg.
\tag{10.11}
\]

Every component is expurgated using the same radius k_N. The common-label extraction uses its first anticlique, while the positive-score component uses the near-score partition piece. These are distinct uses of the normal-form theorem.

The entropy overhead for the two quantum components is bounded by

\[
2g(B_{n_q,k_N})
\le \sqrt N+4\log(2k_N+1)+2\log e
\le6\sqrt N
\tag{10.12}
\]

for N>=64. Here `2k_N+1<=N+1`, `log(N+1)<=sqrt N`, and `2log e<=sqrt N` suffice.

For a direct elementary bound on the classical error term, use `h2(x)<=x log(1/x)+x log e` and `lambda=(1-ln2)/128`. Since `ln2<3/4`, lambda>1/512. The error of (7.1), now with length n_c, satisfies

\[
\nu_g\le2e^{-g/512}(25mg+4).
\tag{10.13}
\]

Indeed, with l=ln2, the substitution and delta_g<=epsilon_g/2 give

\[
\nu_g\le\epsilon_g\left[
\left(24m+\frac{5/l-3}{256}\right)g+\frac5{2l}-2
\right]
\le\epsilon_g(25mg+4).
\]

Here `1/2<l<3/4` bounds the extra g coefficient by 7/256 and the constant by 3. As `g>=2^24 m`, the Taylor bound `e^x>=x^4/24` yields

\[
\nu_g
\le48\,512^4\left(\frac{25}{2^{24}g^2}+\frac4{g^4}\right)
\le48\,512^4\left(\frac{25}{2^{72}}+\frac4{2^{96}}\right)<1.
\tag{10.14}
\]

Thus (10.6) gives the all-parameter explicit lower bound

\[
t_p(P_p)
\ge\left(\frac1{20}-\frac1{1024m}\right)N-6\sqrt N-2
\ge\frac N{32}>0.
\tag{10.15}
\]

For the last inequality it is enough that `m>=1` and `N>=2^20`; both follow from (10.11). Indeed `1/20-1/1024-1/32=91/5120`, while `6/sqrt N+2/N<=6/1024+2/2^20<91/5120`.

Likewise the common-label rank satisfies

\[
\log r_c\ge\frac{N}{1024m}-\frac52\sqrt N
\ge\frac{N}{2048m},
\tag{10.16}
\]

since `N>=2^27 m^2` implies `sqrt N>=5120m`. In particular its score is strictly negative by `t_p(Q_c)<=-log r_c+2nu_g`, so the exact local replacement proof (10.10) applies uniformly at this explicit starting point.

Consequently the family in (10.11) has an explicit positive joint score at least N/32, input block mutual information at least `N/(2048m)`, asymptotic receiver mutual-information ratio one, vanishing production defects, exact correction radius k_N, and a legal M certificate with zero remainder. The numerical-looking rational constants in this subsection are analytic bounds transported from a certified interval seed; no special interior p is a proof criterion.

This is a structural counterexample and a class-specific compensation theorem. Its deliberately conservative positive-score constant is weaker than the imported seed baseline and is not advertised as an improved capacity lower bound.
