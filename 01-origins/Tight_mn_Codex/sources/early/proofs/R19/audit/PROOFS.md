# Round19 independent audit: stopped deletion, signed credits and quantum records

Date: 2026-10-21. Ownership: D (`audit/`). These are independent derivations of the common A/root mechanism and two additional information statements. All logarithms are base 2. No statement here closes the effective physical joint-gain tail or the final tight rate.

## D19.0. Definitions and scope

Let `n>=4` be even and let `m>=2` be even when a second block is present. The channel is the **actual** physical channel

\[
\mathcal N_p=(1-p)\operatorname{id}
 +\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad 0<p<\tfrac14.
\]

Here `p` is the total nonidentity Pauli probability. All assertions below hold pointwise throughout this interval, hence uniformly on any declared compact subinterval wherever the displayed constant is independent of `p`. No distinguished noise value is used.

Write `A_n=M_{n,0}` for the complete physical singlet and `K_n` for the restriction of `N_p^{tensor n}` to its physical embedding. For a pure full-reference input `|psi>_{RA}` and its actual whole Stinespring output `RBE`, set

\[
S=S(R),\qquad \ell=I(R:E),\qquad
t=S-2\ell=2I(R:B)-3S(R).
\tag{D0.1}
\]

For joint inputs `A=A_n tensor A_m`, all occurrences of `B,E` mean both blocks. The input reference `R` always purifies the **whole** current input, including correlations between blocks. No marginal nearoptimality is assumed. Define

\[
a_n=\max_{\tau\in\mathcal D(A_n)}t_{K_n}(\tau),\quad
b_{n,m}=\max_{\tau\in\mathcal D(A_n\otimes A_m)}t_{K_n\otimes K_m}(\tau).
\]

Every pure input has `t=0`; in particular these maxima are nonnegative. The generic fixed-reference expression is

\[
J_R(R:B)=2I(R:B)-3S(R).
\tag{D0.2}
\]

When a classical label `X` has pure conditional full-reference inputs, the chain rule gives the exact identities

\[
J_R(R:BX)=\sum_xp_xt(\tau_x)-I(R:X),
\tag{D0.3}
\]
\[
J_R(R:B)=\sum_xp_xt(\tau_x)-I(R:X)-2I(R:X\mid B).
\tag{D0.4}
\]

Indeed `I(R:BX)=I(R:X)+sum p_x I(R:B)_x` and `S(R)=sum p_xS(R)_x+I(R:X)`. Substitution yields (D0.3); discarding `X` yields (D0.4). Thus reference changes have already been paid by the two negative terms.

## D19.1. The stopped comparison instrument is completely positive and trace preserving

For a physical pair `C={i,j}`, let

\[
U_C=\operatorname{Swap}_{ij},\qquad
P_C=(I-U_C)/2,\qquad Q_C=(I+U_C)/2,
\qquad M=\binom n2.
\]

Both projections preserve `A_n`, because permutations commute with collective spin. With `s_i=sigma_i/2`,

\[
P_{ij}=\tfrac14I-\boldsymbol s_i\cdot\boldsymbol s_j,
\quad
\sum_{i<j}\boldsymbol s_i\cdot\boldsymbol s_j
=\tfrac12\left(\boldsymbol J^2-\tfrac{3n}{4}I\right).
\]

Restricting to total spin zero therefore gives

\[
\boxed{\sum_C P_C=c_nI,\qquad
c_n=\frac{n(n+2)}8,\qquad
\pi=\frac{c_n}{M}=\frac{n+2}{4(n-1)}.}
\tag{D1.1}
\]

Hence `1/4<pi<=1/2` for `n>=4`, with `q=1-pi<3/4`. The case `n=2` has `pi=1` and immediate deletion to the one-dimensional empty singlet.

On the range of `P_C`, the pair is the fixed pure singlet and the remaining spins are in `A_{n-2}`. There is consequently an isometry `W_C` removing this pure pair, with `W_C^dagger W_C=P_C`. Conditional on the triplet outcome, the state `Q_C|psi>` is already a legal input in `A_n`. The spin-1 irrep of two physical qubits has multiplicity one, so removing and canonically completing its spin-1 partner returns exactly this triplet-projected input; there is no additional ensemble or convexity relaxation.

One trial, including its uniform classical setting, has Kraus operators

\[
K_{C,0}=M^{-1/2}W_CP_C:A_n\to A_{n-2},\quad
K_{C,1}=M^{-1/2}Q_C:A_n\to A_n.
\tag{D1.2}
\]

