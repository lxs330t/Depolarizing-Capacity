# C: lawful local comparison, averaged noise control, and complete shifted fusion

All entropies and logarithms are base two unless `ln` is written. The physical channel is the frozen total-Pauli-probability channel. Statements below are classified. No final tight capacity is claimed.

## C1. Exact finite-block regularity in entropy coordinates [rederived]

Let `h(p)=h_4(p)=h_2(p)+p log_2 3`. For any fixed physical L-qubit input rho, use the same canonical Pauli Stinespring and the same physical maximally mixed reference. Define

\[
D_B(p)=D(N_p^{\otimes L}(\rho)\Vert I/2^L),\quad
D_E(p)=D(N_p^{c\otimes L}(\rho)\Vert \operatorname{diag}(w_p^{\otimes L})).
\]

The diagonals of the environment state are the actual Pauli weights, independent of rho. Consequently

\[
D_E=Lh(p)-S(E_p),\quad D_B=L-S(B_p),\quad
\ell_p=S(\rho)+Lh(p)-L-D_E(p)+D_B(p). \tag{C1}
\]

For `p<q<3/4`, the real composition `N_q=N_r N_p` gives Bob degradation, so D_B(q)<=D_B(p). A concatenated Stinespring shows that the complete complement at q can be degraded to the complete complement at p. This same map sends the environment output of the maximally mixed input to the corresponding earlier reference, so D_E(q)>=D_E(p). Also I(R:E_q)>=I(R:E_p) by Bob degradation and pure-state complementarity. Hence

\[
0\le\ell_q-\ell_p\le L[h(q)-h(p)],\qquad
0\le t_p(\rho)-t_q(\rho)\le2L[h(q)-h(p)]. \tag{C2}
\]

Taking maxima over any FIXED lawful input domain preserves these inequalities. In particular

\[
0\le a_n(p)-a_n(q)\le2n[h(q)-h(p)],\quad
0\le b_n(p)-b_n(q)\le4n[h(q)-h(p)]. \tag{C3}
\]

Both differences `b_n(p)-b_n(q)` and `2a_n(p)-2a_n(q)` belong to the SAME interval `[0,4n(h(q)-h(p))]`. Subtract them, rather than adding their absolute bounds:

\[
\boxed{|G_n(p)-G_n(q)|\le4n|h(p)-h(q)|.} \tag{C4}
\]

Thus `g_n(x)=G_n(h^{-1}(x))/n` is nonnegative and 4-Lipschitz on every compact subinterval of `(0,3/4)`. Nonnegativity follows from lawful product inputs. No Q or asymptotic convergence is used.

## C2. An effective NOISE-AVERAGED bridge implies a pointwise all-p bridge [conditional theorem]

Let `I` be a compact interval strictly inside a larger compact `J` inside `(0,1/4)`. Write

\[
d=\operatorname{dist}(h(I),\partial h(J))>0.
\]

Suppose an independently proved physical estimate gives a known epsilon_n>=0 with

\[
\int_J G_n(p)h'(p)\,dp\le n\varepsilon_n. \tag{C5}
\]

For any `x in h(I)` and `0<r<=d`, C4 implies `g_n(y)>=g_n(x)-4|y-x|`. Integrate over `[x-r,x+r]`:

\[
\varepsilon_n\ge\int_{x-r}^{x+r}g_n(y)dy
\ge2r g_n(x)-4r^2.
\]

Therefore

\[
\boxed{\sup_{p\in I}\frac{G_n(p)}n
\le\frac{\varepsilon_n}{2r}+2r.} \tag{C6}
\]

If `epsilon_n<=4d^2`, choose `r=sqrt(epsilon_n)/2`, obtaining

\[
\boxed{\sup_{p\in I}G_n(p)\le2n\sqrt{\varepsilon_n}.} \tag{C7}
\]

