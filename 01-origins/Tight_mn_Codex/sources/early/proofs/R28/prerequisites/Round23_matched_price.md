# C23 — external regret, modular transport, and the cost of revealing noise

All logarithms are base two. We keep the actual complete-singlet channel
and whole true bath of `../TARGET.md`. This chapter proves quantitative
regret interfaces and an actual all-block obstruction. It does not prove
the actual effective gain tail. The new positive low-information flag
estimate was developed by A and independently reconstructed here; it is
credited as a joint interface, not an independent originality claim.

## C23.1. A fixed-channel modular identity without an optimizer assumption

Let F:A->B have complementary channel F^c:A->E. Let beta be faithful on
an allowed input support P, and let rho be supported in P. Restrict output
logarithms to the supports of F(beta) and F^c(beta). Positivity guarantees
that all corresponding rho outputs have smaller support, so these
logarithms and relative entropies are well-defined. Define the modular
score operator on P by
\[
 Z_{F,\beta}=\log_2\beta
 +2F^{c\dagger}(\log_2F^c\beta)
 -2F^\dagger(\log_2F\beta).
 \tag{C23.1}
\]
Output logarithms can be extended arbitrarily outside their indicated
supports before applying the adjoints; their compression back to P is
independent of that extension. Trace preservation gives
\[
 \operatorname{Tr}\beta Z_{F,\beta}=t_F(\beta).
 \tag{C23.2}
\]
The derivative of t on trace-zero directions is Tr(delta rho Z). Its
identity-multiple derivative term therefore never enters the formulas.
Expanding the three relative entropies directly proves
\[
\boxed{
 \begin{aligned}
 t_F(\rho)-t_F(\beta)
 -\operatorname{Tr}(\rho-\beta)Z_{F,\beta}
 &=D(\rho\|\beta)+2D(F^c\rho\|F^c\beta)
                 -2D(F\rho\|F\beta)\\
 &=:\mathfrak d_{F,\beta}(\rho).
 \end{aligned}}
 \tag{C23.3}
\]
For example `S(rho)-S(beta)=-D(rho||beta)-Tr(rho-beta)log beta`;
substitution, with coefficients `2,-2,-1`, proves every sign in (C23.3).
Data processing bounds each output divergence between zero and the input
divergence. Therefore
\[
 \boxed{-D(\rho\|\beta)\le\mathfrak d_{F,\beta}(\rho)
                  \le3D(\rho\|\beta).}
 \tag{C23.4}
\]
No dimension, minimum eigenvalue, covariance or optimizer appears in these
constants. This is a relative-entropy remainder estimate, not a trace-norm
Lipschitz estimate for the possibly large modular operator Z.

Let a_F be any valid score ceiling on the declared domain, and put
`d_F(rho)=a_F-t_F(rho)`. Rearranging gives the useful transport inequality
\[
 \boxed{d_F(\rho)\le d_F(\beta)
 -\operatorname{Tr}(\rho-\beta)Z_{F,\beta}
 +D(\rho\|\beta).}
 \tag{C23.5}
\]
Its reverse lower bound has `-3D` in place of `+D`.
If beta attains the declared ceiling, so `a_F=t_F(beta)` is the exact
optimum value, stationarity on its support face gives
`P Z P=a_F P`, and (C23.5) reduces to the inherited face theorem
`0<=d_F(rho)<=D(rho||beta)`. Without that stationarity the affine term in
(C23.5) cannot be dropped.

## C23.2. The same constants survive an arbitrary quantum boundary

Let C be untouched quantum memory and work with the helper score
\[
 t_{F|C}(\rho_{CA})=2S(CB)-2S(CE)-S(CA)+S(C).
 \tag{C23.6}
\]
The maps to CB and CE both retain C; they are not asserted to be each
other's complementary channels on CA. The modular operator is
\[
\begin{aligned}
 Z_{F|C,\beta}={}&\log\beta_{CA}
 +2(\mathrm{id}_C\otimes F^c)^\dagger\log\beta_{CE}\\
 &-2(\mathrm{id}_C\otimes F)^\dagger\log\beta_{CB}
 -\log\beta_C\otimes I_A,
\end{aligned}
 \tag{C23.7}
\]
where tensor ordering in the last term means the natural embedding on CA.
The same entropy expansion yields
\[
\begin{aligned}
 \mathfrak d_{F|C,\beta}(\rho)
 &=D_{CA}+2D_{CE}-2D_{CB}-D_C\\
 &=(D_{CA}-D_C)+2[(D_{CE}-D_C)-(D_{CB}-D_C)].
\end{aligned}
 \tag{C23.8}
\]
Here every D is the relative entropy of the rho and beta marginal on its
subscript. Since both channels retain C, DPI gives
\[
 0\le D_{CB}-D_C,\ D_{CE}-D_C\le D_{CA}-D_C.
\]
Consequently
\[
 \boxed{-\mathcal D_C\le\mathfrak d_{F|C,\beta}(\rho)
                   \le3\mathcal D_C,\qquad
 \mathcal D_C=D_{CA}-D_C\ge0.}
 \tag{C23.9}
\]
Thus a complete quantum boundary does not worsen the modular remainder
constants. This does not restore positivity of the raw cut penalty
`P_R-P_C` in the target; it controls a different, explicitly centered
quantity. Every support qualification in C23.1 remains necessary.