The success and failure effects are exactly

\[
\sum_CK_{C,0}^\dagger K_{C,0}=\pi I,\qquad
\sum_CK_{C,1}^\dagger K_{C,1}=qI.
\tag{D1.3}
\]

Repeat with a fresh independent uniform pair after each failure, stopping at the first success. For a history `h=(C_1,...,C_t)` of `t-1` failures followed by success, its terminal Kraus operator is

\[
L_h=M^{-t/2}W_{C_t}P_{C_t}Q_{C_{t-1}}\cdots Q_{C_1}.
\tag{D1.4}
\]

Inducting with (D1.3),

\[
\sum_{|h|=t}L_h^\dagger L_h=\pi q^{t-1}I,
\quad
\sum_hL_h^\dagger L_h=\sum_{t\ge1}\pi q^{t-1}I=I.
\tag{D1.5}
\]

This proves a countable CP instrument with trace-preserving total map. For an arbitrary reference entangled with the input,

\[
\boxed{\Pr(T=t)=\pi q^{t-1},\quad
\Pr(T>k)=q^k,\quad ET=1/\pi\le4.}
\tag{D1.6}
\]

The coarse POVM effect for `T=t` is scalar. Therefore `T` is independent of every untouched external quantum system, including `R`. The **detailed setting record conditional on the outcomes** need not be independent of `R`. These are input comparisons with repeated evaluations of actual channels; they are not a free repeated measurement protocol on the original Bob output.

## D19.2. Independent proof of the stronger binary-swap ledger

Fix one current pure full-reference input and one physical pair. Retain **all** Bob outputs, including this pair, in this argument. Let

\[
\mathcal D_C(\rho)=P_C\rho P_C+Q_C\rho Q_C
=\tfrac12(\rho+U_C\rho U_C).
\tag{D2.1}
\]

There are two different extensions of the same unflagged `RB` output obtained by applying the actual channel after `D_C`.

* In the **random-unitary extension**, `W` is an independent fair bit choosing `I` or `U_C`. The physical tensor channel is permutation covariant:
  `N_p^{tensor n} Ad_UC=Ad_UC N_p^{tensor n}`. Thus each conditioned branch has the original score `t`, and `I(R:W)=0`. The chain rule gives
  \[
  J_R(R:B)_{\rm common}=t-2I(R:W\mid B)_{\rm random}.
  \tag{D2.2}
  \]

* In the **projective extension**, `J` records `P_C` or `Q_C`. Each conditioned branch is pure on the full reference and a legal full input. Equation (D0.4) gives
  \[
  J_R(R:B)_{\rm common}
  =\sum_jp_jt(\tau_j)-I(R:J)_{\rm project}
  -2I(R:J\mid B)_{\rm project}.
  \tag{D2.3}
  \]

Equating (D2.2) and (D2.3) yields

\[
\boxed{t(\tau)=\sum_jp_jt(\tau_j)+\Lambda_C(\tau),}
\tag{D2.4}
\]
\[
\boxed{\Lambda_C
=2I(R:W\mid B)_{\rm random}
-I(R:J)_{\rm project}
-2I(R:J\mid B)_{\rm project}.}
\tag{D2.5}
\]

The first CMI and the last two information quantities belong to distinct compatible extensions of the same unflagged `RB`; no simultaneous global `RBWJ` state is asserted. Since `W,J` are binary classical registers, every displayed MI/CMI is between 0 and 1, so

\[
\boxed{-3\le\Lambda_C\le2.}
\tag{D2.6}
\]

On the singlet-success branch the pair input is pure and independent of the remaining input and `R`. Its actual noisy Bob output and its whole actual environment are independent factors. Removing them changes neither `I(R:B)` nor `I(R:E)` nor `S(R)`. Hence the success score in (D2.4) is exactly the legal `A_{n-2}` score, with no output-discarding loss. This supersedes the looser `[-11,8]` ledger in the initial target document.

## D19.3. Optional stopping, explicit signed tails and sharper length constants

Let `tau_h` be the normalized pure full-reference input after history `h`. Average (D2.4) over the fresh uniform pair at each active history. By induction the finite instrument tree satisfies

\[
t(\tau)=E\,t(\tau_{T\wedge k})
+E\sum_{r=1}^{T\wedge k}\Lambda_r.
\tag{D3.1}
\]

