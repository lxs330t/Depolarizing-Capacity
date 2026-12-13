# A concrete, falsifiable finite-K8 comparison target

This is a conditional construction target, not an achieved enhancement or H.
It turns the new branch obstruction into a precise primal/dual program.

Let L1 be the normalized complete-K8 spin-1 branch, input dimension14 and
output dimension28. Its one-shot private witness implies that any physical
Q/C/E enhancement has q-e>0.0398689587. In particular, any decomposition

    L1=(1-theta) A + theta M,

with A antidegradable and M arbitrary CPTP, must have

    theta>0.0398689587.                                    (1)

Indeed, enhance A to a self-complementary channel and M to identity input
transmission followed by M. The enhanced flagged channel has q=theta,e=0,
so the private-information data-processing lower bound applies.

## 1. Exact semidefinite feasibility formulation

Use the unnormalized Choi J1 on R tensor B, with Tr_B J1=I_R. Seek an
operator X on R tensor B tensor B' and scalar t satisfying

    X>=0,
    SWAP_(BB') X SWAP_(BB')=X,
    Tr_(B') X <= J1,
    Tr_(BB') X = t I_R.                                   (2)

Maximize t. Its marginal Y=Tr_(B')X is the Choi matrix of a trace-t CP map.
If t>0, X/t is a trace-preserving output-symmetric extension of Y/t;
therefore Y/t defines an antidegradable channel A. Conversely any such
AD component gives a feasible X. The residual J1-Y is positive with
partial trace (1-t)I, hence it defines a residual channel with weight
1-t. Thus (2) exactly optimizes the least arbitrary-quantum residual
weight theta=1-t within this AD-mixture construction class.

The equivalence with antidegradability follows directly from Stinespring:
an extension to BB' with both marginals A lets the complement B'E simulate
B by tracing E; an AD channel conversely broadcasts its output using the
specified decoder on its environment. The extension may be symmetrized.

The finite group S8 acts covariantly on input [4,4] and output [5,3].
Averaging X over this action and over output swap preserves all constraints,
so representation reduction of the SDP is exact. No numerical feasibility
or favorable residual weight is asserted here.

## 2. What a successful finite comparison would prove

Let p0,...,p4 be the exact K8 spin probabilities. Suppose, additionally,
the normalized spin-2 branch has a certified AD enhancement. Treat spin0
as wholly quantum, spin3 by its proved EB enhancement, and spin4 as erased.
If (2) yields spin1 residual theta, the full receiver then has a physical
Q/C/E enhancement with

    a=p0+p1 theta, e=p4, c=1-a-e.

The self-complementary pairing theorem gives for TWO uses

    Ic(tau,K8^2) <= (a-e)(1+c) S(tau).

Thus 2(a-e)(1+c)<=1 proves the finite theorem

    max T2(K8^2)=0,

and hence also a8=0. Solving its increasing branch yields the threshold

    theta <= [1-p0-sqrt((1-p4)^2-1/2)]/p1
          approximately0.14032359.                         (3)

The strictly necessary lower bound(1) and sufficient conditional upper
threshold(3) leave a nonempty interval. That does NOT prove an enhancement
exists. It also assumes a separate proof for spin2.

## 3. Dual adversarial direction and global scope

Optimize binary mixed ensembles for the ratio

    [chi(X:B)-chi(X:E)] / chi(X:A).

Each strict positive ratio lower-bounds theta in(1). A certified ratio
above the threshold in(3) would rule out this particular finite-K8 route,
without ruling out other enhancement families or H. The primal construction
and dual private-witness search therefore share a quantitative target.

Even obtaining (3) would prove only a finite-block zero value. Uniform H
still requires a kernel-dependent mechanism for all even blocklengths;
a finite SDP does not decide that asymptotic assertion.
