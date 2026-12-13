# A logarithmic fusion theorem is false for the general SU(2)-covariant channel class

This is a rigorous diagnostic counterexample for the method, **not** a
counterexample for the fixed depolarizing channel \(\mathcal D_{1/5}\).
It shows that even a degradable, SU(2)-covariant, qubit-input channel can
have an unavoidable square-root finite-block backoff for the same
leakage-penalized objective. Thus symmetry and exact singlet fusion alone
cannot prove a universal logarithmic modulus.

Let \(\mathcal E_p\) be the quantum erasure channel with erasure
probability \(p=1/4\): its receiver obtains the input intact with
probability \(1-p\), and an orthogonal erasure flag otherwise. Its
complement receives the input on erased positions. Write

\[
A_n=\max_{\rho\in\mathscr D((\mathbb C^2)^{\otimes n})}
\{2I_c(\rho,\mathcal E_p^{\otimes n})-S(\rho)\}.
\]

Use \(a_n^{\mathrm{sing}}\) for the same maximum restricted to the
physical total-spin-zero subspace at even \(n\). The erasure capacity is
\(Q(\mathcal E_{1/4})=1/2\); the standard primary reference is Bennett,
DiVincenzo and Smolin, *Capacities of Quantum Erasure Channels*, PRL
78,3217 (1997), arXiv:quant-ph/9701015.

## 1. A finite-block upper bound for every input

Purify an arbitrary input as \(RA^n\), and set \(s=S(\rho)\). Define

\[
g(k)=\binom nk^{-1}\sum_{|S|=k}S(A_S),\qquad
I_k=\binom nk^{-1}\sum_{|S|=k}I(R:A_S)
=s+g(k)-g(n-k).
\]

For \(k\le n/2\), choose a uniformly random nested pair of subsets
of sizes \(k,n-k\). Each added qubit increases entropy by at most one,
by subadditivity. Hence

\[
g(n-k)-g(k)\le n-2k,\qquad
I_k\ge(s-n+2k)_+ . \tag{1}
\]

Independently, mutual information increases under inclusion of the input
subset; averaging a random nested pair proves that \(I_k\) is
nondecreasing in \(k\). Purity gives
\(I_k+I_{n-k}=2s\). Therefore

\[
I_k\ge s\qquad(k\ge n/2). \tag{2}
\]

If \(K\sim\operatorname{Bin}(n,p)\) counts erased qubits, the erasure
environment has exact leakage \(\delta=\mathbb E I_K\). Equations
(1)--(2) yield

\[
\delta\ge\mathbb E(s-n+2K)_+
-\mathbb E(2K-n)_+ . \tag{3}
\]

For \(k>n/2\), the subtraction on the right precisely reduces its
positive term to \(s\); there is no uncontrolled entropy approximation.
Since \(2x_+=x+|x|\), equation (3) gives

\[
T_2(\rho)
\le n(1-2p)-\mathbb E|s-n+2K|
+2\mathbb E(2K-n)_+ . \tag{4}
\]

Let \(m\) be an integer median of \(K\), and put
\(M_n=\mathbb E|K-m|=\min_{c\in\mathbb R}\mathbb E|K-c|\).
Then every input, and both optimized input classes, obey

\[
\boxed{
a_n^{\mathrm{sing}}\le A_n
\le\frac n2-2M_n+2\mathbb E(2K-n)_+.
} \tag{5}
\]

All terms involving the binomial distribution are finite exact rational
numbers at \(p=1/4\). The median does not need to be estimated
numerically: it is obtained by accumulating exact binomial probabilities.

## 2. Elementary square-root lower bound on the gap

Let \(K'\) be an independent copy and \(D=K-K'\). The triangle
inequality implies
\(2\mathbb E|K-c|\ge\mathbb E|D|\) for every real \(c\). At
\(p=1/4\), direct independence calculations give

\[
\mathbb ED^2=\frac{3n}{8},\qquad
\mathbb ED^4=\frac{27n^2-3n}{64}
\le3(\mathbb ED^2)^2.
\]

