# C21: physical permutation mixing, relative shuffle losses, and an extensive-loss obstruction

All entropies and relative entropies use logarithms to base 2. The logarithm in a mixing time is explicitly written `ln`. The channel parameter is the total nonidentity Pauli probability. The main effective gain tail remains **open**. This branch gives a new controlled physical regularization of that tail and rules out a tempting stronger regularization claim on the actual channels.

## C21.1. Frozen objects and scope

For even `n`, let `A_n=M_(n,0)` be the complete physical singlet, and let
\[
 d_n=\dim A_n=\frac1{n/2+1}\binom n{n/2},\qquad \omega_n=I_{A_n}/d_n.
\tag{C21.1}
\]
Let `V_n` be its actual embedding into `n` qubits, and set
\[
 \mathcal N_p=(1-p)\operatorname{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},\qquad
 K=K_{n,p}=\mathcal N_p^{\otimes n}\operatorname{Ad}_{V_n}.
\tag{C21.2}
\]
The complement `K^c` retains all Pauli error labels, their coherences, and the complete true noise environment. For every legal input `rho`, the score is
\[
 t_K(\rho)=2S(K\rho)-2S(K^c\rho)-S(\rho)
 =S(\rho)-2I(R:E)=2I(R:B)-3S(\rho),
\tag{C21.3}
\]
where `R` is a full purifier of that particular input. Define
\[
 a_n=\max_\rho t_K(\rho),\qquad b_n=\max_\tau t_{K\otimes K}(\tau),\qquad G_n=b_n-2a_n\ge0.
\tag{C21.4}
\]
The joint domain is `A_n tensor A_n`, not the whole `A_(2n)`. Exact maximizers exist by compactness and entropy continuity. Fix any exact local maximizer `alpha` and any exact joint maximizer `tau` throughout this file. Their marginals are not assumed locally optimal.

The inherited exact identity and already controlled fusion tail reduce the missing part of the capacity calculation to
\[
 T_G(n,p)=\sum_{j\ge0}\frac{G_{2^jn}(p)}{2^{j+1}n}.
\tag{C21.5}
\]
Nothing below bounds this series by an explicit quantity tending to zero. The new comparison isolates an actual relative entropy-production quantity with a rigorously controlled regularization boundary.

## C21.2. A legal physical shuffle with a complete entropy-decay estimate

Let `U_pi` be the physical permutation representation restricted to `A_n`. Let `S_ij=U_(ij)` and
\[
 \mathcal T_n=\binom n2^{-1}\sum_{i<j}\operatorname{Ad}_{S_{ij}},\qquad
 \mathcal L_n=\mathcal T_n-\operatorname{id},\qquad
 \mathcal P_{n,t}=e^{t\mathcal L_n}.
\tag{C21.6}
\]
This is an actual random physical permutation, so it preserves the complete singlet input domain. Since the `S_n` representation on `A_n` is the irreducible Specht representation `(n/2,n/2)`, its fixed-point channel is
\[
 \Pi_n(X)=\frac{\operatorname{Tr}X}{d_n}I_{A_n}.
\tag{C21.7}
\]

