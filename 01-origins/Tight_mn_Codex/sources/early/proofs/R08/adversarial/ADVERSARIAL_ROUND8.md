# Round 8 D: independent audit and actual-channel certificate barriers

Date: 2026-10-19. All logarithms and information quantities are in bits unless an `ln` is displayed. This is a mathematical audit and research draft, not a proof-assistant verification. No assertion below proves or refutes H, and no capacity endpoint is improved.

## 1. Model and notation

The actual qubit noise is
\[
\mathcal N(X)=\frac45X+\frac1{15}\sum_{a=x,y,z}\sigma_aX\sigma_a,
\qquad\eta=11/15.
\]
Every complete code is a subspace of the full singlet multiplicity. For any channel and an input purification, use
\[
\delta=I(R:E),\qquad T=2I_c-S(\rho)=S(\rho)-2\delta.
\]
The local flat benchmark is \(b_n=\max_Q T(\pi_Q,K_n)\), over every nonzero code projector, with \(\pi_Q=Q/\operatorname{Tr}Q\). A strict finite violation of the desired bound requires a joint **lower** score exceeding twice a local **upper** benchmark plus the proposed error. A numerically good local input does not supply that upper benchmark.

## 2. Independent proof of coarse Pauli-weight pinching

Consider physical length \(L\). In the genuine Pauli environment let \(\Pi_k\) project onto error strings of weight \(k\), and put
\[
\Delta(X)=\sum_{k=0}^L\Pi_kX\Pi_k,
\quad \bar\Omega_{RE}=(\mathrm{id}\otimes\Delta)\Omega_{RE},
\quad \bar\Gamma=\Delta\Gamma.
\]
For any state \(X\), define the pinching entropy increase
\[
C_\Delta(X)=S(\Delta X)-S(X).
\]
A pinching with \(m=L+1\) nonzero projections is a mixture of \(m\) unitaries: label the projections by \(j\), set \(U=\sum_j e^{2\pi i j/m}\Pi_j\), and average \(U^sXU^{-s}\). Concavity and the Holevo upper bound for this mixture give
\[
0\le C_\Delta(X)\le\log_2m.
\tag{2.1}
\]
The exact mutual-information difference is
\[
\delta-\bar\delta
=C_{\mathrm{id}\otimes\Delta}(\Omega_{RE})-C_\Delta(\Gamma).
\tag{2.2}
\]
It is nonnegative by data processing. The first term is at most \(\log m\), while the second is nonnegative. Therefore, uniformly in input rank and reference dimension,
\[
\boxed{0\le\delta-\bar\delta\le\log_2(L+1).}
\tag{2.3}
\]
No input pinching has occurred.

For the actual Kraus weights \(w_P=(4/5)^{L-|P|}(1/15)^{|P|}\), the unnormalized conditional reference state is
\[
\operatorname{Tr}_E[(I_R\otimes\Pi_k)\Omega_{RE}(I_R\otimes\Pi_k)]
=\left(\sum_{|P|=k}w_P\right)\rho_R=p_k\rho_R,
\]
\[
p_k=\binom Lk(1/5)^k(4/5)^{L-k}.
\tag{2.4}
\]
Thus the weight flag is independent of the reference, not merely independent in its scalar distribution. Conditional on weight \(k\), the normalized true complement belongs to the uniform exactly-weighted channel
\[
\mathcal E_{L,k}(X)=\frac1{\binom Lk3^k}\sum_{|P|=k}PXP^\dagger.
\]
The direct-sum entropy formula gives
\[
\boxed{\bar\delta=\sum_kp_k\delta_k.}
\tag{2.5}
\]
All exponentially many within-weight coherences remain.

**Complement caution.** The pinched environment is a postprocessing of the original complement. Equivalently, it is a genuine complement of the *extended* Bob channel in which Bob also receives the classical weight flag. One explicit dilation copies \(k\) coherently to Bob and environment. It is generally not a genuine complement of the original unflagged Bob channel. Consequently one must not compute \(S(B)-S(\bar E)\) and call it the original coherent information.

Define \(\bar T=S(\rho)-2\bar\delta\). Then
\[
0\le\bar T-T\le2\log_2(L+1).
\tag{2.6}
\]
For length \(n\), let \(\bar b_n\) be the flat maximum for the separately flagged channel. Then
\[
b_n\le\bar b_n\le b_n+2\log_2(n+1).
\tag{2.7}
\]
For two blocks pinch the two half weights separately. There are \((n+1)^2\) projections, so the joint score increase is at most \(4\log_2(n+1)\). If \(F_n\) and \(\bar F_n\) are the corresponding joint flat excesses over twice their own local benchmark,
\[
\boxed{|F_n-\bar F_n|\le4\log_2(n+1).}
\tag{2.8}
\]
Indeed, write \(u=\bar b_n-b_n\in[0,2\log(n+1)]\) and \(v=\max\bar T_{\rm joint}-\max T_{\rm joint}\in[0,4\log(n+1)]\); then \(\bar F_n-F_n=v-2u\).