## C23.3. A common instrument isolates the exact unpaid affine regret witness

Let `{L_j:A->A_j}` be an efficient input instrument,
`sum_j L_j^dagger L_j=I`. Let F_j:A_j->B_j be the same declared residual
channel for the two roots rho and beta. They may be the matched channels
constructed from a true bath cut. Define
\[
 \begin{aligned}
 q_j&=\operatorname{Tr}L_j\rho L_j^\dagger,&
 \eta_j&=L_j\rho L_j^\dagger/q_j,\\
 r_j&=\operatorname{Tr}L_j\beta L_j^\dagger,&
 \beta_j&=L_j\beta L_j^\dagger/r_j.
 \end{aligned}
 \tag{C23.10}
\]
Assume `D(rho||beta)<infinity`. Then `q_j>0` implies `r_j>0` and the
reference-support hypotheses hold in every populated branch. The flagged
instrument channel and its direct-sum logarithm give
\[
 \sum_jq_jD(\eta_j\|\beta_j)
 \le D(\rho\|\beta)-D(q\|r)=:\mathcal D\ge0.
 \tag{C23.11}
\]
Set `E_j=L_j^dagger L_j`, `Z_j=Z_(F_j,beta_j)`. For any declared valid
branch ceiling a_j, define the input operator
\[
 \boxed{H_{\mathcal I,\beta}
 =\sum_j\bigl[a_jE_j-L_j^\dagger Z_jL_j\bigr].}
 \tag{C23.12}
\]
The operator is not asserted positive. From (C23.2)–(C23.3),
\[
 \begin{aligned}
 \sum_jq_j[a_j-t_{F_j}(\eta_j)]
 &=\operatorname{Tr}\rho H_{\mathcal I,\beta}
        -\sum_jq_j\mathfrak d_{F_j,\beta_j}(\eta_j).
 \end{aligned}
 \tag{C23.13}
\]
Combining (C23.4) and (C23.11) proves the dimension-free affine witness
bound
\[
 \boxed{\operatorname{Tr}\rho H_{\mathcal I,\beta}-3\mathcal D
 \le\mathbb E_q d_{F_j}(\eta_j)
 \le\operatorname{Tr}\rho H_{\mathcal I,\beta}+\mathcal D.}
 \tag{C23.14}
\]
This is useful when the conditional comparator is not an optimizer:
all nonlinear remainder is paid by the actual root divergence, while
the exact missing nonstationarity/ceiling cost is exposed as one operator.
If every beta_j attains its declared ceiling on the relevant face, the
compressed witness vanishes and the inherited logarithmic-regret theorem
is recovered. Being optimal only inside a smaller face does not imply
that it attains a ceiling defined on a larger domain.
The complete-memory version follows from C23.9 and the same instrument
on CA. In its upper bound one can retain the smaller average conditional
surplus, or conservatively use the same root budget in (C23.11).

For a genuinely composed efficient instrument tree, apply (C23.14) once
to its leaf instrument and leaf channels. This has no tree-depth factor.
It is **not** legitimate to apply the remaining budget (C23.11) at every
intermediate level and add the upper bounds: posterior divergences are
remaining budgets, not disjoint DPI decrements. Nor do repeated endpoint
measurements automatically constitute one nondisturbing physical tree.

## C23.4. Actual exact-root optimizers can have extensive terminal channel regret

This theorem is about the actual Pauli bath and actual optimizing inputs,
not a generic replacement channel. Write
\[
 W_{n,p}=\sum_{P}\sqrt{w_P}\,PV_n\otimes|P\rangle_E,
 \qquad w_P=(1-p)^{n-|P|}(p/3)^{|P|}.
 \tag{C23.15}
\]
Reveal the physical Pauli error label one site at a time. Each step has
four outcomes. A prefix h has an input-independent probability w_h and
input effect `E_h=w_h I`. Its efficient input operator is
`L_h=sqrt(w_h)I`, so for **every** root rho
\[
 \eta_h=\rho.
 \tag{C23.16}
\]
At a complete leaf P the residual channel is the isometry
`rho -> PV_n rho V_n^dagger P^dagger`; its environment is fixed and
\[
 t_{F_P}(\rho)=S(\rho),\qquad a_{F_P}=\log_2d_n.
 \tag{C23.17}
\]
Choose any exact original optimizer alpha_n. Its original regret is zero,
and the input comparison rho=beta=alpha_n has zero relative entropy at
every node. Nevertheless its terminal expected branch regret is exactly
\[
 \boxed{\mathcal R_n^{\rm reveal}
 =\log_2d_n-S(\alpha_n).}
 \tag{C23.18}
\]
The modular witness in (C23.12) has this same expectation; its nonlinear
remainder is zero. Thus the witness cannot be omitted even at an exact
root optimizer.

### An explicit all-n lower bound, uniform on an actual noise interval

