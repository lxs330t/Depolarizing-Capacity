# C19 — Lawful Bayesian comparison, physical polar transport, and signed local credit

This branch proves a finite comparison theorem for the actual stopped deletion instrument. It does **not** prove an effective joint-gain tail or an analytic tight capacity formula. All entropy logarithms are base 2. Natural logarithms are written `ln`. The statements concerning actual channels hold for every `0<p<1/4`; several algebraic statements hold for arbitrary finite-dimensional channels. No selected numerical value of `p` is used as a proof criterion.

The stopped instrument and its sharp ledger were independently found in branches A and C. We use the complete CP construction and independently audited bounds in `../renewal/PROOFS.md`; the reference-information bound was supplied by D. The new contribution here is a lawful input-preserving ensemble coupled to every shortened physical branch, its constant averaged channel cost, and an exact joint/local comparison preserving every signed CMI and every optimization deficit.

## C19.1. Notation and the instrument facts used

For a finite-dimensional channel `N:A→B`, choose its **whole** Stinespring environment `E`. Set

\[
t_N(\tau)=2S(N\tau)-2S(N^c\tau)-S(\tau)
=S(\tau)-2\ell_N(\tau),\qquad
\ell_N(\tau)=I(R:E),
\tag{C19.1}
\]

where `R` purifies the complete input. Let

\[
a(N)=\max_\tau t_N(\tau),\qquad
\delta_N(\tau)=a(N)-t_N(\tau)\ge0.
\tag{C19.2}
\]

In the physical model, `A_n=M_{n,0}` is the complete even-`n` singlet multiplicity space and

\[
K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n},\qquad
\mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a}.
\tag{C19.3}
\]

Thus `p` is the **total** nonidentity Pauli probability. Write `a_n=a(K_{n,p})`, `b_n=a(K_{n,p}⊗K_{n,p})`, and `G_n=b_n−2a_n`. The `p` argument is suppressed only inside formulas that hold for every `p`.

The stopped physical instrument has one Kraus operator

\[
F_h:A_n\longrightarrow A_{n-2}
\]

for each complete finite pair/outcome history `h`, and

\[
\sum_h F_h^\dagger F_h=I_{A_n}.
\tag{C19.4}
\]

It repeatedly chooses a uniform physical pair, projects onto pair singlet/triplet, and stops at the first singlet. Put

\[
\pi_n=\frac{n+2}{4(n-1)},\qquad
q_n=1-\pi_n,\qquad
g_n=\frac{h_2(\pi_n)}{\pi_n},\qquad
g_*=4h_2(1/4)<3.246.
\tag{C19.5}
\]

At `n=2`, interpret `A_0` as one-dimensional; then `π_2=1` and `g_2=0`. For every input, stopping length `T` is geometric with success probability `π_n`, so `E T=1/π_n≤4`. Detailed histories need not have input-independent probabilities.

For an arbitrary auxiliary input `Z` with channel `L:Z→D`, stop only on `A_n`. For normalized input `τ_{A_n Z}`, define

\[
p_h=\operatorname{Tr}(F_h\otimes I)\tau(F_h^\dagger\otimes I),\qquad
\sigma_h=\frac{(F_h\otimes I)\tau(F_h^\dagger\otimes I)}{p_h}.
\tag{C19.6}
\]

Terms of zero probability are omitted. Let

\[
N=K_{n,p}\otimes L,\qquad M=K_{n-2,p}\otimes L.
\]

The audited exact ledger and bounds are

\[
\mathcal C(\tau):=t_N(\tau)-\sum_h p_h t_M(\sigma_h),\qquad
-\frac3{\pi_n}\le\mathcal C(\tau)\le\frac2{\pi_n}.
\tag{C19.7}
\]

For the complete original purifier `R`, the same instrument satisfies

\[
c(\tau):=I(R:H)=S(\tau)-\sum_h p_hS(\sigma_h)
\in[0,g_n].
\tag{C19.8}
\]

These are input-comparison statements. They do not implement repeated free measurements on Bob's already noisy output. An auxiliary quantum system that has been changed by the instrument or by a channel is not an untouched side information register for the estimate `I(R:H)≤g_n`.

## C19.2. Exact Bayesian partner of an efficient instrument

The following statement is independent of the particular physical instrument.

**Theorem C19.2.** Let `A,Q` be finite-dimensional, let `{F_h:A→Q}` be a finite or countable efficient instrument satisfying (C19.4), and let `τ_A` be any density operator, with no invertibility assumption. Define `p_h,σ_h` as above and

\[
\eta_h=\frac{\sqrt\tau F_h^\dagger F_h\sqrt\tau}{p_h}.
\tag{C19.9}
\]

Then:

1. `η_h` is a normalized legal input on the **original** domain and
   \[
   \sum_h p_h\eta_h=\tau.
   \tag{C19.10}
   \]
2. `η_h` and `σ_h` have exactly the same nonzero eigenvalues, including all multiplicities. In particular,
   \[
   S(\eta_h)=S(\sigma_h),\qquad
   \operatorname{rank}\eta_h=\operatorname{rank}\sigma_h.
   \tag{C19.11}
   \]
3. There is a canonical support partial isometry `U_h:Q→A`,
   \[
   U_h=\sqrt\tau F_h^\dagger(F_h\tau F_h^\dagger)^{-1/2},
   \qquad \eta_h=U_h\sigma_hU_h^\dagger,
   \tag{C19.12}
   \]
   with all inverses restricted to the positive support. It is an isometry on `supp σ_h`; it need not be a permutation or a covariance of the physical noisy channel.
4. The input Holevo information of the ensemble is
   \[
   \chi_A:=S(\tau)-\sum_h p_hS(\eta_h)
   =I(R:H).
   \tag{C19.13}
   \]

**Proof.** Normalization follows from `Tr √τ F_h†F_h √τ=p_h`; summing and using completeness gives (C19.10). Put `X_h=F_h√τ`. The two unnormalized density operators are `X_hX_h†` and `X_h†X_h`. The singular-value decomposition of `X_h` proves equality of their nonzero spectra. The support polar decomposition `X_h†=U_h(X_hX_h†)^{1/2}` gives (C19.12) and `U_h†U_h=Π_{supp σ_h}`. This also covers singular `τ`.

