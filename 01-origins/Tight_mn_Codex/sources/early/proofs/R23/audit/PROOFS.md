# D23 — independent audit, low-entropy disclosure, and actual conditioning obstructions

All entropies and divergences use base-two logarithms; `ln` is natural.
The actual effective `G_n` tail remains OPEN. This chapter distinguishes
actual-singlet counterexamples from generic channel tests and from
conditional sufficient estimates. No environment record is free in the
operational protocol.

## D23.1. Independent derivation of the matched-branch identity

Let `F:A -> B` have an actual Stinespring isometry `W:A -> B E`.
For mutually orthogonal projectors `Pi_j` summing to the full actual bath
support, set
\[
 E_j=W^\dagger(I_B\otimes\Pi_j)W,\qquad
 W_j=(I_B\otimes\Pi_j)WE_j^{-1/2}.
 \tag{D23.1}
\]
The inverse is on `supp E_j`. The last map is an isometry from that support,
because `W_j^dagger W_j=I_supp E_j`. For any state `rho`, let
\[
 q_j=\operatorname{Tr}E_j\rho,\qquad
 \eta_j=E_j^{1/2}\rho E_j^{1/2}/q_j.
 \tag{D23.2}
\]
Zero-probability branches are omitted. The same `W_j` defines the receiver
`F_j` and its whole complement. In particular no independent choice of a
receiver reconstruction and a bath reconstruction is made.

Purify the input by `R`. The unnormalized conditional vector obtained by
projecting the actual bath equals the vector obtained by first applying
`sqrt E_j` to the input and then `W_j`. Hence its reference marginal has
the spectrum of `eta_j`. The nonselective projection on E leaves RB,
and therefore R and B, unchanged. Every conditional RBE branch is pure.
Consequently, in the actual post-cut cq state,
\[
 \begin{aligned}
 S(\rho)-\sum_jq_jS(\eta_j)&=I(J:R),\\
 S(B)-\sum_jq_jS(B_j)&=I(J:B),\\
 S(E)-\sum_jq_jS(E_j)&=I(J:RB).
 \end{aligned}
 \tag{D23.3}
\]
The third equality uses purity before and within every branch, not an
assertion that dephasing E leaves E unchanged. Substituting into
`t=2S(B)-2S(E)-S(A)` gives
\[
 \boxed{t_F(\rho)=\sum_jq_jt_{F_j}(\eta_j)-\mathcal P_R,\qquad
 \mathcal P_Z:=I(J:Z)+2I(J:Z|B).}
 \tag{D23.4}
\]
For classical J both mutual informations are nonnegative and at most H(J),
so `0<=P_R<=3H(J)`. The bound is not a statement that H(J) is the only
relevant geometric complexity of the induced branch channel.

### Untouched quantum memory changes the correction's sign

Now keep a quantum system C untouched, purify CA by R, and use the helper
\[
 t_{F|C}=2S(B|C)-2S(E|C)-S(A|C).
 \tag{D23.5}
\]
The actual input posterior is on CA, using `I_C tensor sqrt E_j`.
Purity and the unchanged marginals give
\[
 \begin{aligned}
 S(B|C)-\sum_jq_jS(B_j|C_j)&=I(J:BC)-I(J:C),\\
 S(E|C)-\sum_jq_jS(E_j|C_j)&=I(J:RB)-I(J:C),\\
 S(A|C)-\sum_jq_jS(A_j|C_j)&=I(J:R)-I(J:C).
 \end{aligned}
 \tag{D23.6}
\]
Thus
\[
 \boxed{t_{F|C}(\rho_{CA})
 =\sum_jq_jt_{F_j|C}(\eta_j)-[\mathcal P_R-\mathcal P_C].}
 \tag{D23.7}
\]
Each P is nonnegative but their difference need not be. An old reference
which no longer purifies the conditional state cannot be substituted for R.

## D23.2. Actual memory corrections can be negative and extensive