For epsilon_n=0, continuity gives G_n=0 on I directly. In particular, an explicit averaged bound `epsilon_n<=C n^{-alpha}`, `alpha>0`, gives the pointwise bound `G_n<=2 sqrt(C) n^{1-alpha/2}` beyond the COMPUTABLE threshold at which `C n^{-alpha}<=4d^2`.

This is a rigorous alternative bridge from physical area estimates to uniform pointwise bounds. C5 has NOT been proved for the actual optimized G_n. Its optimization order must be retained: `integral max_tau` cannot be replaced by `max_tau integral`. Fixed-input area constraints alone do not prove C5 when the maximizer varies with p.

## C3. Noise-buffer comparison and its explicit payoff [conditional theorem]

Suppose, independently, that for `0<eta<eta_0` and p in I,

\[
b_n(p)\le2a_n(p-\eta)+r_I(n,\eta). \tag{C8}
\]

By C3,

\[
G_n(p)\le4n[h(p)-h(p-\eta)]+r_I(n,\eta). \tag{C9}
\]

On an extended compact interval containing all `p-eta`, set `L_h=sup |h'|`, an explicit finite constant since `h'(u)=log_2[3(1-u)/u]`. If

\[
r_I(n,\eta)\le C_I n^{1-\alpha_0}\eta^{-\beta},
\quad0<\alpha_0\le1,\quad\beta\ge0,
\]

then for `eta=n^{-alpha_0/(beta+1)}` once this is below eta_0,

\[
\boxed{G_n(p)\le(4L_h+C_I)n^{1-\alpha},\quad
\alpha=\frac{\alpha_0}{\beta+1}>0.} \tag{C10}
\]

This calculation is effective and independent of unknown Q. The physical estimate C8 with such r remains OPEN. A comparison valid only for a fixed nonvanishing eta is insufficient to close the original same-p target.

## C4. Appending an input costs at most its log dimension in the NEEDED direction [proved]

Let rho_XY be arbitrary, let N act on X and M on Y, and let k=log dim Y. Purify rho_XY by R. After N alone, RY is a full purifier of rho_X and

\[
I_c(\rho_X,N)=-S(RY\mid B_X),\qquad
I_c(\rho_{XY},N\otimes M)=-S(R\mid B_XB_Y).
\]

Processing Y by M does not change the RB_X marginal. Strong subadditivity and the dimension bound yield

\[
\begin{aligned}
I_c(\rho_{XY},N\otimes M)-I_c(\rho_X,N)
&\ge-S(R\mid B_X)+S(RY\mid B_X)\\
&=S(Y\mid RB_X)\ge-k.
\end{aligned}
\]

Thus

\[
\boxed{I_c(\rho_{XY},N\otimes M)\ge I_c(\rho_X,N)-\log\dim Y.} \tag{C11}
\]

This is the one-sided bound required for singlet completion. The proof does NOT establish the stronger absolute-value statement sometimes used in inherited shorthand. We do not need or import its upper sign.

## C5. Complete fusion, including all spin-label coherences [independently rederived]

First let parent length be `2n` with n even. Schur-Weyl decomposition gives

\[
H_n=\bigoplus_{j=0}^{n/2}V_j\otimes M_{n,j},\quad
d_j=2j+1,\quad m_{n,j}=\binom n{n/2-j}-\binom n{n/2-j-1}.
\]

The COMPLETE parent singlet space is `directsum_j M_(n,j) tensor M_(n,j)`, with physical fusion `|Omega_j>_(V_jV_j) tensor I`. All j,j' coherences are initially present. Let Q_>J denote its high-half-spin projector. The physical permutation action on the complete singlet is the irreducible S_(2n) representation [n,n], hence

\[
\frac1{(2n)!}\sum_\pi U_\pi^\dagger Q_{>J}U_\pi
=\beta_{n,J}I,\quad
\beta_{n,J}=\frac{\sum_{j>J}m_{n,j}^2}{\mathrm{Cat}_n}. \tag{C12}
\]

