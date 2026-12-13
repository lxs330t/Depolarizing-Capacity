# Independent audit of the replacement-tail leakage theorem

Status: PASS. This is a uniform physical-input theorem, not a finite-grid
test. Fix \(t=4/15\), so \(N=(1-t)\,\mathrm{id}+t\,\mathcal R\), where
\(\mathcal R\) replaces a qubit by \(I/2\). For every \(n\)-qubit input
\(\rho\), with purifier \(R\), define \(\delta=I(R:E^n)\).

## 1. Environment flag and complement-pair proof

Choose a dilation of the mixture with orthogonal environment flags for
the subset \(S\subseteq[n]\) of replaced positions. In that conditional
branch the environment retains exactly the original input systems
\(A_S\), besides systems independent of the input. Measuring the flags
is a channel on the environment. The flags have state-independent
probabilities \(p_S=t^{|S|}(1-t)^{n-|S|}\), and hence data processing
gives

\[
\delta\ge\sum_Sp_S I(R:A_S). \tag{1}
\]

For the pure state \(RA^n\), put \(I_S=I(R:A_S)\). Then

\[
I_S+I_{S^c}=2S(\rho),\qquad I_S\ge0. \tag{2}
\]

Pair the terms of (1). Each pair contributes at least
\(2\min(p_S,p_{S^c})S(\rho)\). Since \(t<1/2\), the smaller weight is
the weight of the larger subset. Equal-size pairs contribute half the
total middle-layer probability when pairs are counted only once.
Therefore

\[
\boxed{\delta_n(\rho)\ge2\beta_n(t)S(\rho),}\qquad
\beta_n(t)=\Pr\{\operatorname{Bin}(n,t)>n/2\}
+\frac12\Pr\{\operatorname{Bin}(n,t)=n/2\}. \tag{3}
\]

The tie term is zero at odd \(n\). Consequently

\[
T_{n,\lambda}(\rho)\le[1-2\lambda\beta_n(t)]S(\rho).
\tag{4}
\]

Whenever \(2\lambda\beta_n(t)\ge1\), every pure-input-supported class
that contains a pure state has maximum tilted objective exactly zero.
This includes the full physical input cone and every even singlet cone.

## 2. Exact checks and useful limiting scope

The binomial identity \(\beta_{2m}=\beta_{2m-1}\) follows by conditioning
on the last Bernoulli variable. At the present parameter,

\[
\beta_1=\beta_2=4/15,\qquad
\beta_3=\beta_4=592/3375.
\]

Thus at \(n=2,\lambda=2\) equation (4) gives
\(T\le-S(\rho)/15\) for *every* physical two-qubit input. At four
qubits it does not prove the benchmark zero; the stronger
singlet-specific instrument theorem is doing additional work there.

For even \(n=2m\), the middle layer alone yields

\[
\beta_n(t)\ge\frac12\binom{2m}{m}[t(1-t)]^m
\ge\frac{[4t(1-t)]^{n/2}}{2(n+1)}, \tag{5}
\]

using that the largest of the \(n+1\) binomial coefficients is at least
\(2^n/(n+1)\). This still decreases exponentially with \(n\); it cannot
by itself give a positive rate converse at fixed finite \(\lambda\).
It is substantially larger than the single full-replacement weight
\(t^n\), and strengthens the finite-block large-\(\lambda\) obstruction.

## 3. Optimality under the entropy data used by this proof

Normalize \(S(\rho)=1\). The abstract assignment

\[
I_S=\begin{cases}
0,&|S|<n/2,\\
1,&|S|=n/2,\\
2,&|S|>n/2
\end{cases}
\]

satisfies nonnegativity, subset monotonicity, \(I_\emptyset=0\),
\(I_{[n]}=2\), and every complement-pair equality (2). Its weighted
sum is exactly \(2\beta_n\). Therefore no stronger universal coefficient
can follow from only these listed numerical constraints. This is an
abstract entropy-data statement; it does not assert that the assignment
is realized by a physical qubit code at each \(n\). Improving it requires
additional entropy inequalities or input/noise/operator structure.

