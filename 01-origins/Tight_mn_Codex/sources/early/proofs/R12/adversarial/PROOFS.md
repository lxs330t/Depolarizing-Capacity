# Round 12 D: an actual all-partition gap of marginal-driven certificates

Status: the principal theorem below is an obstruction to a specified proof template, **not** a counterexample to M. On the very same family M holds with remainder zero by explicit existence of external local comparison codes. The noisy channel, full references, and exact growing-radius KL constraints are retained. No internal noise point is a final criterion.

All logarithms are base two, except `ln` and exponential functions `exp`.

## 1. Primary literature and division of responsibility

The following primary texts were opened and their relevant statements inspected.

1. P. Hayden, D. W. Leung, A. Winter, *Aspects of generic entanglement*, https://arxiv.org/pdf/quant-ph/0407049, Theorem IV.1, equations (7)--(9), pp. 9--10. This supplies the quantitative Haar-subspace minimum-entanglement event used in Section 4. This is an imported known theorem, not a claim of new concentration theory.
2. P. Hayden, M. Horodecki, A. Winter, J. Yard, *A decoupling approach to the quantum capacity*, https://arxiv.org/pdf/quant-ph/0702005, Theorems I--II, Lemma 3.1, and proof of Theorem I, pp. 3--9. Section 3 below reconstructs the special maximally mixed-input Haar decoupling argument, including explicit typicality constants. The full-reference error is not replaced by a classical label.
3. Calderbank and Shor, *Good quantum error-correcting codes exist*, https://arxiv.org/abs/quant-ph/9512032, is primary context for positive-rate codes. No stabilizer theorem or asymptotic threshold from it is imported into the proof below.

The actual four-spin seed is proved independently by B in `../local_codes/PROOFS.md` and its standard-library exact certificate `../local_codes/certify_k4_spectrum.py`. The extraction of an exact-KL subcode with score loss `g(B)` is the explicitly inherited Round 10 theorem stated in the shared target. We do not relabel this inherited theorem as a new result.

## 2. Statement: the actual family and the exact scope of the gap

Let

\[
 I_0=[11/100,3/25],\qquad C_p=K_{4,p},\qquad \Omega=I_2/2.
\]

The complete four-spin singlet space has dimension two. B proves, on the **whole** interval,

\[
 J_p:=I_c(\Omega,C_p)>1/3,
 \qquad t_{C_p}(\Omega)=2J_p-1<-1/8.                 \tag{D2.1}
\]

Put `n=4m`. There are actual joint exact-\(k_n\) flat codes

\[
 P_m\subseteq (A_4^{\otimes m})\otimes(A_4^{\otimes m})
 \subseteq A_n\otimes A_n,
\]

independent of `p` within `I_0`, such that for every sufficiently large integer `m`, uniformly in `p∈I_0`,

\[
 \frac m{16}\le t_{K_{n,p}^{\otimes2}}(\pi_{P_m})
 \le\log\operatorname{rank}P_m\le\frac m8.          \tag{D2.2}
\]

Every nonzero subprojection `P'≤P_m` has local marginal states `τ_i=Tr_other(P'/rank P')` satisfying

\[
 S(\tau_i)\ge m-3,
 \qquad t_{K_{n,p}}(\tau_i)\le-\frac m8+9<0.        \tag{D2.3}
\]

Thus, for **every** orthogonal partition `P_m=⊕_j P_j`, the previously used marginal-plus-pure local lower certificate

\[
 u_j^{\rm mar}=\max\{0,\ t_K(\tau_{j,1})+t_K(\tau_{j,2})
                 -2c_{d_n}-2g(B_{n,k_n})\}
\]

equals zero on every block. Its exact signed partition budget, retaining the actual Bob and environment Holevo terms, is

\[
\begin{aligned}
 \sum_j\lambda_j[t_{12}(\pi_{P_j})-u_j^{\rm mar}]
   +2\chi_B-2\chi_E-H(J)
 &=t_{12}(\pi_{P_m})-\sum_j\lambda_j u_j^{\rm mar}\\
 &=t_{12}(\pi_{P_m})\ge m/16=n/64.                 \tag{D2.4}
\end{aligned}
\]

Optimizing over **all** such partitions cannot remove this linear budget.

On the other hand there exist legal local exact-\(k_n\) codes `Q_m⊂A_4^{⊗m}⊂A_n`, likewise chosen uniformly for `I_0`, with

