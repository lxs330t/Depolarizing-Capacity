# A19: stopped pair deletion with the complete reference

This branch proves a finite, exact input reduction. It does not determine the capacity or supply an effective tail for the joint gain. All logarithms in entropy expressions are base 2; `ln` is natural. No priority claim is made. The binary random-SWAP proof was obtained independently by branches A and C and checked by D. The constant information bound for the stopped transcript was first supplied by D; a complete proof is included below.

## A19.1. Model and a fixed auxiliary channel

Let $n\ge2$ be even, let $A_n=M_{n,0}$ be the **complete** $n$-qubit singlet multiplicity space, and identify it with its physical embedding. Let
\[
\mathcal N_p=(1-p)\operatorname{id}
 +\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\qquad K_n=\mathcal N_p^{\otimes n}|_{A_n}.
\tag{A19.1}
\]
The claims below hold for every $p\in[0,1]$ for which (A19.1) is a channel; in particular they hold uniformly on the target interval $I\Subset(0,1/4)$. They use the actual IID channel, not a replacement noise or one selected parameter value.

An arbitrary finite-dimensional input $Z$ and fixed CPTP channel $L:Z\to B_Z$ may be present. All the deletion operations act on $A_n$ only. Set
\[
\begin{split}
v_n(L)&=\max_{\tau\in\mathcal S(A_n\otimes Z)}t_{K_n\otimes L}(\tau),\\
t_K(\tau)&=2I_c(\tau,K)-S(\tau)
 =2I(R:B)-3S(R)=S(\tau)-2\ell_K(\tau),\\
\ell_K(\tau)&=I(R:E).
\end{split}
\tag{A19.2}
\]
Here $|\psi\rangle_{R A_n Z}$ is a complete purification of the input, and $E$ is the **whole true complementary output** of $K_n\otimes L$. For each conditioned pure branch the same convention is used; a branch reference need not have the same marginal as the original reference. The auxiliary channel includes, as a special case, a second noisy singlet block. Thus $a_n=v_n(\mathbb C)$ and $b_{n,m}=v_n(K_m)$.

The fixed-reference functional
\[
J_R(\omega_{RB})=2I(R:B)_\omega-3S(R)_\omega
\tag{A19.3}
\]
is useful even for mixed reference extensions. For a classical label $X$, direct expansion of the two conditional entropies gives
\[
J_R(\omega_{RB})
=\sum_xp_xJ_{R_x}(\omega^x_{RB})
 -I(R:X)_\omega-2I(R:X|B)_\omega.
\tag{A19.4}
\]
This formula is valid when the $R_x$ marginals vary. If $X$ is independent of $R$, the first correction vanishes. Whenever the conditional $R A$ state is pure, its conditional $J$ equals the original physical $t$ of that branch. For a general mixed extension supported on a legal input space, resolving it into pure states and applying (A19.4) proves $J\le\max t$. This is the lawful comparison rule used here.

Write
\[
d=\log_2\dim(A_n\otimes Z).
\]
For every branch under discussion,
\[
-3d\le -3S(R)\le t\le S(R)\le d,
\qquad 0\le v_n(L)\le d.
\tag{A19.5}
\]
The bounds follow from $0\le I(R:B)\le2S(R)$. The maximum is nonnegative because any pure input has $t=0$. Adding a pure physical two-spin singlet to an input in $A_{n-2}\otimes Z$ preserves its score, including after the true noisy channel, so
\[
\Delta v_n:=v_n(L)-v_{n-2}(L)\ge0.
\tag{A19.6}
\]

## A19.2. Pair geometry and legal branch states

For an unordered physical pair $C=\{i,j\}$, define
\[
U_C=\operatorname{Swap}_{ij},\qquad
P_C=\frac{I-U_C}{2},\qquad Q_C=\frac{I+U_C}{2}.
\tag{A19.7}
\]
They project the pair onto spin 0 and spin 1. Both commute with total spin and preserve $A_n$. Since $U_{ij}=2\boldsymbol S_i\cdot\boldsymbol S_j+I/2$, total spin zero gives
\[
\sum_{i<j}\boldsymbol S_i\cdot\boldsymbol S_j=-\frac{3n}{8}I,
\quad
\sum_C P_C=\frac{n(n+2)}8 I=:c_nI.
\tag{A19.8}
\]
With $M_n=\binom n2$, set
\[
\pi=\pi_n=\frac{c_n}{M_n}=\frac{n+2}{4(n-1)},\qquad q=1-\pi.
\tag{A19.9}
\]
Thus $1/4<\pi\le1$, $0\le q<3/4$. The endpoint $n=2$ has $\pi=1,q=0$.

For fixed $C$, the singlet space splits as
\[
A_n\cong M_{n-2,0}\oplus M_{n-2,1}.
\tag{A19.10}
\]
In the first summand the physical pair is its unique pure singlet and the rest is in its complete singlet space. In the second, the remaining spin-1 carrier and the pair spin-1 carrier form their unique spin-1 singlet. The pair carrier has multiplicity one in both cases. Consequently, projecting a pure $R A_n Z$ input by $P_C$ or $Q_C$ leaves a pure branch after factoring out the fixed carrier singlet. In the $P_C$ branch, deleting the pair gives a legal pure-reference input in $A_{n-2}\otimes Z$. In the $Q_C$ branch, adding the canonical two-spin completion to the rest reconstructs **exactly the projected original $n$-spin state**. There is no unspecified recovery or approximation in this failure branch.

