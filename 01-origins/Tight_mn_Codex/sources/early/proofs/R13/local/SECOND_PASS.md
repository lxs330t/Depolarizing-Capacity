# C second pass: local reencoding of a quantum correlated core

**Outcome.** There is a useful exact conditional lemma beyond CQ inputs. It permits arbitrary local code isometries, constructs legal external local inputs, removes a pure spectator exactly when its output correlations do not involve the data references, and leaves an explicit signed quantum residual in the general case. It does not show that every unpaid support-stationary optimizer has the required representation or that its residual is small.

This pass uses only the entropy chain rule, conditional-entropy concavity, and mutual-information data processing. The relevant primary context is Geng–Nair/Nair concave-envelope factorization (classical conditioning), and Hirche–Rouzé–Stilck França's distinction between classical and complete quantum comparisons; sources are listed in LITERATURE.md. No classical factorization theorem is imported as a quantum theorem.

All logarithms are base 2. \(K_i\) is the actual local \(K_{n,p}\), including its full physical embedding. Every quantum input below is prepared on the same \(A_n\) as in the main problem.

## S1. Arbitrarily encoded pure core: exact lawful local witnesses

Suppose that an input is supplied in the form

\[
\tau=(U_1\otimes U_2)
  (\omega_{C_1C_2}\otimes\sigma_{D_1}\otimes\sigma_{D_2})
  (U_1\otimes U_2)^\dagger,
\tag{S1}
\]

where ω is pure, \(U_i:C_i\otimes D_i\to A_n\) are local isometries, and \(\sigma _{D_i}\) are arbitrary mixed states. The \(U_i\) may mix the core and data in any way. In particular we do **not** assume that \(K_i\circ Ad_{U_i}\) factorizes over \(C_i\) and \(D_i\), or that \(U_i\) is a physical permutation.

Let \(R_i\) purify \(\sigma _{D_i}\). Since ω is pure, the independent pair \(R_1R_2\) is the entire purification reference of τ. Send the encoded input through the actual \(K_1\)⊗\(K_2\) and call its reference/output state \(\Omega _{R_1R_2B_1B_2}\). Define the data coherent information

\[
\iota_i=-S(R_i|B_i)_\Omega,
\qquad
\Lambda=I(R_1B_1:R_2B_2)_\Omega-I(B_1:B_2)_\Omega.
\tag{S2}
\]

The distinction in terminology is essential: the full local input marginal contains the mixed core \(\omega _{C_i}\). The quantity \(\iota _i\) uses only its data reference \(R_i\) and need not equal \(I_c\) of that mixed local input with a full purification. We will compare it with actual fully purified inputs next.

Diagonalize each core marginal,

\[
\omega_{C_i}=\sum_j q_{ij}|\alpha_{ij}\rangle\langle\alpha_{ij}|,
\quad q_{ij}>0,
\]

and prepare the finite list of genuine local inputs

\[
\xi_{ij}=U_i
 (|\alpha_{ij}\rangle\langle\alpha_{ij}|\otimes\sigma_{D_i})U_i^\dagger.
\tag{S3}
\]

The reference \(R_i\) now purifies each whole input \(\xi _{ij}\), because its core is pure. Thus

\[
t_{K_i}(\xi_{ij})=-2S(R_i|B_i)_{ij}-S(\sigma_{D_i}).
\tag{S4}
\]

Introduce a proof-only classical label \(J_i\) for the list (S3), and define

\[
c_i=I(J_i:R_i|B_i)\ge0.
\tag{S5}
\]

Its unflagged average \(R_iB_i\) state is exactly the \(R_iB_i\) marginal of Ω. Conditional entropy gives the exact identity

\[
\begin{aligned}
c_i&=S(R_i|B_i)_\Omega
 -\sum_jq_{ij}S(R_i|B_i)_{ij},\\
\sum_jq_{ij}t_{K_i}(\xi_{ij})
&=2\iota_i+2c_i-S(\sigma_{D_i}).
\end{aligned}
\tag{S6}
\]

Select a greatest-score member \(\xi _i^{\rm ext}\) of each finite list. It follows that the two legal, fully purified local comparison inputs have total score

\[
u=\sum_i t_{K_i}(\xi_i^{\rm ext})
\ge2\iota_1+2\iota_2+2c_1+2c_2
 -S(\sigma_{D_1})-S(\sigma_{D_2}).
\tag{S7}
\]

A fixed pure state can replace a negative-score member to increase u further. The list and its output matrices are explicit from ω,\(U_i\),\(\sigma _i\). As in C13, a finite interval search can select a score within any prescribed ζ>0 of the best, adding ζ to the eventual residual. No local optimizer oracle or free transmitted label is used.