**Imported primary result and its exact normalization.** Gao and Rouze, *Complete entropic inequalities for quantum Markov chains*, arXiv:2102.04146v3, Proposition 7.3 and Example 7.4, prove a complete modified logarithmic Sobolev lower bound `n/2` for the generator
\[
 \mathcal L^{\rm RT}=\frac12\sum_{i\ne j}(\operatorname{Ad}_{S_{ij}}-\operatorname{id})
 =\binom n2\mathcal L_n.
\tag{C21.8}
\]
Their convention is relative-entropy decay `exp(-alpha t)`, with no additional factor of 2. The bound transfers to any representation, hence also to the singlet representation. Complete means the same bound holds with any untouched quantum memory. Consequently, for an arbitrary memory `C`,
\[
 \boxed{
 D((\mathcal P_{n,t}\otimes\operatorname{id}_C)\rho\|\omega_n\otimes\rho_C)
 \le q_n(t)D(\rho\|\omega_n\otimes\rho_C),\qquad
 q_n(t)=e^{-t/(n-1)}.
 }
\tag{C21.9}
\]
The complete bound tensorizes. In particular,
\[
 \begin{aligned}
 D(\mathcal P_{n,t}\rho\|\omega_n)&\le q_n(t)\log_2d_n,\\
 D((\mathcal P_{n,t}\otimes\mathcal P_{n,t})\tau\|\omega_n\otimes\omega_n)
 &\le2q_n(t)\log_2d_n.
 \end{aligned}
\tag{C21.10}
\]
For completeness, a direct transference verification is available: map an operator to `pi(X)(g)=U_g^dag X U_g` on the group with uniform measure. This is a trace-preserving star homomorphism with memory; group random transpositions intertwine with (C21.6), and the constant group average corresponds to (C21.7). Relative entropy is preserved by the embedding. Thus no special property of the full tensor-power representation is needed for the restriction.

**Actual noise covariance.** At the physical Stinespring level, choose
\[
 W_p|\psi\rangle=\sum_{P\in\{I,X,Y,Z\}^{n}}\sqrt{w_P}\,P V_n|\psi\rangle\otimes|P\rangle_E,
 \qquad w_P=(1-p)^{n-|P|}(p/3)^{|P|}.
\tag{C21.11}
\]
A physical site permutation sends `P` to the permuted Pauli string without an extra phase, preserves `w_P`, and is implemented by corresponding unitaries on Bob's sites and on the entire error-label bath. Therefore `K` and `K^c` both intertwine (C21.6) with the same physical shuffle on their outputs. This is permutation covariance of the real channel. It makes no claim about a polar recovery isometry.

## C21.3. Exact relation to the inherited stopped singlet-pair restart

This section identifies the physical shuffle in an existing instrument. It does not claim a new entropy inequality for the discrete stopped map.

Choose an unordered physical pair `C` uniformly. Let
\[
 P_C=(I-S_C)/2,\qquad Q_C=(I+S_C)/2,\qquad
 \pi_n=\frac{n+2}{4(n-1)}.
\tag{C21.12}
\]
The full-singlet identity `E_C S_C=(1-2pi_n)I` gives, for every legal matrix `X`, the averaged unnormalized success and failure channels
\[
 \begin{aligned}
 \mathcal A_n(X)&=\mathbb E_C P_CXP_C
 =\frac14\{(4\pi_n-1)X+\mathcal T_n(X)\},\\
 \mathcal B_n(X)&=\mathbb E_C Q_CXQ_C
 =\frac14\{(3-4\pi_n)X+\mathcal T_n(X)\}.
 \end{aligned}
\tag{C21.13}
\]
Their traces are `pi_n Tr X` and `(1-pi_n)Tr X`. Retain the original `n` physical slots and, on success, retain/reinsert the projected singlet pair. If all pair-history records are forgotten, stopping at the first success produces
\[
 \begin{aligned}
 \mathcal R_n
 &=\sum_{r\ge0}\mathcal A_n\mathcal B_n^r
 =\mathcal A_n(I-\mathcal B_n)^{-1}\\
 &=\big[\mathcal T_n+(4\pi_n-1)\operatorname{id}\big]
 \big[(1+4\pi_n)\operatorname{id}-\mathcal T_n\big]^{-1}.
 \end{aligned}
\tag{C21.14}
\]
The geometric expansion converges because `B_n=(1-pi_n)` times a channel. For `n>=4`, both normalized success and normalized failure channels in (C21.13) are convex combinations of `id` and `T_n`.