Take the actual K4 channel and the maximally entangled state of its
two-dimensional complete singlet input A4 with a memory qubit C. Then
CA is pure and R is trivial. Reveal the entire actual Pauli error word,
either at once or successively one physical site at a time. Every effect
is scalar, so each input posterior on CA is unchanged. Each fully revealed
receiver branch is an isometric copy of the input. Therefore
\[
 t_{K_P|C}=-1,\qquad
 t_{K_4|C}=-t_{K_4}(\omega_4),\qquad
 \omega_4=I_{A_4}/2.
 \tag{D23.8}
\]
Alternatively the direct penalty has `I(J:C)=0` and
\[
 I(J:C|B)=S(\omega_4)-I_c(\omega_4,K_4)=I(C:E).
\]
It follows exactly that
\[
 \boxed{\sum_Pw_Pt_{K_P|C}-t_{K_4|C}=-2I(C:E).}
 \tag{D23.9}
\]
The independently certified actual spectrum in D22.1 proves
`t_K4(omega4)<-1/4` on the whole interval `p in [1/8,1/4)`.
Since `I_c=(t+1)/2`, the actual leakage is greater than 5/8, giving
\[
 \boxed{\sum_Pw_Pt_{K_P|C}-t_{K_4|C}<-5/4.}
 \tag{D23.10}
\]
Repeat m such modules, with their full purifying memory C, in the legal
subspace `A4^tensor m subset A_(4m)`. Entropies add under the actual noise,
and the correction is less than `-5m/4`. This is an actual model example
showing why the helper's correction cannot be treated as a positive
leakage budget. The input is not claimed to be a global score optimizer.

## D23.3. Exact root optimality does not survive clairvoyant branch optimization

In the actual Pauli dilation
\[
 W_n=\sum_P\sqrt{w_P}\,PV_n\otimes|P\rangle_E,
 \tag{D23.11}
\]
full label disclosure gives `E_P=w_P I`. Thus every input posterior is
exactly the original input, while every terminal channel `K_P` is an
isometry. Its optimal score is `log_2 d_n` because
\[
 t_{K_P}(\rho)=S(\rho).
 \tag{D23.12}
\]
For an exact original optimizer alpha the average terminal regret is
therefore
\[
 \boxed{\mathfrak R_{\rm terminal}=\log_2d_n-S(\alpha).}
 \tag{D23.13}
\]
The posterior relative entropy between alpha and itself is zero at every
node. A posterior-state ledger alone cannot see this change of optimizer.

### An all-n actual lower bound

For an arbitrary complete-singlet input, each physical qubit is maximally
mixed. Chain rule and receiver processing imply
\[
 \begin{aligned}
 I(R:B^n)
 &=\sum_i I(R:B_i|B_{<i})\\
 &\le\sum_i I(RB_{<i}:B_i)\\
 &\le\sum_i I(RA_{\ne i}:B_i)
 =n[2-H_4(p)],
 \end{aligned}
 \tag{D23.14}
\]
where `H_4(p)=h2(p)+p log_2 3`. The last equality follows because
`RA_(not i)` purifies a maximally mixed physical qubit: its channel state
is an isometric copy of the Bell-diagonal Pauli Choi state with entropy
H4(p). This proves the needed bound directly; no general additivity
theorem is silently imported.

Since `t(alpha)=2I(R:B)-3S(alpha)>=0`,
\[
 S(\alpha)\le\frac{2n}{3}[2-H_4(p)].
 \tag{D23.15}
\]
H4 is increasing up to p=3/4. At p=1/8, elementary integer inequalities
`7^7<2^20` and `3^2>2^3` imply
\[
 h_2(1/8)>1/2,\qquad (\log_2 3)/8>3/16,
 \qquad H_4(1/8)>11/16.
 \tag{D23.16}
\]
Thus `S(alpha)<7n/8` for every p in `[1/8,1/4)`. The Catalan dimension
satisfies `d_n>=2^n/(n+1)^2`: the largest binomial coefficient is at least
the mean `2^n/(n+1)`, and `n/2+1<=n+1`. Combining gives
\[
 \boxed{\mathfrak R_{\rm terminal}
 >n/8-2\log_2(n+1).}
 \tag{D23.17}
\]
This is an extensive leaf regret for actual exact optimizers, despite
unchanged posteriors and zero input-comparison divergence.

### A minimal exact-optimizer test with zero logical penalty

The inherited physical erasure comparison gives, with d=4p/3,
\[
 t_{K_4}(\rho)\le(1-12d^2+8d^3)S(\rho).
 \tag{D23.18}
\]
For clarity its ingredients are: `N_p` is a receiver-degraded erasure
channel of erasure probability d; the one-site marginal of every A4 state
is I/2; its three-site marginal is isometric to `(I2/2) tensor rho`.
The erasure coherent information sums over retained subsets. Two-site
terms cancel with their complements; the remaining terms yield
`(1-6d^2+4d^3)S(rho)` before converting to t. At d=21/64 the coefficient
in (D23.18) is exactly `-307/32768`, and it decreases thereafter.
Consequently every pure A4 state is an exact optimizer with a4=0 for
\[
 p\in[63/256,1/4).
 \tag{D23.19}
\]
Start from such a pure alpha. Reveal the true Pauli labels successively,
using four-outcome cuts. The input stays alpha; R is trivial, so every
logical penalty P_R is zero; root regret and all input divergences are
zero. Yet terminal isometric-channel regret is exactly one. This sharply
refutes paying a reoptimized branch's regret solely by those quantities.
It does not refute a bound charging the entropy or geometry of disclosure.

