# D22 independent cross-audit

This audit checks proofs and scopes, not global capacity closure. Logarithms
are base 2.

## B22.5–6 birth-word filtration: PASS

I independently checked the current `kernel/PROOFS.md`, not only a summary.

1. **Orbit support.** On one complete singlet `A_n`, the physical permutation
   representation is the irreducible Specht module `(n/2,n/2)`. On two input
   blocks, it is irreducible for the product group. Thus its uniform group
   twirl maps any input state to the canonical center. Actual output and
   complete-bath covariance intertwine the same statement on outputs.
   The support of a positive sum is the span of its summand supports, so the
   orbit of the original support spans the whole canonical output support.
   All within-block permutations have transposition word length at most
   `n-1`; the product group has diameter at most `2n-2`. Consequently there
   are at most `n` or `2n-1` nonzero increments. This count does not reduce
   each increment's dimension.

2. **Faithful leading coefficient.** The projection `P_j` kills every orbit
   word shorter than `j`. Projected supports of words of length exactly `j`
   span `P_j` by the definition `S_j span = S_(j-1) + new words`. Every
   coefficient in the Poisson expansion is positive. Therefore the matrix
   `A_(X,j)` in B22.33 is faithful on every nonzero increment. Factoring
   `t^j` gives an analytic normalized faithful block near zero time. This
   proves fixed-dimensional analyticity, not a uniform radius or inverse
   eigenvalue bound in `n`.

3. **Entropy gain has the useful sign.** For the projectors onto increments,
   define `rho_j=P_j rho P_j/q_j` and pinch `rho` to `rhohat`. Purify `rho`
   by a full auxiliary reference `R`. Each normalized conditional `R X`
   state is pure, hence `S(R|j)=S(rho_j)` and the mean `R` is unchanged.
   Thus

   \[
   S(\rho)-\sum_jq_jS(\rho_j)=I(J:R)\in[0,H(q)].
   \]

   Also `D(rho||rhohat)=S(rhohat)-S(rho)`, giving precisely
   `H(q)-C=I(J:R)`. The auxiliary reference does not have to coincide with
   the original input purifier after shuffle.

4. **Score signs.** Bob is faithful for actual positive depolarizing noise,
   so no Bob support birth is needed. Define the above information gains
   `J_A,J_E>=0`. Then

   \[
   \widehat t-t=J_A+2J_E\in[0,3\log r].
   \]

   For local and joint states let their corrections be `d_L,d_J`. Direct
   subtraction gives `W-hatW=d_J-2d_L`, so

   \[
   -6\log n\le W-\widehat W\le3\log(2n-1).
   \]

   The two sides are not to be added when taking an absolute value. Since
   `2n-1<=n^2`, the convenient absolute bound is `6logn` for `n>=2`.

5. **Dyadic constants.** Write `m_j=2^j n`. Direct geometric sums yield

   \[
   \sum_j\frac{6\log m_j}{2m_j}=\frac{6\log n+6}{n},\quad
   \sum_j\frac{3\log(2m_j-1)}{2m_j}\le\frac{3\log n+6}{n}.
   \]

   Adding the inherited `8/n` actual-shuffle boundary proves B22.42 with
   lower error `-(6logn+14)/n` and upper error `(3logn+14)/n`.
   Absolute convergence follows from
   `|hatW_m|<=G_m+8+6logm` and the inherited gain summability. No new
   unknown tail estimate has been assumed in that convergence argument.

6. **Scope checks.** The A and E projectors are different, state-dependent
   descriptions. Their simultaneous use is exact entropy bookkeeping; it
   does not assert that both pinches are outputs of one lawful input map.
   Different optimizers may have different filtrations. Their within-shell
   quantum information, compatibility with external local optima and all
   effective tail control remain open. The manuscript states these limits.

## D22.3 cross-audit by B

The kernel agent independently checked the proper-marginal cross-entropy
cancellation, RLD contraction, `m>=8` onset, subset-Mobius sign and absolute
sum, and padding regret. Its audit passed. The indexing ambiguity of the
module swap has been corrected to `S_(4i-3,4i-2)`, `i=1,...,m`.

## D22.6 cross-audit by B

The kernel agent independently checked the compression identity
`a_E=Tr Q_E Kc(C_A)`, including vanishing cross terms; the restricted
two-dimensional Choi lower bound; the complete-bath lower bound
`a_E>=c_n a_A`; the factor `1/2` in the conservative MLSI-to-Poincare
conversion; and the central-layer conditional-MI identity. All passed.
Its separate actual K4 numerical construction agrees with the exact
uniform-swap Bloch map `diag(0,-1,0)`. These checks do not turn fixed-block
small-time asymptotics into a blocklength-uniform remainder bound.

