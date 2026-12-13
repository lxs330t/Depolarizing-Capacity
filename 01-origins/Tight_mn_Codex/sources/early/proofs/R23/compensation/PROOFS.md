# Round 23 B: signed information, paid flags, and the cost of degradable structure

All logarithms are base two unless `ln` is written. This file uses the frozen model in `../TARGET.md`. The new all-block structural theorem is B23.6: a flag correlated only with the actual physical Pauli error must contain a positive linear amount of information to make the complete-singlet channel degradable, uniformly on every compact noise interval inside `(0,1/4)`. It includes nonorthogonal quantum flags and an explicit approximate version. This narrows a possible simplification route; it is **not** an upper bound on the actual `G_n` or its tail. The other positive interface, B23.3, applies A's paid-conditioning theorem to the signed two-block gain.

The proofs use the full reference and a complete complementary channel. Changes between Stinespring dilations below are fixed environment isometries, never a replacement of the reference by the environment. Analysis outcomes are not free resources for the original protocol.

## B23.1. The actual scalar-effect flag class

Let `A` be any fixed legal subspace of `n` physical qubits, with isometric embedding `V`, and let

\[
 F_w(\rho)=\sum_{P\in\mathcal P_n}w_PPV\rho V^\dagger P^\dagger,
 \qquad
 W_w=\sum_P\sqrt{w_P}\,PV\otimes|P\rangle_E.
 \tag{B1}
\]

Here `P_n={I,X,Y,Z}^n` is the physical Pauli label set, with phases suppressed. For the actual channel, `w_P=(1-p)^{n-|P|}(p/3)^{|P|}`. A stochastic error flag is a kernel `kappa(j|P)`. Its efficient bath filter is

\[
 C_j=\sum_P\sqrt{\kappa(j\mid P)}|P\rangle\langle P|,
 \quad
 q_j=\sum_Pw_P\kappa(j\mid P),
 \quad
 \nu_j(P)=q_j^{-1}w_P\kappa(j\mid P).
 \tag{B2}
\]

The input effect is exactly

\[
 W_w^\dagger(I_B\otimes C_j^\dagger C_j)W_w=q_jI_A.
 \tag{B3}
\]

Consequently the branch input remains the original `rho`, even if it has an arbitrary quantum reference. The SAME normalized branch Stinespring isometry gives the receiver channel `F_{nu_j}` and its full complement. In particular, the branch complement keeps the Pauli coherences inside the conditional law. For a whole sequential diagonal transcript, the product of the diagonal filters is again (B2); it can be charged once.

For the cq output `JRB` and a purifier `R` of `rho`, put

\[
 \mathcal P^J(\rho)=2I(J:R\mid B).
 \tag{B4}
\]

The ordinary term `I(J:R)` vanishes by (B3). Direct entropy subtraction, using `S(E_j)=S(RB_j)`, gives

\[
 t_{F_w}(\rho)=\sum_jq_jt_{F_{\nu_j}}(\rho)-\mathcal P^J(\rho),
 \qquad 0\le\mathcal P^J(\rho)\le2H(J).
 \tag{B5}
\]

With an untouched quantum boundary `C`, `R` purifying `CA`, the analogous helper score instead has the correction

\[
 \mathcal P_R^J-\mathcal P_C^J
 =2[I(J:R\mid B)-I(J:C\mid B)].
 \tag{B6}
\]

There is no positivity claim for (B6). The efficient-filter and quantum-boundary derivations are given in A23.1; (B3) specializes them to a real physical error flag.

## B23.2. Exact signed interaction under local error flags

Take a product channel `F_1 tensor F_2`, an arbitrary joint input `tau`, and independent local flags of the form (B2). The two flag probabilities are `q_j r_k`, independent of `tau`. Write the interaction

\[
 \Xi_F(\tau):=
 t_{F_1\otimes F_2}(\tau)-t_{F_1}(\tau_1)-t_{F_2}(\tau_2)
 =I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
 \tag{B7}
\]

Let `E_i'` denote the result of the LOCAL efficient instrument with its classical outcome retained; for an orthogonal partition this is just pinching the complete physical bath. Define