The joint input entropy is \(S(\sigma _{D_1})+S(\sigma _{D_2})\). The complete reference is \(R_1R_2\), so

\[
t_{K_1\otimes K_2}(\tau)
=-2S(R_1R_2|B_1B_2)_\Omega
 -S(\sigma_{D_1})-S(\sigma_{D_2}).
\tag{S8}
\]

Expanding four entropies gives

\[
-S(R_1R_2|B_1B_2)+S(R_1|B_1)+S(R_2|B_2)=\Lambda.
\tag{S9}
\]

Combining (S7)–(S9) proves the promised direct output-score comparison:

\[
\boxed{
t_{K_1\otimes K_2}(\tau)-u
\le2[\Lambda-c_1-c_2].
}
\tag{S10}
\]

This is a genuine external reencoding statement. The nonnegative \(c_i\) quantify an actual local gain obtained by choosing a pure core component. They can compensate a quantum joint advantage even when the raw marginal score is negative.

### S1.1 An explicit upper bound in terms of core entropy

There is a useful exact expansion

\[
\Lambda=I(R_1:B_2|B_1)+I(B_1:R_2|B_2)
 +I(R_1:R_2|B_1B_2)\ge0.
\tag{S11}
\]

Before local encoding/noise, the two laboratories \(R_1D_1C_1\) and \(R_2D_2C_2\) have mutual information \(I(C_1:C_2)_\omega\). Local isometries and channels, followed by local discarding, therefore give

\[
I(R_1B_1:R_2B_2)\le I(C_1:C_2)_\omega
=2S(\omega_{C_1}).
\tag{S12}
\]

As \(I(B_1:B_2)\ge 0\) and \(c_i\ge 0\), (S10) implies

\[
\boxed{
t_{12}(\tau)\le u+4S(\omega_{C_1})
\le u+4\log\chi,
}
\tag{S13}
\]

where χ is the Schmidt rank of the pure core. The exact residual (S10) can be much smaller than this entropy budget.

For example, if a certified representation has \(\chi \le n^c\), the bound costs at most \(4c log n\), regardless of how entangled the physical input looks or how \(U_i\) mix its local logical factors. This is beyond approximate-CQ comparison. It remains a class theorem because a representation with polynomial χ has not been established for all unpaid nearoptimizers.

### S1.2 Pure spectators are eliminated without an entropy-of-entanglement penalty

Suppose \(K_i\circ Ad_{U_i}\) actually factorizes into a core channel and a data channel. Then Ω is a tensor product of its correlated core outputs and the independent data/reference outputs. In that case

\[
I(R_1B_1:R_2B_2)=I(B_{C_1}:B_{C_2})
=I(B_1:B_2),\qquad c_1=c_2=0.
\tag{S14}
\]

Thus Λ=0 and (S10) pays the input exactly, even if the core has volume-law entanglement and its distance from every separable state tends to one. This includes C31. It also includes a pure joint state with no data factors, since \(R_1\) and \(R_2\) are then trivial. Therefore the conditional lemma avoids the false demand that raw rate-nearoptimal inputs be approximately classical.

For arbitrary local \(U_i\), however, Λ measures core correlations that have become correlations involving the data references. There is no proved inequality forcing \(\Lambda \le c_1+c_2\) on all support-stationary inputs. That is the precise surviving quantum part.

## S2. Mixed correlated core, with the full additional reference paid

Now allow arbitrary mixed \(\omega _{C_1C_2}\) in (S1), purified by \(R_0\). The full reference of the joint input is \(R_0R_1R_2\). Keep the same Ω,\(\iota _i\),Λ,\(c_i\) and the same legal local witnesses (S3), tracing out \(R_0\) only when defining the displayed data-reference marginal.

The input entropy is S(ω)+\(S(\sigma _{D_1})+S(\sigma _{D_2})\). The conditional-entropy chain rule gives

\[
\begin{aligned}
I_c(\tau,K_1\otimes K_2)
&=-S(R_0R_1R_2|B_1B_2)\\
&=-S(R_1R_2|B_1B_2)
 -S(R_0|R_1R_2B_1B_2).
\end{aligned}
\]

Hence exactly the same local construction proves

\[
\boxed{
t_{12}(\tau)-u
\le2[\Lambda-c_1-c_2]+J_0,
\quad
J_0=-2S(R_0|R_1R_2B_1B_2)-S(\omega).
}
\tag{S15}
\]

