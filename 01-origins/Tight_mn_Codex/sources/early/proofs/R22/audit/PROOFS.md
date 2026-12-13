# D22 — actual high-rank history obstructions and exact resummation tests

All logarithms are base 2; `ln` is natural. The input is the complete physical
singlet, the channel is the actual product depolarizing channel, and its
**whole** true complement is retained. This file does not prove an effective
upper bound for `G_n` or its dyadic tail.

The new results are D22.1–D22.4. D22.5 audits an imported literature claim and
identifies a proposed “new” pure-state trap as already proved in older rounds.

## D22.1. A certified negative four-spin canonical score on an interval

Write `K=K_(4,p)`, `omega=I_(A4)/2` and `lambda=1-4p/3`. The orthonormal
physical singlets are

\[
\begin{aligned}
|0_L\rangle&=|s\rangle_{12}|s\rangle_{34},\\
|1_L\rangle&=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3,
\end{aligned}
\tag{D22.1}
\]

where `s=(01-10)/sqrt2`, `t_+=00`, `t_0=(01+10)/sqrt2`, `t_-=11`.
Both physical exchanges `S12,S34` restrict to `diag(-1,+1)` on `A4`.

At `p=1/8`, direct exact evaluation of the real product channel gives the
following spectra (eigenvalue, multiplicity):

\[
\operatorname{spec}(K\omega)=
\left\{(121/20736,5),(2563/62208,9),(6221/20736,2)\right\};
\tag{D22.2}
\]

\[
\begin{aligned}
\operatorname{spec}(K^c\omega)=\{& (121/41472,19), (4763/124416,9),\\
& (7/13824,1),(24421/41472,1),(221/41472,2)\}.
\end{aligned}
\tag{D22.3}
\]

Zeros of the nonminimal physical bath are omitted. These are not spectra of a
dephased Pauli-label environment. To obtain (D22.3), purify `omega` by a full
reference qubit, apply the actual noise to the four physical spins and use the
pure `RBE` output identity `spec_nonzero(E)=spec_nonzero(RB)`.

### Exact certificate, rather than a floating-point sign test

The script `verify_history_obstruction.py` reconstructs a rational `16x16` Bob
matrix and a rational matrix **similar** to the true `32x32` reference–Bob
matrix. If `a=|0_L>`, `c=sqrt3 |1_L>`, the latter before noise is

\[
\frac12\begin{pmatrix}
aa^T&ac^T/3\\ ca^T&cc^T/3
\end{pmatrix}.
\tag{D22.4}
\]

It is `D rho_RB D^-1`, `D=I16 direct_sum sqrt3 I16`, and therefore has exactly
the physical spectrum. Every matrix entry is rational. The exact one-site
noise rule at physical bit `b` is

\[
A'_{xy}=\begin{cases}
(1-2p/3)A_{xy}+(2p/3)A_{x\oplus b,y\oplus b},&x_b=y_b,\\
(1-4p/3)A_{xy},&x_b\ne y_b.
\end{cases}
\tag{D22.5}
\]

The verifier checks the distinct-root annihilating polynomial and trace
moments for each proposed spectrum, all with `fractions.Fraction`. The
annihilating polynomial gives the set of possible eigenvalues. The trace
moments through degree `r-1`, for `r` distinct roots, determine their
multiplicities by Vandermonde uniqueness. This is an exact finite algebra
certificate, not an optimizer certificate.

For the logarithms, normalize each rational eigenvalue as `2^k y`,
`1<=y<=2`, and use

\[
\ln y=2\sum_{j=0}^{J-1}\frac{z^{2j+1}}{2j+1}+r_J,
\qquad z=\frac{y-1}{y+1},\quad
0\le r_J\le\frac{2z^{2J+1}}{(2J+1)(1-z^2)}.
\tag{D22.6}
\]

The same formula bounds `ln2`. Rational interval division therefore bounds
every `log2` and the entropy combination. With `J=18` the exact result is

\[
-0.319455915538\le t_{4,1/8}(\omega)
\le-0.319455915537<-1/4.
\tag{D22.7}
\]

These terminating decimals denote exact rational endpoints.

For `p2>=p1`, both below `3/4`, set

