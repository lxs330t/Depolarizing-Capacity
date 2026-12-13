# D branch: entropy transport, common-input control, and scope audit

This is an internal mathematical audit, not external peer review. The final tight rate and the same-shell cross-block converse remain open. The central positive result here is a full-reference comparison of fixed-weight channels, stable under an arbitrary tensor spectator. It controls the loss from selecting a common input across error weights. It does not control the separate problem of joint coding across two physical blocks.

All information is in bits. A true input purification is retained throughout. The general lemmas allow any physical isometry, and hence apply to the complete singlet embedding without discarding any multiplicity.

## D1. Exact weight-flag audit

Let channels \(\Phi_z:A\to B\) have input-independent probabilities \(q_z\), and put
\[
\Phi=\sum_zq_z\Phi_z,\qquad
\Phi^Z(X)=\sum_zq_z\Phi_z(X)\otimes|z\rangle\langle z|.
\tag{D1}
\]
For a purification \(\psi_{RA}\) of \(\tau\), write
\(\omega_{RBZ}=(\operatorname{id}_R\otimes\Phi^Z)(\psi)\).
The coherent information is \(-S(R|B)\), so
\[
t_{\Phi^Z}(\tau)-t_\Phi(\tau)
=2[S(R|B)-S(R|BZ)]
=2I(R:Z|B)_\omega.
\tag{D2}
\]
Strong subadditivity gives nonnegativity. Because \(Z\) is classical,
\[
I(R:Z|B)=H(Z|B)-H(Z|RB)
\le H(Z|B)\le H(Z)=H(q).
\tag{D3}
\]
Here \(H(Z|RB)\ge0\) is the ordinary nonnegativity of conditional entropy for a classical register conditioned on a quantum system. It follows, for example, from the Holevo bound: if \(\bar\omega=\sum_zq_z\omega_z\), then \(\bar\omega\ge q_z\omega_z\), hence
\(D(\omega_z\Vert\bar\omega)\le-\log q_z\); averaging gives \(I(Z:RB)\le H(q)\).
Thus
\[
0\le t_{\Phi^Z}(\tau)-t_\Phi(\tau)\le2H(q).
\tag{D4}
\]
The direct-sum entropy formula gives
\[
S(BZ)=H(q)+\sum_zq_zS(B)_z,\quad
S(RBZ)=H(q)+\sum_zq_zS(RB)_z,
\]
and therefore
\[
t_{\Phi^Z}(\tau)=\sum_zq_z t_{\Phi_z}(\tau).
\tag{D5}
\]
No input is chosen after seeing \(z\); all terms in (D5) use the same \(\tau\).

For the physical Pauli channel, the number of words of weight \(k\) is
\(N_{n,k}=\binom nk3^k\), their individual probability is
\((1-p)^{n-k}(p/3)^k\), and their total probability is
\(q_k=\binom nkp^k(1-p)^{n-k}\). This verifies exactly the channel decomposition and flag identities stated in TARGET.md. For two blocks the mark \((Z_1,Z_2)\) has distribution \(q\otimes q\), independently of even an entangled input, and its entropy is \(2H(q)\). Hence the two-block score improvement is at most \(4H(q)\).

Write the optimized local and joint values of the flagged channel as \(\bar a_n,\bar b_n^{(2)}\). Then
\[
0\le\bar a_n-a_n\le2H(q),\qquad
0\le\bar b_n^{(2)}-b_n^{(2)}\le4H(q),
\]
and subtraction yields
\[
\boxed{|\overline{\mathcal G}_n-\mathcal G_n|\le4H(q).}
\tag{D6}
\]

## D2. A finite entropy-of-difference comparison