On the inherited `(n-2,2)` conjugation mode with `T_n` eigenvalue `lambda=1-4/n`, (C21.14) has eigenvalue
\[
 \boxed{r_n=\frac{n^2-2n+4}{n^2+6n-4}.}
\tag{C21.15}
\]
This matches the previous slow mode. It explains why an independent constant contraction per deletion is unavailable. A continuous-time CMLSI does not by itself give the same sharp entropy-contraction constant for (C21.14); no such transfer is used here. The original recorded instrument and its score credits cannot be replaced by (C21.14) without keeping the corresponding record terms.

## C21.4. Canonical entropy identity, used as inherited structure

The following identity is structural input rather than a claimed new advance. For `X=A,B,E`, write
\[
 \rho_A=\rho,\quad\rho_B=K\rho,\quad\rho_E=K^c\rho,
 \qquad \sigma_A=\omega_n,\quad\sigma_B=K\omega_n,\quad\sigma_E=K^c\omega_n.
\tag{C21.16}
\]
The physical group twirl of `rho_X` is exactly `sigma_X`, by (C21.7) and covariance. In particular `log sigma_X` is fixed by that twirl on its support. Thus
\[
 \operatorname{Tr}\rho_X\log\sigma_X=\operatorname{Tr}\sigma_X\log\sigma_X,
 \qquad D_X(\rho):=D(\rho_X\|\sigma_X)=S(\sigma_X)-S(\rho_X).
\tag{C21.17}
\]
All supports are legitimate: `rho <= d_n omega_n`, hence `rho_X <= d_n sigma_X`. Therefore the exact score identity is
\[
 F_K(\rho):=t_K(\rho)-t_K(\omega_n)
 =D_A(\rho)+2D_E(\rho)-2D_B(\rho).
\tag{C21.18}
\]
Data processing supplies `0<=D_B,D_E<=D_A`, so
\[
 -D_A(\rho)\le F_K(\rho)\le3D_A(\rho).
\tag{C21.19}
\]
The same statements hold on the actual joint domain with canonical center `omega_n tensor omega_n`. The latter center has score `2t_K(omega_n)`.

Individual relative entropies contract under (C21.9), but the signed expression in (C21.18) does not inherit that contraction by subtraction. This distinction is essential below.

## C21.5. New finite-time relative shuffle-loss representation

Define actual legal shuffled inputs
\[
 \alpha_t=\mathcal P_{n,t}(\alpha),\qquad
 \tau_t=(\mathcal P_{n,t}\otimes\mathcal P_{n,t})(\tau)
\tag{C21.20}
\]
and their exact score losses
\[
 L_L(n,p,t)=a_n-t_K(\alpha_t),\qquad
 L_J(n,p,t)=b_n-t_{K\otimes K}(\tau_t).
\tag{C21.21}
\]
Both are nonnegative by exact global optimality of their starting inputs. No sign is asserted for the instantaneous loss rate away from the starting point. The losses are defined from a specified physical evolution, rather than by solving algebraically for `G_n`.

**Theorem C21.1.** For all even `n>=2`, every `p in [0,1]`, every choice of exact optimizers above, and all `t>=0`,
\[
 \boxed{
 \left|G_n(p)-\{L_J(n,p,t)-2L_L(n,p,t)\}\right|
 \le8\log_2d_n\,e^{-t/(n-1)}
 \le8n e^{-t/(n-1)}.
 }
\tag{C21.22}
\]

**Proof.** Cancel the optimizer values in (C21.21). The residual is exactly
\[
 G_n-(L_J-2L_L)=t_{K\otimes K}(\tau_t)-2t_K(\alpha_t)
 =F_{K\otimes K}(\tau_t)-2F_K(\alpha_t).
\tag{C21.23}
\]
Let `D_L=D(alpha_t||omega_n)` and `D_J=D(tau_t||omega_n tensor omega_n)`. By (C21.19),
\[
 -D_J-6D_L\le F_{K\otimes K}(\tau_t)-2F_K(\alpha_t)\le3D_J+2D_L.
\tag{C21.24}
\]
Now insert `D_L<=q_n(t)log_2d_n` and `D_J<=2q_n(t)log_2d_n` from (C21.10). Each absolute endpoint is at most `8q_n(t)log_2d_n`. This proves the theorem. No signed entropy contraction is asserted. QED.