For (C19.13), use the canonical purification `|ψ_τ⟩=vec(√τ)` on `A⊗R`. The subnormalized conditional reference state after applying `F_h` to `A` is `(√τ F_h†F_h √τ)^T`. A fixed transpose only changes the identification of `R` with a copy of `A` and preserves spectra. Since the unconditional reference is unchanged, its Holevo information with `H` is exactly (C19.13). For a countable instrument all sums converge as finite-dimensional states, and `0≤χ_A≤S(τ)≤log dim A`; no infinite classical entropy is needed. ∎

The important distinction is exact: physical posteriors `F_hτF_h†` lie in the shortened physical domain; Bayesian posteriors `√τF_h†F_h√τ` preserve the original input in ensemble. Their spectra agree, whereas their physical code subspaces generally differ.

This is an input-comparison construction. Although the ensemble can be represented by a suitable POVM on a canonical reference copy, the reference is not assumed to be an available physical party in the communication task. No free operation on the inaccessible reference or a new capacity-achieving protocol is inferred.

## C19.3. Constant averaged physical polar comparison

Apply `N` and its **whole** complement to the Bayesian ensemble from C19.2. Write

\[
\chi_B=S(N\tau)-\sum_h p_hS(N\eta_h),\qquad
\chi_E=S(N^c\tau)-\sum_h p_hS(N^c\eta_h).
\tag{C19.14}
\]

All three quantities are ordinary Holevo mutual informations for the Bayesian cq ensemble. Data processing gives

\[
0\le\chi_B,\chi_E\le\chi_A=c(\tau).
\tag{C19.15}
\]

Define the Bayesian score credit and the physical polar transport cost by

\[
\mathcal B(\tau):=\sum_h p_ht_N(\eta_h)-t_N(\tau),
\tag{C19.16}
\]

\[
\mathcal P(\tau):=\sum_h p_h\big[t_N(\eta_h)-t_M(\sigma_h)\big].
\tag{C19.17}
\]

Every term uses a legal input for its displayed channel. The expression does not identify the incompatible original and shortened environments as simultaneous systems.

**Theorem C19.3.** For every physical input, every even `n≥2`, every `0<p<1/4`, and every auxiliary `L`,

\[
\boxed{\mathcal B=\chi_A+2\chi_E-2\chi_B,
\qquad -c\le\mathcal B\le3c.}
\tag{C19.18}
\]

Moreover,

\[
\boxed{\mathcal P=\mathcal C+\mathcal B
=2\sum_h p_h\big[\ell_M(\sigma_h)-\ell_N(\eta_h)\big].}
\tag{C19.19}
\]

Consequently,

\[
\boxed{-\frac3{\pi_n}-g_n\le\mathcal P(\tau)
\le\frac2{\pi_n}+3g_n.}
\tag{C19.20}
\]

In particular the signed averaged physical polar comparison is bounded by an explicit constant independent of block length, reference dimension, rank, and the auxiliary channel. This does **not** bound the absolute value of each rare branch cost or the average of branchwise absolute costs by a constant.

**Proof.** Substitute (C19.14) into `t=2S(B)−2S(E)−S(A)` to obtain (C19.18). Bounds follow from (C19.15), preserving the sign of Bob's term. The first equality in (C19.19) is the exact ledger. For its second equality use `S(η_h)=S(σ_h)` from (C19.11) separately in every branch and then `t=S−2ℓ`. Finally combine (C19.7), (C19.8), and (C19.18). ∎

The constant bound is stronger than a dimension-based continuity argument `O(n√skew)`. It follows from the efficient instrument, its true noisy score ledger, and ensemble information bounds. No free covariance of the state-dependent `U_h` is asserted.

Branch B proves a sharper **actual-noise** background, using the fixed singlet/triplet two-spin bath states. Put

\[
\xi_0=\mathcal N_p^{c\,\otimes2}(P),\quad
\xi_1=\mathcal N_p^{c\,\otimes2}(Q/3),\quad
e_p(s)=h_2(s)-S(s\xi_0+(1-s)\xi_1)+sS(\xi_0)+(1-s)S(\xi_1),
\]

\[
\kappa_{n,p}=\frac{2e_p(\pi_n)}{\pi_n}\le2g_n.
\]

Its proved identity is `C=κ−F`, where `F≥0` retains the true bath spin record, Bob coin visibility, reference records, uncertainty slack, and Jensen credit. Consequently the upper bound in C19.20 improves to `κ_{n,p}+3g_n`. Here `F` is the physical remainder defined in `../physical/PROOFS.md`, B19.43, not an assumed joint/local cancellation. The two-site bath entropy is explicitly specified there for every `p`, rather than evaluated at one test parameter.

All countable-history comparisons have an explicit finite truncation. Put `d=dim(A_n⊗Z)` and retain only histories with `T≤k`. Since `0≤ℓ≤2S`, every original or shortened score lies in `[-3 log d,log d]`. Thus

\[
\left|\mathcal P-\sum_{T(h)\le k}p_h[t_N(\eta_h)-t_M(\sigma_h)]\right|
\le6q_n^k\log_2d.
\tag{C19.20a}
\]

The omitted Bayesian mean-score term has error at most `3q_n^k log d`; the omitted mean deficit in C19.4 is at most `4q_n^k log d`. These are bounds on unnormalized omitted averages, so they do not silently renormalize successful histories. With cutoffs `k_1,k_2` on two stops, replace `q_n^k` by `q_n^{k_1}+q_m^{k_2}`. The bounds hold for every input including singular and rare-branch cases, and do not depend on a capacity or leakage convergence modulus.

For deletion in two blocks, replace `F_h` by `F_{h_1}⊗F_{h_2}`, taking the second stop conditional on the first history. Then all preceding statements remain true with

\[
\gamma_{n,m}=g_n+g_m,\qquad
\mathcal C\in\left[-\frac3{\pi_n}-\frac3{\pi_m},
\frac2{\pi_n}+\frac2{\pi_m}\right],
\tag{C19.21}
\]

