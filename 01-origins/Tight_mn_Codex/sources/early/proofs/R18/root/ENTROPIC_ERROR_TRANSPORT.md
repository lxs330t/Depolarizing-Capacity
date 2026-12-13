# Error transport with full quantum memory and fixed-count reduction

All entropies and logarithms are in bits. These are finite statements derived here from conditional-entropy identities. They are not a claim of priority over the general quantum method of types. The actual buffered gain estimate and final capacity remain OPEN.

## T18.1 General coupled random-unitary channels

Let A be any legal input space with fixed isometric embedding V into a finite physical Bob space B. Let two channels be random unitary mixtures
\[
\mathcal K_\mu(X)=\sum_u\mu(u)U_uVX V^*U_u^*,\qquad
\mathcal K_\nu(X)=\sum_v\nu(v)U_vVX V^*U_v^*.
\]
Take any classical coupling \(\pi(u,v)\) of the distributions. Suppose a finite classical variable D=f(u,v) specifies a unitary W_D such that \(U_v=e^{i\theta(u,v)}W_DU_u\). Its law is independent of the quantum input. For a fixed arbitrary input extension \(\rho_{CYA}\), define
\[
\Omega_{DCYB}=\sum_{u,v}\pi(u,v)|f(u,v)\rangle\langle f(u,v)|_D
\otimes(\operatorname{id}_{CY}\otimes\operatorname{Ad}_{U_uV})(\rho).
\]
The controlled unitary \(\sum_d|d\rangle\langle d|\otimes W_d\) gives \(\Omega'\). Their CYB marginals are the two channel outputs; their DCY marginals coincide. Local unitary invariance on DB gives
\[
I(Y:BD|C)_\Omega=I(Y:BD|C)_{\Omega'}.
\]
The chain rule therefore proves the exact signed identity
\[
I(Y:B|C)_\Omega-I(Y:B|C)_{\Omega'}
=I(Y:D|BC)_{\Omega'}-I(Y:D|BC)_\Omega.
\tag{T18.1}
\]
For classical D and arbitrary quantum BCY, \(0\le I(Y:D|BC)\le H(D)\): write it as \(H(D|BC)-H(D|BCY)\), using nonnegativity of classical conditional entropy and \(H(D|BC)\le H(D)\). Hence
\[
\boxed{|I(Y:B|C)_{\mathcal K_\mu\rho}-I(Y:B|C)_{\mathcal K_\nu\rho}|\le H_\pi(D).}
\tag{T18.2}
\]
All memories must be compatible with the SAME input and coupling experiment. This does not permit identifying two different channel environments as one fixed external memory.

## T18.2 Purified score and conditional score

For fixed input tau with full purifier R,
\[
t_\mathcal K(\tau)=2I_c(R\rangle B)-S(R)=2I(R:B)-3S(R).
\]
Since R is unchanged, T18.2 gives
\[
\boxed{|t_{\mathcal K_\mu}(\tau)-t_{\mathcal K_\nu}(\tau)|\le2H_\pi(D).}
\tag{T18.3}
\]
The equivalent exact formula is the difference of two classical-flag CMIs. Indeed \(I_c(R\rangle BD)=I_c(R\rangle B)+I(R:D|B)\), and the flagged coherent informations before/after the controlled unitary coincide. No flag is supplied for free: its removal is precisely the displayed CMI.

For a pure input CWA and its true channel complement E,
\[
t_\mathcal K(A|C)=2S(B|C)-2S(E|C)-S(A|C)
=2[I(W:B)-I(C:B)]-3S(A|C).
\tag{T18.4}
\]
To verify it, \(S(E|C)=S(BW)-S(C)=S(B|W)+S(A|C)\). Applying T18.2 to the two mutual informations yields
\[
|t_{\mathcal K_\mu}(A|C)-t_{\mathcal K_\nu}(A|C)|\le4H_\pi(D).
\tag{T18.5}
\]
This comparison retains the whole quantum complement through purity; it is not a comparison of mismatched canonical environments.

## T18.3 Fixed Pauli error counts

On N physical qubits, let \(\mathcal P_N=\{I,X,Y,Z\}^{\otimes N}\), modulo phases, and write |P| for its number of nonidentity factors. Define
\[
\mathcal F_{N,k}(X)=\frac1{\binom Nk3^k}\sum_{|P|=k}PXP^*,\quad 0\le k\le N.
\tag{T18.6}
\]
Restriction by ANY fixed V is allowed, including the complete singlet or the two-singlet product domain. For k<l, draw P uniformly with |P|=k; choose l-k uniformly random identity positions of P and independent nonidentity labels there; call this added Pauli D and put Q=DP. Then Q is uniform of weight l: each fixed Q has \(\binom lk\) possible k-weight suberrors, so its probability is
\[
\frac{\binom lk}{\binom Nk3^k\binom{N-k}{l-k}3^{l-k}}
=\frac1{\binom Nl3^l}.
\]
Symmetry gives D uniform of weight l-k. Therefore
\[
H(D)=\log_2\bigl[\binom N{l-k}3^{l-k}\bigr].
\]
The reverse coupling handles k>l. With \(d=|k-l|\),
\[
\boxed{|t_{N,k}(\tau)-t_{N,l}(\tau)|
\le2\log_2[\binom Nd3^d].}
\tag{T18.7}
\]
For adjacent counts this is \(2\log_2(3N)\), and telescoping gives the useful simpler estimate
\[
|t_{N,k}(\tau)-t_{N,l}(\tau)|\le2|k-l|\log_2(3N).
\tag{T18.8}
\]
For arbitrary compatible external quantum C,Y, replace the factor2 in T18.7/T18.8 by1 for I(Y:B|C). For conditional t(A|C), replace it by4. No small-rank assumption is used.

## T18.4 Exact canonical mixture, including its full-reference penalty

The actual iid depolarizing channel has the exact decomposition
\[
\mathcal N_p^{\otimes N}=\sum_{k=0}^N b_{N,p}(k)\mathcal F_{N,k},\quad
b_{N,p}(k)=\binom Nk p^k(1-p)^{N-k}.
\tag{T18.9}
\]
For one common tau and full R, retain the classical count K only as an accounting variable. The R marginal is independent of K. Conditional coherent information gives
\[
\boxed{t_{N,p}(\tau)=\sum_k b_{N,p}(k)t_{N,k}(\tau)-2I(R:K|B).}
\tag{T18.10}
\]
Thus
\[
0\le\sum_kb_{N,p}(k)t_{N,k}(\tau)-t_{N,p}(\tau)
\le2H(\operatorname{Bin}(N,p))\le2\log_2(N+1).
\tag{T18.11}
\]
One must not optimize each t_(N,k) separately and then assert that a single input achieves their mean. The identity always uses the same tau.

## T18.5 Uniform equivalence to a deterministic error count

Let k0 be a nearest integer to Np. Cauchy-Schwarz gives
\[
\mathbb E|K-k0|\le\sqrt{Np(1-p)}+\tfrac12.
\]
Combining T18.8 and T18.11 gives, simultaneously for ALL tau,
\[
\boxed{|t_{N,p}(\tau)-t_{N,k0}(\tau)|\le E_N(p),}
\tag{T18.12}
\]
\[
E_N(p):=2\log_2(3N)[\sqrt{Np(1-p)}+\tfrac12]+2\log_2(N+1).
\tag{T18.13}
\]
The universal bound \(E_N(p)\le(\sqrt N+1)\log_2(3N)+2\log_2(N+1)\) is O(sqrt(N)logN), with no unknown capacity or threshold. Consequently E_(2^jN)/(2^jN) is summable in j.

There is also a DIRECT coupling proof for conditional information. Draw K~Bin(N,p), and conditionally couple a uniform weight-K Pauli with a uniform weight-k0 Pauli by the preceding addition/removal construction. The latter marginal is uniform for every K, hence uniform unconditionally. The displacement D is conditionally uniform with weight |K-k0|, so
\[
H(D)\le H(K)+\mathbb E|K-k0|\log_2(3N)\le E_N(p)/2.
\]
Therefore, for every compatible quantum memory,
\[
\boxed{|I(Y:B_p|C)-I(Y:B_{k0}|C)|\le E_N(p)/2,}
\tag{T18.14}
\]
\[
|t_{N,p}(A|C)-t_{N,k0}(A|C)|\le2E_N(p).
\tag{T18.15}
\]
These statements concern information functionals; no channel diamond-norm approximation is asserted.

## T18.6 Exact reduction of the optimization gap

For physical n, preserve the legal domains and define
\[
A_{n,k}=\max_{\tau\in\mathcal S(A_n)}t_{\mathcal F_{n,k}V_n}(\tau),\qquad
B_{n,k,l}=\max_{\tau\in\mathcal S(A_n\otimes A_n)}
t_{(\mathcal F_{n,k}V_n)\otimes(\mathcal F_{n,l}V_n)}(\tau).
\]
Use independent displacement couplings on the two blocks. Their joint entropy is at most E_n(p), so their score error is at most 2E_n(p), even for entangled tau. Taking maxima AFTER the uniform statewise bounds proves
\[
|a_n(p)-A_{n,k0}|\le E_n(p),\qquad
|b_n(p)-B_{n,k0,k0}|\le2E_n(p).
\tag{T18.16}
\]
Thus the nonnegative fixed-count product gain
\(\Gamma_{n,k}=B_{n,k,k}-2A_{n,k}\) satisfies
\[
\boxed{|\mathcal G_n(p)-\Gamma_{n,k0}|\le4E_n(p).}
\tag{T18.17}
\]
The same construction gives a buffered interface. Let k=round(np) and l=round(nq_delta). If a NEW physical proof establishes
\(B_{n,k,k}\le2A_{n,l}+r^{\rm micro}(n,k,l)\), then
\[
b_n(p)\le2a_n(q_delta)+r^{\rm micro}(n,k,l)+2E_n(p)+2E_n(q_delta).
\tag{T18.18 CONDITIONAL}
\]
No such decaying r_micro is proved here. All singular quantum multiplicity and joint-coding structure INSIDE the fixed-count channel remains. This isolates a concrete burden: error-count fluctuations are not an extensive source of the unresolved gain, but coherent compatibility within a fixed error count can still be.

## T18.7 Cross-noise relative entropy in a safe common representation

For fixed full purification psi_RA, define actual RB outputs
\[
\omega_{RB,p}=\sum_P w_p(P)|\psi_P\rangle\langle\psi_P|,
\quad |\psi_P\rangle=(I_R\otimes PV)|\psi\rangle.
\]
The cq preparation channel \(|P\rangle\langle P|\mapsto|\psi_P\rangle\langle\psi_P|\) is the SAME at every p. Classical relative-entropy DPI gives
\[
D(\omega_{RB,p}\Vert\omega_{RB,q})\le D(w_p\Vert w_q)
=N d_2(p\Vert q),
\tag{T18.19}
\]
and the same for Bob after tracing R; reverse direction uses d_2(q||p). Here d_2 is binary relative entropy. This remains valid at exact optimizers, without spectral assumptions. For p,q>0 all weights are positive and the RB support is the fixed span of psi_P. By purity S(E_p)=S(RB_p), so it safely represents environment ENTROPY. It does not identify E_p and RB_p as channels nor preserve I(R:E_p) by a free replacement; R is part of RB and correlations must be recomputed correctly.

This distinction is essential because D proves that canonical Pauli-label E_p supports rotate with p even for every actual singlet input, so direct D(E_p||E_q) can be infinite. The safe common RB representation avoids that support error for entropy calculations.

## T18.8 Bayesian spin pullback is exactly uninformative

Let actual K have trace-constant orthogonal output branches j with K^*(Pi_j)=gamma_j I. For tau and sigma=K(tau), the state-reference Petz map is
\[
\mathcal R_\tau(Y)=\tau^{1/2}K^*(\sigma^{-1/2}Y\sigma^{-1/2})\tau^{1/2}.
\]
Since sigma is block diagonal, on its support
\[
\mathcal R_\tau(\Pi_j\sigma\Pi_j)
=\tau^{1/2}K^*(\Pi_j)\tau^{1/2}=\gamma_j\tau.
\tag{T18.20}
\]
At positive noise sigma is faithful on the actual full Bob space. Thus pulling spin labels back into a genuine barycentric input ensemble gives only copies of tau. Reference correlations in the recovered branches need not coincide. Nontrivial input decompositions require more than the autonomous spin label.

## Scope and status

T18.1–17 and T18.19–20 are proved finite information statements. T18.18 is a conditional interface. D independently checked the canonical/microcanonical argument; a finite exact script checks the nontrivial actual four-spin input and coupling identities. The final buffered r, flat-memory compensation, analytic tight rate and new numerical capacity interval remain OPEN.
