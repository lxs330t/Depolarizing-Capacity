# Exact finite-spin calculation and first-order correction

This note distinguishes the exact channel dictionary, the integer-interval
certificate, and an asymptotic expansion whose coefficient has been evaluated
numerically. The finite-spin run completed successfully, proving
Q(D_{1/5})>2e-12 with M=1000. Its photon-truncated coherent-information
interval is [2.6797820273569414e-9,4.636280242812087e-9] bits; the exact
lower endpoint appears in `finite_spin_certificate.json`.

## Exact multipole dictionary

Let \(u_{M,k,d}(r)\) be the real coefficient of the HS-normalized irreducible
tensor operator with correlation order k and coherence diagonal d on
\(|r\rangle\langle r-d|\). Choose its boundary coefficient positive. Then

\[
b_{M,k}=\frac{M!(M+1)!}{(M-k)!(M+k+1)!},\qquad
u_{M,k,d}(d)^2=
\frac{2k+1}{M+1}b_{M,k}
\frac{(k+d)!}{(k-d)!}\frac{(M-d)!}{M!d!}.
\]

The first identity for d=0 is uniform-grid Hahn-polynomial normalization;
successive commutators with J_- give the d>0 boundary factors. The adjoint
SU(2) Casimir is tridiagonal on each coherence diagonal, with eigenvalue
\(k(k+1)\), diagonal

\[
D_r=M+2Mr-Md-2r^2+2rd,
\]

and off-diagonal

\[
-g_r=-\sqrt{(M-r)(r+1)(M-r+d)(r-d+1)}.
\]

Consequently

\[
g_r u(r+1)=[D_r-k(k+1)]u(r)-g_{r-1}u(r-1).
\]

For the conditional channel in spin sector N, the exact transfer is

\[
t_{M,N,k}=
\frac{\sum_{s=k}^N\pi_s b_{s,k}}{\sqrt{b_{M,k}b_{N,k}}},
\qquad
\Phi_{M\to N}(U_{M,k,d})=
\sqrt{\frac{M+1}{N+1}}t_{M,N,k}U_{N,k,d}.
\]

At eta=11/15, \(\theta=2\eta/(1+\eta)=11/13\), and

\[
\pi_s=\frac{\binom{N+1}{s+1}11^{s+1}2^{N-s}}
{13^{N+1}-2^{N+1}}.
\]

All coefficients are nonnegative before choosing multipole phases. A useful
rigorous tail fact is that t_{M,N,k} decreases in k. For a fixed s,

\[
\frac{b_{s,k+1}/\sqrt{b_{M,k+1}b_{N,k+1}}}
{b_{s,k}/\sqrt{b_{M,k}b_{N,k}}}
=\frac{f_k(s)}{\sqrt{f_k(M)f_k(N)}}\le1,
\quad f_k(x)=\frac{x-k}{x+k+2},
\]

because s<=N<=M and f_k is increasing; terms vanish after k>s. Thus removing
orders k>L has induced HS norm at most
\(\sqrt{(M+1)/(N+1)}t_{M,N,L+1}\), including when the identity channel acts
on an arbitrary reference. Applying this to a pure input purification,
whose HS norm is one, bounds every omitted matrix entry by the same number.

## Integer interval verification

`certify_finite_spin.py` bounds every square root and recurrence on a binary
grid R=2^400. Each approximate basis coefficient has an integer center I and
an integer error radius e, meaning |u-I/R|<=e/R. The exact basis satisfies
|u|<=1 by HS normalization. If \(\bar g=\lfloor Rg\rfloor\), an accepted
uniform recurrence radius is

\[
e_{r+1}=\left\lceil
\frac{\max_k|D_r-k(k+1)|R e_r+\bar g_{r-1}e_{r-1}+2R+\bar g_r}
{\bar g_r}\right\rceil.
\]

The 2R term covers the two square-root coefficient errors, each multiplied
by an exact coefficient of magnitude at most one; the final bar-g term
covers fixed-point flooring. No forward-stability assumption is made.

The pi_s probabilities and b_{s,k} products are also bounded by integer
floor/ceiling operations, and the full sum over s is retained. The k>400
tail uses the preceding monotonicity bound. Input-state multipole coefficients
and their interval radii are propagated through the exact transfer. The
output interval matrices are checked by the same Gram, polar, residual,
Weyl, and rational-log procedures used in the completed bosonic certificate.
Approximate eigenvector hints are first QR-orthogonalized; their exact
dyadic Gram and residual are still independently verified afterward.

Spin-sector probabilities p_N are exact rationals and are checked to sum to
one. Each sector below 1e-13 probability is omitted, with their total mass
2.3875034220578836e-13 strictly below 1e-12. Since the input purification has dimension two,
coherent information is between -1 and 1, so this omission costs at most
the excluded mass. The photon cutoff is a CPTP map. Hence an accepted lower
endpoint is a lower bound on the full depolarizing coherent information;
the displayed upper endpoint only describes the photon-truncated channel.

Independent reproduction (four local processes, no trusted checkpoints):

