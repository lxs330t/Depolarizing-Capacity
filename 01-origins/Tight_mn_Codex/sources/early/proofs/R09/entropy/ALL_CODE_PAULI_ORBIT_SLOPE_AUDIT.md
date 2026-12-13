# Round 9 B: independent proof of the all-code Pauli-orbit slope and complementary-clone bound

Date: 2026-10-19. This note independently audits the root's proposed extension inspired by Mandal–Gökduman–Pfister, *Area Theorems for Quantum Error Correction*, arXiv:2610.22710v1, Sections4.7 and5.2, especially Lemma21. That paper formulates its correction-class/GEXIT results for stabilizer codes. The proof below is a separate elementary quantum-orbit proof, valid for arbitrary finite-dimensional inputs and passive quantum references. No stabilizer form, flatness, singlet assumption, or positive-rate seed is needed.

The bound is not H and is not claimed to improve the best published depolarizing-capacity endpoint. The elementary complement calculation is an asymmetric universal-cloning construction; no priority claim is made.

## 1. Pauli orbit and a concave conditional entropy

Let G be the L-qubit Pauli group modulo scalar phases, identified with F_2^(2L). Let U_x be representatives, extended by identity on an arbitrary finite reference R. Fix an arbitrary state σ_(RA^L). For any classical probability vector q on G define

\[
\Omega(q)_{XRB}=\sum_xq_x|x\rangle\langle x|\otimes U_x\sigma U_x^\dagger,
\quad\rho(q)=\sum_xq_xU_x\sigma U_x^\dagger.
\]

Its cq conditional entropy is

\[
C(q)=S(X|RB)_{\Omega(q)}
=H(q)+S(\sigma)-S(\rho(q)). \tag{1}
\]

The map q↦Ω(q) is affine, and quantum conditional entropy is concave, so C(q) is concave. For each z∈G let q^(z)_x=q_(x−z). Pauli multiplication gives U_(x+z)=phase·U_zU_x; scalar phases cancel in conjugation. Thus Ω(q^(z)) is unitarily equivalent to Ω(q) by translating X and conjugating RB by U_z. Hence C(q^(z))=C(q).

For any classical probability vector r,

\[
r*q=\sum_zr_zq^{(z)}.
\]

Concavity now gives

\[
C(r*q)\ge\sum_zr_zC(q^{(z)})=C(q).
\]

Substitute (1):

\[
\boxed{S(\rho(r*q))-S(\rho(q))\le H(r*q)-H(q).} \tag{2}
\]

This is the central step. It uses no measurement of the environment. The classical X register is only a cq mixture used in the proof; the genuine coherent environment is recovered through entropy equality for a pure σ below.

## 2. Depolarizing convolution and the leakage slope

Use the total nonidentity-error convention

\[
\mathcal N_p=(1-p)\,\mathrm{id}+\frac p3\sum_{a=x,y,z}\operatorname{Ad}_{\sigma_a},
\quad 0\le p\le3/4,
\quad h_4(p)=h_2(p)+p\log3.
\]

Its Bloch contraction is η_p=1−4p/3. For 0≤p_1≤p_2<3/4, set

\[
r=\frac{p_2-p_1}{1-4p_1/3}\in[0,3/4].
\]

Then η_(p2)=η_rη_(p1), so N_(p2)=N_r∘N_(p1), and the product Pauli distributions obey q_(p2)^(⊗L)=q_r^(⊗L)*q_(p1)^(⊗L). Equation (2) yields, for arbitrary reference and input state,

\[
S(RB_{p_2})-S(RB_{p_1})
\le L[h_4(p_2)-h_4(p_1)]. \tag{3}
\]

Now choose σ=|ψ〉〈ψ|_(RA^L) to purify the input τ. The channel's genuine complementary output obeys S(E_p)=S(RB_p). Write S=S(τ) and

\[
\delta_p=S+S(E_p)-S(B_p)=I(R:E_p).
\]

Further depolarization is random unitary, so S(B_(p2))≥S(B_(p1)). Coherent information cannot increase under receiver postprocessing, so δ_(p2)≥δ_(p1). Combining these facts with (3),

\[
\boxed{0\le\delta_{p_2}-\delta_{p_1}
\le L[h_4(p_2)-h_4(p_1)]-[S(B_{p_2})-S(B_{p_1})]
\le L[h_4(p_2)-h_4(p_1)].} \tag{4}
\]