## Proposed pure-state trap: inherited result

The proof is valid but already present, in stronger spectral-neighborhood
form, in Round18 and earlier Round13. It must not be counted as a new result
of Round22. The scope does not certify an exact optimizer or a capacity
bound from local stationarity.

## B22.10 actual cat first-birth effect: PASS

Independently read B22.60–B22.75 in the final kernel draft.

- The two codewords are products of physical four-spin singlets. A physical
  swap on just one pair exchanges the plus/minus cats up to a global sign.
  The pair-singlet effect after actual depolarization is exactly
  `eta^2 P_s+(1-eta^2)I/4`. On logical `0,1` it has diagonal values
  `a=(1+3eta^2)/4`, `b=(1-eta^2)/4`. Its off-diagonal matrix element is
  zero. Thus the product Bob measurement has precisely the asserted two
  Bernoulli-product laws, and all `u,v` off-diagonal terms vanish.
- The inverse-output expression uses the correct order
  `Tr X beta^-1 X^dagger`. The positive `2x2` block factorization in
  B22.66 proves its monotonicity under measurement for non-Hermitian `X`
  as well. Therefore `c_E` is bounded **above** by the harmonic overlap.
  The scalar inequality `2xy/(x+y)<=sqrt(xy)` yields the stated fidelity
  power. For Bernoulli distributions the total variation is `eta^2`, so
  `zeta<=sqrt(1-eta^4)<=sqrt65/9` on the full physical interval.
- `psi_-` is orthogonal to the root support and obtained by one generator,
  so it is a true input first-birth vector. The actual environment output
  of that vector is in the first orbit support. Kernel compression is
  consequently compression onto `P_1^E`. The diagonal-block identity gives
  the Rayleigh quotient of the actual `R_1` without an artificial
  normalized channel substitution.
- With a mixed optimizing core, the padded test is a density operator in
  `P_1^A`. Its expected effect is `c_E`, which suffices to infer
  `lambda_min(R_1)<=c_E`; a pure core is unnecessary. The global score
  deficit is at most `64k` by the inherited constant-cost reduction.
  Choosing `k=ceil((ln N)^2)` gives a superpolynomially small effect with
  polylogarithmic deficit whenever the padding fits.
- The optional exponential-rank statement is justified independently:
  `H4(p)<3/64` for `p<=1/256`, hence `t(omega4)>5/8` using real unitality
  and the full-bath entropy upper bound. Product module inputs give the
  stated lower score, and `a<=S(alpha)<=log rank(alpha)` forces every
  exact core optimizer to have the claimed rank.

This is an obstruction to a uniform conditioning claim for normalized
birth blocks. A tiny actual effect is **not** an obstruction to a properly
probability-weighted entropy budget, and the draft preserves that scope.

## B22.13 common-compensator continuity and refined endpoint: PASS

Independently read B22.82–B22.91.

For an efficient projective instrument the binary mixing defect of
`F_P=S(rho)-sum_j q_j S(rho_j)` is exactly
`kappa=chi_input-I(L:Z|J)`. Data processing through the **same** instrument
gives `kappa>=I(L:J)>=0`; positivity gives `kappa<=chi_input<=h2(p)`.
The Jordan common-state construction and range `[0,logr]` therefore yield
`|F_P(rho)-F_P(sigma)|<=delta logr+g0(delta)` with one `g0`, as claimed.
No output-dimension entropy continuity cost is hidden in this step.

The common filtration starts from `supp(tau+alpha tensor alpha)` and is
used for **both** joint-domain states. Its compensator on the product input
need not split into two independent local pinches, but the definition of
`hatW` does not require that split. The correct difference is
`W-hatW=d(tau_t)-d(sigma_t)`, bounded by `3 f_r(delta_t)`.

The inherited entropy decay plus Pinsker gives
`delta_t<=2sqrt(ln2 logd_m exp[-t/(m-1)])`. At
`t'=3(m-1)lnm`, this is `x/m`, `x=2sqrt(ln2)`, while the original score
endpoint error is at most `8/m^2`. Both finite-scale constants in B22.90
are correct. Explicit dyadic summation yields

\[
\frac{32}{7n^3}+\frac{2x}{n^2}(2\log_2n+C+2/3),
\qquad C=1+\log_2(2e/x),
\]

exactly as stated. This is a vanishing error for a representation of the
unknown tail, not an upper bound on that tail. The draft keeps the remaining
signed sum and states this limitation correctly.