Here `Lambda_r` is the current pair ledger before drawing its outcome, hence is known after the fresh setting and before that binary outcome. This does not require a quantum entropy-production martingale. The classical instrument-tree process in (D3.1) is a martingale by its conditional mean identity.

For fixed finite input dimension `d`, `0<=I(R:B)<=2S(R)<=2log d` implies

\[
-3\log d\le t(\tau_h)\le\log d.
\tag{D3.2}
\]

Moreover `|Lambda_r|<=3` and `ET<=4`. The stopped variables are dominated by the integrable variable `3log d+3T`, so (D3.1) converges by dominated convergence. Thus

\[
\boxed{t(\tau)=E\,t(\tau_{\rm out})+\mathcal C(\tau),\quad
\mathcal C(\tau)=E\sum_{r=1}^{T}\Lambda_r,\quad
-3/\pi\le\mathcal C\le2/\pi.}
\tag{D3.3}
\]

If `C^{<=k}` is the sum through `T wedge k`, then

\[
\boxed{|\mathcal C-\mathcal C^{\le k}|
\le3\sum_{r>k}\Pr(T\ge r)=\frac{3q^k}{\pi}\le12q^k.}
\tag{D3.4}
\]

The unresolved score contribution in (D3.1) is at most `4(log d)q^k` in absolute value. All these errors are effective at fixed length and contain no unknown leakage or capacity modulus.

For a maximizing local input, `E t_out<=a_{n-2}`. Conversely one can append a fixed physical pair singlet to any `A_{n-2}` input, preserving its score, so `a_n>=a_{n-2}`. Consequently

\[
\boxed{0\le a_n-a_{n-2}\le\frac2{\pi_n}
=\frac{8(n-1)}{n+2}\le8.}
\tag{D3.5}
\]

Deleting from both blocks, sequentially and always using the full current reference, gives

\[
0\le b_{n,m}-b_{n-2,m-2}
\le\frac2{\pi_n}+\frac2{\pi_m}.
\tag{D3.6}
\]

In particular `0<=b_n-b_{n-2}<=4/pi_n<=16`. These improve the inherited `32,64` constants but do not control the signed difference between the joint cost and two independently reoptimized local costs.

## D19.4. Nearmax propagation is weighted, not branchwise

Suppose `t(tau)>=a_n-epsilon`, with `epsilon>=0`; write the actual deficit `epsilon_0=a_n-t(tau)<=epsilon`. From (D3.3),

\[
D_{\rm out}:=a_{n-2}-E t_{\rm out}
=\mathcal C+\epsilon_0-(a_n-a_{n-2}).
\tag{D4.1}
\]

Therefore

\[
\boxed{0\le D_{\rm out}\le\epsilon+2/\pi_n\le\epsilon+8.}
\tag{D4.2}
\]

For each terminal history let `d_h=a_{n-2}-t(tau_h)>=0`. Markov's inequality gives the valid rare-branch statement

\[
\Pr(d_h>L)\le\frac{\epsilon+2/\pi_n}{L},\qquad L>0.
\tag{D4.3}
\]

There is no conclusion that every terminal history is nearmaximal. Joint two-block deletion has the identical average statement with `epsilon+2/pi_n+2/pi_m`. Starting with `o(n)` score deficit and deleting a single pair from each block preserves `o(n)` average deficit, without yielding an effective rate for that `o(n)`.

## D19.5. A useful positive closure: bounded quantum information in the complete transcript

Let `H=(C_1,J_1,...,C_T,J_T)` be the detailed stopped transcript. Let `Y,Z` be arbitrary compatible finite-dimensional external quantum systems that are untouched throughout the input comparison. At each active history `h`, the fresh setting `C` is independent of the conditional state of `YZ`. Thus

\[
I(Y:CJ\mid Z,h)=I(Y:J\mid ZC,h)
\le H(J\mid C,h)\le h_2(\pi_n).
\tag{D5.1}
\]

The first inequality uses nonnegativity of the entropy of a classical register conditioned on quantum systems. The last inequality is concavity of binary entropy, since the outcome probability averaged over the fresh setting is always `pi_n`, even for the conditional quantum input at history `h`.

Pad the record after stopping with deterministic dummy symbols. Applying the quantum CMI chain rule to a finite prefix, averaging over past classical histories, and using `Pr(T>=r)=q^{r-1}` gives

\[
I(Y:H_{\le k}\mid Z)
\le h_2(\pi_n)\sum_{r=1}^{k}q^{r-1}
\le\frac{h_2(\pi_n)}{\pi_n}.
\tag{D5.2}
\]