## D23.4. Product scalar cuts have the compensation direction stated by root/B

For two blocks define the interaction score
\[
 \Xi=I(A_1:A_2)-2I(B_1:B_2)+2I(E_1:E_2).
 \tag{D23.20}
\]
For local Pauli-label cuts with scalar effects, the labels J1,J2 are
independent of the input and of one another. Conditional input states
remain the initial state. Marginal outputs at one block do not depend
on the other block's record. Therefore the flagged receiver mutual
information equals the average branch receiver mutual information, and
the locally pinched bath mutual information equals its average branch
counterpart. Set
\[
 U_B=I(B_1J_1:B_2J_2)-I(B_1:B_2)\ge0,
\]
\[
 C_E=I(E_1:E_2)-I(\mathcal D_1E_1:\mathcal D_2E_2)\ge0.
 \tag{D23.21}
\]
Both signs are data processing. Direct substitution gives
\[
 \boxed{\Xi-\sum_{j_1,j_2}q_{j_1}q_{j_2}\Xi_{j_1j_2}
 =2U_B+2C_E\ge0.}
 \tag{D23.22}
\]
Equivalently this is the sum of marginal disclosure penalties minus the
joint disclosure penalty. In the full-Pauli case, each branch is locally
isometric and each pinched bath is input-independent, so
\[
 \overline\Xi=-I(A_1:A_2),\quad
 U_B=I(A_1:A_2)-I(B_1:B_2),\quad
 C_E=I(E_1:E_2).
 \tag{D23.23}
\]
These equalities independently check the direction. This positive term
does not automatically supply an upper bound on joint advantage. A
candidate proof must keep its actual sign and the joint/local regrets.

## D23.5. Independent proof of low-entropy Pauli-disclosure paid closure

This is a positive audit of A's main transport estimate, not a G-tail
theorem. Let w be the actual product Pauli law on n physical sites, let
J be an input-independent classical coarsening of the error word, and
write `q_j=P(J=j)`, `nu_j=P(Pauli word | J=j)`. Then
\[
 \sum_jq_jD(\nu_j\Vert w)=\mathcal I:=I(P:J)\le H(J),\qquad \mathcal I\le H(P)=nH_4(p).
 \tag{D23.24}
\]
Stochastic coarsenings are also allowed; only classical noise-label
conditioning is used here, not arbitrary coherent bath projectors.

For each nu construct a coupling with `Q~nu`, `P~w` sequentially.
Conditional on the full past, maximally couple `Q_i~nu_i(.|Q_<i)` and
`P_i~w_i`. The P_i marginal is w_i independently of the full past, so
the P word is genuinely product. Pinsker in bits, Cauchy--Schwarz and
the classical KL chain rule give
\[
 d:=\mathbb E d_H(P,Q)
 \le\sum_i\mathbb E\operatorname{TV}(\nu_i(.|Q_{<i}),w_i)
 \le\sqrt{\frac{n\ln2}{2}D(\nu\Vert w)}.
 \tag{D23.25}
\]
This is a direct proof of the needed Marton-type estimate.

Let Delta be the Pauli difference `P^(-1)Q`, modulo global phases.
Its i-th label is nonidentity exactly when P_i differs from Q_i. Hence
\[
 H(\Delta)\le\sum_i[h_2(x_i)+x_i\log_2 3]
 \le n\phi(d/n),\quad
 \phi(x)=h_2(x)+x\log_2 3.
 \tag{D23.26}
\]
Use the common coupling to flag Delta at the receiver. The two flagged
receiver states, arising from P and Q, are related by controlled Pauli
Delta. Pauli phases disappear in conjugation. Their flagged coherent
informations are equal. Removing the flag reduces coherent information
by `I(R:Delta|B)` in each experiment, a number in `[0,H(Delta)]`.
For every fixed legal input, including arbitrary purifying reference,
\[
 \boxed{|t_{K_\nu}(\rho)-t_{K_w}(\rho)|\le2H(\Delta).}
 \tag{D23.27}
\]
This is a uniform input bound, hence also compares the optimized scores.
It retains the whole actual complements via the coherent-information
identity, without dephasing the original bath in the score.