All references, all ranks and all correlations across the L physical sites are retained. At endpoint p_2=3/4 the result follows by continuity.

## 3. A qubit marginal of the genuine complementary channel

Use the four-dimensional Pauli environment with basis 0,x,y,z and Kraus operators K_0=√(1−p)I, K_a=√(p/3)σ_a. Its entries are

\[
(\mathcal N_p^c(\rho))_{ab}=\sqrt{q_aq_b}\operatorname{Tr}(\sigma_b\sigma_a\rho),
\quad\sigma_0=I.
\]

Let |Φ〉=(|00〉+|11〉)/√2. The vectors |e_a〉=(σ_a⊗I)|Φ〉 form an orthonormal basis of two qubits C,D. Apply the unitary T:|a〉_E↦|e_a〉_(CD), then trace out D. The partial trace identity

\[
\operatorname{Tr}_D|e_a\rangle\langle e_b|=\sigma_a\sigma_b/2
\]

gives, for ρ=(I+v·σ)/2,

\[
\begin{aligned}
\operatorname{Tr}_D T\mathcal N_p^c(\rho)T^\dagger
&=\frac12\left[I+\eta_f\,v\cdot\sigma\right],\\
\eta_f&=2\sqrt{p(1-p)/3}+2p/3.
\end{aligned}
\]

To verify the sign of the triplet term, for a≠b use Tr(σ_bσ_aρ)=−iε_(abk)v_k and σ_aσ_b=iε_(abk)σ_k, whose product is positive. Hence this is precisely N_(f(p))(ρ), where

\[
\boxed{f(p)=\frac{3-2p-2\sqrt{3p(1-p)}}4.} \tag{5}
\]

The equality is an equality of channels, so it remains true with an arbitrary reference and under tensor powers. For p∈[0,1/4], f(p)≥p; equality occurs at p=1/4. The discarded qubit is not given to Bob in the original task.

## 4. Folded leakage and the all-code entropy screen

Because N_(f(p)) is a physical marginal of the genuine complement,

\[
\delta_p=I(R:E_p)\ge I(R:B_{f(p)}).
\]

For the pure-reference input to N_f,

\[
I(R:B_f)=2S-\delta_f.
\]

Thus

\[
\boxed{\delta_p+\delta_f\ge2S.} \tag{6}
\]

For 0≤p≤1/4 define Δh(p)=h_4(f(p))−h_4(p)≥0 and ΔS_B=S(B_f)−S(B_p)≥0. Combining (4) and (6),

\[
2\delta_p+L\Delta h-\Delta S_B\ge2S,
\]

\[
\boxed{\delta_p\ge S-\frac L2\Delta h+\frac12\Delta S_B.} \tag{7}
\]

For t_p=S−2δ_p,

\[
\boxed{t_p\le\min\{S,\ L\Delta h-S-\Delta S_B\}
\le\min\{S,L\Delta h-S\}.} \tag{8}
\]

The first bound S uses nonnegativity of leakage. In particular max_τt_p≤LΔh/2, and directly I_c=S−δ_p≤LΔh/2. By the regularized coherent-information formula this gives Q(N_p)≤Δh/2. This is a generic single-letter upper bound from the proved mechanism, not an evaluated comparison against every prior upper bound.

At the actual p=1/5,

\[
f=(13-4\sqrt3)/20=0.30358983848\ldots,
\quad\Delta h=0.32789283877\ldots.
\]

The displayed decimals are descriptive only; the companion strict certificate brackets them with rational intervals.

For a joint flat input of K_n², L=2n and S=logrankP. Hence

\[
t_{K_n^2}(\pi_P)\le\min\{\log\operatorname{rank}P,
 2n\Delta h-\log\operatorname{rank}P\}. \tag{9}
\]

A candidate satisfying t_(K_n²)(π_P)>2b_n+h must therefore lie in the entropy window

\[
\boxed{2b_n+h<\log\operatorname{rank}P<2n\Delta h-2b_n-h.} \tag{10}
\]

The window is empty if b_n≥nΔh/2−h/2. There is no proof here that the actual b_n approaches that benchmark. Thus (10) is a nontrivial arbitrary-code screen, not closure of the regularization deficit H.

