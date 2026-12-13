# A uniform Gaussian reduction of the physical noise count

All logarithms in information expressions are base two; ln denotes the natural logarithm. This is a reduction of information functionals with arbitrary quantum memory. It does not replace the quantum state within an error shell by a Gaussian state, and it does not assert diamond-norm approximation or solve the remaining optimization.

## G18.1 Physical shell channels and arbitrary conditioning

For N physical qubits and an arbitrary fixed legal input embedding V, write
\[
\mathcal F_{N,k}(X)=\frac1{\binom Nk3^k}\sum_{|P|=k}PVXV^*P^*,\qquad 0\le k\le N.
\]
The domains may be the complete singlet or a product of complete singlets. Keep the same V throughout a comparison. For every fixed extension rho_CYA define
\[
f_k=I(Y:B_k\mid C)_{(\mathrm{id}_{CY}\otimes\mathcal F_{N,k})(\rho)}.
\]
The adjacent-shell displacement coupling proved in T18.1-8 gives
\[
|f_{k+1}-f_k|\le\log_2(3N),\qquad
|f_k-f_l|\le |k-l|\log_2(3N).
\tag{G18.1}
\]
This estimate is independent of the spectrum, rank, input, and dimensions of C,Y. It retains all coherent and degeneracy structure inside every shell.

For any probability law mu on {0,...,N}, define K_mu=sum_k mu_k F_(N,k) and temporarily copy its count into a classical register K. The CY marginal is independent of K, so the chain rule gives the exact identity
\[
I(Y:B\mid C)_{\mathcal K_\mu(\rho)}
=\sum_k\mu_k f_k-c_\mu,\qquad
c_\mu=I(Y:K\mid BC),\quad 0\le c_\mu\le H(\mu)\le\log_2(N+1).
\tag{G18.2}
\]
The flag is used only in the proof and is not supplied free to the receiver. For two count laws mu,nu, their 1-Wasserstein distance with cost |k-l| therefore controls the SAME-input functional:
\[
\boxed{\left|I(Y:B_\mu\mid C)-I(Y:B_\nu\mid C)\right|
\le\log_2(3N)W_1(\mu,\nu)+\max\{H(\mu),H(\nu)\}.}
\tag{G18.3}
\]
Proof: couple the counts, average G18.1, and use |c_mu-c_nu| <= max(H(mu),H(nu)). In particular the entropy penalty is a maximum, not a sum.

## G18.2 An explicit Stein bound, including its constant

We use the standard normal Stein equation
\[
f_h'(w)-wf_h(w)=h(w)-\mathbb E h(Z),\qquad Z\sim\mathsf N(0,1).
\]
For a 1-Lipschitz test h, the solution satisfies ||f_h''||_infinity <= 2. This is the primary-source estimate in Nathan Ross, Fundamentals of Stein's method, Probability Surveys 8 (2011), Lemma 2.5(2), arXiv:1109.1880. Smooth approximation justifies using all Lipschitz tests. The following third-moment calculation is given explicitly; it is not an invocation of that paper's different fourth-moment Theorem 3.2.

Let X_i be independent centered real random variables with sum_i v_i=1, v_i=E X_i^2, and let W=sum_i X_i and W_i=W-X_i. Independence and Taylor's formula imply
\[
\mathbb E[Wf_h(W)]
=\sum_i v_i\mathbb E f_h'(W_i)+R,
\qquad |R|\le\frac{\|f_h''\|_\infty}{2}\sum_i\mathbb E|X_i|^3.
\tag{G18.4}
\]
Moreover
\[
\left|\mathbb E f_h'(W)-\sum_i v_i\mathbb E f_h'(W_i)\right|
\le\|f_h''\|_\infty\sum_i v_i\mathbb E|X_i|
\le2\sum_i\mathbb E|X_i|^3.
\tag{G18.5}
\]
The last inequality follows from E|X_i| <= sqrt(v_i) and v_i^(3/2) <= E|X_i|^3. Taking the supremum over 1-Lipschitz h gives
\[
W_1(W,Z)\le3\sum_i\mathbb E|X_i|^3.
\tag{G18.6}
\]
Now K~Bin(N,p), 0<p<1, mu=Np, sigma^2=Np(1-p), and X_i=(Bernoulli(p)-p)/sigma. Their absolute third moments sum to
\[
\sum_i\mathbb E|X_i|^3
=\frac{p^2+(1-p)^2}{\sqrt{Np(1-p)}}.
\]
Rescaling G18.6 yields the uniform unnormalized bound
\[
\boxed{W_1(K,\mu+\sigma Z)\le3[p^2+(1-p)^2]\le3.}
\tag{G18.7}
\]
No regularity of an unknown quantum entropy profile was used.

## G18.3 A positive quantum channel driven by one Gaussian variable

Let clip(x)=min(N,max(0,x)), and choose nearest-integer rounding (ties have Gaussian probability zero). Define
\[
G=\operatorname{round}(\operatorname{clip}(Np+\sqrt{Np(1-p)}Z)),
\qquad g_{N,p}(k)=\Pr(G=k).
\]
The endpoint probabilities and interior probabilities are explicit normal-CDF differences:
\[
g_0=\Phi((1/2-Np)/\sigma),\quad
g_N=1-\Phi((N-1/2-Np)/\sigma),
\]
\[
g_k=\Phi((k+1/2-Np)/\sigma)-\Phi((k-1/2-Np)/\sigma),\quad 1\le k<N.
\tag{G18.8}
\]
These form a positive normalized count law. Because clipping is 1-Lipschitz, fixes K, and rounding moves its argument by at most 1/2, G18.7 and the triangle inequality give
\[
W_1(K,G)\le c_p:=3[p^2+(1-p)^2]+\tfrac12\le\tfrac72.
\tag{G18.9}
\]
Define the actual CPTP comparison channel
\[
\mathcal G_{N,p}=\sum_{k=0}^Ng_{N,p}(k)\mathcal F_{N,k}
=\int_{\mathbb R}\frac{e^{-z^2/2}}{\sqrt{2\pi}}
\mathcal F_{N,\operatorname{roundclip}(Np+\sigma z)}\,dz.
\tag{G18.10}
\]
This retains the full operator-valued physical shell channel. Only a one-dimensional classical noise statistic is put in continuous form; this is not a bosonic Gaussian-state approximation.