Hölder interpolation gives

\[
\mathbb E|D|\ge
\frac{(\mathbb ED^2)^{3/2}}{(\mathbb ED^4)^{1/2}}
\ge\sqrt{\frac n8}. \tag{6}
\]

For completeness, apply Hölder with exponents \(3/2,3\) to
\(|D|^2=|D|^{2/3}|D|^{4/3}\), then rearrange.
Markov's inequality applied to \(3^K\) gives the elementary Chernoff
bound

\[
\Pr(K>n/2)\le(\sqrt3/2)^n,
\quad \mathbb E(2K-n)_+\le n(\sqrt3/2)^n.
\]

Together these prove the fully explicit all-input theorem

\[
\boxed{
a_n^{\mathrm{sing}}\le A_n
\le\frac n2-\sqrt{\frac n8}
+2n(\sqrt3/2)^n .
} \tag{7}
\]

For even \(n\), the final term is the rational number
\(2n(3/4)^{n/2}\). In particular it is at most \(2/n\) for every
even \(n\ge128\); this follows from a single integer base check at
128 and the decreasing successive ratio
\((3/4)((n+2)/n)^2<1\).

## 3. A matching full-input lower bound within two bits

This subsection concerns \(A_n\), the full physical input cone. It
does not claim a matching second-order result for singlet-restricted
inputs.

Choose an integer \(0\le s_0\le n\), take \(\dim R=2^{s_0}\), and
draw a Haar random pure state on \(R\otimes A^n\). For a subsystem of
dimension \(d\) with complement dimension \(D\), the Haar second moment
gives expected purity \((d+D)/(dD+1)\). Since von Neumann entropy is
at least the collision entropy and \(-\log\) is convex,

\[
\log_2\min(d,D)-1\le\mathbb E S\le\log_2\min(d,D).
\tag{8}
\]

Indeed \((d+D)/(dD+1)\le2/\min(d,D)\). Applying (8) to all input
subsets and using \(S(R)\le s_0\), the exact erasure entropy formula
gives

\[
\mathbb E_{\rm Haar}T_2
\ge s_0-2\mathbb E_K h_{s_0}(K)-2,
\quad h_s(k)=\min\{2s,\max\{0,s-n+2k\}\}.
\tag{9}
\]

Here
\(\min(n-k,s+k)-\min(k,s+n-k)=s-h_s(k)\); the two entropy
deficits cost at most two bits. The entropy of \(R\) enters with a
negative sign, so its upper bound is the correct direction.

An integer median \(m\le n/2\) exists at \(p=1/4\), for example
because \(\Pr(K>\lfloor n/2\rfloor)<1/2\) follows from Markov's
inequality. Choose \(s_0=n-2m\). Since
\(h_{s_0}(k)\le(s_0-n+2k)_+\), (9) yields

\[
\boxed{\frac n2-2M_n-2\le A_n
\le\frac n2-2M_n+2\mathbb E(2K-n)_+.} \tag{10}
\]

The lower inequality follows because at least one Haar draw attains at
least the ensemble average. It is an existential mathematical lower
certificate, not an explicit efficiently constructible encoder.

The central limit theorem and uniform integrability give
\(M_n=\sqrt{2np(1-p)/\pi}+o(\sqrt n)\). To justify minimizing the
absolute deviation, standardize \(K\) to mean zero and variance one:
its medians tend to the unique normal median zero, and its first absolute
moments converge because the second moments are bounded. Thus

\[
\boxed{A_n=\frac n2-\sqrt{\frac{3n}{2\pi}}+o(\sqrt n),}
\qquad
A_{2n}-2A_n
=\sqrt{\frac{3}{2\pi}}(2-\sqrt2)\sqrt n+o(\sqrt n).
\tag{11}
\]

The exact finite bound (10), rather than a numerical normal
approximation, is the certificate used for finite examples.