Let \(V:A\to\mathcal H\) be any physical isometry, and let \(\mu,\nu\) be finite probability distributions of unitaries on \(\mathcal H\). Define
\[
\Phi_\mu(X)=\sum_P\mu(P)PVXV^\dagger P^\dagger,
\quad
\Phi_\nu(X)=\sum_Q\nu(Q)QVXV^\dagger Q^\dagger.
\]
Choose any classical coupling \(\pi(P,Q)\) of \(\mu,\nu\), and let \(D=QP^\dagger\), with identical unitaries up to global phase identified. Define marked channels
\[
\begin{aligned}
\mathsf T_\mu(X)&=\sum_{P,Q}\pi(P,Q)
 PVXV^\dagger P^\dagger\otimes|D\rangle\langle D|,\\
\mathsf T_\nu(X)&=\sum_{P,Q}\pi(P,Q)
 QVXV^\dagger Q^\dagger\otimes|D\rangle\langle D|.
\end{aligned}
\tag{D7}
\]
The controlled receiver unitary
\(U=\sum_DD\otimes|D\rangle\langle D|\)
satisfies \(\mathsf T_\nu=\operatorname{Ad}_U\mathsf T_\mu\). Thus these marked channels have exactly the same coherent information and tilted score for every input. Erasing the mark produces \(\Phi_\mu\) and \(\Phi_\nu\). Applying (D4) to each gives
\[
\begin{aligned}
t_{\Phi_\mu}(\tau)-t_{\Phi_\nu}(\tau)
=2\big[I(R:D|B_\nu)-I(R:D|B_\mu)\big],
\end{aligned}
\tag{D8}
\]
where both conditional mutual informations lie in \([0,H(D)]\). Consequently
\[
\boxed{
|t_{\Phi_\mu}(\tau)-t_{\Phi_\nu}(\tau)|\le2H(D),\qquad
|I_c(\tau,\Phi_\mu)-I_c(\tau,\Phi_\nu)|\le H(D).
}
\tag{D9}
\]
The factor is \(2H(D)\), rather than \(4H(D)\): the two nonnegative flag gains are subtracted, not added.

