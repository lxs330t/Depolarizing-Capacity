# Exact singlet output flags, rare low-order branches, and a classical Gaussian limit

All claims concern the complete spin-zero input, not a permutation-twirled
ansatz. The Gaussian limit below is for an input-independent classical flag.
It is not a diamond-norm approximation of the logical quantum channel.

## 1. Definitions and exact input independence

Let n=2k, \(N_\eta(X)=\eta X+(1-\eta)\operatorname{Tr}X\,I/2\),
0<=eta<1, and let V encode the full singlet multiplicity \(M_{n,0}\).
Collective SU(2) covariance implies, for every reference R,
\[
 (\mathrm{id}_R\otimes N_\eta^{\otimes n})(V\omega V^\dagger)
 =\bigoplus_{j=0}^k F_j(\omega)\otimes\frac{I_{2j+1}}{2j+1}.
                                                               \tag{1}
\]
Here the multiplicity output has dimension
\(d_{n,j}=\binom n{k-j}-\binom n{k-j-1}\).
The projector onto total output spin j commutes with all physical
permutations. By covariance its pulled-back input effect also commutes
with S_n. The input is the irreducible S_n module [k,k], so Schur's
lemma gives
\[
 F_j^*(I)=p_jI,\qquad \operatorname{Tr}F_j(\tau)=p_j.
                                                               \tag{2}
\]
No averaging of the optimizing input is performed. Strip/reappend the
fixed spin state in each branch to obtain a reversible receiver
postprocessing. Branch-normalized \(\Phi_j=F_j/p_j\) is CPTP.
The same spin factors occur in RB, so their entropies cancel exactly
in Ic. This remains valid for every input rank and reference.

## 2. A symmetric lazy walk gives all flags exactly

By (2) choose k product singlet pairs as input. A noisy pair is a Werner
state with singlet weight \(w_0=(1+3\eta^2)/4\) and weight
\(a=(1-\eta^2)/4\) on each of its three triplet vectors. Its SU(2)
character is \(w_0\chi_0+a\chi_1\). Define
\[
 b=w_0+a=(1+\eta^2)/2=1-2a.
\]
Writing the integer-spin characters as
\(\chi_j(z)=\sum_{m=-j}^jz^m\), the k-pair character is
\[
 (b+a z+a z^{-1})^k.
\]
Let \(S_k\) be the sum of k independent variables with probabilities
\(\Pr(+1)=\Pr(-1)=a,\Pr(0)=b\), and set \(c_{k,m}=\Pr(S_k=m)\).
Since every \(\chi_j\) contains each weight m with |m|<=j exactly once,
comparison of Fourier coefficients gives
\[
 \boxed{p_j=(2j+1)(c_{k,j}-c_{k,j+1}).}                      \tag{3}
\]
The difference is nonnegative because it is the physical spin weight
divided by 2j+1. It can also be proved by the spin-1 character
recursion. Thus all flags are rational when eta is rational.
For the frozen eta=11/15, a=26/225 and b=173/225.

The spin-1 fusion rule gives the independent recurrence
\[
 (w_0\chi_0+a\chi_1)\chi_j=
 \begin{cases}w_0\chi_0+a\chi_1,&j=0,\\
 a\chi_{j-1}+(w_0+a)\chi_j+a\chi_{j+1},&j\ge1,
 \end{cases}
\]
which supplies a standard-library exact verifier independent of (3).

## 3. Low correlation-order branches have exponentially small total weight

The fusion workstream proves that the output branch j=k-r depends only
on input reduced marginals on at most 2r physical sites. For fixed r,
these are polynomially many low-order operator data. What fraction of
the actual noisy output do these branches carry?

For 0<=r<k, positivity and (3) yield
\[
 \begin{aligned}
 P_{k,r}&:=\sum_{j=k-r}^k p_j
 \le (2k+1)\sum_{j=k-r}^k c_{k,j}\\
 &=(2k+1)\Pr(S_k\ge k-r)\\
 &\le(2k+1)\sum_{s=0}^r\binom{k}{s}a^{k-s}(1-a)^s.        \tag{4}
 \end{aligned}
\]
Indeed each nonpositive walk step reduces the sum by at least one
relative to its maximum k. S_k>=k-r therefore requires at most r steps
which are not +1; their count is binomial with success probability 1-a.
For fixed r and 0<a<=1/4,
\[
 P_{k,r}\le(2k+1)(r+1)k^r a^{k-r},
                                                               \tag{5}
\]
which tends to zero exponentially. This is much stronger than the
second-moment Markov estimate for these fixed-order edge branches.