\[
 2t_{K_{n,p}}(\pi_{Q_m})\ge m/8
 \ge t_{K_{n,p}^{\otimes2}}(\pi_{P_m}).             \tag{D2.5}
\]

Consequently M holds with `r=0` on this family. The obstruction concerns **marginal-driven** scores (and the explicitly coarsened product-reference test in Section 7). The exact partition identity with arbitrary legal external comparison scores has no asserted gap; taking the external codes (D2.5) immediately pays it.

## 3. Self-contained Haar coding estimate at the maximally mixed input

### 3.1 One-shot Haar second moment

Let a pure state `|ψ〉^{ABE}` have input-reference dimension `D`. Fix a rank-`s` row-isometry `P:A→R` and choose Haar `U∈U(D)`. Write

\[
 V=\sqrt{D/s}\,PU,
 \qquad X^{RE}=(V\otimes I)\psi^{AE}(V^\dagger\otimes I).
\]

The argument in this paragraph applies also to a positive unnormalized `ψ^{AE}`. Its expectation is `π_R⊗ψ^E`. By Haar twirling of two copies,

\[
 \mathbb E(V^\dagger\otimes V^\dagger)F_R(V\otimes V)
 =\frac{D(D-s)}{s(D^2-1)}I
  +\frac{D(sD-1)}{s(D^2-1)}F_A.                   \tag{D3.1}
\]

To check the coefficients without a representation-theory shortcut, before multiplying by `(D/s)^2` the twirled operator has traces `s` and, after multiplying by `F_A`, `s²`. The only two invariant operators are `I,F_A`; solving these two linear equations gives (D3.1). The swap trick then yields

\[
\begin{aligned}
 \mathbb E\|X-\pi_R\otimes\psi^E\|_2^2
 &=\frac{1-Ds}{s(D^2-1)}\operatorname{Tr}(\psi^E)^2
   +\frac{D(sD-1)}{s(D^2-1)}\operatorname{Tr}(\psi^{AE})^2\\
 &\le\operatorname{Tr}(\psi^{AE})^2.              \tag{D3.2}
\end{aligned}
\]

The first coefficient is nonpositive; the second is at most one because `s≤D`. Cauchy--Schwarz for trace norm on `R⊗supp ψ^E`, followed by Jensen, proves

\[
 \mathbb E\|X-\pi_R\otimes\psi^E\|_1
 \le\sqrt{s\,\dim E\,\operatorname{Tr}(\psi^{AE})^2}. \tag{D3.3}
\]

The degenerate `D=1` case is trivial and is not used below.

For every Hermitian `Z` the same Haar map also obeys

\[
 \mathbb E\|VZV^\dagger\|_1
 \le\mathbb E\operatorname{Tr}(V|Z|V^\dagger)
 =\|Z\|_1,                                        \tag{D3.4}
\]

because `EV†V=I`. This is used to transfer a typicality approximation back to the actual channel, without changing the encoder.

### 3.2 Typical projection with explicit constants

Fix the stronger endpoint `p_+=3/25` and a Stinespring purification `|ψ〉^{ABE}` for `C=C_{p_+}` at `Ω`. Then `dim A=2`, `dim B=16`, and the positive support of `E` has rank 32. Indeed the `RB` output is strictly positive, because the physical replacement probability is

\[
 q=4p_+/3=4/25,
\]

and the branch replacing all four physical qubits contributes `q⁴ I_{32}/32`. Hence every positive `E` eigenvalue is at least `q⁴/32=8/390625`; every `B` eigenvalue is at least `q⁴/16`. The surprisal `−log λ` on either support has range less than 16, since `390625/8<2^16`.

For `L` copies choose `δ=1/32` and spectral typical projections `Π_B,Π_E` with total surprisal within `Lδ` of its expectation. Hoeffding's scalar inequality applied to their eigenvalue distributions gives

\[
 \epsilon_B,\epsilon_E\le 2\exp[-2L\delta^2/16^2].  \tag{D3.5}
\]

Their joint action is a **single projection on the pure vector**,

\[
 |\psi_\delta\rangle=(I_A\otimes\Pi_B\otimes\Pi_E)|\psi\rangle^{\otimes L}.
\]

No projected or normalized state is assumed to be an actual channel input. The projections commute, their loss is at most `ε_B+ε_E`, and

\[
 \|\psi^{\otimes L}-\psi_\delta\|_1
 \le2\sqrt{\epsilon_B+\epsilon_E}
 \le4\exp[-L/262144]=:\gamma_L.                   \tag{D3.6}
\]