Set
\[
 t_n=(n-1)\ln n,\qquad
 \mathscr A_n(p)=L_J(n,p,t_n)-2L_L(n,p,t_n).
\tag{C21.25}
\]
Then `|G_n-mathscr A_n|<=8log_2d_n/n<=8`. For every finite integer `J>=1`, therefore,
\[
 \boxed{
 \left|\sum_{j=0}^{J-1}\frac{G_{2^jn}}{2^{j+1}n}
 -\sum_{j=0}^{J-1}\frac{\mathscr A_{2^jn}}{2^{j+1}n}\right|
 \le\frac8n(1-2^{-J}).
 }
\tag{C21.26}
\]
The already established absolute convergence of the nonnegative gain series, together with `|mathscr A_m|<=G_m+8`, makes the second series absolutely convergent. Taking the limit of these finite sums yields
\[
 \boxed{
 \left|T_G(n,p)-\sum_{j\ge0}\frac{\mathscr A_{2^jn}(p)}{2^{j+1}n}\right|\le\frac8n.
 }
\tag{C21.27}
\]
This is an explicit boundary for an actual noise/permutation-compatible regularization. It is not an effective bound on the still unknown relative-loss sum.

## C21.6. The relative losses are integrated real entropy productions

For each `X=A,B,E`, let `L_X` denote the generator obtained by the same normalized physical permutations on that system, and let `sigma_X` be (C21.16). On the joint system use the sum of the two independent block generators. For `s>0`, define
\[
 \mathcal E_X(\rho_{X,s})
 =-\operatorname{Tr}\big[\mathcal L_X(\rho_{X,s})
 (\log_2\rho_{X,s}-\log_2\sigma_X)\big]\ge0.
\tag{C21.28}
\]
Nonnegativity follows by differentiating relative-entropy monotonicity for this semigroup. Equivalently, it follows from entropy concavity under random unitaries. The fixed center makes the `log sigma_X` contribution vanish.

Every permutation has positive probability in the continuous-time random walk at each `s>0`: choose any finite transposition word and the corresponding positive Poisson event. On the irreducible singlet this implies `rho_(A,s)>=c_s omega_n` for some `c_s>0` depending on the starting state, and hence `rho_(X,s)>=c_s sigma_X` on the fixed canonical output support. All derivatives in (C21.28) are consequently finite for `s>0`. At `s=0`, the following integrals mean improper limits; entropy continuity supplies the endpoint.

Put
\[
 \mathcal J_K(\rho_s)=\mathcal E_A(\rho_{A,s})
 +2\mathcal E_E(\rho_{E,s})-2\mathcal E_B(\rho_{B,s}).
\tag{C21.29}
\]
Direct differentiation of the actual entropy score gives
\[
 \frac{d}{ds}t_K(\rho_s)=2\mathcal E_B-2\mathcal E_E-\mathcal E_A=-\mathcal J_K(\rho_s).
\tag{C21.30}
\]
It follows exactly that
\[
 \begin{aligned}
 L_L(n,p,t)&=\int_0^t\mathcal J_K(\alpha_s)\,ds,\\
 L_J(n,p,t)&=\int_0^t\mathcal J_{K\otimes K}(\tau_s)\,ds.
 \end{aligned}
\tag{C21.31}
\]
These are finite integrals of a signed score-loss rate; the individual `E_X` are nonnegative, but their combination need not be. No infinite signed integral has been exchanged with the dyadic sum. Equations (C21.26) and (C21.31) can always be combined at a finite number of scales first.