For any channel \(\mathcal L:A'\to B'\) and any joint input on \(AA'\), repeat the construction with \(\mathcal L\) untouched. The controlled unitary acts only on \(\mathcal H D\); (D2) now has conditioning system \(BB'\). The same bound (D9) holds for \(\Phi_\mu\otimes\mathcal L\) versus \(\Phi_\nu\otimes\mathcal L\), with the full purification of \(AA'\). This proves stability under an arbitrary tensor spectator. There is no spectral, rank, or differentiability hypothesis.

## D3. Exact coupling of two error-weight layers

Suppose \(0\le k\le\ell\le n\) and put \(r=\ell-k\). Sample:

1. a uniformly random weight-\(k\) Pauli word \(P\);
2. a uniformly random \(r\)-subset \(S\) of the identity positions of \(P\);
3. independent uniform nonidentity Pauli labels on \(S\).

Let \(D\) be the word supported on \(S\), and let \(Q=DP\). The supports of \(D,P\) are disjoint, so \(Q\) has weight \(\ell\). Every pair \((P,D)\) in this construction has probability
\[
\big[\binom nk3^k\binom{n-k}r3^r\big]^{-1}.
\tag{D10}
\]
For each fixed \(Q\), exactly \(\binom\ell k\) old supports can be selected. The binomial identity
\[
\binom nk\binom{n-k}r=\binom n\ell\binom\ell k
\]
therefore proves that \(Q\) is uniform at weight \(\ell\). For each fixed \(D\), exactly \(\binom{n-r}k3^k\) old words are allowed, and
\[
\binom nk\binom{n-k}r=\binom nr\binom{n-r}k
\]
proves that \(D\) is uniform at weight \(r\). Hence
\[
H(D)=\log N_{n,r}.
\tag{D11}
\]
For \(\ell<k\), reverse the construction. Applying (D9) proves
\[
\boxed{
|t_{\mathcal C_{n,k}\otimes\mathcal L}(\tau)
-t_{\mathcal C_{n,\ell}\otimes\mathcal L}(\tau)|
\le2\log\!\left[\binom n{|k-\ell|}3^{|k-\ell|}\right].
}
\tag{D12}
\]
In particular, adjacent layers differ by at most \(2\log(3n)\). Since \(\binom nr\le n^r\), a convenient weaker form is
\[
|t_k(\tau)-t_\ell(\tau)|\le2|k-\ell|\log(3n).
\tag{D13}
\]
This is an all-input theorem for the actual shell channels. It retains all within-layer coherence and every singlet multiplicity. It does not assume that the conditional shells are degradable, positive-Choi, or mutually close in diamond distance.

## D4. Canonical to one microcanonical layer, uniformly over inputs

Let \(K\sim\operatorname{Bin}(n,p)\) and choose any integer \(k_0\in[0,n]\) with \(|k_0-np|\le1\). Define
\[
\eta_n(p)=2\mathbb E\log N_{n,|K-k_0|},
\qquad
\mu_n(p)=\mathbb E|K-k_0|.
\tag{D14}
\]
By (D12), for every input and arbitrary fixed tensor spectator,
\[
\left|\sum_kq_k t_{\mathcal C_{n,k}\otimes\mathcal L}(\tau)
-t_{\mathcal C_{n,k_0}\otimes\mathcal L}(\tau)\right|
\le\eta_n(p).
\tag{D15}
\]
The elementary estimate
\[
\mu_n\le\mathbb E|K-np|+1
\le\sqrt{\mathbb E(K-np)^2}+1
=\sqrt{np(1-p)}+1
\]
and (D13) yield
\[
\eta_n(p)\le2\log(3n)\,[\sqrt{np(1-p)}+1].
\tag{D16}
\]
The refined expression (D14) may be smaller. For \(\mu_n>0\), the standard bound \(\binom nr\le(en/r)^r\), followed by Jensen for the concave function \(x\mapsto x\log(3en/x)\), gives
\[
\eta_n\le2\mu_n\log(3en/\mu_n).
\tag{D17}
\]
At \(\mu_n=0\) its continuous value is zero.

The choice \(k_0\) need not invoke a zero test for a computable real. Approximate \(np\) by a rational \(x\) within \(1/4\), choose any nearest integer to \(x\), and clip to \([0,n]\). Then \(|k_0-np|\le3/4<1\). Rounding ties at rational \(x\) can be resolved deterministically.

Two blocks use two applications of the spectator-stable inequality, so
\[
\left|t_{\overline K^{\otimes2}}(\tau)
-t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau)\right|
\le2\eta_n(p).
\tag{D18}
\]
These bounds are uniform over the entire input state space, including high-rank inputs and complete references.

## D5. The common-input relaxation is controlled for these shells

Write \(f_k(\sigma)=t_{\mathcal C_{n,k}}(\sigma)\),
\(F(\sigma)=\sum_kq_kf_k(\sigma)\), and \(v_k=\max_\sigma f_k(\sigma)\). The uniform estimate (D15) gives
\[
|F(\sigma)-f_{k_0}(\sigma)|\le\eta_n,
\qquad |v_k-v_{k_0}|\le2\log N_{n,|k-k_0|}.
\]
Consequently
\[
\sum_kq_kv_k\le v_{k_0}+\eta_n,
\quad
\max_\sigma F(\sigma)\ge v_{k_0}-\eta_n,
\]
and hence
\[
\boxed{
0\le\sum_kq_k\max_\sigma f_k(\sigma)
-\max_\sigma\sum_kq_kf_k(\sigma)\le2\eta_n(p).
}
\tag{D19}
\]
Thus the generic warning against interchanging a maximum and an average remains valid, but the specific error-weight family pays that relaxation with a uniform effective sublinear cost.