First average (D23.26) over j using concavity of phi, then use (D23.25)
and (D23.24). Phi is increasing only up to 3/4, so the universal statement
uses its increasing concave envelope `bar phi(x)=phi(min(x,3/4))`. For the
actual p<1/4, `I(P:J)<=nH4(p)<3n/2`, and the argument below is smaller
than 3/4, so the envelope coincides with phi. A stochastic record may
contain independent random bits; H(J) need not be bounded by H(P).
We obtain
\[
 \boxed{\mathbb E_j\sup_\rho|t_{K_{\nu_j}}(\rho)-t_{K_w}(\rho)|
 \le C_{\rm flag}(n,\mathcal I):=
 2n\bar\phi\!\left(\sqrt{\frac{\ln2}{2n}\mathcal I}\right).}
 \tag{D23.28}
\]
For deterministic records, `I(P:J)=H(J)`, recovering the entropy form.
For stochastic records the information form can be strictly stronger.
Do not substitute the square-root bound inside phi separately at rare
branches with large D.

Write a for the original optimum, a_j for branch optima, and choose an
original exact optimizer alpha. Scalar effects leave alpha unchanged,
and the exact matched identity gives `E_j t_j(alpha)>=t(alpha)=a`.
Also `a_j<=a+sup_rho|t_j(rho)-t(rho)|`, so
\[
 \boxed{\mathbb E_j[a_j-t_j(\alpha)]+\mathcal P_R
 =\mathbb E_j a_j-a\le C_{\rm flag}(n,\mathcal I).}
 \tag{D23.29}
\]
Both terms on the left are nonnegative. For any original rho the exact
identity instead gives
\[
 \mathbb E_j[a_j-t_j(\rho)]+\mathcal P_R(\rho)
 \le [a-t(\rho)]+C_{\rm flag}(n,\mathcal I).
\]
A fixed final transcript may gather many sequential classical disclosure
steps; this bound charges its total information once. Repeatedly paying
H(J) at every node is unnecessary.

When `mathcal I=o(n)`, the cost is explicitly
`O(sqrt(n mathcal I) log(n/mathcal I))`. This is a genuine quantitative statement about
actual branch reoptimization, in contrast to a root input-D ledger.
It does not show that a low-entropy transcript also simplifies the
remaining joint optimization. Taking J constant gives cost zero and
leaves the original G problem unchanged.

### Quantum-memory helper: the factor is four, and it can be sharp

For the helper (D23.5), the same controlled-Pauli coupling preserves the
flagged values of `2S(BC)-2S(RB)`. Inserting the flag changes the score by
\[
 2[I(R:\Delta|B)-I(C:\Delta|B)].
 \tag{D23.30}
\]
Each difference lies in `[-H(Delta),H(Delta)]`, giving the safe bound
\[
 \boxed{|t_{K_\nu|C}(\rho)-t_{K_w|C}(\rho)|\le4H(\Delta).}
 \tag{D23.31}
\]
The unconditioned factor two remains valid when arbitrary untouched
memory is included in the receiver and the unconditioned score is used.
It must not be silently reused for the different conditional helper.

There is a sharp generic Pauli example. Let A=A1A2 and prepare
`Bell(R,A1) tensor Bell(C,A2)`. Let mu fairly dephase A1 in Z while
leaving A2 unchanged; let nu fairly dephase A2 instead. Couple both by
one fair bit D, so `P=Z1^D`, `Q=Z2^D`, and `H(Delta)=1`. Direct entropy
evaluation gives
\[
 t_{\mu|C}=-2,\qquad t_{\nu|C}=+2.
 \tag{D23.32}
\]
Thus a universal `2H(Delta)` helper bound is false, while (D23.31) is
sharp. This is a generic nonidentical-noise Pauli test, not falsely
presented as the original iid full-singlet root model. The actual
negative-memory example (D23.10) is separate.

## D23.6. Minimal actual nonproduct cut from an exact external product optimizer

Use two actual complete A4 blocks and p in `[63/256,1/4)`. Start from
the exact local product optimizer `|0_L0_L>`. Put d=4p/3. The actual
eight-site channel has a convex decomposition with an all-replacement
branch of probability d^8. Its Bob output is maximally mixed and its
whole environment contains the original physical input coherently.
This is a valid Stinespring dilation of the same channel. On the minimal
common bath support it is a fixed isometric embedding, and any further
projective implementation uses a clean Naimark ancilla. The construction
is a physically valid bath instrument; it need not be a projector in
the bare Pauli-label basis and is not a local-product cut.