Put `H_4(p)=h_2(p)+p log_2 3`. For any full-singlet input and full
purifier, every individual physical spin has marginal I/2. This follows
from global SU(2) invariance and irreducibility of the one-spin action.
For the product physical channel, the mutual-information chain rule and
data processing yield
\[
 \begin{aligned}
 I(R:B^n)
 &=\sum_{i=1}^n I(R:B_i|B_{<i})\\
 &\le\sum_{i=1}^n I(RB_{<i}:B_i)\\
 &\le\sum_{i=1}^n I(RA_{\ne i}:B_i)
 =n[2-H_4(p)].
 \end{aligned}
 \tag{C23.19}
\]
For the second inequality, before all other local physical channels
`RA_(ne i)` purifies A_i; processing and tracing parts of that reference
produces `RB_<i`. The final equality uses A_i=I/2: its reference-output
state is isometric to a Bell pair sent through N_p, whose four Bell
eigenvalues are `1-p,p/3,p/3,p/3`.

The score also equals `2I(R:B)-3S(alpha)`. Since every pure legal input
has score zero, `a_n>=0`. Applying (C23.19) at an exact optimizer gives
\[
 S(\alpha_n)\le\frac{2n}{3}[2-H_4(p)].
 \tag{C23.20}
\]
H_4 is increasing for `0<p<3/4`, because its derivative is
`log_2[3(1-p)/p]`. At p=1/8,
\[
 h_2(1/8)=3-\tfrac78\log_27>\tfrac12,
 \qquad\tfrac18\log_23>\tfrac3{16},
 \tag{C23.21}
\]
where the two strict inequalities follow from the exact integer facts
`7^7<2^20` and `9>8`. Therefore `H_4(p)>11/16` for every
`p in [1/8,1/4)`, and
\[
 S(\alpha_n)<7n/8.
 \tag{C23.22}
\]
The central binomial coefficient is the largest of the n+1 binomial
coefficients, so
\[
 d_n=\binom n{n/2}/(n/2+1)
 \ge\frac{2^n}{(n+1)(n/2+1)}.
 \tag{C23.23}
\]
Consequently
\[
 \boxed{\mathcal R_n^{\rm reveal}
 >\frac n8-\log_2(n+1)-\log_2(n/2+1).}
 \tag{C23.24}
\]
This is a linear asymptotic lower bound for every exact optimizer, every
even n, and the whole stated p interval. The conservative lower bound is
positive for even n>=128. More generally a root with score at least
`-delta` satisfies the same bound minus `delta/3`.

This refutes any universal transport claim that small original regret,
constant-outcome local cuts and a small input-divergence ledger alone
force sublinear **conditional-channel** regret. It does not contradict
the old face theorem, which requires an exact optimizer for the same
terminal channel. Nor is it a counterexample to the G tail.

### The positive regret can be extensive even when the actual logical price is sublinear

This strengthening uses the inherited regularized operational equality
`a_n/n -> Q(N_p)` and the standard/inherited inequality
`I_c(K_n,rho)<=n Q(N_p)`. Let `ell_n=I(R:E)_alpha`. Since
`a_n=I_c-ell_n` and `S(alpha_n)=a_n+2ell_n`,
\[
 0\le\ell_n\le nQ-a_n=o(n),\qquad
 S(\alpha_n)/n\longrightarrow Q.
 \tag{C23.25}
\]
The full Pauli record has input-independent probabilities, so the exact
matched identity gives its logical price
\[
 \mathcal P_R^{\rm reveal}(\alpha_n)=2\ell_n=o(n),\qquad
 \mathcal R_n^{\rm reveal}/n\longrightarrow1-Q.
 \tag{C23.26}
\]
Here `log d_n/n ->1`. Also C23.25 gives both `a_n/n ->Q` and
`S(alpha_n)/n ->Q`, so `a_n=2I(R:B)-3S(alpha_n)` implies
`I(R:B)/n ->2Q`. Dividing C23.19 by n therefore gives
`Q<=1-H_4(p)/2<1`, using only the inherited operational equality.
Thus a positive branch regret
cannot be paid by this small logical price alone. The extensive branch
ceiling increase and extensive regret must cancel each other.

There is no purely clairvoyant input-choice explanation for this example:
all isometry branches have the **same** flat optimizing input. Even
requiring a common input across branches does not permit moving the
state-dependent logical price outside the root optimization. Exactly,
\[
 \log d_n-a_n
 =[\log d_n-S(\alpha_n)]+\mathcal P_R^{\rm reveal}(\alpha_n).
 \tag{C23.27}
\]

## C23.5. A positive paid-regret theorem for low-information diagonal flags

This is A's paid closure specialized and strengthened to external regret.
We reproduce its proof to expose exactly which budget is paid. Let the
actual n-site Pauli error string X have product law w. Let J be a
classical record obtained from X by a stochastic rule independent of the
input. Diagonal projective bath cuts are a special case. For a stochastic
rule retain the extra measurement ancilla in the whole environment.
Write `q_j=Pr(J=j)` and `nu_j=law(X|J=j)`; the conditional receiver
channel is the actual Pauli mixture K_(nu_j) with the same full-singlet
embedding. Its input effect is `q_j I`, so all posteriors equal rho.

