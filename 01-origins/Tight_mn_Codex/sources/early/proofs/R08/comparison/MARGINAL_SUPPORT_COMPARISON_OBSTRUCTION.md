# A high-rank obstruction to the marginal-support local comparator

Date: 2026-10-19. **Proved:** the natural rule “take the support
projection of each marginal, or a pure zero-score fallback” cannot
prove an `o(n)` local comparison for the actual channel or its central
Pauli shell. The proof is conditional only on an explicitly supplied
positive-score flat seed. Such a seed exists by the inherited positive
capacity/flat-normal-form result; a quantitative threshold can be
computed from any one certified seed.

This is a limitation of one concrete local-code construction, **not**
a counterexample to H and not a new capacity lower endpoint.

All logarithms are base two. Write `d_n=dim M_(n,0)` for even `n` and
`pi_n=I_(M_(n,0))/d_n`. Define the candidate comparator

\[
Q_A(P)=\operatorname{supp}(\operatorname{Tr}_C P),\quad
Q_C(P)=\operatorname{supp}(\operatorname{Tr}_A P),
\]

and permit it the additional pure-state zero-score fallback, so its
total proposed local budget is

\[
\mathcal B_{\rm supp}(P,K)
=\max\{0,T_2(\pi_{Q_A(P)},K)\}
+\max\{0,T_2(\pi_{Q_C(P)},K)\}.
\tag{1}
\]

## 1. Full local singlet maximally mixed states have negative extensive score

First work in the whole `n`-qubit physical space, allowing any input
`rho`. For the exactly-weight-`k` channel, the complementary output
of `I/2^n` is `I_m/m`, `m=binom(n,k)3^k`: distinct Pauli words are
Hilbert–Schmidt orthogonal. The Bob output is `I/2^n`. Put

\[
D_A=n-S(\rho),\quad D_B=n-S(B),\quad D_E=\log m-S(E).
\]

Data processing to the complement gives `D_E<=D_A`, and `D_B>=0`.
Substitution into the score yields

\[
\begin{aligned}
T_2(\rho,\mathcal E_{n,k})
&=2n-2\log m-S(\rho)-2D_B+2D_E\\
&\le4n-2\log m-3S(\rho).
\end{aligned}
\tag{2}
\]

All support issues are harmless: `rho<=2^n(I/2^n)` implies every
output is supported on the appropriate reference output support.

Let `k0=floor(n/5+1/2)` and

\[
h_P=H(4/5,1/15,1/15,1/15)
=\log5-\frac85+\frac15\log3>1.
\tag{3}
\]

The strict inequality is certified by `3*5^5=9375>8192=2^13`.
The binomial mode is `floor((n+1)/5)`. Except when `n=5t+3`, it
equals `k0`. In that exceptional case,

\[
\frac{p_{k_0}}{p_{k_0-1}}=\frac{4t+3}{4t+4}\ge\frac34.
\]

The largest of `n+1` binomial probabilities is at least `1/(n+1)`;
therefore `p_(k0)>=3/[4(n+1)]`. As

\[
\log m_{n,k_0}
=\log p_{k_0}+n\log5-2n+k_0\log12,
\]

and `|k0-n/5|<=1/2`,

\[
\log m_{n,k_0}\ge nh_P-\log(n+1)-3.
\tag{4}
\]

The central binomial coefficient is the largest, so

\[
d_n=\frac1{n/2+1}\binom n{n/2}
\ge\frac{2^n}{(n+1)^2},\quad
S(\pi_n)\ge n-2\log(n+1).
\tag{5}
\]

Equations (2), (4), (5), and `h_P>1` give

\[
T_2(\pi_n,K_{n,k_0})
\le-n+8\log(n+1)+6\le-\frac n3\quad(n\ge128).
\tag{6}
\]

For the last inequality, `log(n+1)/n` and `1/n` decrease, and at
`n=128` use `log129<8` to obtain
`[8log129+6]/128<70/128<2/3`.

For the actual canonical channel, its complementary reference is the
full diagonal Pauli distribution of entropy `nh_P`. The same DPI
calculation gives

\[
T_2(\rho,K_n)\le n(4-2h_P)-3S(\rho),
\]
\[
T_2(\pi_n,K_n)\le-n+6\log(n+1)\le-\frac n2\quad(n\ge128).
\tag{7}
\]

The all-input bound in (7) was already established in Round 7. It is
reproduced here only to make the comparator obstruction self-contained.

## 2. Positive high-rank codes from any positive flat seed

Suppose a certified even-length complete-singlet flat code `Q0` at
length `n0` has actual canonical score

\[
t_0=T_2(\pi_{Q_0},K_{n_0})>0,\quad r_0=t_0/n_0>0.
\tag{8}
\]

For `n=t n0`, embed the product subspace `Q_n=Q0^tensor t` in the
**complete** singlet space `M_(n,0)`. Canonical product-channel
additivity at this specific product input gives exactly

\[
T_2(\pi_{Q_n},K_n)=tt_0=r_0n.
\tag{9}
\]