Here both symbols denote pure-state density operators, the second one possibly subnormalized. On the typical supports,

\[
 \dim E_\delta\le2^{L(S(E)+\delta)},\qquad
 \operatorname{Tr}(\psi_\delta^{AE})^2
 =\operatorname{Tr}(\psi_\delta^B)^2
 \le2^{-L(S(B)-\delta)}.                           \tag{D3.7}
\]

For the last inequality, tracing the `E` projection is order dominated by tracing identity. Consequently `ψ_δ^B≤Π_B ψ_B^{⊗L} Π_B`, whose maximal eigenvalue is at most the displayed typical bound; `Tr ψ_δ^B≤1` then bounds purity. This avoids the false assertion that a noncommuting marginal projection preserves eigenvectors.

Now let the code be a Haar random `s=2^{⌊LR⌋}` dimensional subspace of the **full** input `(C²)^{⊗L}`. Since the unprojected input is exactly maximally mixed, its encoded purification has norm exactly one for every `U`; no state-dependent renormalization occurs. Apply (D3.3) to the cut pure vector, and (D3.4), (D3.6) to the two approximation terms. This gives the actual complete-reference estimate

\[
 \mathbb E_U\|\rho_U^{RE}-\pi_R\otimes(\psi^E)^{\otimes L}\|_1
 \le8e^{-L/262144}+2^{-L(J_{p_+}-2\delta-R)/2}.      \tag{D3.8}
\]

For global rate `R_g=1/16` and local rate `R_l=1/8`, (D2.1) implies respectively

\[
 v_g(L)=8e^{-L/262144}+2^{-5L/48},\qquad
 v_l(L)=8e^{-L/262144}+2^{-7L/96}.                  \tag{D3.9}
\]

Set `η_g(L)=sqrt(v_g(L))`, `η_l(L)=sqrt(v_l(L))`. Markov's inequality shows that the actual trace-norm decoupling error is at most `η` with probability at least `1−η`. Both error functions are explicit and exponentially decreasing. For `L≥2^24`, they are below `1/4096`: use `L/262144≥64`, `e^{-64}<2^{-64}` and each binary-exponential term directly.

### 3.3 From trace-norm decoupling to the score

The actual input code is `ρ=P/s≤(2^L/s)Ω^{⊗L}`. Thus the actual environment output is supported inside `supp(ψ_E)^{⊗L}`, of dimension `32^L=2^{5L}`. This is a support statement for the true complement, not a deletion of its information. If the full-reference trace-norm distance in (D3.8) is at most `η≤1/2`, entropy continuity on `E` and `RE` gives, conservatively,

\[
 \delta_C(P)=I(R:E)
 \le\eta(\log s+10L)+2h_2(\eta)
 \le11L\eta+2h_2(\eta).                           \tag{D3.10}
\]

The exact reference marginal is `π_R`, and the comparison is the product with the fixed full-input environmental state. Its mutual information is zero. The factor `η` above is a safe upper bound on the half trace distance. Therefore

\[
 t_{C^{\otimes L}}(\pi_P)
 \ge\lfloor LR\rfloor-22L\eta-4h_2(\eta).         \tag{D3.11}
\]

This derives the needed flat-code score directly; no diamond-norm recovery conclusion is being assumed.

## 4. Intersect coding with the all-vector high-entanglement event

For the global code take `L=2m`, `R=1/16`, so its raw dimension is

\[
 s_m=2^{\lfloor m/8\rfloor}.
\]

Across the `m:m` logical split each half has dimension `d=2^m`. Theorem IV.1 of Hayden--Leung--Winter, with `α=1`, gives probability at least `1−β_m` that every unit vector in the random code has marginal entropy at least

\[
 m-1-1/\ln2>m-3,                                 \tag{D4.1}
\]

where the quantitative failure bound, valid whenever the right side is nonvacuous, can be upper bounded by

\[
 \beta_m\le
 \exp\!\left[2s_m\ln(15m)-\frac{4^m-1}{320m^2}\right]. \tag{D4.2}
\]

