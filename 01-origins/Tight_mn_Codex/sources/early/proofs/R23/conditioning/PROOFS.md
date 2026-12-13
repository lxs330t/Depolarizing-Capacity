# Round 23 A: paid conditioning and actual shuffle classes

All logarithms and entropies are in bits. Every supremum below is over the stated common legal input domain; no decoder receives an environment flag for free. The main positive results are A23.4 (a depth-free paid external-regret bound for low-information classical Pauli flags), A23.8 (a sublinear reduction of the actual fresh-input shuffle score to endpoint conjugacy classes), and A23.10--11 (an explicit full-group mixing bound and an `O(1)` long-endpoint score closure, using root's average-class diamond theorem, with arbitrary quantum boundary). None bounds the remaining root signed gain. An effective vanishing bound on the actual `T_G` remains open.

The classical transport estimate, random-unitary displacement identity, and fixed-weight Pauli application have antecedents already proved in Round 18, `root/ENTROPIC_ERROR_TRANSPORT.md`. The arbitrary diagonal-flag adaptation inequality and actual history class-conditioning application are derived here. The full operator representation used in A23.9 is inherited from Round 17, not a new representation-theoretic theorem.

## A23.1. Model, the matched branch identity, and the quantum boundary

Let `F:A -> B` have a fixed complete Stinespring isometry `W:A -> B E`. For an efficient environment instrument `C_j:E -> E_j` satisfying

\[
\sum_j C_j^\dagger C_j=I_E,
\qquad L_j=(I_B\otimes C_j)W,
\qquad D_j=L_j^\dagger L_j,
\tag{A1}
\]

put `q_j=Tr(D_j rho)`. If `q_j>0`, define, with inverses only on support,

\[
\eta_j=\frac{\sqrt{D_j}\rho\sqrt{D_j}}{q_j},
\qquad W_j=L_jD_j^{-1/2}.
\tag{A2}
\]

`W_j` is an isometry on `supp D_j`. The SAME `W_j` defines the receiver branch `F_j` and its complement. If `R` purifies `rho`, `(I_R L_j)|psi>` is a purification of the actual branch input `eta_j`, up to an isometry on its purifying system. All zero-probability terms have their usual zero subnormalized interpretation.

Let `omega_JRB` be the post-instrument cq state with the residual environment traced out. Its `RB` marginal is the original `RB` state, since `sum C_j^dagger C_j=I`. Write

\[
\chi_X=I(J:X)_\omega=S(X)-\sum_jq_jS(X_j).
\tag{A3}
\]

Full branch purity gives `S(eta_j)=S(R_j)` and `S(E_j)=S(RB_j)`. Consequently

\[
\begin{aligned}
\sum_jq_jt_{F_j}(\eta_j)-t_F(\rho)
&=-2\chi_B+2\chi_{RB}+\chi_R\\
&=I(J:R)+2I(J:R\mid B)=:\mathcal P_R.
\end{aligned}
\tag{A4}
\]

Thus

\[
\boxed{t_F(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P_R,
\qquad 0\le\mathcal P_R\le3H(J).}
\tag{A5}
\]

The upper bound follows because `J` is classical: each mutual information or conditional mutual information in (A4) lies between zero and `H(J)`. This argument is valid for the efficient instrument (A1), not only orthogonal projectors. An inefficient instrument must retain its additional Kraus index coherently in the residual environment, or refine the outcome; otherwise branch purity and the score are changed.

Now retain an arbitrary untouched quantum system `C`, with `R` purifying `CA`. Define the helper functional, with the TRUE matched environment,

\[
t_{F\mid C}(\rho_{CA})
=2S(B\mid C)-2S(E\mid C)-S(A\mid C).
\tag{A6}
\]

Global purity gives the useful exact expression

\[
t_{F\mid C}
=2S(BC)-2S(RB)-S(R)+S(C)
=2[I(R:B)-I(C:B)]-3[S(R)-S(C)].
\tag{A7}
\]

Substituting branch entropies, as in (A3), yields

\[
\boxed{
t_{F\mid C}(\rho)
=\sum_jq_jt_{F_j\mid C}(\eta_j)
-[\mathcal P_R-\mathcal P_C].}
\tag{A8}
\]

The quantum boundary correction can have either sign. It cannot be replaced by the nonnegative quantity `P_R`. If all effects `D_j=q_j I`, then the branch `RC` state is unchanged, `I(J:R)=I(J:C)=0`, and

\[
\mathcal P_R-\mathcal P_C
=2[I(J:R\mid B)-I(J:C\mid B)],
\qquad |\mathcal P_R-\mathcal P_C|\le2H(J).
\tag{A9}
\]

These are analysis identities. They do not turn the instrument into an allowed resource in the original one-way protocol.

## A23.2. Exact composition and the common-root constraint

For a nested efficient instrument, an entire history `h` has an unnormalized map

\[
L_h=(I_B\otimes C_h)W,
\qquad M_h=C_h^\dagger C_h,
\qquad 0\le M_h\le I_E.
\tag{A10}
\]

At a refinement `h -> hk`, the effects satisfy

\[
M_{hk}=C_h^\dagger D_{k\mid h}^\dagger D_{k\mid h}C_h,
\qquad \sum_kM_{hk}=M_h.
\tag{A11}
\]

The unnormalized receiver subchannel is therefore a CP map dominated by the original channel in CP order. For a minimal Kraus list `A_i` of `F`, write the full-column-rank Choi factor `V=[|A_1>> ... |A_r>>]`, so `J_F=VV^dagger`. Every CP subchannel `S <=_CP F` satisfies

\[
J_S=VQV^\dagger,\qquad 0\le Q\le I_r.
\tag{A12}
\]

Proof: the order implies `supp J_S subset ran V`; apply the inverse congruence by the left inverse `(V^dagger V)^{-1}V^dagger`. Conversely (A12) immediately gives `0 <= J_S <= J_F`. For `W=sum_i A_i tensor |i>`, an environment effect `M` gives

\[
F_M(X)=\sum_{i,k}\langle k|M|i\rangle A_iXA_k^\dagger,
\qquad J_{F_M}=VM^{\mathsf T}V^\dagger.
\tag{A13}
\]

Thus (A12) is precisely the finite-dimensional CP Radon--Nikodym theorem, with `Q=M^T` in this convention. The environment effect is unique in minimal coordinates. This is an exact dictionary, not an entropy bound.

One cannot compose normalized posterior inputs while discarding noncommutative polar factors. If the first input effect is `D_h` and the normalized child effect is `G_hk`, then the root effect is

\[
D_{hk}=\sqrt{D_h}G_{hk}\sqrt{D_h},
\qquad \sqrt{G_{hk}}\sqrt{D_h}=U_{hk}\sqrt{D_{hk}}.
\tag{A14}
\]

The sequential posterior is `U_hk eta_hk U_hk^dagger`. The residual matched channel must absorb the inverse polar isometry. Formula (A14) is just polar decomposition, and is generally not a commuting Bayes update.

There is an exact way to retain the nonanticipativity constraint for a fixed whole instrument. For its root input effects `D_h`, let

\[
V_D=\sum_h|h\rangle\otimes\sqrt{D_h},\qquad V_D^\dagger V_D=I.
\tag{A15}
\]

The compatible coherent input state is

\[
\Omega=V_D\rho V_D^\dagger,
\qquad \Omega_{hk}=\sqrt{D_h}\rho\sqrt{D_k}.
\tag{A16}
\]

Conversely, every density matrix supported on `ran V_D` has this form, uniquely, with `rho=V_D^dagger Omega V_D`. In particular, if `D_h=q_hI`, then

\[
\Omega=|\sqrt q\rangle\langle\sqrt q|\otimes\rho,
\qquad \eta_h=\rho\quad(q_h>0).
\tag{A17}
\]

Independent branchwise input optimization drops exactly this common-root restriction, even when all Bayesian input divergences are zero.

For product channels `F_1 tensor F_2` in minimal product environment coordinates, a nonzero dominated branch CP map factors as `S_1 tensor S_2` if and only if its environment effect factors as `M_1 tensor M_2`, up to the harmless reciprocal scalar rescaling of the two factors. To prove necessity, apply the two local inverse Choi congruences in (A12) to `J_S1 tensor J_S2`; sufficiency follows from (A13). Domination implies the factor supports are contained in the corresponding local Choi supports. Since `||M_1|| ||M_2||<=1`, the factors can be rescaled so that each is an effect. Thus product environment cuts preserve product posterior/comparison structure; an arbitrary coherent global cut need not. The actual global-cut counterexamples and the signed product-cut interaction identity are treated independently by D and B.

## A23.3. Product transport and entropy of the physical displacement

Let `w=product_i w_i` be a product law on the four Pauli labels (modulo phase), and let `nu` be any law with `D(nu||w)<infinity`. Sequentially, given the entire past, maximally couple

\[
Q_i\sim\nu_i(\cdot\mid Q_{<i}),\qquad P_i\sim w_i.
\tag{A18}
\]

The coupling kernel depends on `Q_<i`, but its `P_i` marginal is always `w_i`, independent of the entire past. Hence `P` has product law `w`, while `Q` has law `nu`. Binary Pinsker in bits and the relative-entropy chain rule give

\[
\begin{aligned}
d:=\mathbb E\,d_H(P,Q)
&=\sum_i\mathbb E_\nu\operatorname{TV}(\nu_i(\cdot\mid Q_{<i}),w_i)\\
&\le\sum_i\sqrt{\frac{\ln2}{2}\,\mathbb E_\nu
D(\nu_i(\cdot\mid Q_{<i})\Vert w_i)}\\
&\le\sqrt{\frac{n\ln2}{2}D(\nu\Vert w)}.
\end{aligned}
\tag{A19}
\]

Let `Delta=QP^{-1}` modulo Pauli phase. At coordinate `i`, set `delta_i=Pr(Delta_i != I)`. Defining the increasing concave saturated function

\[
\phi(x)=h_2(\min\{x,3/4\})+
\min\{x,3/4\}\log_2 3,\qquad x\ge0,
\tag{A20}
\]

we obtain

\[
H(\Delta)\le\sum_i[h_2(\delta_i)+\delta_i\log_2 3]
\le\sum_i\phi(\delta_i)\le n\phi(d/n).
\tag{A21}
\]

Saturation matters: the unsaturated four-letter expression decreases above `3/4`, so substituting an upper bound on `d` there is invalid. The function in (A20) has value `2` beyond `3/4` and is increasing on its whole domain.

For the SAME input `rho`, a full purifier `R`, and any fixed physical isometric embedding, consider the two coupled receiver states with `Delta` retained. They are related by the controlled physical Pauli unitary specified by `Delta`, and `Delta` is independent of the input and hence of `R`. Therefore

\[
I(R:B\Delta)_w=I(R:B\Delta)_\nu,
\tag{A22}
\]

and the chain rule implies

\[
I(R:B)_\nu-I(R:B)_w
=I(R:\Delta\mid B)_w-I(R:\Delta\mid B)_\nu.
\tag{A23}
\]

Each CMI is in `[0,H(Delta)]`. Since

\[
t_K(\rho)=2I(R:B)-3S(\rho),
\tag{A24}
\]

the full matched score, without any environment identification, satisfies

\[
\boxed{\sup_\rho|t_\nu(\rho)-t_w(\rho)|\le2H(\Delta).}
\tag{A25}
\]

This is the Round 18 random-unitary displacement mechanism, supplied here with the product coupling needed for arbitrary low-information flags.

For the quantum helper score (A6), use (A7) and apply (A23) separately to `I(R:B)` and `I(C:B)`. The safe bound is

\[
\boxed{\sup_{\rho_{CA}}|t_{\nu\mid C}(\rho)-t_{w\mid C}(\rho)|\le4H(\Delta).}
\tag{A26}
\]

The factor `2` from (A25) cannot be imported into this helper. A sharp generic Pauli-pair test is `Bell(R,A_1) tensor Bell(C,A_2)`, with one channel dephasing `A_1` and the other dephasing `A_2`. Coupling both dephasings by one common fair bit gives `H(Delta)=1`; their helper scores are `-2` and `+2`. This tests the claimed general helper extension; it is not presented as the iid actual-singlet root channel.

## A23.4. Low-information Pauli flags pay external local adaptation

Take the actual Pauli Stinespring isometry on any fixed legal physical input space,

\[
W_w=\sum_P\sqrt{w(P)}\,PV\otimes|P\rangle_E.
\tag{A27}
\]

A stochastic classical flag is a kernel `kappa(j|P)`. Apply the efficient diagonal environment filter

\[
C_j=\sum_P\sqrt{\kappa(j\mid P)}|P\rangle\langle P|.
\tag{A28}
\]

Its root input effect is EXACTLY scalar:

\[
D_j=W_w^\dagger(I\otimes C_j^\dagger C_j)W_w
=\sum_Pw(P)\kappa(j\mid P)I_A=q_jI_A.
\tag{A29}
\]

The branch input remains the same `rho`. The normalized matched branch is the correlated Pauli channel with error law

\[
\nu_j(P)=\frac{w(P)\kappa(j\mid P)}{q_j}.
\tag{A30}
\]

All coherences inside this law are retained in the branch complement. Only the recorded flag has been classicalized. Set

\[
\mathcal I_J=I(P:J)=\sum_jq_jD(\nu_j\Vert w)\le H(J),
\qquad
\varepsilon(n,J)=2n\phi\!\left(\sqrt{\frac{\ln2\,\mathcal I_J}{2n}}\right).
\tag{A31}
\]

For each branch construct (A18). First apply Jensen in (A21), and then average the actual mismatch means:

\[
\sum_jq_jH(\Delta_j)
\le n\phi\!\left(\frac{\sum_jq_jd_j}{n}\right)
\le n\phi\!\left(\sqrt{\frac{\ln2}{2n}\sum_jq_jD(\nu_j\Vert w)}\right).
\tag{A32}
\]

This order of averaging avoids any unjustified monotonicity substitution in an unsaturated entropy. Equations (A25) and (A32) prove the uniform estimate

\[
\sum_jq_j\sup_\rho|t_{\nu_j}(\rho)-t_w(\rho)|\le\varepsilon(n,J).
\tag{A33}
\]

Let `a=max t_w`, `a_j=max t_nu_j` on one common legal input domain, and `delta(rho)=a-t_w(rho)`. The upper bound

\[
\sum_jq_ja_j-a\le\varepsilon(n,J)
\tag{A34}
\]

follows by taking each supremum only after (A33). At an exact root optimizer `alpha`, (A5) and (A29) give

\[
\sum_jq_jt_{\nu_j}(\alpha)=a+\mathcal P_R^J(\alpha)\ge a,
\tag{A35}
\]

so the inflation in (A34) is nonnegative. For ANY legal comparison input `rho`, (A5) further yields the paid external-regret inequality

\[
\boxed{
\sum_jq_j[a_j-t_{\nu_j}(\rho)]+\mathcal P_R^J(\rho)
=\sum_jq_ja_j-t_w(\rho)
\le\delta(\rho)+\varepsilon(n,J).}
\tag{A36}
\]

Here `P_R^J=2I(J:R|B)>=0`, because `I(J:R)=0`. Both the average terminal local regret and the whole-flag logical price are paid, once, by the root local regret plus an explicit classical-transport cost. There is no inverse branch probability, root minimum eigenvalue, unknown gain, assumed optimizer structure, or growing quantum-boundary dimension in (A36).

For a sequential diagonal transcript `J=(J_1,...,J_L)`, the whole transcript is still one kernel `kappa(J|P)`. Formula (A36) applies once, with the single number `I(P:J)`. Its logical price telescopes:

\[
\mathcal P_R^J=2\sum_{\ell=1}^L I(J_\ell:R\mid BJ_{<\ell}).
\tag{A37}
\]

There is no factor `L`. Charging every prefix separately would throw away this conclusion.

For an untouched quantum helper `C`, on any common legal domain of `CA` states, equations (A26), (A8), and (A9) give the signed statement

\[
\sum_jq_j[a_{j,C}-t_{\nu_j\mid C}(\rho)]
+[\mathcal P_R^J-\mathcal P_C^J](\rho)
\le\delta_C(\rho)+2\varepsilon(n,J).
\tag{A38}
\]

Removing the signed correction gives the weaker but safe

\[
\sum_jq_j[a_{j,C}-t_{\nu_j\mid C}(\rho)]
\le\delta_C(\rho)+2\varepsilon(n,J)+2H(J).
\tag{A39}
\]

There is no positivity assertion for `P_R-P_C`.

Natural physical flags include total Pauli weight (`H(J)<=log_2(n+1)`) and complete Pauli type (`H(J)<=log_2 binom(n+3,3)`). Conditional laws are the corresponding exact microcanonical laws. Thus `epsilon=O(sqrt(n log n) log n)=o(n)`, and `epsilon(n,J)/n` is dyadically summable. The sharper deterministic-weight comparison itself is already in Round 18. For full Pauli-word revelation, `I(P:J)=H(P)=n h_4(p)` and the bound is extensive. This agrees with C's actual exact-optimizer counterexample: scalar effects and zero Bayesian input tilt do NOT permit costless independent branch reoptimization.

## A23.5. Robustness of matched cuts without inverse conditioning

This optional finite stability lemma clarifies what an approximate product-cut argument would have to prove. Let two environment POVMs on the SAME fixed bath be `M_j,N_j`, both summing to `I`, and use efficient square-root filters. Put

\[
\epsilon=\sum_j\|M_j-N_j\|_\infty,
\qquad d=\min\{1,\sqrt\epsilon\}.
\tag{A40}
\]

The square-root Holder bound `||sqrt M-sqrt N||_infty^2<=||M-N||_infty` follows directly from operator monotonicity: if `||M-N||<=a`, then `M<=N+aI`, so `sqrt M<=sqrt(N+aI)<=sqrt N+sqrt(a)I`; swap the two operators for the opposite inequality. Operator monotonicity of the square root also follows from its resolvent integral. If `U_M=sum_j |j> tensor sqrt(M_j)` is the coherent instrument isometry, then

\[
\|U_M-U_N\|_\infty^2
\le\sum_j\|\sqrt{M_j}-\sqrt{N_j}\|_\infty^2\le\epsilon.
\tag{A40a}
\]

Therefore the full flagged states, for every input and arbitrary reference, are at trace distance at most `d`. The induced input effects satisfy the same norm-sum bound; applying the same argument to their input-filter instruments shows that their subnormalized posterior cq states are also within trace distance `d`. No division by `q_j` is performed.

Let `u(d)=(1+d)h_2(d/(1+d))`. A direct Jordan-decomposition mixing argument gives, for states classical on `J`,

\[
|S(X\mid J)_\omega-S(X\mid J)_{\omega'}|
\le d\log_2\dim X+u(d).
\tag{A41}
\]

To see (A41), write the Jordan decomposition `omega-omega'=d(gamma_+-gamma_-)` and compare the two decompositions of `(omega+d gamma_-)/(1+d)=(omega'+d gamma_+)/(1+d)`. Conditional entropy's mixing correction lies between zero and the binary entropy of the mixing bit. The range of `S(X|J)` for classical `J` is `[0,log dim X]`; multiplying out the two decompositions gives (A41). With an additional arbitrary quantum conditioning system `C`, replace the first term by `2d log dim X`; this follows from the range `[-log dim X,+log dim X]`. For `n` physical qubits, `log dim A<=n`, `log dim B=n`, and the complete Pauli environment has `log dim E=2n`. Thus the averaged matched branch scores satisfy

\[
|\bar t_M-\bar t_N|\le7nd+5u(d),
\tag{A42}
\]

and the helper version is bounded by `14nd+5u(d)`. If `r` is the number of outcomes, expansion

\[
\mathcal P_Z=H(J)+2H(J\mid B)-H(J\mid Z)-2H(J\mid BZ)
\tag{A43}
\]

gives `|P_Z^M-P_Z^N|<=6d log_2 r+6u(d)`. The same bound holds for the DIFFERENCE `P_R-P_C`, where the first two terms cancel. Such a result becomes useful only after proving a quantitative small `epsilon` for a physically appropriate approximating cut; no such approximation is asserted here. Receiver-only diamond closeness alone is not a substitute for this matched-bath comparison.

## A23.6. Fresh shuffled input is a different functional

Return now to the actual complete singlet `A_n`, its fixed embedding `V_n`, and `K=K_(n,p)`. For `g in S_n` let `U_g` be the physical permutation and `U_g^A=V_n^dagger U_gV_n`. Complete singlet invariance makes `U_g^A` unitary. In the full canonical Pauli environment let

\[
\Gamma_g|P\rangle=|U_gPU_g^\dagger\rangle.
\tag{A44}
\]

Identical site weights imply the EXACT Stinespring covariance

\[
W_wU_g^A=(U_g\otimes\Gamma_g)W_w.
\tag{A45}
\]

For a probability law `mu` on `S_n`, define the physical shuffle

\[
P_\mu(\rho)=\sum_g\mu(g)U_g^A\rho(U_g^A)^\dagger,
\qquad F_\mu(\rho)=t_K(P_\mu\rho).
\tag{A46}
\]

`F_mu` uses a fresh purifier of the shuffled input. It is NOT the channel score `t_(K o P_mu)(rho)`, whose complete bath contains the shuffle record and whose input entropy is `S(rho)`. The following comparison is proved directly on the three entropy arguments of (A46), so it avoids that distinction being lost.

Couple `g~mu` and `h~nu`, and put `Delta=h g^{-1}`. Conditional on `Delta`, the `A` states of the two laws are related by `U_Delta^A`; by (A45), the corresponding `B` and complete `E` states are related by `U_Delta` and `Gamma_Delta`. In the presence of an untouched `C`, the flagged conditional entropies at the two endpoints are equal. Removing the flag changes each one by

\[
S(X\mid C)-S(X\mid C\Delta)=I(X:\Delta\mid C)\in[0,H(\Delta)],
\quad X=A,B,E.
\tag{A47}
\]

The coefficient sum in the score is `2+2+1=5`. Hence

\[
\boxed{
\sup_{\rho_{CA}}
|t_{K\mid C}(P_\mu\rho)-t_{K\mid C}(P_\nu\rho)|
\le5H(\Delta).}
\tag{A48}
\]

The no-helper version is included. No restriction on input rank, entropy, reference dimension, or optimizer is used.

## A23.7. Fixed-length actual word conditioning

Let a word consist of `N` independent uniform transpositions from the `M=binom(n,2)` unordered pairs, with endpoint law `mu_N`. Let `J` be any word flag, including a stochastic flag. For each outcome `j`, the product coupling (A18)--(A19), now on the `M`-letter transposition alphabet, couples an unconditional word `P` and a conditioned word `Q`. If `K_j` letters mismatch, then

\[
d_j=\mathbb E K_j\le
\sqrt{\frac{N\ln2}{2}D(\operatorname{Law}(Q\mid j)\Vert\operatorname{Law}(P))}.
\tag{A49}
\]

Replacing one letter changes the endpoint displacement by a product of two conjugated transpositions. Consequently the endpoint relative permutation is a product of at most `2K_j` transpositions. Its parity is even (both endpoints come from length `N` words), so a minimal decomposition can be padded by repeated equal transposition pairs to have EXACTLY `2K_j` letters. The endpoint displacement can thus be encoded by `K_j` and `2K_j` pair indices. Therefore

\[
H(\Delta_j)\le H(K_j)+2d_j\log_2M
\le g(d_j)+2d_j\log_2M=:\psi_n(d_j),
\tag{A50}
\]

where

\[
g(d)=(d+1)\log_2(d+1)-d\log_2d,
\quad g(0)=0.
\tag{A51}
\]

The last entropy bound follows from relative entropy to the geometric law of mean `d`: it maximizes entropy over nonnegative integer variables with that mean. Both `g` and `psi_n` are increasing and concave. Averaging (A49), applying Cauchy--Schwarz, and then Jensen proves

\[
\boxed{
\sum_jq_j\sup_{\rho_{CA}}
|t_{K\mid C}(P_{\mu_{N,j}}\rho)-t_{K\mid C}(P_{\mu_N}\rho)|
\le5\psi_n\!\left(\sqrt{\frac{N\ln2}{2}I(\mathrm{word}:J)}\right).}
\tag{A52}
\]

Unlike an assumed bounded-memory closure, (A52) is an actual quantitative conditioning statement. It does not assert that conditioned branches are the original semigroup, or discard the input averaging entropy.

## A23.8. Actual Poisson shuffle reduces to endpoint cycle type at sublinear cost

Let `lambda(g)` denote a permutation's cycle partition. The fixed-word endpoint law is central, because simultaneous conjugation permutes the uniform transposition alphabet. Conditional on the endpoint cycle type `lambda`, the endpoint is therefore UNIFORM on its conjugacy class. Denote that exact shuffle by `P_lambda`. The conditional shuffle is independent of the word length once the class is specified.

There are `p(n)` partitions of `n`. A convenient explicit upper bound is

\[
\log_2p(n)\le L_n:=\frac\pi{\ln2}\sqrt{\frac{2n}{3}}.
\tag{A53}
\]

For completeness, for `s>0` the Euler product gives

\[
\begin{aligned}
\ln p(n)&\le sn+\sum_{m\ge1}-\ln(1-e^{-sm})\\
&=sn+\sum_{k\ge1}\frac1k\frac1{e^{sk}-1}
\le sn+\frac1s\sum_{k\ge1}\frac1{k^2}
=sn+\frac{\pi^2}{6s}.
\end{aligned}
\tag{A54}
\]

Choose `s=pi/sqrt(6n)` and divide by `ln2`. Taking `J=lambda` in (A52) shows the fixed-`N` conditioning cost is at most

\[
5\psi_n\!\left(\sqrt{\frac{N\ln2 L_n}{2}}\right).
\tag{A55}
\]

The actual rate-one continuous-time shuffle has `N~Pois(t)` and endpoint law `mu_t`. To compare `mu_m` with `mu_t`, couple two endpoints by the SAME infinite iid transposition sequence, stopped at `m` and an independent `N'~Pois(t)`. Their displacement can be encoded by `D=|m-N'|` and `D` transposition indices. Thus

\[
H(\Delta_m)\le H(|m-N'|)+
\mathbb E|m-N'|\log_2M.
\tag{A56}
\]

Averaging an independent `N~Pois(t)` gives

\[
\mathbb E|N-N'|\le\sqrt{\mathbb E(N-N')^2}=\sqrt{2t}.
\tag{A57}
\]

The entropy of each nonnegative integer `|m-N'|` is at most `g(E|m-N'|)`. Concavity gives `E_N H(|N-N'| | N)<=g(sqrt(2t))`. Alternatively `|m-N'|` is a deterministic function of `N'` for each FIXED `m`, so the same average is also at most `H(Pois(t))`. No unconditioned displacement is assigned a conditional entropy for free.

For the cycle-conditioning part, average (A55) and use concavity of `psi_n` and `E sqrt N<=sqrt t`. Combining this with (A48), (A56), and the triangle inequality yields the entirely explicit bound

\[
\boxed{
\begin{aligned}
&\mathbb E_{\lambda\sim\mu_t}\sup_{\rho_{CA}}
|t_{K\mid C}(P_\lambda\rho)-t_{K\mid C}(P_{\mu_t}\rho)|
\le B_n(t),\\
B_n(t)&:=5\left[
\psi_n\!\left(\sqrt{\frac{t\ln2 L_n}{2}}\right)
+g(\sqrt{2t})+\sqrt{2t}\log_2\binom n2\right].
\end{aligned}}
\tag{A58}
\]

One may replace `g(sqrt(2t))` in this formula by the smaller of that number and `H(Pois(t))`. The latter is itself an explicit convergent scalar sum, or can be bounded by `0.5 log_2[2 pi e (t+1/12)]` by adding an independent uniform variable on `[-1/2,1/2]` and using Gaussian maximum differential entropy. The displayed choice needs no evaluation of a Poisson entropy.

In particular, for fixed `c>0` and `t<=c n ln n`, (A51) and `g(d)<=log_2[e(d+1)]` give

\[
B_n(t)=O_c\!\left(n^{3/4}(\ln n)^{3/2}\right)=o(n).
\tag{A59}
\]

All constants can be taken from the explicit expression (A58); there is no unknown leakage speed or capacity in it. Moreover

\[
\sum_{j\ge0}\frac{B_{2^jn}(c(2^jn)\ln(2^jn))}{2^jn}<\infty.
\tag{A60}
\]

For example, the dominant normalized summand is a constant times
`n^(-1/4) 2^(-j/4) (ln n+j ln2)^(3/2)`; its sum is explicit, finite, and tends to zero as `n` grows. Thus this reduction has an effective dyadically summable rate cost.

The actual two-block signed interface can be kept without separate assumptions on the root optimizers. For independent endpoint types `lambda_1,lambda_2`, define

\[
\bar W_n(t)=t_{K\otimes K}(\tau)-t_{K\otimes K}(\sigma)
-\mathbb E_{\lambda_1,\lambda_2}
\left[t_{K\otimes K}((P_{\lambda_1}\otimes P_{\lambda_2})\tau)
-t_{K\otimes K}((P_{\lambda_1}\otimes P_{\lambda_2})\sigma)\right],
\tag{A61}
\]

where `tau` is the actual joint optimizer and `sigma=alpha tensor alpha` is the external local comparison. Directly applying the coefficient-five entropy comparison to the two-block `A/B/E`, with independent displacement flags on the two blocks, gives

\[
|W_n(t)-\bar W_n(t)|\le4B_n(t).
\tag{A62}
\]

Consequently the inherited mixing comparison implies

\[
|G_n-\bar W_n(t)|\le8n e^{-t/(n-1)}+4B_n(t).
\tag{A63}
\]

For `t=c(n-1) ln n`, both errors are explicit and sublinear for every fixed `c>0`. Equation (A63) is an approximation of the UNKNOWN signed quantity by an actual conjugacy-class signed quantity, NOT a bound on either one's value. It is not a closure of `T_G`.

## A23.9. What centrality retains, and the first remaining physical inequality

On the complete singlet, `S_n` acts by the irreducible shape `(n/2,n/2)`. The already-established rectangular Kronecker-square theorem gives

\[
\operatorname{End}(A_n)=\bigoplus_{\Lambda\in\mathscr L_n}\mathcal V_\Lambda,
\tag{A64}
\]

where `mathscr L_n` is the inherited set of partitions of `n` with at most four rows and all row lengths even, together with exactly four all-odd row lengths. The decomposition is multiplicity free. Write `Pi_Lambda` for its Hilbert--Schmidt orthogonal projectors and `f^Lambda=dim V_Lambda`. Character orthogonality and Schur's lemma give the EXACT class-shuffle spectrum

\[
\boxed{
P_\lambda=\sum_{\Lambda\in\mathscr L_n}
\frac{\chi_\Lambda(\lambda)}{f^\Lambda}\,\Pi_\Lambda.}
\tag{A65}
\]

Although the number of labels `Lambda` is `O(n^3)`, the ranks `f^Lambda` can be exponential. These projectors do not make an arbitrary input classical or polynomial-dimensional. Centrality only diagonalizes a linear superoperator; the score contains nonlinear entropies of sums of all these modes.

There is no universal constant contraction for every nonidentity class. The actual operator mode `Lambda=(n-2,2)` occurs for all even `n>=4`. For the single-transposition class, the content formula gives

\[
\frac{\chi_{(n-2,2)}((2,1^{n-2}))}{f^{(n-2,2)}}
=1-\frac4n\longrightarrow1.
\tag{A66}
\]

Indeed its content sum is `[(n-2)(n-3)-2]/2`, whose difference from `binom(n,2)` is `2(n-1)`. At `n=4`, the complete `(2,2)` input representation has the double-transposition subgroup in its kernel: its character is `2=dim A_4` on that class and the representation matrices are identity. Thus its nonidentity double-transposition class shuffle is exactly the identity even on the whole actual `A_4`. These facts rule out flattening from the word 'central' alone. They do NOT rule out a stronger theorem for suitably typical endpoint classes at `t~n log n`.

The first genuinely missing estimate after (A63) is a SIGNED, common-root control of the actual class average `bar W_n(t)`, for example an independently paid bound `bar W_n(t)<=C n^beta (log n)^k`, `beta<1`, or a composable version with a root physical potential and summable defects. The low-entropy classical label has now been paid. The coherent conditional states inside a class, their full reference and full true bath, and the joint-minus-external-local cancellation have not. B's exact product-cut identity shows that joint decoder savings can have the favorable sign for joint coding, rather than automatically providing the needed compensation. Proving a new joint compatibility inequality remains necessary.

Root has subsequently derived a stronger AVERAGE-class statement using the same exact spectrum: if `g` is uniform on `S_n`, irreducible input covariance and the Choi SDP imply `E_g ||P_(class(g))-T||_diamond <= sqrt(sum_(Lambda != (n)) 1/f^Lambda)`, with an explicit `O(1/n)` bound from the four-row hook formula for sufficiently large `n`. A independently checked the covariance/Choi/character argument and root's elementary reciprocal-degree envelope. See root's separate theorem for its full proof, finite-n qualifications, and actual endpoint-law comparison. This average statement is consistent with (A66); it is not a bound for every class and, by itself, does not bound the root signed gain.

## A23.10. An elementary full-group mixing envelope, with the correct clock

The preceding average-class result concerns uniform `g in S_n`, so the gap of the singlet operator representation alone is insufficient to apply it to an actual history endpoint. The following direct estimate uses ALL irreducible representations of `S_n` and the actual rate-one distinct-transposition clock.

Let `mu_t` be that endpoint probability law, `u_n` uniform on `S_n`, and `eta_n(t)=TV(mu_t,u_n)`. If `theta` is any partition of `n`, let `f^theta` denote its degree and `r_theta=chi_theta((12))/f^theta`. Fourier Parseval on the regular representation and Cauchy--Schwarz give

\[
4\eta_n(t)^2\le
\sum_{\theta\ne(n)}(f^\theta)^2
e^{-2t(1-r_\theta)}.
\tag{A67}
\]

For the continuous-time walk, the Fourier block is exactly `exp[-t(1-r_theta)] I_(f^theta)`. This includes negative transposition eigenvalues and automatically accounts for parity; no discrete-time parity convergence is assumed.

Set `k=n-theta_1`. The standard content formula, with its elementary upper bound, yields

\[
\begin{aligned}
\varkappa_\theta
&=\frac12\sum_i\theta_i(\theta_i-2i+1)
\le\frac12\sum_i\theta_i(\theta_i-1)
\le\frac{n(\theta_1-1)}2,\\
1-r_\theta&=1-\frac{\varkappa_\theta}{\binom n2}
\ge\frac{k}{n-1}.
\end{aligned}
\tag{A68}
\]

Removing the first row of a standard Young tableau of shape `(n-k,mu)` injects it into a choice of its first-row entries and a standard tableau of shape `mu`. Thus

\[
f^{(n-k,\mu)}\le\binom nk f^\mu.
\tag{A69}
\]

The regular representation identity for `S_k` is `sum_(mu |- k) (f^mu)^2=k!`. Dropping the first-row compatibility restriction therefore gives

\[
\sum_{\theta:\,n-\theta_1=k}(f^\theta)^2
\le\binom nk^2 k!\le\frac{n^{2k}}{k!}.
\tag{A70}
\]

Equations (A67)--(A70) imply the explicit all-`n>=2`, all-`t>=0` bound

\[
\boxed{\eta_n(t)\le\min\!\left\{1,
\frac12\sqrt{\exp[n^2e^{-2t/(n-1)}]-1}\right\}.}
\tag{A71}
\]

For fixed `s>0`, take `t=(1+s)(n-1) ln n`. Since `e^x-1<=(e-1)x` for `0<=x<=1`,

\[
\boxed{\eta_n((1+s)(n-1)\ln n)
\le\frac{\sqrt{e-1}}2\,n^{-s}.}
\tag{A72}
\]

This is a loose sufficient mixing time, not the sharp random-transposition cutoff theorem. In particular, the choice `s=2` supplies a fully explicit `O(n^-2)` full-`S_n` endpoint error at `3(n-1) ln n` without importing a cutoff result.

## A23.11. Root's average-class diamond estimate strengthens the long-endpoint reduction

For clarity, the exact finite quantum-boundary mechanism is recorded here, independently audited by A. Let `d=dim A_n`, `T(X)=Tr(X) I/d`, and `Phi_g=P_(class(g))-T`. Its unnormalized Hermitian Choi matrix commutes with `bar U_h tensor U_h`. Since the input representation is irreducible,

\[
\operatorname{Tr}_B|J_{\Phi_g}|
=\frac{\|J_{\Phi_g}\|_1}{d}I_A.
\tag{A73}
\]

This implies

\[
\|\Phi_g\|_\diamond=\frac{\|J_{\Phi_g}\|_1}{d}.
\tag{A74}
\]

One can prove the upper bound directly, without an SDP assumption. Any pure reference-input state is obtained by a rectangular operator `M` on one half of the unnormalized maximally entangled vector, with `Tr(M^dagger M)=1`. Its output `H=(M tensor I)J_Phi(M^dagger tensor I)` obeys `-A<=H<=A`, where `A=(M tensor I)|J_Phi|(M^dagger tensor I)`. For Hermitian `H`, these inequalities give `||H||_1<=Tr A=||J_Phi||_1/d` by testing the positive and negative spectral projectors. Convexity handles mixed states, and the usual Hermitian block dilation plus Jordan decomposition handles arbitrary trace-class test operators. The normalized maximally entangled input attains the opposite inequality. Thus arbitrary quantum reference dimensions are included.

The Hilbert--Schmidt norm is unchanged by Choi reshuffling. Using (A65), `||J||_1<=d||J||_2`, Jensen, and character orthogonality yields

\[
\begin{aligned}
\mathbb E_{g\sim u_n}\|\Phi_g\|_\diamond
&\le\mathbb E_g\sqrt{\sum_{\Lambda\in\mathscr L_n\setminus\{(n)\}}
\frac{|\chi_\Lambda(g)|^2}{f^\Lambda}}\\
&\le\sqrt{Q_n},\qquad
Q_n:=\sum_{\Lambda\in\mathscr L_n\setminus\{(n)\}}\frac1{f^\Lambda}.
\end{aligned}
\tag{A75}
\]

Root proves the following explicit hook-formula envelope, which A checked independently. For even `n>=48`,

\[
Q_n\le e\sum_{k=2}^{11}\frac{p_{\le3}(k)}{\binom nk}
+\frac{(n+1)^3(n+3)^6}{\binom n{12}}
=O(n^{-2}).
\tag{A76}
\]

Here `p_(<=3)(k)` counts partitions of `k` with at most three rows. For small `k=n-Lambda_1`, split the first-row hook product to get

\[
f^{(n-k,\mu)}=\binom nk f^\mu
\prod_{j\le\mu_1}\frac{n-k-j+1}{n-k-j+1+\mu'_j}
\ge e^{-k/(n-2k+1)}\binom nk
\ge e^{-1}\binom nk.
\tag{A77}
\]

This holds for `2<=k<=11,n>=48`. For `k>=12`, four-row Frobenius gives `f^Lambda>=multinomial(n;Lambda)/(n+3)^6>=binom(n,k)/(n+3)^6`. Since `Lambda_1>=n/4`, also `k<=3n/4`; for `n>=48`, both `k` and `n-k` are at least `12`, so `binom(n,k)>=binom(n,12)`. There are at most `(n+1)^3` four-row shapes. This proves (A76). The exact finite sum `Q_n` can be computed by the hook formula over only `O(n^3)` shapes; the crude envelope is useful for a rigorous effective asymptotic rate. The small-`n` sign exceptions are retained in that exact sum.

Let

\[
e_n(t)=\min\{1,\tfrac12\sqrt{Q_n}+\eta_n(t)\},
\qquad u(x)=(1+x)h_2(x/(1+x)).
\tag{A78}
\]

Because `.5||P_lambda-T||_diamond` lies in `[0,1]`, changing the class law from uniform endpoints to `mu_t` changes its expectation by at most `eta_n(t)`. Equations (A75) and (A78) therefore bound the average trace-distance error, uniformly over any input with arbitrary memory, by `e_n(t)`. The class-averaged input approaches `rho_C tensor I/d`. True receiver and true complement are channels of that same input, so both are at most the same trace distance away from their corresponding product states. Conditional-entropy continuity gives

\[
\begin{aligned}
\mathbb E_{\lambda\sim\mu_t}\sup_\rho
|t_K(P_\lambda\rho)-t_K(I/d)|
&\le7ne_n(t)+5u(e_n(t)),\\
\mathbb E_{\lambda\sim\mu_t}\sup_{\rho_{CA}}
|t_{K\mid C}(P_\lambda\rho)-t_K(I/d)|
&\le14ne_n(t)+5u(e_n(t)).
\end{aligned}
\tag{A79}
\]

The coefficient `7n=2 log dim B+2 log dim E+log dim A` uses the full physical Pauli bath. The helper doubles the dimension term, and does not bound or discard `C`. The input twirl with arbitrary `C` is exactly the product `rho_C tensor I/d`, so its helper score is indeed `t_K(I/d)`.

The unconditional shuffle is at diamond distance at most `2 eta_n(t)` from `T`. A triangle inequality strengthens the no-helper version of (A58) to

\[
\boxed{
\mathbb E_\lambda\sup_\rho|t_K(P_\lambda\rho)-t_K(P_{\mu_t}\rho)|
\le C_n(t):=7n[e_n(t)+\eta_n(t)]
+5[u(e_n(t))+u(\eta_n(t))].}
\tag{A80}
\]

For arbitrary quantum helper, replace `7n` by `14n`. At `t=3(n-1) ln n`, (A72), (A76), and (A78) give `C_n(t)=O(1)` with an explicit, effectively computable envelope. Thus (A62)--(A63) hold with `B_n(t)` replaced by the smaller of `B_n(t)` and `C_n(t)`. The normalized cost is now `O(1/n)` at that long endpoint and is dyadically summable.

This improvement must not be turned into a circular converse. Once all shuffled endpoints are close to `I/d`, their joint and external-local scores are close to one another, and `bar W_n(t)` is close to the ROOT difference `t(tau)-t(sigma)=G_n`. Endpoint flatness alone has not bounded that root difference. A new signed increment or independently paid physical potential is still required.

## Verification scope

`verify_conditioning.py` and `VERIFICATION.json` provide floating finite-dimensional diagnostics of the actual complete `A_4` embedding, complete coherent Pauli bath, exact matched identities, general quantum-helper sign/factor tests, arbitrary classical flags, and conjugacy-class covariance/transport. Analytic proofs above carry the all-parameter/all-block claims. No finite code search, optimizer certificate, new numerical capacity interval, or effective `T_G` tail is claimed.