Let the error-information budget be
\[
 D_J:=I(X:J)=\sum_jq_jD(\nu_j\|w)\le H(J).
 \tag{C23.28}
\]
Define the concave nondecreasing function
\[
 \phi(x)=h_2(u)+u\log_23,\qquad u=\min\{x,3/4\}.
 \tag{C23.29}
\]
For a single conditioned law nu, sequential maximal coupling to the
product w, Pinsker in bits and Cauchy--Schwarz construct a coupling with
mean Hamming displacement
\[
 d(\nu,w)\le\sum_i\mathbb E\operatorname{TV}
          (\nu(X_i|X_{<i}),w_i)
 \le\sqrt{\frac{n\ln2}{2}D(\nu\|w)}.
 \tag{C23.30}
\]
The second coupled marginal remains w because its conditional law given
the entire past is w_i. Let Delta be the Pauli displacement of the two
coupled error strings, ignoring irrelevant scalar phases. It has
\[
 H(\Delta)\le n\phi(d(\nu,w)/n).
 \tag{C23.31}
\]
Indeed sum the site entropies, maximize each with fixed nonidentity
probability, use concavity, and use the absolute ceiling `2n` when the
mean bound exceeds 3n/4.

For any fixed purified input, the two Bob outputs are related by a
Delta-controlled Pauli. Its reference R is independent of Delta, and the
conditional mutual information `I(R:B|Delta)` is unchanged. The chain
rule therefore bounds the change of `I(R:B)` by `H(Delta)`, not twice
that quantity. Since `t=2I(R:B)-3S(rho)`, uniformly for all inputs
\[
 |t_{\nu}(\rho)-t_w(\rho)|
 \le2n\phi\!\left(\sqrt{\frac{\ln2}{2n}D(\nu\|w)}\right).
 \tag{C23.32}
\]
The composition of phi with sqrt is concave and nondecreasing.
Averaging and using (C23.28) gives
\[
 \boxed{\sum_jq_j\sup_\rho|t_{\nu_j}(\rho)-t_w(\rho)|
 \le C_{\rm flag}(n,D_J)
 :=2n\phi\!\left(\sqrt{\frac{\ln2\,D_J}{2n}}\right).}
 \tag{C23.33}
\]
Let `a_j=max t_(nu_j)` and `a_w=max t_w`. Their domains are the same
complete legal input space, so
\[
 \sum_jq_j a_j-a_w\le C_{\rm flag}(n,D_J).
 \tag{C23.34}
\]
For the actual matched flag, let
`P_R^J(rho)=I(J:R)+2I(J:R|B)>=0`. The exact identity in the target says
`sum q_j t_(nu_j)(rho)=t_w(rho)+P_R^J(rho)`. Hence
\[
 \boxed{\mathbb E_J[a_j-t_{\nu_j}(\rho)]
       +\mathcal P_R^J(\rho)
 \le[a_w-t_w(\rho)]+C_{\rm flag}(n,D_J).}
 \tag{C23.35}
\]
There is no hidden optimized joint gap on the right. For an external
exact local optimizer alpha, the initial regret vanishes. Both terms on
the left are nonnegative, so this controls their sum. If
`D_J=O(log n)`, the explicit cost is
`O(sqrt(n log n) log n)=o(n)`; for a fixed constant budget it is
`O(sqrt n log n)`. If `D_J=o(n)` it is still explicitly `o(n)`, though
its eventual dyadic use requires the appropriate quantitative rate.

The same theorem applies once to the **entire** classical error record
of a sequential diagonal-flag tree: replace J by its complete transcript.
Thus the terminal regret and total matched logical price have no extra
tree-depth factor. Independent random bits in the transcript have no
cost because D_J is mutual information with X, not transcript entropy.
Full Pauli revelation has `D_J=nH_4(p)`, so the linear cost allowed here
is fully consistent with the obstruction C23.24–27.

For product flags on independent actual blocks, this theorem supplies the
sum of the two local costs. It has not been extended here to arbitrary
coherent bath cuts: a diagonal classical error posterior is essential to
the coupling proof. Keeping that restriction visible is part of the result.

## C23.6. A true paid reduction that preserves the external local comparator

Take two independent local diagonal flags, with branch probabilities
`q_j=q_(1,j1)q_(2,j2)`, independent of every input. Their residual channel
is `F_j=K_(nu1,j1) tensor K_(nu2,j2)`. Let
\[
 A_j(\tau):=t_{F_j}(\tau)-a_{1,j_1}-a_{2,j_2},\qquad
 \sigma=\alpha\otimes\alpha,
 \tag{C23.36}
\]
where alpha is an external exact original local optimizer. The conditional
input is unchanged because all effects are scalar. Applying the matched
identity separately to tau and sigma gives the **exact** relation
\[
 \begin{aligned}
 t_F(\tau)-2a_n
 ={}&\mathbb E_j A_j(\tau)-\mathcal P_R^J(\tau)\\
 &+\sum_{i=1}^2\left\{
   \mathbb E_{j_i}[a_{i,j_i}-t_{i,j_i}(\alpha)]
                  +\mathcal P_{R_i}^{J_i}(\alpha)\right\}.
 \end{aligned}
 \tag{C23.37}
\]
For the product comparator the joint logical penalty is the sum of local
penalties. The branch ceiling is additive on that comparator, not asserted
to be the joint optimum. Applying C23.35 to each local brace proves
\[
 \boxed{G_n\le\mathbb E_j A_j(\tau_*)
              -\mathcal P_R^J(\tau_*)
              +C_{\rm flag}(n,D_{J_1})+C_{\rm flag}(n,D_{J_2}),}
 \tag{C23.38}
\]
where tau_* is the actual exact joint optimizer. No joint-marginal
optimality assumption was made. The quantity A_j keeps both conditional
marginal regrets: if Xi_j is the conditional interaction score, then
\[
 A_j(\tau)=\Xi_j(\tau)-\sum_{i=1}^2
                  [a_{i,j_i}-t_{i,j_i}(\tau_i)].
 \tag{C23.39}
\]
Dropping these positive regrets may lose an essential cancellation.