These conclusions use standard pinching facts. Ogawa--Hayashi's primary paper, quant-ph/0206151v3, Appendix B, supplies the foundational operator inequality. The input-independent weight calculation and benchmark accounting are explicit above.

## 3. A low-order variational Hamiltonian cannot see a high-distance code's leakage

For a flat code put
\[
\Omega=\Omega_{RE^L},\qquad
\sigma=I_R/D\otimes\Omega_{E^L}.
\]
Suppose that, for every environment subset \(S\) with \(|S|\le t\),
\[
\Omega_{RE_S}=\sigma_{RE_S}.
\tag{3.1}
\]
Let \(H\) be any Hermitian sum
\[
H=\sum_{|S|\le t} H_{R E_S}\otimes I_{E_{S^c}},
\tag{3.2}
\]
with arbitrary overlapping and noncommuting summands. Each coefficient, each support, and the whole choice may depend on the code. Equation (3.1) gives exactly
\[
\operatorname{Tr}\Omega H=\operatorname{Tr}\sigma H.
\]
The Gibbs variational principle, evaluated at the trial state \(\sigma\), yields
\[
\log_2\operatorname{Tr}e^{\ln\sigma+(\ln2)H}
\ge \operatorname{Tr}\sigma H.
\]
Therefore
\[
\boxed{\mathcal W_\Omega(H):=
\operatorname{Tr}\Omega H-
\log_2\operatorname{Tr}e^{\ln\sigma+(\ln2)H}\le0.}
\tag{3.3}
\]
This remains valid when \(\sigma\) is singular: restrict all matrices to its support, or use the variational inequality on states supported there.

In particular, a noncommutative polynomial of degree at most \(t\) in on-site environment observables is a sum of terms of the form (3.2). Repeated occurrences of a site cannot increase the support beyond the polynomial degree. Hence *no such degree-\(t\) polynomial Hamiltonian gives a positive Gibbs leakage certificate*, even though its exponential partition function contains higher-order products.

Round 7 constructed actual, exponentially high-rank singlet codes obeying (3.1) for \(t=\lfloor L/200\rfloor\), via outer stabilizer distance and the exact four-site singlet embedding. Thus the blind region can extend to linear correlation order. This is an application of the exact-QEC/secret-sharing property, not a theorem that all such codes have good actual noisy-channel score.

### 3.1 Conditioning on a classical Pauli type does not cure low-order blindness

Assume the code detects every physical Pauli supported on at most \(t\) positions, i.e.
\[
V^\dagger Q^\dagger PV=c_{PQ}I_D
\quad\text{whenever }\operatorname{supp}(Q^\dagger P)\text{ has size at most }t.
\tag{3.4}
\]
For an arbitrary correlated Pauli distribution \(w_P\), the full reference-Gram blocks are
\[
[\Omega_{RE}]_{PQ}=\frac{\sqrt{w_Pw_Q}}D(V^\dagger Q^\dagger PV)^T.
\]
When tracing \(E_{S^c}\), an entry survives only when \(P_{S^c}=Q_{S^c}\). Then \(Q^\dagger P\) is supported on \(S\), so (3.4) makes this block equal to \((I_R/D)[\Gamma_E]_{PQ}\). Therefore
\[
\Omega_{RE_S}=I_R/D\otimes\Gamma_{E_S}\quad(|S|\le t)
\tag{3.5}
\]
holds for *every* correlated Pauli distribution, not only a product distribution.

Let \(\{\Pi_a\}\) be any diagonal partition of the physical Pauli-error basis, including total weight or the pair of half weights. Each conditioned distribution is another correlated Pauli distribution; its branch probability is input independent. Thus (3.5) holds in each branch too. For arbitrary local sums \(H_a\) of the form (3.2), the globally sandwiched witness
\[
H=\sum_a\Pi_a H_a\Pi_a
\tag{3.6}
\]
still satisfies \(\operatorname{Tr}\Omega H=\operatorname{Tr}\sigma H\), and hence \(\mathcal W(H)\le0\). A global type flag followed only by low-locality within-type observables is still blind. The same conclusion applies to a finite hypothesis-testing lower certificate whose effects all belong to this linear space: for \(\gamma\ge1\), the forward and reverse test expectations equal \((1-\gamma)\operatorname{Tr}\sigma Q\le0\).

A full within-weight spectral projector is generally not of the form (3.6) with low-locality \(H_a\). Agent A's full spectral-layer witnesses and agent B's unrestricted threshold effects remain possible.

### 3.2 A positive-score, high-rank family with a linear low-order certificate gap