**Purifier accounting.** The original purifier of `rho` is generally not a purifier of the mixed state `P_t rho`. At every `s`, (C21.3) uses a full purifier of `rho_s`; a coherent register implementing the random shuffle can be retained with the reference to realize one. The entropy formula itself depends only on `rho_s`, so it remains exact without fixing the old reference. The true physical noise environment `E` remains the complete bath of `N_p tensor n` throughout. A claim using the old reference alone would be incorrect.

## C21.7. New obstruction: canonical mixing can lose extensive optimized score

A possible shortcut would be to combine rapid physical permutation mixing with the assertion that an optimizer remains close in score to its canonical center, paying only `o(n)`. That assertion fails for the actual channel and every exact optimizer in a uniform interval of physical parameters.

First prove the elementary information bound used below. Set
\[
 H_4(p)=h_2(p)+p\log_2 3.
\tag{C21.32}
\]
For the qubit depolarizing channel, the maximum input-reference/output mutual information is
\[
 C_{\rm mi}(\mathcal N_p)=\max_\rho\{S(\rho)+S(\mathcal N_p\rho)-S(\mathcal N_p^c\rho)\}
 =2-H_4(p).
\tag{C21.33}
\]
This is also the entanglement-assisted capacity formula of Bennett--Shor--Smolin--Thapliyal, arXiv:quant-ph/0106052, Theorem 1. The needed single-channel identity can be proved directly: write its objective as `S(B)+S(B|E)` on a Stinespring output. Both summands are concave in the input, the second by strong subadditivity. Pauli covariance makes the objective invariant under the four Pauli conjugations, whose average input is `I/2`. Concavity therefore makes `I/2` optimal. Its output entropy is 1 and its complementary entropy is the Shannon entropy of `(1-p,p/3,p/3,p/3)`, giving (C21.33).

For any input to `m` independent uses and any extension `R`, the mutual-information chain rule gives
\[
 \begin{aligned}
 I(R:B^m)&=\sum_{i=1}^m I(R:B_i\mid B_{<i})\\
 &\le\sum_{i=1}^m I(RB_{<i}:B_i)\le m[2-H_4(p)].
 \end{aligned}
\tag{C21.34}
\]
For the last inequality, postpone channel use `i` and regard `R B_(<i)` as an extension of its input. Any mixed extension is a channel applied to a full purifier, so data processing bounds its mutual information by (C21.33). This derivation does not assume that the original input is a product state, nor that `R` is classical.

The largest of the `n+1` binomial coefficients is the middle one. Thus
\[
 \log_2d_n\ge n-\log_2(n+1)-\log_2(n/2+1)
 \ge n-2\log_2(n+1).
\tag{C21.35}
\]
Applying (C21.34) with a full purifier of `omega_n` and using (C21.3) yields
\[
 \begin{aligned}
 t_K(\omega_n)&=2I(R:B)-3\log_2d_n\\
 &\le n[1-2H_4(p)]+6\log_2(n+1).
 \end{aligned}
\tag{C21.36}
\]
The derivative `H_4'(p)=log_2(3(1-p)/p)` is positive for `p<3/4`. At `p=1/8`,
\[
 h_2(1/8)=3-\frac78\log_2 7>\frac12,
\tag{C21.37}
\]
since `7^7=823543 < 2^20=1048576`, and `(1/8)log_2 3>1/8`. Therefore `H_4(p)>5/8` uniformly for `p in [1/8,1/4)`, and
\[
 t_K(\omega_n)\le-\frac n4+6\log_2(n+1).
\tag{C21.38}
\]

**Theorem C21.2 (actual all-optimizer mixing-loss obstruction).** For every `p in [1/8,1/4)`, every even `n>=1024`, every exact joint optimizer `tau`, and `t_n=(n-1)ln n`,
\[
 \boxed{L_J(n,p,t_n)\ge\frac n4.}
\tag{C21.39}
\]