No additivity of the optimized channel objective is assumed. The
sharp transport theorem gives

\[
T_2(\pi_{Q_n},K_{n,k_0})\ge r_0n-24\sqrt n.
\tag{10}
\]

Thus if `n>= (48/r0)^2`, the central-shell local code score is at
least `r0n/2`. Form the joint product projector `P_n=Q_n tensor Q_n`.
Its central-shell joint score is at least `r0n`, and its canonical
score is `2r0n`. Its rank is exponential: `log rank Q0>=t0`, since
`T2<=S`, so

\[
\log\operatorname{rank}P_n
=2t\log\operatorname{rank}Q_0\ge2r_0n.
\tag{11}
\]

The seed condition (8) follows existentially from the inherited
`b_n/n->R_*>0`. The present proof does not invent a numerical seed
or claim to have recomputed an old lower-bound code. When (8) is
supplied numerically with a rigorous positive lower certificate, the
thresholds in this section become explicit computable integers.

## 3. Arbitrarily small perturbations make both marginal supports full

Let `P` be any nonzero projector in `C^d tensor C^d`, and choose a
unit vector `v` in its range. Under the standard vector–matrix
identification, let `M_v` be its `d`-by-`d` coefficient matrix.
For the maximally entangled vector `Phi_d`,

\[
\det(M_v+zI/\sqrt d)
\]

is a nonzero degree-`d` polynomial in `z` (its leading coefficient is
`d^(-d/2)`). Consequently there are arbitrarily small nonzero `z`
such that the normalized vector `v_z` proportional to
`v+zPhi_d` has full Schmidt rank. Its two marginal states are then
positive definite.

After adjusting an irrelevant phase of `v_z`, there is a unitary
`U_z` tending to the identity with `U_zv=v_z`: take the real rotation
in `span{v,v_z}` and the identity on its orthogonal complement. Put

\[
P_z=U_zPU_z^\dagger.
\]

Since `P_z>=|v_z><v_z|`, both
`Tr_C(P_z)` and `Tr_A(P_z)` are positive definite. Thus

\[
\boxed{Q_A(P_z)=Q_C(P_z)=I_d}
\tag{12}
\]

for arbitrarily small unitary perturbations, while the rank of `P`
is unchanged. This is a concrete construction, not a genericity
assumption.

For the particular product projectors in Section 2 the construction
is even explicit with no polynomial-root selection: choose a product
unit vector `v=a tensor c` in `ran(Q_n tensor Q_n)`, complete the two
local bases starting at `a,c`, and use the unnormalized matrix
`diag(1+z,z,...,z)` (this reparametrizes the earlier normalized maximally entangled vector by a factor `sqrt(d)`). Its determinant is `(1+z)z^(d-1)>0` for every
`z>0`. Taking, for example, a rational `z=epsilon/(8d)` makes the
resulting normalized vector and the corresponding plane rotation
arbitrarily close to the original, while every marginal eigenvalue
is strictly positive.

## 4. The objective stays positive under the perturbation

Let `epsilon=(1/2)||pi_(Pz)-pi_P||_1`. It tends to zero and is at
most `||U_z-I||_infinity`. For a fixed joint actual or central-shell
channel, contractivity gives the same trace-distance bound on Bob
and the genuine environment. Their dimensions are at most `2^(2n)`
and `4^(2n)=2^(4n)`. The input entropy is unchanged because the
rank is unchanged. The Audenaert–Fannes inequality [Audenaert, arXiv:quant-ph/0610146](https://arxiv.org/pdf/quant-ph/0610146) gives

\[
\boxed{
|T_2(\pi_{P_z})-T_2(\pi_P)|
\le12n\epsilon+4h_2(\epsilon).
}
\tag{13}
\]

For instance choose `epsilon<=r0/48` and `n>=16/r0`; then the right
side is at most `r0n/2`, using `h2<=1` and `r0<=1`.
Starting with the code (11), for all sufficiently large multiples
of `n0` there are explicit arbitrarily small perturbations satisfying

\[
T_2(\pi_{P_z},K_{n,k_0}^{\otimes2})\ge r_0n/2>0,
\quad \mathcal B_{\rm supp}(P_z,K_{n,k_0})=0.
\tag{14}
\]

The second equality uses (6) and (12). Likewise the actual canonical
joint score stays positive linear while its support comparator is
zero by (7).

Any bound
`T2(joint)<=B_supp(P)+h(n)` valid for these codes must therefore have
`h(n)>=r0n/2` along that sequence. It cannot have `h(n)=o(n)`.

## 5. Interpretation for the next proof step

Marginal **support** forgets an arbitrarily small spectral component,
so it cannot determine useful local comparison subspaces. Pure-state
zero fallback fixes pure joint obstructions but does not fix this
high-rank positive-score family. Any promising comparator must keep
more of the actual marginal spectral/steering information, or use a
different code-space construction tied to the shared Gram geometry.

There remain other legal local codes with positive scores in this
example—the unperturbed product codes already supply them. Thus the
example does not violate the original optimized inequality and does
not certify any superadditivity of the capacity.

