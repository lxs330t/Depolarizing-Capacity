# C branch: external comparison with paid classicalization

**Status.** The tight rate and the all-nearoptimizer compensation remain open. This branch establishes a noncircular class certificate using externally prepared conditional inputs; an exact symmetry/concave-envelope identity showing where local optimization remains hidden; and a precise obstruction to demanding approximate classicality from normalized nearoptimality alone. These results apply to the actual singlet channel, not just an abstract entropy functional. The coverage theorem required to finish the main problem is not proved.

All logarithms are base 2. For any finite-dimensional channel K:A→B with a fixed true complement K^c:A→E, write

\[
t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho),\qquad
a(K)=\max_{\rho\in\mathcal D(A)}t_K(\rho).
\tag{C1}
\]

The definition retains the entire reference: \(t=S(A)-2I(R:E)\) for a purification RA. In the actual model \(A=A_n=M_{n,0}\), \(dim A=d_n=Cat_{n/2}\), \(K=K_{n,p}\). Its true Pauli environment can be chosen to have dimension 4^n. A local state in this file always means a new input on \(A_n\), not a postselected fragment of a previously transmitted reference.

## 1. An exact conditional-state certificate

Let \(\{|x\rangle \}_{x=1}^r\) be orthonormal vectors in \(A_1\), \(p_x>0\), and let \(\sigma _x\) be arbitrary density operators on \(A_2\). Consider the actual unflagged input

\[
\rho_{12}=\sum_{x=1}^r p_x|x⟩⟨x|\otimes\sigma_x,
\qquad \rho_1=\sum_xp_x|x⟩⟨x|.
\tag{C2}
\]

Let X be an auxiliary classical register used only in the proof, and define

\[
\zeta_{XB_1B_2}=\sum_xp_x|x⟩⟨x|_X\otimes K_1(|x⟩⟨x|)\otimes K_2(\sigma_x),
\]

with the analogous state on \(XE_1E_2\) using the true complements. Then

\[
\boxed{
t_{K_1\otimes K_2}(\rho_{12})-t_{K_1}(\rho_1)-\sum_xp_xt_{K_2}(\sigma_x)
=2I(X:B_2|B_1)_\zeta-2I(X:E_2|E_1)_\zeta.
}
\tag{C3}
\]

**Proof.** For an arbitrary ensemble \(\{p_x,\omega _x\}\), define \(\chi _C=S(\sum p_x\omega _{C,x})-\sum p_xS(\omega _{C,x})=I(X:C)\). Expanding (C1) gives the exact mixture identity

\[
t(\bar\omega)=\sum_xp_xt(\omega_x)+2\chi_B-2\chi_E-\chi_A.
\tag{C4}
\]

Each pure first input |x⟩ has \(t_{K_1}(|x\rangle )=0\), since its Stinespring output \(B_1E_1\) is pure. Product additivity of all three entropies therefore gives \(t_{12}(|x\rangle \langle x|\otimes \sigma _x)=t_{K_2}(\sigma _x)\). Orthogonality implies

\[
S(\rho_{12})=H(p)+\sum_xp_xS(\sigma_x),\quad
\chi_{A_1A_2}=H(p)=\chi_{A_1}.
\tag{C5}
\]

Subtract the instance of (C4) for \(\rho _1\) from its instance for \(\rho _{12}\). The two input Holevo terms cancel. The chain rules \(\chi _{B_1B_2}-\chi _{B_1}=I(X:B_2|B_1)\) and \(\chi _{E_1E_2}-\chi _{E_1}=I(X:E_2|E_1)\) prove (C3). No label has been sent to Bob. ∎

Select \(x_*\) with \(t_{K_2}(\sigma _{x_*})\ge \sum p_xt_{K_2}(\sigma _x)\), and set

\[
\sigma_1^{\rm ext}=\rho_1,\quad \sigma_2^{\rm ext}=\sigma_{x_*},\quad
u=t_{K_1}(\sigma_1^{\rm ext})+t_{K_2}(\sigma_2^{\rm ext}).
\tag{C6}
\]