The Araki–Lieb inequality implies \(-S(R_0|Q)\le S(R_0)=S(\omega )\), so \(J_0\le S(\omega )\). Mutual-information data processing still gives \(I(R_1B_1:R_2B_2)\le I(C_1:C_2)_\omega\). Consequently

\[
\boxed{
t_{12}(\tau)\le u+2I(C_1:C_2)_\omega+S(\omega).
}
\tag{S16}
\]

In particular, a known mixed-core representation with
\(2I(C_1:C_2)+S(\omega )=O(log n)\) yields a summable normalized class bound. Dropping \(R_0\) from (S15) would be an incorrect purification reduction; the term \(J_0\) is precisely its correction.

If the physical channel factorizes into core and data channels, \(\Lambda =c_1=c_2=0\) and \(J_0\) equals the actual joint core score \(t_{core}(\omega )\). This recovers the elementary core-plus-independent-data comparison and shows that a mixed core generally cannot be removed for free.

## S3. Approximate representations and exact-KL local comparisons

If the actual input τ is within trace distance δ≤1/2 of a state η with representation (S1), C12 gives the additional cost

\[
|t_{12}(\tau)-t_{12}(\eta)|\le14n\delta+5h_2(\delta).
\]

For a pure core, the fully explicit result is therefore

\[
\boxed{
t_{12}(\tau)\le u+4\log\chi+14n\delta+5h_2(\delta)+\zeta.
}
\tag{S17}
\]

The more accurate residual \(2[\Lambda -c_1-c_2]\) may replace \(4log\chi\). The mixed-core version replaces it by the signed S15 expression or by the upper budget \(2I(C_1:C_2)+S(\omega )\).

The local \(\xi _i^{\rm ext}\) are actual states on \(A_n\). If the original flat exact-KL formulation is required, apply C14–C17: add \(2log(1+ln d_n)+2g(B_{n,k_n})\) to the residual and obtain legal flat exact-\(k_n\) local codes. All these errors are explicit; the new comparison did not assume that arbitrary logical \(U_i\) preserve a physical product decomposition.

## S4. Coverage and the precise remaining obstruction

The pure-core class (S1) is not a universal normal form for bipartite mixed inputs. For a pure core of Schmidt rank χ, restrict \(C_i\) to its support and \(D_i\) to the support of \(\sigma _i\). An isometry requires \(\chi  rank(\sigma _i)\le d_n\) on each side. Therefore

\[
\operatorname{rank}\tau=\operatorname{rank}(\sigma_1)\operatorname{rank}(\sigma_2)
\le d_n^2/\chi^2.
\tag{S18}
\]

In particular a full-rank entangled state on \(A_n\otimes A_n\) has no such pure-core representation: full rank forces \(\chi =1\), and (S1) is then a product state. A spectral floor alone therefore cannot imply this pure-core normal form. The self-consistent Gibbs equations involve the actual input-dependent \(H_\tau\) and have not been shown to add the missing localizable-encoding property.

The mixed-core extension does admit a universal **trivial** representation, but it gives no reduction: choose \(C_i=A_n\), \(D_i\) one-dimensional, \(U_i\) the identity and ω=τ. Then \(R_1\),\(R_2\) are trivial, \(c_i=\Lambda =0\), every local candidate is pure so u=0, and the full-reference correction is exactly \(J_0=-2S(R_0|B_1B_2)-S(\tau )=t_{12}(\tau )\). Equation (S15) then reads \(t_{12}(\tau )\le t_{12}(\tau )\). A useful mixed-core theorem therefore needs an actual compressed core, a small certified core budget, or another paid structure; bare existence of a mixed-core representation is not progress.

For a general joint encoder W from logical factors to \(A_n\otimes A_n\), a low operator-Schmidt expansion is not enough to declare \(W=(U_1\otimes U_2)(|\omega \rangle \otimes I)\). Local contractions or postselection in such an expansion can change both the input spectrum and its true reference; their success probability and score loss would require a separate theorem. This branch does not assume such a conversion.

There are now two exact places for a substantive next bridge:

1. Construct a **paid** representation or decomposition of each unpaid absolute nearoptimizer into classes controlled by S15/S17, with a summable accumulated cost.
2. On a supported class for which S1 is known, prove

\[
2[\Lambda-c_1-c_2]+J_0
\le C_nV(\tau)+r_n(p)
\tag{S19}
\]

using the actual weighted channel and the explicit lawful improvement V. At a genuine optimizer V=0, this requires a new bound on data-reference correlations after local encoding; Gibbs stationarity by itself supplies no such estimate.