For each input, one SINGLE permutation has tail mass <=beta. It preserves the score exactly because iid depolarizing noise is permutation covariant; no permutation-mixture cost is charged or presumed harmless. The elementary binomial bounds give

\[
\beta_{n,J}\le2(n+1)^3e^{-4(J+1)^2/n}. \tag{C13}
\]

Define the computable integer J_n as the smallest `J in {0,...,n/2}` for which the exact rational beta_(n,J)<=1/(n+1)^2. The estimate implies

\[
J_n\le\min\left\{\frac n2,
\left\lceil\sqrt{\frac n4\ln(2(n+1)^5)}\right\rceil\right\}. \tag{C14}
\]

Twirl only the first half collectively by SU(2), after the selected permutation. This gives the exact state

\[
\sigma=\bigoplus_j p_j\,\pi_{V_j}\otimes\pi_{V_j}\otimes\tau_j.
\]

Its input orbit Holevo entropy obeys

\[
\chi_A=S(\Delta_j\tau)-S(\tau)+2\sum_jp_j\log d_j
\le H(p)+2\sum_jp_j\log d_j
\le\log K_n,\quad K_n=\sum_jd_j^2=\binom{n+3}3. \tag{C15}
\]

True complement covariance and DPI give `0<=chi_B,chi_E<=chi_A`. For t=2Ic-S,

\[
t(\sigma)-t(\rho)=2\chi_B-2\chi_E-\chi_A,
\quad t(\rho)\le t(\sigma)+3\log K_n. \tag{C16}
\]

For the orthogonal input-sector mixture, with no assumption that outputs carry perfect sector flags,

\[
t(\sigma)=\sum_jp_jt(\sigma_j)+2\chi_B(j)-2\chi_E(j)-H(p)
\le\sum_jp_jt(\sigma_j)+H(p). \tag{C17}
\]

Each high-spin term has t<=2n. Take the maximum over the actual positive-weight low-spin candidates AND an external j=0 pure input of score zero. This maximum is >=0, so replacing the low-spin weighted average by it is valid even when all actual candidates have negative scores. Therefore some lawful low-spin multiplicity state (not necessarily one of the actual conditional tau_j of the original input), with j<=J_n, has

\[
t(\rho)\le t(\pi_j\otimes\pi_j\otimes\tau_j)
+3\log K_n+\log(n/2+1)+2n\beta_{n,J_n}. \tag{C18}
\]

Purify each old spin-j carrier by 2j added physical spins in their symmetric spin-j irrep, coupling each pair into a singlet. This extends the old physical state: tracing the added spins gives the two independent maximally mixed old carriers and the unchanged logical tau_j. There are k=4j appended physical qubits in total. C11 gives the coherent-information loss <=4j. The input entropy falls by exactly 2log d_j, so

\[
t(\text{completed})\ge t(\text{old})-8j+2\log d_j
\ge t(\text{old})-8J_n. \tag{C19}
\]

The new halves are physical singlets of size n+2j. Pad each half to m=n+2J_n with pure two-qubit singlets. A product pure input has Ic=0 even after its noisy channel (Bob and environment entropies agree), so this padding preserves t exactly. Consequently the UNCONDITIONAL complete-domain reduction is

\[
\boxed{a_{2n}(p)\le b_{n+2J_n}(p)+F_n,}\quad
F_n=3\log\binom{n+3}3+\log(n/2+1)+2n\beta_{n,J_n}+8J_n. \tag{C20}
\]

All multiplicities and the true carrier purifiers are retained. The right-hand b has a SHIFTED half-length; C20 is not a same-length identity involving b_n.

## C6. Explicit large-length improvement of the shifted fusion constants [proved]

For arbitrary even parent L, pad by at most one pure singlet to `L'=4 ceil(L/4)`, and set n=L'/2 (even), m(L)=n+2J_n. Then a_L<=a_L' and C20 applies. Let

\[
\phi(L)=\sqrt{L\log_2(L+1)}.
\]

For L>=8192, n<=0.501L, `ln[2(n+1)^5]<=6ln(L+1)`, and ln2<0.7, so C14 gives