The complete record has finite Shannon entropy, as shown below; the finite-prefix CMIs converge monotonically to the complete-record CMI. Hence

\[
\boxed{I(Y:H\mid Z)\le\frac{h_2(\pi_n)}{\pi_n}
=H(\operatorname{Geom}(\pi_n))\le4.}
\tag{D5.3}
\]

One may replace 4 by `4h_2(1/4)<3.246`, since `(h_2(x)/x)'=log_2(1-x)/x^2<0` and `pi_n>=1/4`. Keeping 4 is convenient. In contrast the whole classical record entropy can grow:

\[
H(H)=H(T)+H(H\mid T)
\le\frac{h_2(\pi_n)}{\pi_n}+\frac{\log_2 M}{\pi_n}
\le4+4\log_2 M.
\tag{D5.4}
\]

For given `T`, all binary outcomes are fixed by first-success stopping and there are at most `M^T` setting sequences. Equations (D5.3) and (D5.4) distinguish the information carried about an untouched quantum system from the record's raw Shannon entropy.

**Essential restriction.** In (D5.3), `Z` must be untouched external memory. The final noisy Bob system is generated from history-dependent input states. It cannot be substituted for `Z`. In particular this proof supplies no bound of 4 on `I(R:H|B_terminal)`. Conditional information may be unlocked by the output. D19.7 gives an actual-model example of the underlying invalid inference, with its scope stated explicitly.

## D19.6. Full-purifier entropy and whole-environment leakage close at constant cost

Since every terminal Kraus operator is single and the initial reference purifies the complete input, each conditional `R A_{n-2}` state is pure. Ignoring the terminal record leaves the reference marginal unchanged. Therefore

\[
\boxed{E S(\tau_{\rm out})=S(\tau)-I(R:H).}
\tag{D6.1}
\]

This is an elementary equality: the cq mutual information is `S(R)-sum_h p_h S(R_h)`, and conditional purity identifies `S(R_h)=S(tau_h)`. Combining (D0.1), (D3.3), and (D6.1) gives the exact leakage relation

\[
S-2\ell_{\rm in}
=S-I(R:H)-2E\ell_{\rm out}+\mathcal C,
\]
\[
\boxed{E\ell_{\rm out}
=\ell_{\rm in}+\frac{\mathcal C-I(R:H)}2
\le\ell_{\rm in}+\frac1{\pi_n}\le\ell_{\rm in}+4.}
\tag{D6.2}
\]

All leakages here use the **true whole environment of the actual shortened physical channel**. Removing a pure input pair preserves leakage because its Stinespring output is a reference-independent tensor factor, as proved after (D2.6). No environment coordinate is discarded or replaced by a classical count. For deleting one pair from both blocks, the joint version is

\[
E\ell_{\rm out}\le\ell_{\rm in}+1/\pi_n+1/\pi_m\le\ell_{\rm in}+8.
\tag{D6.3}
\]

These positive relations preserve `o(n)` whole-environment leakage under a fixed number of reductions. After a linear number of separate reductions the displayed cost may be `O(n)`; the relations therefore do not prove the missing summable multiscale physical gain budget.

## D19.7. Actual full-rank quantum counterexample to an invalid conditioning inference

This example addresses only the claim

`W independent of R => I(R:W|actual Bob output)=0`.

It is **not** a counterexample to the particular stopped instrument, an existence-of-instrument theorem, a nearmaximality theorem, or the positive bound with untouched conditioning memory in D19.5.

Use `n=4`, for which the complete singlet has dimension `d=2`. A physical pair swap `U` acts on this singlet with eigenvalues `+1,-1`, hence `Tr U=0`. This follows from the singlet-pair branch dimension `dim A_2=1` and the total dimension 2, and is checked directly in the exact certificate. Let `tau=I_{A_4}/2` and let `|Phi>` be its full maximally entangled reference purification. Choose an independent fair bit `W`, apply `U^W`, then the actual channel `K_4`.

Put

\[
\rho_w=(\operatorname{id}_R\otimes K_4\operatorname{Ad}_{U^w})
(|\Phi\rangle\langle\Phi|).
\]

The two input purifications are orthogonal because

\[
\langle\Phi|(I\otimes U)|\Phi\rangle=\operatorname{Tr}U/2=0.
\tag{D7.1}
\]

The reference and Bob marginals are each independent of `W`: the input marginal is invariant and the channel is fixed. Consequently