\[
 \begin{aligned}
 U_B&=I(B_1J_1:B_2J_2)-I(B_1:B_2),\\
 C_E&=I(E_1:E_2)-I(E_1':E_2').
 \end{aligned}
 \tag{B8}
\]

Both quantities are nonnegative by local data processing. The scalar effects also imply that each local flag is independent of the entire remote block and that `J_1,J_2` are independent. Entropy expansion therefore gives

\[
 \begin{aligned}
 I(B_1J_1:B_2J_2)
 &=\sum_{j,k}q_jr_k I(B_1:B_2)_{j,k},\\
 I(E_1':E_2')
 &=\sum_{j,k}q_jr_k I(E_1:E_2)_{j,k}.
 \end{aligned}
 \tag{B9}
\]

For example, the two marginal flag entropies in the first line cancel the joint flag entropy; the `B_1` marginal conditioned on `j,k` depends only on `j`, because the remote channel is trace preserving. The same argument holds for the bath with its flag included. It follows exactly that

\[
 \boxed{
 \Xi_F(\tau)-\sum_{j,k}q_jr_k\Xi_{F_{1,j},F_{2,k}}(\tau)
 =2U_B+2C_E\ge0.}
 \tag{B10}
\]

The receiver term has the useful equivalent form

\[
 U_B=I(J_1J_2:B_1B_2)-I(J_1:B_1)-I(J_2:B_2).
 \tag{B11}
\]

Applying (B5) to the joint and the two marginals gives the same sign identity in leakage language:

\[
 \mathcal P^{J_1}(\tau_1)+\mathcal P^{J_2}(\tau_2)
 -\mathcal P^{J_1J_2}(\tau)=2(U_B+C_E).
 \tag{B12}
\]

In particular,

\[
 0\le\Xi_F-\mathbb E\Xi_{\rm branch}
 \le2[H(J_1)+H(J_2)].
 \tag{B13}
\]

This sign matters. A joint decoder can save part of the cost of learning the noise, and the local bath instrument can remove correlated coherence. These are positive sources of joint advantage. Neither is an automatic negative compensation term. Equation (B13) pays a low-entropy WHOLE flag, but does not bound the interaction remaining inside its branches.

### B23.2a. The same favorable sign is universal for product matched cuts

The scalar-effect hypothesis is needed for (B9)–(B10), but the nonnegative price DEFECT has a stronger general form. Take ANY local efficient matched bath cuts, including coherent effects. Copy the local analysis outcome into two registers so that a complete isometry is

\[
 U_i|\psi\rangle
 =\sum_j[(I_{B_i}\otimes C_{i,j})W_i|\psi\rangle]
 \otimes|j\rangle_{J_i}\otimes|j\rangle_{K_i},
 \quad E_i'=E_{i,\mathrm{res}}K_i.
 \tag{B13a}
\]

Padding residual spaces by fixed isometries if necessary makes this notation literal. The state on `R_i B_i J_i` is the actual cq post-cut state. `E_i'` is its COMPLETE complementary output. Put `L_i=B_i E_i'`, the complementary output of the outcome-only channel `A_i -> J_i`. For a purifier of a legal input, purity gives