\[
r=\frac{p_2-p_1}{1-4p_1/3}.
\]

Then `N_(p2)=N_r N_(p1)`. Coherent information of the same input cannot
increase under receiver postprocessing: apply strong subadditivity after a
Stinespring isometry for the extra channel. Since input entropy is fixed,
`t_(4,p2)(omega)<=t_(4,p1)(omega)`. Consequently

\[
\boxed{t_{4,p}(\omega)<-1/4,\qquad 1/8\le p<1/4.}
\tag{D22.8}
\]

The endpoint computation is a rational certificate; parameter monotonicity is
the analytic all-parameter step. No fixed `p=1/5` test is used as a criterion.

## D22.2. High-rank, rate-nearoptimal inputs can have large disconnected-history kernels

Let

\[
\rho_r=(1-r)|+_L\rangle\langle+_L|+r|-_L\rangle\langle-_L|,
\qquad r=2^{-18}.
\tag{D22.9}
\]

Its rank is two. Define the two legal commuting physical maps

\[
M_e=(id+Ad_{S12})/2,\qquad M_f=(id+Ad_{S34})/2.
\]

Because both swaps are logical `-Z`,

\[
M_e\rho_r=M_f\rho_r=M_eM_f\rho_r=\omega.
\tag{D22.10}
\]

The trace distance between `rho_r` and the pure `|+_L>` is `r`. Channels do not
increase it. Audenaert's finite-dimensional entropy continuity inequality,
with `dimA=2,dimB=16,dimE=256`, gives

\[
|t(\rho_r)|\le
2r\log15+2r\log255+5h_2(r)
<24r+5h_2(r)<124r=31/65536.
\tag{D22.11}
\]

Here `t(|+>)=0`, and `h2(r)<=r log(e/r)<20r` because `e<4`.
For `p>=1/8`, (D22.8) gives

\[
\begin{aligned}
\Gamma_{ef}(\rho_r)
&=t(M_eM_f\rho_r)-t(M_e\rho_r)-t(M_f\rho_r)+t(\rho_r)\\
&=t(\rho_r)-t(\omega)>1/4-124r>1/8.
\end{aligned}
\tag{D22.12}
\]

This is the full signed combination `Q_A+2Q_E-2Q_B`, not only an input Holevo
term. All physical errors and full-environment coherences are retained.

### Padded actual nearoptimizers

Let `N` be even, `1<=m<=(N-2)/4`, and choose an exact local optimizer
`alpha_(N-4m)` on the core complete singlet. The inherited constant-cost
length reduction `a_k-a_(k-2)<=32` implies

\[
0\le a_N-a_{N-4m}\le64m.
\tag{D22.13}
\]

Prepare the legal actual state

\[
\rho_N=\alpha_{N-4m}\otimes\rho_r^{\otimes m}
\quad\text{in}\quad
A_{N-4m}\otimes A_4^{\otimes m}\subset A_N.
\tag{D22.14}
\]

The real physical channel factors on these actual disjoint spin groups, as
does its full physical complement. Entropies add, hence

\[
\operatorname{rank}\rho_N\ge2^m,
\qquad
0\le a_N-t(\rho_N)
\le64m+124rm<65m.
\tag{D22.15}
\]

Let `E` be the product of all first-pair lazy swaps on the gadgets and `F` the
product of all second-pair lazy swaps, acting trivially on the core. Then

\[
\boxed{\Gamma_{EF}(\rho_N)>m/8.}
\tag{D22.16}
\]

Every history, even the union of both layers, consists of disjoint physical
pairs: its largest graph component has size at most **two**. Nevertheless its
signed entropy kernel can grow with arbitrary `m=o(N)` on inputs whose
normalized optimization deficit tends to zero.

For example, `m=floor[N/ln N]` gives an actual rate-nearoptimal family with
kernel of order `N/lnN`, larger than every fixed `N^beta`, `beta<1`.
Qualitative rate-nearoptimality plus small history components therefore cannot
by itself supply a polynomial remainder estimate uniformly over all such
inputs. It must be quantitatively charged to retained initial correlations or
the actual optimization deficit.

### A dominated, rate-nearoptimal external comparator does not repair this automatically

Set

