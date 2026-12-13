# Independent audit of reachable-memory completeness

Status: PASS with the scope qualification below. This audits
`research_round3/operator/reachable_memory_cone.md` and is not a new
capacity estimate.

## 1. Exact quantifiers that were checked

Let K:A0->B0 have a fixed complement Kc and suppose Q(K)>0,Q(Kc)>0.
Let S:A->X and T:A->B be the compared channels. For EVERY finite m and
EVERY pure psi_R A A0^m, send the background m systems through K and put
xi=(id_RA tensor K^m)(psi). The proposed zero-charge local comparison is

    I(R:X|B0^m)_S(xi) >= I(R:B|B0^m)_T(xi).                      (1)

With these quantifiers, (1) is equivalent to S>=cRE T. In particular
the physically reachable pure-input memory cone does not yield a weaker
closed local order when both sides of the background dilation have
positive quantum capacity.

## 2. Coding and dilution steps

For any FIXED finite logical dimension, positive quantum capacity supplies
encoders whose encoded channel can be corrected with diamond error tending
to zero. Converting entanglement fidelity to diamond error is harmless
here because that logical dimension is fixed, even though the physical
block length grows.

A Stinespring isometry of the decoder retains its junk J. Continuity of
Stinespring dilations then gives an isometry U on the raw receiver output
such that the encoded channel followed by U approaches

    rho_LC -> rho_LC' tensor tau_J

uniformly over arbitrary references L. Junk can remain entangled with the
physical environment, but it is independent of the logical input and its
reference in this RECEIVER marginal. No decoder junk may be silently
discarded when claiming that the memory was merely isometrically changed.

Interchanging K and Kc shows that a code transmitting a fixed system D to
the environment makes the raw receiver channel approach

    rho_LD -> rho_L tensor sigma_B0^ell

in diamond norm. This is a mathematical construction of input states, not
an instruction to communicate with or operate on the environment.

## 3. Arbitrary mixed conditioning states are limits of reachable ones

Take any finite sigma_RCA and purify it on D. Encode C with a receiver
code for K, and D in a disjoint block using an environment code for Kc.
The resulting R,A,background input is PURE.

First use the complementary-forgetting bound on D, with RCA as reference.
Then coherently decode the C block, with the other systems as reference.
Diamond errors add under composition. After an isometry on the raw
receiver, its joint state is arbitrarily close to

    sigma_RCA tensor tau_J,

where tau includes both fixed junk outputs. Product junk is independent
of RCA. No postselection or conditioning on a successful decoder is used.

CMI is invariant under an isometry on its conditioning system and adding
independent junk. For the approximation, write
I(R:X|C)=S(R|C)-S(R|CX) and use conditional-entropy continuity with the
fixed dim R. The growing junk dimension does not enter. Thus (1) extends
to EVERY finite mixed sigma_RCA.

## 4. From CMI comparison to complete RE and back

For the forward implication, let R be a classical rare flag carrying
rho_CA with probability epsilon and sigma_CA otherwise. The common
I(R:C) cancels. Thus CMI comparison is the Holevo comparison of the two
ensembles after id_C tensor S,T. For supported input pairs,

    chi_epsilon/epsilon -> D(rho||sigma).

This follows from Donald's identity and the zero first derivative of
D((1-epsilon)sigma+epsilon rho||sigma) at epsilon=0. First take coding
error to zero at FIXED epsilon; only then take the rare-letter limit.
Faithful regularization handles arbitrary support boundaries. The result
is complete RE order for arbitrary quantum reference C.

Conversely, test complete RE on the pair sigma_RCA and
sigma_R tensor sigma_CA, with RC as reference to the local channel. Their
output relative entropies are I(R:CX) and I(R:CB). Subtract the common
I(R:C) to recover CMI comparison on all mixed states, hence (1).

## 5. The two positive capacities hold at q=1/5

Previous-round certificates already prove Q(N)>0. For its complement,

    Ic(I/2,Nc)=H(4/5,1/15,1/15,1/15)-1 >0.

An exact positivity check is

    5[H-1]=log_2[15^5/(12^4 2^5)],
    759375=15^5 > 663552=12^4 2^5.

The two correctable subspaces are different. Nothing here transmits one
unknown quantum message reliably to both receiver and environment.

Together with complete-RE private-capacity monotonicity, any comparison
S=H,T=N with P(H)=Q(H) retains the cost floor >0.00884506. Restricting the
local tests to the pure-input reachable states just defined does not
remove it.

## 6. Scope qualification

The pure R,A,background states above need not be terminal codes in which
the WHOLE system R is a decoded logical message. They are exact pure
channel inputs, and the background blocks do use quantum codes. Calling
them all 'reliable code states' without specifying which logical systems
are required decoded would be too broad. A stricter global terminal-code
constraint needs a separate theorem before the equivalence is imported.

Separately, tensoring a reliable code with redundant pure ancillas shows
that terminal reliability alone does not repair the uniform increment
no-go; see `UNIFORM_INCREMENT_AUDIT.md`. These are related but distinct
quantifier checks.

The result leaves open charged comparisons, fixed finite memory/block
limits, global cancellations without nonnegative local increments, and
background channels for which either capacity is zero. No efficient
density construction or useful finite block size is asserted.

