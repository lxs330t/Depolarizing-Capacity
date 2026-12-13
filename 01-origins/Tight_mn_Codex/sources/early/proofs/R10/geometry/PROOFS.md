# Round 10 B: parameter-independent subcode normal forms and uniform spin truncation

## Status and scope

The main all-code tight-rate bridge remains open. This branch proves a parameter-independent near-optimal subcode normal form, using a known quantum Tverberg/anticlique theorem and an entropy-controlled partition. It also proves a uniform total-spin truncation estimate for the actual complete singlet channel. Neither result establishes low comparison cost to a legal product-preimage cone. No priority claim is made for the anticlique existence theorem or the inherited spin kernel.

The normal form is valid for every finite-dimensional channel, hence simultaneously for every depolarizing parameter. Its singlet specialization retains the actual common code and physical Pauli error products. It does not replace the full input algebra by independent scalar variables.

All information logarithms are base two; `ln` is natural. The physical depolarizer is

\[
\mathcal N_p(X)=(1-p)X+\frac p3\sum_{a=x,y,z}\sigma_aX\sigma_a,
\quad \eta(p)=1-\frac{4p}{3}.
\tag{0.1}
\]

Write `A_n=M_(n,0)`, `n>=4` even, with its complete singlet embedding `V_n`. For a physical code projection `P`, `pi_P=P/Tr P`, complete reference `R`, and genuine environment `E`,

\[
t_p(P)=2I_c(\pi_P,\mathcal K_p)-S(\pi_P)
=\log\operatorname{rank}P-2I(R:E).
\tag{0.2}
\]

The channel family may be `K_(n,p)` or `K_(n,p)^tensor2`; joint codes live in `A_n tensor A_n`, not the whole `A_(2n)`.

## 1. Primary literature checked before derivation