\[
\beta_N^0=\alpha_{N-4m}\otimes(|0_L\rangle\langle0_L|)^{\otimes m},
\qquad
\beta_N=(1-q)\beta_N^0+q\rho_N,\quad q=N^{-3}.
\tag{D22.17}
\]

Both physical history layers fix `beta_N^0`. Thus `Gamma_EF(beta_N^0)=0`.
The soft comparator has

\[
\rho_N\preceq q^{-1}\beta_N,
\qquad D_{max}(\rho_N\Vert\beta_N)\le3\log N.
\tag{D22.18}
\]

For any binary mixture, the exact entropy-score correction is
`2chi_B-2chi_E-chi_A>=-3h2(q)`. Using (D22.15) and the pure-gadget comparison,

\[
a_N-t(\beta_N)\le65m+3h_2(q).
\tag{D22.19}
\]

On the whole `N`-spin domain entropy continuity gives the convenient bound
`|t(x)-t(y)|<=7N d+5h2(d)`, where `d` is their trace distance, when the
displayed distances are at most `1/2`. All four maps in `Gamma` are CPTP, so

\[
|\Gamma_{EF}(\beta_N)|\le28Nq+20h_2(q).
\tag{D22.20}
\]

For `N>=32`, use `h2(q)<=q(3logN+2)` to check

\[
28/N^2+20(3\log N+2)/N^3<1/16.
\]

The left side decreases for `N>=32`, and its value at `N=32` is less than
`1/16` by direct rational arithmetic. Equations (D22.16),(D22.20) prove

\[
\boxed{
\Gamma_{EF}(\rho_N)-\Gamma_{EF}(\beta_N)>m/16,
\quad D_{max}(\rho_N\Vert\beta_N)\le3\log N.
}
\tag{D22.21}
\]

This does not contradict the compatible instrument-tree relative-entropy
ledger: that ledger controls a specific common tree and its terminal readout,
not unweighted nonlinear entropy differences of all different coarse-grained
history readouts. Nor does (D22.21) remove the inverse-mixture-weight regret
cost established in Round21.

**Exact scope.** These are legal actual-channel physical-permutation ensembles.
They disprove universal per-history/cut bounds that assume only graph
disconnection, qualitative nearoptimality and logarithmic root domination.
They do **not** establish that the selected history ensembles have substantial
weight in the uniform Poisson shuffle. Their starting states are not certified
exact global optimizers, and their unnormalized deficits grow as `O(m)`.
They are not counterexamples to a bound using explicit regret costs, to an
exact-optimizer-specific lemma, or to the actual `G_N` tail.

## D22.3. Exact exponential cancellation in a full-rank soft-parity history expansion

Here a different family makes the need for resummation explicit at every
order. Let `X_L` be the logical Pauli X on (D22.1), fix `delta=1/2`, and for
`m>=2` set

\[
\zeta_m=2^{-m}\big(I+\delta X_L^{\otimes m}\big),
\qquad \Omega_m=\omega^{\otimes m}.
\tag{D22.22}
\]

The eigenvalues are `2^-m(1+delta)` and `2^-m(1-delta)`, each with
multiplicity `2^(m-1)`. Thus `zeta_m` is full rank on `A4^tensor m`, has rank
`2^m`, and every proper module marginal is exactly canonical. Define

\[
d(\delta)=1-h_2((1+\delta)/2)
=\tfrac{1+\delta}{2}\log(1+\delta)
 +\tfrac{1-\delta}{2}\log(1-\delta).
\tag{D22.23}
\]

Then

\[
D(\zeta_m\Vert\Omega_m)=d(\delta),\qquad
D_{max}(\zeta_m\Vert\Omega_m)=\log(1+\delta)<1,
\quad S(\zeta_m)=m-d(\delta).
\tag{D22.24}
\]

In module `i`, use only the actual physical lazy swap
`M_i=(id+Ad_(S_(4i-3,4i-2)))/2`, `i=1,...,m`. It kills the factor `X_i`. Therefore

\[
M_T\zeta_m=\Omega_m\qquad\text{for every nonempty }T\subseteq[m].
\tag{D22.25}
\]

Let the exact score-loss set function be