```bash
OPENBLAS_NUM_THREADS=1 python research_round/certify_finite_spin.py --jobs 4
```

This command does not trust cached sector outputs. `--resume` is only a
convenience for continuing the same locally checked run, not independent
verification of arbitrary checkpoint files.

## First-order finite-population correction

Write q=N/M in this section (q is a spin ratio here, not total Pauli noise),
and t=s/N. Let

\[
\mathcal K(t,q)=\mathcal A_{1/t}\circ\mathcal L_{qt},\qquad
F(q)=I_c(\omega,\mathcal T_D\circ\mathcal K(\theta,q)).
\]

The following expansions are for fixed input and output cutoffs, with q,t
in compact subsets of (0,1). The loss probability for l photons from n has
relative first-order correction

\[
a_{n,l}(x)=\frac12\left[
n(n-1)-\frac{l(l-1)}{1-x}
-\frac{(n-l)(n-l-1)}x\right],\quad x=qt,
\]

meaning P_loss=Binomial(n,x)[1+a/M+O(M^-2)]. The finite cloner probability
for adding h photons to k has relative correction

\[
c_{k,h}(t)=\frac1t-1+\frac12\left[
(k+h)(k+h-1)-\frac{k(k-1)}t-\frac{h(h-1)}{1-t}\right],
\]

meaning P_clone=NegativeBinomial(t)[1+c/N+O(N^-2)]. Off-diagonal channel
coefficients take the arithmetic mean of the two corresponding relative
probability corrections, because they are square roots of products.

Let H_loss and H_clone denote the resulting linear channel corrections.
Since \(s+1\sim\operatorname{Bin}(N+1,\theta)\) conditioned to be nonzero,

\[
\Phi_{M\to N}=\mathcal K(\theta,q)+\frac{H_q}{M}+O(M^{-2}),
\]

with

\[
H_q=H_{\rm loss}(q,\theta)+\frac1q\left[
H_{\rm clone}(\theta)+(\theta-1)\partial_t\mathcal K(\theta,q)
+\frac{\theta(1-\theta)}2\partial_t^2\mathcal K(\theta,q)\right].
\]

The spin-sector measure is a smooth size tilt of a binomial distribution.
Its leading centered moments are

\[
\mathbb E\left[\frac NM-\eta\right]
=\frac{1-\eta}{\eta M}+O(M^{-2}),\qquad
\operatorname{Var}\left(\frac NM\right)
=\frac{1-\eta^2}{M}+O(M^{-2}).
\]

For example, the tilt is
\(p_N=\Pr[J=(M-N)/2]\,(a/\eta)(N+1)/(M-J+1)
[1-(b/a)^{N+1}]\), with a=(1+eta)/2 and b=(1-eta)/2.
Expanding the leading factor
\((1+\eta)q/[\eta(1+q)]\) gives the displayed mean shift.

If the limiting finite-output B and RB matrices are strictly positive,
entropy is analytic in this neighborhood. Therefore a fixed-state expansion
has the form

\[
I_{c,M}^{\rm cut}=F(\eta)+\frac{A}{M}+O(M^{-2}),
\quad
A=\mathfrak D I_c[H_\eta]
+\frac{1-\eta}{\eta}F'(\eta)
+\frac{1-\eta^2}{2}F''(\eta).
\]

For the present witness, strict positivity has a direct Kraus-span argument.
Logical zero has highest occupied Fock number 90, and logical one has highest
number 88. Loss l=90 annihilates logical one and leaves only vacuum in
logical zero; subsequent amplifier h=0,...,D-1 spans the full logical-zero
output subspace. Loss l=88 and the same amplifier shifts then span logical
one after subtracting vectors from the first subspace. Thus the kept RB
matrix is positive definite. The two reference flag probabilities are also
strictly positive because the amplifier has an unbounded positive tail.

For fixed cutoffs, a proof of the O(M^-2) remainder uses only finitely many
kept Kraus indices l<=K,h<D, uniform falling-factorial Taylor remainders on
the typical q,t window, exponentially small atypical mass, and the third
and fourth binomial moments. Effective remainder constants have not been
computed here, so this expansion is not used to certify a specific M.

`spin_first_order.py` differentiates the bosonic Kraus kernel analytically
and evaluates the entropy Frechet derivatives numerically. It finds

\[
F'(\eta)\simeq1.87671566\times10^{-5},\qquad
F''(\eta)\simeq6.26081824\times10^{-6},\qquad
\mathfrak D I_c[H_\eta]\simeq-2.00403077\times10^{-5},
\]

and hence A about -1.17689425e-5. This independently predicts the observed
finite-M correction. In this fixed family the rate is approximately
\(F(\eta)/M-c/M^2\), c=-A>0, and its optimum is near
\(M=2c/F(\eta)\simeq1476\). The predicted maximal rate is about 5.4e-12,
consistent with the direct M=1500 numerical value 5.33844e-12.

This is a result about a specific coding family. It supplies no all-input,
all-block converse and cannot determine the tight capacity by itself.
