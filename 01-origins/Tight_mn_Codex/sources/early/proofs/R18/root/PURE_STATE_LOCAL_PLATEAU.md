# Pure-state local maxima of the score

All logarithms are base two. This finite lemma explains why local stationarity or a Hessian test alone cannot establish a global converse.

## P18.1 A general finite lemma

Let K:A->B be a finite-dimensional channel and E its true complementary channel. Suppose every pure input psi has Bob output B_psi >= mu I_B, for some 0<mu<=1. Let tau be a mixed state with largest eigenvalue 1-epsilon, and choose a corresponding pure eigenvector psi. Then
\[
\tau=(1-\epsilon)\psi+\epsilon\sigma,\quad \sigma\psi=0,
\qquad S(\tau)=h_2(\epsilon)+\epsilon S(\sigma).
\tag{P18.1}
\]
The nonnegativity of D(B_tau||B_psi) gives
\[
S(B_\tau)\le-\operatorname{Tr}B_\tau\log B_\psi
=(1-\epsilon)S(B_\psi)-\epsilon\operatorname{Tr}B_\sigma\log B_\psi
\le(1-\epsilon)S(B_\psi)+\epsilon\log(1/\mu).
\tag{P18.2}
\]
Environment entropy concavity, retaining the whole true environment, gives
\[
S(E_\tau)\ge(1-\epsilon)S(E_\psi)+\epsilon S(E_\sigma).
\tag{P18.3}
\]
The pure-input output BE is pure, so S(B_psi)=S(E_psi). Thus
\[
I_c(\tau,K)\le\epsilon[\log(1/\mu)-S(E_\sigma)]
\le\epsilon\log(1/\mu),
\]
and for t_K=2I_c-S(input),
\[
\boxed{t_K(\tau)\le2\epsilon\log(1/\mu)-h_2(\epsilon)-\epsilon S(\sigma).}
\tag{P18.4}
\]
If 0<epsilon<mu^2, then h_2(epsilon)>epsilon log(1/epsilon)>2epsilon log(1/mu). Consequently t_K(tau)<0. Every pure input has t_K=0.

## P18.2 Application to the actual depolarizing problem

For total nonidentity probability 0<p<1/4,
\[
\mathcal N_p=\left(1-\frac{4p}{3}\right)\mathrm{id}
+\frac{4p}{3}\mathcal R,\qquad \mathcal R(X)=\operatorname{Tr}(X)I/2.
\]
The all-replacement branch of N_p^(tensor N) has weight (4p/3)^N and output I/2^N. Hence, on every legal embedded domain,
\[
B_\psi\ge(2p/3)^N I,\qquad \mu=(2p/3)^N.
\]
It follows that every mixed input satisfying
\[
0<1-\lambda_{\max}(\tau)<(2p/3)^{2N}
\]
has strictly negative score. The pure inputs form a plateau of non-strict local maxima with score zero. They are not isolated strict maxima, because other nearby pure inputs have the same score. Whenever the global maximum a_N is positive, these are suboptimal local maxima.

The neighborhood is explicit but exponentially small, and this lemma gives no capacity bound. Its role is diagnostic: local second-order constraints may be useful necessary conditions, but they cannot by themselves characterize globally near-optimal states. This conclusion was independently checked by the adversarial branch.
