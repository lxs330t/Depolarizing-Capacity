# All-even-derivative refinement and a sharp nonlinear stability obstruction

## 1. Objects and scope

Let Z=Z^*=Z^{-1} act on a finite-dimensional system A. For -1<=t<=1 set

\[
\Delta_t(\rho)=\frac{1+t}{2}\rho+\frac{1-t}{2}Z\rho Z.
\]

For arbitrary finite-dimensional omega_RMA define F(t)=I(R:Delta_t(A)|M) in bits. The previous round used only F''''>=0. Frenkel's entropy derivative formula applies at every even order and yields a positive coefficient hierarchy.

## 2. Exact positive-coefficient expansion

The output omega(t)=omega(0)+tD has fixed support for |t|<1, and omega(0) dominates both +D and -D in operator order. For complex |z|<1 the numerical range of omega(0)+zD lies in the open right half-plane on this support: Re< v,(omega(0)+zD)v> >=(1-|z|)<v,omega(0)v>>0. Its principal matrix logarithm and hence its entropy are analytic there. The same holds after tracing out R.

Frenkel, arXiv:2208.12194v4, Theorem 7, states for even m>=2 that

\[
\frac{1}{m!}\frac{d^m}{dt^m}\operatorname{Tr}[(A+tD)\ln(A+tD)]\big|_0
=\int_{\mathbb R}\frac{\operatorname{Tr}(A+uD)_-}{|u|u^m}\,du. \tag{1}
\]

For a positive trace-preserving map Phi, Tr(Phi H)_-<=Tr H_- for Hermitian H, so (1) contracts under Phi. The 2k-th derivative of F is the difference between that expression on RMB and MB, with Phi=Tr_R. Therefore F^{(2k)}(0)>=0 for all k>=1.

Moreover Delta_-t=Ad_Z composed with Delta_t, so F(-t)=F(t). Combining analyticity, evenness and even-derivative monotonicity gives

\[
\boxed{F(t)=F(0)+\sum_{k=1}^{\infty}c_k t^{2k},\qquad
c_k=\frac{F^{(2k)}(0)}{(2k)!}\ge0.}                          \tag{2}
\]

The series converges for |t|<1. Since F is continuous at the finite-dimensional endpoints and its coefficients are nonnegative, monotone convergence as t increases to 1 gives sum_k c_k=F(1)-F(0). Thus (2) also holds at +/-1.

For 0<t<1 define the exact quadratic interpolation deficit

\[
J_t=t^2F(1)+(1-t^2)F(0)-F(t).
\]

Then

\[
\boxed{
J_t=\sum_{k\ge2}c_k(t^2-t^{2k})
=t^2(1-t^2)\sum_{k\ge2}c_k\sum_{j=0}^{k-2}t^{2j}
\ge\frac{t^2(1-t^2)}{24}F^{(4)}(0).
}                                                          \tag{3}
\]

Every partial sum provides a rigorous lower bound. Equality J_t=0 at one interior t requires c_k=0 for all k>=2, hence F(t)=F(0)+c_1t^2 throughout the interval. No claim that this analytic condition alone implies decoupling is made.

Equation (3) provides operator-level certified deficit corrections once the fourth or higher derivative GAP, including its quantum-memory subtraction, can be bounded. A fourth derivative of the joint entropy alone is not enough.

## 3. Uniform linear stability is impossible, even for full-rank two-qubit cq inputs

Take no conditioning memory and the cq state

\[
\omega_{RA}^{(r)}=\frac12|0\rangle\langle0|\otimes\frac{I+rX}{2}
+\frac12|1\rangle\langle1|\otimes\frac{I-rX}{2},\qquad 0<r<1,
\]

with Z-dephasing on A. All joint eigenvalues (1+r)/4,(1-r)/4 have multiplicity two; the state is strictly positive. Both marginals are maximally mixed. Direct diagonalization gives

\[
F_r(t)=1-h_2\!\left(\frac{1+rt}{2}\right)
=\frac1{\ln2}\sum_{k\ge1}\frac{r^{2k}t^{2k}}{2k(2k-1)}.
                                                               \tag{4}
\]

Write C_r=F_r(1)-F_r(0)=F_r(1). Equation (4) gives

\[
C_r\ge\frac{r^2}{2\ln2},\qquad
J_t(r)=\frac1{\ln2}\sum_{k\ge2}
\frac{r^{2k}(t^2-t^{2k})}{2k(2k-1)}.                         \tag{5}
\]

For k>=2,

\[
1-t^{2k-2}\le(k-1)(1-t^2),\qquad
\frac{k-1}{2k(2k-1)}\le\frac1{12}.
\]

The latter is equivalent to 0<=2(k-2)(2k-3). Thus

\[
\boxed{
\frac{t^2(1-t^2)r^4}{12\ln2}
\le J_t(r)
\le\frac{t^2(1-t^2)r^4}{12\ln2(1-r^2)},
\qquad
\frac{J_t(r)}{C_r}
\le\frac{t^2(1-t^2)r^2}{6(1-r^2)}\longrightarrow0.
}                                                          \tag{6}
\]

No strictly positive input-independent kappa_t satisfies J_t>=kappa_t [F(1)-F(0)] for all states, even with dim R=dim A=2 and a fixed positive lower spectral bound for all r<=1/2. Likewise J_t>=kappa_t S(A) is false since S(A)=1 here.

The leading quadratic-in-information scale is exact:

\[
\lim_{r\downarrow0}\frac{J_t(r)}{C_r^2}
=\frac{\ln2}{3}t^2(1-t^2).                                 \tag{7}
\]

For the PRODUCT channel family Delta_t^{tensor k}, take k independent copies of this input. Conditional mutual information F and the SUM of the k local hybrid deficits J add. This product family is generally not a single binary-involution mixture of Section 1. Therefore

\[
\lim_{r\downarrow0}\frac{J_t^{(k)}(r)}{(C_r^{(k)})^2}
=\frac{\ln2}{3k}t^2(1-t^2).                                \tag{8}
\]

Consequently a proposed dimension-independent quadratic stability bound for a SUM of local hybrid deficits versus the SQUARE of their total information cannot hold across all numbers of factors. This does not rule out a dimension-independent quadratic bound for one binary-involution family. A product-family theorem with denominator O(log dim A) is not ruled out by this example, but is NOT proved here.

## 4. Consequence for the current capacity problem

The bound (3) is valid for every conditional-information hybrid in the actual-to-comparison loss. It can retain a rigorously computed portion of the formerly discarded deficit. However:

- the dephasing strength and reference/memory at each hybrid must be the actual ones;
- a deficit proportional to a local coherence-information gap is impossible uniformly, by (6);
- dependence on the number of factors can be essential for nonlinear stability of summed hybrid deficits, by (8);
- this generic family is not asserted to be the output of the physical complete singlet kernel.

A successful all-block loss compensation must exploit additional actual-channel restrictions, optimize the net marginal slack, or combine deficits that have different null directions. H and tight R* are not established by (3).

## Literature reference

Frenkel, Integral formula for quantum relative entropy implies data processing inequality, Quantum 7,1102 (2023), arXiv:2208.12194v4, Theorem 7. https://arxiv.org/pdf/2208.12194

## 5. Positive dimension-free nonlinear stability (joint Round-6 result)

The independent audit/root derivation supplies a positive replacement for the impossible linear estimate. In the setting of Section 1, write C=F(1)-F(0). Then 0<=C<=1 and

\[
\boxed{J_t\ge\frac{(\ln2)^2}{3}\,t^2(1-t^2)\,C^3,\qquad 0<t<1.} \tag{9}
\]

In particular, J_t=0 if and only if C=0; by the nonnegative expansion, this is equivalent to F being constant on [-1,1]. This strengthens the purely analytic saturation condition following (3). The proof, a sharper explicit nonlinear function, and the exact arithmetic certificate are recorded in `../audit/DEPHASING_CUBIC_STABILITY.md` and the root stability note. The constant is a valid universal bound; its optimality is not claimed. The quadratic small-correlation example (7) does not saturate this cubic lower bound as C tends to zero.

For completeness, the independent check is as follows. Define the partial-trace negative-part gap

\[
g(u)=\operatorname{Tr}(\omega(0)+uD)_-
-\operatorname{Tr}(\omega_{MA}(0)+uD_{MA})_-.
\]

It vanishes for |u|<=1, is nonnegative, and is at most (|u|-1)/2. The last bound follows by expressing omega(0)+uD as ((1+u)/2)omega(1)+((1-u)/2)omega(-1), whose negative part has trace at most the magnitude of the negative mixture weight. Frenkel's formula and summing the nonnegative series give

\[
C=\frac1{\ln2}\int_{|u|>1}\frac{g(u)}{|u|(u^2-1)}du,\quad
J_t=\frac{A_t}{\ln2}\int_{|u|>1}
\frac{g(u)}{|u|(u^2-1)(u^2-t^2)}du,
\quad A_t=t^2(1-t^2).                                      \tag{10}
\]

Combine u=v and u=-v to define a density h(v), v>1, of total mass C. It obeys

\[
0\le h(v)\le q(v):=\frac1{\ln2\,v(v+1)},\qquad
J_t=A_t\int_1^\infty\frac{h(v)}{v^2-t^2}dv.                 \tag{11}
\]

The full capacity of q is integral q=1. For 0<C<=1 let T=(2^C-1)^{-1}>=1; then integral_T^infinity q=C. The cost (v^2-t^2)^{-1} decreases in v. Set h_*(v)=q(v)1_{v>=T}. Since h and h_* have the same mass,

\[
\int\frac{h-h_*}{v^2-t^2}dv
=\int\left[\frac1{v^2-t^2}-\frac1{T^2-t^2}\right](h-h_*)dv\ge0.\tag{12}
\]

Each integrand has nonnegative sign: below T both factors are nonnegative, and above T both are nonpositive. Thus

\[
\begin{aligned}
J_t&\ge\frac{A_t}{\ln2}\int_T^\infty
 \frac{dv}{v(v+1)(v^2-t^2)}\\
&\ge\frac{A_t}{3\ln2\,T^2(T+1)}
=\frac{A_t(2^C-1)^3}{3\ln2\,2^C}
\ge\frac{A_t(\ln2)^2}{3}C^3.                              \tag{13}
\end{aligned}
\]

The second inequality uses v/(v+1)>=T/(T+1) and v^2-t^2<=v^2. For the last inequality put y=C ln2 and use e^y-1>=y e^{y/2}, so (e^y-1)^3/e^y>=y^3. The C=0 case follows directly from (10).

Finally C<=1 follows from the binary pinching entropy gain: C=[S(Delta_0 omega_RMA)-S(omega_RMA)]-[S(Delta_0 omega_MA)-S(omega_MA)], where the first bracket is <=1 and the second is >=0. C>=0 is conditional data processing.

For actual hybrid branches i with nonnegative weights w_i and strengths 0<t_i<1, put A_i=t_i^2(1-t_i^2) and C_i=F_i(1)-F_i(0). Holder's inequality gives the useful summed form

\[
\boxed{
\sum_iw_iJ_i\ge\frac{(\ln2)^2}{3}
\frac{(\sum_iw_i C_i)^3}{(\sum_iw_i/\sqrt{A_i})^2}.
}                                                          \tag{14}
\]

Indeed, sum w_i C_i=sum (w_i A_i C_i^3)^{1/3}(w_i/sqrt(A_i))^{2/3}. When all strengths coincide, (14) reduces to kappa A (sum w_i C_i)^3/(sum w_i)^2, with kappa=(ln2)^2/3. These are branch-local coherence-information gaps on the correctly specified hybrid memories. No lower bound of sum w_i C_i by the original input entropy or by the optimized net gain is inferred without a further proof.