This is an actual paid-conditioning interface with a computable local
comparison cost. It still does not establish the tail. With a trivial
record, its unknown part is exactly the initial gap; with the complete
Pauli record, the branches are isometries but the explicit flag cost is
linear. A useful cut must achieve a genuine simplification of the
residual signed term at a sublinear error-information cost, or support an
amortized reduction in which these costs telescope. Existence of such a
cut/sequence for the actual optimizing family is the first remaining
physical estimate.

## C23.7. An exact operator certificate with no independent branch maxima

We next give a fully specified operator target. This is a certificate
interface, not a proof that its bound is small. It prevents us from
replacing the actual optimization by independent conditional optimizers.

Let F be any finite-dimensional channel with its declared whole
complement F^c. Faithful density operators x, y, z below act on A, E, B,
respectively, after removing fixed null output supports. Set
\[
 \mathcal W_F(x,y,z)
 =\log x+2F^{c\dagger}(\log y)-2F^\dagger(\log z).
 \tag{C23.40}
\]
The finite-channel maximum has the exact variational expression
\[
 \boxed{a_F=
 \sup_{x>0,\,y>0}\ \inf_{z>0}\
       \lambda_{\max}\mathcal W_F(x,y,z),}
 \qquad \operatorname{Tr}x=\operatorname{Tr}y=\operatorname{Tr}z=1.
 \tag{C23.41}
\]
To prove this, Gibbs' variational principle, including singular-state
limits, says
\[
 -S(\rho)=\sup_{x>0}\operatorname{Tr}\rho\log x,
 \qquad
 S(\omega)=\inf_{z>0}-\operatorname{Tr}\omega\log z.
\]
Therefore, for fixed x and y,
\[
 \begin{aligned}
 &\sup_\rho\left\{
    \operatorname{Tr}\rho[\log x+2F^{c\dagger}\log y]
                          +2S(F\rho)\right\}\\
 &\hspace{8mm}=
 \inf_{z>0}\sup_\rho
          \operatorname{Tr}\rho\mathcal W_F(x,y,z)
 =\inf_{z>0}\lambda_{\max}\mathcal W_F(x,y,z).
 \end{aligned}
 \tag{C23.42}
\]
The minimax interchange here is legitimate: rho ranges over a compact
convex state space; the objective is affine in rho and convex continuous
in faithful z because minus the matrix logarithm is operator convex.
An infimum at the boundary is taken as a faithful limit. Taking the
supremum over x,y now proves C23.41. No exchange between x,y and z is
made, and the order of these quantifiers cannot be reversed freely.

For the actual product channel `F=K_n tensor K_n`, an effective gain
bound `G_n<=h_n` is consequently equivalent to the following operator
statement, with an arbitrarily small eta for unattained infima:
\[
 \boxed{
 \begin{gathered}
 \forall x>0,\ y>0,\ \forall\eta>0,\ \exists z>0:\\
 \mathcal W_{K_n\otimes K_n}(x,y,z)
      \le(2a_n+h_n+\eta)I.
 \end{gathered}}
 \tag{C23.43}
\]
This uses the entire actual bath and a common input optimization. There
is no independent branch maximum. Any representation-theoretic or
potential argument would have to construct this adapted z, or prove a
comparably strong entropy inequality. The equivalence itself is not a
new upper bound and does not reduce the outer dimension automatically.

There is a concrete numerical falsification target for a proposed
construction: fixing x,y leaves the convex optimization C23.42. A primal
state rho supplies a lower certificate for its optimum; a z with a
certified operator upper bound supplies an upper certificate. Thus a
specific x,y and primal rho with value greater than `2a_n+h_n` falsify a
claimed universal bound when `a_n` has an independent upper certificate.
A positive eigenvalue for one proposed z only falsifies that proposed
choice of z; it does not falsify the infimum or the capacity bound.

### Fixing Bob's logarithm at the external optimizer is already false

The quantifier allowing z to adapt is essential, even in the simplest
actual one-block setting whose optimum is known. Use the inherited K4
theorem `a_4=0` for `p in [63/256,1/4)`, and choose as exact optimizer
alpha the pure product of physical singlets `(12)(34)`. Let psi be the
orthogonal pure four-spin singlet obtained by coupling the two triplets
of `(12)` and `(34)` to total spin zero. At positive p Bob's output of
alpha is faithful. Put `z=K_4(alpha)` independently of x,y. Taking x to
psi and y to `K_4^c(psi)` by faithful limits, and evaluating the maximum
eigenvalue at psi, gives
\[
 \begin{aligned}
 \sup_{x,y}\lambda_{\max}\mathcal W_{K_4}(x,y,K_4\alpha)
 &\ge2D(K_4\psi\|K_4\alpha)>0.
 \end{aligned}
 \tag{C23.44}
\]
Indeed the expectation of log x tends zero, the environment entropy of
pure psi equals its Bob entropy, and the expression reduces exactly to
the indicated relative entropy. For a quantitative certificate use the
physical observable `Z_1 Z_2` of norm one. Its expectations on alpha and
psi are -1 and 1/3, respectively. Depolarizing noise multiplies this
two-spin Pauli observable by `lambda_p^2`, where
`lambda_p=1-4p/3`. Hence their noisy outputs have trace distance at least
`2 lambda_p^2/3`. Quantum Pinsker in bits proves
\[
 \boxed{2D(K_4\psi\|K_4\alpha)
 \ge\frac{16}{9\ln2}\left(1-\frac{4p}{3}\right)^4>0.}
 \tag{C23.45}
\]
This strictly positive lower bound contradicts the desired fixed-z
operator ceiling `a_4=0`. It does not contradict the exact optimized
certificate C23.41: choosing the correct adapted z repairs the bound.
The obstruction is not numerical and holds on the whole stated interval.
Root support-face stationarity alone cannot replace that adaptation.