Inside that branch, project the retained input copy onto
`|Phi_L>=(|0_L0_L>+|1_L1_L>)/sqrt2`. Group this successful outcome into
J=0 and all other outcomes into J=1. The actual input effect on the
two-block singlet is
\[
 E_0=d^8|\Phi_L\rangle\langle\Phi_L|,\qquad
 q_0=d^8/2,\qquad \eta_0=|\Phi_L\rangle\langle\Phi_L|.
 \tag{D23.33}
\]
The root R is trivial, so its logical disclosure penalty is exactly
zero. Both root local regrets are also zero by (D23.19). Nevertheless
the conditional input marginals are omega4, and their scores in the
original local channel obey
\[
 \begin{aligned}
 &\mathbb E_J\{[a_4-t_{K_4}((\eta_J)_1)]
                +[a_4-t_{K_4}((\eta_J)_2)]\}\\
 &\qquad\ge q_0[-2t_{K_4}(\omega_4)]
 \ge (21/64)^8\,(307/32768)>0.
 \end{aligned}
 \tag{D23.34}
\]
All branch local regrets are nonnegative, so the other outcome may be
dropped in this lower bound. This refutes paying original-channel
posterior local regrets solely by the root local regret and P_R.

The matched J=0 receiver is a channel on a one-dimensional input support;
it is not the tensor product of the original K4 channels applied to the
two posterior marginals. Its score on the pure posterior is zero, just
as required by (D23.4). There is no contradiction to the matched
identity. The example precisely locates the lost residual-channel
compatibility in an overstrong regret shortcut. It does not refute
product-effect cuts or an estimate paying cut geometry and real weights.

## D23.7. One actual binary global cut can have extensive quantum geometry

The following construction improves the first repetition-code test: a
linear erasure code reduces its physical length from `O(m log m)` to
`O(m)`. It is an actual-channel obstruction to bounding arbitrary global
cut geometry by the number of exposed classical bits. It is not a
counterexample to a local-product cut theorem or to a theorem restricted
to original global optimizers.

Fix a compact noise interval I with positive lower endpoint, and fix any
explicit rational number
\[
 0<c_0\le\inf_{p\in I}(4p/3)^4.
 \tag{D23.35}
\]
Every physical four-spin module is in its complete two-dimensional
singlet. In the replacement decomposition
\[
 \mathcal N_p=\eta\,\mathrm{id}+(1-\eta)\mathcal R_2,
 \qquad\eta=1-4p/3,
\]
its true environment has an all-replacement flag with probability
`c_p=(4p/3)^4`. Conditional on this flag, the original four-spin input
is coherently present in the environment, while Bob is maximally mixed.
A dilation with an orthogonal mixture flag is an isometric realization
of the same actual channel. Measuring its retained input in the logical
basis therefore reads a logical bit without error with probability c_p.
The flag is independent of the logical input.

### A deterministic finite construction of a suitable linear code

Let `m>=3` and `L=ceil(8m/c_0)`. There is a full-rank binary matrix
`G in F_2^(L times m)` such that retaining each row independently with
probability c_p leaves rank m with probability at least 7/8, simultaneously
for all p in I. To prove existence, first choose all rows independently
and uniformly in `F_2^m`. For each nonzero v, a row is both retained and
has `g dot v=1` with probability `c_0/2`. A union bound gives
\[
 \begin{aligned}
 \mathbb E_G\Pr(\operatorname{rank}G_{\rm retained}<m)
 &\le (2^m-1)(1-c_0/2)^L\\
 &\le 2^m e^{-4m}<1/8.
 \end{aligned}
 \tag{D23.36}
\]
The last strict bound follows already from `e>2`. Any matrix with failure
probability below one has full rank before erasure. Success probability
is increasing in the row-retention probability, so a witness for c_0
works throughout I.