\[
 \begin{aligned}
 \mathcal P_i(\rho_i)
 &=I(R_i:J_i)+2I(R_i:J_i\mid B_i)\\
 &=I(\rho_i,\mathcal J_i)
 +2S(J_i\mid B_i)+2S(J_i\mid E_i'),
 \end{aligned}
 \tag{B13b}
\]

where `I(rho,Jchannel)=S(rho)+S(J)-S(L)` denotes channel mutual information. In the second line the two conditional entropies may separately be negative or positive. Their sum is the nonnegative CMI; no individual term is discarded.

Use the product isometry `U_1 tensor U_2` on an arbitrary joint input `tau`. All mutual informations below refer to this SAME induced state. Entropy expansion now yields the exact decomposition

\[
 \begin{aligned}
 &\mathcal P_1(\tau_1)+\mathcal P_2(\tau_2)
 -\mathcal P_{12}(\tau)\\
 &=\underbrace{I(A_1:A_2)+I(J_1:J_2)-I(L_1:L_2)}_{D_{\rm out}}\\
 &\quad+2\underbrace{[I(B_1J_1:B_2J_2)-I(B_1:B_2)]}_{D_B}\\
 &\quad+2\underbrace{[I(J_1E_1':J_2E_2')-I(E_1':E_2')]}_{D_E}.
 \end{aligned}
 \tag{B13c}
\]

Each bracket has a definite sign. `A_i -> L_i` is a local CPTP map, so `I(L_1:L_2)<=I(A_1:A_2)` and `D_out>=I(J_1:J_2)>=0`. Tracing out `J_i` locally proves `D_B,D_E>=0`. Thus

\[
 \boxed{
 0\le\mathcal P_1(\tau_1)+\mathcal P_2(\tau_2)-\mathcal P_{12}(\tau)
 \le3[H(J_1)+H(J_2)].}
 \tag{B13d}
\]

The upper bound follows from `P_i<=3H(J_i)` and `P_12>=0`; it keeps the actual input-dependent flag distributions. This proves POINTWISE subadditivity of the matched-cut price, without assuming that the posterior channels are the original channels or that joint branch inputs are independent. For scalar Pauli flags, (B12) identifies the same price defect more specifically as `2(U_B+C_E)` and improves the coefficient from three to two. The theorem does not cover a single COHERENT GLOBAL cut that fails to factor across the blocks.

C23's concavity/Bregman formula supplies a further exact dictionary. The expression (B13b) is concave in the input: channel mutual information is concave, and the two conditional entropies are concave in their channel-output states. The first assertion can be checked directly on any input ensemble: its concavity difference is `chi_A+chi_J-chi_L>=0`, since data processing gives `chi_L<=chi_A`. Extend the nonnegative function homogeneously to positive inputs and let `L_beta=grad P(beta)` at a faithful reference. Fixed output supports are understood for the logarithms. Concavity and homogeneity imply

\[
 L_\beta\ge0,\quad
 \mathfrak B_{\mathcal P}(\rho\Vert\beta)
 :=\operatorname{Tr}(\rho L_\beta)-\mathcal P(\rho)\ge0.
 \tag{B13e}
\]

For example, superadditivity of a concave homogeneous function gives
`P(beta+sX)>=P(beta)+sP(X)` for `X>=0`; differentiation implies `Tr(X L_beta)>=P(X)>=0`, proving positivity. At a PRODUCT reference the modular logarithms split, so

\[
 L_{\beta_1\otimes\beta_2}
 =L_{\beta_1}\otimes I+I\otimes L_{\beta_2}.
 \tag{B13f}
\]

The exact signed Bregman tensorization remainder is consequently

\[
 \boxed{
 \mathfrak B_{\mathcal P_{12}}(\tau\Vert\beta_1\otimes\beta_2)
 -\sum_{i=1}^2\mathfrak B_{\mathcal P_i}(\tau_i\Vert\beta_i)
 =D_{\rm out}+2D_B+2D_E\ge0.}
 \tag{B13g}
\]

C23 also resolves each individual Bregman remainder into actual relative-entropy DPI deficits; no branch ceiling is used here. These identities clarify an obstacle: product-cut logical prices systematically favor the joint input relative to two marginal comparisons. Their sign alone supplies no negative payment for the unknown joint gain. A new restriction using the actual weighted channel, not merely the general information identities, remains necessary. With an untouched quantum boundary the correction is still `P_R-P_C`; subtracting two such subadditivity statements does not give a sign.

## B23.3. Paid two-block gain and external local reoptimization

Let `a=max_rho t_F(rho)` and `b=max_tau t_(F tensor F)(tau)` on the actual single and product input domains; `G=b-2a`. For the branch channels define

\[
 a_j=\max_\rho t_{F_j}(\rho),\quad
 b_{jk}=\max_\tau t_{F_j\otimes F_k}(\tau),\quad
 \bar a=\sum_jq_ja_j,\quad
 \bar b=\sum_{j,k}q_jq_kb_{jk},\quad
 \bar G=\bar b-2\bar a.
 \tag{B14}
\]

The branch domain is the SAME entire legal input space, not the support of an assumed branch optimizer. Let `alpha` and `tau` be independent exact local and joint root optimizers. Put

\[
 L=\bar a-a,\quad J=\bar b-b,
 \quad d_j=a_j-t_{F_j}(\alpha),
 \quad d_{jk}=b_{jk}-t_{F_j\otimes F_k}(\tau).
 \tag{B15}
\]

All `d` are nonnegative. The actual matched identities give

\[
 \boxed{
 L=\mathbb E_jd_j+\mathcal P^J(\alpha),
 \quad
 J=\mathbb E_{j,k}d_{jk}+\mathcal P^{J_1J_2}(\tau),
 \quad
 \bar G-G=J-2L.}
 \tag{B16}
\]

These are external comparisons: no marginal of the joint optimizer is assumed optimal. In particular, (B16) retains ceiling inflation, regret, and logical price together, with their actual signs.

For completeness, the needed quantitative transport from A23.3–4 is

\[
 \begin{gathered}
 \mathcal I=I(P:J)=\sum_jq_jD(\nu_j\Vert w),\\
 \phi(x)=h_2(\min\{x,3/4\})+
 \min\{x,3/4\}\log_2 3,\\
 \varepsilon_n(J)=2n\phi\!\left(\sqrt{\frac{\ln2\,\mathcal I}{2n}}\right),\\
 \sum_jq_j\sup_\rho|t_{F_j}(\rho)-t_F(\rho)|
 \le\varepsilon_n(J).
 \end{gathered}
 \tag{B17}
\]

The proof maximally couples conditional Pauli words to the true product law, obtains expected Hamming distance at most `sqrt(n ln(2)D/2)`, and bounds the physical displacement entropy by `n phi(distance/n)`. A controlled physical unitary with the displacement retained preserves `I(R:B Delta)`. Removing its classical flag changes `I(R:B)` by at most its entropy; since `t=2I(R:B)-3S(rho)`, this yields (B17), with the full true bath score. The complete derivation, including saturation of `phi`, is A23.3. It is the Round 18 displacement mechanism, adapted to arbitrary flags.

The same argument on the two blocks, with `2n` physical qubits and two independent flags of information `2 I`, has cost `2 epsilon_n`. Maximizing only after the uniform bounds in (B17) proves

\[
 0\le L\le\varepsilon_n(J),\qquad
 0\le J\le2\varepsilon_n(J),\qquad
 \boxed{|G-\bar G|\le2\varepsilon_n(J).}
 \tag{B18}
\]

Moreover the SAME exact root joint input satisfies

\[
 \mathbb E_{j,k}d_{jk}+\mathcal P^{J_1J_2}(\tau)
 \le2\varepsilon_n(J),
 \quad
 \Pr\{d_{jk}\ge un\}\le\frac{2\varepsilon_n(J)}{un}\quad(u>0).
 \tag{B19}
\]

Thus a low-information cut forces simultaneous average near-optimality for its actual conditional channels. It does not allow independent inputs in the original problem. In general neither local nor joint regrets can be paid by a root Bayesian input divergence alone; full Pauli revelation has scalar effects and zero input tilt but can have extensive regret (C23).

If `H(J_n)<=c log(n+1)`, the normalized cost is
`epsilon_n/n=O(n^(-1/2)(log n)^(3/2))`, explicitly dyadically summable. Hence, defining the conditional-gain tail by the actual flag law at every scale,

\[
 \left|T_G(n,p)-\sum_{r\ge0}
 \frac{\bar G_{2^rn}(p)}{2^{r+1}n}\right|
 \le\sum_{r\ge0}\frac{\varepsilon_{2^rn}(J_{2^rn})}{2^rn}.
 \tag{B20}
\]

The right side is explicit and tends to zero. The conditional gains on the left are STILL unknown. Fixed Pauli-weight shell versions, with sharper costs, were already proved in Round 18; (B20) is not counted as a new fixed-weight reduction or a closure of the gain tail.

## B23.4. The classical information cost of reducing bath dimension

Now specialize to the COMPLETE physical singlet `A_n=M_(n,0)`. Set

\[
 d_n=\dim A_n=\frac1{n/2+1}{n\choose n/2},\quad
 \Lambda_n=\log_2\frac{2^n}{d_n},\quad
 h_4(p)=h_2(p)+p\log_2 3.
 \tag{B21}
\]

In particular `Lambda_n=O(log n)`; for an elementary bound, the central binomial coefficient is at least `2^n/(n+1)`, so
`Lambda_n<=log_2[(n+1)(n/2+1)]`.

Let `omega=I_A/d_n`, `omega_phys=V omega V^dagger`, and `pi=I_(2^n)/2^n`. Then

\[
 D(\omega_{\rm phys}\Vert\pi)=\Lambda_n.
 \tag{B22}
\]

For ANY conditional Pauli law `nu_j`, take the full physical Pauli complementary channel before restriction to `A_n`. At `pi`, Pauli orthogonality gives its bath state `diag(nu_j)`. At `omega_phys`, its diagonal is still `nu_j`. Relative entropy therefore takes the exact form

\[
 D(F_{\nu_j}^c(\omega)\Vert\operatorname{diag}\nu_j)
 =H(\nu_j)-S(F_{\nu_j}^c(\omega)).
 \tag{B23}
\]

Data processing in (B22) yields

\[
 S(F_{\nu_j}^c(\omega))\ge H(\nu_j)-\Lambda_n.
 \tag{B24}
\]

Zero-probability labels are omitted; all supports remain matched. The bath output rank is at most the Choi/Kraus rank `r_j` of the branch channel, hence `log r_j>=S(F_{nu_j}^c(omega))`. Averaging (B24) proves the exact information-dimension tradeoff

\[
 \boxed{
 \mathbb E_j\log_2 r_j
 \ge n h_4(p)-I(P:J)-\Lambda_n.}
 \tag{B25}
\]

In particular, all branches having polynomial Kraus rank would require linear error information. This does not rule out a compact mathematical representation of exponentially large matrices. It also does not rule out channels of large Kraus rank with another tractable structure. The next theorem treats degradability separately and allows quantum flags.

## B23.5. Quantum error flags: a dimension-free coherent-information payment

For arbitrary finite-dimensional states `sigma_P` on a flag `F`, possibly mixed and nonorthogonal, consider the WHOLE flagged extension

\[
 \widehat K(\rho)=\sum_P w_PPV\rho V^\dagger P^\dagger\otimes\sigma_P^F.
 \tag{B26}
\]

Discarding `F` gives the actual `K`. Define its classical–quantum error information

\[
 \mathcal I_F=I(P:F)
 =S\!\left(\sum_Pw_P\sigma_P\right)-\sum_Pw_PS(\sigma_P).
 \tag{B27}
\]

For any input `rho` and a purifier `R`, introduce the latent classical error `P`. Conditional on `P`, its `RB` state is independent of `F`. Thus `F <- P -> RB` is an exact quantum Markov chain. Since `I_c(K,rho)=-S(R|B)`,

\[
 \begin{aligned}
 I_c(\widehat K,\rho)-I_c(K,\rho)
 &=I(R:F\mid B)\\
 &=I(RB:F)-I(B:F)\\
 &\le I(RB:F)\le I(P:F)=\mathcal I_F.
 \end{aligned}
 \tag{B28}
\]

The final inequality is data processing from the latent `P` to `RB`. It is valid for globally correlated flag encodings of an entire `n`-site error word. No assumption about flag orthogonality, product flags, root optimizer, or environment dimension enters.

Suppose `hat K` is degradable. For a complete dilation with output `BF` and bath `E_hat`, a degrading map sends `BF` to `E_hat`. Purity and data processing give

\[
 2I_c(\widehat K,\rho)
 =I(R:BF)-I(R:\widehat E)\ge0.
 \tag{B29}
\]

Combining (B28)–(B29), for EVERY legal input,

\[
 \boxed{\mathcal I_F\ge-I_c(K,\rho).}
 \tag{B30}
\]

This concerns the WHOLE extension, rather than requiring every conditional channel in a classical flag to be degradable. The distinction avoids an incorrect branchwise inference.

There is a robust version without a hidden bath-dimension factor. Suppose a CPTP map `D:BF -> E_hat` has recovery error at this particular purified input

\[
 \frac12\|\rho_{R\widehat E}
 -(\mathrm{id}_R\otimes D)(\rho_{RBF})\|_1\le\epsilon\le1,
 \qquad r=\operatorname{rank}\rho.
 \tag{B31}
\]

A half-diamond error at most `epsilon` implies (B31). Both states in (B31) have the same `R` marginal. Winter's conditional entropy bound, on the measured subsystem `R` of dimension `r`, is

\[
 |S(R\mid\widehat E)_\theta-S(R\mid\widehat E)_{\theta'}|
 \le2\epsilon\log_2r+g(\epsilon),\qquad
 g(\epsilon)=(1+\epsilon)h_2\!\left(\frac\epsilon{1+\epsilon}\right).
 \tag{B32}
\]

Writing `E_hat'` for the degraded output, data processing and (B32) imply

\[
 \begin{aligned}
 I(R:\widehat E)-I(R:BF)
 &\le I(R:\widehat E)-I(R:\widehat E')\\
 &\le2\epsilon\log_2r+g(\epsilon).
 \end{aligned}
 \tag{B33}
\]

Consequently

\[
 \boxed{\mathcal I_F
 \ge-I_c(K,\rho)-\epsilon\log_2r-\tfrac12g(\epsilon).}
 \tag{B34}
\]

Only the input reference dimension appears. The entire true environment remains present, with no estimate involving its dimension or smallest eigenvalue. The use of Winter's bound is precisely Lemma 2 of arXiv:1507.07775; the assumptions match (B31).

## B23.6. A uniform all-noise, all-block linear information obstruction

Fix a compact interval `I=[p_-,p_+]` with `0<p_-<=p_+<1/4`. Define explicit constants

\[
 \delta_I=\left(\frac{4p_-}{3}\right)^4,\qquad
 C_I=\log_2\frac{16}{\delta_I},\qquad
 q_I=2^{-(C_I+1)/\delta_I}>0.
 \tag{B35}
\]

Choose any two orthonormal vectors `|0>,|1>` of the COMPLETE four-spin singlet `A_4` (which has dimension two), and set

\[
 \rho_q=(1-q)|0\rangle\langle0|+q|1\rangle\langle1|.
 \tag{B36}
\]

We first prove, uniformly for every `p in I`,

\[
 \boxed{I_c(K_{4,p},\rho_{q_I})\le-q_I.}
 \tag{B37}
\]

The physical one-qubit channel has the exact replacement decomposition

\[
 \mathcal N_p=(1-r)\operatorname{id}+r\mathcal R_2,
 \quad r=\frac{4p}{3},\qquad
 \mathcal R_2(X)=\operatorname{Tr}(X)I_2/2.
 \tag{B38}
\]

Taking four tensor factors and then the actual embedding gives a legitimate channel decomposition

\[
 K_{4,p}=\delta_I\mathcal R_{16}
 +(1-\delta_I)\mathcal L_p,
 \qquad \mathcal R_{16}(X)=\operatorname{Tr}(X)I_{16}/16,
 \tag{B39}
\]

where `L_p` is CPTP. Indeed the all-replacement term has coefficient `(4p/3)^4>=delta_I`, and any surplus can be retained in `L_p`. The input of `R_16` here is the logical two-dimensional singlet; its output is the physical sixteen-dimensional Bob system.

Let `B_a=K(|a><a|)` and `E_a=K^c(|a><a|)`. They have equal entropies because each arises from a pure channel input. Define the binary ensemble Holevo informations

\[
 \chi_B=S((1-q)B_0+qB_1)-(1-q)S(B_0)-qS(B_1),
 \tag{B40}
\]

and similarly `chi_E`. It follows EXACTLY that

\[
 I_c(K,\rho_q)=\chi_B-\chi_E.
 \tag{B41}
\]

From (B39), `B_0>=delta_I I_16/16`; hence

\[
 \begin{aligned}
 \chi_B
 &=qD(B_1\Vert B_0)-D((1-q)B_0+qB_1\Vert B_0)\\
 &\le qD(B_1\Vert B_0)
 \le q\log_2(16/\delta_I)=qC_I.
 \end{aligned}
 \tag{B42}
\]

The environment lower bound retains the complete true bath. Choose a Stinespring dilation of the channel decomposition (B39), with the mixture label stored coherently in its bath. This is a dilation of the SAME actual channel and is related to its minimal complement by a fixed environment isometry. Dephase that bath label as an analysis map. In the replacement branch, a dilation is

\[
 |a\rangle_A\longmapsto
 |\Phi_{16}\rangle_{BB'}\otimes|a\rangle_{A'},
 \tag{B43}
\]

so the replacement bath contains the ENTIRE input, along with `I_(B')/16`. The classical mixture label has probability `delta_I` independently of the input. Local data processing of the binary Holevo information, followed by block-diagonal entropy evaluation, therefore gives

\[
 \chi_E\ge\delta_I h_2(q)
 +(1-\delta_I)\chi_{\mathcal L_p^c}\ge\delta_I h_2(q).
 \tag{B44}
\]

No decoder is given this label. Equation (B44) is only a lower bound on information ALREADY present in the true bath. Combining (B41)–(B44), and using `h_2(q)>=q log_2(1/q)`, yields

\[
 I_c(K_{4,p},\rho_q)
 \le q[C_I-\delta_I\log_2(1/q)].
 \tag{B45}
\]

The choice (B35) proves (B37). The constant is very small and is not proposed as a numerically sharp bound; its strict positivity and parameter-uniform explicitness are what this structural argument needs.

For general even `n`, let `m=floor(n/4)`. Tensor `m` copies of (B36), and for `n=4m+2` tensor one fixed pure two-spin singlet. Every tensor factor is spin zero, so the resulting physical state lies in the COMPLETE `A_n`. Denote its logical state by `Omega_n`; this is a legal subspace inclusion, not the false identification `A_4^tensor m=A_n`. Its rank is `2^m`. Physical product noise and product input imply

\[
 I_c(K_{n,p},\Omega_n)
 =m I_c(K_{4,p},\rho_{q_I})+0
 \le-mq_I.
 \tag{B46}
\]

Apply (B30) to this actual legal input. For ANY global quantum error flag of the form (B26),

\[
 \boxed{
 \widehat K_{n,p}\text{ degradable}
 \quad\Longrightarrow\quad
 I(P:F)\ge\lfloor n/4\rfloor q_I,
 \qquad p\in I.}
 \tag{B47}
\]

For approximate degradability satisfying (B31) on this witness, (B34) instead gives

\[
 \boxed{
 I(P:F)\ge m(q_I-\epsilon)-\tfrac12g(\epsilon).}
 \tag{B48}
\]

In particular any error-controlled flagged extension whose degrading error tends to zero requires positive linear Holevo information, uniformly on `I`. Since a cq Holevo information is at most `S(F)<=log dim F`, no sublinear-entropy or polynomial-dimensional flag of this type can make these channels exactly degradable, or asymptotically degradable with vanishing error. Classical stochastic flags are included by taking `sigma_P=sum_j kappa(j|P)|j><j|`. Hadamard channels are a subclass of degradable channels, so the same restriction applies to that proposed simplification.

There is also a probability-one branch version. For a classical stochastic error flag `J`, the extension is

\[
 \widehat K_J(\rho)=\sum_jq_jF_j(\rho)\otimes|j\rangle\langle j|.
 \tag{B48a}
\]

A complete complement may be chosen as `direct_sum_j q_j F_j^c(rho)`: the receiver's orthogonal flag kills cross-flag coherences when the receiver is traced out. Suppose a set of branches of total probability at least `1-eta` has half-diamond degrading errors `epsilon_j`. Measuring the output `J`, applying its branch degrader, and writing a matching environmental flag gives a whole-channel degrader with half-diamond error at most

\[
 e=\min\{1,\eta+\sum_{j\ \mathrm{good}}q_j\epsilon_j\}.
 \tag{B48b}
\]

On a bad branch any replacement map suffices; the half-distance between two states is at most one. Convexity of the trace norm proves (B48b), uniformly with arbitrary references. Thus

\[
 I(P:J)\ge m(q_I-e)-\tfrac12g(e).
 \tag{B48c}
\]

If `I(P:J)=o(n)`, it is impossible for a probability-one set of branches to become degradable, or to have vanishing mean degrading error. This remains a restriction on the error-flag simplification class, not a statement that the original residual gain is extensive.

The theorem does not forbid a tensor description with exponentially large TOTAL flag dimension, a different analytically tractable class, or useful degradable extensions with a linear flag information budget. It does not cover arbitrary coherent extensions that are not of the error-controlled form (B26). Most importantly, it does not establish the additivity of `t=2I_c-S` even for a degradable extension.

## B23.7. The stronger high-noise flat-input bound and its exact limitation

For the flat complete-singlet input `omega`, (B23) without a flag gives

\[
 S(K^c\omega)\ge nh_4(p)-\Lambda_n.
 \tag{B49}
\]

Since Bob has `n` qubits,

\[
 I_c(K,\omega)\le n[1-h_4(p)]+\Lambda_n.
 \tag{B50}
\]

Thus any degradable quantum error-flag extension also satisfies

\[
 \boxed{I(P:F)\ge n[h_4(p)-1]-\Lambda_n.}
 \tag{B51}
\]

The derivative `h_4'(p)=log_2[3(1-p)/p]` is positive on `(0,1/4)`. Since `h_4(0)=0` and `h_4(1/4)>1`, there is a unique `p_hash` in this interval with `h_4(p_hash)=1`. The flat bound is linear on every compact interval strictly above that root. A numerical approximation to the root is optional and is not used in the proof. In this range (B51) is much stronger quantitatively than (B47).

The limitation of the flat witness can also be proved, rather than guessed. A mixture of physical unitaries has output entropy at least the input entropy, so

\[
 n-\Lambda_n\le S(K\omega)\le n.
 \tag{B52}
\]

The environment diagonal is the true `w`, hence dephasing gives `S(K^c omega)<=n h_4(p)`. Together with (B49),

\[
 \boxed{
 |I_c(K,\omega)-n[1-h_4(p)]|\le\Lambda_n.}
 \tag{B53}
\]

Consequently the flat-input negativity argument cannot yield a positive linear cost at a fixed noise below `p_hash`: its coherent information there is positive for all sufficiently large `n`. This is a limitation of that witness, not a quantum-capacity threshold. The near-pure tiled witness (B46) bypasses it and proves (B47) throughout the stated compact noise interval.

## B23.8. What remains unproved for the actual gain tail

The actual completed steps are: exact signed flag interaction (B10), an external local-regret and joint-regret ledger (B16), explicitly paid low-information conditioning (B18)–(B20), the average Kraus-rank information tradeoff (B25), and the all-noise obstruction to cheaply producing degradable structure (B47)–(B48). None is an effective estimate on the residual conditional joint gains or the actual signed shuffle class average.

The first missing physical inequality remains a COMMON-ROOT signed compatibility bound: the actual conditional joint benefit must be paid by true logical leakage plus external local reoptimization, with an explicit sublinear, dyadically summable whole-slab cost. The operators must stay inside their actually reachable matched conditional channels; one cannot use only covariance, low label entropy, nonanticipativity, or a replacement of a fresh-input shuffle score by a composed-channel score. A23.8 supplies a new actual conjugacy-class reduction for the fresh-input shuffle; that requires its own new signed information theorem. The Pauli-flag theorem above must not be silently applied to that different functional.

Accordingly `T_G` and the final tight `m/n` remain **OPEN**. These results restrict and clarify a proof route, rather than converting the remaining structural inequality into a numerical calculation.

## Verification scope

`verify_compensation.py` constructs the actual complete four-spin singlet and physical weighted Pauli Kraus operators. It checks (i) scalar effects and retained coherent baths for classical flags, (ii) the matched score identity, (iii) the information-dimension inequality, (iv) the exact quantum-flag coherent-information gain and its Holevo upper bound, (v) the actual replacement-channel component and binary-ensemble entropy ledger. It samples several noise parameters; its floating residuals are diagnostics, not optimizer, capacity, or all-block certificates. The analytic proofs above establish the all-block claims. The extremely small explicit `q_I` in (B35) is manipulated logarithmically in the verifier rather than underflowed or falsely tested by floating entropy subtraction.