and `c≤γ_{n,m}`. The information bound follows from `I(R:H_1H_2)=I(R:H_1)+I(R:H_2|H_1)` and applying the untouched-reference theorem on each conditional second-stop input. In the equal-length case `γ_{n,n}≤2g_*` and the positive score cost is at most 16.

For a product input `α⊗β` and the product stopped instrument, the probabilities, physical states, Bayesian states, and support polar maps all factorize. For a correlated joint input they generally do not: `√τ_{12}(F_h†F_h⊗I)√τ_{12}` can be a correlated posterior, and its polar map can act on both blocks. Local physical measurement therefore does not justify replacing that map by two independent local encodings.

## C19.4. Explicit near-optimality credits and paired branches

**Theorem C19.4.** In C19.3 suppose

\[
a(N)-t_N(\tau)=\varepsilon_\tau\le\varepsilon.
\]

Then the *same* history probabilities provide the two legal near-optimal ensembles

\[
\boxed{\sum_h p_h\delta_N(\eta_h)
=\varepsilon_\tau-\mathcal B(\tau)
\le\varepsilon+g_n,}
\tag{C19.22}
\]

\[
\boxed{\sum_h p_h\delta_M(\sigma_h)
\le\varepsilon+\frac2{\pi_n},}
\tag{C19.23}
\]

and

\[
\boxed{\mathcal P(\tau)\le\frac2{\pi_n}+\varepsilon.}
\tag{C19.24}
\]

Here `a(M)≤a(N)` follows from adjoining an independent pure physical pair singlet, so that its output and whole environment are independent of the input purifier. For two-block deletion replace the right sides by `ε+γ_{n,m}` and `ε+2/π_n+2/π_m`, respectively.

**Proof.** Equation (C19.22) is the definition of the deficit and (C19.18). Since every `η_h` is an input for `N`, `B≤ε_τ`; insert this into `P=C+B` to obtain (C19.24). Finally,

\[
\sum_h p_h\delta_M(\sigma_h)
=a(M)-t_N(\tau)+\mathcal C(\tau)
\le\varepsilon_\tau+\frac2{\pi_n},
\]

which proves (C19.23). ∎

Using branch B's actual-noise identity just stated, the sharper bounds are

\[
\sum_h p_h\delta_M(\sigma_h)\le\varepsilon+\kappa_{n,p},
\qquad \mathcal P(\tau)\le\kappa_{n,p}+\varepsilon.
\tag{C19.24a}
\]

At an exact optimizer, put `d_B=a(N)−Σ_h p_ht_N(η_h)=−B∈[0,g_n]`. Then

\[
\boxed{\kappa_{n,p}-\mathcal P=\mathcal F+d_B\ge0.}
\tag{C19.24b}
\]

For a joint optimizer and two equal stops, replace `κ` by `2κ`, `F` by its actual conditional joint sum, and use `0≤d_B≤2g_n`. Thus the physical remainder can be combined with a lawful original-domain Bayesian optimization deficit. No ordering between the combined local and joint remainders is implied.

For any `0<r<1`, Markov's inequality therefore gives

\[
\Pr_H\!\left\{\delta_N(\eta_H)+\delta_M(\sigma_H)>
\frac{2\varepsilon+g_n+2/\pi_n}{r}\right\}\le r.
\tag{C19.25}
\]

Thus one can align high-scoring original-domain and shortened-domain states with the **same exact input spectrum** and explicitly paid average deficits. This is stronger than independently choosing two unpaired optimizers. It does not imply every branch is near-optimal. In particular it supplies no marginal near-optimality claim for a joint optimizer.

At an exact optimizer, `−g_n≤B≤0`. For an exact joint optimizer under two equal stops, `−2g_n≤B_J≤0`. These signs will matter in the next section.

One immediate receiver-versus-bath condition is worth keeping explicit. For every legal input-preserving ensemble of an `ε`-near-maximizer, not just the stopped one,

\[
\boxed{\chi_B-\chi_E\ge\frac{\chi_A-\varepsilon}{2},\qquad
\chi_B\ge\frac{\chi_A-\varepsilon}{2},\qquad
\chi_E\le\frac{\chi_A+\varepsilon}{2}.}
\tag{C19.25a}
\]

These follow from `B≤ε` and `χ_B≤χ_A`; the middle lower bound can be replaced by zero when its displayed right side is negative. These are ordinary classical-message Holevo quantities of an **original-domain Bayesian ensemble**. They are distinct from the physical projector flag's bath information.

## C19.5. Joint/local Holevo contrast with all signed conditional information

Let `N_i:A_i→B_i` be finite-dimensional channels with whole environments `E_i`. For every joint input `ρ_{12}` define the correlation contribution

\[
\mathscr J(\rho)=I(A_1:A_2)_\rho
+2I(E_1:E_2)_{(N_1^c\otimes N_2^c)\rho}
-2I(B_1:B_2)_{(N_1\otimes N_2)\rho}.
\tag{C19.26}
\]

Direct entropy expansion gives

\[
t_{N_1\otimes N_2}(\rho)
=t_{N_1}(\rho_1)+t_{N_2}(\rho_2)+\mathscr J(\rho).
\tag{C19.27}
\]

The input and output quantities in (C19.26) are evaluated in their respective compatible experiments. No copy of a quantum input and its channel output is required.

For an arbitrary input-preserving ensemble `τ_{12}=Σ_h p_hη_h^{12}`, and `X=A,B,E`, let

\[
\chi_X=I(H:X_1X_2),\qquad \chi_{X_i}=I(H:X_i),
\]

\[
\Omega_X:=\chi_{X_1}+\chi_{X_2}-\chi_X
=I(H:X_1)-I(H:X_1\mid X_2)
=I(X_1:X_2)-I(X_1:X_2\mid H).
\tag{C19.28}
\]

`Ω_X` is signed. In particular, conditioning may increase the cross-block correlation. No term is discarded because its sign looks favorable.

Let

\[
\mathcal B_J=\sum_h p_ht_{N_1\otimes N_2}(\eta_h)-t_{N_1\otimes N_2}(\tau),
\]

\[
\mathcal B_i^J=\sum_h p_ht_{N_i}(\eta_{h,i})-t_{N_i}(\tau_i).
\]