The S15 residual is directly computable from the actual encoded state and its true complete reference. It is not the unknown optimal gap renamed: the finite local witness lists are displayed, the Jensen gains \(c_i\) are actual local reencoding gains, and each remaining correlation has an explicit output-state definition. Nevertheless, no all-nearoptimizer inequality S19 or effective fusion tail has been proved.

## S5. An exact erasure-channel benchmark: the residual can be genuinely positive

This is an **outside-model benchmark**, not a counterexample for \(K_{n,p}\). It proves that one cannot discard the S10 residual using only conditional-entropy identities or degradability. The channel family is the standard qubit erasure channel; primary provenance is Bennett–DiVincenzo–Smolin, *Capacities of Quantum Erasure Channels*, arXiv:quant-ph/9701015v2. The small tilted-score example is derived completely below and is not claimed as a new capacity result.

Use a distinct parameter e for erasure probability:

\[
\mathcal E_e(X)=(1-e)X\oplus e\operatorname{Tr}(X)|\mathrm{er}\rangle\langle\mathrm{er}|.
\tag{S20}
\]

Erasure patterns are physically visible in this channel. Orthogonal branch entropies cancel between Bob and the true complement, giving for every input σ on L qubits

\[
I_c(\sigma,\mathcal E_e^{\otimes L})
=\sum_{G\subseteq[L]}(1-e)^{|G|}e^{L-|G|}
 [S(\sigma_G)-S(\sigma_{G^c})].
\tag{S21}
\]

For L=2, the one-survivor terms cancel identically for **every** two-qubit state:

\[
I_c(\sigma,\mathcal E_e^{\otimes2})=(1-2e)S(\sigma),
\qquad t(\sigma)=(1-4e)S(\sigma).
\tag{S22}
\]

Thus \(a(\mathcal E_e^{\otimes2})=0\) for all \(e\ge 1/4\), with a pure input attaining zero.

Now take a shared pure core \(\Phi _{12}\), independent data \(I_3/2\), and a fixed pure padding qubit 4. The local blocks are {1,3} and {2,4}. Use local \(U_1=CNOT\) from core qubit 1 to data qubit 3, and \(U_2\) the identity. The resulting three-active-qubit density operator is the flat rank-two code state

\[
\tau_{123}=\tfrac12(|v_0\rangle\langle v_0|+|v_1\rangle\langle v_1|),
\quad
|v_0\rangle=(|000\rangle+|111\rangle)/\sqrt2,
\quad
|v_1\rangle=(|001\rangle+|110\rangle)/\sqrt2.
\tag{S23}
\]

It is exactly of the pure-core form (S1), with Schmidt rank \(\chi =2\) and only one nontrivial independent data source. Direct partial traces give

\[
S(\tau_{123})=1,\quad S(\tau_i)=1\ (i=1,2,3),\quad
[S(\tau_{12}),S(\tau_{13}),S(\tau_{23})]=[1,2,2].
\tag{S24}
\]

For example, \(\tau _{12}\) is the equal mixture of |00⟩ and |11⟩, while \(\tau _{13}=\tau _{23}=I_4/4\). Substituting in (S21) yields

\[
\begin{aligned}
I_c(\tau_{123},\mathcal E_e^{\otimes3})
&=(1-e)^3-e^3+2e(1-e)(1-2e)\\
&=(1-2e)(1+e-e^2),\\
t(\tau_{123})&=1-2e-6e^2+4e^3.
\end{aligned}
\tag{S25}
\]

The fourth qubit is pure and product, so its score is zero. Hence (S25) is also the four-use joint score for the two identical local channels \(K=E_e^{\otimes 2}\). The derivative of the last polynomial is −2−12e(1−e)<0 on [0,1]. At e=13/50 its exact value is 2261/15625. We therefore have the **whole-interval** strict separation

\[
\boxed{
\max_{\sigma}t_{K}(\sigma)=0,
\qquad
t_{K\otimes K}(\tau_{123}\otimes|0\rangle\langle0|_4)
\ge\frac{2261}{15625}>0,
\quad e\in[1/4,13/50].
}
\tag{S26}
\]

The channel is degradable throughout this interval. Its complement is \(\mathcal E_{1-e}\). With \(q=1-e\), define the CPTP map on the Bob direct sum by
\[
\mathcal D_e(X\oplus z|\mathrm{er}\rangle\langle\mathrm{er}|)
=(e/q)X\oplus[z+(1-e/q)\operatorname{Tr}X]|\mathrm{er}\rangle\langle\mathrm{er}|.
\]
The coefficients are nonnegative for \(e\le1/2\), and direct composition gives
\[
\mathcal D_e\mathcal E_e(\rho)
=e\rho\oplus q|\mathrm{er}\rangle\langle\mathrm{er}|
=\mathcal E_{1-e}(\rho).
\]
Here \(e/(1-e)\) is the probability that an unerased qubit is retained by the degrading map; its additional erasure probability is \((1-2e)/(1-e)\). This does not contradict coherent-information additivity: \(t=2I_c-S\) is a different objective. At \(e=1/4\), the local two-use objective is even identically zero, while the four-use objective already has a positive value.

