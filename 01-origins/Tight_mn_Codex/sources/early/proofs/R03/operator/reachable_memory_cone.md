# Reachable quantum memories are asymptotically complete

Status: mathematical proof, independently audited by the audit workstream.
This is a limitation
on one proposed proof relaxation; it is not a new capacity bound.

## 1. The exact local comparison being tested

Let the background channel be `K:A0 -> B0`, with a fixed complement `Kc`.
Let `S:A -> X` and `T:A -> B` be the two channels compared at one site.
For each finite pure input

    psi_{R A A0^m},

send only the `m` background inputs through `K`, retaining `R` and the
distinguished input `A`. Write

    xi_{R A B0^m} = (id_RA tensor K^m)(psi).

The local hybrid increment is

    G_{S,T}(xi) = I(R:X | B0^m)_{S(xi)}
                  - I(R:B | B0^m)_{T(xi)}.                    (1)

Indeed the other output marginal is the same for both local channels, so
the difference of global mutual informations is exactly (1). The original
input before the background channel is pure: these are genuine purified
physical channel inputs, rather than arbitrary mixed references introduced
by assumption. The background inputs use quantum coding subspaces in the
proof below. The distinguished R is not assumed to be decoded reliably by
a terminal decoder.

The proposed relaxation would require (1) to be nonnegative only on these
reachable states, hoping that this is weaker than complete relative-entropy
ordering. The following theorem shows that this hope fails when both
directions of the background Stinespring isometry have positive quantum
capacity.

## 2. Coherent decoding and complementary forgetting

We use the following standard consequence of quantum coding and continuity
of Stinespring dilations.

**Coding lemma.** If `Q(K)>0`, then for every fixed finite logical system C
and every epsilon>0 there are a finite block size l, an isometric encoder
`V:C -> A0^l`, an output isometry `U:B0^l -> C'J` (allowing a pure local
ancilla), and a state tau_J, such that

    (id tensor U K^l V)(rho_{LC})