Both states are legal external local preparations. Either comparison can also be replaced by a fixed pure local state whenever its score is negative; this only increases u. Strong subadditivity gives \(I(X:E_2|E_1)\ge 0\). For any cq state, its average \(\omega _Q\) obeys \(\omega _Q\ge p_x\omega _{Q|x}\); operator monotonicity of log gives \(D(\omega _{Q|x}\Vert \omega _Q)\le -log p_x\), and summation gives I(X:Q)≤H(X). Thus H(X|Q)≥0, and classicality of X implies

\[
I(X:E_2|E_1)\ge0,\qquad
I(X:B_2|B_1)=H(X|B_1)-H(X|B_1B_2)\le H(X|B_1).
\]

Consequently

\[
\boxed{t_{K_1\otimes K_2}(\rho_{12})\le u+2H(X|B_1).}
\tag{C7}
\]

This pays a label that Bob does not yet know. If a specified POVM on \(B_1\) gives a classical estimate \(\hat X\) with error ε≤1−1/r, data processing and the classical Fano inequality give

\[
H(X|B_1)\le H(X|\hat X)\le h_2(\varepsilon)+\varepsilon\log(r-1).
\tag{C8}
\]

For completeness, let Z indicate an erroneous estimate. The chain rule for the pair (X,Z), conditioned on the estimate, gives an error-bit entropy at most \(h_2(\epsilon )\), followed by at most \(\epsilon log(r-1)\) bits: on a correct estimate X is determined, while on an error at most r−1 values remain. For r=1 the conditional entropy and the bound are zero. Thus a certified local decoder gives the fully explicit residual

\[
t_{12}(\rho_{12})\le u+2h_2(\varepsilon)+2\varepsilon\log(r-1).
\tag{C9}
\]

The decoder is used to prove an entropy bound; the comparison inputs (C6) require no communication, shared entanglement, or free environment record. If ε=0, the class is paid with zero remainder. Exact ε=0 is generally unavailable for distinct inputs through nonzero full-support depolarizing noise; the approximate version is the relevant one.

**Constructive selection.** Given explicit finite matrices and p, entropy can be bounded by rational intervals. For any rational ζ>0, choose one \(\sigma _x\) whose certified score is within ζ of the greatest score. This is a finite search even if several exact scores coincide. Add ζ to (C9). This avoids an optimizer oracle and any equality test between unknown real numbers.

### 1.1 General separable ensembles retain an additional input term

If |x⟩ in (C2) is replaced by arbitrary normalized, possibly nonorthogonal |\(\psi _x\)⟩, then exactly the same expansion gives

\[
\begin{aligned}
t_{12}(\rho)-t_{K_1}(\rho_1)-\sum_xp_xt_{K_2}(\sigma_x)
={}&2I(X:B_2|B_1)-2I(X:E_2|E_1)\\
&-I(X:A_2|A_1).
\end{aligned}
\tag{C10}
\]

The last term is nonpositive after its sign, but (C10) does not make the remaining first term small. In particular, separability by itself is not a proved coverage criterion. Keeping the exact signed expression may certify more cases than its Fano upper bound.

## 2. Robustness for the actual joint channel

Let τ be any input on \(A_n\otimes A_n\), and suppose an explicit state ρ of form (C2) satisfies

\[
\tfrac12\|\tau-\rho\|_1\le\delta\le\tfrac12.
\tag{C11}
\]

Trace distance contracts under \(K^{\otimes 2}\) and \((K^c)^{\otimes 2}\). Audenaert's sharp continuity theorem (arXiv:quant-ph/0610146, Theorem 1) gives |S(α)−S(β)|≤Tlog(D−1)+\(h_2\)(T). Consequently the weaker bound |S(α)−S(β)|≤δ log D+\(h_2\)(δ), valid here with all actual output distances ≤δ≤1/2, gives