The related Bregman literature does not remove this obstruction. Our
score has exact remainder C23.3 of either sign; global concavity of t
is not available. In particular a relative-smoothness estimate or an
exponentiated-gradient stationary point is not a certified global
converse. A claimed automatic extension of convex Blahut--Arimoto
convergence to the present t would need an additional hypothesis.

## C23.8. Interface to entanglement-of-formation potentials and earlier count reduction

Wilde's primary-source one-step formation-potential theorem controls
an increment of `I(W:B')+E_F(A'A:B'|W)` for arbitrary mixed states and
classical W. Its proof uses compatible pure decompositions and a
formation-relocation inequality. Importantly it keeps the chosen
decomposition and its payment in the same optimization; it does not
make the decomposition label a free resource. Winter--Yang's potential
capacity construction likewise controls an amortized resource task.
Their tasks and potentials are not the score t or the quantum capacity
under study here.

A useful adaptation must prove an actual one-step signed inequality for
the matched conditional channel and full boundary, and give a small
initial potential plus summable forcing. It must pay the affine witness
C23.12 or otherwise retain its cancellation, rather than declaring
posterior inputs to remain optimizers. C23.24--27 show that the original
logical price by itself cannot pay the conditional optimizer regret.
C23.43 specifies a universal operator certificate which such a theorem
would have to imply at the endpoint. We have not constructed such a
sublinear potential.

For a concrete low-cost cut one may disclose only the full Pauli type
`T=(n_I,n_X,n_Y,n_Z)`. It has at most `binom(n+3,3)` values, hence
\[
 I(X:T)=H(T)\le3\log_2(n+1).
 \tag{C23.46}
\]
The conditional channel is exactly the permutation average of one Pauli
pattern of that type. C23.35 pays its entire external regret and logical
price at an explicit sublinear cost. This is a new payment interface to
an existing structure, not a new canonical-to-microcanonical reduction:
Round18 already proved stronger uniform fixed-weight and Gaussian-count
functional reductions with `O(sqrt(n)log n)` and `O(log n)` errors,
respectively. Those arguments retain arbitrary quantum memory. The
present theorem adds a depth-free optimizer-regret-plus-price budget
for the actual whole flag. None of these classical count reductions
controls the coherent joint compatibility inside a shell; that missing
operator/entropy constraint is still required.

## C23.9. The true cut price is concave and has a positive modular gradient

This is a stronger operator interface than the scalar bound alone. It
holds for an arbitrary actual efficient matched bath cut, including a
coherent cut. It does not require diagonal Pauli posteriors.