There is also a positive effective dyadic result for this full-input
worked model. Define
\(c_n=2\mathbb E(2K_n-n)_+\), with
\(K_n\sim\operatorname{Bin}(n,1/4)\). Subtracting the lower bound
at \(n\) from the upper bound at \(2n\) gives

\[
\boxed{A_{2n}-2A_n\le4M_n-2M_{2n}+4+c_{2n}
\le\sqrt{3n}+4+4n(3/4)^n.} \tag{12}
\]

The last inequality uses \(M_n\le\sqrt{3n}/4\) by Cauchy--Schwarz,
and the same binomial Chernoff bound. Both right-hand sides are explicit
and independent of an unknown capacity. Thus the logarithmic version
fails in this model, while a square-root version is proved. Equation
(12) concerns the full-input sequence \(A_n\); it is not a proof of
the same dyadic inequality for the singlet-restricted sequence.

## 4. Why this refutes a generic logarithmic M for singlet inputs too

The qubit erasure channel is Pauli covariant and SU(2) covariant: its
output representation is the qubit representation plus a trivial
erasure flag. Both complementary outputs have the same covariance.
The singlet normal form from the previous rounds applies without change
to its input: low-seed Pauli flattening, finite-rank SU(2) twirling,
low-spin sector selection, and physical singlet completion lose only
\(o(n)\) rate and leakage density. The extension bound depends on the
input qubit count, so its validity does not require a qubit receiver.
Consequently, for every fixed finite penalty,

\[
\lim_{n\text{ even}}a_n^{\mathrm{sing}}/n
=Q(\mathcal E_{1/4})=1/2.
\]

If the proposed logarithmic theorem held for this channel with any finite
constant \(C\), dyadic iteration would give

\[
0\le n/2-a_n^{\mathrm{sing}}
\le C[\log_2(n+1)+1].
\]

Equation (7) contradicts this for large even \(n\). More generally no
generic dyadic modulus \(Cn^\alpha\) with \(\alpha<1/2\) is possible
for this class. This rules out a theorem based solely on the properties
shared with this erasure channel. A depolarizing-specific logarithmic
theorem remains unresolved; a square-root or larger explicit sublinear
modulus is a more plausible general target.

The full-input square-root asymptotic (11) must not be silently
transferred to the singlet sequence: only its lower gap obstruction and
its capacity-density limit are used to refute the logarithmic theorem.

## 5. What the counterexample says about the leakage penalty

The erasure channel is degradable, and its original coherent information
is additive: \(\max I_c(\rho,\mathcal E_{1/4}^{\otimes n})=n/2\).
The fixed penalty \(T_2\), although asymptotically capacity-equivalent,
introduces the square-root backoff just proved. Its regularized rewrite
can therefore have a harder finite-block convergence problem than the
original coherent information, even in a solved channel model.

For comparison, any qubit-input channel obeys \(0\le\delta\le2n\).
On the same full or singlet input class, if \(C_n\) denotes the maximum
coherent information, then

\[
0\le C_n-\max T_{\lambda_n}\le2n(\lambda_n-1),
\qquad \lambda_n\ge1.
\]

Thus choosing \(\lambda_n=1+1/n\) changes a finite optimum by at most
two bits. This observation does not establish a converse or improve the
unknown depolarizing capacity; it separates an extra penalty-induced
finite-block obstruction from the original regularization problem.
Similarly any uniformly bounded sequence \(1\le\lambda_n\le\Lambda\)
preserves the capacity density by squeezing between the two fixed
penalties \(1\) and \(\Lambda\). No analogous statement is proved for
unbounded growing penalties.

## Audit and reproduction

The entropy-inequality chain, moment constants, and applicability of the
singlet normal form were independently reviewed by the root,
entropy, and fusion agents. The matching Haar lower bound was separately
checked by the entropy agent. Run `certify_erasure_backoff.py` for exact
binomial medians, absolute deviations, finite sandwich endpoints, and
second/fourth moment identities. The all-block entropy, Haar, and
concentration arguments are analytic proofs above, not finite sampling
claims.