\[
F(T)=t(\zeta_m)-t(M_T\zeta_m),\qquad F(\varnothing)=0.
\tag{D22.26}
\]

All nonempty values equal

\[
c_{m,p}:=t(\zeta_m)-m t(\omega).
\tag{D22.27}
\]

### The actual noisy amplitude stays bounded away from zero

Put `sigma=K omega`, `A=K(X_L/2)`, `epsilon=Kc omega` and

\[
q_X(p)=\operatorname{Tr}A\sigma^{-1}A.
\tag{D22.28}
\]

Both Bob and environment marginals of `zeta_m` are the corresponding
canonical one-module outputs, because all proper input marginals are flat.
Consequently the cross-entropy terms against the product comparison states
cancel **exactly**, giving

\[
c_{m,p}=d(\delta)+2D_E-2D_B,
\tag{D22.29}
\]

where `D_B=D(K^tensor m zeta_m || sigma^tensor m)` and
`D_E=D((Kc)^tensor m zeta_m || epsilon^tensor m)`. No complement coordinate
has been measured or omitted. By data processing, `0<=D_E<=d(delta)`.

Linearity gives the real Bob output

\[
K^{\otimes m}\zeta_m=\sigma^{\otimes m}+\delta A^{\otimes m},
\qquad
\chi_B^2=\delta^2 q_X(p)^m.
\tag{D22.30}
\]

For clarity, the noncommuting inequality used here has an elementary proof.
For spectral decompositions `rho=sum_i r_i|i><i|`,
`sigma=sum_j s_j|j><j|`, Jensen's inequality with probabilities
`r_i |<i|j>|^2` gives

\[
D(\rho\Vert\sigma)
\le\log\sum_{ij}r_i|\langle i|j\rangle|^2\frac{r_i}{s_j}
=\log\operatorname{Tr}\rho^2\sigma^{-1}.
\tag{D22.31}
\]

Thus

\[
D_B\le\log(1+\delta^2q_X(p)^m),
\qquad
c_{m,p}\ge d(\delta)-2\log(1+\delta^2q_X(p)^m).
\tag{D22.32}
\]

An independent exact finite calculation in the verifier yields

\[
q_X(1/8)=335089375/469635732<3/4.
\tag{D22.33}
\]

This is checked by exact spectral inversion of the rational matrix (D22.2),
not only by importing the earlier symbolic Gram formula. For larger `p`, the
same receiver postprocessing sends both `sigma` and `A` to their new values.
The RLD quadratic form contracts under CPTP maps, so

\[
q_X(p)\le q_X(1/8)<3/4,\qquad p\ge1/8.
\tag{D22.34}
\]

One direct proof of this contraction is to apply `Phi tensor id_2` to the
positive block matrix `[sigma,A;A^dag,A^dag sigma^-1 A]`, take its Schur
complement and trace the lower-right inequality. The same argument works with
supported inverses and arbitrary untouched memory.

Since `(3/4)^8=6561/65536<1/8`, for `m>=8` we have

\[
2\log(1+\delta^2q_X^m)
\le\frac{2\delta^2q_X^m}{\ln2}
<\frac{\delta^2}{4\ln2}\le\frac{d(\delta)}2.
\tag{D22.35}
\]

The last inequality follows by integrating
`d''(delta)=1/[(1-delta^2)ln2]>=1/ln2`, with `d(0)=d'(0)=0`.
Therefore the complete actual noisy score obeys

\[
\boxed{1/16<c_{m,p}\le3d(1/2)<3,
\quad m\ge8,\quad1/8\le p<1/4.}
\tag{D22.36}
\]

For an arbitrary compact interval with `p_->0`, the weaker all-replacement
bound `q_X(p)<=1-(4p_-/3)^4` supplies a computable onset
`m>=ceil[3/(4p_-/3)^4]`. Thus the effect does not rely on the particular
lower endpoint `1/8`; that endpoint makes the finite onset short.

### The full discrete expansion has exponentially large absolute mass

Define the unique subset-Mobius coefficients of the actual set function

\[
c_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}F(U).
\tag{D22.37}
\]

For `T nonempty`, use (D22.25)–(D22.27) and the binomial identity to obtain