1. E. Knill, R. Laflamme, L. Viola, **Theory of quantum error correction for general noise**, [quant-ph/9908066](https://arxiv.org/pdf/quant-ph/9908066), Theorems 3--4, especially the diagonalization-by-orthogonal-selection and Tverberg construction. This is a known existence argument for large scalar-compression codes. It is not a score-preserving partition theorem.
2. N. Weaver, **The "quantum" Turan problem for operator systems**, [1802.07394](https://arxiv.org/pdf/1802.07394), Lemma 2.9 and Theorem 2.10. The paper gives the classical Tverberg reduction and a slightly sharper anticlique rank criterion. We use a weaker convenient `ceil(D/s^2)` bound and reconstruct its proof below.
3. E. Rains, **Quantum Weight Enumerators**, [quant-ph/9612015](https://arxiv.org/abs/quant-ph/9612015). It concerns quadratic scalar code invariants and distance tests. It does not determine the von Neumann leakage of a general code.
4. E. Rains, **Polynomial invariants of quantum codes**, [quant-ph/9704042](https://arxiv.org/abs/quant-ph/9704042). Its higher-degree invariants motivate keeping cyclic products beyond second moments. It supplies no degree uniform in block length for the present entropy converse.
5. C. Beny and O. Oreshkov, **General conditions for approximate quantum error correction and near-optimal recovery channels**, [0907.5391](https://arxiv.org/abs/0907.5391). Information-disturbance duality motivates studying complete complementary channels, rather than unwhitened quadratic defects. It does not make low-weight exact correction imply small actual-noise leakage.
6. A. Muller-Hermes, D. Stilck Franca, M. Wolf, **Relative Entropy Convergence for Depolarizing Channels**, [1508.07021](https://arxiv.org/html/1508.07021v1), and M. Kastoryano, K. Temme, **Quantum logarithmic Sobolev inequalities and rapid mixing**, [1207.3261](https://arxiv.org/abs/1207.3261). Relative-entropy contraction and tensorization are relevant, but their fixed-point entropy estimates do not directly bound the difference of optimized complementary-channel objectives. No reference-assisted tensorization needed by the main bridge is imported from them without proof.

The exact all-parameter input-independent spin law in Section 6 was already derived in Round 3, `operator/singlet_multiplicity_channel.md`, Sections 3 and 5. It is explicitly inherited here. The uniform tail, channel norm, and net-gain error estimates below are additional derivations in this branch.

## 2. A known scalar-compression existence theorem, reconstructed

An operator system on a `D`-dimensional space is a complex linear subspace `S` containing identity and closed under adjoint. Its complex dimension equals the real dimension of its Hermitian part. Let that dimension be at most `s>=1`.

**Lemma 2.1.** There is a projection `Q` such that

\[
\operatorname{rank}Q\ge\left\lceil\frac{D}{s^2}\right\rceil,
\qquad QXQ=c_XQ\quad(X\in\mathsf S).
\tag{2.1}
\]

For `s=1`, take `Q=I`. For `s>=2`, choose a Hermitian spanning family `H_1=I,H_2,...,H_s`, padding it if the dimension is smaller.

Greedily choose unit vectors `v_1,...,v_q` such that

\[
\langle v_i,H_a v_j\rangle=0\quad(i\ne j,\ 1\le a\le s).
\tag{2.2}
\]

After `q-1` vectors have been chosen, the forbidden space
`span{H_a v_i:1<=a<=s,1<=i<=q-1}` has dimension at most `s(q-1)`. As long as `s(q-1)<D`, another vector exists. Hermiticity gives (2.2) in both directions. Thus we may choose

\[
q=\lceil D/s\rceil.
\tag{2.3}
\]

For each `i`, put

\[
x_i=(\langle v_i,H_2v_i\rangle,\ldots,
\langle v_i,H_sv_i\rangle)\in\mathbb R^{s-1}.
\tag{2.4}
\]

The classical Tverberg theorem says that any `s(k-1)+1` points in `R^(s-1)` can be partitioned into `k` groups whose convex hulls have a common point. For `k=ceil(q/s)`,

\[
s(k-1)+1\le q.
\tag{2.5}
\]

Apply that theorem to obtain disjoint groups `G_1,...,G_k`, a common point `c`, and nonnegative weights `lambda_i^(j)` satisfying

\[
\sum_{i\in G_j}\lambda_i^{(j)}=1,
\qquad \sum_{i\in G_j}\lambda_i^{(j)}x_i=c.
\tag{2.6}
\]

Any unused points may be assigned weight zero. Define

\[
u_j=\sum_{i\in G_j}\sqrt{\lambda_i^{(j)}}v_i.
\tag{2.7}
\]

They are orthonormal. Equations (2.2) and (2.6) give

\[
\langle u_j,H_a u_l\rangle=c_a\delta_{jl}
\quad(a\ge2),
\qquad\langle u_j,u_l\rangle=\delta_{jl}.
\tag{2.8}
\]

Their span is the required scalar compression. Finally

\[
\left\lceil\frac{\lceil D/s\rceil}{s}\right\rceil
=\left\lceil\frac{D}{s^2}\right\rceil.
\tag{2.9}
\]

This is an existence proof. It does not assert an efficient algorithm for arbitrary large matrices or arbitrary real input data.

## 3. Entropy-controlled partition and score preservation

The next step is the new-to-program use of the scalar-compression theorem.

**Theorem 3.1 (one fixed low-entropy partition).** Let `P` be any projection of rank `D`, and let `S` be any fixed operator system whose compression to `ran P` has dimension at most `s`. There is an orthogonal partition

\[
P=\sum_{j=1}^JQ_j,
\qquad Q_j XQ_j=c_{j,X}Q_j\quad(X\in\mathsf S),
\tag{3.1}
\]

such that, for `lambda_j=rank(Q_j)/D`,

\[
H(\lambda)\le g(s),\qquad
g(1)=0,
\tag{3.2}
\]

\[
g(s)=s^2h_2(1/s^2)
\le2\log s+\log e\quad(s\ge2).
\tag{3.3}
\]

**Proof.** On every current remainder of rank `d_j`, Lemma 2.1 applies to the compressed operator system, whose dimension cannot increase. Remove a scalar-compression projection of rank

\[
r_j\ge\lceil d_j/s^2\rceil.
\tag{3.4}
\]

Continue until the remainder is zero. The procedure ends because each step removes at least one dimension. With `q=1/s^2`, the remaining dimensions obey

\[
d_{j+1}\le(1-q)d_j,
\quad d_1=D.
\tag{3.5}
\]

View `lambda` as a distribution on the step index `J`. Its survival probability is

\[
\Pr(J\ge j)=d_j/D\le(1-q)^{j-1}.
\tag{3.6}
\]

Consequently

\[
\mathbb E J=\sum_{j\ge1}\Pr(J\ge j)\le1/q=s^2.
\tag{3.7}
\]

Compare `lambda` with the geometric distribution `gamma_j=q(1-q)^(j-1)`. Nonnegativity of classical relative entropy gives

\[
\begin{aligned}
H(\lambda)
&\le-\sum_j\lambda_j\log\gamma_j\\
&=-\log q-(\mathbb E J-1)\log(1-q)\\
&\le-\log q-(q^{-1}-1)\log(1-q)
=q^{-1}h_2(q).
\end{aligned}
\tag{3.8}
\]

The elementary inequality `-(1-q)ln(1-q)<=q` proves (3.3). For `s=1`, the whole code is already a scalar compression and its label entropy is zero.

**Theorem 3.2 (parameter-independent near-optimal representatives).** Fix any family of finite-dimensional channels `K_p` with one common input space and any operator system `S` independent of `p`. For every flat code `P`, the same partition in Theorem 3.1 satisfies

\[
\boxed{
\forall p,\qquad
\max_jt_p(Q_j)\ge t_p(P)-g(s).
}
\tag{3.9}
\]

The maximizing index may depend on `p`; the partition does not.

**Proof.** Since

\[
\pi_P=\sum_j\lambda_j\pi_{Q_j},
\tag{3.10}
\]

the input supports are orthogonal and

\[
S(\pi_P)=H(\lambda)+\sum_j\lambda_jS(\pi_{Q_j}).
\tag{3.11}
\]

For the output and genuine complement of any `K_p`, define their Holevo quantities `chi_B,chi_E`. The exact entropy mixture identities give

\[
I_c(\pi_P,K_p)=\sum_j\lambda_jI_c(\pi_{Q_j},K_p)+\chi_B-\chi_E.
\tag{3.12}
\]

Therefore

\[
t_p(P)=\sum_j\lambda_jt_p(Q_j)+2\chi_B-2\chi_E-H(\lambda).
\tag{3.13}
\]

Use `0<=chi_E` and `chi_B<=H(lambda)`:

\[
t_p(P)\le\sum_j\lambda_jt_p(Q_j)+H(\lambda)
\le\max_jt_p(Q_j)+g(s).
\tag{3.14}
\]

There is no channel simulation, postselection on an unknown error, covariance assumption, external entanglement, or use of a positive capacity. Selecting a subcode changes the preparation/encoding legitimately. The claim is an optimization theorem over allowed flat code spaces, not a decoder operation that turns a fixed reference state into a smaller one for free.

### 3.1 Consequence for an arbitrary structural class

Let `T_p` be the maximum flat-code score over any ambient allowed physical space, and let `T_p^S` restrict that maximum to `S`-anticliques. Then

\[
\boxed{0\le T_p-T_p^{\mathsf S}\le g(s)\quad\text{for every }p.}
\tag{3.15}
\]

This is uniform with no parameter-dependent constant. It is not the low-product-comparison-cost coverage conjecture: the new covered class is exactly defined by scalar compression of the chosen operator system. It remains necessary to prove a useful entropy inequality or comparison theorem for that class.

## 4. Apply the theorem to the actual singlet error operators

### 4.1 Exact low-weight singlet identities

Let `P_0` project onto the full `n`-spin singlet space. For every site `i`,

\[
P_0\sigma_i^aP_0=0.
\tag{4.1}
\]

Indeed, collective rotations act identically on both singlet vectors, while the three matrix elements of a vector operator rotate as a three-vector. The only invariant vector is zero.

For distinct sites `i,j`, the same rotation argument says that the rank-two Cartesian tensor has only its scalar invariant part:

\[
P_0\sigma_i^a\sigma_j^bP_0
=\frac{\delta_{ab}}3P_0(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)P_0
=\frac{\delta_{ab}}3(2S_{ij}-I)P_0,
\tag{4.2}
\]

where `S_ij` is the physical swap. Physical swaps preserve the whole singlet space, so we identify their restrictions with operators on `A_n`.

Since the total spin annihilates the singlet space,

\[
\sum_{j\ne i}P_0(\boldsymbol\sigma_i\cdot\boldsymbol\sigma_j)P_0=-3P_0,
\tag{4.3}
\]

and hence

\[
\boxed{\sum_{j\ne i}S_{ij}=\frac{n-4}{2}I\quad\text{on }A_n.}
\tag{4.4}
\]

The `n` formal relations in (4.4) are linearly independent for `n>=3`: if their linear combination has every edge coefficient zero, then `alpha_i+alpha_j=0` for all `i!=j`, and three distinct vertices force every `alpha_i=0`. Thus the operator system of all weight-at-most-two compressed Paulis has dimension bounded by

\[
s_{n,1}^{\rm loc}
\le1+\binom n2-n
=\frac{(n-1)(n-2)}2.
\tag{4.5}
\]

For the two halves `A_n tensor A_n`, cross-half weight-two operators vanish because each factor has (4.1). The remaining two local swap systems share their identity. Therefore

\[
\boxed{s_{n,1}^{\rm joint}\le n^2-3n+1.}
\tag{4.6}
\]

These statements are identities of the full physical singlet compression. They remain valid after compression to any common code `W`.

### 4.2 Near-optimal exact one-error-correcting representatives

For each `p`, let `T_n^(1)(p)` be `T_n(p)` restricted to flat physical codes that exactly correct all weight-at-most-one Pauli errors. Degeneracy is allowed. The Knill--Laflamme condition is precisely

\[
Q E^\dagger FQ=c_{EF}Q
\quad(|E|,|F|\le1).
\tag{4.7}
\]

Equations (4.1)--(4.6) put the corresponding error-product operator system inside dimension `s=n^2-3n+1`. Theorems 3.1--3.2 give

\[
\boxed{
0\le T_n(p)-T_n^{(1)}(p)
\le g(n^2-3n+1)
\le2\log(n^2-3n+1)+\log e.
}
\tag{4.8}
\]

This holds simultaneously for all `p` for which the physical channel is defined; in particular it is uniform on every compact subset of `(0,1/4)`. There is a local counterpart

\[
0\le b_n(p)-b_n^{(1)}(p)
\le g((n-1)(n-2)/2).
\tag{4.9}
\]

Thus one may restrict the joint and local optimizing flat codes to exact one-error-correcting codes at only an explicit `O(log n)` score loss. This is a rigorous noncircular structural reduction, not numerical evidence from one noise point.

### 4.3 Growing distance, and an explicit remainder

For `L` physical sites and `k>=0`, let

\[
M(L,2k)=\sum_{w=0}^{\min(2k,L)}3^w\binom Lw.
\tag{4.10}
\]

All products `E^dagger F` with `|E|,|F|<=k` belong to the span of these Hermitian Pauli operators, so the actual compressed operator system has dimension at most `M(L,2k)`. Every allowed code `P` therefore has a subcode `Q` that exactly corrects all such errors and obeys

\[
\boxed{
t_p(Q)\ge t_p(P)-g(M(L,2k))
\ge t_p(P)-2\log M(L,2k)-\log e.
}
\tag{4.11}
\]

The same finite partition works for all `p`. A simple explicit estimate, valid for `1<=2k<=L`, is

\[
M(L,2k)\le(2k+1)(3L)^{2k},
\tag{4.12}
\]

which yields the score loss

\[
4k\log(3L)+2\log(2k+1)+\log e.
\tag{4.13}
\]

For example, for any fixed `0<alpha<1`, choose

\[
k_L=\left\lfloor\frac{L^\alpha}{8\log(3L)}\right\rfloor.
\tag{4.14}
\]

Then the bound (4.13), with the exact floor and logarithms retained, is explicit and `O(L^alpha)`. No unknown capacity enters the constant.

A sharper estimate, communicated by the root branch, shows that every `k_L=o(L)` is allowed for a qualitative sublinear loss. Put `theta=2k/L<=3/4`. Under iid Pauli error probability `theta`, each word of weight at most `2k` has probability at least

\[
(1-\theta)^{L-2k}(\theta/3)^{2k}
=2^{-Lh_4(\theta)},
\quad h_4(\theta)=h_2(\theta)+\theta\log3.
\tag{4.14a}
\]

The minimum occurs at maximal weight because `theta/[3(1-theta)]<=1`. Summing these probabilities proves

\[
\boxed{M(L,2k)\le2^{Lh_4(2k/L)}.}
\tag{4.14b}
\]

The case `k=0` is immediate. Thus the normal-form score loss is at most `2Lh_4(2k/L)+log e=o(L)` for every `k=o(L)`. A quantitative final converse would still require an explicit effectively summable choice of this remainder, rather than only the qualitative `o(L)` statement.

### 4.4 Why this does not close actual-noise leakage

At a fixed `p>0`, the actual total Pauli weight has distribution `Bin(L,p)`. The exact correction guaranteed in (4.11) applies to the event `W<=k_L`, not to all actual errors.

For `theta=k_L/L<p`, the Chernoff bound gives

\[
\Pr_p(W\le k_L)\le
2^{-L d_2(\theta\Vert p)},
\tag{4.15}
\]

where

\[
d_2(\theta\Vert p)=\theta\log\frac\theta p
+(1-\theta)\log\frac{1-\theta}{1-p}.
\tag{4.16}
\]

For `p in I=[p_-,p_+] subset (0,1/4)` and `k_L/L->0`, choose `L` large enough that `theta<=p_-/2`. Stochastic monotonicity and monotonicity of `d_2(theta||p_-)` on `theta<=p_-` imply

\[
\boxed{
\sup_{p\in I}\Pr_p(W\le k_L)
\le2^{-L d_2(p_-/2\Vert p_-)}.
}
\tag{4.17}
\]

The exponent is a strictly positive explicit function of the left endpoint. Thus sublinear-distance correction covers an exponentially rare actual error event. This statement does not prove high-weight errors are uncorrectable; they may be corrected too. It proves only that the new normal form's guaranteed correction property, by itself, does not cover the typical noise.

Neither low product-preimage comparison cost nor the main leakage tradeoff follows from (4.8) or (4.11) without a new theorem. This limitation is uniform over `I` and does not rely on `p=1/5`.

### 4.5 High-order attenuation does not supply a trace-norm bridge

Let `Q` have rank `D`, isometry `W`, and the exact correction property above. Let `psi_RA` be its maximally entangled logical purification, and set

\[
X=\psi_{RA}-\frac{I_R}{D}\otimes\pi_Q.
\tag{4.18}
\]

For every Hermitian physical Pauli `U` of weight at most `2k`, scalar compression gives

\[
\operatorname{Tr}_A[(I_R\otimes U)\psi]
=\frac1D(W^\dagger UW)^T
=\frac{c_U}{D}I_R
=\operatorname{Tr}_A[(I_R\otimes U)(I_R/D\otimes\pi_Q)].
\tag{4.19}
\]

Thus all those physical Pauli coefficients of `X` vanish. Orthogonality of the complete Pauli basis and the eigenvalue `eta^w` of `N_p^L` imply, for `0<=p<=1/4`,

\[
\|(\operatorname{id}\otimes\mathcal N_p^{\otimes L})(X)\|_2
\le\eta(p)^{2k+1}\|X\|_2,
\qquad \|X\|_2^2=1-D^{-2}.
\tag{4.20}
\]

The generic conversion to trace distance is only

\[
\frac12\|(\operatorname{id}\otimes\mathcal N_p^{\otimes L})(X)\|_1
\le\frac12\sqrt{D2^L}\,\eta(p)^{2k+1}\sqrt{1-D^{-2}}.
\tag{4.21}
\]

For an extensive-rank code and `k=o(L)` at a fixed interior `p`, the right-hand side grows exponentially before being clipped by the trivial bound one. Therefore this high-order Hilbert--Schmidt attenuation does not yield a useful trace-distance, relative-entropy, or low-product-cost bound. This is a limitation of that inference, not a lower bound on the actual trace distance. Additional structure that avoids the dimension factor would be necessary.

## 5. A concrete low-weight common-code Gram constraint

The full environment cannot be replaced by a quadratic scalar, but one actual operator-valued block has a simple exact form. For a code isometry `W:C^D -> A_n`, set

\[
G_{ij}=W^\dagger\sigma_i^a\sigma_j^aW
=\begin{cases}I_D&i=j,\\
W^\dagger(2S_{ij}-I)W/3&i\ne j.
\end{cases}
\tag{5.1}
\]

It is independent of the chosen color `a`. The block matrix `G=[G_ij]` is positive because it is the Gram of the vectors/operators `sigma_i^a W`. It obeys

\[
G_{ii}=I_D,qquad
\sum_jG_{ij}=0,qquad G\succeq0.
\tag{5.2}
\]

For the uniform one-error shell, the reference/environment state is, up to index ordering,

\[
\Omega_{RE}^{(1)}
=\frac{I_3}{3}\otimes\frac1{nD}[G_{ij}^{T}]_{ij}.
\tag{5.3}
\]

The color register is exactly independent, and the location register has the uniform vector in its kernel. Hence

\[
I(R:E)_{\rm one\ error}\le2\log(n-1).
\tag{5.4}
\]

If `Q` satisfies the one-error normal form, all `G_ij` become scalar and the one-error shell leaks zero logical information. This does not license replacing the canonical environment by (5.3): the canonical environment contains the complete high-weight and cross-weight blocks with their actual amplitudes.

## 6. Inherited exact spin flags and a new uniform truncation bound

### 6.1 Exact input-independent law (inherited)

For `n=2m`, the singlet-channel isometry decomposes as

\[
V_p^{\otimes n}V_n
=\bigoplus_{j=0}^m|\Omega_j\rangle\otimes A_{j,p},
\quad A_{j,p}^\dagger A_{j,p}=p_{n,j}(p)I.
\tag{6.1}
\]

The same spin flag is present on receiver and environment, and representation spin entropies cancel exactly. The inherited law is

\[
[a+b(z+z^{-1})]^m=\sum_{r=-m}^ma_rz^r,
\quad a=\frac{1+\eta^2}{2},\ b=\frac{1-\eta^2}{4},
\tag{6.2}
\]

\[
\boxed{p_{n,j}(p)=(2j+1)(a_j-a_{j+1}),\quad a_{m+1}=0.}
\tag{6.3}
\]

For completeness, diagonal `U_theta=diag(e^(i theta),e^(-i theta))` obeys

\[
\mathcal N_p^*(U_\theta)
=\cos\theta I+i\eta\sin\theta Z.
\tag{6.4}
\]

Every singlet vector has exactly `m` ones and `m` zeroes, so the corresponding tensor product has scalar expectation

\[
(\cos^2\theta+\eta^2\sin^2\theta)^m
=[a+b(e^{2i\theta}+e^{-2i\theta})]^m.
\tag{6.5}
\]

The receiver is collectively `SU(2)` invariant, so its character expectation is

\[
\sum_j\frac{p_{n,j}}{2j+1}\sum_{r=-j}^je^{2ir\theta}.
\tag{6.6}
\]

Adjacent Fourier coefficients give (6.3). The law is independent of the input even with arbitrary reference. In particular the two halves' flag law is exactly `p_(n,j)p_(n,k)` for every entangled input in `A_n tensor A_n`. This does not make their conditional multiplicity states products.

### 6.2 Uniform tail by a scalar random walk

Let `X_1,...,X_m` be independent with

\[
\Pr(X_i=1)=\Pr(X_i=-1)=b,
\quad \Pr(X_i=0)=a.
\tag{6.7}
\]

Then `a_r=Pr(sum X_i=r)`. For an integer `1<=J<=m`, telescope (6.3):

\[
\begin{aligned}
\epsilon_{n,J}(p)
&=\Pr(\mathrm{spin}\ge J)\\
&=(2J+1)a_J+2\sum_{j=J+1}^m a_j\\
&\le(n+1)\Pr\left(\sum_iX_i\ge J\right).
\end{aligned}
\tag{6.8}
\]

Hoeffding's bound for independent `[-1,1]` mean-zero variables gives

\[
\boxed{
\epsilon_{n,J}(p)\le(n+1)e^{-J^2/n}.
}
\tag{6.9}
\]

This holds uniformly for every physical `0<=p<=1`, since `0<=eta(p)^2<=1`. If `J=m+1`, the tail is exactly zero.

An interval-sensitive refinement uses

\[
v(p)=\operatorname{Var}\sum_iX_i
=\frac{n(1-\eta(p)^2)}4.
\tag{6.10}
\]

For `0<=lambda<3`, the elementary inequality `l!>=2*3^(l-2)` for `l>=2` gives

\[
\mathbb E e^{\lambda X_i}
\le\exp\left(\frac{\operatorname{Var}(X_i)\lambda^2}
{2(1-\lambda/3)}\right).
\tag{6.11}
\]

Indeed `E X_i=0`, `|X_i|<=1`, and every absolute higher moment is at most `E X_i^2`. For `v>0`, exponential Markov with `lambda=J/(v+J/3)<3` yields

\[
\epsilon_{n,J}(p)
\le(n+1)\exp\left[-\frac{J^2}{2(v(p)+J/3)}\right].
\tag{6.12}
\]

If `v=0`, the walk is identically zero and every `J>=1` tail is exactly zero, so (6.12) is read as the trivial zero-tail case rather than evaluated at the excluded endpoint `lambda=3`.

For `I=[p_-,p_+] subset [0,1/4]`, replace `v(p)` by
`v_I=n(1-eta(p_+)^2)/4`. The choice

\[
J\ge\sqrt{2v_Ix}+2x/3
\tag{6.13}
\]

guarantees tail at most `(n+1)e^(-x)`. The quadratic inequality follows directly by squaring the right-hand side and comparing it with `2x(v_I+J/3)`.

### 6.3 Exact channel-distance and score errors

Let `K_(n,p)^good` retain only flags `j<J`, normalize their common input-independent success probability, and retain their complete multiplicity channels. Embed its receiver and complement outputs in the original flag spaces, with zero bad blocks. For every reference-assisted input, the original output is

\[
\omega=(1-\epsilon)\omega_{\rm good}\oplus
\epsilon\omega_{\rm bad}.
\tag{6.14}
\]

The reference marginal in each normalized branch equals the original reference marginal, because every branch effect is scalar. The orthogonal flags give exactly

\[
\tfrac12\|\omega-\omega_{\rm good}\|_1=\epsilon.
\tag{6.15}
\]

This applies separately to receiver and complement; in particular the receiver channels have diamond distance `2epsilon`.

For an input with entropy `S`, coherent information of each normalized branch lies in `[-S,S]`. Since flags are reference-independent,

\[
I_c(K)=(1-\epsilon)I_c(K^{\rm good})
+\epsilon I_c(K^{\rm bad}).
\tag{6.16}
\]

It follows that

\[
\boxed{|t_K(\tau)-t_{K^{\rm good}}(\tau)|\le4\epsilon S(\tau).}
\tag{6.17}
\]

For two entangled halves, the bad probability is
`epsilon_12=1-(1-epsilon)^2<=2epsilon`, and `S(tau)<=2n`, so

\[
|t_{K^{\otimes2}}(\tau)-t_{(K^{\rm good})^{\otimes2}}(\tau)|
\le16n\epsilon.
\tag{6.18}
\]

Local optimized arbitrary or flat scores differ by at most `4n epsilon`. Therefore both the arbitrary-state and flat net gains differ by at most

\[
\boxed{|F_n(p)-F_n^{\rm good}(p)|\le24n\epsilon,
\qquad |\mathcal G_n(p)-\mathcal G_n^{\rm good}(p)|\le24n\epsilon.}
\tag{6.19}
\]

For any fixed `r>0`, choose

\[
J_n=\min\left\{n/2+1,
\left\lceil\sqrt{(r+1)n\ln(n+1)}\right\rceil\right\}.
\tag{6.20}
\]

Then `epsilon<=(n+1)^(-r)` uniformly in `p`, and (6.19) is at most `24n/(n+1)^r`. For `r=4`, the normalized dyadic tail from lengths `2^jN` is bounded explicitly by

\[
\sum_{j\ge0}\frac{24}{(2^jN+1)^4}
\le\frac{24}{N^4}\sum_{j\ge0}2^{-4j}
=\frac{128}{5N^4}.
\tag{6.21}
\]

The normalized good channel is a mathematical comparison channel. Operationally it can be implemented by an input-independent-success receiver filter, but that does not allow a free deterministic postselection or choosing the encoder after seeing the spin flag. No independent optimization of conditional branches is used anywhere in (6.17)--(6.21).

### 6.4 What the truncation does not reduce

The number of retained spin labels is `O(sqrt(n log n))`, but their multiplicity spaces remain exponentially large. Even the `j=0` multiplicity has dimension

\[
\dim M_{n,0}=\mathrm{Cat}_{n/2}
=\Theta(2^n/n^{3/2}).
\tag{6.22}
\]

The common code `W` remains arbitrary on that Catalan-dimensional space. Neither a small number of flags nor polynomial-size covariant Choi blocks implies a small-dimensional input optimization. In particular, (6.19) improves the exact domain on which the open structure theorem may be sought; it does not provide that theorem.

## 7. A parameter-independent spectral obstruction beyond second moments

The Round 9 physical projectors `P_C,P_D subset A_8 tensor A_8` have identical complete scalar split enumerators by a polynomial identity independent of the noise. Therefore their actual weighted quadratic KL data agree for every `p`.

The cubic-spectral obstruction also extends analytically to every `0<p<1/4`, without any numerical seed. Write `rho_0,rho_1` for the actual Bob or environment output of the four-spin logical `+,-` alphabet. Physical swap covariance interchanges them. Put

\[
a=\operatorname{Tr}\rho_0^3=\operatorname{Tr}\rho_1^3,
\quad b=\operatorname{Tr}\rho_0^2\rho_1
=\operatorname{Tr}\rho_0\rho_1^2.
\tag{7.1}
\]

For Bob, `N_p^tensor4` is invertible on operators because its Pauli eigenvalue `eta(p)` is nonzero. Thus `rho_0!=rho_1`, and its full replacement branch gives full rank. For the true complement, all Pauli error weights are positive. Its identity-error/Pauli-error Gram entries recover every input Pauli expectation up to a positive factor, so the two output states are also distinct. Moreover

\[
b>0,
\qquad a-b=\tfrac12\operatorname{Tr}[(\rho_0-\rho_1)^2(\rho_0+\rho_1)]>0.
\tag{7.2}
\]

For the environment, positivity of the overlap also follows from

\[
\operatorname{Tr}[K^c(|0\rangle\langle0|)K^c(|1\rangle\langle1|)]
=\|K(|0\rangle\langle1|)\|_2^2>0.
\tag{7.3}
\]

The elementary distinct-triple combinatorics of `C={0,1,6,14}` and `D={0,1,5,14}` then gives, for Bob and environment separately,

\[
\boxed{\operatorname{Tr}\rho_C(p)^3-
\operatorname{Tr}\rho_D(p)^3
=-\frac3{32}b(p)^2[a(p)-b(p)]^2<0.}
\tag{7.4}
\]

This is an all-parameter difference of actual spectra with identical quadratic scalar data. It is not an all-parameter entropy or leakage difference, and no such implication is asserted. The Round 9 single-point entropy certificate remains only a calibration point in the current general-parameter program.

## 8. Consequences for the next main proof

1. One may impose exact correction of any selected low-dimensional physical error-product system on near-optimal flat codes at score loss at most `g(s)`. For low-weight Paulis this loss is explicit, sublinear, and uniform in `p`.
2. The remaining hard code class can therefore be chosen to be highly locally indistinguishable. A candidate structural argument must exploit actual typical-weight and cross-weight blocks, rather than suppose an uncontrolled low-weight KL defect persists near the optimizer.
3. The inherited spin law admits a uniform all-input truncation with an explicit summable error budget. It removes atypically large spin sectors while preserving the full shared input, reference, and multiplicities.
4. Neither reduction supplies low comparison cost. A valid next theorem must prove a product-preimage comparison or a compensating leakage inequality **on the locally error-correcting, typical-spin, common-code class**. All-code optimizer coverage by that further class remains open.

These are structural and quantifier advances. No new numerical tight-rate endpoint or parameter-uniform final converse is claimed.