Since N_p^(tensor N)=sum_k Bin(N,p)(k) F_(N,k), G18.3 gives, for ALL compatible quantum extensions,
\[
\boxed{|I(Y:B_p\mid C)-I(Y:B_{\mathcal G}\mid C)|\le L_N(p),}
\tag{G18.11}
\]
\[
L_N(p):=c_p\log_2(3N)+\log_2(N+1).
\]
For a fixed input tau with its full purifier R, t=2I(R:B)-3S(R). Therefore
\[
\boxed{|t_{N,p}(\tau)-t_{\mathcal G_{N,p}}(\tau)|\le Z_N(p):=2L_N(p)
\le7\log_2(3N)+2\log_2(N+1).}
\tag{G18.12}
\]
For the conditional score on a pure CWA, T18.4 gives instead
\[
|t_{N,p}(A\mid C)-t_{\mathcal G_{N,p}}(A\mid C)|\le4L_N(p).
\tag{G18.13}
\]
These bounds hold before optimization, including at singular and entangled inputs. They concern information functionals, not trace or diamond distance between the channels. The complete true environments of the two channels may differ; purity and compatible Bob-side functionals are used to compare them safely.

The same constant also controls conditional mutual information in the TRUE WHOLE ENVIRONMENT. For the same input rho_CYA, choose W with CYWA pure. After either channel's complete Stinespring dilation, purity and the chain rule give
\[
\begin{aligned}
I(Y:E\mid C)
&=S(Y\mid C)+S(Y\mid WB)\\
&=S(Y\mid C)+S(Y\mid W)-I(Y:B\mid W).
\end{aligned}
\tag{G18.13a}
\]
The first two terms are channel independent. Apply G18.11 with conditioning W to obtain
\[
\boxed{|I(Y:E_p\mid C)-I(Y:E_{\mathcal G}\mid C)|\le L_N(p).}
\tag{G18.13b}
\]
This compares scalar information quantities calculated with their own complete true environments. It does not align those environments' supports or claim finite cross-environment relative entropy. The same purification identity upgrades T18.2 to complementary-channel conditional mutual information with its unchanged H(D) constant.

## G18.4 Uniform reduction of the joint optimization gap

For even n, let A_n be the complete n-spin singlet. Define a_n^G as the maximum of t for G_(n,p) on A_n. Define b_n^G on A_n tensor A_n with TWO INDEPENDENT Gaussian count variables and full joint reference. This is not the full A_(2n) domain.

The one-block statewise bound proves |a_n-a_n^G| <= Z_n. To compare joint states, replace one block channel at a time. In each step apply G18.11 with the other Bob block as the compatible conditioning C, and R as Y. The unchanged I(R:C) cancels, so each replacement changes t by at most Z_n, even for joint entangled inputs. Hence
\[
|b_n-b_n^G|\le2Z_n(p),\qquad
\boxed{|\mathcal G_n-\mathcal G_n^G|\le4Z_n(p),\quad
\mathcal G_n^G:=b_n^G-2a_n^G.}
\tag{G18.14}
\]
In particular the known error has normalized size O(log(n)/n), with an explicit summable dyadic tail. Since log(3*2^j*n)=log(3n)+j and log(2^j*n+1) <= log(n+1)+j,
\[
\sum_{j=0}^\infty\frac{Z_{2^jn}(p)}{2^jn}
\le\frac{14\log_2(3n)+4\log_2(n+1)+18}{n}.
\tag{G18.15}
\]
Only this approximation error is summed here. The unknown gain itself has not been bounded.

There is a rigorous conditional interface to the round's desired buffered theorem. If a new proof establishes
\[
b_n^G(p)\le2a_n^G(q_\delta)+r^G_I(n,\delta),
\]
then G18.12-14 give
\[
\boxed{b_n(p)\le2a_n(q_\delta)+r^G_I(n,\delta)
+2Z_n(p)+2Z_n(q_\delta).}
\tag{G18.16 CONDITIONAL}
\]
The existence of a useful r^G_I is not proved. Count fluctuations and their canonical mixture penalty are therefore removable at a rigorously summable cost, while the coherent joint compatibility INSIDE the operator-valued shells remains the central missing estimate.

## Audit and sources

The derivative estimate was read in the original Ross PDF (Lemma 2.5(2), Theorem 3.1). The leave-one-out calculation, rounding, quantum-memory interface, and constants were independently checked by the kernel and adversarial branches. The shell coupling is additionally checked on exact physical four-spin reference states in verification/verify_error_transport.py. These analytic Gaussian bounds do not depend on a numerical test at p=1/5.

Primary source: Nathan Ross, Fundamentals of Stein's method, Probability Surveys 8 (2011), 210-293, https://arxiv.org/abs/1109.1880 and https://arxiv.org/pdf/1109.1880 . Related microcanonical channel literature is discussed separately; no theorem about iid input states is silently upgraded to this arbitrary-input statement.