\[
\begin{aligned}
|t_{12}(\tau)-t_{12}(\rho)|
&\le2[2n\delta+h_2(\delta)]
 +2[4n\delta+h_2(\delta)]
 +[2\log d_n\,\delta+h_2(\delta)]\\
&\le14n\delta+5h_2(\delta),
\end{aligned}
\tag{C12}
\]

where dim \(B_1B_2\)=2^{2n}, dim \(E_1E_2\)≤4^{2n}, and \(d_n\)≤2^n. No dimension of a fictitious classical error record has replaced E. Combining (C9) and (C12), with the same lawful external preparations (C6), proves

\[
\boxed{
t_{12}(\tau)\le u+r_n,\quad
r_n=14n\delta+5h_2(\delta)+2h_2(\varepsilon)
 +2\varepsilon\log(r-1)+\zeta.
}
\tag{C13}
\]

This is already the desired compensation on this **certified input class**, without any improvement step V. Taking V=0 is valid because a noncircular direct comparison has been supplied. It does not establish that every nearoptimizer lies in this class.

For example, if all potentially optimizing inputs admitted such certificates with \(\delta \le n^{-1/2}\), \(\epsilon \le n^{-1}\), \(r\le d_n\le 2^n\), and ζ≤1, then \(r_n=O(√n)\). Its normalized geometric tail would be summable. The antecedent is **unproved**, and §5 shows why a plain rate-nearoptimality assumption cannot imply it.

### 2.1 Returning to flat exact-KL local codes

The following standard flattening step is included to make the comparison loss explicit. Write a state σ on a d-dimensional input as \(\sigma =\sum _{i=1}^d\lambda _i|i\rangle \langle i|\), \(\lambda _1\ge ⋯\ge \lambda _d\ge 0\), \(\lambda _{d+1}=0\). Define

\[
\alpha_j=j(\lambda_j-\lambda_{j+1}),\quad
\pi_j=\frac1j\sum_{i=1}^j|i⟩⟨i|.
\tag{C14}
\]

Then \(\sum \alpha _j\)=1 and \(\sigma =\sum \alpha _j\pi _j\). Let \(H_d=\sum _{i=1}^d1/i\) and \(q_i=1/(iH_d)\). Directly,

\[
D(\pi_j\|q)=\log H_d+\frac1j\sum_{i=1}^j\log i-\log j\le\log H_d.
\]

The relative entropy mixture identity gives

\[
\chi_A=\sum_j\alpha_jD(\pi_j\|q)-D(\sigma\|q)\le\log H_d.
\tag{C15}
\]

By output data processing, \(\chi _B\le \chi _A\); \(\chi _E\ge 0\). Thus (C4) implies \(t(\sigma )\le \sum \alpha _jt(\pi _j)+\chi _A\), so at least one flat \(\pi _j\) satisfies

\[
t(\pi_j)\ge t(\sigma)-\log H_d\ge t(\sigma)-\log(1+\ln d).
\tag{C16}
\]

Apply this to both comparisons in (C6). If exact-\(k_n\) comparison codes are wanted, use the **inherited** score-preserving scalar-compression extraction, which loses at most g(\(B_{n,k_n}\)) on each flat input. It yields local legal \(Q_1\),\(Q_2\) with

\[
t(Q_1)+t(Q_2)\ge u-2\log(1+\ln d_n)-2g(B_{n,k_n}).
\tag{C17}
\]

Consequently the same input class satisfies the original flat-code compensation with residual \(r_n+2log(1+ln d_n)+2g(B_{n,k_n})\), an additional explicit \(O(√n)\) cost. The exact-KL extraction is an inherited theorem, not re-proved here.

## 3. What symmetry actually does for external comparison

Let \(U_\pi\) be the action of \(\pi \in S_n\) on \(A_n\). Schur–Weyl decomposition identifies \(A_n\) with the irreducible Specht representation of shape (n/2,n/2). Physical permutations commute with \(N_p^{\otimes n}\); hence \(K(U_\pi \sigma U_\pi †)\) is related to Kσ by the corresponding physical output unitary. The true complement is similarly covariant: relabel each Pauli error word by the same permutation. Therefore