This strengthening is parameterized by *any given* positive flat good code; no new explicit good code is asserted.

Take the Round-7 family of outer stabilizer codes of even length \(m\ge100\), rank \(2^{m/2}\), and physical embedding into \((M_{4,0})^{\otimes m}\). Call the resulting bad code \(C_b\); it has physical length \(L_b=4m\), reference entropy \(m/2\), and detects all Paulis of support at most \(t_m=\lfloor m/50\rfloor\).

The independently proved Round-5 receiver enhancement bounds every \(m\)-input coherent information through the actual restricted product \(K_4^{\otimes m}\) by \(m\chi\), with
\[
\chi=10117/50625.
\]
This is a bound only on that product-of-inner-singlets input family, which is exactly where the present bad codes lie. Consequently
\[
\delta_b\ge(1/2-\chi)m=\frac{30391}{101250}m,
\qquad
T_b\le(2\chi-1/2)m=-\frac{10157}{101250}m.
\tag{3.7}
\]
Also \(T_b\ge-3S_b=-3m/2\) universally.

Given a flat good singlet code of length \(g\) and certified score \(T_g\ge u>0\), choose
\[
k_m=\lceil2m/u\rceil,\qquad
C_m=C_g^{\otimes k_m}\otimes C_b,
\quad L_m=k_mg+4m.
\]
Then
\[
T(C_m)\ge k_mu-3m/2\ge m/2>0,
\quad \operatorname{rank}C_m=(\operatorname{rank}C_g)^{k_m}2^{m/2}.
\tag{3.8}
\]
Both rank and score are extensive in \(L_m\), and \(t_m=\Theta(L_m)\) for fixed \(g,u\).