**Proof.** A pure legal input has `t=0`, since its `BE` output is pure and `S(B)=S(E)`. Thus `b_n>=0`. At `t_n`, (C21.10) gives `D_A(tau_(t_n))<=2log_2d_n/n<=2`. Equations (C21.19) and (C21.38) imply
\[
 \begin{aligned}
 t_{K\otimes K}(\tau_{t_n})
 &\le2t_K(\omega_n)+3D_A(\tau_{t_n})\\
 &\le-\frac n2+12\log_2(n+1)+6.
 \end{aligned}
\tag{C21.40}
\]
Consequently
\[
 L_J(n,p,t_n)\ge\frac n2-12\log_2(n+1)-6.
\tag{C21.41}
\]
For `n>=1024`, the function `log_2(n+1)/n` decreases, and `log_2 1025<11`. Hence
\[
 \frac{12\log_2(n+1)+6}{n}
 \le\frac{132+6}{1024}<\frac14.
\tag{C21.42}
\]
Insert this into (C21.41). QED.

The same argument gives the optional local estimate
\[
 L_L(n,p,t_n)\ge\frac n4-6\log_2(n+1)-3\ge\frac n8
 \qquad(n\ge1024).
\tag{C21.43}
\]
**Corollary C21.3 (the two positive scale charges actually diverge).** In the interval of Theorem C21.2 and for every even `n>=1024`,
\[
 \sum_{j\ge0}\frac{L_J(2^jn,p,t_{2^jn})}{2^{j+1}n}=+\infty,
 \qquad
 \sum_{j\ge0}\frac{2L_L(2^jn,p,t_{2^jn})}{2^{j+1}n}=+\infty,
\tag{C21.43a}
\]
whereas
\[
 \sum_{j\ge0}\frac{|L_J(2^jn,p,t_{2^jn})-2L_L(2^jn,p,t_{2^jn})|}{2^{j+1}n}
 \le T_G(n,p)+8/n<\infty.
\tag{C21.43b}
\]
Indeed, each summand in each positive series is at least `1/8`, by (C21.39) and (C21.43). The last inequality follows termwise from `|mathscr A_m|<=G_m+8`. Thus a method that first sums or upper-bounds the two positive scale charges separately loses an essential cancellation even on the actual globally optimizing histories. This obstruction is stronger than merely observing that signed quantities cannot be contracted by subtraction.

The losses are therefore individually extensive on actual globally optimizing inputs, not merely on arbitrary test inputs or on approximate stationary points. The theorem does not imply extensive `G_n`, since `L_J-2L_L` can have substantial cancellation. It rules out a proof that charges the two positive losses separately and assumes either is sublinear.

## C21.8. What remains to close

The exact deletion identity remains
\[
 G_k-G_{k-2}=2(\mathcal F_{L,k}+D_{L,k})-(\mathcal F_{J,k}+D_{J,k}).
\tag{C21.44}
\]
Equations (C21.27) and (C21.31) provide a second, legal comparison interface:
\[
 T_G(n,p)=\sum_{j\ge0}\frac1{2^{j+1}n}
 \int_0^{t_{2^jn}}
 [\mathcal J_{K\otimes K}(\tau_s)-2\mathcal J_K(\alpha_s)]\,ds
 +\varepsilon_n,\quad |\varepsilon_n|\le8/n.
\tag{C21.45}
\]
The displayed series means the limit of the finite sums already proved above. It introduces no bound involving the unknown capacity. The outstanding inequality is a summably controlled upper comparison of the **relative** integrated productions for the actual optimizers, or a cumulative stopped-deletion comparison equivalent in strength. Neither CMLSI, canonical symmetry, nor covariance alone supplies that signed comparison. The extensive-loss theorem shows exactly why a separate positive-cost estimate is too crude.

A useful candidate from another branch must, before it counts as closure, establish one of the following with explicit constants/onset: a summable upper envelope for the relative sum in (C21.45); a bound on its scale increments whose normalized positive error is dyadically summable; or a stopped-deletion potential with a genuinely controlled boundary. Merely naming the integrand a potential, or redefining it from `G_n`, does not meet that criterion.