\[
J_n\le\tfrac12\sqrt{6\cdot0.501\cdot0.7}\,\phi(L)+1
<0.726\phi(L)+1\le\phi(L). \tag{C21}
\]

The last inequality uses phi(L)>=4. Moreover x->log_2(x+1)/x decreases and

\[
\frac{\log_2(L+1)}L\le\frac{\log_2(8193)}{8192}
<\frac{14}{8192}<\frac1{400},
\quad\log_2(L+1)\le\phi(L)/20. \tag{C22}
\]

Since binom(n+3,3)<=(n+3)^3, n+3<=L+3<=(L+1)^2, and 2n beta<=1/2,

\[
F_n\le19\log_2(L+1)+\tfrac12+8\phi(L)
\le9\phi(L), \tag{C23}
\]

where 1/2<=phi(L)/20 follows from phi(L)>=10. Also

\[
L/2\le m(L)\le L/2+1+2\phi(L)\le L/2+3\phi(L),
\quad2m(L)-L\le6\phi(L). \tag{C24}
\]

Thus, for every even L>=8192 and every actual p,

\[
\boxed{a_L(p)\le2a_{m(L)}(p)+G_{m(L)}(p)+9\phi(L),
\quad L/2\le m(L)\le L/2+3\phi(L)<3L/4.} \tag{C25}
\]

This independently audits the complete-domain shift and sharpens inherited loose constants 27/5 to 9/3 in the regime needed by N>=4096 descent. It does NOT bound G. With a_m/m<=1, normalize C25 to obtain

\[
\frac{a_L}L\le\frac{a_m}m+
15\sqrt{\frac{\log_2(L+1)}L}+\frac{G_m}L. \tag{C26}
\]

If a certified rate upper bound U<=1 is available, 15 can be replaced by 9+6U. This is a technical fusion improvement, not a new physical capacity converse.

## C7. Effective tail once a physical gain estimate exists [conditional theorem]

Let N>=4096 be even. Follow the actual m(L) descent until the child lies in [N,2N]. Every nonterminal parent is >2N and each child lies between L/2 and 3L/4. Put gamma=4/3, x=2N, A=log_2(x+1). The standard reversed-path integral estimate, applied to C26, gives the known fusion tail

\[
\boxed{E_{\rm fus}^{(16)}(N)=15\sqrt{\frac Ax}
\left[1+\frac2{\ln\gamma}\left(1+\frac1{\ln(x+1)}\right)\right].} \tag{C27}
\]

To verify: for t=xe^u, log_2(t+1)<=A+u/ln2, square-root concavity bounds the integral by `x^-1/2[2sqrt A+2/(ln2 sqrt A)]`; adding the first geometric term yields C27.

If G_n<=C_G n^(1-delta), 0<delta<=1, for n>=a COMPUTABLE n0 and all p in I, choose N>=max(4096,n0). Since m<=L and the power is nonnegative,

\[
\sum_{\rm path}\frac{G_{m(L)}}L
\le\frac{C_G(2N)^{-\delta}}{1-(3/4)^\delta}. \tag{C28}
\]

Using the inherited operational limit only at this final step, for `R_N=max_(N<=r<=2N, r even) a_r/r`,

\[
R_N(p)\le R(p)\le R_N(p)+E_{\rm fus}^{(16)}(N)
+\frac{C_G(2N)^{-\delta}}{1-(3/4)^\delta}. \tag{C29}
\]

Thus C5 with epsilon_n<=C n^-alpha and 0<alpha<=2 would supply C_G=2sqrt C and delta=alpha/2; C8 with the power tradeoff gives C_G=4L_h+C_I and delta=alpha_0/(beta+1). Neither physical hypothesis has been established, so C29 is not an achieved capacity interval. Matching a particular analytic rate additionally needs an achievability construction.

## C8. A finite Hadamard counterexample to tensorizing t [proved, outside frozen model]

