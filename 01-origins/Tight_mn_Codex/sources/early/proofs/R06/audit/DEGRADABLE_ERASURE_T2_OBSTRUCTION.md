# Degradability does not imply additivity of the entropy-penalized objective

Status: exact, elementary counterexample. It is a METHOD obstruction, not a
counterexample to the physical depolarizing multiplicity hypothesis H.

All entropies are base two. Let E_p be the d-dimensional erasure channel,
with receiver flag indicating an erasure and complementary routing in the
opposite direction. For an n-input state tau,

    Ic(tau,E_p^n)
      =sum_(Q subset [n]) (1-p)^|Q| p^(n-|Q|)
           [S(A_Q)-S(A_[n]\\Q)].                            (1)

The classical flag entropy appears in both receiver and complement and
cancels. Let T2=2 Ic-S(tau), and set p=3/10.

## 1. One and two uses have exactly zero maximum T2

For one use,

    Ic(tau,E_p)=(1-2p)S(tau)=2S(tau)/5,
    T2(tau,E_p)=-S(tau)/5<=0.

For two uses, the two mixed routing patterns in (1) have equal weight
p(1-p) and opposite entropy differences. Hence for EVERY joint input,

    Ic(tau,E_p^2)=[(1-p)^2-p^2]S(tau)=2S(tau)/5,
    T2(tau,E_p^2)=-S(tau)/5<=0.                             (2)

In both cases pure inputs attain zero, so the optimized value is exactly
zero. Entangled two-use inputs and arbitrary rank do not change (2).

## 2. A three-use qutrit input has positive T2

For d=3 define the orthonormal code vectors

    |0L>=(|000>+|111>+|222>)/sqrt3,
    |1L>=(|012>+|120>+|201>)/sqrt3,
    |2L>=(|021>+|102>+|210>)/sqrt3,

and tau=(1/3)sum_j |jL><jL|. This is the standard ((2,3)) threshold
secret-sharing code of Cleve--Gottesman--Lo (1999). The certificate below
checks its exact reduced density matrices directly, so the proof does
not rely on recalling a coding label.

The full tau has three eigenvalues 1/3. Every single-site marginal is
I_3/3, and every two-site marginal of tau is I_9/9. Thus in units log2 3,

    S(tau)=1, S(single)=1, S(pair)=2.

Every routing pattern with zero or one erased site contributes +log2 3
to (1), and every pattern with two or three erased sites contributes
-log2 3. Consequently

    Ic(tau,E_p^3)=[1-6p^2+4p^3]log2 3
                 =(71/125)log2 3,

    T2(tau,E_p^3)=(17/125)log2 3>0.                        (3)

Adding a fourth input in any pure state does not change S, Ic or T2,
because the channel acts independently and a pure input has Ic=0.
Therefore for K=E_p^2,

    max T2(K)=0,
    max T2(K tensor K)>= (17/125)log2 3>0.                 (4)

## 3. The erasure channel here is degradable

For p<=1/2 the receiver can simulate the environment by applying an
additional erasure to a non-erased receiver output, retaining it with
probability p/(1-p), and otherwise outputting the environment erasure
flag. The probability of an environmental non-erased input becomes
(1-p)*p/(1-p)=p, as required. Thus E_(3/10), and its tensor powers, are
degradable. Their ordinary coherent-information maxima are additive,
but (4) shows that this does not extend to T2=2Ic-S.

## 4. Consequence for Round 6

A proof of the global optimized-net-gain bound must control the input
entropy penalty and coding structure, even if it uses a degradable upper
channel. Degradability alone, additive quantum capacity of a comparator,
or finitely many exact tilted-zero values cannot establish all-block
T2 additivity. The example is compatible with the final Round-5 comparison
channel, whose small-entropy flag-pairing envelope eventually becomes
positive. It does not prove a violation of H: H allows a sublinear error,
and this note neither scales a fixed-channel asymptotic gap nor studies
the actual depolarizing singlet kernels.

Primary sources opened:

* Cleve, Gottesman, Lo, *How to share a quantum secret*, PRL 83,648 (1999),
  arXiv:quant-ph/9901025, https://arxiv.org/pdf/quant-ph/9901025.
* Winter, Yang, *Potential capacities of quantum channels*, IEEE TIT 62,
  1415 (2016), arXiv:1505.00907v5,
  https://arxiv.org/html/1505.00907v5, §II (degradable capacities) and
  §III (contextual optimization).
* Cubitt et al., *Unbounded number of channel uses may be required to
  detect quantum capacity*, Nat Commun 6,6739 (2015),
  arXiv:1408.5115, https://arxiv.org/abs/1408.5115. This supplies the
  broader warning that no universal finite activation cutoff follows
  from zero values at finitely many lengths. It is not needed for the
  exact elementary calculation above.
