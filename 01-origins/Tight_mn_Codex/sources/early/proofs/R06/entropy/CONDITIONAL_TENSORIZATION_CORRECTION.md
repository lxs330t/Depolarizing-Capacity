# Conditional tensorization requires a marginal correction

All logarithms and information quantities are base two. This is a transferable exact lemma for trace-preserving conditional expectations, followed by a sharp three-qubit obstruction. It does not assert that the noisy singlet channels are themselves conditional expectations, nor prove the all-block hypothesis H.

## 1. A self-contained commuting-square identity

Let E_1,E_2 be trace-preserving conditional expectations onto finite-dimensional matrix *-subalgebras of B(A), satisfying E_1 E_2=E_2 E_1=E_0. Extend these maps by the identity on any reference U. For a state omega_UA define

    d_i^U = D(omega_UA || (id_U tensor E_i)(omega_UA)),  i=0,1,2,
    k_U = d_1^U+d_2^U-d_0^U.

The supports are included automatically for finite-dimensional conditional expectations; singular cases also follow by full-rank regularization.

The conditional-expectation entropy identity is

\[
d_i^U=S((\mathrm{id}_U\otimes E_i)(\omega_{UA}))-S(\omega_{UA}).       \tag{1}
\]

To prove (1), log(E_i omega) belongs to the fixed algebra and the expectation is trace-selfadjoint, so Tr omega log(E_i omega)=Tr E_i(omega) log(E_i omega). The Pythagorean identity is

\[
D(E_1\omega\|E_0\omega)=d_0^U-d_1^U.                          \tag{2}
\]

Indeed, both log(E_1 omega) and log(E_0 omega) belong to the E_1-fixed algebra, permitting replacement of omega by E_1 omega in their trace pairing. Data processing under E_1 then gives

\[
\begin{aligned}
k_U
 &=D(\omega\|E_2\omega)-D(E_1\omega\|E_1E_2\omega)\\
 &\ge0.                                                     \tag{3}
\end{aligned}
\]

Now let omega_RMA be arbitrary. For i=0,1,2 set

\[
L_i=I(R:A|M)_\omega-I(R:E_i(A)|M)_\omega\ge0.                 \tag{4}
\]

No measurement outcomes from two incompatible bases coexist in (4): each term uses its own channel output on the same input. Using (1) in the conditional mutual information formula yields

\[
L_i=d_i^{RM}-d_i^M.                                         \tag{5}
\]

Consequently

\[
\boxed{L_1+L_2-L_0=k_{RM}-k_M.}                              \tag{6}
\]

The right-hand side is a DIFFERENCE of two nonnegative tensorization slacks. Its sign is not fixed. Dropping k_M is invalid.

If E_0 is the completely depolarizing conditional expectation, E_0(omega_UA)=omega_U tensor I_A/d_A, then I(R:E_0(A)|M)=0 and L_0=I(R:A|M). Thus

\[
\boxed{
 L_1+L_2\ge I(R:A|M)-k_M,
}\qquad
k_M=S(E_1\omega_{MA})+S(E_2\omega_{MA})-S(\omega_{MA})-S(\omega_M)-\log_2d_A.
                                                               \tag{7}
\]

For mutually unbiased rank-one dephasings, this k_M is precisely the nonnegative quantum-memory uncertainty slack

\[
k_M=H(X|M)+H(Z|M)-\log_2d_A-S(A|M).                          \tag{8}
\]

Equation (6), not an unconditional entropy inequality with a subtracted copy, is the quantity that can be aligned with optimized marginal slacks s_b in the capacity program.

## 2. An exact maximal three-qubit obstruction

Let A,R,M all be qubits and

\[
|\psi\rangle_{RMA}
=\frac{|00\rangle_{RM}|+Y\rangle_A+|11\rangle_{RM}|-Y\rangle_A}{\sqrt2},
\qquad |\pm Y\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2.       \tag{9}
\]

The state is pure. Every one-qubit marginal has spectrum (1/2,1/2), and every two-qubit marginal has nonzero spectrum (1/2,1/2). Therefore

\[
I(R:A|M)=S(RM)+S(MA)-S(M)-S(RMA)=1.                          \tag{10}
\]

Measure A in either the X or the Z eigenbasis. Every outcome has probability 1/2. Conditioned on either outcome, RM is a pure maximally entangled Bell state (the relative phase depends on basis/outcome). Hence S(M)^x=1 and S(RM)^x=0. For either measurement register V in {X,Z},

\[
\begin{aligned}
S(VM)&=H(V)+\sum_v p_vS(M)^v=2,\\
S(VRM)&=H(V)+\sum_v p_vS(RM)^v=1,\\
I(R:V|M)&=S(RM)+S(VM)-S(M)-S(VRM)=1.                         \tag{11}
\end{aligned}
\]

It follows that both losses vanish exactly:

\[
\boxed{L_X=L_Z=0,\qquad I(R:A|M)=1.}                        \tag{12}
\]