The top two exact weights are
\[
 p_k=(2k+1)a^k,\qquad
 p_{k-1}=(2k-1)a^{k-1}[k w_0+(k-1)a].                     \tag{6}
\]
They match the uniform entanglement-breaking theorem in the fusion note.

There is an exact objective-error consequence. Replace only the branches
j>=k-r by constant receiver maps, preserving their input-independent
flags, and call the resulting channel K_low. For any input tau of
entropy S, every conditional channel has -S<=Ic<=S and a constant
receiver channel has Ic=-S. Hence
\[
 0\le I_c(\tau,K)-I_c(\tau,K_{\rm low})\le2P_{k,r}S,
\]
\[
 \boxed{0\le T_2(\tau,K)-T_2(\tau,K_{\rm low})
                 \le4P_{k,r}S\le4P_{k,r}n.}              \tag{7}
\]
Also, the two channels have half diamond distance <=P_(k,r).
Equation (7) is stronger here than introducing a general entropy
continuity bound. It is a rigorous reason why solving only the
fixed-order edge branches cannot settle the bulk rate.

## 4. Moment and Maxwell weak limit

The k independent Werner pairs have zero mean spin, and each has mean
spin-squared 6a. Cross terms vanish. Thus
\[
 \boxed{\sum_jp_jj(j+1)=6ka=\frac{3n}{4}(1-\eta^2).}        \tag{8}
\]
In particular j=O(sqrt n) in probability. The exact classical walk
in (3) yields its limiting radial law as well:
\[
 \frac j{\sqrt k}\ \Longrightarrow\ X,\qquad
 f_X(x)=\frac{x^2}{2\sqrt\pi\,a^{3/2}}
              e^{-x^2/(4a)}\mathbf1_{x\ge0}.              \tag{9}
\]
This is the radius of three independent centered Gaussians of variance
2a. A self-contained reduction to the ordinary scalar CLT follows.

For smooth compactly supported f on [0,infinity), summation by parts
in (3) gives
\[
 \sum_jp_j f(j/\sqrt k)
 =c_{k,0}f(0)+\sum_{j\ge1}c_{k,j}
 [(2j+1)f(j/\sqrt k)-(2j-1)f((j-1)/\sqrt k)].
                                                               \tag{10}
\]
The bracket converges uniformly on compact scaled j intervals to
2f(x)+2x f'(x). The scalar walk has mean zero, variance 2a and is
aperiodic; c_(k,0)=O(k^-1/2), for example by its Fourier integral
\[
 c_{k,0}=\frac1{2\pi}\int_{-\pi}^{\pi}
            (b+2a\cos\theta)^k d\theta.
 \]
The characteristic function is 1-a theta^2+O(theta^4) near zero and
has absolute value strictly below one away from zero. This proves the
displayed O(k^-1/2) bound by a Gaussian majorant.
The ordinary CLT applied to (10) gives, with
g(x)=exp(-x^2/(4a))/sqrt(4pi a),
\[
 \int_0^\infty g(x)[2f(x)+2x f'(x)]dx
 =-\int_0^\infty2xg'(x)f(x)dx
 =\int_0^\infty\frac{x^2}{a}g(x)f(x)dx.
\]
This is (9). Equation (8) gives tightness, so convergence extends from
smooth compact tests to the usual bounded continuous tests.
No uniform local-CLT error rate is asserted in (9).

## 5. Relation to the symmetric-subspace CV construction

In the September-30 construction the input Sym^n(C^2) is a nontrivial
SU(2) carrier and a trivial S_n multiplicity, so its dimension is n+1.
Here the singlet SU(2) carrier is trivial and all logical data reside
in the S_n multiplicity of dimension Catalan(n/2), exponential in n.
Equation (9) approximates an input-independent output label; it does
not approximate this exponentially large logical quantum channel.

Thus the low-order/representation dictionary is exact and useful, but
fixed-order edge branches have exponentially vanishing weight, while
typical j=O(sqrt n) corresponds to r=n/2-O(sqrt n). A capacity converse
still has to control these high-order multiplicity operators and their
net correlation gain. Neither (7) nor (9) proves the global H or a
new unrestricted capacity endpoint.