The general net proof in their equation (9) applies to our smaller dimension `s_m`; the dimension cap in their equation (7) is satisfied for all sufficiently large `m`. Their notation takes `exp` to base two: converting its negative exponent to a natural exponential cancels the factor `ln2` in the denominator. The denominator is then `32π²<320`, which justifies the conservative constant in (D4.2). In particular `m≥64` makes the exponent less than `−3`: it suffices to check `4^m−1≥320m²(30ms_m+3)`, using `ln(15m)≤15m`; the inequality at `m=64` is immediate by integer powers and persists by induction (the left exponential grows by four per step, while the polynomial times `s_m` grows by at most `2(65/64)^3<4`). Thus `β_m<1/8` on that range. The dimension cap follows already from `1753m³s_m<4^m`, checked at 64 and preserved by the same comparison.

For `m≥2^24`, Markov's coding failure probability `η_g(2m)` is below `1/4096`. Its sum with the entanglement failure probability is less than one. There exists a **single** raw subspace `S_m` with both (D3.11) at `p_+` and (D4.1). Randomness here proves existence of a deterministic encoder; no shared random resource is supplied to the protocol.

Every mixed state supported in `S_m` also has each marginal entropy at least `m−3`: decompose it spectrally into pure vectors in `S_m`, then use concavity of entropy.

## 5. Exact growing-radius correction and negative marginal scores

Apply the inherited near-score exact-KL extraction to the actual physical raw joint code. All its vectors lie in `A_4^{⊗m}⊗A_4^{⊗m}⊂A_n⊗A_n`. There is a subprojection `P_m≤P_{S_m}` correcting all total physical errors of weight at most `k_n` and satisfying

\[
 t_{12,p_+}(\pi_{P_m})
 \ge\lfloor m/8\rfloor
   -44m\eta_g(2m)-4h_2(\eta_g(2m))-g(B_{2n,k_n}).  \tag{D5.1}
\]

The extraction does not erase the all-vector entropy property, because it selects a subspace. The relevant explicit inherited estimate may be relaxed to

\[
 g(B_{2n,k_n})\le\sqrt n/2+2\log(n+1)+3/2.        \tag{D5.2}
\]

Indeed `B≤(2k_n+1)(6n)^{2k_n}`, `g(B)≤2log B+log e`, and the definition of `k_n` gives `4k_n log(6n)≤sqrt n/2`. With `n=4m`, `m≥2^24`, use `log m≤sqrt m` to bound (D5.2) by `3sqrt m+15/2≤m/1024`; the ratio on the left divided by `m` decreases and the last inequality holds at `m=2^24`. Also `h₂(η)≤η log(e/η)≤27/8192` for `η≤1/4096`. Then (D5.1) is at least `m/16`; these rational constants are independently replayed in the certificate. The upper bound is `t≤S=log rank≤log s_m≤m/8`.

For smaller physical noise `p≤p_+`, the endpoint channel is a Bob postprocessing of the channel at `p`: its Pauli shrink factors multiply, with degradation factor `η(p_+)/η(p)∈[0,1]`. Coherent information cannot increase under Bob postprocessing. Hence the same code obeys the lower bound throughout `I_0`.

Now consider **any** nonzero `P'≤P_m`. Its marginal states are supported in `A_4^{⊗m}` and have entropy at least `m−3`. On that input space, `C_p^{⊗m}` is irreducibly covariant under the product group `S_4^m`. The inherited relative-entropy identity thus applies with reference `Ω_m=I/2^m`:

\[
 t_{C_p^{\otimes m}}(\tau)-m t_{C_p}(\Omega)
 =D_A-2D_B+2D_E\le3D_A,
 \qquad D_A=m-S(\tau)\le3.                        \tag{D5.3}
\]

Every output support is compatible because `τ≤2^m Ω_m`. Consequently

\[
 t_{K_{n,p}}(\tau_i)
 =t_{C_p^{\otimes m}}(\tau_i)
 \le-m/8+9.                                      \tag{D5.4}
\]

This is where covariance has a precise role: high marginal entropy forces proximity in **relative entropy score**, without claiming trace-norm proximity to `Ω_m`.

## 6. All-partition failure and external-code success

For every orthogonal subcode partition, (D5.4) implies `u_j^mar=0`. The exact entropy-of-mixture identity is

\[
 t(\pi_P)=\sum_j\lambda_j t(\pi_{P_j})
      +2\chi_B-2\chi_E-H(J).                     \tag{D6.1}
\]

The reference used to define each component score is its full purification; `J` is only the ensemble label in this identity. Inserting `u_j=0` proves (D2.4). Arbitrarily many subspaces, negative component scores, and exact rather than upper-bounded Holevo terms do not help this marginal-driven certificate.