\[
I(R:W)=I(B:W)=0,\quad
I(R:W\mid B)=I(RB:W)
=\chi(\{1/2,\rho_0;1/2,\rho_1\}).
\tag{D7.2}
\]

For completeness there is a quantitative positive lower bound on the whole target noise interval. Define `lambda=1-4p/3`, so `2/3<lambda<1`. In the Hilbert-Schmidt orthonormal physical Pauli basis, the tensor channel acts on Pauli weight `w` by `lambda^w`; on four qubits every eigenvalue is at least `lambda^4`. The same is true after adjoining the identity channel on `R`. Since the difference of the two orthogonal input projectors has HS norm `sqrt 2`,

\[
\|\rho_0-\rho_1\|_1\ge\|\rho_0-\rho_1\|_2
\ge\sqrt2\lambda^4.
\tag{D7.3}
\]

Quantum Pinsker in bits says `D(rho||sigma)>=||rho-sigma||_1^2/(2 ln2)`. One direct proof measures the positive part of `rho-sigma`, uses relative entropy data processing, and applies the binary classical inequality `D((a,1-a)||(b,1-b))>=2(a-b)^2/ln2`; the latter follows from its second derivative `1/[a(1-a)ln2]>=4/ln2` and its zero value and derivative at `a=b`. With `bar rho=(rho_0+rho_1)/2`, the two distances to the mean equal half the branch distance. Thus

\[
\boxed{I(R:W\mid B)
\ge\frac{\|\rho_0-\rho_1\|_1^2}{8\ln2}
\ge\frac{\lambda^8}{4\ln2}>0.}
\tag{D7.4}
\]

This is an actual-channel, complete-singlet, full-rank input example for **all** `0<p<1/4`. Its rank is 2 because this is the entire four-spin input. No nearmaximality is asserted. It provides the appropriate correction: use the untouched-memory hypothesis of D19.5, and retain the conditional record term explicitly whenever Bob is generated from the record-dependent input.

## D19.8. What has and has not been established

The stopped CP instrument, full-reference binary ledger and constant-cost reduction pass independent audit. The entropy and actual-environment formulas (D6.1)–(D6.3) are positive closure statements, beyond the scalar score accounting. The complete record has bounded information about untouched external quantum memory despite having `O(log n)` raw entropy.

No derivation above compares the **joint** stopped signed cost with the cost under lawful **externally reoptimized local** inputs. In particular no inequality of the form `G_{2n}<=theta G_n+sublinear error` with `theta<2`, no summable buffered physical remainder, no explicit physical gain tail and no analytical tight-rate formula follows from these results. The missing physical compensation cannot be replaced by transcript independence, omission of reference credits, pointwise nearmaximality of rare branches, or an unsupported one-letter relative entropy chain rule.

## Reproduction and certificate interpretation

Run `python research_round19/audit/verify_stopped_instrument.py`. It uses only exact integers and `Fraction` and explicit conditions that remain active under Python optimization. It independently builds full physical singlet bases at `n=2,4,6,8` from noncrossing valence bonds, checks dimension, total-spin annihilation, pair actions, scalar effects, singlet removal and coarse stopping effects through six rounds. The six-round effects are computed by the exact adjoint failure channel, which sums all histories without individually listing exponentially many paths. It also computes exact output HS differences in the actual four-spin cipher at three ordinary rational noise parameters and verifies (D7.3). It does not compute or optimize entropy or capacity. The all-length proofs are the analytic arguments above, not extrapolations from the finite checks.

## D19.9. An internally nearmax-certified adversarial construction

This lemma pays the global nearmaximality gap by a proved finite upper bound. It does not replace that requirement by a large numerical score.

Let `n,k` be even, `2<=k<=n-2`, and put `d_k=dim A_k`. Choose an exact maximizer `rho_core` for `b_{n-k,n-k}`; it exists by finite-dimensional compactness and continuity. In each physical input block append a `k`-spin singlet gadget, jointly in the pure maximally entangled state

\[
|\Phi_{d_k}\rangle_{G_1G_2}
=d_k^{-1/2}\sum_{a=1}^{d_k}|a\rangle|a\rangle.
\]

The product `rho=rho_core tensor Phi` is a legal physical input in `A_n tensor A_n`: each block is a product of a core singlet and a gadget singlet. The gadget is globally pure and has trivial reference, so its score is exactly zero under any channel. Additivity of entropies on the core/gadget product gives

\[
t(\rho)=b_{n-k,n-k}.
\tag{D9.1}
\]