Then

\[
\boxed{\mathcal B_J=\mathcal B_1^J+\mathcal B_2^J
-\Omega_A-2\Omega_E+2\Omega_B.}
\tag{C19.29}
\]

**Proof.** Write the three Bayesian score credits as in (C19.18); use `χ_X=χ_X1+χ_X2−Ω_X`. Alternatively average (C19.27) and subtract the unconditioned identity. Both routes yield all three signs in (C19.29). ∎

For the stopped Bayesian ensemble, `χ_A≤γ_{n,m}`. The entire Bayesian cq state is generated by a channel from `A_1A_2`, so

\[
0\le I(H:X_1\mid X_2)\le I(H:X_1X_2)\le\chi_A\le\gamma_{n,m},
\]

\[
\boxed{-\chi_A\le\Omega_X\le\chi_A.}
\tag{C19.30}
\]

For the upper bound, `I(H:X_1X_2)≥max{χ_X1,χ_X2}` gives `Ω_X≤min{χ_X1,χ_X2}≤χ_A`; the lower bound follows from nonnegativity of the individual Holevo informations. These bounds concern the **Bayesian ensemble outputs**. They do not transfer to the physical-output conditional quantity `I(R:H|B_final)`.

There is an exact conditional receiver/bath inequality with lawful local credit. Suppose `τ_12` is globally `ε`-near-optimal and put `δ_2=a(N_2)−t_N2`. Chain-decomposing the joint Holevo credit into block 2 and its conditional block-1 contribution gives

\[
\boxed{\begin{aligned}
&2[I(H:B_1\mid B_2)-I(H:E_1\mid E_2)]-I(H:A_1\mid A_2)\\
&\hspace{12mm}\ge\delta_2(\tau_2)-\mathbb E\delta_2(\eta_{H,2})-\varepsilon
\ge-\chi_{A_2}-\varepsilon.
\end{aligned}}
\tag{C19.30a}
\]

Indeed the left side is `−B_J+B_2^J`, `B_J≤ε`, and `B_2^J≥−χ_A2` by local data processing. For the stopped Bayesian family `χ_A2≤g_n+g_m`, so the conditional inequality incurs no quantum-memory dimension factor. This application concerns the preserving Bayesian ensemble generated from the actual joint near-optimal input. It does not compare arbitrary quantum-ancillary tests or change the center to an external local optimizer. Section C19.12 gives a lawful common-center application to the two different physical `W,J` extensions; its variational inequalities yield no new converse.

Now take the physical equal-length problem and exact optimizers

\[
\tau_J\in\arg\max t_{K_n\otimes K_n},\qquad
\alpha\in\arg\max t_{K_n}.
\]

Use two stopped deletions on `τ_J` and one on `α`; use superscripts `J,L` to distinguish the two experiments. The external local comparator is always the actual `α` or a marginal of a legal Bayesian ensemble, and is explicitly reoptimized through its deficit. Define

\[
\delta_i(\rho_i)=a_n-t_{K_n}(\rho_i)\ge0.
\]

Then

\[
\mathcal B_i^J
=\delta_i((\tau_J)_i)-\mathbb E_J\delta_i(\eta^J_{H,i}),
\quad
\mathcal B_L=-\mathbb E_L\delta_i(\eta^L_H).
\tag{C19.31}
\]

Substitute these relations into (C19.29) and use `C=P−B`:

\[
\boxed{\begin{aligned}
\mathcal C_J-2\mathcal C_L
={}&(\mathcal P_J-2\mathcal P_L)
+\Omega_A+2\Omega_E-2\Omega_B\\
&-\sum_{i=1}^2\left[\delta_i((\tau_J)_i)
-\mathbb E_J\delta_i(\eta^J_{H,i})
+\mathbb E_L\delta_i(\eta^L_H)\right].
\end{aligned}}
\tag{C19.32}
\]

No individual marginal deficit in this formula is assumed small. Their *change* is the legitimate bounded Bayesian credit. Replacing the marginals by local maximizers without these deficits would be unjustified.

If `D_J=b_{n-2}−E_J t(σ_H^J)≥0` and `D_L=a_{n-2}−E_L t(σ_H^L)≥0`, the exact gain-increment equation is

\[
\begin{aligned}
G_n-G_{n-2}
={}&(\mathcal P_J-2\mathcal P_L)
+\Omega_A+2\Omega_E-2\Omega_B\\
&-\sum_{i=1}^2\left[\delta_i((\tau_J)_i)
-\mathbb E_J\delta_i(\eta^J_{H,i})
+\mathbb E_L\delta_i(\eta^L_H)\right]
-D_J+2D_L.
\end{aligned}
\tag{C19.33}
\]

The original exact-maximizer signs give a sharper bound than separately estimating all the CMIs:

\[
\boxed{|\mathcal B_J-2\mathcal B_L|\le2g_n.}
\tag{C19.34}
\]

Indeed `B_J∈[−2g_n,0]` and `B_L∈[−g_n,0]`. Thus the true joint/local comparison differs from the **same-spectrum physical polar leakage contrast** `P_J−2P_L` by an explicit constant, while preserving the output deficits. The latter contrast is a constrained physical intertwining quantity: the states are paired by the actual stopped instrument and by (C19.12), rather than being unrelated arbitrary encodings.

Equation (C19.33) is an exact interface, **not a proved summable upper bound**. A constant per deletion can accumulate linearly through `n/2` deletions; none of C19.20, C19.30, or C19.34 alone supplies a dyadic gain tail.

## C19.6. A further physical input-correlation restriction

The stopped instrument retains extensive quantum correlation; it is not a quantum-memory classicalization. For one stop on `A_n` with other input `Z`, branch A proves by efficient-instrument entropy identities

\[
I(A_n:Z)_\tau-\mathbb E I(A_{n-2}:Z)_{\sigma_H}
=I(Z:H)+I(Z:H\mid R)\in[0,2g_n].
\tag{C19.35}
\]

For the corresponding Bayesian ensemble, input correlation drop is the signed `Ω_A` from (C19.28), with `|Ω_A|≤g_n`. Subtracting gives

