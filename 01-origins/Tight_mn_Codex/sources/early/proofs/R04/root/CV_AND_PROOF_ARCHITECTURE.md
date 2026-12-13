# What the representation and CV picture now says

The distinction that matters for the original tight-rate problem is
between a controlled carrier limit and control of extensive logical
information. This note separates proven statements from research
directions. All rates refer to one-way Alice-to-Bob distillation and the
equivalent unassisted capacity of \(\mathcal D_{1/5}\).

## 1. The September 30 paper: the exact scope relevant here

Ahmed et al., *A depolarizing choir sings in Gaussian harmony*,
arXiv:2609.39747v2, Theorems 5--6, prove a fixed-excitation-cutoff
Gaussian-channel approximation for the symmetric-subspace construction
and convergence of its coherent information. The paper uses that bridge
to obtain a positive-capacity noise-threshold lower bound. Source:
https://arxiv.org/html/2609.39747v2 .

An elementary dimension check explains why a tight positive physical
rate requires more structure. A state in one symmetric \(M\)-qubit
space has

\[
 I_c\le S(\rho)\le\log_2(M+1),\qquad
 {I_c\over M}\le {\log_2(M+1)\over M}\longrightarrow0.
\tag{1}
\]

With a fixed excitation cutoff \(K\), replace the entropy bound by
\(\log_2(K+1)\). This does not invalidate the paper's threshold
argument: a sufficiently large but fixed inner block with positive
coherent information gives a strictly positive rate after outer coding.
It shows why sending the physical block size to infinity inside a
single symmetric carrier does not by itself identify the largest
positive extensive rate.

Our capacity-preserving singlet reduction retains an exponential
multiplicity algebra. The improved normal form controls its discarded
carrier cost by \(O_\lambda(\sqrt{n\log n}+\log^2 n)\); it does not
replace that algebra by a single bosonic mode.

## 2. An exact rank measure has a radial Gaussian limit

For the balanced cut of a global \(2n\)-qubit singlet, define

\[
 \mu_n(j)={m_{n,j}^2\over\operatorname{Cat}_n},\quad
 m_{n,j}={2j+1\over n/2+j+1}\binom n{n/2-j},
 \quad n\text{ even}.
\tag{2}
\]

This is an exact probability distribution, by the fusion dimension
identity. It equals the spin distribution averaged over physical
permutations of *every* singlet input. It need not be the distribution
of that input at a fixed cut, nor at the cut selected to control one
particular tail.

Stirling's formula, for \(j/\sqrt n\to x>0\), gives

\[
 \sqrt n\,\mu_n(j)\longrightarrow
 f(x)={32\over\sqrt\pi}x^2e^{-4x^2},\qquad x\ge0.
\tag{3}
\]

Indeed
\(\binom n{n/2-j}\sim2^n\sqrt{2/(\pi n)}e^{-2x^2}\),
\(m_{n,j}\sim2^n(4\sqrt2/\sqrt\pi)x e^{-2x^2}/n\), and
\(\operatorname{Cat}_n\sim4^n/(\sqrt\pi n^{3/2})\).
These Stirling estimates are uniform on compact subintervals of
\(0<x<\infty\). The limiting density integrates to one. Tightness follows from the exact
second moment

\[
 \sum_j\mu_n(j)j(j+1)={3n^2\over4(2n-1)}.
\tag{4}
\]

Thus (3) also describes weak convergence of \(j/\sqrt n\) to this
radial Gaussian (Maxwell) law. It is a classical statement about the
rank measure; no uniform quantum-channel Gaussian approximation is
claimed here. In the full proof we use exact dimension tails, not (3).

This makes the carrier/logical distinction concrete: the visible spin
coordinate has a Gaussian scale, while each conditional multiplicity
space still has exponentially many dimensions. A Gaussian description
of the coordinate cannot determine the entropy of its arbitrary
conditional logical operator.

## 3. The key counterfactual: a known-capacity channel

For the qubit erasure channel with probability \(p=1/4\), the ordinary
optimized coherent information is exactly \(n/2\), hence already
additive. For the different fixed-penalty objective
\(A_{n,2}=\max[2I_c-S]\), this round proves

\[
 A_{n,2}={n\over2}-\sqrt{\frac{3n}{2\pi}}+o(\sqrt n)
\tag{5}
\]

over all physical inputs. The singlet version has the same first-order
limit and at least a square-root deficit; its exact second-order
coefficient is not asserted.

The finite-block penalty has forced a fluctuation cost even though the
channel's original capacity formula has no regularization problem.
Therefore capacity-equivalence of \(T_\lambda\) does not mean it has
faster finite-block convergence. A logarithmic dyadic theorem for every
covariant qubit channel is false. The fixed depolarizing channel's
logarithmic theorem remains open, but it is an additional hypothesis,
not a consequence of its representation structure.

If \(\lambda_n\downarrow1\), the elementary bound \(\delta_n\le2n\)
gives, for either full or singlet optimization,

\[
 0\le\max I_c-\max T_{\lambda_n}\le2n(\lambda_n-1).
\tag{6}
\]

For example \(\lambda_n=1+1/n\) changes the finite maximum by at most
two bits. This removes the artificial fixed-penalty convergence burden,
but simply returns to the original coherent-information optimization.
It is not a new upper bound.

## 4. One concrete next proof target

The function--representation--operator chain now has an explicit final
operator inequality. For the exact singlet kernels, the relevant
two-block quantity is not raw input mutual information. It is

\[
 \lambda[I(E:F)-I(B:D)]+(\lambda-1)I(A:C)
 -[a_m-T_\lambda(\tau_A)]-[a_m-T_\lambda(\tau_C)].
\tag{7}
\]

The scalar labels can be truncated or selected with the certified costs
proved this round. The remaining task is an all-input upper bound
\(G\sqrt{m\log(m+1)}\) on (7), or a different explicitly summable
scale. The conditional finite-window converse proves exactly how such
a bound would turn finite operator certificates into a capacity upper
interval, without a missing length-regularity step.

The proposed bound is still unproved. A useful next experiment must
optimize (7), including the marginal suboptimalities, on \(K_6\),
\(K_8\), or larger certified kernels. A raw correlation counterexample
or a numerical maximum without a true finite upper certificate cannot
settle it. A CV approach would have to represent these conditional
multiplicity operators and control the entropy error in (7); a Gaussian
limit of the spin label alone leaves the decisive term untouched.