This existence claim also has a deterministic, finite selection rule.
For partial rows `g_1,...,g_l`, put
\[
 B_l=\sum_{v\ne0}(1-c_0)^{\#\{r\le l:g_r\cdot v=1\}}.
\]
Averaging the next row multiplies B_l by `1-c_0/2`; select the
lexicographically first row whose B is no larger than this average.
After L steps,
`B_L<1/8`; a union bound over nonzero kernel vectors certifies the
claimed erasure-decoding success. All comparisons are rational when
c_0 is rational. Thus the theorem does not require treating a random
numerical code as an existence certificate.

### The actual binary bath instrument and its exact effect

Encode an m-bit string x into L logical four-spin modules as
\[
 |x\rangle_G=\bigotimes_{r=1}^{L}|(Gx)_r\rangle_L.
 \tag{D23.37}
\]
These are orthonormal legal vectors in the complete singlet of
`n=4L` physical spins. On each of two such blocks, observe only the
all-replacement flags. If the retained rows have full rank, the bath
can read the retained logical bits and determine x exactly. Declare
J=0 when both blocks decode successfully and `x dot y=0 mod 2`; group
all other outcomes into J=1. The classical fine outcomes may remain
inside the bath; only J is exposed in this analysis.

The encoded code spaces are invariant for this valid bath instrument's
input effects. On their tensor product its exact effect is
\[
 E_0=s_p P_+,\qquad
 P_+=\sum_{x\cdot y=0}|x,y\rangle_G\langle x,y|,
 \qquad s_p\ge(7/8)^2>1/2.
 \tag{D23.38}
\]
Indeed success depends only on the independent flags. Given successful
flag patterns, the retained logical bits distinguish all x and y, so
coarse graining the resulting orthogonal bath readouts gives precisely
the diagonal parity projector P_+. More than a compressed-effect claim
is needed here: every fine input effect is a scalar times a product of
logical-basis projectors on retained four-spin modules, with identity
on the other modules. Each encoded computational codeword is therefore
an eigenvector of every fine effect. These module-singlet projectors
commute with total spin, so restriction to the complete singlet does
not change this invariance. Consequently the full E_0, and hence its
square root, acts on the encoded space exactly as stated.

This is generally a global,
nonproduct bath POVM. A projective realization can use a clean Naimark
ancilla; it is not falsely identified with a bare Pauli-label projector.

Let `d=2^m` and take the root input
\[
 |u\rangle_G\otimes|u\rangle_G,\qquad
 |u\rangle_G=d^{-1/2}\sum_x|x\rangle_G.
 \tag{D23.39}
\]
It is a pure product across the two actual blocks. Thus R is trivial,
`P_R=0`, and the exposed record has at most one bit of entropy. Nevertheless
\[
 q_0=s_p\frac{d+1}{2d}\ge1/4,
 \qquad
 |\psi_+\rangle=\frac1{\sqrt{d(d+1)/2}}
       \sum_{x\cdot y=0}|x,y\rangle_G.
 \tag{D23.40}
\]
The state in the second expression is the matched Lueders input
posterior. It is not claimed to be a pure state in Bob's two outputs.
The matched residual channel can retain its correlations in the bath.

### Exact entropy and operator-Schmidt witnesses

Let `H_(xy)=(-1)^(x dot y)` be the d-dimensional real Walsh matrix and
let J_d be the all-ones matrix. The coefficient matrix of the pure
posterior is
\[
 A=(J_d+H)/\sqrt{2d(d+1)},\qquad
 AA^T=\frac{I+J_d+\mathbf1 e_0^T+e_0\mathbf1^T}{2(d+1)}.
 \tag{D23.41}
\]
Here `HH^T=dI`. Every vector perpendicular to both 1 and e_0 is an
eigenvector of the reduced density matrix with eigenvalue
`1/[2(d+1)]`, giving that eigenvalue multiplicity at least d-2. Therefore
\[
 S((\psi_+)_1)
 \ge\frac{d-2}{2(d+1)}\log_2[2(d+1)]\ge m/3
 \quad(m\ge3).
 \tag{D23.42}
\]
The other eigenvalues have nonnegative entropy contribution. Purity
and nonnegativity of the J=1 branch's mutual information imply
\[
 \boxed{\mathbb E_J I(A_1:A_2)_{\eta_J}\ge m/6.}
 \tag{D23.43}
\]
Since `n=4 ceil(8m/c_0)`, this lower bound is linear in physical block
length along the constructed sequence; specifically it is at least
`c_0(n-4)/192`.

The operator-Schmidt rank of E_0 on the encoded tensor product is d:
the diagonal projector's coefficient matrix is `(J_d+H)/2`, and
\[
 \det(H+\mathbf1\mathbf1^T)
 =\det H\,[1+\mathbf1^T H^{-1}\mathbf1]=2\det H\ne0,
 \quad H^{-1}=H/d.
 \tag{D23.44}
\]
Local compression cannot increase operator-Schmidt rank. Thus the
original two-block actual bath effect has operator-Schmidt rank at
least `2^m`, despite the single binary exposed record.

### Faithful product roots do not remove the obstruction

Replace each pure root by
\[
 \sigma_{i,\epsilon}=(1-\epsilon)|u\rangle\langle u|
                +\epsilon I_{A_n}/d_n,
 \qquad \sigma_\epsilon=\sigma_{1,\epsilon}\otimes
                              \sigma_{2,\epsilon}.
 \tag{D23.45}
\]
This input is faithful on the complete external tensor-product domain
and still a product across the blocks. Its purifying reference obeys
\[
 S(R)\le2h_2(\epsilon)+2\epsilon\log_2d_n,
 \qquad\mathcal P_R\le5S(R)
 \le10h_2(\epsilon)+10\epsilon\log_2d_n.
 \tag{D23.46}
\]
For the first inequality use entropy concavity in its elementary
mixture upper-bound form; for the second use `I(J:R)<=S(R)` and
`I(J:R|B)<=2S(R)`.

The input trace distance from the pure root is at most `2 epsilon`.
CP trace contraction and normalization of the J=0 branch, whose root
probability is at least 1/4, imply posterior trace distance at most
`32 epsilon` for `epsilon<=1/64`. Entropy continuity on the two input
blocks consequently gives
\[
 \left|I(A_1:A_2)_{\eta_{0,\epsilon}}
               -I(A_1:A_2)_{\psi_+}\right|
 \le128n\epsilon+3h_2(32\epsilon).
 \tag{D23.47}
\]
The J=0 probability changes by at most `2 epsilon`; its ideal mutual
information is at most `2n`. Dropping the other branch therefore gives
the explicit lower bound
\[
 \mathbb E_J I(A_1:A_2)_{\eta_{J,\epsilon}}
 \ge m/6-132n\epsilon-3h_2(32\epsilon).
\]
Taking `epsilon=n^-3` makes the logical penalty tend to zero while
preserving the extensive lower bound (D23.43), up to an o(1) error.

This is a geometric witness, not a global score-optimizer witness.
The original local optimizer deficits are not asserted to be small.
Its precise conclusion is that low classical record entropy, even
with a vanishing logical-reference penalty and faithful product roots,
does not control a general global bath cut's conditional input quantum
correlations. A useful proof interface must preserve local-product
geometry, pay a stronger quantity, or exploit genuine optimizer
information beyond this ledger.

## D23.8. Independent audit of the quantum-flag degradability obstruction

The following results were developed by B/root and independently
rederived here. Let an error-dependent quantum-flag extension have the
specific form
\[
 \widehat K(\rho)=\sum_Pw_P PV_n\rho V_n^\dagger P^\dagger
                     \otimes\sigma_P^F,
 \qquad\operatorname{Tr}_F\widehat K=K.
 \tag{D23.48}
\]
Mixed, nonorthogonal flags are allowed. The assumption is a fixed flag
state conditional on a classical Pauli label, independent of the input;
it is not an assumption about every possible coherent bath extension.
For a fixed input purification the actual RBF state has the Markov
preparation `RB <- P -> F`. Thus
\[
 \begin{aligned}
 I_c(\widehat K,\rho)-I_c(K,\rho)
 &=I(R:F|B)\\
 &\le I(RB:F)\le I(P:F).
 \end{aligned}
 \tag{D23.49}
\]
The last information is the Holevo quantity of `{w_P,sigma_P}`. The
Markov assertion is about the explicit cq preparation, not about a
jointly measured true complementary bath.

A degradable channel has nonnegative coherent information on every
input. For completeness, let its degrading channel have an isometric
extension `B -> E G`. Then `I_c=S(G|E)`, a concave function of the input.
It vanishes on pure inputs by purity of the original channel dilation.
A pure-state decomposition therefore proves nonnegativity. In
particular, if (D23.48) is degradable,
\[
 I(P:F)\ge-I_c(K,\rho)\quad\hbox{for every input rho}.
 \tag{D23.50}
\]

### The simple hash-threshold obstruction

For the flat complete-singlet input omega, put
`L_n=n-log_2 d_n`. The true Pauli bath has the same diagonal w for
all inputs. At the maximally mixed physical input its state is exactly
`diag w`. Hence DPI gives
\[
 \begin{aligned}
 nH_4(p)-S(K^c\omega)
 &=D(K^c\omega\|\operatorname{diag}w)\\
 &\le D(V_n\omega V_n^\dagger\|I/2^n)=L_n.
 \end{aligned}
 \tag{D23.51}
\]
Since Bob's entropy is at most n,
\[
 \boxed{I(P:F)\ge n[H_4(p)-1]-L_n.}
 \tag{D23.52}
\]
The unique root of `H_4(p)=1` in `(0,1/4)` is the usual hash point
(approximately 0.1892896 in our total-Pauli-error convention). Only
above that point does (D23.52) alone imply linear flag information.
This limitation disappears with the following stronger actual input.

### An explicit rare-mixture witness works on every nonzero compact interval

Write `delta_p=(4p/3)^4` and fix a positive lower bound
`delta_0<=inf_I delta_p`. On A4 choose orthogonal logical pure inputs
`|0_L>,|1_L>` and let `rho_q=(1-q)|0_L><0_L|+q|1_L><1_L|`.
The actual channel has the exact receiver decomposition
\[
 K_4=\delta_p\mathcal R_{16}+(1-\delta_p)\mathcal L_p,
 \qquad K_4(|0_L\rangle\langle0_L|)\succeq\delta_p I_{16}/16.
 \tag{D23.53}
\]
The map L_p is CPTP because all remaining terms in the replacement
mixture are CPTP. The coherent information of each pure endpoint is
zero. Thus the mixture's coherent information is the difference of
the receiver and bath Holevo quantities. Donald's relative-entropy
identity and (D23.53) give
\[
 \chi_B\le q D(B_1\|B_0)\le q\log_2(16/\delta_p).
 \tag{D23.54}
\]
In the actual bath, measuring only the mixture flag is allowed. In its
all-replacement branch the complete input is available; the two
orthogonal logical inputs are distinguishable without error. Bath
data processing and the classical flag chain rule therefore give
\[
 \chi_E\ge\delta_p h_2(q).
 \tag{D23.55}
\]
No environment readout has been added to Bob in this estimate. It is
an information lower bound inside the true complementary channel.
Set the explicit, possibly extremely small, positive constant
\[
 q_0=2^{-[\log_2(16/\delta_0)+1]/\delta_0}.
 \tag{D23.56}
\]
Since `h2(q)>=q log_2(1/q)`, throughout I we have
\[
 \begin{aligned}
 I_c(K_4,\rho_{q_0})
 &=\chi_B-\chi_E\\
 &\le q_0[\log_2(16/\delta_p)
                  -\delta_p\log_2(1/q_0)]\le-q_0.
 \end{aligned}
 \tag{D23.57}
\]
For any even n, let `m=floor(n/4)`. Tile m legal A4 modules with the
same state; if `n=4m+2`, append a pure two-spin singlet. Their product
is a legal input in the complete A_n. The actual physical noise is a
product, so coherent information adds and the pure appended pair
contributes zero. Consequently (D23.50) yields
\[
 \boxed{\widehat K_{n,p}\ \hbox{degradable}
 \quad\Longrightarrow\quad I(P:F)\ge\lfloor n/4\rfloor q_0}
 \quad(p\in I).
 \tag{D23.58}
\]
This rules out an exact degradable extension of form (D23.48) with
sublinear Pauli-flag Holevo information on every fixed compact interval
of strictly positive noise. The constant is small and should not be
confused with an optimized capacity bound. It is a structural obstruction
to a low-information degrader shortcut.

### Approximate degradability uses the small reference, not Bob's dimension

Suppose a degrading map has half-diamond error at most epsilon in [0,1]. On the
tiled witness, the purifying reference has dimension `2^m`. Winter's
conditional-entropy continuity bound gives, with
`g(epsilon)=(1+epsilon)h2(epsilon/(1+epsilon))`,
\[
 I(R:\widehat E)\le I(R:\widehat B)
                      +2m\epsilon+g(\epsilon).
 \tag{D23.59}
\]
To see the direction, the reconstructed bath is obtained from the
receiver, and its R joint state is within epsilon of the true bath's
joint state. DPI followed by continuity of `S(R|E)` proves (D23.59).
Purity gives `I(R:widehat E)-I(R:widehat B)=-2I_c(widehat K)`, so
\[
 I_c(\widehat K,\rho_{q_0}^{\otimes m})
 \ge-m\epsilon-g(\epsilon)/2.
\]
Combining this with (D23.49) and (D23.57) proves
\[
 \boxed{I(P:F)\ge m(q_0-\epsilon)-g(\epsilon)/2.}
 \tag{D23.60}
\]
Thus a vanishing-error version still needs linear flag information.
The definition of the error must include the correct true complement
of the flagged channel; using the original unflagged complement as
that target would be a different assertion.

## D23.9. Current disposition

The exact matched identity, the low-information classical-Pauli paid
regret theorem, and the stated error-dependent quantum-flag obstruction
pass independent audit. The quantum-memory helper needs its signed
correction and a factor four in the general coupling bound. Exposing
all errors can create extensive clairvoyant terminal regret even at an
actual exact optimizer. Arbitrary global cuts can hide extensive quantum
input geometry in a single classical bit. These facts constrain the
legitimate next proof interface; they do not establish an effective
actual G_n tail.

The remaining theorem needs a cut which both simplifies the same
remaining joint optimization and has a genuinely sublinear cumulative
transport/disclosure cost. It must preserve local-product residual
geometry or explicitly pay its failure, retain common inputs before
reoptimization, and control the unrevealed remainder. No such complete
actual construction has been proved here. The actual effective tail is
OPEN.