Let the original isometry be W:A->BE. Copy the cut outcome coherently
into J, defining
\[
 U=\sum_j|j\rangle_J\otimes(I_B\otimes\Pi_j)W:
       A\longrightarrow BJE'.
 \tag{C23.47}
\]
Here E' is the retained whole original environment after the copy; its
marginal is pinched, whereas JE' jointly retains the original coherence
by an isometry. Do not identify E' alone with the original complement.
Let R fully purify the input. The enhanced receiver channel is G:A->BJ;
forgetting J recovers F. For its pure joint output RBJE',
\[
 \begin{aligned}
 I(R:J|B)&=S(J|B)+S(J|E'),\\
 I(R:J)&=S(J)+S(J|BE').
 \end{aligned}
 \tag{C23.48}
\]
Every state appearing in these conditional entropies is a fixed linear
image of the input rho. Conditional entropy and ordinary entropy are
concave. Hence the actual cut price
\[
 \mathcal P(\rho):=I(R:J)+2I(R:J|B)
 \tag{C23.49}
\]
is a nonnegative concave function of the input rho. The assertion refers
to the full-purifier, unconditioned price; it makes no concavity or sign
claim for the helper difference `P_R-P_C`.

Extend any normalized score to a degree-one function on positive inputs:
\[
 \begin{aligned}
 \widehat t_F(X)&=(\operatorname{Tr}X)
           t_F(X/\operatorname{Tr}X)\\
 &=2S(FX)-2S(F^cX)-S(X)
           -(\operatorname{Tr}X)\log_2\operatorname{Tr}X.
 \end{aligned}
 \tag{C23.50}
\]
The unnormalized entropy here is `S(X)=-Tr X log X`. Its derivative at a
normalized faithful beta is exactly Z_(F,beta), including the identity
term: the derivative constants in the three entropies cancel that of
the trace-log-trace term. For the efficient common input instrument,
\[
 \widehat{\mathcal P}(X)
 =\sum_j\widehat t_{F_j}(L_jXL_j^\dagger)-\widehat t_F(X).
 \tag{C23.51}
\]
The chain rule therefore gives the exact gradient
\[
 \boxed{\mathcal L_{\mathcal I,\beta}
 :=\nabla\widehat{\mathcal P}(\beta)
 =\sum_jL_j^\dagger Z_{F_j,\beta_j}L_j-Z_{F,\beta}.}
 \tag{C23.52}
\]
All references and output logarithms obey C23.1's support conventions.
The degree-one extension of a concave normalized function is concave.
Its tangent majorizes it, and Euler's identity gives
\[
 \widehat{\mathcal P}(X)
 \le\operatorname{Tr}X\mathcal L_{\mathcal I,\beta},\qquad
 \operatorname{Tr}\beta\mathcal L_{\mathcal I,\beta}
     =\mathcal P(\beta).
 \tag{C23.53}
\]
Since the left side is nonnegative for every positive X in the declared
input face, the gradient has the rigorous operator sign
\[
 \boxed{\mathcal L_{\mathcal I,\beta}\ge0.}
 \tag{C23.54}
\]
This is an actual physical operator majorant of the logical price. A
small beta-expectation of this positive operator is not a dimension-free
operator-norm bound; a nearly singular reference remains a real issue.

### Its nonlinear remainder is an explicit sum of DPI deficits

Write D_Z for the relative entropy between the rho and beta output on
Z under the same U in C23.47, and D_A for the input divergence. Direct
entropy expansion in C23.48 proves
\[
 \begin{aligned}
 \mathcal B_{\mathcal P}(\rho\|\beta)
 &:={\operatorname{Tr}\rho\mathcal L_{\mathcal I,\beta}
                         -\mathcal P(\rho)}\\
 &=D_A+D_J-D_{BE'}
   +2(D_{BJ}-D_B)+2(D_{JE'}-D_{E'})\ge0.
 \end{aligned}
 \tag{C23.55}
\]
Indeed `D_A-D_BE'>=0` by the partial trace of the isometric input, D_J
is nonnegative, and each displayed pair is a partial-trace DPI deficit.
This proves the sign independently of the concavity argument. Combining
the score expansions also gives the useful exact identity
\[
 \mathcal B_{\mathcal P}(\rho\|\beta)
 =\mathfrak d_{F,\beta}(\rho)
  -\sum_jq_j\mathfrak d_{F_j,\beta_j}(\eta_j).
 \tag{C23.56}
\]
C23.4 and C23.11 thus imply, without asserting these are sharp constants,
\[
 0\le\mathcal B_{\mathcal P}(\rho\|\beta)
 \le4D(\rho\|\beta)-D(q\|r).
 \tag{C23.57}
\]
The positive nonlinear remainder is not an extra payment source. In a
joint-minus-local comparison it can be the positive decoder saving that
still needs to be bounded.

### A genuine efficient tree has one depth-free positive-operator ledger

Consider an actually composed efficient matched tree, not repeated
endpoint conditionings with incompatible experiments. Let K_h map the
root input to the unnormalized input at node h, q_h=Tr K_h rho K_h^dagger,
and beta_h be its normalized beta posterior. At each internal node use
the actual residual channel and its actual next bath cut. Telescoping
the weighted matched identities yields
\[
 \mathcal P_{\rm tree}(\rho)
 =\sum_{h\ {\mathrm{internal}}}q_h\mathcal P_h(\eta_h).
 \tag{C23.58}
\]
Differentiating the degree-one perspectives once at the root gives
\[
 \boxed{\mathcal L_{\rm tree,\beta}
 =\sum_{h\ {\mathrm{internal}}}
    K_h^\dagger\mathcal L_{h,\beta_h}K_h\ge0,\qquad
 \operatorname{Tr}\beta\mathcal L_{\rm tree,\beta}
                   =\mathcal P_{\rm tree}(\beta).}
 \tag{C23.59}
\]
There is no tree-depth multiplicity. If the independently specified root
reference satisfies beta>=q rho, with q>0, positivity gives a true total
operator budget
\[
 \boxed{\operatorname{Tr}\rho\mathcal L_{\rm tree,\beta}
 \le\mathcal P_{\rm tree}(\beta)/q.}
 \tag{C23.60}
\]
It is necessary to bound the numerator independently and quantitatively.
Replacing it by an unknown capacity deficit merely imports the original
tail. Softening an unknown joint optimizer also does not make its
original optimization regret free.

One universal comparison to actual leakage is available. Write
ell(rho)=I(R:E) for the original full complement. Since every conditional
score is at most its conditional input entropy,
\[
 \begin{aligned}
 \mathcal P(\rho)
 &=2\ell(\rho)-I(R:J)
        -2\sum_jq_jI(R_j:E_j)\\
 &\le2\ell(\rho).
 \end{aligned}
 \tag{C23.61}
\]
The first equality also follows from the input entropy decrease
`S(rho)-sum qS(eta)=I(R:J)`. Full Pauli disclosure saturates this bound.
At inherited asymptotically optimal roots it is sublinear, but no new
effective modulus follows from that fact alone.

### Signed tensorization and the exact full-disclosure curvature target

For product cuts and product reference `beta=beta_1 tensor beta_2`, all
modular logarithms split on the reference outputs. Consequently
\[
 \mathcal L_{{\rm joint},\beta}
 =\mathcal L_{1,\beta_1}\otimes I
          +I\otimes\mathcal L_{2,\beta_2}.
 \tag{C23.62}
\]
The entire affine part cancels in the signed comparison:
\[
 \mathcal B_{\mathcal P_{\rm joint}}(\tau\|\beta)
 -\sum_i\mathcal B_{\mathcal P_i}(\tau_i\|\beta_i)
 =\sum_i\mathcal P_i(\tau_i)-\mathcal P_{\rm joint}(\tau).
 \tag{C23.63}
\]
B independently proved this right side nonnegative for arbitrary product
matched cuts; C checked the proof. With Q_i=B_iE_i', its three positive
mechanisms are
\[
 \begin{aligned}
 &I(A_1:A_2)+I(J_1:J_2)-I(Q_1:Q_2),\\
 &2[I(B_1J_1:B_2J_2)-I(B_1:B_2)],\\
 &2[I(E_1'J_1:E_2'J_2)-I(E_1':E_2')].
 \end{aligned}
 \tag{C23.64}
\]
The first is nonnegative by `I(Q_1:Q_2)<=I(A_1:A_2)`; the last two are
partial-trace DPI. The total is at most `3[H(J_1)+H(J_2)]`, sharpened to
`2[H(J_1)+H(J_2)]` for scalar-effect flags. Thus this operator structure
extends beyond the classical diagonal case, while the sign identifies a
positive joint advantage rather than automatic compensation.

For full Pauli disclosure, the price is simply `P=2ell` and all leaf
scores equal S(rho). Hence
\[
 \mathcal L_{\mathcal P,\beta}=-\log\beta-Z_{F,\beta},\qquad
 \mathcal B_{\mathcal P}(\rho\|\beta)
       =2D_A+2D_E-2D_B.
 \tag{C23.65}
\]
Take `F=K_n tensor K_n`, let alpha be an exact local optimizer, and
restrict the domain in this paragraph to `supp(alpha) tensor supp(alpha)`.
The reference sigma=alpha tensor alpha is faithful on this domain and
support-face stationarity gives `Z_(F,sigma)=2a_n I` there. Exactly,
\[
 \boxed{t_F(\tau)-2a_n
       =\mathcal B_{2\ell}(\tau\|\sigma)-D(\tau\|\sigma).}
 \tag{C23.66}
\]
The first still-missing curvature lemma on this face is therefore
\[
 \boxed{\mathcal B_{2\ell}(\tau\|\alpha\otimes\alpha)
       \le D(\tau\|\alpha\otimes\alpha)+h_n.}
 \tag{C23.67 OPEN}
\]
For a single local block the same inequality with h_n=0 follows from
exact local optimality; the unresolved part is its approximate
tensorization for actual physical noise. This is an explicit Bregman
curvature criterion with certified finite countertests, not a proof.
If alpha is not full rank, it only covers the declared face: handling
joint inputs outside that face remains essential. A faithful repair
reintroduces an affine term and reference regret which must be paid.
Positivity of the gradient C23.54 neither implies C23.67 nor resolves
that boundary issue.

For a support-safe statement covering every joint tau, choose instead
`beta=tau_1 tensor tau_2`, which always contains its support. The affine
term vanishes because all its terms are local and tau and beta have the
same marginals, without any stationarity hypothesis. Thus
\[
 \begin{aligned}
 t_F(\tau)-2a_n
 ={}&\mathcal B_{2\ell}(\tau\|\tau_1\otimes\tau_2)
      -I(A_1:A_2)_\tau\\
   &-\sum_{i=1}^2[a_n-t_{K_n}(\tau_i)].
 \end{aligned}
 \tag{C23.68}
\]
The Bregman term equals `2I(A_1:A_2)+2I(E_1:E_2)-2I(B_1:B_2)`.
Equation C23.68 recovers the known interaction-minus-local-deficit
formula and is not an additional bound. It makes clear how a universal
curvature estimate must preserve the local deficits when the external
optimizer face does not cover the joint input.

## C23.10. Disposition

Positive results: dimension-free modular remainder and affine regret
transport with full quantum boundary; a sharp identification of the unpaid
modular witness; an actual low-information diagonal-flag regret/price
budget with no transcript-depth factor; and a paid two-block reduction
that retains the external local optimizer and all branch marginal regrets.
The strongest added operator structure is C23.47--64: arbitrary true
matched-cut prices are concave with PSD modular gradients, genuine trees
have an exact root pullback ledger, and the nonlinear remainder is an
explicit sum of same-experiment DPI deficits. This exposes a positive
joint decoder discount rather than bounding it away.

Negative result: original exact optimality, even zero input-divergence
budget at every node, does not imply small conditional-channel regret.
For actual fixed positive noise this regret can be linear, while logical
price at exact asymptotically optimal roots is sublinear. Keeping a common
input alone does not fix this relaxation.

The actual effective T_G upper envelope remains OPEN. The paid estimate
C23.38 and the exact curvature criteria C23.66--68 specify what remains
to be bounded; neither proves that the signed residual decreases under
a useful low-cost cut. A gradient budget and an endpoint flattening
estimate do not replace that nonlinear compatibility theorem.