Iterating the **proved** joint increment bound over `k/2` reductions, not invoking unknown capacity convergence,

\[
\boxed{0\le b_{n,n}-t(\rho)
=b_{n,n}-b_{n-k,n-k}\le8k.}
\tag{D9.2}
\]

Input mutual information is additive on products and nonnegative on the core:

\[
\boxed{I(A_n^{(1)}:A_n^{(2)})_\rho
=I(A_{n-k}^{(1)}:A_{n-k}^{(2)})_{\rho_{\rm core}}
+2\log_2d_k\ge2\log_2d_k.}
\tag{D9.3}
\]

For a faithful version take `0<delta<=1/2` and

\[
\widetilde\rho=(1-\delta)\rho+\delta\frac{I_{A_n\otimes A_n}}{d_n^2}.
\tag{D9.4}
\]

Its trace distance from `rho` is at most `delta`. Audenaert's Theorem 1 (<https://arxiv.org/pdf/quant-ph/0610146>) gives `|Delta S|<=delta log_2 D+h_2(delta)` in this range for states of dimension `D`. The total actual physical channel has Bob dimension `2^{2n}` and canonical environment dimension `4^{2n}`. Since `t=2S(B)-2S(E)-S(A)`, contractivity and the input dimension `d_n^2<=2^{2n}` give

\[
|t(\widetilde\rho)-t(\rho)|
\le 2(2n\delta+h_2(\delta))
+2(4n\delta+h_2(\delta))
+2n\delta+h_2(\delta)
=14n\delta+5h_2(\delta).
\tag{D9.5}
\]

The three input entropies in mutual information similarly give

\[
|I(A_n^{(1)}:A_n^{(2)})_{\widetilde\rho}
-I(A_n^{(1)}:A_n^{(2)})_{\rho}|
\le4n\delta+3h_2(\delta).
\tag{D9.6}
\]

Thus there are full-rank actual inputs with the certified bounds

\[
\boxed{b_n-t(\widetilde\rho)
\le8k+14n\delta+5h_2(\delta),}
\tag{D9.7}
\]
\[
\boxed{I(A_n^{(1)}:A_n^{(2)})_{\widetilde\rho}
\ge2\log_2d_k-4n\delta-3h_2(\delta).}
\tag{D9.8}
\]

To make the asymptotic scope explicit, choose even `k` of order `sqrt n` and `delta=2^{-n}`. The dimension formula

\[
d_k=\frac1{k/2+1}\binom{k}{k/2}
\ge\frac{2^k}{(k+1)(k/2+1)}
\]

follows because the largest binomial coefficient is at least the average `2^k/(k+1)`. Consequently the normalized score deficit is `o(1)`, while input block mutual information is `Omega(sqrt n)` and exceeds every constant multiple of `log n` eventually.

**Conclusion and limit.** A claim that *every* `o(n)`-nearmaximal input has `O(log n)` unscaled internal correlations is false, including on faithful actual inputs. This does not disprove that nearmaximal inputs have `o(n)` normalized correlations, nor does it refute a gain recurrence, a nearmax-specific extensive-correlation theorem, or the tight rate. It says that any proposed normal form must explicitly pay its allowed score-deficit scale and retain arbitrary sublinear gadgets.

## D19.10. Independent audit of constant input-correlation loss

For a pure input `R A_n Z`, leave the other input block `Z` untouched during deletion. Conditional purity and the entropy identities yield

\[
\begin{aligned}
I(A_n:Z)_{\rm in}-E_HI(A_{n-2}:Z)_{H}
&=I(RZ:H)+I(Z:H)-I(R:H)\\
&=I(Z:H)+I(Z:H\mid R).
\end{aligned}
\tag{D10.1}
\]

Both `R` and `Z` are untouched, so (D5.3) applies separately to the last two terms. Therefore

\[
\boxed{0\le I(A_n:Z)_{\rm in}-E_HI(A_{n-2}:Z)_{H}
\le2h_2(\pi_n)/\pi_n<6.492.}
\tag{D10.2}
\]

This independently verifies the root/A refinement. It concerns **input** correlations, before applying the respective physical channels, and keeps the complete conditional ensemble. A fixed number of stopped deletions cannot by itself erase an extensive amount of input quantum memory. The statement has no incompatible output-conditioning assumption.

## D19.11. An explicit true-bath information certificate of order p

This provides an independent finite-outcome lower bound beneath B's exact true-pair-bath Holevo envelope. It uses actual environment coherences, rather than replacing the bath by its diagonal Pauli probabilities.