is within half trace distance epsilon of

    rho_{LC'} tensor tau_J

for every reference L and every rho_LC. If `Q(Kc)>0`, there are instead an
isometric encoder `W:D -> A0^l` and a state sigma_{B0^l} for which

    || K^l W - [Tr(.) sigma_{B0^l}] ||_diamond / 2 < epsilon.  (2)

Here no communication to the environment is performed in the protocol:
`Kc` is used only to prove existence of an input subspace for which `K`
forgets the encoded purification.

For completeness, quantum coding first gives a receiver decoder whose
composition with the encoded channel approximates the identity. For fixed
logical dimension, entanglement-transmission fidelity tending to one also
gives diamond error tending to zero. Take a Stinespring isometry of the
decoder, retaining its junk rather than discarding it. Continuity of
Stinespring dilations compares the resulting isometry to
`I_C tensor |tau>_{J E}`. Tracing E proves coherent decoding above;
tracing C'J proves complementary forgetting. Interchanging receiver and
environment gives (2). Only convergence to zero, not a sharp continuity
constant, is needed below. Primary source: Kretschmann--Schlingemann--Werner,
arXiv:quant-ph/0605009 and arXiv:0710.2495.

## 3. Density of the reachable memory cone

**Lemma 1.** Assume `Q(K)>0` and `Q(Kc)>0`. For every finite state
`sigma_{R C A}` and every epsilon>0 there exist a finite pure input
`psi_{R A A0^m}`, a local output isometry U on the background receiver, and
a state tau_J such that

    1/2 || (id_RA tensor U) xi (id_RA tensor U^dagger)
               - sigma_{R C A} tensor tau_J ||_1 < epsilon.  (3)

**Proof.** Purify the target as `|sigma>_{R C A D}`. Encode C in one block
through a receiver-correctable code for K. Encode D in a disjoint block
through an environment-correctable code for Kc. The encoded state on
`R A A0^{l_C+l_D}` is pure. By (2), the raw receiver output of the D block
is arbitrarily close to a fixed state independent of RCA. By coherent
decoding, a local isometry on the receiver output of the C block gives
`C tensor fixed junk`, uniformly in the remaining reference RAD. Apply the
two approximations successively; their half trace errors add. This gives
(3), with tau equal to the product of the two junk states. QED.

There is no claim of a practical block size in Lemma 1. At our noise point,
the available positive receiver capacity is very small. This does not
affect a purported inequality quantified over *all* block lengths.

Conditional mutual information is unchanged under the isometry U and under
adding an independent junk state to the conditioning system. Its continuity
bound depends only on the fixed dimension of R. Thus the potentially huge
dimension of tau_J does not obstruct taking the epsilon->0 limit in (1).
For example, apply a uniform conditional-entropy bound to
`I(R:X|C)=S(R|C)-S(R|CX)`.

## 4. A precise equivalence, not only an analogy

**Theorem 2.** Under the two positive-capacity assumptions of Lemma 1, the
following assertions about S and T are equivalent:

1. `G_{S,T}(xi)>=0` for every m and every pure reachable input above.
2. For every finite R,C and every mixed sigma_RCA,

       I(R:X|C)_{S(sigma)} >= I(R:B|C)_{T(sigma)}.            (4)

3. S completely dominates T in Umegaki relative entropy: for every finite
   C and supported state pair rho_CA,sigma_CA,

       D(S_C(rho)||S_C(sigma))
          >= D(T_C(rho)||T_C(sigma)).                       (5)

**Proof.** `1=>2` is Lemma 1 and conditional-entropy continuity.

For `2=>3`, let R be a classical rare binary flag and insert the state

    omega_RCA = (1-e)|0><0| tensor sigma_CA
                        + e|1><1| tensor rho_CA.

The conditional-MI inequality is the Holevo inequality on `CX` versus `CB`,
because the subtracted Holevo information on C is the same on both sides.
For any two states with the indicated support condition,

    chi({1-e,sigma; e,rho}) / e -> D(rho||sigma).             (6)

One exact identity is

    chi_e = e D(rho||sigma)
              - D((1-e)sigma+e rho || sigma);

the final relative entropy is o(e). Divide the comparison by e and let
e->0 to obtain (5). A faithful regularization handles boundaries.

For `3=>2`, use the reference `RC` and the state pair

    rho_RCA = omega_RCA,
    sigma_RCA = omega_R tensor omega_CA.

Their output relative entropies are `I(R:CX)` and `I(R:CB)` respectively.
Subtract the common `I(R:C)` to get (4). Finally `2=>1` is immediate. QED.

Complete relative-entropy order, its conditional-mutual-information
characterization, and its tensorization are established in
Hirche--Rouze--Stilck Franca, arXiv:2011.05949v4. Our additional observation
here is the operational density of *pure-input reachable hybrid memories*
under the two coding assumptions, reducing the restricted cone back to
that complete order.

## 5. Application to the q=1/5 depolarizing background

Use the total Pauli-error convention

    N(rho) = (1-q)rho + (q/3) sum_{a=x,y,z} sigma_a rho sigma_a,
    q=1/5.

The previous two rounds already certified `Q(N)>0`. At the maximally mixed
input, the original receiver has entropy one and its environment has the
Pauli distribution `(4/5,1/15,1/15,1/15)`. Hence

    Ic(I/2,Nc) = H(4/5,1/15,1/15,1/15)-1
               = 0.0389205950315936... >0.                 (7)

The quantum coding theorem implies `Q(Nc)>=Ic(I/2,Nc)>0`. This is compatible
with no-cloning: the two codes occupy different input subspaces and channel
uses. It does not mean the same quantum message is decoded at both outputs.

The positivity in (7) can also be seen exactly without a decimal logarithm:
`5[H-1] = log2(15^5/(12^4 2^5))`, and
`15^5=759375 > 663552=12^4 2^5`.

Consequently every zero-charge, all-block local hybrid CMI comparison on
the physically reachable N-memory cone is already a complete-RE comparison.
Restricting the test inputs to arbitrary global pure states and physically
reachable background outputs does not produce a smaller closed cone for
this purpose. A class additionally requiring a reliable terminal decoder
for the distinguished R is a different restriction, not proved dense here.

If the comparison is to a channel H with `P(H)=Q(H)`, the complete-RE
private-capacity monotonicity proved by the root thread still applies:

    Q(H) >= P(N) > 0.00884506.

This closes a specific proposed escape from the private-capacity floor.

## 6. What this theorem leaves open

The result does **not** exclude a valid inequality with a nonzero,
quantitatively charged memory correction. It says such a correction is
mathematical content, not an optional technical remainder.

It also does not exclude proving a global quantum-only inequality without
requiring every individual hybrid increment to have a fixed sign. Negative
local increments can be compensated by other increments. A useful proof
may therefore need a telescoping potential, a block transfer operator, or a
global SOS identity that retains the cancellation. Each such object must
be checked uniformly over all quantum memories and must not silently
reimpose (4).

Finally the two positive-capacity assumptions are material. This note does
not assert the same density for antidegradable backgrounds, zero-capacity
complements, energy-constrained codes, bounded memory dimension, or a fixed
maximum background block length. Those are different quantifiers.

## Primary references

- I. Devetak, *The private classical capacity and quantum capacity of a
  quantum channel*, arXiv:quant-ph/0304127 (quantum coding theorem).
- D. Kretschmann, D. Schlingemann, R. F. Werner, *The Information-Disturbance
  Tradeoff and the Continuity of Stinespring's Representation*,
  arXiv:quant-ph/0605009.
- D. Kretschmann, D. Schlingemann, R. F. Werner, *A Continuity Theorem for
  Stinespring's Dilation*, arXiv:0710.2495.
- C. Hirche, C. Rouze, D. Stilck Franca, *On contraction coefficients,
  partial orders and approximation of capacities for quantum channels*,
  arXiv:2011.05949v4.
- A. Winter, *Tight uniform continuity bounds for quantum entropies:
  conditional entropy, relative entropy distance and energy constraints*,
  arXiv:1507.07775.