Let $D_C:P_CA_n\to A_{n-2}$ be the partial bra of the normalized pair singlet followed by a fixed relabeling of the remaining physical sites. It obeys $D_C^*D_C=P_C$. In a successful branch the noisy pair output is independent of $R$, $Z$, and the remaining outputs, so removing it leaves $J_R$, $t$, and the leakage to the complete remaining environment unchanged.

## A19.3. A sharper exact one-step signed ledger

Fix a pure input and one pair $C$. The nonselective input instrument is
\[
\mathcal M_C(\rho)=P_C\rho P_C+Q_C\rho Q_C
 =\frac12(\rho+U_C\rho U_C^*).
\tag{A19.11}
\]
The actual IID channel obeys the exact covariance
\[
K_n\operatorname{Ad}_{U_C}
=\operatorname{Ad}_{U_C}^{B}K_n.
\tag{A19.12}
\]
This is a physical pair permutation, not a logical unitary assumed to have a free implementation. The following are two different extensions of the same nonselective $R B$ marginal:

* Random-SWAP extension: choose a fair independent bit $W$, apply $U_C^W$ to the input, and keep $W$. Its two output scores are the same as the original score by (A19.12), and $I(R:W)=0$.
* Projective extension: apply $P_C,Q_C$ and keep $J\in\{0,1\}$. Both normalized pure-reference branches have the legal scores $t_0,t_1$ identified in A19.2.

Apply (A19.4) first to $W$, then to $J$. It gives
\[
\begin{split}
t(\tau)&=J_R(\mathcal M_C\tau)+2I(R:W|B)_{\mathrm{swap}},\\
J_R(\mathcal M_C\tau)
 &=p_0t_0+p_1t_1-I(R:J)_{\mathrm{proj}}
 -2I(R:J|B)_{\mathrm{proj}}.
\end{split}
\tag{A19.13}
\]
Therefore the exact signed reward is
\[
\boxed{t(\tau)=p_0t_0+p_1t_1+\Lambda_C(\tau),}
\tag{A19.14}
\]
\[
\boxed{\Lambda_C
=2I(R:W|B)_{\mathrm{swap}}
 -I(R:J)_{\mathrm{proj}}
 -2I(R:J|B)_{\mathrm{proj}},\qquad -3\le\Lambda_C\le2.}
\tag{A19.15}
\]
Every MI or CMI of a classical binary register is between 0 and 1. This proves the bounds. The two extensions in (A19.15) **must not be merged into a fictitious joint $WJ$ state**. The identity does not require such a state.