For a central-shell code, Round8's per-input transport inequalities can transfer (9), with explicit O(√n+logn) costs; no claim that a single exact-weight shell by itself forms a depolarizing semigroup is made.

## 5. Remaining mechanism

The slope estimates compare two noise levels for the SAME input. They do not compare a 2n input against optimally reselected n-site inputs. The unresolved quantity is the code-dependent slack in (4) and (6), including Bob entropy production and conditional mutual information lost when the environment is reduced to its clone. Turning those slacks into a local-score comparison would be a genuinely new step; discarding them gives only (8).

The root's proposal was checked by direct algebra and by the integer/Fraction certificate `certify_cyclic_entropy.py`. The certificate verifies the complementary-clone map at the actual algebraic p=1/5 and exact Pauli convolution, and supplies rigorous entropy intervals. Full all-n entropy reasoning is in Sections1–4.

## 6. General Pauli square-root Fourier marginal: established cloning structure

The following is a direct many-qubit version of the asymmetric Pauli-cloning Fourier transform in N. Cerf, *Asymmetric quantum cloning machines in any dimension*, J.Mod.Opt.47,187(2000), arXiv:quant-ph/9805024v2, SectionII-B Eq.(2.13), SectionII-C Eq.(2.18), and its Heisenberg-channel generalization in SectionIII. The formula is established cloning mathematics, not a new operator dictionary claimed here.

Let d=2^L and G=F_2^(2L), |G|=d². Use Hermitian Pauli representatives P_e and symplectic characters χ_t(e)=(−1)^[e,t]. Let q be any Pauli probability distribution, including correlated distributions. The Stinespring environment can be padded to the full |G|-dimensional label space, with zero-probability Kraus terms if needed. Identify its basis with maximally entangled operator vectors

\[
T|e\rangle=(P_e\otimes I)|\Phi_d\rangle\in C\otimes D,
\quad\dim C=\dim D=d.
\]

The output marginal clone channel C_q=Tr_D∘Ad_T∘N_q^c is diagonal in the Pauli basis. Specifically for each P_g,

\[
\boxed{C_q(P_g)=\theta_gP_g,\qquad
\theta_g=\sum_eq_e^{1/2}q_{e+g}^{1/2}.} \tag{11}
\]

Proof: the complement entries on input P_g are sqrt(q_eq_f)Tr(P_fP_eP_g). Only f=e+g survive. If P_eP_f=αP_g, then P_fP_e=α*P_g, so multiplying the trace by the operator partial trace P_eP_f/d cancels αα*=1. The result is (11). At g=0, θ_0=1.

The Fourier inverse of θ is a probability distribution:

\[
\begin{aligned}
q'_t&=\frac1{|G|}\sum_g\chi_t(g)\theta_g\\
&=\frac1{|G|}\sum_{e,f}\chi_t(e+f)\sqrt{q_eq_f}\\
&=\boxed{\frac1{|G|}\left|\sum_e\chi_t(e)\sqrt{q_e}\right|^2.}
\end{aligned}\tag{12}
\]

The final expression is nonnegative and sums to one by character orthogonality. Thus C_q=N_(q′) is a genuine Pauli channel. This is the concrete function–group–operator correspondence here: the square-root error amplitude, its symplectic Fourier transform, and a qubit/qudit marginal of the genuine coherent environment.

For q=(1−p,p/3,p/3,p/3), its normalized Fourier amplitudes are

\[
\beta_0=[\sqrt{1-p}+3\sqrt{p/3}]/2,
\quad\beta_a=[\sqrt{1-p}-\sqrt{p/3}]/2.
\]

Therefore q′=(1−f(p),f(p)/3,f(p)/3,f(p)/3). For p≤3/4 every β is nonnegative. Applying the normalized Fourier transform again returns the original nonnegative amplitude, so

\[
\boxed{f(f(p))=p\qquad(0\le p\le3/4).} \tag{13}
\]

For a generic Pauli distribution the Fourier amplitudes can have signs; taking their absolute values before another transform can destroy involutivity. Likewise the dual distribution need not be a convolutional degradation of q. One must establish that ordering separately before applying a noise-parameter slope argument.

For the exact-weight-k Pauli distribution on L qubits, with m=binom(L,k)3^k, (12) gives