\[
t_K(U_\pi\sigma U_\pi^\dagger)=t_K(\sigma),\qquad
\frac1{n!}\sum_{\pi\in S_n}U_\pi\sigma U_\pi^\dagger=\Omega_n:=I_{d_n}/d_n.
\tag{C18}
\]

The second identity follows from Schur's lemma and unit trace. Define the upper concave envelope over all finite input ensembles by

\[
\widehat t_K(\rho)=\sup_{\{p_j,\sigma_j\}:\,\sum_jp_j\sigma_j=\rho}
\sum_jp_jt_K(\sigma_j).
\tag{C19}
\]

Every term is ≤\(a_n\), so \(\widehat t_K(\Omega_n)\le a_n\). Conversely, compactness and entropy continuity give an actual maximizer \(\sigma _*\); its orbit ensemble in (C18) has mean \(\Omega _n\) and average score \(a_n\). Hence

\[
\boxed{\widehat t_K(\Omega_n)=a_n.}
\tag{C20}
\]

Exactly the same argument for \(S_n×S_n\), whose product action is irreducible on \(A_n\otimes A_n\), gives

\[
\widehat t_{K^{\otimes2}}(\Omega_n\otimes\Omega_n)=\widetilde a_n^{(2)},
\quad
\boxed{\mathcal G_n=\widehat t_{K^{\otimes2}}(\Omega_n^{\otimes2})-2\widehat t_K(\Omega_n).}
\tag{C21}
\]

This is an exact reformulation, not an evaluation or a new bound. It shows why a proposed algorithm that calls the optimized envelope at Ω as a cheap local primitive has retained the full local optimization. A **known** witness σ, in contrast, gives the noncircular certified lower bound \(\widehat t_K(\Omega_n)\ge t_K(\sigma)\); its orbit states are actual local inputs and can be selected without sending the orbit label.

### 3.1 The symmetry label can have a linear entropy cost

Carathéodory's theorem compresses the orbit ensemble to at most \(d_n²\) orbit states with the same mean \(\Omega _n\) and the same score. This does not imply a logarithmic label cost. For any orbit ensemble with mean \(\Omega _n\),

\[
I(J:A_n)=S(\Omega_n)-\sum_jp_jS(U_j\sigma U_j^\dagger)
=\log d_n-S(\sigma)\le H(J).
\tag{C22}
\]

For σ=\(\pi _Q\), this is \(log d_n-log rank Q\). The elementary central-binomial estimate

\[
d_n=\frac{\binom n{n/2}}{n/2+1}\ge\frac{2^n}{(n+1)(n/2+1)}
\tag{C23}
\]

follows because the central coefficient is the largest among n+1 coefficients summing to 2^n. Thus if \(log rank Q\le rn\) with fixed r<1, every such orbit label obeys

\[
H(J)\ge(1-r)n-2\log(n+1).
\tag{C24}
\]

The exact entropy effect of forgetting the label is still signed:

\[
t_K(\Omega_n)-t_K(\sigma)=2\chi_B-2\chi_E-\chi_A.
\tag{C25}
\]

A small SU(2) representation carrier cannot be used to assert an O(log n) orbit-label cost on the exponentially large singlet multiplicity space.

## 4. Why classical concave-envelope factorization needs a new quantum bridge

For any state \(\omega _{QA}\), define the conditional score

\[
t_K(A|Q)_\omega=2S(B|Q)-2S(E|Q)-S(A|Q),
\tag{C26}
\]

with Q untouched by both channel maps. If Q=J is classical, then

\[
t_K(A|J)=\sum_jp_jt_K(\omega_{A|j})\le a_n.
\tag{C27}
\]

For quantum Q no such conclusion holds. Take ω=\(\Phi _{QA}\), a maximally entangled state of Schmidt rank \(d_n\). Since QBE is pure,