For a fixed pair let `s=Tr(P_C tau)`. Complete singlet invariance implies its marginal is exactly `sP+(1-s)Q/3`, with the two projective branches having pair inputs `rho_0=P` and `rho_1=Q/3`. In the canonical true complement, bath basis labels are two Pauli errors with probabilities `w_I=1-p`, `w_a=p/3`. The environmental block on `|aI>,|Ia>`, for each `a=x,y,z`, is

\[
E_j\big|_{\{aI,Ia\}}
=w\begin{pmatrix}1&c_j\\c_j&1\end{pmatrix},
\quad w=\frac{p(1-p)}3,\quad c_0=-1,\quad c_1=\frac13.
\tag{D11.1}
\]

This follows directly from the Kraus Gram formula `E_{P,Q}=sqrt(w_Pw_Q)Tr(Q^dagger P rho_j)` and the two Werner correlations `Tr(sigma_a tensor sigma_a rho_0)=-1`, `Tr(sigma_a tensor sigma_a rho_1)=1/3`.

Measure the bath's exactly-one-nonidentity-error sector, and within it the symmetric/antisymmetric vectors `(|aI> plus/minus |Ia>)/sqrt2`, ignoring the axis label. Its total probability

\[
q_1=6w=2p(1-p)
\]

is independent of `J`. Conditioned on that sector, the antisymmetric probability is 1 for `J=0` and `1/3` for `J=1`; the symmetric probabilities are 0 and `2/3`. The outside-sector outcome has probability `1-q_1`, independent of `J`. Therefore the mutual information in this three-outcome classical measurement is exactly

\[
q_1\,\eta(s),\quad
\eta(s)=h_2\!\left(\frac{2(1-s)}3\right)
-(1-s)h_2(1/3).
\tag{D11.2}
\]

Data processing on the actual bath proves

\[
\boxed{\chi_p(s):=I(J:E_{\rm pair})
\ge2p(1-p)\eta(s).}
\tag{D11.3}
\]

For `0<s<1`, the two conditional measurement laws differ and both priors are positive, so `eta(s)>0` by strict positivity of classical relative entropy. Thus this is explicitly order `p` for fixed nontrivial prior, whereas generic double replacement has weight `(4p/3)^2`. It can be combined with, or lie below, the exact 16-dimensional bath spectrum; it is not asserted to equal that quantum Holevo quantity.

Combined with the separately audited coherent-flag bound `I(W:RB)<=h_2(s)-chi_p(s)`, it yields a valid actual-weighted signed upper bound

\[
\Lambda_C\le2[h_2(s)-2p(1-p)\eta(s)]
-2I(W:B)-I(R:J)-2I(R:J\mid B).
\tag{D11.4}
\]

This strengthens a scalar local cost envelope, while retaining all negative credits and the full physical reference. It supplies no comparison with externally reoptimized local maxima, so it does not close the missing joint-local bridge.

## D19.12. Independent audit of the optimizer-support relative-entropy condition

This is the stronger C-branch condition, independently checked here. It holds for any finite-dimensional channel `N`, with its whole complement `N^c`. Let `tau_*` be an **exact** maximizer of `t_N`, and let `C=supp tau_*`. All inverses and logarithms below are restricted to the indicated positive supports. For every density `sigma` supported on `C`,