To produce external comparisons, take a Haar local code for `C_{p_+}^{⊗m}` at `R_l=1/8`. The estimate (D3.11) guarantees a deterministic raw code with

\[
 t_{C_{p_+}^{\otimes m}}(\pi_{Q_{\rm raw}})
 \ge\lfloor m/8\rfloor-22m\eta_l(m)-4h_2(\eta_l(m)).
\]

Extract a physical exact-`k_n` local subcode with loss `g(B_{n,k_n})`. For sufficiently large `m` (the same explicit lower cutoff `2^24` suffices),

\[
 2t_{K_{n,p}}(\pi_{Q_m})\ge m/8
 \ge t_{12,p}(\pi_{P_m}),\qquad p\in I_0.         \tag{D6.2}
\]

The channel with the worst noise is used once to choose each code; monotonicity then makes the statements uniform. These external local codes are legitimate singlet codes and use the same `k_n`, rather than a convenient shorter-block radius. They need not be subspaces of either marginal support or of the joint code.

Thus the quantum information is hidden from the marginal-score template, while a fresh local encoding can transmit enough information to pay the joint score. This is a quantified need for **reoptimization**, not evidence of a larger asymptotic capacity.

## 7. A second precise limitation: the coarsened product-reference bound

For any `P'≤P_m`, write `D'=rank P'`. From the marginal entropies,

\[
 I(A_1:A_2)_{\pi_{P'}}\ge2m-6-\log D'
 \ge15m/8-6.                                     \tag{D7.1}
\]

Every support-compatible product reference satisfies

\[
 D(\pi_{P'}\Vert\sigma_1\otimes\sigma_2)
 =I(A_1:A_2)+D(\tau_1\Vert\sigma_1)+D(\tau_2\Vert\sigma_2)
 \ge I(A_1:A_2).                                 \tag{D7.2}
\]

Therefore the previously derived error budget `3D+ζ_1+ζ_2+normal-form-cost` is always at least `45m/8−18` on every block, even though actual optimized gain is nonpositive on the full family. If that inequality is used alone to infer a local lower guarantee from the observed joint score, the guarantee is nonpositive: `t(P')≤log D'≤m/8` and `ζ_i,c,g≥0`. This does **not** exclude a reference library whose explicitly certified local codes already have positive scores, nor a stronger estimate retaining favorable relative-entropy terms. The scope is the coarse `3D+ζ` error test.

The coarsened low-MI estimate also cannot repair this family: `3I_A≥45m/8−18>t(P')` for large `m`, so `min{t(P'),3I_A+cost}=t(P')`; it reduces to the same exact budget (D2.4).

## 8. Exact full error algebra is always full: center-based reduction alone is vacuous

Let `T:C^D→(C²)^{⊗L}` be any isometry, including an actual singlet code embedding. Physical Pauli strings `U_μ` form a linear basis of `M_{2^L}`. For an arbitrary logical matrix `X∈M_D`, the physical matrix `TXT†` has a Pauli expansion. Compressing it gives

\[
 X=T^\dagger(TXT^\dagger)T
   \in\operatorname{span}\{T^\dagger U_\mu T\}_\mu.
\]

Thus

\[
 \operatorname{span}\{T^\dagger U_\mu T\}_\mu=M_D.  \tag{D8.1}
\]

For `0<p<1`, every Pauli noise weight is strictly positive; multiplying basis elements by their weights does not change this exact span. Its generated unital *-algebra is `M_D`, whose commutant and center are scalar. Compression itself is not multiplicative, and the conclusion is about the complete span/generated algebra, not a homomorphism.

No nontrivial exact central decomposition can therefore be inferred solely from keeping all error operators. Exact low-weight KL constraints remain nontrivial because they restrict a **truncated** operator system. Any useful full-noise decomposition must use quantitative weights, approximate commutation, singular spectra, entropy, or another controlled structure. Equation (D8.1) does not prohibit those routes.

## 9. What this changes for the main target

The all-code M and the final rate remain open. What is now closed is a concrete logical alternative: the failure of an all-code proof through marginal-driven partition coverage is an actual theorem, even on positive-score exact-`k_n` codes and even if the partition search were unlimited. Increasing partition complexity alone cannot fix that method. A successful proof must supply genuinely better external local codes on some inputs, or exploit an operator/leakage estimate outside the discarded marginal/reference template.

All final constants rely on strict interval seed margins, not on a single sampled `p`. The random-code existence proof is quantitative and deterministic after selection, but is not an efficient encoder search or an improved known capacity rate.