The uncertainty slacks are k_RM=0 and k_M=1, so (6) reads -1=-1. In particular, for any c>0,

    L_X+L_Z >= c I(R:A|M)

is false even for two complementary qubit bases and finite pure input. This is NOT a counterexample to the individual conditional data-processing or recovery theorems. Separate recovery maps may access M coherently and depend on the basis; they need not combine into one channel or force decoupling.

The obstruction is extensive: tensor k independent copies of (9) have I(R:A|M)=k and L_X=L_Z=0. A putative universal repair by an additive o(k) error is impossible on unrestricted inputs. Our physical noisy-singlet setting must therefore supply an additional restriction or an optimized marginal compensation; covariance and complementary branches alone do not supply it.

## 3. Exact recovery interpretation and quantitative distance

By (3), k_U is a relative-entropy data-processing gap for

    rho=omega_UA, sigma=E_2(omega_UA), N=id_U tensor E_1.

The universal recovery theorem of Junge--Renner--Sutter--Wilde--Winter, arXiv:1509.07127, Theorem 2.1 and Remark 2.2, gives a CPTP extension of a recovery map R_{sigma,N} on the relevant supports, satisfying R(N sigma)=sigma and

\[
k_U\ge-2\log_2F\bigl(\omega_{UA},\mathcal R_{\sigma,N}N(\omega_{UA})\bigr).    \tag{13}
\]

F is the unsquared fidelity. Fuchs--van de Graaf and -ln x>=1-x imply

\[
\boxed{
k_U\ge\frac{1}{4\ln2}
\left\|\omega_{UA}-\mathcal R_{\sigma,N}N(\omega_{UA})\right\|_1^2.
}                                                            \tag{14}
\]

Indeed, ||rho-tau||_1^2<=4(1-F^2) and -2 log_2F=-log_2F^2>=(1-F^2)/ln2. Thus k_U=0 implies exact recoverability for this pair. The reference sigma=E_2(omega_UA) depends on the state and on U. Uniformity over rho for a fixed sigma does NOT imply that the same recovery works for varying sigma, varying branches, or after taking the U=M marginal. The three-qubit example already shows why replacing (6) by a positive sum of recovery errors loses necessary information.

## 4. What approximate tensorization does and does not add

Bardet--Capel--Rouze, arXiv:2001.07981v3, studies conditional expectations onto specified von Neumann subalgebras with a faithful invariant state. Approximate tensorization has the form

    D(omega || E_0 omega) <= c [D(omega || E_1 omega)+D(omega || E_2 omega)] + d.

The constants depend on algebraic compatibility/clustering and the invariant state; a fixed input singlet, a CP map, or an arbitrary recovery map does not establish these hypotheses. Their weak additive constant can reflect noncommutativity, and their change-of-measure bounds can grow exponentially. Complete reference extensions and b-independent constants must be proved for our actual kernels, not imported.

Even if that inequality holds completely with c,d, combining it with (5) only gives

\[
L_1+L_2\ge\frac{L_0}{c}
 -\underbrace{\left[d_1^M+d_2^M-\frac{d_0^M}{c}\right]}_{\text{marginal correction}}
 -\frac dc.                                                 \tag{15}
\]

Equation (15) follows by applying approximate tensorization on RM and then subtracting d_1^M+d_2^M. One cannot discard its marginal correction by applying a second LOWER bound on that correction.

## 5. Consequence for the optimized-net-gain program

The exact target is

\[
\Gamma_b(\tau)-s_b(\tau_A)-s_b(\tau_C).
\]

The lemma identifies a structural reason to work with optimized marginal slacks: conditional information-loss compensation can have an extensive marginal uncertainty/tensorization correction even when each joint-state loss is zero. A useful next theorem must show either:

1. the actual singlet kernels forbid the counterexample-like simultaneous-recovery configuration;
2. their marginal correction is absorbed by s_b(tau_A)+s_b(tau_C);
3. a different collection of joint deficits controls the correction.

No such absorption is claimed here. The exact correction and extensive obstruction are proved; H and the original tight rate remain open.

## Primary literature opened and checked

- Bardet, Capel, Rouze, arXiv:2001.07981v3, Sections 2.3 and 3; conditional expectations and AT(c,d), not arbitrary channel entropy gaps. https://arxiv.org/pdf/2001.07981
- Junge, Renner, Sutter, Wilde, Winter, arXiv:1509.07127v3, Theorem 2.1, Remark 2.2 and Corollary 4.1; recovery depends on sigma,N. https://arxiv.org/pdf/1509.07127
- Fawzi, Renner, arXiv:1410.0664; small CMI gives a recovery from the specified conditioning system, not simultaneous branch compatibility. https://arxiv.org/pdf/1410.0664
- Berta et al., arXiv:0909.0950; quantum-memory uncertainty is consistent with (8) and does not permit subtracting two lower bounds. The commuting-square proof above is self-contained. https://arxiv.org/abs/0909.0950
