# Entropy-dependent Singleton bound for Q/C/E pairing loss

Status: proved, for the precisely defined comparison-channel class below.
This is an independent refinement of the Round-5 flag-pairing bound. It
uses the elementary entropy argument behind the quantum Singleton bound;
it is not a claim of a new general Singleton theorem. Primary references
and applicability are recorded at the end.

All logarithms and entropies are base two. No input permutation symmetry,
product-state assumption, rank bound, or classical reference is assumed.

## 1. Exact setting

Let A_1,...,A_l each have dimension d. The receiver comparison channel has
three input-independent flagged branches:

* Q, probability a: transmit A_i noiselessly;
* C, probability c: perform a fine rank-one POVM, with its measurement
  choice and outcome both retained in the classical output;
* E, probability e: prepare a constant receiver state, transmitting A_i
  to the complementary environment.

Here a+c+e=1 and a>=e>=0. The fine C branch is self-complementary up to
an isometry because every Kraus operator has rank one. Several rank-one
POVMs may be mixed with input-independent probabilities; their choice
is included in X. Different positions may use different rank-one POVMs.
Only the three total probabilities (a,c,e) are homogeneous.

For an arbitrary state tau on A_[l], fix one purification |psi>_(RA_[l])
and write S=S(tau)=S(R). For a fixed set C of measured positions, write
J=[l]\\C, j=|J| and X=X_C for the entire fine classical record. Every
nonzero-probability conditional state on R A_J is pure. The R marginal
before reading X is the original rho_R, because measuring and discarding
A_C is trace preserving.

For E subset J let Q=J\\E and

    f_(C,Q)=S(A_Q|X)-S(A_E|X).

The conditional-purity identity from Round 5 is

    S-f_(C,Q)=I(R:A_E X).                                  (1)

Each conditional entropy in this note is an average over the same X.
No external quantum memory is being silently included in X. An arbitrary
reference and all entanglement between the l inputs are allowed.

## 2. An averaged information-leakage lemma

Fix an integer 0<=t<j/2 and let k=j-2t>0. Define

    L_(C,t)= (1/binom(j,t)) sum_(E subset J, |E|=t) I(R:A_E X).

Then

    L_(C,t) >= [ S-k log d ]_+.                            (2)

Proof. Average over ordered pairs (E,F) of disjoint t-subsets of J,
and let K=J\\(E union F), so |K|=k. Both marginals E and F are uniform
over the t-subsets. For a fixed pair, the chain rule gives

    I(R:A_E X)+I(R:A_F X)
      =2 I(R:X)+I(R:A_E|X)+I(R:A_F|X).

By purity of R A_E A_F A_K at every outcome x,

    I(R:A_E|X)+I(R:A_F|X)
      =2 S(R|X)+S(A_E|X)+S(A_F|X)
        -S(A_F A_K|X)-S(A_E A_K|X)
      >=2 S(R|X)-2 S(A_K|X).

The last line is two applications of subadditivity to each conditional
state, averaged over X. Since S(R|X)+I(R:X)=S(R)=S and
S(A_K|X)<=k log d, the sum of the two mutual informations is at least
2(S-k log d). Averaging the ordered pairs, whose two marginals are
uniform, gives L_(C,t)>=S-k log d. Nonnegativity of mutual information
gives L_(C,t)>=0. This proves (2), including t=0 and zero-probability
measurement outcomes by continuity. QED.

The step does not assume that any erased subsystem is correctable. It is
a quantitative approximate-decoupling inequality for any input state.
It retains arbitrary fine measurement choices because purity holds after
conditioning on the full choice/outcome record.

## 3. Full weighted loss bound

The exact Q/C/E pairing loss is

    D_l(tau)=sum_C c^|C| sum_(0<=t<j/2)
      (a^(j-t)e^t-a^t e^(j-t))
      sum_(E subset J, |E|=t) I(R:A_E X_C).                 (3)

All coefficients are nonnegative. Let Z_i in {+1,0,-1} have probabilities
(a,c,e), let Z=sum_i Z_i, and define for k=1,...,l

    w_(l,k)=Pr(Z=k)-Pr(Z=-k) >=0,
    g_l=sum_(k=1)^l w_(l,k).

Positivity follows either by pairing each word or by
Pr(Z=k)/Pr(Z=-k)=(a/e)^k when a,e>0. Aggregating (3) by the positive
imbalance k=j-2t and applying (2) gives

    D_l(tau) >= sum_(k=1)^l w_(l,k) [S-k log d]_+.          (4)

The paired coherent information satisfies exactly

    Ic(tau,Khat^l)=g_l S-D_l(tau).

Consequently,

    Ic(tau,Khat^l)
      <= sum_(k=1)^l w_(l,k) min{S,k log d}.               (5)

If the actual channel K obeys the complete conditional information-order
comparison from Round 5, then the additional hybrid comparison loss
J_l=Ic(tau,Khat^l)-Ic(tau,K^l) is nonnegative for every input. Therefore
(5) also bounds Ic(tau,K^l). This requires that proven information order;
it does not infer physical postprocessing for the final Round-5 channel.