Take a qubit phase-flip channel `H_z(rho)=(1-z)rho+z Zrho Z`, 0<z<1/2. Its complement is entanglement breaking: measuring the input in the Z basis and preparing `sqrt(1-z)|0> +/- sqrt(z)|1>` realizes it. Thus H_z is Hadamard, and the established strong-additivity theorem for coherent information applies to it. Nevertheless its entropy-penalized score does NOT tensorize. The proof below is finite and does not invoke capacity regularization.

### C8a. Exact one-use zero throughout a noise interval

Write `H_z=(1-2z)id+2z Delta_Z`, with Delta_Z the complete Z dephasing. A nonminimal but valid Stinespring has three Kraus operators

\[
\sqrt{1-2z}\,I,\quad\sqrt{2z}|0\rangle\langle0|,
\quad\sqrt{2z}|1\rangle\langle1|.
\]

It is an isometric extension of the canonical two-dimensional complement, not extra physical access. Measure its environment in the three Kraus labels. The identity-branch reference state is rho_R with probability 1-2z; each Z-measurement-branch reference state is pure because R purifies the entire one-qubit input and the measurement is rank one. The resulting reference-label Holevo information is exactly `2z S(rho)`. Data processing therefore gives

\[
\ell_z(\rho)\ge2zS(\rho),\qquad
t(\rho,H_z)\le(1-4z)S(\rho). \tag{C30a}
\]

For 1/4<=z<1/2, pure inputs attain zero while every input has t<=0, hence

\[
\boxed{A_1(z):=\max_\rho t(\rho,H_z)=0.} \tag{C30b}
\]

### C8b. A fully separable five-use input has strictly positive t

For odd k define the rank-two X-repetition flat input

\[
\tau_k=\tfrac12\bigl(|+\rangle^{\otimes k}\langle+|^{\otimes k}
+|-\rangle^{\otimes k}\langle-|^{\otimes k}\bigr).
\]

This mixed input is separable across every physical cut; its full reference purification is essential. Write x_e for the X-basis word obtained by applying Z^e to |+>^k. A Z-error pattern e produces the reference-Bob vector `(|0>x_e+|1>x_(e^c))/sqrt2`. The inner product of the vectors for e and f is `(delta_(e,f)+delta_(e^c,f^c))/2=delta_(e,f)`, including f=e^c. Hence all error-pattern vectors are orthonormal. A pattern e and its complement e^c form one syndrome pair, each pair's Bob block being maximally mixed on span{x_e,x_(e^c)}. Therefore

\[
S(B)=1+H(\text{syndrome}),\quad S(RB)=H(\text{error pattern}),
\quad I_c=1-H(\text{error pattern}\mid\text{syndrome}).
\]

At k=5 the pair representatives have weights r=0,1,2 and multiplicity binom(5,r). Put `a_r=(1-z)^(5-r)z^r`, `b_r=(1-z)^r z^(5-r)`. Then the exact finite score is

\[
t(\tau_5,H_z^{\otimes5})
=1-2\sum_{r=0}^2\binom5r(a_r+b_r)
h_2\!\left(\frac{b_r}{a_r+b_r}\right). \tag{C30c}
\]

The standard-library rational certificate `certify_hadamard_and_singlet.py` uses an atanh logarithm series with explicit remainder to prove

\[
0.228925340464030<t(\tau_5,H_{1/4}^{\otimes5})
<0.228925340464031,
\]
\[
0.163630485892562<t(\tau_5,H_{13/50}^{\otimes5})
<0.163630485892563.
\]

For fixed input, t decreases under real phase-flip degradation; indeed `H_v=H_r H_u` for r=(v-u)/(1-2u) when u<=v<1/2. Combining the endpoint certificate with C30b gives the whole interval conclusion

\[
\boxed{A_1(z)=0,\quad A_5(z)\ge t(\tau_5,H_z^{\otimes5})>0.16,
\qquad z\in[1/4,13/50].} \tag{C30d}
\]