\[
\boxed{a(N)-t_N(\sigma)
=2D(N\sigma\Vert N\tau_*)
-2D(N^c\sigma\Vert N^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.}
\tag{D12.1}
\]

**Support and derivative proof.** Because `tau_*>0` on `C`, every such `sigma` obeys `q sigma<=tau_*` for some `q>0`. Positivity of the two channels proves support inclusion for both output relative entropies. They are finite. Every traceless Hermitian perturbation `X=P_C X P_C` is allowed with both sufficiently small positive and negative coefficients. The entropy derivative, on these fixed supports, shows that

\[
P_C\left[\log\tau_*
+2N^{c\,*}(\log N^c\tau_*)
-2N^*(\log N\tau_*)\right]P_C=\gamma P_C
\tag{D12.2}
\]

for a scalar `gamma`. The derivative's identity terms cancel against `Tr X=0`. Write the bracket as `H_*`. For `Delta=sigma-tau_*`, expand each entropy using

\[
S(\sigma)-S(\tau_*)
=-\operatorname{Tr}(\Delta\log\tau_*)-D(\sigma\Vert\tau_*).
\]

The exact score expansion is

\[
t_N(\sigma)-t_N(\tau_*)
=\operatorname{Tr}(\Delta H_*)
-2D(N\sigma\Vert N\tau_*)
+2D(N^c\sigma\Vert N^c\tau_*)
+D(\sigma\Vert\tau_*).
\]

Equation (D12.2) makes the linear term zero. Maximality gives the final nonnegative sign, proving (D12.1), including boundary `sigma`.

There is also a useful finite ensemble version that needs no lower bound on the least nonzero eigenvalue. For **any** legal input-preserving ensemble `tau=sum p_h eta_h`, let `chi_A,chi_B,chi_E` be its input, receiver and whole-environment Holevo quantities. If `tau` has score deficit at most `epsilon`, then `sum p_h t(eta_h)<=a(N)` and the entropy identity give

\[
\chi_A+2\chi_E-2\chi_B\le\epsilon,
\qquad
\boxed{\chi_B-\chi_E\ge(\chi_A-\epsilon)/2.}
\tag{D12.3}
\]

At an exact maximizer, data processing `chi_B<=chi_A` further implies `chi_B>=chi_A/2` and `chi_E<=chi_A/2`. For a stopped Bayesian ensemble, `chi_A=I(R:H)` and all states are on the original channel domain, so this is a lawful optimizer constraint. It is distinct from the actual projective spin label in the pair-bath theorem.

**Scope.** The relative-entropy order is on the *specific optimal support*. It is not asserted on the full ambient singlet space or with arbitrary extra quantum memory. It has not been tensorized between the joint optimizer and independently chosen local optimizers. An epsilon-nearmax state has no uniform derivative version of (D12.1) without further control; a rare-mixture passage would otherwise introduce `epsilon/q` and small spectral probabilities. These missing conditional/support comparisons are part of the remaining physical bottleneck, rather than consequences of ordinary relative-entropy data processing.

## D19.13. The actual W and J families have a lawful common nearmax center

This independently checks root's final one-step bridge. Let `N=K_n tensor K_m`, let `tau` have actual deficit `epsilon_tau=a(N)-t_N(tau)<=epsilon`, and fix a physical pair swap `U` in the first block. Set `mu=(tau+U tau U)/2=P tau P+Q tau Q`. Both input ensembles below preserve the same legal `mu`:

* The fair random-swap ensemble `W` has inputs `tau,U tau U`, with each score exactly `t_N(tau)` by actual physical covariance.
* The retained-`n` projective ensemble `J` has inputs `P tau P/s,Q tau Q/(1-s)`, with their original-domain physical scores.

Let `chi_X^W` be the ordinary input/whole-channel Holevo quantities of the first ensemble, with no extra reference in `X=A,B,E`. Entropy expansion gives exactly

\[
\delta_N(\mu)=\epsilon_\tau+\chi_A^W+2\chi_E^W-2\chi_B^W
\le\epsilon+3\chi_A^W\le\epsilon+3.
\tag{D13.1}
\]

We used ordinary data processing `0<=chi_B,chi_E<=chi_A` and the binary-label bound `chi_A<=1`. Thus the general finite nearmax Holevo/conditional order can be applied to each actual ensemble, separately at center `mu`. Their legal mean deficits are

\[
E_W\delta_N(\tau_W)=\epsilon_\tau,\qquad
E_J\delta_N(\tau_J)=\epsilon_\tau+\Lambda_C\in[0,\epsilon+2].
\tag{D13.2}
\]

For any input-preserving ensemble `H` of `mu`, let `B_J^H=E_Ht_N(eta_H)-t_N(mu)` and `B_2^H=E_Ht_{K_m}(eta_{H,2})-t_{K_m}(mu_2)`. The exact conditional identity is

\[
2[I(H:B_1|B_2)-I(H:E_1|E_2)]-I(H:A_1|A_2)
=-B_J^H+B_2^H\ge B_2^H-\delta_N(\mu).
\tag{D13.3}
\]

The `J` version retains its actual local credit. For `W`, the block-2 marginal is identical in both branches, so `B_2^W=0`, and the left side is **exactly** `epsilon_tau-delta_N(mu)`. This makes clear why this valid common-center construction supplies no new difference estimate by itself.

No simultaneous classical `W,J` state, state-dependent free covariance, or posterior input substitution is needed. It resolves the one-step *legality* mismatch at the cost of the explicit center deficit. It does not permit subtracting two lower bounds, provide summable accumulation, compare the distinct external local optimizer centers, or close the transverse physical credit inequality.