For T2=2Ic-S we obtain the concave piecewise-linear entropy envelope

    T2(tau,K^l) <= H_l(S)
      :=2 sum_(k=1)^l w_(l,k) min{S,k log d}-S.             (6)

The breakpoints are 0,log d,...,l log d. Its maximum over S in
[0,l log d] is attained at one of those breakpoints; exact rational
coefficients give a rigorous finite computation, with the common scale
log d kept symbolic. For qubits d=2 no logarithm is needed.

When S is large enough that all minima select k log d, (5) becomes
Ic<=l(a-e) log d, because sum k w_(l,k)=E Z=l(a-e). Thus this refinement
contains the usual degradable-comparator capacity bound. At S<=log d,
it coincides with the old g_l S bound. This precisely identifies the
low-entropy region the Singleton argument cannot improve.

## 4. The first failed scalar plateau, l=60, is localized to one bit

Use the final Round-5 exact comparison probabilities

    a=4826809/13928125,
    c=3390140111/9025425000,
    e=562601/2025000,

and d=2. Exact rational recursion, reproduced in
`certify_singleton_pairing.py`, gives

    delta=2g_60-1 = 0.000019176985135745217... >0,
    w_(60,1)     = 0.011321268954082676...,
    kappa=1-2(g_60-w_(60,1))
                 =0.022623360923029606... >0.

On [0,1], H_60(S)=delta S. On [1,60], all subsequent slopes are no larger
than the right derivative at 1, which equals -kappa. Hence

    H_60(S)<=delta-kappa(S-1)           for S>=1,
    max_(0<=S<=60) H_60(S)=delta.                            (7)

Thus, for the actual restricted product-singlet channel,

    0 <= max_tau T2(tau,K4^60) <= delta < 1/50000 bits.      (8)

The lower bound uses any pure input. Every input with T2>=0 must satisfy

    S(tau)<=1+delta/kappa
          =1.0008476629622358... <1.000848 bits.             (9)

For S strictly larger than the exact threshold, T2 is strictly negative.
These are total objective values and input entropies, not per-use rates.
K4^60 acts on the product of 60 local four-qubit singlet input spaces;
(8) is NOT a theorem about complete K_240. It does not prove the exact
zero value at 60 and does not imply the global hypothesis H.

## 5. Exact zero loss and a quantitative spectral-tail consequence

Assume a>e and c>0. Every term with C=[l]\\{i}, Q={i}, E=empty has
positive coefficient (a-e)c^(l-1). If D_l(tau)=0, nonnegativity of all
summands in (3) forces I(R:X_C)=0. At every nonzero-probability fine
outcome x, conditional purity on R A_i implies rank rho_R^x<=d, whereas
I(R:X_C)=0 implies rho_R^x=rho_R. Therefore

    D_l(tau)=0  ==>  rank tau=rank rho_R<=d.                (10)

For a quantitative version let s_d(tau) denote the sum of the d largest
eigenvalues (or 1 if the rank is <=d). The full fine outcome ensemble
on R consists of states of rank <=d. Let P_x project onto the support
of rho_R^x. Quantum relative-entropy data processing under the binary
measurement {P_x,I-P_x} gives

    D(rho_R^x || rho_R)>=-log Tr(P_x rho_R)>=-log s_d(tau).

Averaging x yields I(R:X_C)>=-log s_d(tau), and summing the l specified
terms in (3) gives

    D_l(tau)>=l(a-e)c^(l-1) [-log s_d(tau)].                (11)

Thus D_l<=epsilon implies

    s_d(tau)>=2^[-epsilon/(l(a-e)c^(l-1))].                 (12)

This is a rigorous rank-tail stability estimate. Its coefficient decays
exponentially in l, so it is not a useful all-block H by itself. It does
make the exact zero-loss rank statement and its limitation explicit.
For c=0, using the largest erased t gives only the usual odd/even
Singleton entropy bounds S<=log d or S<=2 log d; (10) is not asserted.

## 6. Literature and scope

* Grassl, Huber, Winter, *Entropic proofs of Singleton bounds for quantum
  error-correcting codes*, arXiv:2010.07902v4, IEEE TIT 68 (2022),
  https://arxiv.org/html/2010.07902v4. Theorem 1 and Lemma 3 supply the
  entropic Singleton/conditional-subset context. Our proof (2) is fully
  written out and applies without assuming a code or exact correction.
* Cleve, Gottesman, Lo, *How to share a quantum secret*,
  arXiv:quant-ph/9901025, https://arxiv.org/pdf/quant-ph/9901025.
  Threshold codes explain why decoupling from all minority subsystems
  can coexist with a nontrivial logical quantum state.
* Winter, Yang, *Potential capacities of quantum channels*,
  arXiv:1505.00907v5, https://arxiv.org/html/1505.00907v5.
  Contextual capacity and strong additivity distinguish an arbitrary
  upper comparison from a capacity-tight or zero-activation theorem.

The statement is a specific bound for the proved comparison channel,
not a general solution of regularization. Its remaining low-S region
is the natural place to combine the physical/interpolation loss J_l,
which is discarded in (5).