There is also a constructive finite-list version. Let \(\sigma_k\) be any given local candidates, and select \(j\) maximizing \(f_{k_0}(\sigma_j)\) over that finite list. Then
\[
\begin{aligned}
\sum_kq_kf_k(\sigma_k)
&\le\sum_kq_kf_{k_0}(\sigma_k)+\eta_n\\
&\le f_{k_0}(\sigma_j)+\eta_n
\le F(\sigma_j)+2\eta_n.
\end{aligned}
\tag{D20}
\]
A certified choice within \(\zeta\) of the largest finite-list score adds only \(\zeta\). This does not call an unknown local optimizer. The result controls selection among a displayed list, not the construction or coverage of such a list.

## D6. Optimized-gap transfer and the remaining shell problem

Let
\[
c_n(p)=\max_\sigma t_{\mathcal C_{n,k_0}}(\sigma),\quad
d_n^{(2)}(p)=\max_\tau t_{\mathcal C_{n,k_0}^{\otimes2}}(\tau),\quad
\Gamma_n(p)=d_n^{(2)}(p)-2c_n(p).
\tag{D21}
\]
The temporary symbols here do not identify \(c_n\) with the original local optimum. Optimizing the uniform bounds (D15),(D18) proves
\[
|\bar a_n-c_n|\le\eta_n,\qquad
|\bar b_n^{(2)}-d_n^{(2)}|\le2\eta_n,
\quad
|\overline{\mathcal G}_n-\Gamma_n|\le4\eta_n.
\]
Together with (D6),
\[
\boxed{
|\mathcal G_n-\Gamma_n|\le\Delta_n(p):=4H(q)+4\eta_n(p).
}
\tag{D22}
\]
Since \(p(1-p)\le1/4\),
\[
\eta_n\le2\log(3n)(\sqrt n/2+1)
\le3\sqrt n\log(3n),
\quad H(q)\le\log(n+1)\le\sqrt n\log(3n),
\]
so for all \(n\ge1\),
\[
\boxed{\Delta_n(p)\le16\sqrt n\log(3n).}
\tag{D23}
\]
For the actual even \(n\ge4\), the constant 16 can be reduced to 12 using \(\sqrt n/2+1\le\sqrt n\); the conservative all-length value is sufficient.

If \(\tau_*\) is an original joint maximizer and \(\widehat\tau_*\) a central-shell maximizer, the same uniform objective comparison shows only that \(\tau_*\) is a central-shell nearoptimizer with absolute error at most \(4\eta_n+4H(q)\). That error is sublinear, but it need not tend to zero. It is incorrect to impose exact central-shell stationarity on \(\tau_*\), or to transfer original positive-Choi spectral normal forms to \(\widehat\tau_*\).

The still-required converse can now be expressed through the same-shell quantity \(\Gamma_n\). A bound \(\Gamma_n\le r_n\) with an effective fusion tail would imply the original bound with the explicitly paid \(\Delta_n\). No such general bound on \(\Gamma_n\) is proved here. In particular, the common-input issue is controlled without solving cross-block quantum superadditivity.

## D7. Quantum-capacity and parameter consequences

The coherent-information half of (D9), with an arbitrary spectator, permits telescoping across \(m\) independent uses. Thus
\[
\left|\max_\tau I_c(\tau,\Phi_\mu^{\otimes m})
-\max_\tau I_c(\tau,\Phi_\nu^{\otimes m})\right|
\le mH(D).
\]
Using the standard regularized coherent-information formula gives
\[
\boxed{|Q(\Phi_\mu)-Q(\Phi_\nu)|\le H(D).}
\tag{D24}
\]
Both channels use the same input embedding. This compares unknown regularized capacities; it is not itself a computable capacity bracket.