\[
q'_t=\frac{[K_k^{(4)}(|t|)]^2}{4^Lm},
\quad K_k^{(4)}(r)=\sum_{j=0}^k(-1)^j3^{k-j}\binom rj\binom{L-r}{k-j}.
\tag{14}
\]

This follows because a weight-r character contributes −1 when summing the three nonidentity Pauli labels at an occupied site and +3 at an unoccupied site. Hence the character sum is the coefficient of z^k in (1+3z)^(L−r)(1−z)^r. Formula (14) is exact, including all code and reference systems. It is not a product-noise approximation. For a weight-one g, the same-weight overlap gives θ_g=2k/(3L); hence the dual's one-site nonidentity probability is 3/4−k/(2L), approximately0.65 when k≈L/5. This warns against treating the central-shell Fourier dual as the canonical p≈0.3036 dual.

## 7. Three exact nonnegative losses, with opposite tensor signs

Fix p≤1/4 and f=f(p)≥p. For a pure reference/input state define

\[
C_q=Lh_4(q)-S(E_q)=S(X|RB_q),
\]

\[
\kappa=C_f-C_p\ge0,\quad
\Delta_B=S(B_f)-S(B_p)\ge0.
\]

Under the Bell environment identification E_p≃CD with C=N_f output, define

\[
\mu=I(R:D|C)=\delta_p-I(R:C)
=\delta_p+\delta_f-2S\ge0.
\]

The last equality uses the same channel-marginal identity as (6). From the definitions,

\[
\delta_f-\delta_p=L\Delta h-\Delta_B-\kappa,
\quad\delta_p+\delta_f=2S+\mu.
\]

Solving,

\[
\boxed{t_p=L\Delta h-S-\Delta_B-\kappa-\mu,\qquad
I_c=\frac{L\Delta h-\Delta_B-\kappa-\mu}{2}.} \tag{15}
\]

This refinement was independently identified by the Round9 audit agent. It exhibits three genuine nonnegative losses discarded by the basic rank screen.

For an arbitrary correlated input across two blocks, write I_(Bq)=I(B_(q,1):B_(q,2)) and similarly I_(Eq). The excess of Δ_B over the sum of its marginal values is

\[
\Delta_B^{12}-\Delta_B^1-\Delta_B^2=I_{B_p}-I_{B_f}\ge0, \tag{16}
\]

because N_f is a local postprocessing of N_p. Likewise

\[
\kappa^{12}-\kappa^1-\kappa^2=I_{E_f}-I_{E_p}\ge0. \tag{17}
\]

For (17), choose a Stinespring dilation of N_f=N_r∘N_p. Discarding the second map's environment recovers N_p^c from an isometric extension of N_f^c, so N_p^c is a receiver postprocessing of N_f^c. Mutual-information data processing proves the sign, independently of the canonical choice of complementary basis.

In contrast,

\[
\begin{aligned}
\mu^{12}-\mu^1-\mu^2
&=I_{B_p}+I_{B_f}-I_{E_p}-I_{E_f}\\
&=-[I_{E_p}-I_{B_f}]-[I_{E_f}-I_{B_p}]\le0.
\end{aligned}\tag{18}
\]

Each bracket is nonnegative: E_p contains the f clone, while E_f contains the p clone by (13). Thus Δ_B and κ are strongly superadditive, whereas μ is strongly subadditive. The input entropy S is also subadditive. This sign separation identifies the possible cross-block mechanism: reduction of conditional environment information μ and input-entropy deficit can oppose the two positive entropy-production costs.

Define nonnegative actual-noise mutual-information defects

\[
\alpha=I_{B_p}-I_{B_f}\ge0,
\quad\gamma=I_{E_p}-I_{B_f}\ge0.
\]

Then the full cross-score identity is

\[
\boxed{t_{12}-t_1-t_2=I(A_1:A_2)+2\gamma-2\alpha.} \tag{19}
\]

Substituting definitions recovers the inherited identity I_A+2I_(Ep)−2I_(Bp). Consequently (15)–(19) are an informative physical decomposition, not a new estimate of that excess. The remaining mathematical task is a comparison between these defects and the local-reoptimization deficits.

A blanket μ-deficit o(n) statement is false for the actual singlet family, without any positive seed. Let |Φ_(d_n)〉 be maximally entangled between the two logical singlet halves, so the joint input is pure and μ^(12)=0, while each local input is π_n=I_(A_n)/d_n. Data processing relative to the full physical maximally mixed state gives