The genuine output factorizes as \(\Omega=\Omega_g\otimes\Omega_b\), while \(\sigma=\sigma_g\otimes\sigma_b\). Define the auxiliary state
\[
\omega'=\Omega_g\otimes\sigma_b,
\qquad D_2(\omega'\Vert\sigma)=\delta_g.
\]
For any Hermitian sum \(H_a\) acting arbitrarily on the entire good environment and all reference registers, but on at most \(t_m\) bad environment positions in each summand, and for any diagonal **global** Pauli partition \(\Pi_a\),
\[
\operatorname{Tr}\Omega\sum_a\Pi_a H_a\Pi_a
=\operatorname{Tr}\omega'\sum_a\Pi_a H_a\Pi_a.
\tag{3.9}
\]
To check this despite global weight conditioning, expand in physical Pauli labels. The identity on bad positions outside a summand's support forces \(P_{b,S^c}=Q_{b,S^c}\); the bad-code compression is then scalar by (3.4), making the \(\Omega_b\) and \(\sigma_b\) blocks equal as operators on \(R_b\). The diagonal global flags only delete additional matrix entries and cannot invalidate that pointwise equality. No factorization of the global flag is assumed.

Use \(\omega'\) as trial state in the Gibbs variational formula. Every witness in this enlarged class obeys
\[
\mathcal W_\Omega(H)
=\operatorname{Tr}\omega'H-
\log_2\operatorname{Tr}e^{\ln\sigma+(\ln2)H}
\le D_2(\omega'\Vert\sigma)=\delta_g.
\]
The true leakage is \(\delta_g+\delta_b\). Therefore
\[
\boxed{\delta(\Omega)-\sup_H\mathcal W_\Omega(H)
\ge\delta_b\ge\frac{30391}{101250}m=\Theta(L_m).}
\tag{3.10}
\]
All bounds use actual Pauli noise and legal exponentially high-rank positive-score singlet codes. The family is not an optimized-gain counterexample: its bad factor is deliberately losing. What it proves is that positivity of the objective cannot justify discarding high-order reference/environment information, even after a global error-weight conditioning.

The same replacement argument applies to B's linear threshold-test lower sums if every effect is in the matching local linear space. Such a sum, evaluated on \(\Omega,\sigma\), equals the same sum for \(\omega',\sigma\), and hence cannot exceed \(\delta_g\). Unrestricted global spectral effects are not subject to this barrier.

## 4. Positive-score padding does not restore a sign on block synergy

For a joint input let
\[
\kappa=I(E:F|R)-I(E:F),
\qquad \delta_{EF}=\delta_E+\delta_F+\kappa.
\]
Round 7 proved an actual flat rank-two joint code \(P_{\rm bad}\), with \(256\) physical qubits in each half, satisfying
\[
\kappa_{\rm bad}<-3/4,
\qquad T_{\rm bad}< -7/8.
\tag{4.1}
\]
Since its entropy is one bit and \(I(R:EF)\le2S(R)=2\), it also obeys the universal lower bound
\[
T_{\rm bad}\ge-3.
\tag{4.2}
\]

### Parameterized actual-channel theorem

Let \(Q\) be *any already supplied* actual flat singlet code, of even physical length \(m\), with a certified score lower bound
\[
T(\pi_Q,K_m)\ge u>0.
\tag{4.3}
\]
Choose an integer \(k>3/(2u)\), and define
\[
N=km+256,
\qquad
\pi_{P_*}=\pi_Q^{\otimes k}\otimes\pi_Q^{\otimes k}
\otimes\pi_{P_{\rm bad}},
\tag{4.4}
\]
where the first \(k\) good codes lie in the first half and the next \(k\) in the second half. Products of singlets remain legal inputs of each complete \(K_N\). The purification and actual noise factor across these factors, so mutual informations and \(T\) add. The independent good halves have \(\kappa=0\). Therefore
\[
T(\pi_{P_*},K_N^{\otimes2})\ge2ku-3>0,
\quad \kappa(P_*)<-3/4.
\tag{4.5}
\]
The rank is \(2(\operatorname{rank}Q)^{2k}\). Taking \(s\) tensor copies gives
\[
n=Ns,\quad T_s\ge s(2ku-3)>0,
\quad \kappa_s<-\frac{3}{4N}n,
\tag{4.6}
\]
with rank exponential in \(n\).

If one accepts the inherited positivity claim \(R_*>0\), then together with \(b_m/m\to R_*\) it implies existence of a positive flat code. The original 750-qubit certificate has not been independently recovered and verified in this round, so this existence claim is a dependency, not an independently certified Round-8 theorem. All positive-padding statements above are strict theorems conditional on a supplied positive flat seed. The old 750-qubit coherent-information lower witness cannot simply be substituted into (4.3), because positive coherent information alone need not imply positive \(T\).

**Consequences.** Even restricting to actual, exponential-rank, positive-\(T\) inputs does not validate \(\kappa\ge0\) or \(\kappa\ge-o(n)\). These examples do not refute H: the bad factor is strictly losing, and no optimized local upper benchmark is exceeded. A viable proof must retain local optimization slack, rather than replace it with the condition \(T\ge0\).

## 5. A single support-projector certificate loses extensive actual leakage

This section is a diagnostic example, not a new study of the K4 capacity plateau.

### 5.1 General identity for a support-only Gibbs witness

Let \(\rho\) be supported on a projection \(\Pi\), with \(\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma\). Restrict to the latter support so \(\sigma>0\). Set
\[
A=\ln\sigma,\quad
Z_\Pi=\operatorname{Tr}_{\Pi}e^{\Pi A\Pi},
\quad
\gamma_\Pi=e^{\Pi A\Pi}/Z_\Pi.
\]
The Gibbs score for \(H=t\Pi\) is nondecreasing in \(t\), since its derivative is
\[
1-\operatorname{Tr}\left[
\frac{e^{A+(\ln2)t\Pi}}{\operatorname{Tr}e^{A+(\ln2)t\Pi}}\Pi
\right]\ge0.
\]
Its supremum is
\[
\boxed{\sup_{t\in\mathbb R}\mathcal W_\rho(t\Pi)=-\log_2Z_\Pi.}
\tag{5.1}
\]
To verify the limit, decompose \(A\) into \(\Pi\oplus\Pi^\perp\) blocks. As \(s\to\infty\), the upper spectral cluster of \(A+s\Pi\) has eigenvalues \(s+\lambda_i(\Pi A\Pi)+o(1)\), and the lower cluster remains bounded. This follows, for example, from the block eigenvalue equation: for \(\lambda=s+z\), eliminating the lower block yields
\(A_{11}-z+A_{12}(s+z-A_{22})^{-1}A_{21}\), whose correction norm tends to zero. The finite-dimensional spectral theorem and min--max continuity then give
\(e^{-s}\operatorname{Tr}e^{A+s\Pi}\to Z_\Pi\).

Since \(\operatorname{Tr}\rho\Pi A\Pi=\operatorname{Tr}\rho A\), direct expansion of relative entropy gives the exact gap
\[
\boxed{D_2(\rho\Vert\sigma)+\log_2 Z_\Pi
=D_2(\rho\Vert\gamma_\Pi).}
\tag{5.2}
\]
Thus knowing the support does not determine the Gibbs distribution *inside* that support.

### 5.2 Actual complete-singlet example

Take the actual complete four-site singlet with flat input \(I_2/2\). Its exact receiver instrument, established and independently certified in Round 4, has input-independent branch probabilities
\[
p=(p_0,p_1,p_2)=(22285,24960,3380)/50625.
\]
The first normalized branch is the qubit Pauli channel with
\[
w=(21029,580,96,580)/22285.
\]
The second is the three-outcome trine measurement with effect sharpness \(s=121/160\); its normalized effects are \((I+s\mathbf n_i\cdot\boldsymbol\sigma)/3\). The last branch is constant. Any fixed maximally mixed spin carrier can be appended with its independent purifier; this leaves both leakage and (5.1) invariant.

For the flat qubit input the three conditional leakages are exactly
\[
d_0=H(w),\qquad
 d_1=1+h_2((1+s)/2),\qquad d_2=2.
\tag{5.3}
\]
For branch 0, the two support vectors of \(\Omega_{RE}\) have equal weight; the compression of \(\ln\sigma\) is scalar because its diagonal Pauli-environment contribution is \(\sum_aw_a\ln w_a\) on every logical output vector. For branch 1, each classical trine outcome gives one pure conditional \(RE\) vector, whose environmental reduced state has eigenvalues \((1\pm s)/2\). Branch 2 is a maximally entangled reference/environment pair. Including the common branch probability in \(\sigma\), these calculations give
\[
Z_\Pi=\sum_{j=0}^2p_j2^{-d_j},\qquad
\delta=\sum_{j=0}^2p_jd_j.
\tag{5.4}
\]
Equivalently, on defining \(\tilde p_j=p_j2^{-d_j}/Z_\Pi\),
\[
\boxed{\delta-\sup_t\mathcal W(t\Pi)=D_2(p\Vert\tilde p).}
\tag{5.5}
\]
The gap is strictly positive because the branch leakages differ.

A fully rational interval certificate verifies \(d_0<2/5\), \(d_1>3/2\), and \(p_0<441/1000\). The elementary integer inequality \((4/3)^5>4\) gives \(2^{-2/5}>3/4\), while \(1/(2\sqrt2)<3/8\). Hence
\[
\tilde p_0>
\frac{3p_0/4}{3p_0/4+3p_1/8+p_2/4}
=\frac{13371}{21535}>\frac{31}{50}.
\]
Thus the total variation distance between \(p\) and \(\tilde p\) exceeds \(179/1000\). Classical Pinsker in bits gives
\[
D_2(p\Vert\tilde p)
\ge\frac2{\ln2}\operatorname{TV}(p,\tilde p)^2
>2(179/1000)^2>1/16.
\tag{5.6}
\]
The numerical values, for orientation only, are
\[
\delta\simeq1.0604897411,
\qquad \sup_t\mathcal W(t\Pi)\simeq0.9336639046,
\qquad\text{gap}\simeq0.1268258365.
\]

For \(\ell\) product copies, both \(\rho,\sigma\) factor and the full support is \(\Pi^{\otimes\ell}\). The compressed logarithm is a tensor sum; its partition trace is \(Z_\Pi^\ell\). Therefore
\[
\boxed{\delta_\ell-\sup_t\mathcal W_\ell(t\Pi^{\otimes\ell})>\ell/16.}
\tag{5.7}
\]
This is an actual singlet family of length \(4\ell\) and rank \(2^\ell\). The single support-only witness loses an extensive amount even with the **exact noncommuting partition function**. It is not merely the weakness of Golden--Thompson.

The weaker binary support-measurement certificate is still smaller. Here its probability is exactly
\[
\operatorname{Tr}\Pi\sigma
=p_0\sum_aw_a^2+p_1(1+s^2)/4+p_2/4
=\frac{21770225167}{36101700000}>3/5.
\tag{5.8}
\]
Thus that certificate is below \(\log_2(5/3)<3/4\), whereas the true leakage exceeds \(51/50\) by the previously certified Round-4 mixed-input bound. The binary measurement and the full support-only Gibbs witness must not be conflated.

**Positive-score extension.** For any positive flat code with score at least \(u\), append one losing four-site flat code to \(k\) good copies, with \(k>3/u\). The total score is positive since every rank-two input has \(T\ge-3\). Equation (5.2) and tensor additivity imply that the support-only gap of the product is at least that of the losing factor. Repeating gives an exponentially high-rank positive-score family with a strictly positive gap density. Its density may be very small and no near-optimal net-gain violation is claimed.

A richer witness with separate branch values can avoid this particular obstruction. Agent A's full spectral-layer certificate and agent B's threshold family are not ruled out by (5.7). The lesson is precisely that support information alone is insufficient.

## 6. Independent audit of Round 8 C

Audited the initial `../comparison/CANONICAL_MICROCANONICAL_AND_LOCAL_STITCHING.md` and the **stronger final** `../comparison/SHARP_SHELL_TRANSPORT_AND_CONSTRUCTIVE_COMPARISON.md`.

1. The adjacent-weight coupling has exactly uniform marginals at weights \(k\) and \(k+1\). The auxiliary label \((i,a)\) is uniform over \(3n\), but correlated with the old error. Given the old error word, the before-output is fixed; given the new word, the after-output is fixed. These are exact cq Markov extensions for any input and reference.
2. Keeping the predecessor multiplicities gives
\[
I(T:P)=\log_2\frac n{n-k},\qquad
I(T:P')=\log_2\frac{3n}{k+1}.
\]
The controlled-unitary conditional entropy identity yields exactly
\[
-2\log_2\frac{3n}{k+1}
\le f_{k+1}-f_k\le2\log_2\frac n{n-k}.
\]
No reference or opposite noisy block is dropped. The corresponding nonadjacent subset-counting formulas also have the correct predecessor counts.
3. On \(\lceil n/10\rceil\le k\le\lfloor n/2\rfloor\), the absolute slope is less than ten. The rounded center is in this interval for \(n\ge10\). Hoeffding gives the exact outside-event envelope \(e^{-n/50}+e^{-9n/50}\), without an omitted integer correction.
4. Varying only one half's channel changes the global score by at most \(4n\): its coherent-information change is that of \(I(R:B_i|B_{\rm other})\in[0,2n]\). This is **not** an incorrect application of the entire joint score range. The other marginal \(RB_{\rm other}\) is fixed by trace preservation on input block \(i\).
5. The all-length envelopes \(u_n\le24\sqrt n\), \(v_n\le40\sqrt n\) are valid. The tail maxima give \(4nt_n/\sqrt n\le80/(3\sqrt e)<50/3\), with twice that value for \(8nt_n\). For \(n<10\), \(4n\le12\sqrt n\). Thus every small-length endpoint is covered.
6. The asymmetric local errors and doubled joint errors imply
\[
|F_n-F_n^0|\le4u_n+4H_n
\le96\sqrt n+4\log_2(n+1)
\le100\sqrt{n\log_2(n+1)}.
\]
The same two-direction constructive comparison transfer preserves the actual two selected local projectors.
7. Type-dependent candidates need not be independent of their type. A uniform fixed-input score bound is applied first, and then averages are bounded by maxima in a finite explicitly supplied list. There is no global local-code optimizer oracle. The sharper stitching error is
\[
2v_n+4H_n\le80\sqrt n+4\log_2(n+1)
\le84\sqrt{n\log_2(n+1)}.
\]
8. The optimization-order corollary is a comparison of maxima, not an algorithm to find their optimizers. The geometric-tail constants match the shifted Round-7 theorem's \(h(L)/L\) cost, without a missing factor two.

The initial and final C strict scripts were copied and rerun independently: 28 adjacent couplings, 83 direct couplings, 16 exact binomial cases, and the additional support-comparator certificate with 512 binomial/Catalan cases and 24 rational full-Schmidt perturbations all passed. The marginal-support comparator obstruction is valid and conditional on a positive flat seed, not a new explicit seed.

These are all-rank actual-channel reductions with the original target error scale preserved. They do not prove the remaining exactly-weighted all-code comparison; the within-shell code geometry remains.

## 7. Independent audit and strengthening of Round 8 A

The full replacement term makes the actual `RB` state of a flat code satisfy
\[
\rho_{RB}\ge (2/15)^L I_R/D\otimes I_B.
\]
The environmental marginal \(\Gamma\) has the same nonzero spectrum, so on its support
\[
\Gamma\ge\mu_\Gamma I,
\quad\mu_\Gamma=(2/15)^L/D;
\qquad\sigma\ge\mu_\sigma I,
\quad\mu_\sigma=(2/15)^L/D^2.
\]
This is a bound on \(\Gamma\), not on the nonzero eigenvalues of a subsequently pinched \(\Omega\). Those latter eigenvalues can still become arbitrarily small.

Pinching into factor-two \(\Gamma\) spectral windows costs at most \(\log J\), with \(J=O(L)\). Diagonalizing the pinched \(\Omega\) inside those windows and measuring that basis loses at most one more bit, because \(\log\langle v|\sigma|v\rangle-\langle v|\log\sigma|v\rangle\le1\) in each factor-two window.

The following strengthening was independently supplied by D and incorporated into A. For the resulting classical pair \(p_i,q_i\), the universal order bound \(\Omega\le D^2\sigma\) survives the sigma-invariant pinching. Hence every likelihood ratio obeys
\(r_i=p_i/q_i\le D^2\). Group all \(r_i<1\) together, and use factor-two bins for \(r_i\ge1\), globally across all previous spectral windows. These are orthogonal projector sums, so the resulting measurement remains projective.

For the low-ratio group with total mass \((p,q)\), its exact conditional KL loss is
\[
\sum_i p_i\log_2r_i-p\log_2(p/q)
\le-p\log_2(p/q)\le q/(e\ln2)<1.
\]
For each high-ratio bin the loss is at most its \(p\)-mass. Hence total additional loss is below two bits, using only \(\lceil2\log_2 D\rceil+2=O(\log D)\) groups. This latter bound does not depend on the physical environmental spectral floor.

The finite smoothed log-likelihood witness
\[
H=\sum_g\log_2\frac{p_g+q_g}{2q_g}\,Q_g
\]
obeys \(\operatorname{Tr}\sigma2^H=1\). Golden--Thompson gives partition trace at most one. Its expectation is
\[
D_2(p\Vert q)-D_2(p\Vert(p+q)/2)\ge D_2(p\Vert q)-1.
\]
Combining all costs yields a finite \(O(\log D)\)-value witness within \(\log J+4\) bits of the genuine leakage. The directions and supports are correct.

**Scope.** Its projectors still depend on the full code's matrices and spectral vectors, which may have exponential description complexity. An `O(log D)`-valued witness is not an `O(log D)`-parameter code description or a local-comparison theorem.

## 8. Independent audit of Round 8 B

Audited `../entropy/FULL_SPECTRAL_TEST_CERTIFICATE.md` and independently copied/reran `certify_spectral_grid.py`.

The universal \(\Omega\le D^2\sigma\) order bound remains valid for singular \(\Gamma\). Frenkel's integral substitutions give exactly the weights \(1/\gamma\) and \(1/\gamma^2\). The right-grid error telescopes and does not multiply by the logarithmic spectral range. The forward tail vanishes above \(D^2\); the reverse tail can remain nonzero for singular \(\Omega\), and is correctly retained as \(1/T\). The grid size and certified test-value error budget are correct.

The independent run used only integers, `Fraction`, integer square-root enclosures, and positive-remainder logarithm intervals. Both the singular classical pair and the noncommuting actual one-qubit Gram passed 448-threshold checks. This checks normalization and arithmetic, not an exhaustive singlet converse.

## 9. Primary literature and non-applicability ledger

* T. Ogawa and M. Hayashi, *On Error Exponents in Quantum Hypothesis Testing*, quant-ph/0206151v3, https://arxiv.org/pdf/quant-ph/0206151 . Pinching inequality and the role of eigenvalue counts. It does not assert that an arbitrary code-dependent environmental marginal is permutation invariant.
* M. Berta, F. G. S. L. Brandão, C. Hirche, *On Composite Quantum Hypothesis Testing*, CMP (2021), https://link.springer.com/article/10.1007/s00220-021-04133-8 , Lemma 2.4. Its logarithmic measured-relative-entropy gap uses a permutation-invariant reference state. That assumption cannot be imported for an arbitrary code projector. A's coarse spectral bins instead use the actual replacement eigenvalue floor.
* D. Sutter, M. Tomamichel, A. W. Harrow, *Strengthened Monotonicity of Relative Entropy via Pinched Petz Recovery Map*, arXiv:1507.00303, https://arxiv.org/pdf/1507.00303 . Measured relative-entropy recoverability tools offer a useful comparison, but a small recovery defect alone is not the present two-block net-gain bound.
* C. Crépeau, D. Gottesman, A. Smith, *Approximate Quantum Error-Correcting Codes and Secret Sharing Schemes*, quant-ph/0503139, https://arxiv.org/abs/quant-ph/0503139 . Supports the broader coding/privacy mechanism; no fixed-qubit stochastic converse is imported.
* M. Hayashi, *Measuring quantum relative entropy with finite-size effect*, Quantum 9, 1725 (2025), https://quantum-journal.org/papers/q-2025-05-05-1725/ . Relative entropy can be estimated with dimension-dependent resources. This is not a claim of polynomial resources in the physical qubit number.
* *Optimising the relative entropy under semidefinite constraints*, npj Quantum Information (2026), https://www.nature.com/articles/s41534-026-01184-4 . Provides rigorous fixed-matrix spectral-grid/SDP methods. Full-code consistency and all-length converse scaling remain additional problems.

No public priority claim is made for these deductions. The current main bridge remains an actual complete-code inequality relating the full common-code relative spectrum to legal local comparison codes.

## 10. Independent operational-amplifier audit and generation/transmission distinction

The primary `2609.11771v2` paper defines the projective norm on `B:E` using the two local operator norms. Its polynomial projector approximation and Theorem-4 proof were read independently here. Let `W` be the actual SU(2)-covariant qubit Stinespring isometry and let
\[
G=\int_{SU(2)}u_B^{\otimes n}\otimes v_E^{\otimes n}\,du,
\qquad \Pi_{\rm phys}=WW^\dagger.
\]
The covariance intertwiner gives
\[
G\Pi_{\rm phys}^{\otimes n}
=W^{\otimes n}P_{n,0}W^{\dagger\otimes n}=: \Pi_s.
\]
Each local `Pi_phys,i` commutes with `G`. If the paper's polynomial approximation is `Pi_tilde`, then `G Pi_tilde` is Hermitian, obeys both interpolation identities with `Pi_s`, and has no larger operator approximation error. Moreover
\[
\|G\|_\pi\le1,
\qquad
\|G\widetilde\Pi\|_\pi\le\|G\|_\pi\|\widetilde\Pi\|_\pi
\le\|\widetilde\Pi\|_\pi.
\]
The first inequality follows by Haar integration of product unitaries; the second is submultiplicativity, obtained by multiplying two projective decompositions. The primary blowing-up proof uses only these three properties, with no omitted positivity or operator-order assumption on the approximation. Thus the same physical block length can retain the exact complete singlet sector. The NOR constant in the primary approximation theorem is an unspecified universal positive constant. B supplies a separate fully explicit Chebyshev construction instead: error at most `2 exp(-2d/sqrt n)`, projective log norm at most `3d+n h2(d/n)` for `d<=n/2`, and exact-projector fallback log norm `2n`. The piecewise all-length overhead and its `10(s+4)sqrt n log2^2(n+1)` eventual envelope were independently checked. The imported sharper NOR scale is not mislabeled as a numerical certificate.

### 10.1 What the primary one-shot achievability theorem actually states

Morgan--Winter, arXiv:1301.4927v3, Proposition 20, gives an **entanglement-generating** code from a general pure test state. Its retained reference need not be flat. This differs from a deterministic encoding of half a fixed maximally entangled input, which defines standard entanglement transmission. The BT paper's wording of Fact 1 must not be silently used to erase this distinction. The safe independently checked argument uses the original generating conclusion; the image-projector blowing-up proof works for generation too, and its final high-fidelity input directly yields a large `T2` value by Winter continuity.

The quantum substate theorem of Jain--Nayak, arXiv:1103.6067v2, Theorem 1, uses squared fidelity in its smoothing constraint. Since observational divergence is at most Umegaki divergence plus one, smoothing at squared fidelity `1/2` gives a normalized state `Omega'` with
\[
F(\Omega,\Omega')\ge1/2,
\qquad \Omega'\preceq2^{2\delta+3}(I_R/D\otimes\Gamma).
\]
Thus
\[
H_{\min}^{3/4}(R|E)_\Omega\ge\log_2D-2\delta-3=T_2-3,
\]
because the purified distance `1/sqrt2` is smaller than `3/4`. Use Proposition 20 with smoothing `3/4` and random-coding error `1/8`. The total purified error is at most `7/8`, and integer rounding costs at most one bit. The resulting **generating** code has
\[
\log_2 M\ge T_2-16,
\qquad F\ge1-(7/8)^2=15/64.
\]
These numerical constants are valid. This provides an operational explanation for the coefficient two in the target score; it does not split a joint code into two local codes.

### 10.2 A direct finite conversion if transmission is desired

For completeness, the following elementary conversion repairs a possible need for a genuine transmission seed, at a constant fidelity cost. Suppose a pure generating input `xi_RA` and a decoder produce target fidelity `F>0` with `Phi_M`. Write
\[
|\xi\rangle=(I_R\otimes A)|\Phi_M\rangle,
\qquad A^\dagger A=M\rho_R^{\mathsf T}.
\]
For any `C>1`, retain the spectral projection `Pi_g` of `rho_R` with eigenvalues at most `C/M`. The discarded projection has rank at most `M/C`. Hence its component of the decoded target amplitude has norm at most `1/sqrt C`. The triangle inequality gives the unnormalized retained target fidelity `F_g` bound
\[
\sqrt{F_g}\ge\sqrt F-1/\sqrt C.
\]
The Kraus operator `A Pi_g^T/sqrt C` is a contraction. Complete it with failure Kraus operators to obtain a deterministic encoder. Its successful contribution alone gives a standard transmission code of the **same dimension** `M` with
\[
F_{\rm trans}\ge\frac{(\sqrt F-1/\sqrt C)^2}{C}.
\]
Choose `C=4/F` to obtain
\[
\boxed{F_{\rm trans}\ge F^2/16.}
\]
No postselection success probability is promoted to a deterministic success: the failure branches are explicitly included and simply make a nonnegative fidelity contribution.

The independent high-fidelity-to-score argument is also sound. A state with `F>=1-epsilon^2` to `Phi_M` is within trace distance `epsilon`; Winter continuity and decoder data processing give
\[
T_2\ge(1-4\epsilon)\log_2M-2g(\epsilon),
\qquad g(\epsilon)=(1+\epsilon)h_2(\epsilon/(1+\epsilon)).
\]
The Schmidt-number bound `F<=d_n/M` implies `log M<=n+1` when `epsilon=1/n`, `n>=4`. The resulting loss is at most eight bits. Applying the previously proved flat normal form then costs only `c_(d_n)`. The same reasoning applies directly to a pure generating input, so no encoder-branch claim is needed for the safe generation formulation.

These operational reductions avoid the invalid step of calling an arbitrary Neyman--Pearson test on `RE` a physical decoder test on `RB`. They still leave the all-code local-comparison inequality unresolved.
