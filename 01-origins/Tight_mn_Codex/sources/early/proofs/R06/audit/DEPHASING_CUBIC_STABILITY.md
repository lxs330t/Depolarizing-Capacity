# Dimension-free cubic stability for a binary dephasing comparison

Status: proved below; independent collaboration with the entropy workstream.
The proof uses the all-even negative-trace representation, not subtraction
of unrelated entropy bounds. Every finite quantum memory is allowed.

## 1. Definitions

Let Z=Z^*=Z^{-1} on A and let

    Delta_t=(1+t) id/2+(1-t) Ad_Z/2,  -1<=t<=1.

For an arbitrary finite-dimensional state omega_RMA, define in bits

    F(t)=I(R:Delta_t(A)|M),
    C=F(1)-F(0),
    J_t=t^2 F(1)+(1-t^2)F(0)-F(t).

Here C is the conditional information destroyed by complete binary
pinching; J_t is the exact quadratic-comparison interpolation deficit.
Neither quantity is the original input entropy. We prove

    J_t >= (4 (ln 2)^2/27) t^2(1-t^2) C^3,  0<t<1.         (1)

The coefficient is independent of dim R, dim M and dim A. It is not
claimed optimal. In particular J_t=0 iff C=0.

## 2. Exact positive integral representation

Set A0=(id_RM tensor Delta_0)(omega), D=omega-A0. Then

    A0+D=omega, A0-D=(id_RM tensor Ad_Z)(omega)

are both states, and Delta_t(omega)=A0+tD. Write B0=Tr_R A0,
D_M=Tr_R D, and define on the real line

    g(u)=Tr(A0+uD)_- - Tr(B0+uD_M)_-.

Negative trace contracts under the positive trace-preserving partial
trace map, so g(u)>=0. Both matrix pencils are positive for |u|<=1,
so g(u)=0 there. For |u|>1, decomposing A0+uD as a difference of
positive multiples of the endpoint states gives

    0<=g(u)<=Tr(A0+uD)_- <=(|u|-1)/2.                       (2)

For example u>1 gives (1+u)omega/2-(u-1)Ad_Z(omega)/2; the negative
trace is at most the trace (u-1)/2 of the second positive term.
The case u<-1 swaps the endpoints.

The entropy coefficient formula of Frenkel (Theorem 7, even derivatives)
and the analytic/even expansion audited in EVEN_DERIVATIVE_DEFICITS.md
show that F(t)=F(0)+sum_(k>=1)c_k t^(2k), where

    c_k=(1/ln2) integral_(|u|>1) g(u)/|u|^(2k+1) du >=0.

Monotone convergence at t=1, followed by geometric summation of the
positive kernels, yields the exact formulas

    C=(1/ln2) integral_(|u|>1)
          g(u)/[|u|(u^2-1)] du,                            (3)

    J_t=(1/ln2) integral_(|u|>1)
          g(u)t^2(1-t^2)/[|u|(u^2-1)(u^2-t^2)] du.          (4)

The support restriction for Frenkel is automatic: A0 dominates +/-D,
so im D is contained in im A0. On that support the matrix pencil has
positive Hermitian part for |complex t|<1, giving analytic entropy.
Possible singular endpoints are covered by continuity and monotone
convergence. No interchange of an unsigned divergent series is used.

## 3. Tail control and the cubic lower bound

For any T>1, equation (2) bounds the part of (3) beyond |u|>T:

    C_tail(T)
      <=(1/ln2) integral_T^infinity (u-1)/[u(u^2-1)] du
       =log_2(1+1/T).                                     (5)

On 1<|u|<=T, the ratio of the kernels in (4) and (3) is at least

    t^2(1-t^2)/(T^2-t^2).

Consequently the following stronger one-parameter family holds:

    J_t >= t^2(1-t^2)/(T^2-t^2)
            [ C-log_2(1+1/T) ]_+.                         (6)

It remains to choose T explicitly. First, 0<=C<=1. Nonnegativity is
conditional mutual-information data processing. Also

    C=d_RMA-d_MA,
    d_UA=S((id_U tensor Delta_0)omega)-S(omega_UA).

The binary random-unitary pinching obeys 0<=d_UA<=1 by entropy
concavity and the entropy upper bound for a two-state ensemble. Thus
C<=d_RMA<=1.

If C=0, (1) is immediate. If C>0 choose

    T=3/[2 (ln2) C] >1.

Since log_2(1+1/T)<=1/[(ln2)T]=2C/3, at least C/3 remains in (6).
Furthermore 1/(T^2-t^2)>=1/T^2. Therefore

    J_t >=t^2(1-t^2) (C/3) [4 (ln2)^2 C^2/9]
         = [4 (ln2)^2/27] t^2(1-t^2) C^3.

This proves (1). The choice 3/2 optimizes the elementary constant
(alpha-1)/alpha^3 obtained from T=alpha/[(ln2)C], alpha>1;
it does not optimize the exact inequality (6).

## 4. Weighted sums and hybrid deficits

Suppose a comparison proof contains deficits q_h J_(t_h)(omega_h),
with input-independent q_h>=0 and 0<t_h<1. Put

    W=sum_h q_h,
    V=sum_h q_h C_h,
    theta=min_(q_h>0) t_h^2(1-t_h^2).

For W>0, weighted Jensen gives

    sum_h q_h J_(t_h)(omega_h)
       >= [4 (ln2)^2/27] theta V^3/W^2.                    (7)

For unit weights on h terms, W=h. This is consistent with the entropy
agent's product-state obstruction to dimension-independent quadratic
control of a SUM of hybrid deficits: the number of terms appears in
(7). Applying (7) to the capacity problem requires the actual hybrid
conditional memories, the actual branch probabilities, and a proved
relation of V to the desired optimized marginal slack. No such final
relation or global H is assumed here.

## 5. What is and is not resolved

The result supplies explicit nonlinear stability for the dephasing
interpolation loss, including arbitrary quantum conditioning. It closes
the inference J_t=0 => C=0 for this one binary dephasing family.
C=0 means no conditional information is destroyed by complete pinching;
it does not mean I(R:A|M)=0 or ordinary decoupling. Classical correlations
and conditioning-memory recovery can remain.

The weak-cq example in EVEN_DERIVATIVE_DEFICITS.md has J=Theta(C^2),
so it rules out uniform linear stability but is compatible with (1).
The actual singlet channel must still connect these deficits to fusion
structure and optimized marginal costs. This theorem alone neither
proves the full H nor tight R*.

Primary source: P. E. Frenkel, *Integral formula for quantum relative
entropy implies data processing inequality*, Quantum 7,1102 (2023),
arXiv:2208.12194v4, Theorem 7,
https://arxiv.org/html/2208.12194v4. The tail estimate and cubic deduction
are proved above; no external general recovery theorem is needed.