\[
S(E_q)\ge nh_4(q)-(n-\log d_n),\qquad S(B_q)\le n,
\]

\[
I_c(\pi_n,N_q^{\otimes n})\le n[2-h_4(q)]-\log d_n.
\]

Therefore

\[
\mu(\pi_n)=-I_c(\pi_n,N_p^n)-I_c(\pi_n,N_f^n)
\ge n[h_4(p)+h_4(f)-2]-4\log(n+1).
\tag{20}
\]

At p=1/5 the linear coefficient is0.4057340288…>0. Thus the μ deficit of this actual family is extensive. Its joint score is exactly zero, so it is a method obstruction, not a counterexample to H. Local reoptimization must retain the compensating marginal-score deficits.

## 8. Explicit central-shell transfer of the new rank window

Let K_n^0 be the central exact-weight shell and let H_n=H(Bin(n,1/5)). The inherited Round8 per-input transport theorem gives

\[
t_{(K_n^0)^2}(\rho)\le t_{K_n^2}(\rho)+2u_n+4H_n,
\quad u_n\le24\sqrt n,\quad H_n\le\log(n+1).
\]

Hence for every central flat code of rank D,

\[
\boxed{t_{(K_n^0)^2}(\pi_P)
\le\min\{\log D,\ 2n\Delta h-\log D+48\sqrt n+4\log(n+1)\}.} \tag{21}
\]

If its score exceeds2b_n^0+h, then

\[
2b_n^0+h<\log D<2n\Delta h-2b_n^0-h+48\sqrt n+4\log(n+1).
\tag{22}
\]

This uses a canonical same-input bound plus controlled central-shell transport. It does not assert a depolarizing semigroup relation between two exact-error shells.

## 9. Central-shell Fourier fluctuations occur on the n scale

The exact dual shell in (14) has radial distribution

\[
\Pr(R=r)=\frac{\binom Lr3^r[K_k^{(4)}(r)]^2}{4^L\binom Lk3^k}.
\]

Its first two moments can be computed without asymptotic approximations. For a fixed weight-one Pauli g,

\[
\theta_1=\frac{2k}{3L}.
\]

For a fixed weight-two Pauli g, maintaining the input weight requires either two nonzero→other-nonzero transitions (four possibilities) or one 0→nonzero transition and one nonzero→0 transition (two possibilities). Thus

\[
\theta_2=\frac4{9}\frac{k(k-1)}{L(L-1)}+
\frac2{3}\frac{k(L-k)}{L(L-1)}\quad(L\ge2).
\]

For the dual random Pauli label T let J_i=1_(T_i≠0). Character orthogonality gives

\[
J_i=\frac{3-\sum_{a=x,y,z}\chi_{a_i}(T)}4.
\]

Consequently

\[
\mathbb EJ_i=\frac34(1-\theta_1),\quad
\operatorname{Cov}(J_i,J_j)=\frac9{16}(\theta_2-\theta_1^2)\quad(i\ne j).
\]

Summing the means and covariances yields

\[
\boxed{\mathbb ER=\frac{3L}4-\frac k2,
\qquad\operatorname{Var}R=\frac{3L}{16}+\frac{3k(L-k)}8.} \tag{23}
\]

For k/L→1/5, the variance is (3/50)L²+O(L), whereas the canonical product dual N_(f(1/5))^L has variance f(1−f)L. Therefore a √L-width central-limit/Gaussian approximation of the shell-dual radial distribution is quantitatively wrong. This does not contradict the inherited O(√L) transfer for the full leakage: taking only one clone marginal can lose much more information than controlling the full environment entropy.

There is also an exact spin representation: the square-root shell amplitude is a symmetric Dicke vector on the two local label states |0〉 and |t〉=(|x〉+|y〉+|z〉)/√3. The local normalized Pauli Fourier transform acts on their span as

\[
\begin{pmatrix}1/2&\sqrt3/2\\\sqrt3/2&-1/2\end{pmatrix}.
\]

Its collective action produces the Krawtchouk radial amplitudes. The large variance of a rotated number/Dicke state is therefore structural. Any CV/Hermite approximation must control this actual broad distribution and the full relative spectrum, rather than importing a canonical product-state fluctuation scale.