\[
S(B|Q)=S(E)-\log d_n,\quad
S(E|Q)=S(B)-\log d_n,\quad S(A|Q)=-\log d_n,
\]

and therefore

\[
\boxed{t_K(A|Q)_\Phi=-t_K(\Omega_n).}
\tag{C28}
\]

For an explicit actual-model separation, use the inherited no-cloning bound \(Q(\mathcal N_p)\le1-4p\) for \(p\le1/4\). Primary provenance is Smith–Smolin–Winter, arXiv:quant-ph/0607039v3, Section IV, Eq. (35); the prior project archive reconstructs it directly with a flagged antidegradable comparison in Round12 `coverage/PPT_METHOD_GAP.md`, Eq. (P15), or Round11 `leakage/PROOFS.md`, Section 9. For every input, \(I_c(\sigma,K)\le Q(K)\le nQ(\mathcal N_p)\); also \(I_c(\sigma,K)\le S(\sigma)\), whence \(t_K(\sigma)\le I_c(\sigma,K)\). Consequently

\[
a_n\le n(1-4p),\qquad
t_K(A|Q)_\Phi\ge\log d_n-2n(1-4p),
\]

\[
\boxed{t_K(A|Q)_\Phi-a_n\ge\log d_n-3n(1-4p).}
\tag{C29}
\]

On the already inherited interval \(I_*\)=[1999/8000,19999/80000]⊂(0,1/4), 1−4p≤1/2000. Combining (C23) and (C29) yields a lower bound 1997n/2000−2log(n+1), which is linear for large n.

This is a scope obstruction, not a positive joint-gain counterexample: Φ itself is a pure joint input with score zero. It shows precisely why one cannot copy the classical factorization proof, condition on the other quantum channel's output, and then replace that conditional score by \(a_n\). A further property of the relevant nearoptimizers, or an explicitly paid residual, is indispensable.

## 5. Coverage: rate-nearoptimality does not imply approximate classicality

The following actual-model example prevents overinterpreting (C13).

Fix p and any sequence of even n→∞. Choose even s=s(n)→∞ with s/n→0 and let ℓ=n−s. The physical product of two singlets is a singlet, hence there is a natural isometric embedding

\[
A_s\otimes A_\ell\hookrightarrow A_n
\tag{C30}
\]

on each local side. Let \(\sigma_\ell\) maximize \(a_\ell\), and define the lawful mixed input

\[
\tau_n=\Phi_{A_s^{(1)}A_s^{(2)}}\otimes\sigma_\ell^{(1)}\otimes\sigma_\ell^{(2)}
\quad\text{on }A_n\otimes A_n.
\tag{C31}
\]

The first factor is pure, so its score through \(K_s\)⊗\(K_s\) is zero for every p. On the product singlet subspace the physical channel is exactly the tensor product of the s- and ℓ-site channels. Entropy additivity gives

\[
t_{12,n}(\tau_n)=2a_\ell.
\tag{C32}
\]

By inherited superadditivity and R=lim \(a_n\)/n, one has \(a_m\)/m≤R for every m, and \(\widetilde a_n^{(2)}\le a_{2n}\le2nR\). Thus

\[
0\le\widetilde a_n^{(2)}-t_{12,n}(\tau_n)
\le2nR-2a_\ell
=2sR+2\ell\left(R-\frac{a_\ell}{\ell}\right)=o(n).
\tag{C33}
\]

So \(\tau _n\) is rate-nearoptimal: its absolute gap need not vanish, but its gap divided by n does.