For comparison with the original discarded-pair ledger, let $B_-$ be the original outputs outside the pair, let $B_C$ be the original pair output, and let $B'_C$ be the actually noisy canonical completed pair in branch $J=1$. The same score difference is
\[
\begin{split}
\Lambda_C={}&2I(R:B_C|B_-)_{\mathrm{original}}
 -I(R:J)_{\mathrm{proj}}
 -2I(R:J|B_-)_{\mathrm{proj}}\\
 &\quad-2p_1I(R:B'_C|B_-,J=1)_{\mathrm{completed}}.
\end{split}
\tag{A19.16}
\]
Indeed, removing the original pair costs the first term. Applying the projective flag to the common $RB_-$ marginal uses (A19.4). Reintroducing the completed pair contributes the last nonnegative branch term; the success pair contributes zero. This proves the original ledger without changing its systems. Formula (A19.15) exploits the stronger exact permutation identity and improves its universal upper bound from 8 to 2.

## A19.4. The stopped operation is an actual CPTP instrument

Repeat: choose a fresh independent uniform pair $C$; project with $P_C,Q_C$; stop on $P_C$, otherwise remain in the same legal $A_n$ and repeat. Retain **every pair label and every outcome**. Since all preterminal outcomes are failures, a terminal history is $h=(C_1,\ldots,C_t)$, with $t=T$. Its Kraus operator, from $A_n$ to the canonical $A_{n-2}$, is
\[
L_h=M_n^{-t/2}D_{C_t}Q_{C_{t-1}}\cdots Q_{C_1}.
\tag{A19.17}
\]
The order in this product is physical and is not commuted. Let
\[
\mathcal F(X)=\frac1{M_n}\sum_C Q_CXQ_C,
\qquad
\mathcal S^*(I)=\frac1{M_n}\sum_C P_C=\pi I.
\tag{A19.18}
\]
Because $\mathcal F^*(I)=qI$, induction gives
\[
\boxed{\sum_{|h|=t}L_h^*L_h
=(\mathcal F^*)^{t-1}(\pi I)
=\pi q^{t-1}I.}
\tag{A19.19}
\]
The probability sum is geometric and equals one. Thus
\[
\mathcal E_n(\rho)=\sum_{t\ge1}\sum_{|h|=t}
 |h\rangle\langle h|\otimes L_h\rho L_h^*
\tag{A19.20}
\]
is CP and TP, including after tensoring any quantum reference. It has exactly one Kraus operator per detailed history. The classical record has countable alphabet; its total probability is one and the input/output quantum dimensions are finite.

For any untouched external system $Y$, the POVM identity (A19.19) gives
\[
\rho_{Y,T=t}=\pi q^{t-1}\rho_Y.
\tag{A19.21}
\]
Hence $T$ is independent of the complete reference and
\[
\Pr(T=t)=\pi q^{t-1},\qquad
\Pr(T>k)=q^k,\qquad \mathbb ET=\pi^{-1}\le4.
\tag{A19.22}
\]
The detailed pair sequence is not independent of the reference after conditioning on the observed stopping history. A coupling of coarse success/failure bits across different inputs is valid because their conditional probability is always $\pi$; a coupling that identifies their detailed conditional pair transcripts is not justified.

For a finite cutoff $k$, the accumulated success effect is $(1-q^k)I$, while the unfinished effect is $q^kI$. Replace the latter CP branch by an abort channel into a fixed normalized state with an orthogonal abort record. On the common enlarged output space containing both successful and abort records,
\[
\boxed{\|\mathcal E_n-\mathcal E_n^{[k]}\|_\diamond\le2q^k.}
\tag{A19.23}
\]
This follows because the two maps agree on all successful branches up to $k$, and each remaining CP map is $q^k$ times a channel. It is uniform in all inputs and references.

This is an input-comparison instrument. Its projections occur before evaluating the respective legal inputs through the true channel. No repeated free measurement on Bob or extra LOCC communication resource has been asserted.

## A19.5. Finite telescoping, tails, and sharp length increments

At every conditional preterminal state apply the one-step identity (A19.14), averaging the next uniform pair. Write $Lambda_r$ for its conditional signed reward at step $r$. At finite depth $k$, exact scalar telescoping gives
\[
\begin{split}
t(\tau)={}&\mathbb E[\mathbf1_{T\le k}\,t(\tau_H)]
 +\mathbb E[\mathbf1_{T>k}\,t(\tau_{\mathrm{fail},k})]\\
 &+\mathbb E\sum_{r=1}^{T\wedge k}\Lambda_r.
\end{split}
\tag{A19.24}
\]
All references here are the actual conditional branches of the original complete reference. There is no replacement by a fresh marginal purifier midway through the identity.

The unfinished terminal score and its eventual successful score both lie in $[-3d,d]$. Their contribution difference is at most $4dq^k$. Also, since $|\Lambda_r|\le3$,
\[
\mathbb E\sum_{r>k}^{T}|\Lambda_r|
\le3\mathbb E(T-k)_+=\frac{3q^k}{\pi}.
\tag{A19.25}
\]
The stopped cost
\[
\mathcal C(\tau)=\mathbb E\sum_{r=1}^{T}\Lambda_r
\tag{A19.26}
\]
is therefore absolutely integrable. Taking $k\to\infty$ in (A19.24) proves
\[
\boxed{t(\tau)=\mathbb E_Ht(\tau_H)+\mathcal C(\tau),
\qquad -\frac3\pi\le\mathcal C(\tau)\le\frac2\pi.}
\tag{A19.27}
\]
The last inequality uses the **signed** upper bound $Lambda_r\le2$, not the absolute bound 3. An elementary bounded scalar reward and a geometric tail prove all stopping assertions; a quantum optional stopping theorem is not needed.

For every even $n\ge2$ and every fixed auxiliary $L$, maximize the left side of (A19.27) and upper-bound every successful terminal score by $v_{n-2}(L)$. Together with (A19.6),
\[
\boxed{0\le v_n(L)-v_{n-2}(L)
\le\frac2{\pi_n}=\frac{8(n-1)}{n+2}\le8.}
\tag{A19.28}
\]
At $n=2$ the first block is one dimensional, so the difference is actually zero. In particular
\[
\boxed{0\le a_n-a_{n-2}\le8,\qquad
0\le b_{n,n}-b_{n-2,n-2}\le16.}
\tag{A19.29}
\]
To prove the second bound, first apply (A19.28) with $L=K_n$, then with the blocks interchanged and $L=K_{n-2}$. More precisely its upper bound is $4/\pi_n=16(n-1)/(n+2)$. All operations use actual noisy pairs.

## A19.6. Nearmaximality propagates only in the weighted mean

Suppose the initial score is $v_n(L)-\epsilon$, with $\epsilon\ge0$. The terminal mean deficit is
\[
D_{\mathrm{out}}
:=v_{n-2}(L)-\mathbb E_Ht(\tau_H)\ge0.
\tag{A19.30}
\]
Equation (A19.27) gives the exact equality and uniform bound
\[
\boxed{D_{\mathrm{out}}
=\epsilon+\mathcal C(\tau)-\Delta v_n
\le\epsilon+\frac2\pi-\Delta v_n\le\epsilon+8.}
\tag{A19.31}
\]
For two sequential block deletions the corresponding bound is $\epsilon+4/\pi_n\le\epsilon+16$. It is a weighted average over complete histories. It does **not** imply that every terminal branch is nearly optimal, that the input marginals are locally near optimal, or that all failure descendants stay near optimal.

A precise fixed-pair necessary condition is also available. The successful branch score is at most $v_{n-2}$ and the failure branch score at most $v_n$. For the original input of deficit $\epsilon$, (A19.14) implies
\[
\boxed{\Lambda_C(\tau)\ge p_{0|C}\Delta v_n-\epsilon\ge-\epsilon.}
\tag{A19.32}
\]
In particular all fixed-pair rewards of an exact maximizing input are nonnegative. This assertion applies to that maximizing input, not automatically to all of its conditioned failure descendants.

## A19.7. The full transcript has constant information about untouched systems

Its Shannon entropy need not be constant: the elementary bound is
\[
H(H)\le H(T)+\mathbb ET\log_2M_n
=\frac{h_2(\pi)+\log_2M_n}{\pi}=O(\log n).
\tag{A19.33}
\]
However, its input-dependent information is much smaller. For **any** initial $\rho_{Y Z_0 A_n Z}$, suppose $Y,Z_0$ are left untouched by the entire stopped instrument. The system $Z_0$ here is arbitrary quantum side information, distinct from the input auxiliary $Z$. Then
\[
\boxed{I(Y:H|Z_0)\le H(T)
=\frac{h_2(\pi)}\pi
\le4h_2(1/4)<3.246.}
\tag{A19.34}
\]
This theorem was supplied by the independent audit branch D. Here is a direct finite proof. Pre-draw $k$ independent uniform pair labels $C^k$, before any input operation. Run the projectors until success or until $k$ failures. Let $T_k=T$ if $T\le k$, and $T_k=k+1$ otherwise. For every fixed $C^k$ the complete instrument, including all its success and abort outcomes, is trace preserving. It cannot change the joint $Y Z_0$ marginal. Thus its final marginal satisfies
\[
\rho_{Y Z_0 C^k}=\rho_{Y Z_0}\otimes\rho_{C^k},
\quad I(Y:C^k|Z_0)=0.
\tag{A19.35}
\]
The retained truncated history $H_k$ is a deterministic function of $(C^k,T_k)$. Data processing, the chain rule, and nonnegativity of conditional entropy for a classical register give
\[
\begin{split}
I(Y:H_k|Z_0)
&\le I(Y:C^k,T_k|Z_0)\\
&=I(Y:T_k|Z_0,C^k)\\
&\le H(T_k|Z_0,C^k)\le H(T_k).
\end{split}
\tag{A19.36}
\]
The marginal stopping distribution is truncated geometric, so
\[
H(T_k)=h_2(\pi)\sum_{r=0}^{k-1}q^r
=\frac{h_2(\pi)}\pi(1-q^k).
\tag{A19.37}
\]
The finite histories refine monotonically to the full a.s.-finite history. Their conditional mutual informations increase to $I(Y:H|Z_0)$. For finite-dimensional $Y$, the remaining conditional contribution is at most $2q^k\log_2\dim Y$, which also proves this convergence directly. Taking the limit proves (A19.34). The function $h_2(\pi)/\pi$ is decreasing: its derivative is $\log_2(1-\pi)/\pi^2\le0$. Its maximum for $\pi\ge1/4$ is therefore the displayed constant. At $n=2$ the transcript is deterministic.

Two distinctions are essential. Although $T$ alone is reference independent, the full history can contain reference information. Conversely, the **quantum outputs after the instrument are not untouched side information**. Consequently (A19.34) does not imply $I(R:H|B_{\mathrm{final}})\le H(T)$. Conditioning on an altered or channel-generated quantum output can reveal additional correlation. The theorem does not collapse the score ledger to a small unconditional classical quantity.

## A19.8. Exact entropy and true-environment leakage propagation

For a pure $R A_n Z$ input, every full-history Kraus branch is pure on $R A_{n-2}Z$. The unconditional reference marginal remains the original one because the instrument is TP. Hence the efficient-instrument entropy identity is exact:
\[
\boxed{S(\tau)-\mathbb E_HS(\tau_H)
=S(R)-\mathbb E_HS(R_H)=I(R:H).}
\tag{A19.38}
\]
In particular this entropy loss is between zero and $h_2(\pi)/\pi<3.246$, uniformly in $n$, input rank, and the size of the reference. This is the familiar entropy-reduction identity for an efficient quantum instrument, applied here to the explicitly normalized countable stopped instrument. Its countable limit is controlled by the finite-dimensional reference and (A19.22).

There is also a precise limitation on decorrelation by this reduction. Regard $Z$ as the other input block and leave it untouched during the deletion. Apply the efficient-instrument entropy identity to $A_n$ with purifier $RZ$, to $A_nZ$ with purifier $R$, and apply the cq entropy identity to the unchanged average marginal on $Z$. Subtracting gives
\[
\boxed{I(A_n:Z)_\tau-\mathbb E_H I(A_{n-2}:Z)_{\tau_H}
=I(Z:H)+I(Z:H|R)
\in\left[0,\frac{2h_2(\pi)}{\pi}\right].}
\tag{A19.38a}
\]
The upper bound follows from (A19.34), since both $Z$ and $R$ are untouched systems for this input instrument. Thus a family with extensive internal input correlation retains that correlation in its weighted terminal ensemble up to an explicit constant. This all-input statement does not exhibit an internally near-optimal counterexample, but it rules out claiming that the stopped reduction by itself forces all quantum memory into a weak-correlation sector. No claim about correlation after the incompatible original and shortened Bob channels follows from (A19.38a).

Use $t=S-2\ell$ separately for the original true channel and for every shortened true-channel branch. Combining (A19.27) and (A19.38),
\[
\boxed{\mathcal C(\tau)
=I(R:H)+2\left[\mathbb E_H\ell_{K_{n-2}\otimes L}(\tau_H)
 -\ell_{K_n\otimes L}(\tau)\right].}
\tag{A19.39}
\]
This equality compares physical quantities evaluated on their own original or terminal states; it does not assume that their incompatible environments are systems in one common state. In a successful projection the removed pure singlet pair, including its noisy environment, is independent of $R$, so using the whole shortened-channel environment in (A19.39) is exact.

The signed reward bound and $I(R:H)\ge0$ now prove a finite all-input leakage estimate:
\[
\boxed{\mathbb E_H\ell_{K_{n-2}\otimes L}(\tau_H)
\le\ell_{K_n\otimes L}(\tau)+\frac1\pi
\le\ell_{K_n\otimes L}(\tau)+4.}
\tag{A19.40}
\]
The lower estimate, when useful, is
\[
\mathbb E_H\ell_{\mathrm{out}}
\ge\ell_{\mathrm{in}}-\frac{3+h_2(\pi)}{2\pi}.
\tag{A19.41}
\]
Two sequential block deletions increase the mean whole-environment leakage by at most $2/\pi_n\le8$. Thus one stopped deletion preserves a sublinear leakage family up to an explicit additive constant. A linear number of deletions would still accumulate a possible linear error; this fact alone does not prove an effective capacity or gain tail.

Equation (A19.39) also gives the conceptual compression of the remaining cost. If an additional physical estimate showed that the terminal mean true leakage does not exceed the original leakage, then $\mathcal C\le h_2(\pi)/\pi$. Such leakage monotonicity has **not** been proved; the stopped input operation is not a postprocessing of the original complement. The exact positive leakage shift in (A19.39), rather than uncontrolled growth of transcript information, is the missing cost component.

## A19.9. A global nearmaximality occupation budget

This is a finite consequence beyond terminal score bookkeeping. It controls how much weight can visit globally poor failure states without declaring every branch near optimal. It still concerns the same joint optimization $v_n(L)$, and supplies no local-marginal replacement.

Assume $n\ge4$, so $0<q<1$. After $r$ failures, let $\rho_r$ be the normalized preterminal state, and put
\[
\delta_r=v_n(L)-t(\rho_r)\ge0,
\qquad d_r=\mathbb E[\mathbf1_{T>r}\delta_r],
\qquad d_0=\epsilon.
\tag{A19.42}
\]
Every state at this time remains in the original domain $A_n\otimes Z$. The score bounds imply $d_r\le4d q^r$. Define
\[
\Delta=\Delta v_n,\qquad
\eta=2-\pi\Delta\ge0,\qquad
A=\epsilon+\frac\eta\pi
=\epsilon+\frac2\pi-\Delta.
\tag{A19.43}
\]
The nonnegativity of $\eta$ follows from (A19.28). At one live state, let $delta_0^{\rm child}$ use the shorter optimum $v_{n-2}$ on success, and let $delta_1^{\rm child}$ use $v_n$ on failure. Uniformly averaging the pair and using (A19.14),
\[
\mathbb E[\delta_J^{\rm child}\mid\rho_r]
=\delta_r+\overline\Lambda(\rho_r)-\pi\Delta
\le\delta_r+\eta.
\tag{A19.44}
\]
Discarding the nonnegative success deficit, multiplying by the live-state probability, and averaging gives
\[
d_{r+1}\le d_r+\eta q^r,
\quad
\boxed{d_r\le\min\{A,4d q^r\}.}
\tag{A19.45}
\]
Consequently
\[
\boxed{\mathbb E\sum_{r=0}^{T-1}\delta_r
\le B_n:=\sum_{r\ge0}\min\{A,4d q^r\}.}
\tag{A19.46}
\]
This bound is explicit, finite, and keeps all rare histories weighted. If $A=0$, the left side is zero. If $A>0$, define
\[
k_*=
\left\lceil\frac{\ln_+(4d/A)}{\ln(1/q)}\right\rceil,
\qquad\ln_+x=\max\{0,\ln x\}.
\tag{A19.47}
\]
Splitting the series at $k_*$, where $4dq^{k_*}\le A$, proves
\[
\boxed{B_n\le A\left(k_*+\frac1\pi\right).}
\tag{A19.48}
\]
When $\epsilon=O(1)$ and $\log\dim Z=O(n)$, this is $O(\log n)$ with fully displayed constants. The case $n=2$ has $T=1$ and occupation exactly $\epsilon$. The degenerate dimension $d=0$ has all deficits zero.

An immediately effective version requires no knowledge of $\Delta v_n$ at all: replace $A$ everywhere in the minimum-series bound by $A_0=\epsilon+2/\pi$. The function $\sum_r\min\{A,4dq^r\}$ is increasing in $A$, so the resulting bound, and (A19.47)–(A19.48) with $A_0$ in place of $A$, remain valid. This distinguishes an optional sharper optimum-dependent bound from a completely explicit uniform one.

Two rigorous uses of the budget are
\[
\mathbb E\sum_{r<T}\sqrt{\delta_r}
\le\sqrt{\frac{B_n}\pi},
\qquad
\mathbb E\#\{r<T:\delta_r\ge u\}\le\frac{B_n}{u}\quad(u>0).
\tag{A19.49}
\]
The first is Cauchy–Schwarz on the measure assigning mass to each live history-step; its total mass is $\mathbb ET=1/\pi$. The second is Markov's inequality on that same measure. Since $|\Lambda|\le3$, the total absolute reward on steps with global deficit at least $u$ is at most $3B_n/u$.

These inequalities can support a future estimate valid on globally near-optimal descendants, while controlling the rest by a weighted error. They cannot validate an estimate requiring each *marginal* to be locally near optimal. Global optimization over $A_n\otimes Z$ and local marginal optimization over $A_n$ are different problems.

## A19.10. Lawful joint-versus-local accounting, and the remaining bridge

Apply the stopped instrument to one exact local maximizer, and define
\[
D_{\rm loc}=a_{n-2}-\mathbb E t_{\rm loc,out}\ge0.
\]
Apply the two sequential block instruments to an exact joint maximizer, and define
\[
D_{\rm joint}=b_{n-2,n-2}-\mathbb E t_{\rm joint,out}\ge0.
\]
The stopped ledgers give exactly
\[
\Delta a_n=\mathcal C_{\rm loc}-D_{\rm loc},\qquad
\Delta b_n=\mathcal C_{\rm joint}-D_{\rm joint},
\tag{A19.50}
\]
\[
\boxed{\Delta G_n
=(\mathcal C_{\rm joint}-D_{\rm joint})
 -2(\mathcal C_{\rm loc}-D_{\rm loc}).}
\tag{A19.51}
\]
Both comparisons use external legal maxima. They do not obtain local inputs by assuming Bob's conditional posterior is a freely available input ensemble. They also do not identify local and joint detailed histories. Formula (A19.51) is exact accounting, not a bound on its right side.

The present branch establishes that a single reduction has constant score cost, constant true-leakage cost, constant reference information, and a logarithmic global-deficit occupation budget. To advance the gain tail one still needs a physical compensation estimate for the *difference* of the two net costs in (A19.51). The exact whole-environment form (A19.39) identifies where such an estimate must act: reference information plus the joint-versus-local difference in true leakage shifts, while keeping the reoptimization deficits. Nonnegativity of original nearmax leakage or the constant mean stopping time does not give that estimate.

The root branch studies the erased-transcript physical operator independently and finds slow modes; therefore geometric stopping alone is not a dimension-uniform mixing theorem. Branch A's bounds do not claim otherwise. The final tight rate, an effective gain/noise-buffer tail, and a matching saturation construction remain **OPEN**.

## A19.11. Exact finite certificates and their scope

`certify_stopped_deletion.py` uses only Python integers and `Fraction`. It constructs actual qubit singlet pairing vectors and physical SWAP matrices, checks complete basis rank, the scalar pair effects, the spin-0/spin-1 branch domains, the projective/random-SWAP superoperator identity, and finite stopped normalization. It also checks actual rational-parameter IID depolarizing covariance. The JSON output records all tested finite lengths and depths. These certificates verify the finite physical objects and can detect convention or factor errors. They do not replace the all-$n$ proofs above and do not certify the open gain tail.

## A19.12. CONDITIONAL acceptance theorem: an explicit gain tail

**This section is conditional. The physical inequality assumed in (A19.C1) is not proved in this round. It is a sufficient acceptance criterion, not an inferred property of the actual channel.** Fix a noise parameter, or require all the following constants and hypotheses uniformly on a declared noise interval. Suppose there are known constants
\[
0\le\theta<2,\qquad C\ge0,\qquad\beta<1,
\]
and a known even endpoint $n_*\ge2$ such that, for every even $k\ge n_*$,
\[
\boxed{\mathcal G_{2k}\le\theta\mathcal G_k+Ck^\beta.}
\tag{A19.C1: UNPROVED PHYSICAL PREMISE}
\]
If the premise is initially stated for real $k_0$, take $n_*=2\lceil\max\{2,k_0\}/2\rceil$. Every subsequent argument stays on even lengths.

Put $r=2^\beta\in(0,2)$ and
\[
S_n=\sum_{j\ge0}\frac{\mathcal G_{2^jn}}{2^{j+1}n}.
\]
For every even $n\ge n_*$, the conclusion is
\[
\boxed{
S_n\le
\frac{\mathcal G_n}{(2-\theta)n}
+\frac{C\,n^{\beta-1}}{(2-\theta)(2-r)}.
}
\tag{A19.C2: CONDITIONAL}
\]
In particular the formula is regular at the resonance $\theta=r$, where its second denominator is $(2-\theta)^2$.

For completeness, let $g_j=\mathcal G_{2^jn}$. Iterating (A19.C1) without dropping the inhomogeneous term gives, for $j\ge1$,
\[
g_j\le
\begin{cases}
\displaystyle
\theta^jg_0+
Cn^\beta\frac{\theta^j-r^j}{\theta-r},&\theta\ne r,\\[6pt]
\displaystyle
\theta^jg_0+Cn^\beta j\theta^{j-1},&\theta=r.
\end{cases}
\tag{A19.C3}
\]
The nonresonant expression also covers $\theta=0$; $g_0$ is handled separately. Multiplying by $2^{-j-1}/n$ and summing the two geometric series proves (A19.C2). Equivalently the convolution has total weight
\[
\sum_{j\ge1}2^{-j}\sum_{\ell=0}^{j-1}
\theta^{j-1-\ell}r^\ell
=\frac{2}{(2-\theta)(2-r)}.
\]
All terms are nonnegative before this summation, so finite partial sums justify the passage to the infinite bound without any assumed effective gain tail.

An explicit modulus along a dyadic sequence is useful when only an initial finite bound is available. Set
\[
A=\theta/2,\quad B=r/2,\quad
T_J=S_{2^Jn_*}\qquad(J=0,1,\ldots).
\]
Using (A19.C3) and summing from $j=J$ gives the following **conditional** formulas:
\[
T_J\le
\frac{\mathcal G_{n_*}}{(2-\theta)n_*}A^J
+\frac{Cn_*^{\beta-1}}{\theta-r}
\left[\frac{A^J}{2-\theta}-\frac{B^J}{2-r}\right],
\quad \theta\ne r.
\tag{A19.C4a}
\]
The bracket divided by $\theta-r$ is nonnegative. At resonance, $\theta=r>0$,
\[
T_J\le A^J
\left[
\frac{\mathcal G_{n_*}}{(2-\theta)n_*}
+Cn_*^{\beta-1}
\left(\frac{J}{\theta(2-\theta)}
+\frac1{(2-\theta)^2}\right)
\right].
\tag{A19.C4b}
\]
For $\theta=0$, use $A^0=1$ and $A^J=0$ for $J>0$ in (A19.C4a). Both displayed bounds tend to zero effectively; the resonance introduces the usual factor $J$ multiplying a geometric decay. The initial quantity may be replaced by the unconditional bound $0\le\mathcal G_{n_*}\le2n_*$. Thus the conditional theorem does not require knowing the capacity.

The inherited **unconditional** same-length fusion theorem states
\[
0\le f_m=a_{2m}-b_m,\qquad
\frac{f_m}{2m}\le72\sqrt{\frac{\log_2(m+1)}m}.
\]
Consequently, with $L_n=\log_2(n+1)$ and $u=2^{-1/2}$, define the completely explicit error
\[
E_{\rm fus}(n)=\frac{72}{\sqrt n}
\left[
\frac{\sqrt{L_n}}{1-u}
+\frac{u}{2\sqrt{L_n}(1-u)^2}
\right].
\tag{A19.C5}
\]
Indeed $\log_2(2^jn+1)\le L_n+j$, $\sqrt{L_n+j}\le\sqrt{L_n}+j/(2\sqrt{L_n})$, and the two sums are $\sum_ju^j=(1-u)^{-1}$ and $\sum_jju^j=u/(1-u)^2$. This proves
\[
\sum_{j\ge0}\frac{f_{2^jn}}{2^{j+1}n}\le E_{\rm fus}(n)
=O\!\left(\sqrt{\frac{\log n}{n}}\right).
\]
Combine this with the inherited exact telescoping identity
$R-a_n/n=S_n+\sum_jf_{2^jn}/(2^{j+1}n)$ to obtain
\[
\boxed{
0\le R-\frac{a_n}{n}
\le
\frac{\mathcal G_n}{(2-\theta)n}
+\frac{Cn^{\beta-1}}{(2-\theta)(2-2^\beta)}
+E_{\rm fus}(n).
}
\tag{A19.C6: CONDITIONAL}
\]
Along $n=2^Jn_*$, replace the first two terms by the explicit right side of (A19.C4a) or (A19.C4b). This supplies an effective capacity-regularization bound **if (A19.C1) is physically proved**. It does not supply a closed analytical capacity formula or a matching saturation construction.

For completeness, the dyadic modulus extends to every sufficiently large even $N$. Take any dyadic $l=2^Jn_*\le N$, write $N=ql+s$ with $0\le s<l$, and note that $s$ is even. Superadditivity, $a_s\ge0$, and $a_l/l\le1$ give
\[
R-\frac{a_N}{N}
\le R-\frac{a_l}{l}+\frac lN.
\tag{A19.C7}
\]
For $N\ge n_*^2$, choose the largest such dyadic $l\le\sqrt N$, so $\sqrt N/2<l\le\sqrt N$. Equations (A19.C4)–(A19.C7) are then a fully effective bound on all even $N$. Zero remainder $s=0$ is allowed, with $a_0=0$.

An optional Gaussian-count interface keeps the distinction between a proved approximation and the unproved premise. The inherited bound $|\mathcal G_m-\mathcal G_m^{\rm g}|\le4Z_m$, where
$Z_m=7\log_2(3m)+2\log_2(m+1)$, implies
\[
\left|
R-\frac{a_n}{n}
-\sum_{j\ge0}\frac{\mathcal G^{\rm g}_{2^jn}}{2^{j+1}n}
\right|
\le E_{\rm fus}(n)+E_{\rm G}(n),
\]
\[
E_{\rm G}(n)
=\frac{28\log_2(3n)+8\log_2(n+1)+36}{n}.
\tag{A19.C8: UNCONDITIONAL INTERFACE}
\]
For the finite conditional bound (A19.C6), one can instead simply replace $\mathcal G_n$ by $\mathcal G_n^{\rm g}+4Z_n$. This adds $4Z_n/[(2-\theta)n]$. A recurrence for the Gaussian gains themselves would be a separate premise; it is not silently inferred from a physical recurrence or from the approximation error.

## A19.13. Scalar obstruction: finite structure alone has no universal modulus

The sharp deletion bound, superadditivity, and sublinear fusion error by themselves do not force an effective regularization modulus. The following scalar construction proves this limited logical statement. **It is not a physical channel counterexample and does not assert that the actual capacity has no effective modulus.**

Let $g_1=g_2=0$ and choose any nondecreasing sequence $g_i\in[0,1]$, $i\ge3$, tending to $1$. For even lengths define
\[
\widetilde a_{2k}=\sum_{i=1}^k g_i,\qquad
\widetilde b_{2k}=\widetilde a_{4k},\qquad
\widetilde f_n=0,\qquad
\widetilde{\mathcal G}_n=\widetilde a_{2n}-2\widetilde a_n,
\quad \widetilde a_0=0.
\tag{A19.S1}
\]
Because $g_i$ is nondecreasing,
\[
\widetilde a_{2(k+l)}-\widetilde a_{2k}
=\sum_{i=1}^l g_{k+i}\ge\sum_{i=1}^l g_i
=\widetilde a_{2l}.
\]
Hence $\widetilde a$ is superadditive, $\widetilde{\mathcal G}_n\ge0$, and
\[
0\le\widetilde a_n-\widetilde a_{n-2}\le1<8,\qquad
0\le\widetilde b_n-\widetilde b_{n-2}\le2<16.
\tag{A19.S2}
\]
Fusion is exact, which is stronger than the inherited fusion estimate. The endpoints are $\widetilde a_2=\widetilde a_4=\widetilde b_2=0$. Even the simple complete-singlet dimension bounds can be retained: $\widetilde a_{2k}\le(k-2)_+\le\log_2\operatorname{Cat}_k$ and $\widetilde b_{2k}\le(2k-2)_+\le2\log_2\operatorname{Cat}_k$. Here $\operatorname{Cat}_k\ge2^{k-1}$ for $k\ge1$, from its consecutive ratio. The special endpoint $k=1$ is checked separately.

Cesàro convergence gives
\[
\widetilde R=\lim_{k\to\infty}\frac{\widetilde a_{2k}}{2k}=\frac12.
\]
Write $g_i=1-r_i$ for $i\ge3$, where $r_i\downarrow0$ and $0\le r_i\le1$. Then, for $k\ge3$,
\[
\widetilde R-\frac{\widetilde a_{2k}}{2k}
=\frac{2+\sum_{i=3}^k r_i}{2k}
\ge\frac{r_k}{2}.
\tag{A19.S3}
\]
For one explicit slowly converging sequence, take
\[
r_i=\frac1{1+\lfloor\log_2\log_2(i+13)\rfloor}.
\tag{A19.S4}
\]
It produces a deficit bounded below by a constant multiple of $1/\log\log k$. More generally $r_i$ may decrease arbitrarily slowly. Given a proposed positive nonincreasing universal bound $\omega_k\to0$, choose, after finitely many initial terms,
$r_i=\min\{1,\sqrt{2\omega_i}\}$. Equation (A19.S3) exceeds $\omega_k$ for every sufficiently large $k$ with $0<\omega_k<1/2$. Thus there is no universal vanishing modulus that depends only on the deletion, superadditivity, and fusion constants. This statement concerns what follows from those scalar axioms; additional physical structure may rule out these sequences.

There is also an elementary finite-data obstruction. For any $K\ge2$, take $g_i=0$ for $i\le K$ and $g_i=1$ for $i>K$. Then
\[
\widetilde a_{2k}=(k-K)_+,\qquad \widetilde R=1/2.
\]
By choosing $K$ large enough, arbitrarily long finite prefixes of both $\widetilde a_n$ and $\widetilde b_n$ coincide with the identically zero sequence, whose limiting rate is zero. All displayed finite structural bounds still hold. In particular these bounds alone cannot certify the limiting rate from any uniformly prescribed finite prefix.

Finally the exact scalar telescoping identity has no fusion remainder:
\[
\sum_{j\ge0}\frac{\widetilde{\mathcal G}_{2^jn}}{2^{j+1}n}
=\frac12-\frac{\widetilde a_n}{n}.
\tag{A19.S5}
\]
Thus the unboundedly slow convergence is precisely a slow gain tail, not an overlooked geometric or Gaussian approximation error. An effective tail needs information beyond these scalar structural axioms. Equation (A19.C1) is one sufficient way to supply it; it is not claimed to be a necessary form for a successful physical theorem.