\[
c_T=(-1)^{|T|+1}c_{m,p}.
\tag{D22.38}
\]

It follows that

\[
\boxed{
\sum_{\varnothing\ne T\subseteq[m]}c_T=c_{m,p},
\qquad
\sum_{\varnothing\ne T\subseteq[m]}|c_T|
=(2^m-1)c_{m,p}>(2^m-1)/16.
}
\tag{D22.39}
\]

Every history support graph still consists of disjoint pairs, all proper
module marginals of the input are canonical, and the entire root relative
entropy is the constant `d(1/2)`. Thus no bound polynomial in `m` times that
root divergence can control the absolute mass in (D22.39).

This is an exact actual-channel test of a **specified discrete, unweighted
subset expansion**. It does not prove divergence of every quantum diagram
expansion, does not assign these subsets their true Poisson-shuffle weights,
and does not preclude a convergent physically weighted/grouped expansion.
The cancellation can in fact be performed exactly by retaining the one
initial parity tensor. It is evidence for the need to resum that boundary
correlation, not a no-go theorem for DHM-style partial expansion.

## D22.4. The absolute-expansion obstruction persists with logarithmic global score deficit

Pad the parity state beside an exact core optimizer:

\[
\widehat\rho_N=\alpha_{N-4m}\otimes\zeta_m\in A_N.
\tag{D22.40}
\]

For every channel and input `t=S(A)-2I(R:E)>=-3S(A)`. Since the parity
module input space has dimension `2^m`, `t(zeta_m)>=-3m`. Using the same
constant-cost reduction as (D22.13),

\[
0\le a_N-t(\widehat\rho_N)\le67m.
\tag{D22.41}
\]

The lazy swaps act only on the parity gadget, so the complete global score
set function has the same coefficients (D22.38). Choose, for any fixed `c>0`,

\[
m=\lceil c\log_2N\rceil,
\]

for all sufficiently large even `N` that `m>=8` and `4m<=N-2`. Then

\[
\boxed{
a_N-t(\widehat\rho_N)\le67\lceil c\log_2N\rceil,
\qquad
\sum_T|c_T|>\frac{N^c-1}{16}.
}
\tag{D22.42}
\]

The gadget rank is at least `N^c`. In particular `c=1` rules out charging this
raw absolute sum by `C*(deficit+logN)` uniformly in `N`: the absolute mass is
at least `(N-1)/16`, whereas the specified deficit is at most `67ceil(logN)`.

Again, this does not refute an estimate of the **signed**, correctly weighted
uniform-Poisson process, or a theorem that chooses a compatible exact
optimizer. It isolates a precise way in which estimating terms before
resumming an initial cumulant can lose the desired sublinear budget.

## D22.5. Independent audit of two imported claims

### The pure-state trap is inherited, not a new Round22 result

The proposed argument with pure `psi`, an orthogonal mixing direction and
`K psi >= (2p/3)^N I` is valid. Its stronger spectral-neighborhood version
already appears in `research_round18/root/PURE_STATE_LOCAL_PLATEAU.md` and
its earlier rank-expansion form in `research_round13/audit/PROOFS.md`.

For any mixed input choose its top eigenvector and write
`tau=(1-epsilon)psi+epsilon sigma`, `psi sigma=0`. Entropy concavity and
`B_psi>=mu I` give

\[
t_K(\tau)\le2\epsilon\log(1/\mu)-h_2(\epsilon)-\epsilon S(\sigma),
\quad\mu=(2p/3)^N.
\tag{D22.43}
\]

Thus `0<1-lambda_max(tau)<mu^2` implies a negative score. This already
establishes a full neighborhood of each pure input: if its trace distance
from a pure `psi0` is below `mu^2`, then
`1-lambda_max(tau)<=1-<psi0|tau|psi0><mu^2`. Nearby other pure inputs have
equal score zero, so this is a non-strict pure-state plateau, not an isolated
strict maximum. The radius is exponentially small. It is neither new nor a
capacity converse and should not be reported as Round22 progress.

### Current primary BP-channel paper: conjecture versus theorem