\[
\boxed{-g_n\le
\mathbb E I(A_n:Z)_{\eta_H}
-\mathbb E I(A_{n-2}:Z)_{\sigma_H}
\le3g_n.}
\tag{C19.36}
\]

For two stops use `g_n+g_m` instead of `g_n`. Since the full input spectra are equal branch by branch, the averaged sum of marginal entropy changes under the polar transport equals the correlation change in (C19.36). It is therefore also `O(1)`. A potentially extensive physical remainder must occur in the Bob/environment correlations and their optimized local deficits, rather than in an uncontrolled averaged input-entropy cost. The incompatible original and shortened Bob/environment experiments prevent directly applying (C19.35) to those output correlations.

There is a related actual history restriction. If `H_1,H_2` are the two physical terminal histories, then

\[
I(H_1:H_2)\le\min\{g_n,g_m\}.
\tag{C19.37}
\]

For example, before the second stop the second block was untouched by the first; `I(A_m:H_1)≤g_n`. Its local instrument produces `H_2`, so data processing gives `I(H_1:H_2)≤g_n`. Exchange the commuting input instruments to obtain the other bound. This does not bound conditional history information after conditioning on altered quantum outputs.

## C19.7. Why physical and Bayesian branches cannot be silently identified

For a single orthogonal projector `P` on the original input, define `q=Tr τP>0` and

\[
\sigma_P=P\tau P/q,\qquad
\eta_P=\sqrt\tau P\sqrt\tau/q.
\tag{C19.38}
\]

They agree if and only if `[τ,P]=0`. To see the nontrivial direction, equality forces `η_P` to have support in `P`, so

\[
\operatorname{Tr}[(I-P)\sqrt\tau P\sqrt\tau]
=\|(I-P)\sqrt\tau P\|_2^2=0.
\]

Taking the adjoint shows `[√τ,P]=0`, hence `[τ,P]=0`. The converse is immediate.

For the complete singlet, pair projectors are `(I−U_C)/2` and the transpositions generate `S_n`. By Schur–Weyl duality `A_n` carries the irreducible Specht representation of shape `(n/2,n/2)`. Consequently

\[
[\tau,P_C]=0\text{ for every pair }C
\quad\Longrightarrow\quad \tau=I_{A_n}/\dim A_n.
\tag{C19.39}
\]

This obstruction applies to actual optimizers in a uniform parameter region. The inherited finite flat-input estimate is

\[
t_{K_{n,p}}(\omega_n)
\le n[1-2h_4(p)]+6\log_2(n+1),\quad
\omega_n=I_{A_n}/\dim A_n,
\quad h_4(p)=h_2(p)+p\log_2 3.
\tag{C19.40}
\]

For completeness, this estimate follows without an unknown rate. Embed `ω_n` physically and compare it to `β=I/2^n`. Its relative entropy is `u=n−log dim A_n≤2 log(n+1)`, using `dim A_n=binom(n,n/2)/(n/2+1)≥2^n/(n+1)^2`. The true Bob and Pauli-environment output relative entropies to the corresponding outputs of `β` lie in `[0,u]` by data processing. The latter reference environment is diagonal with entropy `n h4(p)`. Entropy expansion therefore gives `t(ω_n)=n[1−2h4(p)]+u−2D_B+2D_E≤n[1−2h4(p)]+3u`, as displayed.

For all even `n≥256` and all `p∈[1/8,1/4)`, `h_4(p)>39/64`, hence

\[
t(\omega_n)<-\frac7{32}n+6\log_2(n+1)<0.
\tag{C19.41}
\]

The last inequality holds at `n=256` because `6 log_2 257<54<56` and thereafter by monotonicity of `log(n+1)/n`. Since a pure input has `t=0`, every actual maximizer has nonflat density. Equation (C19.39) then forces at least one actual pair projector not to commute with it. This rules out **exact** universal physical/Bayesian identification even on exact optimizing inputs in that whole interval. It gives no quantitative lower bound strong enough to rule out a useful weighted approximate identification.

The entropy constant is elementary: `h4` is increasing on this interval and
`h4(1/8)=3/8+(7/8)log2(8/7)+(1/8)log2 3>39/64`, since `ln(8/7)≥1/8`, `ln 2<1`, and `log2 3>1`.

### Exact physical four-spin certificate, valid for an interval of noise values

In the orthonormal four-spin singlet basis consisting of pair-singlet and coupled-triplet states, take

\[
H=\begin{pmatrix}2&i\\-i&2\end{pmatrix},\quad
\tau=H^2/10=\begin{pmatrix}1/2&2i/5\\-2i/5&1/2\end{pmatrix},\quad
P=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]

`τ` has positive eigenvalues `9/10,1/10`. The actual physical pair-singlet branch and its Bayesian partner are

\[
\sigma_P=P,\qquad
\eta_P=\frac15\begin{pmatrix}4&2i\\-2i&1\end{pmatrix}.
\tag{C19.42}
\]

Both branches are pure, but the second is not in the fixed physical pair-singlet subspace. This is not merely a difference of coordinates that can be treated as a free noise covariance. Let `λ=1−4p/3`. For a four-qubit density `ρ`, write `w_j(ρ)=Σ_{wt Q=j}(Tr ρQ)^2`. Actual Pauli diagonalization gives

\[
\operatorname{Tr}[\mathcal N_p^{\otimes4}(\rho)^2]
=\frac1{16}\sum_{j=0}^4w_j(\rho)\lambda^{2j}.
\tag{C19.43}
\]

For the physical embeddings of (C19.42), exact algebra gives

\[
(w_0,w_1,w_2,w_3,w_4)(\sigma_P)=(1,0,6,0,9),
\]

\[
(w_0,w_1,w_2,w_3,w_4)(\eta_P)
=\left(1,0,\frac{86}{25},\frac{128}{25},\frac{161}{25}\right).
\]

Therefore

\[
\boxed{\operatorname{Tr}[K_{4,p}(\eta_P)^2]
-\operatorname{Tr}[K_{4,p}(\sigma_P)^2]
=-\frac4{25}\lambda^4(1-\lambda^2)^2<0
\quad(0<p<1/4).}
\tag{C19.44}
\]