For any separable state \(\omega\) across \(A_n:A_n\), its local compression onto the product subspace in (C30), followed by discarding \(A_\ell\), produces a positive separable subnormalized state on \(A_s:A_s\) with trace at most one. Equivalently, define a physical projector \(F\) that tests the encoded maximally entangled factor and is zero on the orthogonal complement of the product subspace. For a product local vector, local compression and partial trace give positive subnormalized states \(\alpha_s\) and \(\beta_s\) on \(A_s\), each of trace at most one. The expectation is
\[
\operatorname{Tr}[\Phi(\alpha_s\otimes\beta_s)]
=\operatorname{Tr}(\alpha_s^T\beta_s)/d_s
\le\operatorname{Tr}(\alpha_s)\operatorname{Tr}(\beta_s)/d_s
\le1/d_s.
\]
Convexity then gives

\[
\operatorname{Tr}(F\tau_n)=1,\qquad \operatorname{Tr}(F\omega)\le1/d_s.
\tag{C34}
\]

The variational characterization of trace distance now yields

\[
\boxed{\inf_{\omega\ {\rm separable}}\tfrac12\|\tau_n-\omega\|_1\ge1-1/d_s\longrightarrow1.}
\tag{C35}
\]

Every CQ state is separable, so the same lower bound applies to every possible basis and every CQ approximation. Nevertheless, external local comparison pays \(\tau_n\) exactly: replace the entangled \(A_s:A_s\) factor by arbitrary local pure singlets \(|\alpha\rangle\) and \(|\beta\rangle\), retaining \(\sigma_\ell\) on each side. The legal local states have scores \(a_\ell\) and \(a_\ell\), so their sum equals (C32).

This example shows why the correct structural target should permit removing or paying for score-neutral entangled factors before demanding a classical description. It does **not** refute a structural theorem for absolute \(\epsilon _n\)-nearoptimizers with \(\epsilon _n\)→0, nor the proposed external-local compensation. A proof that uses only normalized nearoptimality to assert \(\delta _n\)→0 in (C11) would be false.

### 5.1 The Round12 all-subcode family is also almost maximally far from separable

The inherited Round12 family \(P_m\) has every normalized vector |ψ⟩ in its range supported on \(C^{2^m}\)⊗\(C^{2^m}\), with S(\(\psi _1\))≥m−3. If q is its largest Schmidt probability, elementary entropy maximization with that largest probability gives

\[
S(\psi_1)\le h_2(q)+(1-q)\log(2^m-1)\le1+(1-q)m.
\]

Thus \(q\le4/m\). For a unit product vector \(|uv\rangle\), if \(P_m|uv\rangle\ne0\), put \(|\psi\rangle=P_m|uv\rangle/\|P_m|uv\rangle\|\). Then

\[
\langle uv|P_m|uv\rangle=|\langle uv|\psi\rangle|^2\le q\le4/m.
\tag{C36}
\]

Product vectors outside the supporting \(C^{2^m}\) factors only reduce the expectation. Therefore every separable ω on the full \(A_n\):\(A_n\) obeys Tr(\(P_m\omega\))≤4/m. Since Tr(\(P_m\pi _{P_m}\))=1,

\[
\boxed{\inf_{\omega\ {\rm separable}}\tfrac12\|\pi_{P_m}-\omega\|_1\ge1-4/m.}
\tag{C37}
\]

The family is externally paid by inherited local codes, so this does not refute a hybrid scheme that first screens such inputs using external baselines. It does exclude an unqualified approximate-CQ coverage claim even for the already studied positive-score physical family.

## 6. What remains for the final tight bound

The noncircular quantity supplied by this branch is the actual residual in (C3), or the explicit class upper bound (C13), with explicit legal local states. The branch has not connected that residual to the mirror improvement V from A, nor shown that it has an effective summable tail over all nearoptimizers. There is no newly certified final capacity interval.

An actionable combined target is: after any **paid** removal or replacement of structures such as (C31), either produce (C13) with a summable normalized error, or bound the surviving signed conditional-information residual by \(C_nV\)+\(r_n\) using the true weighted channel. The word “paid” matters: an exact entropy identity, a concave envelope at Ω, or conditioning on a quantum output does not supply this theorem.

This retains the advantage of the Gaussian concave-envelope viewpoint—study extremizers and factorization—while identifying the missing quantum inequality rather than assuming it.