Thus Hadamard strong additivity of Ic, entanglement breaking of the complement, or separability of the mixed input alone cannot justify tensorization of t. This is an actual finite-channel scope barrier, outside the frozen depolarizing/singlet model. It does not refute eventual sublinear G_n or the buffered conjecture for actual K_n. The symbol z here is a phase-flip probability and must not be identified with the frozen total-Pauli p.

## C9. Natural physical-environment filtration violates generalized EAT's non-signalling premise [proved barrier]

Generalised entropy accumulation requires maps M_i with a channel R_i on old side information such that

\[
\operatorname{Tr}_{\text{new output, hidden memory}}M_i
=R_i\circ\operatorname{Tr}_{\text{old hidden memory}}. \tag{C30}
\]

Sequentially processing arbitrary correlated channel inputs with side information equal to only the accumulated physical environment does not satisfy this map identity: the next true complement depends on the next unprocessed input. This failure occurs on the actual lawful singlet domain, not merely on arbitrary physical qubits.

Use two orthogonal A_4 singlets: psi_0=s_12 s_34 and psi_1 the triplet-pair spin-zero state. Their first-pair expectations are `<Z_1 Z_2>_0=-1` and `<Z_1 Z_2>_1=1/3`. For P=Z_1 Z_2, the canonical four-qubit environment has the exact off-diagonal entry

\[
[N_p^{c\otimes4}(\psi_x)]_{I,P}
=\sqrt{w_Iw_P}\langle P\rangle_x,
\quad\sqrt{w_Iw_P}=\frac p3(1-p)^3.
\]

The two environments therefore differ in that entry by `-4p(1-p)^3/9`. Testing the norm-one Hermitian observable `|I><P|+|P><I|` gives

\[
\boxed{\tfrac12\|N_p^{c\otimes4}(\psi_0)-N_p^{c\otimes4}(\psi_1)\|_1
\ge\frac{4p(1-p)^3}{9}>0.} \tag{C31}
\]

Now hold the first block fixed and choose psi_0 or psi_1 for the next block. The previous physical environment is identical in both cases but the updated side information differs by C31. No single channel of old side information can generate both. Indeed any common candidate output is at trace distance at least `2p(1-p)^3/9` from at least one case, by the triangle inequality.

This refutes only the proposed unqualified application of GEAT to this natural filtration. One may enlarge side information or impose additional channel/state assumptions, but the change in the information objective and its cost must then be proved. The primary theorem itself remains valid.

## C10. Exact legal local-instrument Jensen certificates [proved interface]

Let an instrument on A_2 of tau_12 produce a classical outcome X and lawful conditional A_1 inputs sigma_(1,x). The averaged A_1 input is tau_1. Let X be carried classically through the true channel and complement. For any ensemble decomposition tau=sum p_x sigma_x,

\[
t(\tau)-\sum_xp_xt(\sigma_x)
=2I(X:B)-2I(X:E)-I(X:A). \tag{C32}
\]

Each sigma_x is a legal single-block input, so

\[
a_n-t(\tau_1)\ge
I(X:A_1)-2I(X:B_1)+2I(X:E_1). \tag{C33}
\]

The right-hand side need not be positive; the trivial instrument supplies zero. Independently choose an instrument on A_1 for a corresponding certificate of the second marginal. Inserting both into the exact score interaction gives a valid bound by actual measurable Holevo quantities. This is more concrete than simply renaming delta_i, because every instrument provides legal physical comparison states and an exactly computable certificate. The open problem is a uniform PERFORMANCE lower bound on the chosen certificates that pays the cross-block credit; C33 alone does not provide one.

## C11. What remains OPEN

The full-noise averaged optimized area estimate C5, an effective buffered comparison C8, and a legal local-instrument/quantum-conditioning mechanism uniformly paying the cross-block gain are all unproved. The new complete fusion constants and averaged-to-pointwise conversion remove avoidable technical requirements but do not supply the missing physical mechanism. No unknown Delta_n is used as an effective remainder.