In Kato–Kuwahara `arXiv:2504.02235v2`, Theorems1–3 establish recovery/CMI
results under quasi-local BP-channel, rapid-mixing or clustering assumptions
for Gibbs states. These hypotheses are unproved for our optimizing inputs.
The general nonabsolute-convergence assertion is explicitly **Conjecture3**;
SectionVII supplies the BCH mechanism and numerical evidence, not its full
proof. D22.39 instead proves an obstruction for its specified actual-channel
discrete expansion, with the narrower scope stated above.

## Outstanding target

The actual effective `T_G(n,p)` upper bound remains open. The new audit
forces a useful next representation to retain or resum initial high-order
correlations, to keep signed terms together, and to account for true history
weights and lawful external reoptimization. It does not rule out such a
representation.

## D22.6. A linear two-layer kernel on the actual uniform Poisson process

The preceding selected lazy-swap ensembles have an explicitly stated
weighting limitation. This result uses the **actual uniform-transposition
Poisson shuffle itself**, with no selected-history conditioning.

Let `n>=4` be even, `rho=|psi><psi|` any pure legal input, and

\[
P_t=e^{t(T_n-id)},\qquad
T_n=\binom n2^{-1}\sum_e Ad_{S_e}.
\tag{D22.44}
\]

On each output `X=A,B,E`, actual covariance supplies the corresponding
`T_X,P_t^X`. Let `rho_X=K_X rho`, `Q_X=I-supp rho_X`, and set

\[
a_X=\operatorname{Tr}Q_X T_X(\rho_X)\ge0.
\tag{D22.45}
\]

For this section only, `Q_X` denotes a kernel projector, not a CMI.
Hermitian analytic perturbation of the positive path
`P_t^X rho_X=rho_X+t(T_X rho_X-rho_X)+O(t^2)` gives

\[
S(P_t^X\rho_X)=S(\rho_X)+a_X t\log_2(1/t)+b_Xt+o(t).
\tag{D22.46}
\]

For completeness, initially positive eigenvalues have ordinary analytic
entropy derivatives. Eigenvalues initially zero and with first-order slopes
`c_i>0` contribute `c_i t log2(1/t)-c_i t log2 c_i+o(t)`;
zero-slope eigenvalues contribute `O(t^2 log(1/t))=o(t)`. Their slope sum is
the trace in (D22.45). This is a fixed finite-length asymptotic; no growing-
`n` remainder or uniform analyticity radius is assumed.

At every positive physical noise, Bob is faithful by the actual
all-replacement branch, hence `a_B=0`. Since `t(rho)=0`,

\[
t_K(P_t\rho)=-(a_A+2a_E)t\log_2(1/t)+b t+o(t).
\tag{D22.47}
\]

Define the true two-layer mixed difference

\[
\Gamma_{\rm sh}(t;\rho)
=t_K(P_tP_t\rho)-2t_K(P_t\rho)+t_K(\rho).
\tag{D22.48}
\]

The exact semigroup property `P_tP_t=P_(2t)` and cancellation of the linear
`b` term give

\[
\boxed{\lim_{t\downarrow0}\Gamma_{\rm sh}(t;\rho)/t
=2a_A+4a_E.}
\tag{D22.49}
\]

### A lower bound from the true complete bath

Put `c_n=(4p/3)^n`. For any pure `phi` orthogonal to `psi`, the actual
channel restricted to their two-dimensional span has Choi matrix

\[
J_{K|\operatorname{span}\{\psi,\phi\}}
\succeq c_n I_B\otimes I_2/2^n.
\tag{D22.50}
\]

It has a `2*2^n`-dimensional minimal complementary support. The complementary
outputs `epsilon_psi,epsilon_phi` sum to a matrix bounded below by
`c_n I/2^n`: use the standard invertible Kraus-vectorization matrix, whose
two Gram matrices are the Choi matrix and `Kc(I_2)`. The pure output
`epsilon_psi` has rank `2^n`, because the actual Bob output is faithful.
Its kernel inside this common support has rank `2^n`. Consequently

\[
\operatorname{Tr}(I-\operatorname{supp}\epsilon_\psi)
\epsilon_\phi\ge c_n.
\tag{D22.51}
\]

Passing from the minimal complement of the restricted channel to the true
physical bath is an isometric embedding of its whole common support. It
preserves this trace and does not dephase or discard the bath.