Different output purities preclude an output-unitary covariance identifying these inputs for the actual noisy channel. The certificate uses no selected value `p=1/5` and verifies the complete physical singlet embedding and all 256 Pauli coefficients exactly. It is **not** an internally near-optimal gain counterexample: both pure branches have score zero. Its role is to invalidate an unproved free physical intertwining step.

## C19.8. Quantitative elementary skew-information estimate and its scope

For any input `τ` and projector `P`, define Wigner–Yanase skew information

\[
I_{\rm WY}(\tau,P)
=\operatorname{Tr}\tau P-\operatorname{Tr}\sqrt\tau P\sqrt\tau P
=\tfrac12\|[\sqrt\tau,P]\|_2^2.
\tag{C19.45}
\]

The normalized purifications `vec(P√τ)/√q` and `vec(√τP)/√q` of `σ_P,η_P` have overlap

\[
1-I_{\rm WY}(\tau,P)/q.
\]

Thus their half trace distance, and hence that of the marginal input states, is at most

\[
T_P\le\sqrt{1-(1-I_{\rm WY}/q)^2}
\le\sqrt{2I_{\rm WY}/q}.
\tag{C19.46}
\]

For the complementary branch `Q=I−P`, its skew information is the same. Cauchy–Schwarz gives

\[
\boxed{qT_P+(1-q)T_Q\le2\sqrt{I_{\rm WY}(\tau,P)}.}
\tag{C19.47}
\]

For the true `n`-qubit Bob output and the canonical `4^n`-dimensional whole environment, entropy continuity and exact equality of branch input entropies give

\[
\sum_{j=P,Q}q_j\,|t_{K_n}(\sigma_j)-t_{K_n}(\eta_j)|
\le6n\,e+4h_2(e),\quad
e=\sum_jq_jT_j\le\min\{1,2\sqrt{I_{\rm WY}}\}.
\tag{C19.48}
\]

Use the always valid bound `|Sρ−Sσ|≤T log d+h2(T)` for `0≤T≤1`. Jensen's inequality for `h2` proves the displayed averaged estimate with the actual `e`; substituting a larger upper bound for `e` into `h2(e)` requires observing its monotonicity range. This estimate is finite, but is not useful for a rate tail without an additional quantitative small-skew theorem. The constant *signed* comparison in C19.20 does not require such a small-skew theorem.

There is also a useful dimension-free marginal coherence estimate. Put `U=I−2P`. Direct expansion gives

\[
c_U:=\operatorname{Tr}\sqrt\tau U\sqrt\tau U=1-4I_{\rm WY}\in[0,1].
\]

Purifications `vec(√τ)` and `vec(U√τU)` have overlap `c_U`. The Holevo information of their equiprobable pure ensemble is `h2((1−c_U)/2)`. Partial trace cannot increase this information; hence

\[
\boxed{S((\tau+U\tau U)/2)-S(\tau)
\le h_2(2I_{\rm WY}(\tau,P)).}
\tag{C19.49}
\]

The actual full-reference random-SWAP ensemble has purifications related by `U` on the input alone, whose overlap is `Tr τU`, not `c_U`. Therefore (C19.49) controls marginal input coherence and cannot bound `I(R:W|B)` or the stopped physical score cost. Even if `[τ,P]=0`, a full reference can retain nontrivial SWAP-phase information. This is why a small unweighted commutator alone is not a substitute for the weighted physical leakage comparison.

There is an actual-domain finite witness for that last limitation. Take `n=4` and `τ=I_{A4}/2`. Every physical pair skew is zero. Every terminal `A2` input is pure and has score zero, so the stopped score cost is `C(τ)=t_K4(τ)`. The channel is random unitary, hence `S(B)≥S(τ)`, and dephasing the whole Pauli environment gives `S(E)≤4h4(p)`. Consequently `ℓ≤4h4(p)` and

\[
\mathcal C(\tau)\ge1-8h_4(p)>\frac{57}{64}
\qquad(0<p\le1/1024).
\tag{C19.50}
\]

Indeed `h4` is increasing and `h4(1/1024)≤[log2(3·1024)+log2 e]/1024<14/1024`. Also `a_4≤1`, so this input's global deficit is at most `8h4(p)` and tends to zero as `p→0`. This is a finite-`n`, parameter-dependent near-optimality statement, not a fixed-noise asymptotic-rate counterexample. Here every paired physical and Bayesian terminal branch is pure, so `P=0`: the nonzero stopped cost is exactly paid by the Bayesian score credit `B=−C`. Dropping that credit would incorrectly turn zero marginal skew into a vanishing physical cost.

## C19.9. What has and has not been closed

The new finite comparison is a lawful, spectrum-preserving coupling between actual shortened states and original-domain Bayesian inputs. It controls the averaged transport by constants, propagates global near-optimality with explicit deficits, and bounds the complete Bayesian joint/local Holevo correction while retaining its CMI signs. The operator `U_h` is explicit and may be genuinely nonlocal on a joint input. The actual four-spin certificate excludes treating it as a free noise covariance.

The remaining physical issue can be posed on these paired states, together with the external local optimizers: does their **excess true-environment polar leakage transport**, after the signed Bayesian and physical-output deficit credits in (C19.33), admit a summable multiscale bound? Branch B's actual-noise identity `C=κ−F`, `F≥0`, removes a common positive bulk term from the same comparison. It does not yet prove the required joint/local ordering of `F+D`, and no such ordering is inferred here.

Neither a constant per pair deletion nor qualitative dyadic summability supplies an effective modulus for `G_n/n`. An effective tail still requires a proved physical cancellation/contraction or a summable cumulative budget. An analytic tight formula would additionally require a matching explicit achievable expression. These two goals remain distinct and **OPEN**.

## C19.10. Optimizer-centered relative-entropy dictionary; finite rare-branch error

This section is a variational dictionary. The exact identity below reexpresses the optimization deficit on an optimizing support. It is not a standalone global converse, a tensorization theorem, or a proof of degradability.

**Theorem C19.10.** Let `N` be any finite-dimensional channel and let `τ_*` be an exact maximizer of `t_N` over the full declared legal density-operator domain. Suppose that domain contains all states supported on `C=supp τ_*`, as it does for the full singlet input domain. For every density operator `σ` supported on `C`,