For total Pauli probabilities \(p'\ge p\), set \(\delta=p'-p\). A one-site coupling puts probability \(1-p'\) on \((I,I)\), probability \(p/3\) on each \((a,a)\), and probability \(\delta/3\) on each \((I,a)\). Its difference Pauli has distribution
\((1-\delta,\delta/3,\delta/3,\delta/3)\).
Independent sites give difference entropy \(nh_4(\delta)\), where
\[
h_4(\delta)=h_2(\delta)+\delta\log3.
\]
Therefore, for all actual input states,
\[
|t_{n,p}(\tau)-t_{n,p'}(\tau)|\le2n h_4(|p-p'|),
\]
\[
|a_n(p)-a_n(p')|\le2n h_4(|p-p'|),\qquad
|\mathcal G_n(p)-\mathcal G_n(p')|\le8n h_4(|p-p'|).
\tag{D25}
\]
For the one-qubit physical channels, (D24) gives the slightly stronger capacity modulus
\[
|Q(\mathcal N_p)-Q(\mathcal N_{p'})|\le h_4(|p-p'|).
\tag{D26}
\]

The inherited pointwise convergence \(\mathcal G_n(p)/n\to0\), together with (D25), implies **uniform qualitative convergence on each compact interval**. Indeed choose a finite \(\delta\)-net with \(8h_4(\delta)\le\varepsilon/2\); pointwise convergence at its finitely many centers gives an \(N\) after which all those values are at most \(\varepsilon/2\). Equation (D25) covers every remaining parameter. The proof supplies no computable \(N\) unless effective blocklength tails at the net centers are also supplied. It must not be reported as a final effective upper bracket.

## D8. Explicit accumulation of the new reduction cost

Use the inherited actual descent \(L_{i+1}=m(L_i)\), with
\(L_i/2\le m(L_i)\le3L_i/4\), parents \(L_i>2N\), terminal \(L_q\in[N,2N]\), and \(N\ge4096\). Since the function
\(x\mapsto\log(3x)/\sqrt x\) decreases for \(x\ge3\), (D23) gives
\[
\frac{\Delta_{m(L_i)}}{L_i}
\le\frac{16\log(3L_i)}{\sqrt{L_i}}.
\]
Put \(j=q-i\ge1\). Reverse growth gives \(L_i\ge(4/3)^jN\). Hence
\[
\sum_{i<q}\frac{\Delta_{m(L_i)}}{L_i}
\le\frac{16}{\sqrt N}
\sum_{j\ge1}(3/4)^{j/2}
[\log(3N)+j\log(4/3)].
\]
The two sums are
\[
\sum_{j\ge1}(3/4)^{j/2}=3+2\sqrt3,
\quad
\sum_{j\ge1}j(3/4)^{j/2}=24+14\sqrt3.
\]
Therefore
\[
\boxed{
E_\Delta(N)=\frac{16}{\sqrt N}
[(3+2\sqrt3)\log(3N)+(24+14\sqrt3)\log(4/3)]
}
\tag{D27}
\]
is an explicit uniform vanishing tail. This part is proved. It pays only the reduction to a central shell. An independent effective tail for the same-shell cross-block gap \(\Gamma_n\) is still required.

For comparison, \(r_n=o(n)\) alone is insufficient for this proof architecture. On a dyadic reverse path, \(r_n=n/\log(n+1)\) contributes a harmonic-type sum \(\sum_j1/(\log N+j)\), whose supremum over starting lengths diverges. A claimed effective tail must actually be summed.

## D9. Four boundaries that prevent false closure

### D9.1 A small classical flag alone does not pay input adaptation

Let \(A=A_0A_1\), each factor of dimension \(D\), and let
\(\Phi_0=\operatorname{Tr}_{A_1}\),
\(\Phi_1=\operatorname{Tr}_{A_0}\), each with probability \(1/2\).
For arbitrary \(\tau\), their true complements are the opposite partial traces, so
\[
t_0(\tau)=2S(A_0)-2S(A_1)-S(A_0A_1),
\]
\[
t_1(\tau)=2S(A_1)-2S(A_0)-S(A_0A_1).
\]
Their average is \(-S(\tau)\), with maximum zero. For each separate channel, \(t\le I_c\le\log D\), and a maximally mixed kept factor with pure discarded factor attains \(\log D\). Thus
\[
\frac12\max t_0+\frac12\max t_1
-\max_\tau\frac12(t_0+t_1)=\log D,
\tag{D28}
\]
although the flag entropy is only one bit. Taking \(D=2^m\) makes the adaptation gap extensive. This is outside the actual singlet-shell model. It shows why (D19) needs the genuine neighboring-error coupling, not merely the small number of weight labels.

### D9.2 Original state-independent output floors do not transfer

The shell \(k=0\) is the isometric channel \(X\mapsto V_nXV_n^\dagger\). If \(\tau_\lambda=(1-\lambda)|u\rangle\langle u|+\lambda|v\rangle\langle v|\) with orthogonal \(u,v\), its positive output spectrum includes \(\lambda\), which tends to zero. In the flagged channel its \(Z=0\) output block includes the eigenvalue \(q_0\lambda\). Hence there is no input-independent positive Bob floor of the original type for these auxiliary channels. Their Choi matrices are also rank deficient: the \(k=0\) Choi block has rank one. Support-sensitive shell entropy formulas require their own treatment.

### D9.3 Score equivalence is not global channel closeness

For identity embedding on the full physical \(n\)-qubit input, maximally entangled input turns Pauli words into orthogonal Bell states. The half trace distance of the iid-noise Choi state and the weight-\(k_0\) Choi state is exactly \(1-q_{k_0}\); the triangle inequality over the random-unitary ensembles gives the matching half diamond upper bound. Thus
\[
\tfrac12\|\mathcal N_p^{\otimes n}-\mathcal C_{n,k_0}\|_\diamond=1-q_{k_0}.
\tag{D29}
\]
For completeness, a direct Fourier bound proves that this tends to one for fixed \(0<p<1\). The binomial coefficient probability obeys
\[
q_k\le\frac1{2\pi}\int_{-\pi}^{\pi}|1-p+pe^{it}|^n\,dt.
\]
Since \(|1-p+pe^{it}|^2=1-4p(1-p)\sin^2(t/2)\),
\(1-x\le e^{-x}\), and \(\sin(|t|/2)\ge|t|/\pi\) on this interval,
\[
q_k\le\frac1{2\pi}\int_{\mathbb R}
e^{-2np(1-p)t^2/\pi^2}\,dt
=\sqrt{\frac\pi{8np(1-p)}}.
\tag{D30}
\]
This example uses the full physical input, not a claim about the restricted singlet diamond distance. It explains why our all-input score-density equivalence is a different, weaker, and nevertheless useful statement.

### D9.4 Uniform shell noise is not adversarial correction of every branch

Let the branch entanglement infidelity of a fixed encoder/decoder under weight-\(k\) Pauli \(P\) be \(e_P\in[0,1]\). A uniform shell error bound says
\[
\frac1{N_{n,k}}\sum_{|P|=k}e_P\le\varepsilon.
\]
It implies only \(e_P\le N_{n,k}\varepsilon\) for each branch. For \(k=\Theta(n)\), the multiplier is exponential. Vanishing average error therefore cannot be replaced by exact Knill--Laflamme correction of all weight-\(k\) errors. Even an exponentially accurate average bound is not an exact-code extraction theorem. Exact-distance Singleton or Hamming bounds need a separate applicable premise.

## D10. Audit verdict

PROVED: exact flag identities; spectator-stable entropy-of-difference comparison; all-layer coupling; uniform central-shell score approximation; effective common-input selection; optimized-gap transfer; explicit accumulated reduction cost; capacity and parameter continuity; uniform qualitative parameter convergence; the scoped counterexamples above.

OPEN: construction of common local witnesses or an effective upper bound for the same-shell cross-block quantity \(\Gamma_n\) on the relevant original maximum class. None of the proved reductions establishes that final comparison. No new optimized capacity interval or analytic tight rate is claimed.