In a Kraus representation the kernel projector of `epsilon_psi` annihilates
every Kraus image of `psi`. Thus kernel compression removes all cross terms
`Kc(|psi><phi|)` as well as the `psi` component. Spectrally resolve
`C_A=Q_A T_n(rho)Q_A` into positive multiples of orthogonal `phi` states and
apply (D22.51). Covariance then gives

\[
\boxed{a_E\ge c_n a_A.}
\tag{D22.52}
\]

### Explicit four-spin coefficient, including exact optimizing inputs

On the basis (D22.1), the six swaps form two copies of three trine reflections
in the real logical Bloch plane. Up to relabeling their axes are
`(0,0,-1)`, `(sqrt3/2,0,1/2)`, `(-sqrt3/2,0,1/2)`.
For a pure state with Bloch vector `(r_x,r_y,r_z)`, therefore

\[
T_4(\rho)=\tfrac12(I-r_yY),\qquad
a_A=1-\operatorname{Tr}\rho T_4(\rho)
=\frac{1+r_y^2}{2}\ge\frac12.
\tag{D22.53}
\]

Combining (D22.49),(D22.52),(D22.53),

\[
\boxed{
\lim_{t\downarrow0}\frac{\Gamma_{\rm sh}(t;\rho)}t
\ge1+2(4p/3)^4>1,
\qquad n=4,\ p>0.
}
\tag{D22.54}
\]

The older erasure-comparison proof establishes `a4=0` on
`p in [63/256,1/4)`. Every pure input here is therefore an exact local global
optimizer on that whole interval. Thus even at an exact optimizer, the
**actual uniformly weighted Poisson two-layer kernel** need not be `O(t^2)`.
The reason is support creation in the input and true bath, not a rare
selected graph or omitted environment information.

### A conservative all-length version from the inherited complete MLSI

The independently audited C21 entropy decay rate is `1/(n-1)`. Expanding
relative entropy at the faithful canonical state `omega_n=I/d_n` gives
`||P_t X||_2^2<=exp[-t/(n-1)]||X||_2^2` for trace-zero Hermitian `X`.
Differentiation yields the safe Poincare estimate

\[
\langle X,(I-T_n)X\rangle\ge
\frac{\|X\|_2^2}{2(n-1)}.
\tag{D22.55}
\]

Set `X=rho-omega_n`. Since `T_n omega_n=omega_n`,

\[
a_A=\langle\rho-\omega_n,(I-T_n)(\rho-\omega_n)\rangle
\ge\frac{1-1/d_n}{2(n-1)}.
\tag{D22.56}
\]

Therefore

\[
\boxed{
\lim_{t\downarrow0}\frac{\Gamma_{\rm sh}(t;\rho)}t
\ge\frac{1+2(4p/3)^n}{n-1}(1-1/d_n)>0,
\quad n\ge4.
}
\tag{D22.57}
\]

The conservative normalization follows directly from the inherited MLSI; no
unproved sharper singlet-adjoint spectral-gap claim is used.

### Exact flag interpretation and limits

The Poisson random-transposition law is central on the physical permutation
group. Thus its channel commutes with every `Ad_(U_g)`. In the two independent
layer flag experiment, conditioning either layer leaves a unitary conjugate
of `P_t^X rho_X` after the other has been averaged. Consequently

\[
I(H_1:H_2\mid X)
=2S(P_t^X\rho_X)-S(P_{2t}^X\rho_X)-S(\rho_X).
\tag{D22.58}
\]

Substitution gives the same complete signed-CMI kernel as the finite-swap
identity. Centrality is important: arbitrary noncommuting layer laws would
not permit this symmetric two-entropy formula.

At exactly zero noise `B=A` and the bath is trivial; the analogous coefficient
is `-2a_A`, with the opposite sign. There is no contradiction: Bob's initial
support changes at `p=0`, and the small-time expansion is not uniform in
noise approaching zero. This is one reason to keep support births explicit.

The theorem invalidates naive quadratic rare-event counting. It does not
bound `G_n`, since a large-block joint-versus-external-local subtraction can
still cancel these first-order births. B22's support-birth resummation is a
positive way of accounting for this mechanism, not ruled out by the example.