\[
\boxed{\delta_N(\sigma)
=2D(N\sigma\Vert N\tau_*)-2D(N^c\sigma\Vert N^c\tau_*)
-D(\sigma\Vert\tau_*)\ge0.}
\tag{C19.51}
\]

In particular Bob's relative-entropy advantage over the **whole** bath is at least half the input relative entropy, with the center fixed at the exact optimizing state.

**Proof.** Work on the positive input support `C` and on the output supports `supp Nτ_*` and `supp N^cτ_*`. Since `σ≤c_σ τ_*` for some finite `c_σ`, positivity of each channel implies output support containment and finiteness of every displayed divergence. All Hermitian trace-zero directions `X` in `C` are feasible with both signs near `τ_*`. Differentiating entropy on the stated supports therefore proves

\[
P_C\left[\log\tau_*+2(N^c)^\dagger\log N^c\tau_*
-2N^\dagger\log N\tau_*\right]P_C=\lambda P_C.
\tag{C19.52}
\]

The scalar derivative terms proportional to `Tr X` vanish. Denote the operator inside the square brackets of (C19.52) by `H_*`. The exact entropy identity

\[
S(\rho)-S(\omega)=-D(\rho\Vert\omega)
-\operatorname{Tr}[(\rho-\omega)\log\omega]
\]

applied to input, Bob, and environment yields

\[
t_N(\sigma)-t_N(\tau_*)
=D_A+2D_E-2D_B
+\operatorname{Tr}[(\sigma-\tau_*)H_*].
\]

The last term vanishes by (C19.52). Since `t_N(τ_*)=a(N)`, this proves (C19.51). Zero eigenvalues outside `C` or the declared output supports cause no differentiation issue. ∎

A finite near-optimal version shows why rare-branch probabilities and small eigenvalues cannot be discarded. Let `δ_N(τ)≤ε`, let `σ` be supported on `supp τ`, and put

\[
L_\tau(\sigma)=\|\tau^{-1/2}\sigma\tau^{-1/2}\|_\infty,
\quad
X_\tau(\sigma)=\operatorname{Tr}[(\sigma-\tau)\tau^{-1}(\sigma-\tau)].
\]

For every `0<q<min{1,L_τ(σ)^{-1}}`, the residual state

\[
\rho_q=\frac{\tau-q\sigma}{1-q}
\]

is positive and the binary ensemble `{q,σ;1−q,ρ_q}` has exact average `τ`. Then

\[
\boxed{2[D(N\sigma\Vert N\tau)-D(N^c\sigma\Vert N^c\tau)]
\ge D(\sigma\Vert\tau)-\frac\varepsilon q
-\frac{q\,X_\tau(\sigma)}{(1-q)\ln2}.}
\tag{C19.53}
\]

**Proof.** Define `F_τ(ω)=D(ω||τ)+2D(N^cω||N^cτ)−2D(Nω||Nτ)`. This is the **Bayesian-credit orientation**, the negative of the receiver-advantage-minus-input expression in (C19.53); it is unrelated to branch B's nonnegative physical remainder. The input-preserving binary ensemble credit is

\[
qF_\tau(\sigma)+(1-q)F_\tau(\rho_q)\le\varepsilon.
\]

Data processing gives `F_τ(ρ_q)≥−D(ρ_q||τ)`. The elementary quantum chi-square bound is

\[
D(\rho\Vert\tau)\le\frac{\operatorname{Tr}\rho^2\tau^{-1}-1}{\ln2}
=\frac{\operatorname{Tr}[(\rho-\tau)\tau^{-1}(\rho-\tau)]}{\ln2}.
\tag{C19.54}
\]

For a direct proof, use the positive relative modular operator `L_ρ R_{τ^{-1}}` on Hilbert–Schmidt space and the vector `√ρ`. The quadratic form of its logarithm equals `D(ρ||τ)`; applying `log2 x≤(x−1)/ln2` gives (C19.54). Singular `ρ` is handled on its positive support or by a limit. Since `ρ_q−τ=q(τ−σ)/(1−q)`, substitute (C19.54) and rearrange to obtain (C19.53). ∎

At `ε=0`, sending `q→0` gives the inequality in (C19.51); equality with the deficit uses support stationarity. At finite `ε`, neither `L_τ(σ)` nor `X_τ(σ)` is uniformly controlled by rank or block length alone. They can be very large when the reference has small eigenvalues. For a stopped Bayesian branch, `η_h≤τ/p_h`, so `L_τ(η_h)≤1/p_h`; dividing by a rare `p_h` can destroy an error bound. This is why the aggregate Holevo formulation C19.18 and its weighted deficits are the primary comparison theorem.

## C19.11. Missing amplification and center change, identified by quantum Blackwell theory

The literature gives a precise warning about upgrading (C19.25a) or (C19.51). Buscemi, arXiv:1511.08893v2, Corollary 4, compares channels `N:Q→B`, `M:Q→E`. It characterizes the existence of a single CPTP postprocessing `M=T∘N` by **guessing-probability / conditional-min-entropy dominance for every cq ensemble on `S⊗Q`**, with `S` an auxiliary system isomorphic to the target output `E`. This is a complete, ancillary comparison. Ordinary von Neumann Holevo dominance is a different condition. Shmaya's quantum Blackwell theorem and its non-CP obstruction in Section 6 similarly show why decision games with quantum environments matter.

Buscemi's remark after Lemma 2 permits replacing the identity ancilla by an **invertible noisy CPTP endomorphism with full operator range**. Thus the ancillary probe need not be noiseless. In our model `N_p^{⊗k}` is linearly invertible, but its restriction to a singlet is only an injective subspace channel. Its required ancillary span and the guessing-test comparison are not automatically supplied.

Our optimizer conditions have additional restrictions: they use one optimized mean and one optimizing support, rather than all mean states; they do not contain a freely added entangled ancillary system. In the actual joint reduction, the Bayesian polar map can also move the optimizing code to a different, nonlocal support.

The center-change problem can be seen exactly by Donald's identity. For an external comparator `α` with all needed support containments, define