For a numerical-scale illustration that is still exact rational arithmetic, at e=13/50 the S2–S6 quantities for the displayed core spectral lists are

\[
\iota_1=719/2500,\quad c_1=481/2500,\quad
\Lambda=17797/62500,\quad c_2=\iota_2=0.
\]

The list-selected local score is −1/25 on the first block and zero on the other. Then \(2(\Lambda -c_1)\)=2886/15625 exactly equals the joint score minus that list baseline. Replacing the first local input by a pure state raises its score to zero and still leaves the positive joint score in (S26). Thus no choice of external local inputs can universally make the S10 residual zero for arbitrary channels.

Compactness also guarantees a genuine global joint maximizer. Its value is at least the positive quantity in (S26), whereas every external local score is at most zero. Thus an assertion with zero residual and V=0 at global optima would fail for this erasure benchmark on the actual global optimizer, not merely on the displayed trial code. This is a fixed-block statement: tensoring the example does not keep the reoptimized larger local optimum equal to zero, so no asymptotic linear gain is asserted.

The certificate `\(certify_erasure_core\).py` uses rational density matrices, exact partial-trace flat-spectrum identities, and polynomial coefficients. It verifies (S23)–(S26) without numerical eigenvalues or parameter sampling. The interval statement follows from the analytic derivative sign and exact endpoint value. This benchmark identifies a real remaining quantum-coding mechanism; the actual weighted depolarizing/singlet structure must supply additional information if it is to rule out or compensate an analogous mechanism asymptotically.

## S6. A conditional fusion-tail corollary with explicit constants

This paragraph quantifies the value of the class result **if its missing optimizer coverage were proved**. It does not assert that coverage. Suppose a specified computable threshold \(n_0\) is given, and uniformly in p in a fixed compact interval, for every even \(n\ge n_0\) and every ε>0 there exists an ε-optimal joint input with an S17 certificate satisfying \(\chi \le n^c\), \(\delta \le n^{-1/2}\), and ζ≤1, for a fixed known c. Then \(h_2(\delta )\le 1\) and S17 give

\[
\mathcal G_n(p)\le g(n):=14\sqrt n+4c\log(n+1)+6.
\tag{S27}
\]

Indeed, its local score is at most \(2a_n\), the optimization gap adds ε, and taking \(\epsilon \downarrow 0\) proves (S27).

For \(N\ge max(4096,n_0)\), follow the inherited real shifted-fusion descent \(L_{i+1}=m(L_i)\), with parent steps \(L_i>2N\), terminal \(L_q\in [N,2N]\), and \(L_{i+1}\le 3L_i/4\), and put j=q−i≥1. Then \(L_i\ge (4/3)^jN\) and

\[
\frac{g(m(L_i))}{L_i}
\le\frac{14}{\sqrt{L_i}}+
  \frac{4c\log(L_i+1)+6}{L_i}.
\]

The functions \(x^{-1/2}\) and log(x+1)/x decrease for x>0. Also (4/3)^jN+1≤(4/3)^j(N+1). Summing the three geometric series gives the effective path bound

\[
\boxed{
\sum_{i<q}\frac{g(m(L_i))}{L_i}
\le
\frac{14(3+2\sqrt3)}{\sqrt N}
+\frac{4c}{N}\left[3\log(N+1)+12\log(4/3)\right]
+\frac{18}{N}.
}
\tag{S28}
\]

Here \(\sum _{j\ge 1}\)(3/4)^{j/2}=3+2√3, \(\sum _{j\ge 1}\)(3/4)^j=3, and \(\sum _{j\ge 1}\)j(3/4)^j=12. The bound is independent of the number of fusion steps and the initial block length. It can be inserted directly into the already inherited capacity bracket \(R_N\le R\le R_N+E_fus(N)+E_g(N)\).

This makes the payoff of a genuine controlled-core coverage theorem precise. A large pure spectator may instead be paid by S14 with zero residual, so requiring a small Schmidt rank of every raw input would be an unnecessary and false strengthening. The actual goal is a paid reduction or a small signed S15 residual on the remaining inputs. Neither is established here for all relevant nearoptimizers.