\[
F_\alpha(\omega)=D(\omega\Vert\alpha)
+2D(N^c\omega\Vert N^c\alpha)-2D(N\omega\Vert N\alpha).
\]

For every input-preserving ensemble `τ=Σp_hη_h`,

\[
\boxed{\sum_h p_hF_\alpha(\eta_h)=F_\alpha(\tau)+\mathcal B(\tau).}
\tag{C19.55}
\]

Thus changing the comparison center from `τ` to `α` leaves an explicit possibly extensive term `F_α(τ)`. If `α` is supported on a different code, some divergences can instead be infinite. Neither problem is removed by the constant Holevo credit. In the joint/local task the external local centers `α⊗α` must be actual local optimizing inputs; they cannot be chosen retrospectively to be the correlated joint optimizing state.

This isolates two concrete missing upgrades: controlled comparison in the **conditional quantum-memory directions actually generated by the stop**, and controlled **center/support transport to external local optimizers**, with all real depolarizing weights retained. Full degradability or full quantum Blackwell dominance may be stronger than necessary. A proof on this physically generated family, with a summable cumulative error and the existing deficit credits, would suffice. No theorem cited here automatically supplies that narrower quantitative upgrade.

## C19.12. Common-center physical W/J comparison, and why its variational bound saturates

This final bridge was proposed by root and independently checked here. It corrects an overstrong reading of the earlier mismatch warning: conditional ensemble order **can** be applied to the actual `W` and `J` ensembles, at a common original-domain center with explicitly paid near-optimality cost. That application by itself supplies no new physical converse.

Fix a joint legal input `τ` on `A_n⊗A_m` and a physical pair SWAP `U` on the first block. Write

\[
P=(I-U)/2,\quad Q=(I+U)/2,\quad
\mu=\frac{\tau+U\tau U}{2}=P\tau P+Q\tau Q.
\tag{C19.56}
\]

There are two different preserving ensembles of the **same** legal input `μ`: the fair `W` ensemble `{τ,UτU}`, and the physical projector `J` ensemble `{s,PτP/s;1−s,QτQ/(1−s)}`, where `s=Tr Pτ`. Zero-probability projector branches are omitted. Their classical flags remain different extensions; no simultaneous classical `W,J` state is asserted.

Put `b_{n,m}=a(K_{n,p}⊗K_{m,p})`, `δ_12(ρ)=b_{n,m}−t(ρ)`, and `δ_1(ρ_1)=a_n−t_Kn(ρ_1)`. Let `e=δ_12(τ)≤ε` be the original global deficit and `d=δ_12(μ)`. Actual IID noise is covariant under the physical SWAP, so both `W` branch scores equal `t(τ)`. Its preserving-ensemble credit is therefore

\[
\mathcal B_{12,W}=t(\tau)-t(\mu)
=\chi_A^W+2\chi_E^W-2\chi_B^W=d-e.
\]

Data processing and the binary flag give

\[
\boxed{0\le d\le e+3\chi_A^W\le\varepsilon+3.}
\tag{C19.57}
\]

Thus the same conditional variational inequality used in C19.30a applies to both physical ensembles, with the exact actual deficit `d` of their common center. This is an ordinary entropy/Holevo argument on `A`, `B`, and the whole `E`; it does not require operating on an inaccessible purifier.

For `H=W,J`, define marginal preserving-ensemble credit

\[
\mathcal B_{1,H}=\mathbb E_Ht_{K_n}(\rho_{H,1})-t_{K_n}(\mu_1)
=\delta_1(\mu_1)-\mathbb E_H\delta_1(\rho_{H,1})
\]

and the signed conditional expression

\[
\mathcal Q_H
=2[I(H:B_2\mid B_1)-I(H:E_2\mid E_1)]-I(H:A_2\mid A_1).
\tag{C19.58}
\]

Every term is evaluated in its own compatible `H` extension. The MI chain rules give

\[
\mathcal Q_H=-\mathcal B_{12,H}+\mathcal B_{1,H}
=\mathbb E_H\delta_{12}(\rho_H)-d+\mathcal B_{1,H}.
\tag{C19.59}
\]

The common-center conditional variational lower bound is

\[
\boxed{\mathcal Q_H\ge\mathcal B_{1,H}-d.}
\tag{C19.60}
\]

Its exact slack is the nonnegative average global branch deficit. In particular, if

\[
\Lambda_{12}=t(\tau)-\mathbb E_Jt(\rho_J),
\]

then

\[
\boxed{\begin{aligned}
\mathcal Q_W&=e-d+\mathcal B_{1,W},\\
\mathcal Q_J&=e+\Lambda_{12}-d+\mathcal B_{1,J}.
\end{aligned}}
\tag{C19.61}
\]

Both `W` branches have exact deficit `e`. The `J` mean original-domain deficit is `e+Λ_12∈[0,ε+2]`, by the sharp binary reward bound. At an exact original optimizer `e=0`, (C19.60) is **saturated for W**. For `J`, its slack is exactly the already-known nonnegative average branch deficit `Λ_12`.

For comparison with the marginal reward, define

\[
\Lambda_1=t_{K_n}(\tau_1)-\mathbb E_Jt_{K_n}(\rho_{J,1})
=\mathcal B_{1,W}-\mathcal B_{1,J}.
\]

Subtracting the two **identities**, not two lower bounds, yields

\[
\boxed{\Lambda_{12}-\Lambda_1=\mathcal Q_J-\mathcal Q_W.}
\tag{C19.62}
\]

Here `I(J:A_2|A_1)=0` because the retained physical projector flag is determined by the orthogonal `P,Q` sectors of `A_1`. Thus (C19.62) agrees with branch B's full signed physical five-CMI interface.

The common center supplies a legitimate constant-cost transfer, but it does **not** upper bound the difference of the two `Q` expressions by subtracting their lower bounds. Doing so would be an invalid inference. Inserting the exact slacks in (C19.61) merely recovers `Λ_12≥−e`. A useful new result must control the actual weighted conditional response **beyond this variational identity**, or control its signed accumulation together with external local reoptimization. Common-center legality is now closed; the nontrivial physical inequality and its summable scale budget remain open.

